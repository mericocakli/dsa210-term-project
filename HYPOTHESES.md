# Hypotheses and scoring rules

Fixed before comparing any of the measures below between periods. When this was written, only the iPhone Health and YouTube exports had arrived, and they had only been checked for coverage and data quality. Only 16 February - 24 December 2026 is used. Every day in that range has step data, and the longest break in YouTube activity is 4 days. Any later change will be listed at the bottom with its date and reason.

## Periods

| Label | Dates |
|---|---|
| Student | 16 February - 10 June 2026 |
| Holiday | 11-30 June and 29 August - 27 September 2026 |
| Intern | 1 July - 28 August 2026 |
| Rematch | 28 September - 24 December 2026 |

Semester dates follow the university calendar: classes started on 16 February and finals ended on 10 June.

## Main hypotheses: Student vs. Intern

For each round, H0 is that there is no difference between the two periods.

| # | Round | Daily measure | My prediction |
|---|---|---|---|
| H1 | Sleep | Distance of estimated bedtime from that period's median bedtime | Intern is more regular |
| H2 | Movement | Steps | Intern walks more |
| H3 | Music | Different artists per 10 tracks played | Student has more variety |
| H4 | Night screen | Videos watched 00:00-05:00 | Intern watches fewer |
| H5 | Day screen | Videos watched 05:00-24:00 | Intern watches fewer |

**Estimated bedtime** is the start of the longest gap in phone activity (steps, stairs, Spotify, YouTube) between 20:00 and 12:00.

**Videos** exclude ads, community posts and YouTube Music plays.

## How a round is decided

1. Weekdays are compared with weekdays and weekends with weekends, then combined with 5:2 weights.
2. The p-value comes from a permutation test that shuffles whole weeks, because neighbouring days are not independent.
3. P-values are corrected for multiple testing with the Holm method.
4. Effect size is Cliff's delta.
5. A fighter wins only if the corrected p-value is below 0.05 **and** |delta| is at least 0.147. Otherwise the round is a **draw**.

## Secondary questions

- **Referee:** Does Intern also differ from Holiday? If not, the change may be a summer effect.
- **Rematch:** Does the Fall semester look like Student or like Intern?
- **Which Meriç?** Can a model tell Student days from Intern days? Whole weeks are kept together in cross-validation, dates are not used as features, and performance is balanced accuracy against a 50% baseline.

## Changes

- **25 December 2026:** Removed the food orders round (H6), because no order data was collected. No results had been looked at.
- **28 December 2026:** The Spotify export arrived. Before looking at any results, these details were fixed:
  - A track counts as played if it ran for at least 30 seconds.
  - H3 is the expected number of different artists in 10 random plays from that day. Days with fewer than 10 plays have no value.
  - Weeks run Monday to Sunday. The effect size used in the test is the 5:2 weighted average of the weekday and weekend Cliff's delta.
  - Night videos (00:00-05:00) belong to the calendar day on which they were watched.
- **28 December 2026, later:** After the results were known, a bonus round on earlier bedtime was added. It is exploratory and does not count in the score.
