"""What broke on January 1, 2027: dates printed without a year, read as this year's."""
from datetime import date

import pytest
from bs4 import BeautifulSoup

from scrapers import repair_plan
from scrapers.monitor import count_future_dates_in_soup
from scrapers.utils import dateparse, generic_listing
from scrapers.utils.dateparse import recent_or_soon
from scrapers.venues import laband, lacma, las_fotos_project

JAN_1 = date(2027, 1, 1)


@pytest.fixture
def new_year(monkeypatch):
    monkeypatch.setattr(dateparse, "la_today", lambda: JAN_1)


@pytest.mark.parametrize("month, day, weekday, expected", [
    (9, 26, 5, date(2026, 9, 26)),       # a Saturday in 2026, not in 2027
    (1, 22, 4, date(2027, 1, 22)),
    (12, 5, None, date(2026, 12, 5)),    # last month, not eleven months ahead
    (3, 20, None, date(2027, 3, 20)),    # soon: upcoming
    (2, 29, None, None),
])
def test_recent_or_soon(month, day, weekday, expected):
    assert recent_or_soon(month, day, weekday, today=JAN_1) == expected


def test_laband_uses_the_printed_weekday(new_year):
    html = """<div class="feature"><h3 class="feature__title">Artist-led Tour</h3>
      <div class="feature__heading">Wed. Oct. 28 2–3 p.m. Laband Art Gallery</div></div>"""
    [ev] = laband.Scraper().custom_parse(html, "")
    assert ev.start == "2026-10-28T14:00:00-07:00"


def test_las_fotos_uses_the_date_that_has_a_year(new_year):
    html = """<article><span>Dec</span> <span>5</span><h1>LFP's Posada 2026</h1>
      <p>Saturday, December 5, 2026</p><p>6:00 PM</p></article>"""
    [ev] = las_fotos_project.Scraper().custom_parse(html, "")
    assert ev.start == "2026-12-05T18:00:00-08:00"


def _card(title, day):
    return f'<div><h3><a href="/{title}">{title}</a></h3><p>{day}</p></div>'


def test_generic_reader_does_not_push_finished_shows_a_year_ahead():
    html = "<main>" + _card("Holiday Ticket Offer", "December 17") \
        + _card("Autumn Dance Night", "October 9") + _card("Winter Concert", "January 22") + "</main>"
    got = generic_listing.extract(html, "https://v.org/", JAN_1)
    assert [(i["title"], i["start"]) for i in got] == [("Winter Concert", date(2027, 1, 22))]


def test_generic_reader_skips_the_archive_block():
    html = ("<main><section><div><h3>Current</h3>" + _card("Seed Exchange Day", "January 30") + "</div>"
            "<div><h3>Archive</h3>" + _card("Seed Saving Workshop", "April 11") + "</div></section></main>")
    got = generic_listing.extract(html, "https://v.org/", JAN_1)
    assert [i["title"] for i in got] == ["Seed Exchange Day"]


def test_a_finished_season_is_not_counted_as_upcoming():
    """Grand Performances turned red: each past show prints 'Aug 29' and 'August 29, 2026'."""
    html = """<main><p>Aug 29</p><p>Saturday, August 29, 2026</p>
      <p>Mar 6</p><p>Friday, March 6, 2026</p>
      <p>October 17</p>
      <p>Jan 23</p><p>Saturday, January 23, 2027</p><p>February 9</p></main>"""
    # Only January 23, 2027 and the bare, near February 9 are upcoming.
    assert count_future_dates_in_soup(BeautifulSoup(html, "lxml"), JAN_1) == 2


def test_lacma_exhibitions_are_read_from_their_cards():
    def card(slug, title, dates):
        return (f'<article><a href="/art/exhibition/{slug}"></a><h3>{title}</h3>'
                f'<p>{dates} | Resnick Pavilion</p></article>')
    html = (card("a", "The Brockman Gallery: Los Angeles, 1967–1990", "Oct 18, 2026–Jan 24, 2027") * 2
            + card("b", "EJ Hill", "Dec 20, 2026–Fall 2027")
            + card("c", "Winter Show", "Nov 20–Jan 10, 2027") + card("d", "Urban Light", "Ongoing"))
    got = lacma.Scraper().custom_parse_exhibitions(html, "https://www.lacma.org/art/exhibitions/current")
    assert [(e.title, e.start, e.end) for e in got] == [
        ("The Brockman Gallery: Los Angeles, 1967–1990", "2026-10-18", "2027-01-24"),
        ("EJ Hill", "2026-12-20", "2027-12-31"),
        ("Winter Show", "2026-11-20", "2027-01-10"),
    ]


def test_repair_skips_a_venue_that_is_quiet_for_a_known_reason(monkeypatch):
    silent = {"zero_streak": 30, "last_success": "2026-12-01"}
    files = {"health.json": {"corita_art_center": silent, "lacma": {**silent, "zero_streak": 5}},
             "venues.json": [{"id": "corita_art_center", "no_dated_listings": "Weekly tour only."},
                             {"id": "lacma"}]}
    monkeypatch.setattr(repair_plan, "_load", lambda p, default: files.get(p.name, default))
    monkeypatch.setenv("ANTHROPIC_API_KEY", "x")
    assert repair_plan.decide(JAN_1)["venue"] == "lacma"
