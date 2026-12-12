## 11 December 2026 — peer environments of the 436 high-rate, low-minute players

### Charles's question

“Let's look at the peer environments of those 436 high-scoring, low-minute final-season players. Are they surrounded by stronger teammates? Keep documenting what we learn in our PCA branch record.”

This follows the PC3 inspection. PC3 helped locate the profile, but it also combined players with very different minutes and scoring rates. This step returns to the original measures to ask whether the explicit high-rate/low-minute group actually experiences higher peer scoring.

### Population, comparison groups and unchanged definitions

The target remains **436 final-eligible-season players with mean game PPM ≥0.45 and mean minutes per game <10**. No cutoff was changed. The full final-season population has 28,355 players, one record per player.

The peer measure is each player's arithmetic average of same-game leave-one-out teammate PPM over his eligible positive-minute games. Within a game, the saved measure averages other eligible positive-minute teammates' game PPM equally. It describes realized scoring by teammates appearing in the same game, not necessarily teammates sharing the court at the same moment. Across games the centroid gives each game equal weight; each player has equal weight in the comparisons here.

References were selected by observed performance and minutes, not by draft outcome:

- Other high-rate players: own mean game PPM ≥0.45 and mean minutes ≥10, n=3,848.
- Other low-minute players: own mean game PPM <0.45 and mean minutes <10, n=7,211.
- All final-season players, n=28,355, including the target group as a population reference.

The first two comparisons are disjoint from the target. The all-player population reference overlaps it. The 3,848 higher-minute high-rate players include 507 recorded draftees; they were not selected because they were drafted.

No PCA refit, player exclusion, outcome change or new weighting was introduced. This is a descriptive follow-up, not a matched or causal comparison.

### Main result

**Yes, on the current same-game scoring measure, the target players generally experienced higher peer PPM.**

| Group | Players | Median peer PPM | Median own PPM | Median minutes/game | Median observed games |
|---|---:|---:|---:|---:|---:|
| High-rate, <10 minutes: target | 436 | 0.346 | 0.531 | 4.73 | 9 |
| High-rate, ≥10 minutes | 3,848 | 0.299 | 0.506 | 30.75 | 32 |
| Lower-rate, <10 minutes | 7,211 | 0.324 | 0.177 | 6.07 | 14 |
| All final-season players | 28,355 | 0.312 | 0.294 | 18.75 | 28 |

The target median exceeds that of other high-rate players by approximately **0.0467 peer PPM**, and the overall population median by approximately **0.0334**.

The target distribution is broad and overlaps the references. Its middle 50% spans approximately 0.312–0.389 peer PPM, compared with 0.278–0.321 among the other high-rate players. This is a group pattern, not a claim that every one of the 436 has stronger peers than every comparison player.

Using the whole final-season population's peer percentiles:

- 55.3% of the 436 are above the population's 75th-percentile peer PPM (approximately 0.3371).
- 40.4%, or 176 of 436, are above its 90th percentile (approximately 0.3622).
- Among the higher-minute high-rate players, 12.2% and 3.0% exceed those respective thresholds.

The other low-minute players also have a higher median peer PPM than the overall population. Thus some association between limited minutes and higher observed peer scoring extends beyond the target high-rate group.

### Do differences in own scoring explain the comparison?

The target's median own PPM is higher than that of the broader high-rate comparison group. We therefore also compared the groups within five explicitly reported own-PPM bands:

| Own mean game PPM | Target n | Other high-rate n | Target median peer PPM | Other median peer PPM |
|---|---:|---:|---:|---:|
| 0.45–<0.50 | 148 | 1,781 | 0.336 | 0.302 |
| 0.50–<0.55 | 100 | 1,053 | 0.344 | 0.298 |
| 0.55–<0.60 | 61 | 580 | 0.363 | 0.298 |
| 0.60–<0.70 | 71 | 377 | 0.341 | 0.293 |
| ≥0.70 | 56 | 57 | 0.359 | 0.288 |

The target group's median peer PPM is higher in every displayed band. The first three bands restrict own PPM to intervals of width 0.05; the fourth is wider and the last is open-ended. These are useful descriptive checks, not exact matching, and the upper bands retain more own-performance variation. Exact own-PPM medians, minutes and game counts are saved with the band results.

### Figure

![Peer environments of high-scoring low-minute players](peer_environments_distribution_and_scoring_bands.png)

**How to read the left plot:** each curve shows the fraction of its group at or below a particular peer PPM. A curve farther to the right indicates higher observed teammate scoring. The purple target curve is shifted right relative to the comparison groups.

**How to read the right plot:** purple dots are the target group's median peer PPM within each own-scoring band; green dots are the higher-minute high-rate players. Bars show the middle half of players, not confidence intervals. The count labels make the smaller upper scoring bands visible.

No significance tests, clustered standard errors or confidence intervals were calculated. Teammates can share games and environments; the comparison is descriptive and should not be interpreted as independent observations establishing a causal effect.

### What this means in plain English

The records show a group of players who scored at high rates during limited playing time, whose teammates also tended to score at higher rates, and who have no recorded draft selections through 2025. That combination is relevant to the scarcity-of-distinction question. It makes the peer environment worth examining rather than assuming that their lack of recorded selection merely reflects low scoring rates.

However, “higher same-game peer scoring” is the finding; “stronger teammates crowded them out” is an explanation not established here. These records do not yet distinguish differences in roles, team level, opponents, game situations, lineup overlap or selection into playing time. The centroid averages only games in which the focal player has a valid positive-minute coordinate, so the target's game mix can differ from that of a high-minute player. A median of nine observed games versus 32 is relevant context, not a reason applied here to exclude the target players.

The LOO arithmetic and equal-weight game-PPM construction remain part of the measure. PCA and a narrower own-scoring band do not remove those dependencies. The peer measure is realized production rather than pregame talent or fitted roster pressure.

All 436 still have no recorded draft by 2025; 105 have last observed seasons in 2024–2025. The latter is a recency count, not a verified eligibility or censoring classification. We cannot assume lifetime nonselection for every recent player.

### Decision and next unresolved question

Keep the 436 players and this comparison. The result is a descriptive association between limited opportunity, high observed scoring rate and higher peer scoring. Do not rename it a causal congestion estimate or add new eligibility filters.

The next substantive uncertainty is **what kind of game and team environments generated those high peer scores**: regular strong-team exposure, a particular set of appearances/game situations, or features of the equal-weight game-PPM measure. Inspecting those histories would address that question; it was not done in this step.

### Saved outputs and checks

- [Group counts, scoring, minutes, game coverage and peer percentiles](comparison_group_summaries.csv)
- [Within-own-PPM-band comparison](within_own_PPM_band_comparison.csv)
- [Complete empirical cumulative distributions](peer_ECDF.csv.gz)
- [Final-season membership and group flags](final_season_membership.csv.gz)
- [Definitions and preserved-file fingerprints](provenance.json)

Checks confirmed the same 436 target players, the 28,355-person final-season population, unique IDs, histogram-free cumulative accounting and unchanged source/PCA/earlier figures. The new plot was visually inspected. The manuscript and interactive explorer were not changed.

