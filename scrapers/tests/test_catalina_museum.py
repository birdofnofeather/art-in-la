"""Catalina Museum's calendar was never read (53 runs, Dec 2026).

The fixture is its List View, rendered on GitHub's runners (snapshot.yml,
Dec 23 2026), trimmed to the event cards.
"""
from datetime import date
from pathlib import Path

from scrapers.utils.llm_extract import page_text
from scrapers.venues.catalina_museum import Scraper, _has_more, list_url

HTML = (Path(__file__).parent / "fixtures" / "catalina_list.html").read_text()


def test_reads_every_event_card_date_only():
    events = list(Scraper().custom_parse(HTML, "https://www.catalinamuseum.org/calendar"))
    assert [(e.title, e.start) for e in events] == [
        ("Vision Board Workshop with Fabi", "2027-01-09"),
        ("Ceramics Workshop with Fabi", "2027-02-19"),
    ]
    assert all(e.all_day and e.end is None for e in events)
    # The time on this site sits inside an HTML comment: never published.
    assert all("T" not in e.start for e in events)
    assert events[0].url == "https://www.catalinamuseum.org/calendar/event/6607134"


def test_list_view_asks_for_the_months_ahead():
    url = list_url(date(2026, 12, 23))
    assert "startDate=2026-12-23" in url and "endDate=2027-04-22" in url


def test_paging_stops_on_the_last_page():
    assert _has_more(HTML) is False
    assert _has_more("<p>Viewing 1-10 of 14 Events</p>") is True


def test_a_page_wrapped_in_one_big_form_keeps_its_text():
    # ASP.NET wraps the whole page in <form id="aspnetForm">; the LLM reader
    # used to drop every <form>, so this venue's page read as empty.
    assert "Vision Board Workshop" in page_text(HTML)
    assert page_text("<body><p>Show</p><form><input> Sign up</form></body>") == "Show"
