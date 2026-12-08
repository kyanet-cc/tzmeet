#!/usr/bin/env python3
"""tzmeet: find the hours when people in different timezones are all inside their working day."""
import argparse, sys
from datetime import datetime, timedelta, time
from zoneinfo import ZoneInfo


def parse_hours(s):
    a, b = s.split("-")
    return int(a.split(":")[0]) * 60 + (int(a.split(":")[1]) if ":" in a else 0), int(b.split(":")[0]) * 60 + (int(b.split(":")[1]) if ":" in b else 0)


def overlap(day, zones, start, end, step=30):
    """Windows (utc_start, utc_end) starting on `day` in the first zone where every zone is inside [start, end) local time on a weekday."""
    tzs = [ZoneInfo(z) for z in zones]
    base = datetime(day.year, day.month, day.day, tzinfo=ZoneInfo("UTC")) - timedelta(hours=14)
    slots = []
    for i in range(0, 24 * 60 + 28 * 60 // 1, step):
        t = base + timedelta(minutes=i)
        ok = True
        for tz in tzs:
            lt = t.astimezone(tz)
            m = lt.hour * 60 + lt.minute
            if not (start <= m < end) or lt.weekday() >= 5:
                ok = False
                break
        slots.append((t, ok))
    wins, cur = [], None
    first = tzs[0]
    for t, ok in slots:
        if ok and cur is None:
            cur = t
        if not ok and cur is not None:
            wins.append((cur, t))
            cur = None
    return [w for w in wins if w[0].astimezone(first).date() == day]


def main(argv=None):
    ap = argparse.ArgumentParser(prog="tzmeet", description=__doc__)
    ap.add_argument("zones", nargs="+", help="IANA timezones, e.g. Europe/London America/New_York Asia/Tokyo")
    ap.add_argument("--hours", default="9-17", help="working hours in local time (default 9-17, also 8:30-16:30)")
    ap.add_argument("--date", default=None, help="date to check, YYYY-MM-DD (default: today in the first zone)")
    a = ap.parse_args(argv)
    try:
        zones = [ZoneInfo(z) for z in a.zones]
        start, end = parse_hours(a.hours)
    except Exception as e:
        print(f"tzmeet: {e}", file=sys.stderr)
        return 2
    day = datetime.fromisoformat(a.date).date() if a.date else datetime.now(zones[0]).date()
    wins = overlap(day, a.zones, start, end)
    if not wins:
        print(f"No shared working hours on {day} ({a.hours} local, weekdays only).")
        return 1
    print(f"Shared working hours on {day} ({a.hours} local in every zone, weekdays only):")
    for s, e in wins:
        print("  " + "   ".join(f"{z.key.split('/')[-1]} {s.astimezone(z):%H:%M}-{e.astimezone(z):%H:%M}" for z in zones))
    return 0


if __name__ == "__main__":
    sys.exit(main())
