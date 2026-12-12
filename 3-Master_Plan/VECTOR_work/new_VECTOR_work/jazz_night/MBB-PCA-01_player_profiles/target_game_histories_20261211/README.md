## 11 December 2026 — Was peer scoring elevated across the schedule or in the games these players played?

The earlier 40.4% finding used teammates’ scoring in games where the focal player received minutes. Charles asked whether that finding also describes the rest of the team’s season. We returned to the 436 final-season players averaging at least 0.45 game PPM and under 10 minutes. They represented 406 distinct team-seasons.

For each player, we reconstructed his selected team's observed game schedule from the eligible box-score records. In every game we averaged the individual scoring rates of the other eligible teammates with valid positive minutes. Each teammate has equal weight and the focal player is always excluded. The teammates contributing to this average can vary from game to game. We then averaged games separately for each player and gave each player equal weight when summarizing the results. This describes whole-game scoring from available boxes. Lineup overlap, timing of substitutions, and unobserved schedule dates remain unknown.

**Coverage.** All 436 appearance averages and game counts reproduced the saved centroids. There were 4,432 usable appearance records. The comparison included 9,454 player-game records with a documented zero or DNP and a usable peer rate, plus 116 observed team games without a player row. We excluded 14 unresolved focal rows and five zero/DNP rows without a calculable peer rate. One player appeared in all 31 observed team games. His record contributes to the full-season summary. The other 435 had both game types, with medians of 9 appearance games and 23 other games.

| Observed peer environment | Median player average, PPM | Middle half of player averages |
|---|---:|---:|
| Appearance games, 435 paired players | 0.346 | 0.312–0.390 |
| Other games on the same team’s schedule, 435 paired players | 0.310 | 0.294–0.329 |
| All usable games, 435 paired players | 0.320 | 0.300–0.340 |

**333 of 435 players (76.6%) had higher peer scoring in their appearance games.** The median within-player difference was +0.0361 PPM, with a middle half of +0.0035 to +0.0732. Using solely the recorded zero/DNP games as the comparison kept all 435 pairs and yielded +0.0362. All-season values weight games equally across the observed schedule, so the larger set of other games generally carries more weight.

![Paired teammate scoring across appearance and other team games](paired_peer_scoring.png)

Each point represents one player. Above the diagonal, teammates scored at a higher rate in the games that player appeared in. The variation below the line shows that the direction differs for some players.

**Revisiting the original cutoff.** We held the previous population cutoff fixed at 0.36215 peer PPM (the 90th percentile of the 28,355 final-season players’ appearance-based peer averages, computed before rounding). All 176 target players above it in appearance games had paired data. Only 15 of those 176 also crossed it in their other games. Overall, 18 of 435 crossed it in the other games and 37 of 436 crossed it across their full observed schedules. These comparisons use a common numerical benchmark. The 176 were initially identified using their appearance-game values, so a lower rate of repeat exceedance in another set of games can also reflect ordinary variability. The paired result above includes the entire target cohort with both types of games.

**Season context.** As a second benchmark we averaged each eligible team's game rates across the season, then took the median across teams in the same year. That reference uses all eligible scorers per team. For the focal players we used rates excluding themselves. In appearance games 321 of 435 exceeded that season-specific benchmark. In other games 200 did, and 172 exceeded it in both. The typical other-game environment was thus close to the middle of its year, while some players encountered consistently high peer scoring.

**What this changes.** The earlier finding describes the scoring environment during the games in which these players received an opportunity. Using that value as a description of their regular roster across the season would overstate teammate scoring for most of them. Game selection, opponents, game situations, and the smaller number of appearance games could each contribute. Box scores alone do not establish why a coach used a player or whether teammates limited his minutes or draft prospects. The observed difference is descriptive. Players sharing teams can share observations.

[Player comparisons](player_paired_summaries.csv) · [Dated game histories and participation flags](paired_game_history.csv.gz) · [Reconstruction script](compare_histories.py)

