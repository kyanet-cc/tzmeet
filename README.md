# tzmeet

Finds the hours when people in different timezones are all inside their working day. One Python file, standard library only.

```
$ python3 tzmeet.py Europe/London America/New_York --date 2026-12-08
Shared working hours on 2026-12-08 (9-17 local in every zone, weekdays only):
  London 14:00-17:00   New_York 09:00-12:00
```

Each line is one shared window, shown in each person's local time. Daylight saving is handled by the tz database, so check the actual date: the London and New York overlap changes by an hour for a few weeks in March and October.

## Use

```
tzmeet ZONE [ZONE ...] [--hours 9-17] [--date YYYY-MM-DD]
```

- `ZONE` is an IANA name such as `Europe/Berlin`, `Asia/Kolkata`, `Australia/Sydney`.
- `--hours` is the working day in local time. `8:30-16:30` works too.
- `--date` defaults to today in the first zone. The windows are the ones that start on that date in the first zone.
- Weekends are skipped in every zone. Exit code is `1` when there is no shared window.

Needs Python 3.9+ (`zoneinfo`). On Windows install `tzdata` (`pip install tzdata`).

## Tests

```
python3 -c "import test_tzmeet as t; [getattr(t, n)() for n in dir(t) if n.startswith('test_')]"
```

## License

MIT
