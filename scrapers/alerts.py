"""Decide whether the owner should hear about today's run, and write the message.

    python -m scrapers.alerts            # writes /tmp/alert_body.md + prints the action
    python -m scrapers.alerts --out FILE

Why this exists: until Dec 2026 the daily scrape's alert step could not post
at all (the workflow lacked the `issues: write` permission, and the step was
`continue-on-error`, so the failure was silent). And when it did work, it
would have commented every single day a venue stayed broken — the fastest way
to teach someone to ignore an alert.

So the rules are:

  * SPEAK when something NEW breaks — a venue turns red that was not red at
    the last alert — or when the run refused to publish.
  * Once a week (Monday), send a DIGEST of everything that is not working,
    including venues we list but have never been able to read, so a slow
    backlog cannot hide behind "nothing new broke today".
  * CLOSE the alert issue when nothing is red and the run published
    (after a weekly summary: also when no venue is left unread).
  * Otherwise stay quiet.

The last alerted state is kept in scrapers/state/alert_state.json (committed
by the daily workflow), so "new" means new since the owner was last told.

Output: the first line printed is the action — `notify`, `close` or `none`.
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone, timedelta
from pathlib import Path

from . import storage

STATE = Path(__file__).resolve().parent / "state" / "alert_state.json"
DIGEST_WEEKDAY = 0          # Monday
OWNER = "@birdofnofeather"


def _la_today(now: datetime | None = None):
    now = now or datetime.now(timezone.utc)
    return (now - timedelta(hours=8)).date()   # LA date; DST error of 1h is harmless here


def load_state() -> dict:
    try:
        return json.loads(STATE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def _venue_names() -> dict[str, str]:
    try:
        return {v["id"]: v.get("short_name") or v.get("name") or v["id"]
                for v in storage.load_venues()}
    except Exception:  # noqa: BLE001
        return {}


def decide(status: dict, state: dict, today) -> tuple[str, str, dict]:
    """Return (action, markdown body, new state). Pure — easy to test."""
    names = _venue_names()
    nm = lambda vid: names.get(vid, vid)  # noqa: E731
    venues = status.get("venues") or []
    red = sorted(v["venue_id"] for v in venues if v.get("verdict") == "red")
    refused = not status.get("published", True)
    uncovered = sorted(status.get("uncovered") or [])
    unreachable = sorted(status.get("unreachable") or [])
    low = sorted(v["venue_id"] for v in venues
                 if v.get("verdict") == "yellow" and not v.get("uncovered")
                 and not v.get("unreachable") and v.get("reasons"))

    previously_red = set(state.get("red") or [])
    newly_red = [v for v in red if v not in previously_red]
    last_digest = state.get("last_digest")
    digest_due = (today.weekday() == DIGEST_WEEKDAY and last_digest != today.isoformat()
                  and (red or uncovered or refused))

    # A site counts as down only when it failed on two runs in a row AND we
    # have nothing from it. On Dec 21 2026 a ten-minute network outage on
    # GitHub's machine made 14 sites look down in the one run the weekly
    # summary read; the next run reached all but five. Norton Simon, the
    # Huntington, the Armory and Tierra del Sol block the plain page check
    # but are read through the headless browser, so they are not "down".
    prev_streak = state.get("unreachable_streak") or {}
    streak = {v: int(prev_streak.get(v, 0)) + 1 for v in unreachable}
    by_id_all = {v["venue_id"]: v for v in venues}

    def _shows_nothing(vid):
        row = by_id_all.get(vid) or {}
        return not (row.get("events") or row.get("exhibitions"))

    down = [v for v in unreachable if streak[v] >= 2 and _shows_nothing(v)]

    new_state = {"red": red, "last_digest": last_digest,
                 "updated": today.isoformat(), "unreachable_streak": streak}
    # Is an alert issue still open? A weekly summary opens one even when no
    # venue is red, so "was something red?" alone left it open forever
    # (issue #4, Dec 21 2026). State files without the key: assume open if a
    # summary was ever sent; closing when no issue exists does nothing.
    alert_open = bool(state.get("alert_open", bool(last_digest)))
    new_state["alert_open"] = alert_open

    if not red and not refused:
        if previously_red or state.get("refused"):
            body = ("Everything that was broken is working again, and today's run "
                    "published normally. Closing this alert.")
            new_state["refused"] = False
            new_state["alert_open"] = False
            return "close", body, new_state
        if alert_open and not uncovered:
            body = ("No venue is broken, every listed venue has been read, and "
                    "today's run published normally. Closing this alert.")
            new_state["refused"] = False
            new_state["alert_open"] = False
            return "close", body, new_state
        if not digest_due:
            new_state["refused"] = False
            return "none", "", new_state

    if not (newly_red or refused or digest_due):
        new_state["refused"] = refused
        return "none", "", new_state

    lines = [f"{OWNER} — Art in LA needs attention.\n"]
    if refused:
        lines.append("**Today's run refused to publish**, so the site is still showing "
                     "yesterday's listings. Reasons:\n")
        for r in (status.get("fleet_checks") or {}).get("blocking", []):
            lines.append(f"- {r}")
        lines.append("")
    by_id = {v["venue_id"]: v for v in venues}
    if newly_red:
        lines.append(f"**Newly broken ({len(newly_red)}):** these worked before and "
                     "stopped. They are ours to fix.\n")
        for vid in newly_red:
            lines.append(f"- **{nm(vid)}** (`{vid}`): " + "; ".join(by_id[vid]["reasons"]))
        lines.append("")
    if digest_due:
        new_state["last_digest"] = today.isoformat()
        lines.append("### Weekly summary\n")
        still = [v for v in red if v not in newly_red]
        if still:
            lines.append(f"**Still broken ({len(still)}):** " + ", ".join(nm(v) for v in still) + "\n")
        if uncovered:
            lines.append(f"**Listed but never read ({len(uncovered)}):** the site shows "
                         "nothing for these venues because no reader works for their "
                         "website yet: " + ", ".join(nm(v) for v in uncovered) + "\n")
        if down:
            lines.append(f"**Their website was down or blocked us ({len(down)}):** "
                         "these failed on two runs in a row and the site has nothing "
                         "from them: " + ", ".join(nm(v) for v in down) + "\n")
        if low:
            lines.append(f"**Working, but with a warning ({len(low)}):** "
                         + ", ".join(nm(v) for v in low) + "\n")
    t = status.get("totals") or {}
    lines.append(f"Today: {t.get('events', '?')} events and {t.get('exhibitions', '?')} "
                 f"exhibitions from {t.get('venues_producing', '?')} of "
                 f"{t.get('venues_checked', '?')} venues.")
    lines.append("\nThe full list is on the site's status page: "
                 "https://birdofnofeather.github.io/art-in-la/#tab=status")
    new_state["refused"] = refused
    new_state["alert_open"] = True
    return "notify", "\n".join(lines) + "\n", new_state


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="/tmp/alert_body.md")
    ap.add_argument("--no-save", action="store_true", help="do not update the state file")
    args = ap.parse_args(argv)
    status = storage.load_json(storage.STATUS_FILE, {})
    if not status:
        print("none")
        return 0
    action, body, new_state = decide(status, load_state(), _la_today())
    Path(args.out).write_text(body, encoding="utf-8")
    if not args.no_save:
        STATE.parent.mkdir(parents=True, exist_ok=True)
        STATE.write_text(json.dumps(new_state, indent=2) + "\n", encoding="utf-8")
    print(action)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
