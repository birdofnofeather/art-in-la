"""Torrance Art Museum — custom CMS, h1 date + h3 titles on exhibitions page."""
from __future__ import annotations
import re
from typing import Iterable
from bs4 import BeautifulSoup
from dateutil import parser as du_parser
from ..base import BaseScraper, Event
from ..utils.http import get
from ..utils.event_id import event_id
from ..utils.dateparse import to_la_iso, now_utc_iso

BASE = "https://www.torranceartmuseum.com"
MON = r"(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?)"
_DATE_RE = re.compile(
    r"(?:On\s+view\s+(?:from|through|until)?\s*)?(" + MON + r"\s+\d{1,2}.{0,10}?" + MON + r"\s+\d{1,2},?\s*\d{4}"
    r"|\d{1,2}/\d{1,2}/\d{2,4}.{0,10}?\d{1,2}/\d{1,2}/\d{2,4})",
    re.IGNORECASE,
)
_GALLERY_PREFIX = re.compile(r"^(?:MAIN\s+GALLERY|GALLERY\s+(?:TWO|THREE|ONE|\w+)|DARK\s+ROOM|HALLWAY|TAM\s+HALLWAY)\s*:\s*", re.I)
_UPCOMING_RANGE = re.compile(
    r"^(?P<m1>" + MON + r")\s+(?P<d1>\d{1,2})\s*[-–—]\s*(?:(?P<m2>" + MON + r")\s+)?(?P<d2>\d{1,2}),?\s*(?P<y>\d{4})?$",
    re.IGNORECASE,
)
_SKIP = re.compile(r"^(currently on view|upcoming|semi permanent|public art|permanent|location|mission|hours)$", re.I)


def _pr(raw):
    raw = re.sub(r"[-–—]", " - ", raw)
    parts = [p.strip() for p in re.split(r"\s+-\s+", raw, maxsplit=1)]
    s = e = None
    try:
        s = to_la_iso(du_parser.parse(parts[0], fuzzy=True))
    except Exception:
        pass
    if len(parts) > 1:
        try:
            e = to_la_iso(du_parser.parse(parts[1], fuzzy=True))
        except Exception:
            e = s
    return s, e or s


class Scraper(BaseScraper):
    venue_id = "torrance_art_museum"
    events_url = f"{BASE}/exhibitions"
    source_label = "torranceartmuseum.com"

    def _strategy_wp_tribe(self): return iter([])
    def _strategy_ical(self): return iter([])
    def _strategy_jsonld(self): return iter([])
    def _strategy_feed(self): return iter([])

    upcoming_url = f"{BASE}/upcoming-exhibitions"

    def _strategy_custom(self) -> Iterable[Event]:
        seen: set[str] = set()
        resp = get(self.events_url)
        if resp and resp.ok:
            for ev in self.custom_parse(resp.text, resp.url):
                seen.add(ev.id)
                yield ev
        # The year ahead lives on its own page, in a different layout
        # (added Dec 2026: the /exhibitions page alone showed nothing new).
        resp = get(self.upcoming_url)
        if resp and resp.ok:
            for ev in self.parse_upcoming(resp.text):
                if ev.id not in seen:
                    seen.add(ev.id)
                    yield ev

    def parse_upcoming(self, html: str) -> Iterable[Event]:
        """/upcoming-exhibitions: a "COMING IN 2027" heading, then for each
        show slot a date heading ("March 27 - May 08", year often left off)
        followed by one heading per gallery ("MAIN GALLERY: Title").
        Only headings with a gallery prefix are taken as titles, so the
        opening-reception lines and page furniture are never read as shows."""
        soup = BeautifulSoup(html, "lxml")
        year = None
        start = end = None
        for el in soup.find_all(["h1", "h2", "h3", "h4"]):
            text = re.sub(r"\s+", " ", el.get_text(" ", strip=True).replace("\xa0", " ")).strip()
            if not text:
                continue
            if _SKIP.match(text):
                break  # footer: LOCATION / Mission / HOURS
            m = re.match(r"coming in (\d{4})", text, re.I)
            if m:
                year = int(m.group(1))
                continue
            if text.lower().startswith("opening reception"):
                continue
            m = _UPCOMING_RANGE.match(text)
            if m and year:
                y = int(m.group("y")) if m.group("y") else year
                try:
                    s_dt = du_parser.parse(f"{m.group('m1')} {m.group('d1')} {y}")
                    e_dt = du_parser.parse(f"{m.group('m2') or m.group('m1')} {m.group('d2')} {y}")
                except (ValueError, OverflowError):
                    start = end = None
                    continue
                if e_dt < s_dt:  # runs over New Year
                    e_dt = e_dt.replace(year=y + 1)
                start, end = to_la_iso(s_dt), to_la_iso(e_dt)
                continue
            if start and _GALLERY_PREFIX.match(text):
                title = _GALLERY_PREFIX.sub("", text).strip().strip(",:.").strip()
                if len(title) < 3:
                    continue
                yield Event(
                    id=event_id(self.venue_id, start, title),
                    venue_id=self.venue_id,
                    title=title,
                    description="",
                    event_type="exhibition",
                    start=start,
                    end=end,
                    all_day=True,
                    url=self.upcoming_url,
                    image=None,
                    source=self.source_label,
                    scraped_at=now_utc_iso(),
                )

    def custom_parse(self, html: str, base_url: str) -> Iterable[Event]:
        soup = BeautifulSoup(html, "lxml")
        seen: set[str] = set()
        # Find date block (h1 "On view from DATE")
        current_start = current_end = None
        for el in soup.find_all(["h1", "h2", "h3", "h4"]):
            text = el.get_text(" ", strip=True)
            if not text or len(text) > 200:
                continue
            m = _DATE_RE.search(text)
            if m and el.name in ("h1", "h2"):
                current_start, current_end = _pr(m.group(1))
                continue
            if el.name in ("h3", "h4") and current_start:
                title = _GALLERY_PREFIX.sub("", text).strip()
                if not title or len(title) < 3 or _SKIP.match(title):
                    continue
                # Strip trailing comma or colon
                title = title.strip(",:").strip()
                if title in seen:
                    continue
                seen.add(title)
                a = el.find("a", href=True)
                href = a["href"] if a else ""
                url = href if href.startswith("http") else (f"{BASE}{href}" if href else self.events_url)
                yield Event(
                    id=event_id(self.venue_id, current_start, title),
                    venue_id=self.venue_id,
                    title=title,
                    description="",
                    event_type="exhibition",
                    start=current_start,
                    end=current_end,
                    all_day=True,
                    url=url,
                    image=None,
                    source=self.source_label,
                    scraped_at=now_utc_iso(),
                )
