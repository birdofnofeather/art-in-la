"""The Wallis season page reader, checked against a trimmed real snapshot."""
from datetime import date
from pathlib import Path

from scrapers.venues.the_wallis import parse_show_cards

FIXTURE = Path(__file__).parent / "fixtures" / "the_wallis_season.html"


def _events():
    html = FIXTURE.read_text()
    return {e.url.rsplit("/", 1)[1]: e for e in parse_show_cards(
        html, "https://thewallis.org/season2627", "the_wallis", "thewallis.org",
        today=date(2026, 12, 13))}


def test_reads_each_dated_card_once():
    evs = _events()
    assert set(evs) == {"gallim", "screening-the-audience",
                        "la-opera-sondra-radvanovsky", "contra-tiempo-azucar"}


def test_a_card_with_no_date_is_skipped_not_invented():
    assert "national-theatre-in-america-the-wallis" not in _events()


def test_run_dates_titles_and_types():
    evs = _events()
    g = evs["gallim"]
    assert (g.start, g.end, g.all_day) == ("2027-04-01", "2027-04-03", True)
    assert g.title == "Gallim" and g.event_type == "performance"
    assert evs["screening-the-audience"].event_type == "screening"
    assert evs["la-opera-sondra-radvanovsky"].title == "LA Opera: Sondra Radvanovsky"
    assert evs["la-opera-sondra-radvanovsky"].end is None
