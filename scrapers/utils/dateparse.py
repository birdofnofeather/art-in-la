"""Date parsing helpers.

Every venue and every member of the audience is in Los Angeles, so the goal is
simple: an event must display the exact local clock time the venue's own site
shows. Two cases:

* The source gives a real time. If it is tagged with a timezone (some sites
  store times in UTC even though they render them in LA), we express that same
  instant in LA time — i.e. exactly what the venue's page displays. A time with
  no timezone is already LA-local and is kept verbatim (no shift).

* The source gives only a date (it resolves to midnight in its own timezone).
  That is a date-only listing with no published time, so we return a bare
  'YYYY-MM-DD' and never invent a "12:00 AM" — and we use the source's own
  calendar date, with no conversion that could roll it back a day.
"""
from __future__ import annotations

from datetime import date, datetime, timezone
from typing import Optional

from dateutil import parser as du_parser
import pytz

LA = pytz.timezone("America/Los_Angeles")


def to_la_iso(value, all_day: bool = False) -> Optional[str]:
    """Coerce a date/datetime input to an LA-local ISO 8601 string."""
    if value is None or value == "":
        return None

    # Pure date object (no time-of-day) -> all-day date.
    if isinstance(value, date) and not isinstance(value, datetime):
        return value.isoformat()

    if isinstance(value, datetime):
        dt = value
    else:
        try:
            dt = du_parser.parse(str(value))
        except (ValueError, TypeError, OverflowError, du_parser.ParserError):
            return None
    if dt is None:
        return None

    # A value at exactly midnight *in its own timezone* is a date-only listing.
    # Return that calendar date untouched (no conversion → never rolls back a day).
    if all_day or (dt.hour == 0 and dt.minute == 0 and dt.second == 0):
        return dt.date().isoformat()

    # A real time. Naive == already LA-local (keep verbatim); tz-aware == express
    # the same instant in LA so it matches what the venue's site shows.
    if dt.tzinfo is None:
        dt = LA.localize(dt)
    else:
        dt = dt.astimezone(LA)
    return dt.replace(microsecond=0).isoformat()


def la_today() -> date:
    return datetime.now(LA).date()


def infer_years(start_md: tuple[int, int], end_md: Optional[tuple[int, int]] = None,
                today: Optional[date] = None, grace_days: int = 60,
                ) -> tuple[Optional[date], Optional[date]]:
    """Give a year to a listing that prints none ("Jan 22", "Sep 19 - Jan 10").

    For UPCOMING calendars only. Takes the earliest year in which the listing
    has not been over for more than `grace_days`: in December, "Jan 22" is next
    month, not eleven months ago; in January, "Dec 12" is last month. Assuming
    the current year hid REDCAT's whole spring 2027 season in Dec 2026.
    Returns (start, end); end is None when no end was given.
    """
    today = today or la_today()
    for y in (today.year - 1, today.year, today.year + 1):
        try:
            start = date(y, *start_md)
            end = None
            if end_md:
                end = date(y + (end_md < start_md), *end_md)
        except ValueError:          # Feb 29 outside a leap year
            continue
        if ((end or start) - today).days >= -grace_days:
            return start, end
    return None, None


def recent_or_soon(month: int, day: int, weekday: Optional[int] = None,
                   today: Optional[date] = None, soon_days: int = 120) -> Optional[date]:
    """Give a year to a date that prints none, on a page that MIXES past and
    upcoming events (`infer_years` is for upcoming calendars only).

    With a printed weekday (Monday = 0) the year is the nearest one in which the
    date falls on that weekday. Without one, the date is upcoming only if it is
    within `soon_days`; otherwise it is the last time that date came round.
    Assuming the current year turned finished 2026 events into 2027 ones on
    New Year's Day (Las Fotos Project, Laband).
    """
    today = today or la_today()
    options = []
    for y in (today.year - 1, today.year, today.year + 1):
        try:
            options.append(date(y, month, day))
        except ValueError:          # Feb 29 outside a leap year
            continue
    if weekday is not None:
        match = [d for d in options if d.weekday() == weekday]
        if match:
            return min(match, key=lambda d: abs((d - today).days))
    near = [d for d in options if (d - today).days <= soon_days]
    return max(near) if near else None


def now_utc_iso() -> str:
    return datetime.now(tz=timezone.utc).isoformat(timespec="seconds")
