"""Combine Apple Health, YouTube and Spotify exports into one table with one row per day.

Only daily numbers are written: no titles, artists or timestamps.

Usage: python build_daily_table.py health.zip youtube.zip spotify.zip daily.csv
"""
import csv, json, sys, zipfile
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone
from math import comb

import build_daily_health as health
import build_daily_youtube as youtube

FIRST, LAST = date(2026, 2, 16), date(2026, 12, 24)
PERIODS = [("Student", date(2026, 2, 16), date(2026, 6, 10)), ("Holiday", date(2026, 6, 11), date(2026, 6, 30)),
           ("Intern", date(2026, 7, 1), date(2026, 8, 28)), ("Holiday", date(2026, 8, 29), date(2026, 9, 27)),
           ("Rematch", date(2026, 9, 28), date(2026, 12, 24))]


def load_spotify(path):
    """Return plays as (start, end, artist, milliseconds) in local time."""
    rows = []
    with zipfile.ZipFile(path) as z:
        for i in z.infolist():
            name = i.filename.split("/")[-1]
            if name.startswith("StreamingHistory_music") and name.endswith(".json"):
                rows += json.loads(z.read(i))
    out = []
    for r in rows:
        end = datetime.strptime(r["endTime"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc).astimezone(health.IST)
        out.append((end - timedelta(milliseconds=r["msPlayed"]), end, r["artistName"], r["msPlayed"]))
    return sorted(out)


def artists_per_10(artists):
    """Expected number of different artists in 10 random plays (rarefaction)."""
    n = len(artists)
    if n < 10:
        return ""
    return round(sum(1 - comb(n - c, 10) / comb(n, 10) for c in Counter(artists).values()), 3)


def main():
    h_path, y_path, s_path, out = sys.argv[1:5]
    recs = health.load(h_path, FIRST.isoformat())
    videos, plays = youtube.load(y_path), load_spotify(s_path)

    steps, night, day, music = Counter(), Counter(), Counter(), defaultdict(list)
    for s, _, v, _ in recs["steps"]:
        steps[s.date()] += v
    for t, kind in videos:
        if kind == "video":
            (night if t.hour < 5 else day)[t.date()] += 1
    for s, e, artist, ms in plays:
        if ms >= 30000:
            music[e.date()].append(artist)

    active = [(s, e) for k in ("steps", "flights") for s, e, _, _ in recs[k]]
    active += [(t, t) for t, kind in videos if kind != "ad"]
    active += [(s, e) for s, e, _, ms in plays if ms > 0]
    lo = datetime(FIRST.year, FIRST.month, FIRST.day, tzinfo=health.IST)
    active = sorted(a for a in active if a[1] >= lo)

    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "period", "bedtime_h", "steps", "artists_per_10", "videos_night", "videos_day", "plays"])
        for name, a, b in PERIODS:
            d = a
            while d <= b:
                _, start, _ = health.longest_gap(active, d)
                midnight = datetime(d.year, d.month, d.day, tzinfo=health.IST)
                bed = (start - midnight).total_seconds() / 3600  # 25.5 means 01:30
                w.writerow([d, name, round(bed, 2), round(steps[d]), artists_per_10(music[d]),
                            night[d], day[d], len(music[d])])
                d += timedelta(days=1)


if __name__ == "__main__":
    main()
