from datetime import date
from tzmeet import overlap, parse_hours

def local(wins, tz):
    from zoneinfo import ZoneInfo
    return [(s.astimezone(ZoneInfo(tz)).strftime("%H:%M"), e.astimezone(ZoneInfo(tz)).strftime("%H:%M")) for s, e in wins]

def test_london_new_york():
    # winter: 5h apart, so 09:00-12:00 in New York is 14:00-17:00 in London
    w = overlap(date(2026, 12, 8), ["Europe/London", "America/New_York"], *parse_hours("9-17"))
    assert local(w, "America/New_York") == [("09:00", "12:00")]
    assert local(w, "Europe/London") == [("14:00", "17:00")]

def test_no_overlap():
    assert overlap(date(2026, 12, 8), ["Asia/Tokyo", "Europe/London"], *parse_hours("9-17")) == []

def test_tokyo_la_one_hour():
    w = overlap(date(2026, 12, 8), ["Asia/Tokyo", "America/Los_Angeles"], *parse_hours("9-17"))
    assert local(w, "Asia/Tokyo") == [("09:00", "10:00")]

def test_weekend_skipped():
    assert overlap(date(2026, 12, 12), ["Europe/London"], *parse_hours("9-17")) == []
