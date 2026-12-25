# 🥊 Meriç vs. Meriç

**Student Meriç and Intern Meriç step into the ring. Who lives better?**

DSA210 term project by Meriç Ocaklı

> **Status:** iPhone Health and YouTube data are in, Spotify is requested. The hypotheses were fixed before comparing the periods: see [HYPOTHESES.md](HYPOTHESES.md).

## The idea

From 1 July to 28 August 2026 I worked as a full-time intern. My daily structure changed on a known date and changed back on a known date. That makes my own life a small natural experiment.

I compare the two versions of myself in up to six rounds. A statistical test decides each round, and a round with no clear difference is a draw.

"Better" is subjective, so the final page lets visitors choose what matters to them (sleep, movement, music...) and see who wins under *their* values.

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
| 🍔 Food orders* | Delivery apps | Orders per week | Fewer |

\* Included only if the data turns out to be available.

## Plan

- [x] Choose the topic and request the data
- [x] Build the daily table from iPhone Health
- [x] Build the daily table from YouTube
- [ ] Add Spotify to the daily table
- [ ] Exploratory analysis
- [ ] Hypothesis tests
- [ ] Model: "Which Meriç is this day?"
- [ ] Interactive fight-night page

## Privacy

All data is my own. Raw exports are never uploaded. This repository will contain only daily or weekly summaries.

## Limitations

- One person and one internship: results describe my life, not internships in general.
- I have no smartwatch, so sleep is **estimated** from phone inactivity, not measured.
- iPhone keeps only a few weeks of Screen Time history, so YouTube stands in for total screen time.
- The internship happened in summer. The holiday comparison helps, but cannot fully remove the season effect.
