# 🥊 Meriç vs. Meriç

**Student Meriç and Intern Meriç step into the ring. Who lives better?**

DSA210 term project by Meriç Ocaklı

> **Status:** All data is in and the five rounds are decided. Charts, the "Which Meriç?" model and the interactive page are still to be added. The hypotheses were fixed before comparing the periods: see [HYPOTHESES.md](HYPOTHESES.md).

## The idea

From 1 July to 28 August 2026 I worked as a full-time intern. My daily structure changed on a known date and changed back on a known date. That makes my own life a small natural experiment.

I compare the two versions of myself in five rounds. A statistical test decides each round, and a round with no clear difference is a draw.

"Better" here means only what the five rounds measure. In the final page, visitors guess the winner of each round before the result is revealed.

## The fighters

| Fighter | Period | Role |
|---|---|---|
| 🎒 Student Meriç | 16 February - 10 June 2026 (spring semester) | Contender |
| 💼 Intern Meriç | 1 July - 28 August 2026 | Contender |
| 🏖️ Holiday Meriç | Rest of the summer | Referee: separates the internship effect from the summer effect |
| 🔁 Rematch | From 28 September 2026 (fall semester) | Did I go back to my old self? |

## The rounds

| Round | Source | Measure | Winner |
|---|---|---|---|
| 😴 Sleep | Phone activity | Regularity of estimated bedtime | More regular |
| 🚶 Movement | iPhone Health | Daily steps | More steps |
| 🎧 Music | Spotify | Artist variety | More variety |
| 📱 Night screen | YouTube | Videos watched 00:00-05:00 | Fewer |
| 📺 Day screen | YouTube | Videos watched 05:00-24:00 | Fewer |

## Result: Intern Meriç wins 1-0, with four draws

| Round | Typical Student day | Typical Intern day | Result | My prediction |
|---|---|---|---|---|
| 😴 Sleep: distance from usual bedtime | 0.83 h | 0.94 h | Draw | ❌ |
| 🚶 Movement: steps | 5,475 | 5,649 | Draw | ❌ |
| 🎧 Music: artists per 10 plays | 8.2 | 8.6 | Draw | ❌ |
| 📱 Night screen: nights with a video | 33% | 10% | **Intern wins** | ✅ |
| 📺 Day screen: videos | 2 | 2 | Draw | ❌ |

Values are medians, except the night screen, where the median is 0 for both.

**Only one of my five predictions came true.** I found no clear sign that I walked more or went to bed at more regular times as an intern. The clear difference was far less late-night YouTube.

**Was it the internship or the summer?** Unclear. Night videos did not differ clearly between Intern and Holiday Meriç, so summer may explain part of the win. Daytime videos did differ: fewer as an intern than on holiday (corrected p = 0.049, only just below the limit).

**Did it last?** No. In the fall semester both night and daytime videos were clearly above the internship level (corrected p = 0.028 and 0.047). No round differed clearly between fall and spring.

## 🔔 Bonus round: who goes to bed earlier?

*Exploratory: I noticed this after looking at the data, so it does not count in the 1-0 score.*

| | Median estimated bedtime |
|---|---|
| 💼 Intern | 00:50 |
| 🏖️ Holiday | 01:22 |
| 🎒 Student | 01:46 |
| 🔁 Rematch | 02:17 |

I asked whether my bedtime was more *regular* during the internship. It was not. What changed was the bedtime itself: Intern Meriç went to bed about 55 minutes earlier than Student Meriç (uncorrected p < 0.001). The gap to Holiday Meriç is not clear (p = 0.17), so summer may explain part of this too.

## Plan

- [x] Choose the topic and request the data
- [x] Build the daily table from iPhone Health
- [x] Build the daily table from YouTube
- [x] Add Spotify to the daily table
- [x] Hypothesis tests
- [ ] Add the charts
- [ ] Add the model: "Which Meriç is this day?"
- [ ] Interactive fight-night page

## Run it

```
pip install numpy pandas
python scripts/build_daily_table.py health.zip youtube.zip spotify.zip daily.csv
python scripts/run_tests.py daily.csv results.json
```

## Checks

- All daily values were recomputed from the raw exports with separate code and matched.
- The night screen result holds without the final exam weeks and without the first days of the internship.
- I also tested 22 fake 9-week "internships" placed inside the two semesters. None gave a night screen p-value as small as the real one.

## Privacy

All data is my own. Raw exports and the day-by-day table are not uploaded. This repository contains only code and summary results.

## Limitations

- One person and one internship: results describe my life, not internships in general.
- I have no smartwatch, so sleep is **estimated** from phone inactivity, not measured.
- iPhone keeps only a few weeks of Screen Time history, so YouTube stands in for total screen time.
- The internship happened in summer. The holiday comparison helps, but cannot fully remove the season effect.
