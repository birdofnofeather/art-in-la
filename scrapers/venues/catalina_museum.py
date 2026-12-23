"""Catalina Island Museum for Art & History — rendered "List View" calendar.

The calendar (a Speak CMS widget) is built by JavaScript, and its default
view shows only the current month. Its List View takes a date range in the
address, so we ask for today through the next four months.

Markup (Dec 2026 snapshot from GitHub's runners):
  div.CalendarListEvent
    div.CalendarListEvent__date_time  p  "January 09, 2027"
    div.CalendarListEvent__title      "Vision Board Workshop with Fabi"
    div.CalendarListEvent__description
    a[href^="/calendar/event/"]       the event's own page
    img.EventFeaturedImage
The time is inside an HTML comment (the site hides it), so events are
published date-only rather than with a time the page does not show.

Before Dec 2026 nobody read this venue: the whole page sits inside an ASP.NET
<form>, which the LLM reader stripped as page furniture, leaving no text.
"""
from __future__ import annotations

from datetime import date, timedelta
from typing import Iterable
from urllib.parse import urljoin

from bs4 import BeautifulSoup

from ..base import Event
from ..utils.dateparse import now_utc_iso
from ..utils.event_id import event_id
from ..utils.generic_listing import parse_dates
from ..utils.render import render_page
from ._rendered import RenderedScraper

CAL = "cal-377615"
DAYS_AHEAD = 120
MAX_PAGES = 5


def list_url(start: date, days: int = DAYS_AHEAD, page: int = 1) -> str:
    end = start + timedelta(days=days)
    return (f"https://www.catalinamuseum.org/calendar?{CAL}-endDate={end.isoformat()}"
            f"&{CAL}-page={page}&{CAL}-startDate={start.isoformat()}")


class Scraper(RenderedScraper):
    venue_id = "catalina_museum"
    events_url = "https://www.catalinamuseum.org/calendar"
    source_label = "catalinamuseum.org"

    def _strategy_custom(self) -> Iterable[Event]:
        today = date.today()
        seen: set = set()
        for page in range(1, MAX_PAGES + 1):
            url = list_url(today, page=page)
            html = render_page(url)
            if not html:
                return
            got = [e for e in self.custom_parse(html, url) if e.id not in seen]
            if not got:
                return
            for e in got:
                seen.add(e.id)
                yield e
            if not _has_more(html):
                return

    def custom_parse(self, html: str, base_url: str) -> Iterable[Event]:
        soup = BeautifulSoup(html, "lxml")
        today = date.today()
        for card in soup.select("div.CalendarListEvent"):
            head = card.select_one(".CalendarListEvent__title")
            when = card.select_one(".CalendarListEvent__date_time")
            if not head or not when:
                continue
            title = head.get_text(" ", strip=True)
            got = parse_dates(when.get_text(" ", strip=True), today)
            if not title or not got:
                continue
            start_d, end_d, _ = got
            a = card.select_one('a[href*="/calendar/event/"]')
            img = card.select_one("img[src]")
            desc = card.select_one(".CalendarListEvent__description")
            start = start_d.isoformat()
            end = end_d.isoformat() if end_d and end_d != start_d else None
            yield Event(
                id=event_id(self.venue_id, start, title), venue_id=self.venue_id,
                title=title,
                description=desc.get_text(" ", strip=True) if desc else "",
                event_type=self.default_event_type,
                start=start, end=end, all_day=True,
                url=urljoin(self.events_url, a["href"]) if a else self.events_url,
                image=urljoin(self.events_url, img["src"]) if img else None,
                source=self.source_label, scraped_at=now_utc_iso(),
            )


def _has_more(html: str) -> bool:
    """'Viewing 1-10 of 14 Events' → True while the last shown < the total."""
    import re
    m = re.search(r"Viewing\s+\d+\s*-\s*(\d+)\s+of\s+(\d+)", BeautifulSoup(html, "lxml").get_text(" "))
    return bool(m) and int(m.group(1)) < int(m.group(2))
