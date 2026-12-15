"""Human Resources Los Angeles — WordPress + The Events Calendar (Tribe) REST API.

Moved from humanresourcesla.com to h-r.la (checked Dec 2026)."""
from ..base import BaseScraper


class Scraper(BaseScraper):
    venue_id = "human_resources"
    events_url = "https://www.h-r.la/events/"
    source_label = "h-r.la"
    drop_exhibitions: bool = False
