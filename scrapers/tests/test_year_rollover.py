"""Calendars that print no year, read in December and January."""
from datetime import date

import pytest

from scrapers.run_all import drop_misdated
from scrapers.utils import dateparse
from scrapers.utils.dateparse import infer_years
from scrapers.utils.runs import collapse_runs
from scrapers.venues import calarts, geffen_playhouse, redcat

DEC = date(2026, 12, 21)
JAN = date(2027, 1, 5)


@pytest.fixture
def december(monkeypatch):
    monkeypatch.setattr(dateparse, "la_today", lambda: DEC)


@pytest.mark.parametrize("start,end,today,expected", [
    ((1, 22), None, DEC, (date(2027, 1, 22), None)),
    ((12, 12), None, DEC, (date(2026, 12, 12), None)),
    ((12, 12), None, JAN, (date(2026, 12, 12), None)),
    ((4, 24), (6, 27), DEC, (date(2027, 4, 24), date(2027, 6, 27))),
    ((9, 19), (1, 10), DEC, (date(2026, 9, 19), date(2027, 1, 10))),
    ((9, 19), (1, 10), JAN, (date(2026, 9, 19), date(2027, 1, 10))),
    ((2, 29), None, date(2027, 12, 1), (date(2028, 2, 29), None)),
])
def test_infer_years(start, end, today, expected):
    assert infer_years(start, end, today) == expected


# ── REDCAT ────────────────────────────────────────────────────────────────

def _card(href, *parts):
    return f'<a class="event-card-stacked" href="{href}">' + "".join(
        f"<span>{p}</span>" for p in parts) + "</a>"


PAGE_1 = (_card("/events/paisley-rekdal", "Jan 22", "Talk", "Talk", "Paisley Rekdal")
          + _card("/events/winter-exhibition-2027", "Jan 23 - Apr 4", "Art", "Art", "Haena Yoo / Star Feliz")
          + _card("/events/lesson", "Feb 18 - Feb 27", "Multiple", "Multiple", "The Lesson", "Perfume Genius")
          + '<a class="pager__link" href="?page=1">2</a>'
          + '<a class="pager__link flex" rel="next" href="?page=1">Next</a>')
PAGE_2 = (_card("/events/water-and-stone", "Apr 24 - Jun 27", "Multiple", "Multiple", "Water and Stone")
          + _card("/events/showcase", "May 6, 7 & 8", "Film", "Film", "Film Showcase")
          + '<a class="pager__link" rel="prev" href="?page=0">Previous</a>')


def test_redcat_reads_every_page_with_the_right_year(december, monkeypatch):
    class Resp:
        ok = True

        def __init__(self, url, text):
            self.url, self.text = url, text

    def fake_get(url, **kw):
        if url == "https://www.redcat.org/events":
            return Resp(url, PAGE_1)
        if url == "https://www.redcat.org/events?page=1":
            return Resp(url, PAGE_2)
        return Resp(url, "<p>TIME 8 PM</p>")

    monkeypatch.setattr(redcat, "get", fake_get)
    got = [(e.title, e.event_type, e.start[:10], e.end) for e in redcat.Scraper()._strategy_custom()]
    assert got == [
        ("Paisley Rekdal", "talk", "2027-01-22", None),
        ("Haena Yoo / Star Feliz", "exhibition", "2027-01-23", "2027-04-04"),
        ("The Lesson — Perfume Genius", "performance", "2027-02-18", "2027-02-27"),
        ("Water and Stone", "exhibition", "2027-04-24", "2027-06-27"),
        ("Film Showcase", "screening", "2027-05-06", None),
        ("Film Showcase", "screening", "2027-05-07", None),
        ("Film Showcase", "screening", "2027-05-08", None),
    ]


def test_redcat_keeps_a_printed_year(december):
    assert redcat._parse_range("Sep 5 - Dec 20, 2026")[:2] == (date(2026, 9, 5), date(2026, 12, 20))


# ── CalArts ───────────────────────────────────────────────────────────────

def test_calarts_january_events_are_next_year(december):
    assert calarts._parse_calarts_date("Fri, Jan 15 / 8:00 PM - 9:30 PM") == (
        "January 15, 2027 08:00 PM", None)
    assert calarts._parse_calarts_date("Sat, Nov 14 / 3:00 PM - Sun, Jan 10 / 6:00 PM") == (
        "November 14, 2026 03:00 PM", "January 10, 2027 06:00 PM")


def test_calarts_llm_reader_leaves_redcat_shows_to_redcat(monkeypatch):
    from scrapers.base import BaseScraper, Event

    def ev(url):
        return Event(id=url, venue_id="calarts", title="x", description="",
                     event_type="other", start="2027-01-28", end=None, all_day=True,
                     url=url, image=None, source="", scraped_at="")

    monkeypatch.setattr(BaseScraper, "_strategy_llm", lambda self: iter(
        [ev("https://www.redcat.org/events/last-tape"), ev("https://calarts.edu/a")]))
    assert [e.url for e in calarts.Scraper()._strategy_llm()] == ["https://calarts.edu/a"]


# ── Geffen Playhouse ──────────────────────────────────────────────────────

def _teaser(slug, title, dates):
    return (f'<div class="show-teaser-large-screen-notouch"><a href="/shows/{slug}/">'
            f'<img src="//cdn.example/{slug}.jpg"><h2 class="show-teaser-title">{title}</h2>'
            f"<p>{dates}</p></a></div>")


def _day(label, title, *times):
    shows = "".join(f'<a class="performance-showtime" href="#">{t}</a>' for t in times)
    return (f'<li><h3 class="day-number"><span class="visuallyhidden">{label}</span></h3>'
            + (f'<div class="calendar-super-day"><h4 class="performance-title">{title}</h4>{shows}</div>'
               if times else "") + "</li>")


def test_geffen_lists_announced_shows_beyond_the_calendar_month():
    html = (_teaser("liberation", "Liberation", "01.27 – 02.28.2027")
            + _teaser("closing", "Closing \nCosts", "12.10 – 01.17.2027")
            + _teaser("purpose", "Purpose", "11.11 – 12.20.2026")
            + _day("Saturday, December 19, 2026", "Purpose", "2:00PM", "8:00PM")
            + _day("Sunday, December 20, 2026", "Purpose", "1:00PM")
            + _day("Thursday, December 31, 2026", "Closing Costs", "8:00PM"))
    evs = list(geffen_playhouse.Scraper().custom_parse(html, ""))
    assert [(e.title, e.start, e.end) for e in evs] == [
        ("Liberation", "2027-01-27", "2027-02-28"),
        ("Closing Costs", "2026-12-10", "2027-01-17"),
        ("Purpose", "2026-12-19T14:00:00-08:00", None),
        ("Purpose", "2026-12-19T20:00:00-08:00", None),
        ("Purpose", "2026-12-20T13:00:00-08:00", None),
    ]
    assert evs[0].url == "https://www.geffenplayhouse.org/shows/liberation/"
    assert evs[0].image == "https://cdn.example/liberation.jpg"
    run = collapse_runs([evs[0].to_dict()], {"geffen_playhouse"})[0]
    assert run["_run"] is True and run["recurrence_note"] == "Runs Jan 27 – Feb 28"


# ── Stored records with the wrong year ────────────────────────────────────

def _rec(start, scraped, url="https://v.org/e/a", venue="v"):
    return {"venue_id": venue, "url": url, "start": start, "scraped_at": scraped}


def test_a_record_stored_a_year_early_is_removed_once_corrected():
    fresh = [_rec("2027-01-22T20:00:00-08:00", "2026-12-21")]
    assert drop_misdated([_rec("2026-01-22T20:00:00-08:00", "2026-12-12")], fresh) == []


def test_real_history_is_never_removed():
    fresh = [_rec("2027-01-22", "2026-12-21")]
    history = [
        _rec("2026-01-22", "2026-01-20"),                          # annual event, seen in time
        _rec("2026-01-22", "2026-12-12", url="https://v.org/e/b"),  # another event
        _rec("2026-01-23", "2026-12-12"),                          # another day
        _rec("2026-01-22", "2026-12-12", venue="w"),               # another venue
        _rec(None, "2026-12-12"),
    ]
    assert drop_misdated(history, fresh) == history
