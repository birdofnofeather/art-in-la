"""BaseScraper — provides default strategies so most venue scrapers need only URL config.

Extraction strategies, tried in order until one returns events:

  1. WordPress Tribe Events REST API (auto-detected at /wp-json/tribe/events/v1/events)
  2. Squarespace Events collection (auto-detected at <events_url>?format=json)
  3. iCal feed (if declared via `ical_url`, or auto-detected at /events/?ical=1)
  4. JSON-LD schema.org/Event blocks on the events page
  5. Public Eventbrite organizer page (if declared via `eventbrite_url`)
  6. RSS / Atom feed (if declared via `feed_url`)
  7. Subclass override of `custom_parse(html, base_url) -> list[Event]`

If `exhibitions_url` is set, a SECOND pass harvests that page for exhibitions
using strategies 1-6 only (a venue's custom_parse is written for the shape of
its events page), falling back to `custom_parse_exhibitions` if it defines one.

After collection, every event passes through `_postprocess`:

  - Multi-day date ranges (>36h) are KEPT and re-typed as `exhibition`. They
    surface in the Exhibitions tab.
  - Anything explicitly typed `exhibition` is also kept.
  - Openings are NEVER synthesized from exhibition start times — they are
    captured only when the source explicitly lists an opening reception as its
    own event (e.g. a Tribe REST entry, a JSON-LD Event titled "Opening …").
    This avoids inventing public opening dates for shows that don't have one.

Subclasses normally just set class attrs:

    class Scraper(BaseScraper):
        venue_id = "foo"
        events_url = "https://foo.com/events"
        # ical_url = "..."        # optional, otherwise auto-detected
        # feed_url = "..."        # optional
        # wp_root  = "..."        # optional, otherwise inferred from events_url
"""
from __future__ import annotations

import json
import re
from dataclasses import dataclass, field, asdict, replace
from datetime import datetime, timedelta, timezone
from typing import Iterable, Optional
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup
from icalendar import Calendar
import feedparser

from .utils.http import get
from .utils.event_id import event_id
from .utils.event_type import infer as infer_type, infer_all as infer_types
from .utils.dateparse import to_la_iso, now_utc_iso
from .utils import pricing
from .utils.audience import infer as infer_audience
from .utils.rules import load as load_rules
from .utils import squarespace as sqs
from .utils.text import normalise

LA_TZ_OFFSET = "-07:00"  # PDT; PST is -08:00. Daily scrape near-LA time, fine for now.

# Every threshold below used to be a constant in this file. They now come from
# scrapers/rules.yaml so the definition of "exhibition" can be changed without
# editing code — see the `exhibitions:` block there.


def _exhibition_threshold() -> timedelta:
    """Longer than this and a generic event is re-typed as an exhibition."""
    return timedelta(hours=load_rules().exh_min_duration_hours)


def _permanent_threshold() -> timedelta:
    """Longer than this and it is a permanent installation, not a temporary show."""
    return timedelta(days=load_rules().exh_max_duration_days)


def _never_promote_types() -> set[str]:
    """Types a multi-day run must never be re-labelled 'exhibition'."""
    return load_rules().exh_never_promote_types


def _is_never_exhibition_title(title: str) -> bool:
    """Titles that are page furniture or standing displays, never a show."""
    return any(p.search(title or "") for p in load_rules().exh_never)

_HTML_ENTITY = {
    "&amp;": "&", "&lt;": "<", "&gt;": ">", "&nbsp;": " ",
    "&quot;": '"', "&#39;": "'", "&apos;": "'", "&mdash;": "—",
    "&ndash;": "–", "&lsquo;": "'", "&rsquo;": "'",
    "&ldquo;": "“", "&rdquo;": "”",
}
_ENTITY_RE = re.compile(r"&#?[a-zA-Z0-9]+;")


def _strip_html(text: str) -> str:
    """Remove HTML tags, decode entities, collapse whitespace."""
    if not text:
        return ""
    # Remove tags (including self-closing and multi-line)
    text = re.sub(r"<[^>]+>", " ", text, flags=re.DOTALL)
    # Decode named + numeric entities
    def replace_entity(m):
        s = m.group(0)
        if s in _HTML_ENTITY:
            return _HTML_ENTITY[s]
        # Numeric: &#NNN; or &#xHH;
        try:
            if s.startswith("&#x") or s.startswith("&#X"):
                return chr(int(s[3:-1], 16))
            if s.startswith("&#"):
                return chr(int(s[2:-1]))
        except (ValueError, OverflowError):
            pass
        return s
    text = _ENTITY_RE.sub(replace_entity, text)
    # normalise() repairs character corruption (the "espaÃ±ol" bug), normalises
    # Unicode, and collapses whitespace — so every scraper gets the fix for free.
    return normalise(text)


@dataclass
class Event:
    id: str
    venue_id: str
    title: str
    description: str
    event_type: str
    start: Optional[str]
    end: Optional[str]
    all_day: bool
    url: Optional[str]
    image: Optional[str]
    artists: list = field(default_factory=list)
    location_override: Optional[str] = None
    source: str = ""
    scraped_at: str = ""
    # Filled in by to_dict() from event_type + any extra types read from the
    # title/description, so an event can be filtered under several types.
    event_types: list = field(default_factory=list)
    # Cost signal. is_free is True/False/None (never guessed False from absence);
    # price_text is a short display string ("Free", "$10", "$10–$25") or None.
    is_free: Optional[bool] = None
    price_text: Optional[str] = None
    # Audience tags (e.g. ["family"], ["teen"]).
    audience: list = field(default_factory=list)

    def to_dict(self) -> dict:
        d = asdict(self)
        if isinstance(d.get("scraped_at"), datetime):
            d["scraped_at"] = d["scraped_at"].isoformat()
        # Multi-type tags: the scraper's primary type first, then any other
        # types whose keywords appear in the text. Exhibitions stay single.
        primary = d.get("event_type") or "other"
        if primary == "exhibition":
            d["event_types"] = ["exhibition"]
        else:
            types = list(self.event_types) or [primary]
            for t in infer_types(self.title, self.description):
                if t != "exhibition" and t not in types:
                    types.append(t)
            if primary not in types:
                types.insert(0, primary)
            d["event_types"] = types
        # Normalise text: strip stray tags/entities from title + description no
        # matter which scraper produced them (some custom scrapers bypass the
        # built-in strategies — "&#038;" was reaching the UI).
        d["title"] = _strip_html(d.get("title") or "")
        d["description"] = _strip_html(d.get("description") or "")

        # Cost + audience: keep any explicit value the scraper set, otherwise
        # fall back to keyword heuristics on the title/description.
        d["is_free"], d["price_text"] = pricing.resolve(
            self.title, self.description,
            is_free=self.is_free, price_text=self.price_text,
        )
        if not d.get("audience"):
            d["audience"] = infer_audience(self.title, self.description)

        # Universal normalisation: every event's start/end goes through to_la_iso
        # regardless of which scraper produced it, so the stored value is always
        # the correct LA-local clock time the venue displays — and a date-only
        # listing becomes a bare date instead of a fabricated "12:00 AM".
        d["start"] = to_la_iso(d.get("start"))
        d["end"] = to_la_iso(d.get("end"))
        start = d.get("start")
        if isinstance(start, str) and "T" not in start:
            d["all_day"] = True
        return d


class BaseScraper:
    """Subclass and set class attrs. Call `.run()` to produce a list of Event dicts."""

    venue_id: str = ""
    events_url: str = ""        # Page the site links humans to
    # Separate page listing the venue's exhibitions, when it has one. Harvested
    # as a second pass with structured strategies only — see run().
    exhibitions_url: Optional[str] = None
    ical_url: Optional[str] = None
    feed_url: Optional[str] = None
    wp_root: Optional[str] = None      # Override the WP REST root (defaults to events_url's origin)
    eventbrite_url: Optional[str] = None  # Public Eventbrite organizer page (events embedded as JSON-LD)
    # Squarespace venues expose their Events collection at ?format=json. Set
    # False on a subclass if a venue's feed is ever worse than its rendered HTML.
    squarespace: bool = True
    source_label: str = ""       # Short label, usually the bare domain
    # Type assigned when the text classifier finds no keyword. Venues whose
    # programming is overwhelmingly one format (e.g. Academy Museum = screenings)
    # override this so bare titles like a film name still classify correctly.
    default_event_type: str = "other"

    # Subclass can opt out of post-processing if they really do want raw output.
    drop_exhibitions: bool = True

    # ── Round 11: generic page reading + self-healing ──────────────────────
    # `heuristic`: run utils/generic_listing (title+date "cards") on the page
    # when no feed works. Opt-in per venue, after its output has been checked
    # by hand — it is right on many sites and wrong on some.
    heuristic: bool = False
    # Only keep heuristic/LLM items whose URL contains this (e.g. "/la/" for a
    # multi-city organisation). None = no filter.
    url_must_contain: Optional[str] = None
    # `llm_fallback`: when every other strategy returns nothing, let Claude
    # Haiku read the page (utils/llm_extract; needs ANTHROPIC_API_KEY, metered
    # and capped). This is the self-healing path for a redesigned site.
    llm_fallback: bool = True
    # Set by run_all from health.json: this venue's typical harvest size. When
    # a run collapses far below it, the LLM reader is consulted as well.
    expected_count: int = 0
    venue_name: str = ""
    venue_address: str = ""

    def _harvest(self, url: str, default_type: str, allow_custom: bool,
                 label: str = "") -> list[Event]:
        """Run the strategy chain against one URL, first non-empty result wins.

        `events_url` and `default_event_type` are swapped in for the duration so
        the strategies need no changes. One scraper instance handles one venue
        on one thread, so this is safe.
        """
        if allow_custom:
            strategies = [
                ("wp_tribe",    self._strategy_wp_tribe),
                ("squarespace", self._strategy_squarespace),
                ("ical",        self._strategy_ical),
                ("jsonld",      self._strategy_jsonld),
                ("eventbrite",  self._strategy_eventbrite),
                ("feed",        self._strategy_feed),
                ("custom",      self._strategy_custom),
                ("generic",     self._strategy_generic),
                ("llm",         self._strategy_llm),
            ]
        else:
            # The exhibitions pass. Only strategies that actually READ THE URL
            # they are given belong here.
            #
            # wp_tribe and the iCal auto-probe are excluded because they derive
            # their address from the site root and ignore the path — pointed at
            # /exhibitions they cheerfully return the ordinary events feed, and
            # every event would be duplicated as a fabricated "exhibition".
            # Five venues did exactly that in testing.
            strategies = [
                ("squarespace", self._strategy_squarespace),
                ("jsonld",      self._strategy_jsonld),
                ("feed",        self._strategy_feed),
                ("custom_exh",  self._strategy_custom_exhibitions_current),
                ("generic",     self._strategy_generic),
                ("llm",         self._strategy_llm),
            ]

        prev_url, prev_default = self.events_url, self.default_event_type
        self.events_url, self.default_event_type = url, default_type
        tag = f" ({label})" if label else ""
        try:
            for name, strat in strategies:
                try:
                    got = list(strat())
                except Exception as e:
                    print(f"  [{self.venue_id}] strategy {name}{tag} failed: {e}")
                    continue
                if got:
                    print(f"  [{self.venue_id}] strategy {name}{tag}: {len(got)} raw events")
                    return got
        finally:
            self.events_url, self.default_event_type = prev_url, prev_default
        return []

    def run(self) -> list[dict]:
        events = self._harvest(self.events_url, self.default_event_type,
                               allow_custom=True)

        # Second pass: many museums list their shows on a separate exhibitions
        # page that the events page never links to. Without this, exhibitions
        # only ever appeared by accident — when something on the events page
        # happened to run long enough to be re-typed — which is why LACMA,
        # Hammer, Huntington, Autry, Skirball, JANM, Fowler and MOLAA all
        # published zero exhibitions while looking perfectly healthy.
        #
        # Only the structured strategies run here. A venue's custom_parse is
        # written for the shape of its EVENTS page and would produce nonsense
        # against a different one; a venue that needs bespoke exhibition
        # parsing overrides custom_parse_exhibitions instead.
        if self.exhibitions_url:
            shows = self._harvest(self.exhibitions_url, "exhibition",
                                  allow_custom=False, label="exhibitions")
            for ev in shows:
                ev.event_type = "exhibition"
            existing = {(e.title or "").strip().lower() for e in events}
            events += [e for e in shows
                       if (e.title or "").strip().lower() not in existing]

        # Self-healing for a partial collapse. A venue that normally yields
        # 40 records and today yields 3 has almost certainly been redesigned
        # in a way that broke our parser without breaking it completely, so
        # the zero-result fallback above never fired. Ask the LLM reader too
        # and keep whichever answer is fuller.
        if (self.llm_fallback and self.expected_count >= 5
                and len(events) < 0.3 * self.expected_count):
            healed = list(self._strategy_llm())
            if len(healed) > len(events):
                print(f"  [{self.venue_id}] self-heal: parser gave {len(events)}, "
                      f"usual ~{self.expected_count}; LLM reader gave {len(healed)}")
                events = healed

        if not events:
            print(f"  [{self.venue_id}] no strategy returned events")
            return []

        if self.drop_exhibitions:
            events = self._postprocess(events)
            n_exh = sum(1 for e in events if e.event_type == "exhibition")
            n_one = len(events) - n_exh
            print(f"  [{self.venue_id}] after reshape: {n_one} one-off + {n_exh} exhibition events")
        out = []
        for e in events:
            d = e.to_dict()
            # Recorded so the classification step can re-derive this event's
            # type from scratch later (see scrapers/classify.py). Without it, a
            # change to rules.yaml could only affect events scraped afterwards.
            d["_default_type"] = self.default_event_type
            # Every listing links somewhere: items from a feed without their
            # own link (e.g. AMOCA's Google Calendar) point at the venue's page.
            if not d.get("url"):
                d["url"] = self.events_url

            # Many venues publish their own category for an event (Getty's
            # category field, LA Plaza's section, Academy Museum's Contentful
            # type). That is better evidence than guessing from the title, so
            # it must survive re-classification. We can tell the two apart
            # without touching all 46 scrapers: if the type on the record is
            # NOT what reading the text would have produced, the scraper must
            # have asserted it deliberately.
            inferred = infer_type(
                d.get("title") or "", d.get("description") or "",
                default=self.default_event_type,
            )
            if d.get("event_type") and d["event_type"] != inferred:
                d["_asserted_type"] = d["event_type"]
            out.append(d)
        return out

    # ------- Strategies -------

    def _strategy_wp_tribe(self) -> Iterable[Event]:
        """WordPress with The Events Calendar plugin exposes a clean JSON REST API
        listing only one-off events (not exhibitions). Try it first because it's
        the cleanest source available on roughly half the venues we scrape.
        """
        if not self.events_url:
            return
        root = self.wp_root or self._origin(self.events_url)
        url = root.rstrip("/") + "/wp-json/tribe/events/v1/events?per_page=50"
        resp = get(url)
        if not resp or resp.status_code != 200:
            return
        try:
            data = resp.json()
        except Exception:
            return
        items = data.get("events") or []
        if not isinstance(items, list):
            return
        only_here = (getattr(self, "tribe_venue_contains", None) or "").lower()
        for it in items:
            title = (it.get("title") or "").strip()
            if not title:
                continue
            if only_here:
                # One calendar shared by several halls (e.g. Grand Vision runs
                # both the Grand Annex and the Warner Grand): keep this hall's.
                v = it.get("venue")
                vname = (v.get("venue") or "") if isinstance(v, dict) else ""
                if only_here not in vname.lower():
                    continue
            desc_html = it.get("description") or ""
            desc = _strip_html(desc_html)
            start = self._tribe_to_la_iso(it.get("start_date"))
            end = self._tribe_to_la_iso(it.get("end_date"))
            url_e = it.get("url")
            image = (it.get("image") or {}).get("url") if isinstance(it.get("image"), dict) else None
            tribe_free, tribe_price = pricing.parse_cost(it.get("cost"))
            yield Event(
                id=event_id(self.venue_id, start, title),
                venue_id=self.venue_id,
                title=title,
                description=desc[:800],
                event_type=infer_type(title, desc, default=self.default_event_type),
                start=start,
                end=end,
                all_day=False,
                url=url_e,
                image=image,
                is_free=tribe_free,
                price_text=tribe_price,
                source=self.source_label or self._domain(self.events_url),
                scraped_at=now_utc_iso(),
            )

    def _strategy_squarespace(self) -> Iterable[Event]:
        """Squarespace Events collections publish clean JSON at ?format=json.

        Tried early because it is structured data straight from the venue's own
        CMS — strictly better than parsing the rendered page, and it cannot
        break when they restyle the site. Set `squarespace: bool = False` on a
        subclass to opt out if a venue's feed is ever worse than its HTML.
        """
        if not self.squarespace or not self.events_url:
            return
        data = sqs.fetch(self.events_url)
        if not data or not sqs.is_event_collection(data):
            return
        for item in sqs.items(data):
            title = _strip_html(item.get("title") or "")
            if not title:
                continue
            desc = _strip_html(item.get("excerpt") or item.get("body") or "")
            start = to_la_iso(sqs.epoch_ms_to_iso(item.get("startDate")))
            end = to_la_iso(sqs.epoch_ms_to_iso(item.get("endDate")))
            url = sqs.absolute_url(self.events_url, item.get("fullUrl"))
            image = item.get("assetUrl") or None
            yield Event(
                id=event_id(self.venue_id, start, title),
                venue_id=self.venue_id,
                title=title,
                description=desc[:800],
                event_type=infer_type(title, desc, default=self.default_event_type),
                start=start,
                end=end,
                all_day=bool(start and "T" not in str(start)),
                url=url,
                image=image,
                location_override=sqs.location_name(item),
                source=self.source_label or self._domain(self.events_url),
                scraped_at=now_utc_iso(),
            )

    def _strategy_ical(self) -> Iterable[Event]:
        # Auto-detect Tribe Events ical: /events/?ical=1 — works on many WP venues.
        url = self.ical_url
        if not url and self.events_url:
            guess = self.events_url.rstrip("/") + "/?ical=1"
            resp = get(guess)
            if resp and resp.status_code == 200 and "BEGIN:VCALENDAR" in resp.text[:200]:
                url = guess
        if not url:
            return
        resp = get(url)
        if not resp or not resp.ok:
            return
        try:
            cal = Calendar.from_ical(resp.text)
        except Exception:
            return
        for component in cal.walk():
            if component.name != "VEVENT":
                continue
            yield self._event_from_ical(component)

    def _strategy_eventbrite(self) -> Iterable[Event]:
        """Public Eventbrite organizer pages embed each event as JSON-LD; this
        is the cleanest source for venues that publish there instead of (or in
        addition to) their own site. Set `eventbrite_url` on the subclass.
        """
        if not self.eventbrite_url:
            return
        yield from self._jsonld_events_from_url(self.eventbrite_url)

    def _strategy_jsonld(self) -> Iterable[Event]:
        if not self.events_url:
            return
        yield from self._jsonld_events_from_url(self.events_url)

    def _jsonld_events_from_url(self, url: str) -> Iterable[Event]:
        resp = get(url)
        if not resp or not resp.ok:
            return
        soup = BeautifulSoup(resp.text, "lxml")
        for script in soup.find_all("script", {"type": "application/ld+json"}):
            payload = script.string or script.text
            if not payload:
                continue
            try:
                data = json.loads(payload)
            except json.JSONDecodeError:
                continue
            for obj in _flatten_jsonld(data):
                if _is_event(obj):
                    yield self._event_from_jsonld(obj)

    def _strategy_feed(self) -> Iterable[Event]:
        if not self.feed_url:
            return
        feed = feedparser.parse(self.feed_url)
        for entry in feed.entries:
            title = entry.get("title", "").strip()
            if not title:
                continue
            desc = _strip_html(entry.get("summary", "") or entry.get("description", "") or "")
            start = to_la_iso(entry.get("published") or entry.get("updated"))
            link = entry.get("link")
            yield Event(
                id=event_id(self.venue_id, start, title),
                venue_id=self.venue_id,
                title=title,
                description=desc[:800],
                event_type=infer_type(title, desc, default=self.default_event_type),
                start=start,
                end=None,
                all_day=False,
                url=link,
                image=None,
                source=self.source_label or self._domain(self.events_url),
                scraped_at=now_utc_iso(),
            )

    def _strategy_custom(self) -> Iterable[Event]:
        if not self.events_url:
            return
        resp = get(self.events_url)
        if not resp or not resp.ok:
            return
        yield from self.custom_parse(resp.text, resp.url)

    # Override this in subclasses for per-site HTML parsing.
    def custom_parse(self, html: str, base_url: str) -> Iterable[Event]:
        return []

    def _strategy_custom_exhibitions(self) -> Iterable[Event]:
        if not self.exhibitions_url:
            return
        resp = get(self.exhibitions_url)
        if not resp or not resp.ok:
            return
        yield from self.custom_parse_exhibitions(resp.text, resp.url)

    # Override for venues whose exhibitions page needs bespoke parsing. Kept
    # separate from custom_parse because the two pages have different shapes
    # and reusing one parser for both silently produces garbage.
    def custom_parse_exhibitions(self, html: str, base_url: str) -> Iterable[Event]:
        return []

    def _strategy_custom_exhibitions_current(self) -> Iterable[Event]:
        """Exhibitions pass: the venue's bespoke exhibitions parser, if any.

        During the exhibitions pass `events_url` is temporarily the
        exhibitions page, so this reads the right page."""
        if type(self).custom_parse_exhibitions is BaseScraper.custom_parse_exhibitions:
            return
        resp = get(self.events_url)
        if not resp or not resp.ok:
            return
        yield from self.custom_parse_exhibitions(resp.text, resp.url)

    def _items_to_events(self, items: list[dict], source_tag: str) -> Iterable[Event]:
        """Shared by the heuristic and LLM readers: plain dicts → Events."""
        for it in items:
            url = it.get("url")
            if self.url_must_contain and (not url or self.url_must_contain not in url):
                continue
            start_d, end_d, tm = it["start"], it.get("end"), it.get("time")
            start = to_la_iso(f"{start_d.isoformat()}T{tm}") if tm else start_d.isoformat()
            end = end_d.isoformat() if end_d else None
            title = it["title"]
            desc = it.get("description") or ""
            if it.get("kind") == "exhibition" or self.default_event_type == "exhibition":
                etype = "exhibition"
            else:
                etype = infer_type(title, desc, default=self.default_event_type)
            price = it.get("price_text")
            yield Event(
                id=event_id(self.venue_id, start, title),
                venue_id=self.venue_id,
                title=title,
                description=desc[:800],
                event_type=etype,
                start=start,
                end=end,
                all_day=not tm,
                url=url or self.events_url,
                image=it.get("image"),
                source=(self.source_label or self._domain(self.events_url)) + source_tag,
                scraped_at=now_utc_iso(),
                is_free=True if (price or "").strip().lower() == "free" else None,
                price_text=price,
            )

    def _strategy_generic(self) -> Iterable[Event]:
        if not self.heuristic or not self.events_url:
            return
        from .utils import generic_listing
        resp = get(self.events_url)
        if not resp or not resp.ok:
            return
        yield from self._items_to_events(generic_listing.extract(resp.text, resp.url), "")

    def _strategy_llm(self) -> Iterable[Event]:
        if not self.llm_fallback or not self.events_url:
            return
        from .utils import llm_extract
        if not llm_extract.enabled():
            return
        mode = "exhibitions" if self.default_event_type == "exhibition" else "events"
        items = llm_extract.extract_listing(
            self.venue_id, self.venue_name or self.venue_id, self.events_url, mode=mode,
            address=self.venue_address)
        yield from self._items_to_events(items, "+llm")

    # ------- Post-processing -------

    def _postprocess(self, events: list[Event]) -> list[Event]:
        """Re-type long ranges as exhibitions; pair with synthesized openings."""
        out: list[Event] = []
        for ev in events:
            kept = self._reshape(ev)
            if kept is None:
                continue
            if isinstance(kept, list):
                out.extend(kept)
            else:
                out.append(kept)
        return out

    def _reshape(self, ev: Event):
        """Returns Event or None.
           - Event: keep as-is (or re-typed as exhibition).
           - None: drop entirely (permanent installation).

        Multi-day *generic* events get re-typed to `exhibition` so the front-end
        can route them to the Exhibitions tab. Specific types (tours, workshops,
        performances…) are left alone — a multi-day run of one is a recurring
        programme, not an exhibition. Permanent / long-term installations are
        dropped so only temporary exhibitions remain. We do NOT invent opening
        events; those only exist when the source explicitly lists them.
        """
        if ev.event_type == "exhibition":
            if self._is_permanent(ev) or _is_never_exhibition_title(ev.title or ""):
                return None
            return ev
        dur = self._duration(ev)
        if dur is not None and dur > _exhibition_threshold():
            if ev.event_type in _never_promote_types():
                # Recurring programme spanning days — keep its real type.
                return ev
            if self._is_permanent(ev):
                return None
            return replace(
                ev,
                id=event_id(self.venue_id, ev.start, ev.title + "::exh"),
                event_type="exhibition",
            )
        return ev

    def _is_permanent(self, ev: Event) -> bool:
        dur = self._duration(ev)
        return dur is not None and dur > _permanent_threshold()

    def _duration(self, ev: Event):
        s = _parse_iso(ev.start)
        e = _parse_iso(ev.end)
        if not s or not e:
            return None
        # Tolerate mixed naive/aware (e.g. a timed start with a date-only end).
        if (s.tzinfo is None) != (e.tzinfo is None):
            s = s.replace(tzinfo=None)
            e = e.replace(tzinfo=None)
        return e - s

    # ------- Conversions -------

    def _event_from_jsonld(self, obj: dict) -> Event:
        title = _strip_html(obj.get("name") or "")   # decode entities in the title too
        desc = _strip_html(obj.get("description") or "")
        start = to_la_iso(obj.get("startDate"))
        end = to_la_iso(obj.get("endDate"))
        url = obj.get("url")
        if isinstance(url, list):
            url = url[0] if url else None
        image = obj.get("image")
        if isinstance(image, dict):
            image = image.get("url")
        if isinstance(image, list):
            image = image[0] if image else None
            if isinstance(image, dict):
                image = image.get("url")

        location = obj.get("location")
        loc_override = None
        if isinstance(location, dict):
            loc_override = location.get("name")
        elif isinstance(location, str):
            loc_override = location

        is_free, price_text = pricing.parse_offers(obj.get("offers"))

        performers = obj.get("performer") or obj.get("performers") or []
        if isinstance(performers, dict):
            performers = [performers]
        artists = []
        for p in performers or []:
            if isinstance(p, dict) and p.get("name"):
                artists.append(p["name"])
            elif isinstance(p, str):
                artists.append(p)

        return Event(
            id=event_id(self.venue_id, start, title),
            venue_id=self.venue_id,
            title=title,
            description=desc[:800],
            event_type=infer_type(
                title, desc,
                default=(lambda h: h if h != "other" else self.default_event_type)(_jsonld_type_hint(obj)),
            ),
            start=start,
            end=end,
            all_day=False,
            url=url,
            image=image,
            artists=artists,
            location_override=loc_override,
            is_free=is_free,
            price_text=price_text,
            source=self.source_label or self._domain(self.events_url),
            scraped_at=now_utc_iso(),
        )

    def _event_from_ical(self, component) -> Event:
        title = str(component.get("summary", "")).strip()
        desc = _strip_html(str(component.get("description", "")))
        dtstart = component.get("dtstart")
        dtend = component.get("dtend")
        start_raw = dtstart.dt if dtstart else None
        end_raw = dtend.dt if dtend else None
        all_day = hasattr(start_raw, "year") and not hasattr(start_raw, "hour")
        start = to_la_iso(start_raw, all_day=all_day)
        end = to_la_iso(end_raw, all_day=all_day) if end_raw else None
        url = str(component.get("url") or "") or None
        location = str(component.get("location") or "") or None
        return Event(
            id=event_id(self.venue_id, start, title),
            venue_id=self.venue_id,
            title=title,
            description=desc[:800],
            event_type=infer_type(title, desc, default=self.default_event_type),
            start=start,
            end=end,
            all_day=all_day,
            url=url,
            image=None,
            location_override=location,
            source=self.source_label or self._domain(self.events_url),
            scraped_at=now_utc_iso(),
        )

    # ------- Helpers -------

    @staticmethod
    def _domain(url: str) -> str:
        try:
            host = urlparse(url).netloc
            return host.replace("www.", "")
        except Exception:
            return ""

    @staticmethod
    def _origin(url: str) -> str:
        try:
            p = urlparse(url)
            return f"{p.scheme}://{p.netloc}"
        except Exception:
            return ""

    @staticmethod
    def _tribe_to_la_iso(s: Optional[str]) -> Optional[str]:
        """Tribe REST returns 'YYYY-MM-DD HH:MM:SS' in venue-local time.

        Route through to_la_iso so wall-clock is preserved (no conversion) and a
        midnight value collapses to a date-only string instead of a fake 00:00.
        """
        if not s:
            return None
        return to_la_iso(s)


# -------- ISO datetime helpers --------

_MIDNIGHT_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})T00:00(?::00)?(?:\.\d+)?(?:Z|[+-]\d\d:?\d\d)?$")

def _parse_iso(s: Optional[str]):
    if not s:
        return None
    try:
        # Python 3.11+ accepts most ISO8601 forms; '+00:00' or 'Z' both fine.
        s2 = s.replace("Z", "+00:00") if s.endswith("Z") else s
        return datetime.fromisoformat(s2)
    except Exception:
        return None


# -------- JSON-LD helpers --------

def _flatten_jsonld(data) -> Iterable[dict]:
    """Yield every dict node; JSON-LD can be a list, a @graph, or nested."""
    if isinstance(data, list):
        for item in data:
            yield from _flatten_jsonld(item)
    elif isinstance(data, dict):
        yield data
        if "@graph" in data:
            yield from _flatten_jsonld(data["@graph"])


def _is_event(obj: dict) -> bool:
    t = obj.get("@type")
    if isinstance(t, list):
        return any(_type_matches(x) for x in t)
    return _type_matches(t)


EVENT_TYPES = {
    "event", "exhibitionevent", "exhibition", "visualartsevent",
    "theaterevent", "screeningevent", "educationevent", "socialevent",
    "festival", "businessevent",
}


def _type_matches(t) -> bool:
    if not t:
        return False
    s = str(t).lower()
    s = s.rsplit("/", 1)[-1]          # strip a schema.org URL prefix
    if s.startswith("schema:"):       # strip a "schema:" prefix (not char-by-char)
        s = s[len("schema:"):]
    return s in EVENT_TYPES


def _jsonld_type_hint(obj: dict) -> str:
    t = obj.get("@type", "")
    if isinstance(t, list):
        t = t[0] if t else ""
    tl = str(t).lower()
    if "screen" in tl:
        return "screening"
    if "educat" in tl:
        return "workshop"
    if "exhibition" in tl:
        return "exhibition"
    if "festival" in tl:
        return "fair"
    return "other"
