"""Turn a Google Takeout YouTube history (zip, JSON format) into one row per day.

No titles, channels or links are written out. Ads are dropped. YouTube Music plays are
counted separately so that songs are not mistaken for videos.

Usage: python build_daily_youtube.py takeout.zip daily_youtube.csv [first_day last_day]
"""
import csv, json, sys, zipfile
from collections import Counter
from datetime import date, datetime, timedelta, timezone

IST = timezone(timedelta(hours=3))


def load(path):
    """Return the watch history as (local time, kind) with kind video, music or ad."""
    best = []
    with zipfile.ZipFile(path) as z:
        for i in z.infolist():
            if not i.filename.endswith(".json") or i.filename.startswith("__MACOSX"):
                continue
            rows = json.loads(z.read(i))
            watch = [r for r in rows if "/watch" in r.get("titleUrl", "")]
            if len(watch) > len(best):
                best = watch
    out = []
    for r in best:
        t = datetime.fromisoformat(r["time"].replace("Z", "+00:00")).astimezone(IST)
        kind = "ad" if "details" in r else "music" if r["header"] == "YouTube Music" else "video"
        out.append((t, kind))
    return sorted(out)


def main():
    src, out = sys.argv[1:3]
    first, last = (date.fromisoformat(x) for x in (sys.argv[3:5] or ["2026-02-16", "2026-12-24"]))
    day, night, music = Counter(), Counter(), Counter()
    for t, kind in load(src):
        if kind == "video":
            (night if t.hour < 5 else day)[t.date()] += 1
        elif kind == "music":
            music[t.date()] += 1
    with open(out, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "videos_day", "videos_night", "music_plays"])
        d = first
        while d <= last:
            w.writerow([d, day[d], night[d], music[d]])
            d += timedelta(days=1)


if __name__ == "__main__":
    main()
