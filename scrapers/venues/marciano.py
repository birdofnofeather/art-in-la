"""Marciano Art Foundation — WordPress with schema.org exhibition markup."""
from __future__ import annotations

import re
from typing import Iterable

from bs4 import BeautifulSoup

from ..base import BaseScraper, Event
from ..utils.http import get
from ..utils.event_id import event_id
from ..utils.dateparse import now_utc_iso, to_la_iso
from ..utils.event_type import infer as infer_type

BASE = "https://marcianoartfoundation.org"


class Scraper(BaseScraper):
    venue_id = "marciano"
    events_url = f"{BASE}/exhibitions"
    source_label = "marcianoartfoundation.org"
    drop_exhibitions = False  # we want exhibitions

    def _strategy_wp_tribe(self): return iter([])
    def _strategy_ical(self): return iter([])
    def _strategy_jsonld(self): return iter([])
    def _strategy_feed(self): return iter([])

    programs_url = f"{BASE}/events/"

    def _strategy_custom(self) -> Iterable[Event]:
        resp = get(self.events_url)
        if resp and resp.ok:
            yield from self.custom_parse(resp.text, resp.url)
        # Talks, concerts and screenings (added Dec 2026: MAF reopened with a
        # public program, and the exhibitions page does not list it).
        resp = get(self.programs_url)
        if resp and resp.ok:
            yield from self.parse_programs(resp.text)

    def parse_programs(self, html: str) -> Iterable[Event]:
        """/events/: div.event-listing__item with schema.org startDate
        (content="YYYY-MM-DD") and a visible "| 7PM" time when one is set."""
        soup = BeautifulSoup(html, "lxml")
        # The page keeps every past event back to 2025; read only recent and
        # upcoming ones, so the first run does not flood the archive.
        from datetime import date, timedelta
        cutoff = (date.today() - timedelta(days=7)).isoformat()
        for item in soup.select(".event-listing__item"):
            title_el = item.select_one(".event-listing__title a")
            date_el = item.find(itemprop="startDate")
            day = date_el.get("content") if date_el else None
            if not title_el or not day or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", day):
                continue
            if day < cutoff:
                continue
            title = title_el.get_text(" ", strip=True)
            url = title_el.get("href") or self.programs_url
            m = re.search(r"\|\s*(\d{1,2}(?::\d{2})?\s*[AP]M)", date_el.get_text(" ", strip=True), re.I)
            start = to_la_iso(f"{day} {m.group(1)}") if m else day
            desc_el = item.select_one(".event-listing__summary")
            desc = desc_el.get_text(" ", strip=True) if desc_el else ""
            img_el = item.find("img")
            yield Event(
                id=event_id(self.venue_id, start, title),
                venue_id=self.venue_id,
                title=title,
                description=desc[:800],
                event_type=infer_type(title, desc),
                start=start,
                end=None,
                all_day=not m,
                url=url,
                image=img_el.get("src") if img_el else None,
                source=self.source_label,
                scraped_at=now_utc_iso(),
            )

    def custom_parse(self, html: str, base_url: str) -> Iterable[Event]:
        soup = BeautifulSoup(html, "lxml")
        # Each exhibition is in div.exhibition-listing__wrapper with schema.org markup
        wrappers = soup.select(".exhibition-listing__wrapper")
        for wrapper in wrappers:
            title_el = wrapper.select_one(".exhibition-listing__title a")
            if not title_el:
                continue
            title = title_el.get_text(strip=True)
            url = title_el.get("href") or ""
            if url and not url.startswith("http"):
                url = BASE + url

            # Dates via itemprop content attributes
            start_el = wrapper.find(itemprop="startDate")
            end_el = wrapper.find(itemprop="endDate")
            start = start_el.get("content") if start_el else None
            end = end_el.get("content") if end_el else None
            if start:
                start = f"{start}T00:00:00-07:00"
            if end:
                end = f"{end}T00:00:00-07:00"

            desc_el = wrapper.select_one(".exhibition-listing__summary")
            desc = desc_el.get_text(strip=True) if desc_el else ""

            img_el = wrapper.find("img")
            image = img_el.get("src") if img_el else None

            yield Event(
                id=event_id(self.venue_id, start, title + "::exh"),
                venue_id=self.venue_id,
                title=title,
                description=desc[:800],
                event_type="exhibition",
                start=start,
                end=end,
                all_day=True,
                url=url,
                image=image,
                source=self.source_label,
                scraped_at=now_utc_iso(),
            )
