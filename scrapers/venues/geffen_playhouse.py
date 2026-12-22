"""Geffen Playhouse — rendered performance calendar (geffenplayhouse.org/tickets/).

Markup (Nov 2026 snapshot): a month grid of
  li > h3.day-number > span.visuallyhidden  "Wednesday, November 11, 2026"
       div.calendar-super-day > h4.performance-title  "Purpose"
         a.performance-showtime[href]  "7:30PM"
Each showtime is one performance; classify.collapse_runs folds a
production's performances into one run.

The grid shows ONE month. Above it, the season list gives every production
with its full dates:
  .show-teaser-large-screen-notouch > a[href="/shows/liberation/"]
       h2.show-teaser-title  "Liberation"
       p                     "01.27 – 02.28.2027"
A production that continues past the grid's month is taken from that list, as
one dated run. Between shows the grid is empty or finished, so without the
list the venue vanished from the site (Dec 21, 2026).
"""
from __future__ import annotations

import re
from datetime import date
from typing import Iterable
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from dateutil import parser as du

from ..base import Event
from ..utils.dateparse import now_utc_iso, to_la_iso
from ..utils.event_id import event_id
from ._rendered import RenderedScraper

_RUN = re.compile(r"(\d{1,2})\.(\d{1,2})(?:\.(\d{4}))?\s*[-–—]\s*(\d{1,2})\.(\d{1,2})\.(\d{4})")
_TIME = re.compile(r"(\d{1,2})(?::(\d{2}))?\s*([AP])M", re.I)


def _clean(title: str) -> str:
    return re.sub(r"\s+", " ", title).strip()


def _season(soup) -> Iterable[tuple[str, date, date, str, str | None]]:
    """(title, first day, last day, url, image) for each show in the season list."""
    for card in soup.select(".show-teaser-large-screen-notouch"):
        t, link, img = card.select_one(".show-teaser-title"), card.select_one("a[href]"), card.find("img")
        m = _RUN.search(card.get_text(" ", strip=True))
        if not t or not link or not m:
            continue
        m1, d1, y1, m2, d2, y2 = m.groups()
        first_md, last_md, last_year = (int(m1), int(d1)), (int(m2), int(d2)), int(y2)
        # "12.10 – 01.17.2027": the year printed belongs to the last day.
        first_year = int(y1) if y1 else last_year - (first_md > last_md)
        try:
            first, last = date(first_year, *first_md), date(last_year, *last_md)
        except ValueError:
            continue
        src = img.get("src") if img else None
        base = Scraper.events_url
        yield (_clean(t.get_text(" ")), first, last, urljoin(base, link["href"]),
               urljoin(base, src) if src else None)


class Scraper(RenderedScraper):
    venue_id = "geffen_playhouse"
    events_url = "https://www.geffenplayhouse.org/tickets/"
    source_label = "geffenplayhouse.org"
    default_event_type = "performance"

    def custom_parse(self, html: str, base_url: str) -> Iterable[Event]:
        soup = BeautifulSoup(html, "lxml")
        seen = set()
        grid_days = []
        for el in soup.select("h3.day-number span.visuallyhidden"):
            try:
                grid_days.append(du.parse(el.get_text(strip=True)).date())
            except (ValueError, OverflowError):
                continue
        from_list = set()
        for title, first, last, url, image in _season(soup):
            if grid_days and last <= max(grid_days):
                continue                    # the grid has every remaining showtime
            from_list.add(title.casefold())
            start = first.isoformat()
            yield Event(
                id=event_id(self.venue_id, start, title), venue_id=self.venue_id,
                title=title, description="", event_type="performance",
                start=start, end=last.isoformat(), all_day=True,
                url=url, image=image,
                source=self.source_label, scraped_at=now_utc_iso(),
            )
        for h3 in soup.select("h3.day-number"):
            day_el = h3.select_one("span.visuallyhidden")
            if not day_el:
                continue
            try:
                day = du.parse(day_el.get_text(strip=True)).date().isoformat()
            except (ValueError, OverflowError):
                continue
            # Only this day's own performance blocks (siblings of its heading).
            for block in h3.find_next_siblings("div", class_="calendar-super-day"):
                t = block.select_one("h4.performance-title")
                if not t:
                    continue
                title = _clean(t.get_text(" "))
                if title.casefold() in from_list:
                    continue
                for show in block.select("a.performance-showtime") or [None]:
                    start = day
                    m = _TIME.search(show.get_text(strip=True)) if show else None
                    if m:
                        h = int(m.group(1)) % 12 + (12 if m.group(3).upper() == "P" else 0)
                        start = to_la_iso(f"{day}T{h:02d}:{int(m.group(2) or 0):02d}:00")
                    if (title, start) in seen:
                        continue
                    seen.add((title, start))
                    yield Event(
                        id=event_id(self.venue_id, start, title), venue_id=self.venue_id,
                        title=title, description="", event_type="performance",
                        start=start, end=None, all_day="T" not in start,
                        url=self.events_url, image=None,
                        source=self.source_label, scraped_at=now_utc_iso(),
                    )
