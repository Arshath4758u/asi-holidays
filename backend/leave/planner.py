"""Leave and long-weekend planner.

Public holidays come from the `holidays` library (free, works offline).
A suggested break always includes every day off on both sides of the leave days,
so the "days off" shown is the real length of the break. Nothing here depends on
client data; only the customer's leave allowance is an input.
"""
from datetime import date, timedelta

import holidays

MAX_BLOCK_DAYS = 21  # longest span of leave days we will consider


class UnsupportedCountry(ValueError):
    pass


def calendar_for(year, country="IN", state=None):
    try:
        return holidays.country_holidays(country.upper(), subdiv=state or None, years=year)
    except (NotImplementedError, KeyError, ValueError) as exc:
        raise UnsupportedCountry(f"No public holiday calendar for {country} {state or ''}".strip()) from exc


def _is_off(day, hol):
    return day.weekday() >= 5 or day in hol


def _extend_back(day, hol, year):
    first = date(year, 1, 1)
    while day - timedelta(days=1) >= first and _is_off(day - timedelta(days=1), hol):
        day -= timedelta(days=1)
    return day


def _extend_forward(day, hol, year):
    last = date(year, 12, 31)
    while day + timedelta(days=1) <= last and _is_off(day + timedelta(days=1), hol):
        day += timedelta(days=1)
    return day


def _candidates(year, leave_days, hol):
    """For each working day, the longest break that starts with leave on that day
    and needs no more than leave_days leave days in total."""
    found = []
    last = date(year, 12, 31)
    day = date(year, 1, 1)
    while day <= last:
        if not _is_off(day, hol):
            used = 0
            best = None
            cursor = day
            while cursor <= last and (cursor - day).days < MAX_BLOCK_DAYS:
                if not _is_off(cursor, hol):
                    used += 1
                    if used > leave_days:
                        break
                    best = (cursor, used)
                cursor += timedelta(days=1)
            if best:
                leave_end, used = best
                start = _extend_back(day, hol, year)
                end = _extend_forward(leave_end, hol, year)
                found.append({"start": start, "end": end, "leave_days_needed": used,
                              "days_off": (end - start).days + 1})
        day += timedelta(days=1)
    return found


def _long_weekends(year, hol):
    """Runs of 3 or more consecutive days off (weekends plus public holidays). No leave needed."""
    runs = []
    last = date(year, 12, 31)
    day = date(year, 1, 1)
    start = None
    while day <= last:
        if _is_off(day, hol):
            if start is None:
                start = day
        else:
            if start is not None and (day - start).days >= 3:
                runs.append((start, day - timedelta(days=1)))
            start = None
        day += timedelta(days=1)
    if start is not None and (last - start).days + 1 >= 3:
        runs.append((start, last))
    return [{"start": s, "end": e, "leave_days_needed": 0, "days_off": (e - s).days + 1} for s, e in runs]


def _pick_non_overlapping(items, limit):
    chosen = []
    for item in items:
        if len(chosen) >= limit:
            break
        if all(item["end"] < c["start"] or item["start"] > c["end"] for c in chosen):
            chosen.append(item)
    return chosen


def _describe(item, hol):
    names = sorted({name for d, name in hol.items() if item["start"] <= d <= item["end"]})
    return {
        "start": item["start"].isoformat(),
        "end": item["end"].isoformat(),
        "days_off": item["days_off"],
        "leave_days_needed": item["leave_days_needed"],
        "public_holidays": names,
    }


def plan(year, leave_days, country="IN", state=None, limit=5, calendar=None):
    hol = calendar if calendar is not None else calendar_for(year, country, state)
    candidates = _candidates(year, leave_days, hol)
    # Longest break first, then fewest leave days.
    ranked = sorted(candidates, key=lambda c: (-c["days_off"], c["leave_days_needed"], c["start"]))
    suggestions = _pick_non_overlapping(ranked, limit)

    weekends = sorted(_long_weekends(year, hol), key=lambda c: (-c["days_off"], c["start"]))[:10]
    weekends.sort(key=lambda c: c["start"])

    return {
        "year": year,
        "country": country.upper(),
        "state": state,
        "leave_days_available": leave_days,
        "suggestions": [_describe(s, hol) for s in suggestions],
        "long_weekends": [_describe(w, hol) for w in weekends],
    }
