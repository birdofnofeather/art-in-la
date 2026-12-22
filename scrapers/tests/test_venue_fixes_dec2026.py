"""Venue-health fixes from the December 2026 review of the status page."""
from scrapers import monitor
from scrapers.monitor import YELLOW, assess, assess_venue


# ── "Website down" for venues that were never probed ───────────────────────

def test_a_venue_without_an_events_url_is_probed_at_its_scrapers_page(monkeypatch):
    """CalArts, LA Plaza, SCI-Arc and others have no events_url in venues.json.
    They were probed with None, which reads as "website down", every day."""
    seen = []

    def fake_count(url):
        seen.append(url)
        return 4

    monkeypatch.setattr(monitor, "count_future_dates_on_page", fake_count)
    venues = [{"id": "calarts"}, {"id": "nowhere"}]
    report = assess([], health={}, venues=venues, expectations={}, probe=True,
                    scraped_ids=["calarts", "nowhere"], harvested={},
                    probe_urls={"calarts": "https://calarts.edu/events"})
    rows = {r["venue_id"]: r for r in report["venues"]}
    assert seen == ["https://calarts.edu/events"]
    assert rows["calarts"]["unreachable"] is False
    assert rows["nowhere"]["unreachable"] is False  # nothing to probe is not "down"


# ── Open venues whose websites list no dates ──────────────────────────────

def test_a_venue_with_no_dated_listings_is_not_called_never_read():
    r = assess_venue("the_mistake_room", produced=[], published=[],
                     health={"zero_streak": 43, "last_success": None},
                     expectation={}, dates_on_page=0,
                     no_dated_listings="Open by appointment only.")
    assert r["uncovered"] is False
    assert r["verdict"] == YELLOW
    assert r["reasons"] == []
    assert r["no_dated_listings"] == "Open by appointment only."


def test_the_note_stops_counting_once_the_venue_posts_dates():
    ev = {"id": "x", "venue_id": "iamla", "title": "Talk", "event_type": "lecture",
          "start": "2027-01-10"}
    r = assess_venue("iamla", produced=[ev], published=[ev], health={},
                     expectation={}, dates_on_page=1,
                     no_dated_listings="Programs announced by newsletter.")
    assert r["no_dated_listings"] is None


# ── New readers ───────────────────────────────────────────────────────────

TAM_UPCOMING = """
<h1>UPCOMING EXHIBITIONS</h1><h1>COMING IN 2027</h1>
<h3>January 16 - February 27, 2027</h3>
<h3>Opening Reception: Saturday, January 16, 6 - 8 P.M.</h3>
<h3>MAIN GALLERY: DEFENDING ETHICAL INTEGRITY, PART II:&nbsp;EXILE</h3>
<h2>GALLERY 2:&nbsp;On The Move - Federico Uribe</h2>
<h3>March 27 - May 08</h3>
<h2>Main Gallery: Eat The Stars</h2>
<h3>LOCATION</h3><h2>MAIN GALLERY: Not A Show</h2>
"""


def test_torrance_reads_the_year_ahead():
    from scrapers.venues.torrance_art_museum import Scraper
    got = [(e.start[:10], e.end[:10], e.title) for e in Scraper().parse_upcoming(TAM_UPCOMING)]
    assert got == [
        ("2027-01-16", "2027-02-27", "DEFENDING ETHICAL INTEGRITY, PART II: EXILE"),
        ("2027-01-16", "2027-02-27", "On The Move - Federico Uribe"),
        ("2027-03-27", "2027-05-08", "Eat The Stars"),
    ]


MAF_EVENTS = """
<div class="event-listing__item" itemscope>
 <div class="event-listing__date" itemprop="startDate" content="2099-12-14">
  December 14, 2099 <span> | </span> 7PM</div>
 <div class="event-listing__title"><a href="https://marcianoartfoundation.org/event/canto/">Canto Ostinato</a></div>
 <div class="event-listing__summary"><p>Two live performances.</p></div>
</div>
<div class="event-listing__item" itemscope>
 <div class="event-listing__date" itemprop="startDate" content="2025-01-18">January 18, 2025</div>
 <div class="event-listing__title"><a href="https://marcianoartfoundation.org/event/old/">Old</a></div>
</div>
<div class="event-listing__item"></div>
"""


def test_marciano_reads_its_public_program_and_skips_old_events():
    from scrapers.venues.marciano import Scraper
    got = list(Scraper().parse_programs(MAF_EVENTS))
    assert [e.title for e in got] == ["Canto Ostinato"]
    assert got[0].start.startswith("2099-12-14T19:00")
    assert got[0].all_day is False


def test_wende_reads_exact_exhibition_dates_only():
    from scrapers.venues.wende import parse_exact_range
    assert parse_exact_range("On view September 5, 2026 to January 31, 2027") == ("2026-09-05", "2027-01-31")
    assert parse_exact_range("Opening this spring") == (None, None)


# ── Firewall challenge pages and publish-date feeds ───────────────────────

def test_a_202_challenge_page_is_blocked_not_an_empty_calendar(monkeypatch):
    class Resp:
        ok = True
        text = "<html><body>checking</body></html>"

        def __init__(self, code):
            self.status_code = code

    monkeypatch.setattr(monitor, "get", lambda url: Resp(202))
    assert monitor.count_future_dates_on_page("https://v.org/events") is None
    monkeypatch.setattr(monitor, "get", lambda url: Resp(200))
    assert monitor.count_future_dates_on_page("https://v.org/events") == 0


def test_luckman_does_not_read_publish_dates_from_its_feed():
    from scrapers.venues.luckman import Scraper
    assert list(Scraper()._strategy_feed()) == []
