"""The owner must hear about new breakage — once — and get a weekly summary.

Until Dec 2026 no alert ever reached the owner: the workflow lacked the
permission to post, and the failure was hidden. These tests pin down WHEN an
alert is sent, so it neither stays silent nor turns into daily noise.
"""
from datetime import date

from scrapers.alerts import decide

MONDAY = date(2026, 12, 14)
TUESDAY = date(2026, 12, 15)


def _status(red=(), yellow=(), uncovered=(), published=True):
    venues = [{"venue_id": v, "verdict": "red", "reasons": ["no events for 5 consecutive runs"]} for v in red]
    venues += [{"venue_id": v, "verdict": "yellow", "reasons": ["something"], "uncovered": v in uncovered}
               for v in yellow]
    return {"venues": venues, "published": published, "uncovered": list(uncovered),
            "unreachable": [], "totals": {"events": 400, "exhibitions": 100,
                                          "venues_producing": 80, "venues_checked": 110},
            "fleet_checks": {"blocking": ["event count fell 50%"] if not published else []}}


def test_a_newly_broken_venue_is_reported():
    action, body, state = decide(_status(red=["lacma"]), {}, TUESDAY)
    assert action == "notify"
    assert "lacma" in body and "Newly broken" in body
    assert state["red"] == ["lacma"]


def test_the_same_breakage_is_not_repeated_every_day():
    action, _, _ = decide(_status(red=["lacma"]), {"red": ["lacma"]}, TUESDAY)
    assert action == "none"


def test_a_second_venue_breaking_is_reported():
    action, body, _ = decide(_status(red=["lacma", "hammer"]), {"red": ["lacma"]}, TUESDAY)
    assert action == "notify" and "hammer" in body.split("Newly broken")[1]


def test_a_refused_publish_is_always_reported():
    action, body, _ = decide(_status(published=False), {"refused": True}, TUESDAY)
    assert action == "notify" and "refused to publish" in body


def test_monday_digest_lists_venues_we_have_never_read():
    st = _status(red=["lacma"], yellow=["the_wallis"], uncovered=["the_wallis"])
    action, body, state = decide(st, {"red": ["lacma"]}, MONDAY)
    assert action == "notify"
    assert "Weekly summary" in body and "the_wallis" in body or "Wallis" in body
    assert state["last_digest"] == MONDAY.isoformat()
    # ...and only once that Monday
    action2, _, _ = decide(st, state, MONDAY)
    assert action2 == "none"


def test_recovery_closes_the_alert():
    action, body, state = decide(_status(), {"red": ["lacma"]}, TUESDAY)
    assert action == "close" and "working again" in body
    assert state["red"] == []


def test_a_quiet_healthy_day_sends_nothing():
    assert decide(_status(), {}, TUESDAY)[0] == "none"


def _status_unreachable(unreachable, producing=()):
    st = _status(red=["lacma"])
    st["unreachable"] = list(unreachable)
    st["venues"] += [{"venue_id": v, "verdict": "yellow", "unreachable": True,
                      "events": 3 if v in producing else 0, "exhibitions": 0,
                      "reasons": []} for v in unreachable]
    return st


def test_a_one_run_outage_is_not_reported_as_sites_down():
    # Dec 21 2026: a short network outage made 14 sites look down in the one
    # run the Monday summary read.
    st = _status_unreachable(["amoca", "jaccc"])
    _, body, state = decide(st, {"red": ["lacma"]}, MONDAY)
    assert "down or blocked" not in body
    assert state["unreachable_streak"] == {"amoca": 1, "jaccc": 1}


def test_a_site_down_two_runs_running_is_reported():
    st = _status_unreachable(["esmoa", "norton_simon"], producing=["norton_simon"])
    _, body, _ = decide(st, {"red": ["lacma"],
                             "unreachable_streak": {"esmoa": 4, "norton_simon": 4}}, MONDAY)
    down = body.split("down or blocked us (1)")[1].split("\n")[0].lower()
    assert "esmoa" in down
    # Norton Simon is read through the headless browser: not "down".
    assert "norton" not in down


def test_an_alert_opened_by_the_weekly_summary_closes_when_all_is_well():
    # Issue #4 (Dec 21 2026) listed venues never read; no venue was red. It
    # stayed open after those venues were fixed.
    unread = _status(yellow=["mona"], uncovered=["mona"])
    action, _, state = decide(unread, {}, MONDAY)
    assert action == "notify" and state["alert_open"] is True
    action, _, state = decide(unread, state, TUESDAY)
    assert action == "none" and state["alert_open"] is True
    action, _, state = decide(_status(), state, TUESDAY)
    assert action == "close" and state["alert_open"] is False
    assert decide(_status(), state, TUESDAY)[0] == "none"


def test_a_state_file_from_before_alert_open_closes_once():
    action, _, state = decide(_status(), {"red": [], "last_digest": "2026-12-21"}, TUESDAY)
    assert action == "close"
    assert decide(_status(), state, TUESDAY)[0] == "none"
