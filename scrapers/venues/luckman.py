"""Luckman Gallery / Luckman Fine Arts Complex at Cal State LA.

The LLM reader reads the events page. The site's RSS feed must NOT be used:
its dates are when each post was published, not when the event takes place.
On days the feed answered, it replaced the real 2027 shows with "events" on
past publication dates, and the venue vanished from the site (Dec 22, 2026).
"""
from ..base import BaseScraper


class Scraper(BaseScraper):
    venue_id = "luckman"
    events_url = "https://theluckman.org/events/"
    source_label = "theluckman.org"
