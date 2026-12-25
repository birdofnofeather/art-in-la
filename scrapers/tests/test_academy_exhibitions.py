"""Academy Museum: exhibitions come from its own exhibitions pages (Dec 2026).

The site showed 0 exhibitions while the museum listed 18, because the programs
feed the scraper reads no longer includes them.
"""
from types import SimpleNamespace

import scrapers.venues.academy_museum as academy


def _card(slug, title, run):
    return f"""
    <div class="ExhibitionCard__CardWrapper-x">
      <a href="/exhibitions/{slug}"><div><img alt=""
        src="/_next/image?url=https%3A%2F%2Fimages.ctfassets.net%2F{slug}.jpg&amp;w=1920"/></div></a>
      <div class="ExhibitionCard__CopyWrapper-x">
        <a href="/exhibitions/{slug}"><h5 class="Heading5"><p>{title}</p></h5></a></div>
      <p class="Label1 ExhibitionCard__RunTime-x">{run}</p>
    </div>"""


CURRENT = "<div>" + "".join([
    _card("the-horror-show", "<i>The Horror Show</i>", "September 26, 2026–July 25, 2027 "),
    _card("godfather", "<i>The Godfather </i>Photo Experience", "September 1, 2023–April 4, 2027"),
    _card("oscars", "Oscars", "Ongoing"),
    _card("the-horror-show", "<i>The Horror Show</i>", "September 26, 2026–July 25, 2027"),
]) + "</div>"
UPCOMING = "<div>" + _card("next", "Next Show", "March 6–May 2, 2027") + "</div>"
BASE = "https://www.academymuseum.org/exhibitions/current"


def _shows(monkeypatch, upcoming):
    monkeypatch.setattr(academy, "get", lambda url: upcoming)
    scraper = academy.Scraper()
    return scraper._postprocess(list(scraper.custom_parse_exhibitions(CURRENT, BASE)))


def test_dated_shows_are_read_once_from_both_pages(monkeypatch):
    page = SimpleNamespace(ok=True, text=UPCOMING, url=BASE.replace("current", "upcoming"))
    shows = _shows(monkeypatch, page)
    # "Ongoing" has no dates, and the multi-year display counts as permanent.
    assert [(s.title, s.start, s.end) for s in shows] == [
        ("The Horror Show", "2026-09-26", "2027-07-25"),
        ("Next Show", "2027-03-06", "2027-05-02"),
    ]
    assert all(s.event_type == "exhibition" for s in shows)
    assert shows[0].url == "https://www.academymuseum.org/exhibitions/the-horror-show"
    assert shows[0].image == "https://images.ctfassets.net/the-horror-show.jpg"


def test_the_current_page_is_enough_when_the_upcoming_page_fails(monkeypatch):
    assert [s.title for s in _shows(monkeypatch, None)] == ["The Horror Show"]


def test_a_run_across_new_year_with_one_printed_year():
    assert academy._parse_run("December 12–January 9, 2027") == ("2026-12-12", "2027-01-09")
    # The museum sometimes leaves out the comma before the year.
    assert academy._parse_run("Sep 25, 2027–July 23 2028") == ("2027-09-25", "2028-07-23")
    assert academy._parse_run("Opens Spring 2027") is None
