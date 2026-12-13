"""The Wallis — season page (thewallis.org/season2627).

The old address (/whats-on) now shows "Page Not Found". The calendar page
(/wallis_calendar) is a FullCalendar grid that only shows one month, so the
season page is the better source: one card per production.

Markup (Dec 2026 snapshot, plain HTML, no JavaScript needed):
  div.show-card > div.flip-card-front
    a[href*=/show-details/] > img[src]
    div.show-cat > span                 "DANCE" | "MUSIC" | "FILM" | ...
    h3  "GALLIM" <span>"Apr 1, 2027 - Apr 3, 2027"</span>
Each card is a run (start–end dates, no times), published as one all-day
record, the same way LA Opera's productions are.

The season page address changes each year (season2627 → season2728). When
it does, the monitor's "page not found" check turns this venue red.
"""
from __future__ import annotations

from datetime import date
from typing import Iterable
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from ..base import BaseScraper, Event
from ..utils.dateparse import now_utc_iso
from ..utils.event_id import event_id
from ..utils.generic_listing import parse_dates

_KEEP_UPPER = {"LA", "DJ", "USA", "NYC", "II", "III", "IV"}


def _nice_title(title: str) -> str:
    """Cards print titles in capitals; show them in title case, keeping LA etc."""
    if not title.isupper():
        return title
    return " ".join(w if w.strip(":&!?,.") in _KEEP_UPPER else w.title()
                    for w in title.split())


def _event_type(category: str) -> str:
    """'FILM' alone is a screening; anything with dance, music, theater or
    comedy is a performance (a filmed play listed as FILM,THEATER is a screening)."""
    cats = {c.strip() for c in category.split(",") if c.strip()}
    if "FILM" in cats:
        return "screening"
    return "performance"


def parse_show_cards(html: str, base_url: str, venue_id: str, source: str,
                     today: date | None = None) -> Iterable[Event]:
    """Read ARTdynamix-style 'show-card' listings (title + date range)."""
    today = today or date.today()
    soup = BeautifulSoup(html, "lxml")
    seen = set()
    for card in soup.select("div.flip-card-front"):
        a = card.select_one('a[href*="/show-details/"]')
        h3 = card.select_one("h3")
        if not a or not h3:
            continue
        span = h3.find("span")
        when = " ".join(span.get_text(" ", strip=True).split()) if span else ""
        if span:
            span.extract()
        title = " ".join(h3.get_text(" ", strip=True).split())
        got = parse_dates(when, today) if when else None
        if not title or not got:
            continue          # no date printed (e.g. a film series): skip, never invent one
        start, end, _ = got
        key = (title.lower(), start)
        if key in seen:
            continue
        seen.add(key)
        cat_el = card.select_one(".show-cat")
        cat = cat_el.get_text(" ", strip=True).upper() if cat_el else ""
        img = card.select_one("img[src]")
        yield Event(
            id=event_id(venue_id, start.isoformat(), title), venue_id=venue_id,
            title=_nice_title(title), description="",
            event_type=_event_type(cat),
            start=start.isoformat(), end=end.isoformat() if end and end != start else None,
            all_day=True, url=urljoin(base_url, a["href"]),
            image=img["src"] if img else None,
            source=source, scraped_at=now_utc_iso(),
        )


class Scraper(BaseScraper):
    venue_id = "the_wallis"
    events_url = "https://thewallis.org/season2627"
    source_label = "thewallis.org"
    default_event_type = "performance"

    def custom_parse(self, html: str, base_url: str) -> Iterable[Event]:
        yield from parse_show_cards(html, base_url, self.venue_id, self.source_label)
