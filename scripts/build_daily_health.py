"""Turn an Apple Health export (zip) into one row per day. Raw records are never written out.

Usage: python build_daily_health.py export.zip daily_health.csv [start YYYY-MM-DD]
"""
import csv, sys, zipfile
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone

IST = timezone(timedelta(hours=3))  # Türkiye has been UTC+3 all year since 2016
Q = "HKQuantityTypeIdentifier"
WANTED = {Q + "StepCount": "steps", Q + "FlightsClimbed": "flights",
          Q + "HeadphoneAudioExposure": "headphones"}


def ts(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M:%S %z").astimezone(IST)


def load(path, start):
    recs = defaultdict(list)
    with zipfile.ZipFile(path) as z:
        info = max((i for i in z.infolist() if i.filename.endswith(".xml")), key=lambda i: i.file_size)
        with z.open(info) as f:
            for _, e in ET.iterparse(f):
                if e.tag == "Record":
                    kind = WANTED.get(e.get("type"))
                    if kind and e.get("endDate") >= start:
                        recs[kind].append((ts(e.get("startDate")), ts(e.get("endDate")),
                                           float(e.get("value")), e.get("sourceName")))
                    e.clear()
    return recs


def longest_gap(active, day):
    """Longest inactive stretch between 20:00 on `day` and 12:00 the next day."""
    a = datetime(day.year, day.month, day.day, 20, tzinfo=IST)
    b = a + timedelta(hours=16)
    best, cur = (timedelta(0), None, None), a
    for s, e in active:
        if e <= a:
            continue
        if s >= b:
            break
        if s - cur > best[0]:
            best = (s - cur, cur, s)
        cur = max(cur, e)
    if b - cur > best[0]:
        best = (b - cur, cur, b)
    return best


def main():
    src, out = sys.argv[1:3]
    start = sys.argv[3] if len(sys.argv) > 3 else "2026-02-16"
    recs = load(src, start)
    steps, flights, phones = Counter(), Counter(), Counter()
    for s, e, v, _ in recs["steps"]:
        steps[s.date()] += v
    for s, e, v, _ in recs["flights"]:
        flights[s.date()] += v
    for s, e, v, _ in recs["headphones"]:
        phones[s.date()] += (e - s).total_seconds() / 60
    active = sorted((s, e) for k in ("steps", "flights") for s, e, _, _ in recs[k])
    first, last = date.fromisoformat(start), max(e for _, e in active).date()
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "steps", "flights", "headphone_min", "quiet_start_h", "quiet_hours"])
        d = first
        while d < last:  # the export day itself is incomplete
            row = [d, round(steps[d]) if d in steps else "", round(flights[d]), round(phones[d], 1)]
            gap, a, b = longest_gap(active, d)
            if d in steps and gap < timedelta(hours=15):
                midnight = datetime(d.year, d.month, d.day, tzinfo=IST)
                row += [round((a - midnight).total_seconds() / 3600, 2), round(gap.total_seconds() / 3600, 2)]
            else:
                row += ["", ""]
            w.writerow(row)
            d += timedelta(days=1)


if __name__ == "__main__":
    main()
