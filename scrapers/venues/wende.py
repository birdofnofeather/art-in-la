"""Wende Museum — WordPress with The Events Calendar (Tribe) plugin.

Events come from the Tribe feed. Exhibitions are not in that feed: they are a
custom "exhibition" post type shown as cards on /exhibitions/ (Current and
Upcoming; past shows live on a separate page). The cards only give a month
range ("Sep 2026-Jan 2027"), so each card's own page is read for the exact
dates ("September 5, 2026 to January 31, 2027"). Before Dec 2026 nothing
read this page, so the Wende never showed an exhibition.
"""
from __future__ import annotations

import re
from typing import Iterable
from urllib.parse import urljoin

from bs4 import BeautifulSoup
from dateutil import parser as dparser

from ..base import BaseScraper, Event
from ..utils.dateparse import now_utc_iso
from ..utils.event_id import event_id
from ..utils.http import get

_MONTHS = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)[a-z]*\.?"
# "September 5, 2026 to January 31, 2027" / "September 5 – January 31, 2027"
_RANGE = re.compile(
    rf"({_MONTHS}\s+\d{{1,2}}(?:,\s*\d{{4}})?)\s*(?:to|–|—|-)\s*"
    rf"({_MONTHS}\s+\d{{1,2}},?\s*\d{{4}})", re.I)
_SINGLE = re.compile(rf"({_MONTHS}\s+\d{{1,2}},\s*\d{{4}})", re.I)


def parse_exact_range(text: str) -> tuple[str | None, str | None]:
    """'September 5, 2026 to January 31, 2027' -> ('2026-09-05', '2027-01-31')."""
    text = re.sub(r"\s+", " ", text or "")
    try:
        m = _RANGE.search(text)
        if m:
            end = dparser.parse(m.group(2)).date()
            start_s = m.group(1)
            if re.search(r"\d{4}", start_s):
                start = dparser.parse(start_s).date()
            else:
                start = dparser.parse(f"{start_s}, {end.year}").date()
                if start > end:
                    start = start.replace(year=end.year - 1)
            return start.isoformat(), end.isoformat()
        m = _SINGLE.search(text)
        if m:
            return dparser.parse(m.group(1)).date().isoformat(), None
    except (ValueError, OverflowError):
        pass
    return None, None


def listing_cards(html: str, base_url: str) -> list[dict]:
    """Exhibition cards on /exhibitions/: title, link, excerpt, image."""
    soup = BeautifulSoup(html, "lxml")
    cards, seen = [], set()
    for box in soup.select(".hero-slider__item, article"):
        title_el = box.select_one(".title")
        link = box.select_one("a[href*='/exhibition/']")
        if not title_el or not link:
            continue
        url = urljoin(base_url, link["href"])
        if url in seen:
            continue
        seen.add(url)
        img = box.select_one("img")
        excerpt = box.select_one(".excerpt")
        cards.append({
            "title": title_el.get_text(" ", strip=True),
            "url": url,
            "description": excerpt.get_text(" ", strip=True) if excerpt else "",
            "image": (img.get("data-src") or img.get("src")) if img else None,
        })
    return cards


class Scraper(BaseScraper):
    venue_id = "wende"
    events_url = "https://www.wendemuseum.org/events"
    exhibitions_url = "https://wendemuseum.org/exhibitions/"
    source_label = "wendemuseum.org"

    def custom_parse_exhibitions(self, html: str, base_url: str) -> Iterable[Event]:
        for card in listing_cards(html, base_url):
            detail = get(card["url"])
            if detail is None or not detail.ok:
                continue
            page = BeautifulSoup(detail.text, "lxml")
            for tag in page(["script", "style", "nav", "header", "footer"]):
                tag.decompose()
            start, end = parse_exact_range(page.get_text(" ", strip=True))
            if not start:
                continue  # never invent a day from the card's month range
            yield Event(
                id=event_id(self.venue_id, start, card["title"]),
                venue_id=self.venue_id,
                title=card["title"],
                description=card["description"][:800],
                event_type="exhibition",
                start=start,
                end=end,
                all_day=True,
                url=card["url"],
                image=card["image"],
                source=self.source_label,
                scraped_at=now_utc_iso(),
            )
