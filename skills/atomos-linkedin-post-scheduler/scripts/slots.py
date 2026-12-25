#!/usr/bin/env python3
"""Turn weekly posting slots into dated rows, shown in every time zone that matters.

Part of Atomos LinkedIn Skills, by Atomos Technologies (https://atomostechnologies.com).
Standard library only (zoneinfo). Daylight saving is handled per date, which is
why this is a script and not mental arithmetic.

    python slots.py --slot "Tue 09:00" --slot "Thu 12:30" \
        --zone America/New_York --also Asia/Kolkata --also Europe/London \
        --start 2027-01-04 --weeks 4

--zone is the zone the slots are written in (usually the audience's).
--also adds columns, e.g. the zone you live in.
On Windows, install the time zone data first: pip install tzdata
"""
from __future__ import annotations

import argparse
import sys
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def parse_slot(text: str) -> tuple:
    try:
        day, clock = text.strip().split()
        hour, minute = clock.split(":")
        return DAYS.index(day[:3].lower()), time(int(hour), int(minute))
    except (ValueError, IndexError):
        raise SystemExit(f'Could not read slot "{text}". Write it like "Tue 09:00".')


def rows(slots: list, zone: str, also: list, start: date, weeks: int) -> list:
    base = ZoneInfo(zone)
    others = [(name, ZoneInfo(name)) for name in also]
    out = []
    for offset in range(weeks * 7):
        day = start + timedelta(days=offset)
        for weekday, clock in sorted(slots):
            if day.weekday() != weekday:
                continue
            when = datetime.combine(day, clock, tzinfo=base)
            row = {zone: when.strftime("%a %d %b %Y, %H:%M")}
            for name, tz in others:
                row[name] = when.astimezone(tz).strftime("%a %d %b, %H:%M")
            out.append(row)
    return out


def table(data: list) -> str:
    if not data:
        return "No slots fall in that range."
    heads = list(data[0])
    lines = ["| " + " | ".join(heads) + " |", "|" + "|".join(" --- " for _ in heads) + "|"]
    lines += ["| " + " | ".join(r[h] for h in heads) + " |" for r in data]
    return "\n".join(lines)


def main(argv: list | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--slot", action="append", required=True, help='e.g. "Tue 09:00" (repeatable)')
    ap.add_argument("--zone", required=True, help="IANA zone the slots are written in, e.g. America/New_York")
    ap.add_argument("--also", action="append", default=[], help="another zone to show (repeatable)")
    ap.add_argument("--start", help="first date, YYYY-MM-DD (default: today)")
    ap.add_argument("--weeks", type=int, default=4)
    args = ap.parse_args(argv)
    start = date.fromisoformat(args.start) if args.start else date.today()
    print(table(rows([parse_slot(s) for s in args.slot], args.zone, args.also, start, args.weeks)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
