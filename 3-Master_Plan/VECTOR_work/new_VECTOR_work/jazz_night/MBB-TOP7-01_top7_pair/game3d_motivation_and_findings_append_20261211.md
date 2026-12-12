
### 11 December 2026 — from season averages to games: opportunity, performance and peer context

**Status:** First exploratory 3D view and companion panels built. No manuscript figure, band-of-excellence boundary, final-season rule or model parameter is locked. All earlier versions remain available. This entry records the ideas that motivated the exploration, not just its numerical output.

#### The question that moved us here

The preceding work compared players within season-PPM bands across teammate environments. When we inspected the upper-peer bins, some players had high scoring rates over relatively few minutes. The immediate methodological temptation was to require more minutes to obtain a more stable estimate. Charles pointed out that this could discard precisely the individuals the research seeks to understand: players who demonstrate productive performance in the limited opportunity available to them, while surrounded by strong teammates.

The organizing question therefore became:

> What did a player accomplish with the minutes he actually received, who else was producing around him in that game, and how does that record relate to eventual recognition?

This is a more specific question than asking which season-level scoring rate predicts selection. It brings us back to **scarcity of distinction**: an individual needs an opportunity to perform, must accomplish something with that opportunity, and must become distinguishable enough to receive recognition. Peer environments may matter at more than one of these stages. We want to see whether the data support that possibility, including the possibility that they do not.

#### Why brief performances remain in the study

Charles's example was a player scoring ten points in five minutes. That is an excellent recorded scoring showing. It is not evidence that the performance is repeatable, but limited repetition is not evidence that it cannot be repeated either. The observational question should remain open rather than being resolved by automatically excluding the player.

Charles also raised a specialist-role analogy: a lacrosse player may enter specifically for faceoffs and leave afterward. Limited participation can reflect specialization, not simply inability to earn a larger role. This motivates asking whether opportunities and selection are structured around particular contributions. It does **not** establish that the basketball players in these plots are specialists, that scouts use a particular set of roster categories, or that scoring rate captures those contributions. Those mechanisms would require additional evidence.

The working decision remains to retain low-minute players already eligible for the current analysis and keep minutes visible. We distinguish limited participation from uncertainty about future performance and from actual recording errors. Calling a showing “clutch” would additionally require information about game circumstances; points and minutes alone cannot establish that description.

#### Why a game-level view adds something—and what would be mathematically redundant

Season PPM is total season points divided by total season minutes. When the underlying positive-minute records are consistent, it is also the minutes-weighted average of game PPM. Merely averaging the same game rates with minute weights would recreate that season measure. An unweighted game average would change the weight given to short appearances; it would not automatically be a better talent measure. Positive-point/zero-minute anomalies require resolution before applying this identity to a particular corrupted record.

The new information sought here is the **pairing in time**: the focal player's minutes and points are attached to other teammates' performance in that same game. A season average can hide when a productive short showing occurred and which teammate environment accompanied it. We have not yet accumulated those game environments into a new career or season score.

Rather than prematurely combining opportunity, performance and pressure into a single index, the first display keeps them as three separate coordinates:

- Minutes in the game: observed participation, not a complete measure of opportunity quality.
- Points in the game: observed scoring production. The slope from the origin in a minutes-versus-points panel gives that game's PPM when minutes are positive.
- Other teammates' mean game PPM: realized peer scoring, defined precisely below.

Color identifies whether the player has a recorded draft selection through 2025. This is a **3D scatterplot, not a fitted surface** and not an estimate of selection probability at each coordinate. It also is not yet a controlled comparison of equally talented players.

#### The pressure definition used in this first version

We use **same-game leave-one-out mean teammate PPM**. For each player-game, take the other eligible teammates in the same team and game who have positive recorded minutes and finite, nonnegative points. Calculate each teammate's points divided by minutes, then take the equal-weight mean. Exclude the focal player. At least one teammate with a defined rate is needed.

“Eligible” retains the existing player–team–season rules: more than ten recorded team games and at least twenty total player minutes in that team-season, with placeholder names excluded. No additional per-game minutes minimum was introduced. The peer group is constructed from eligible teammates **before** restricting the focal display to final season; it is not restricted to teammates whose own final season happens to coincide.

This is a transparent first proxy for the surrounding realized performance. It is **not the formal threshold-based roster-pressure construct**, does not use theta, and is not a fitted congestion term. It is not a pregame measure of teammate ability, a record of who shared the court, or a complete roster of competitors for minutes. Teammates who never play can still constrain opportunity, but cannot supply a same-game scoring rate. A short, high-rate teammate appearance receives the same weight as another valid teammate appearance in this particular mean; whether that is the best pressure definition remains open.

Same-game production can also reflect common pace, opponent strength, game circumstances and the allocation of scoring opportunities. Leaving the focal player out removes his direct contribution to the mean; it does not remove these dependencies or establish a causal peer effect.

#### All seasons and final season: what stayed fixed

Both views cover 2009–2025 and represent the same **28,355 players**, including **795 recorded draftees**, in the expanded exploratory sample. No focal own-performance band is applied in this initial broad view. The all-seasons view includes games from all 72,490 eligible player–team–seasons. The final-season view includes games from each player's exact saved final eligible team-season, including the established most-minutes team choice when applicable. Its identities and season point/minute totals reproduce the saved membership file.

We have **not** adopted a new last-observed-season rule, reinstated previously excluded sub-twenty-minute seasons, substituted a higher-minute earlier season, or imposed a higher participation floor. The earlier discussion about final-season representation remains unresolved. These plots do not silently decide it.

A player's recorded draft label is repeated on his game rows. Thus 795 drafted people generate many orange observations; the games are not independent draft decisions. Players with longer observed careers contribute more rows in the all-seasons view. “No recorded draft by 2025” is deliberately different from known lifetime nonselection. Recent final-season players remain included in this pilot; incomplete future follow-up is not resolved by coloring their records blue.

#### The plots and how to read them

![Game-level minutes, points and same-game teammate performance: all seasons and final eligible season](game3d_opportunity_performance_peer_v1_20261211_3D.png)

The 3D figure uses a reproducible uniform sample of **30,000 game records per view**, without deliberately balancing the outcomes or players. This keeps the display manageable; it is not the entire dataset. The full observations remain saved. The interactive explorer uses exactly these samples, permits rotation and inspection of records, and can isolate short appearances as a **display choice only**.

![Full-data minutes and points within four same-game teammate-performance ranges](game3d_opportunity_performance_peer_v1_20261211_companion_panels.png)

The companion panels include **every plottable record**, grouped at identical minutes/points coordinates. Marker area increases with the logarithm of the count. The two colors can overlap, and orange is drawn over blue; their visible areas are **not** draft rates. Columns separate peer mean PPM into 0–<0.2, 0.2–<0.4, 0.4–<0.6, and ≥0.6. These are descriptive display intervals, not fitted thresholds or proposed BOE borders. Dotted lines show game PPM of 0.5, 1 and 2. No winsorization or axis clipping was added.

#### Accounting for brief appearances, nonparticipation and quality flags

- **All seasons:** 2,296,939 eligible source rows; 2,296,090 can be plotted on all three coordinates. These include 176,365 positive-minute appearances shorter than five minutes and 424,646 explicit nonparticipation entries displayed at the origin. The remaining 849 rows lack usable coordinates or a defined peer mean.
- **Final eligible season:** 904,284 eligible source rows; 904,009 are plottable. These include 70,543 positive-minute appearances shorter than five minutes and 196,799 explicit nonparticipation entries at the origin. The remaining 275 rows lack usable coordinates or a defined peer mean.

An explicit DNP flag with zero/missing minutes and zero/missing points is displayed at (0,0); the original missing values remain in the saved data. We do not infer nonparticipation from an unobserved player-game, and DNP does not become a zero-PPM observation. These origin markers represent recorded nonparticipation, not proof of low ability.

There are also **429 all-season rows, including 176 final-season rows, with positive points and zero/missing minutes**. Their numeric focal coordinates are retained where plottable and flagged; their undefined individual PPM does not enter the peer mean. No minutes were invented or corrected. A total of 4,399 all-season focal rows and 1,716 final-season focal rows belong to team-games containing at least one such eligible-player anomaly. This is a specific quality flag, not an exhaustive count of all possible box-score errors. Source verification remains separate from the decision to retain genuinely brief performances.

#### What we learned from the first view

1. **The proposed representation is feasible.** We can retain brief appearances and see production, participation and the realized teammate environment together without forcing them into one new score. The same season PPM can conceal very different patterns along the minutes/points dimension.
2. **The flat panels are easier to inspect than the static 3D cloud.** The 3D cloud is dense, particularly near the origin and common scoring levels. Rotation helps, but the companion panels make the overlap and range of observed showings more legible. Neither should be read as a selection-probability surface.
3. **Most records occupy the middle peer range.** Approximately 82% of plottable records in each view have peer mean PPM between 0.2 and 0.4. The ≥0.6 panels contain 10,690 all-season records and 4,581 final-season records. Apparent differences at that extreme need their smaller coverage kept visible; these are game counts, not independent player counts.
4. **Drafted and other players' game records overlap substantially.** The pictures do not establish that a productive short appearance in a strong peer environment leads to lower selection, nor do they refute that possibility. A few orange or blue dots at particular coordinates cannot settle the question, especially with repeated players and unequal observation counts.
5. **“Roster pressure” still needs a deliberate operational choice.** Realized peer production answers what the other participating teammates did. It does not fully answer who competed with the focal player for a role or minutes. This distinction is a finding about the measurement task, not a reason to discard the exploration.

#### The next bounded question—not a new filter decision

Before building a new cumulative metric, decide whether the game-specific peer axis should describe **what teammates did in that game**, or **the roster's demonstrated strength before that game**. The latter would require a separately specified history and a way to represent teammates who did not participate. We can compare these definitions while preserving the present version; neither should be selected because it produces a preferred downturn.

After that choice, a focused comparison of similar observed minutes/points showings across peer contexts can be designed with player-level outcomes and repeated observations handled explicitly. We have not yet done that inference or established the best BOE band. The immediate result is a documented way to inspect the phenomenon Charles described, with its motivation and boundaries intact.

#### Saved products and return point

[3D PNG](game3d_opportunity_performance_peer_v1_20261211_3D.png) · [companion PNG](game3d_opportunity_performance_peer_v1_20261211_companion_panels.png) · [interactive explorer source](MBB-game-opportunity-peer-explorer.canvas.tsx) · [full eligible game records](game3d_opportunity_performance_peer_v1_20261211_game_membership.csv.gz) · [cohort accounting](game3d_opportunity_performance_peer_v1_20261211_cohort_counts.csv) · [peer-range accounting](game3d_opportunity_performance_peer_v1_20261211_slice_counts.csv) · [quality flags](game3d_opportunity_performance_peer_v1_20261211_quality_flags.csv.gz) · [full-data coordinate counts](game3d_opportunity_performance_peer_v1_20261211_point_occupancy.csv.gz) · [display sample](game3d_opportunity_performance_peer_v1_20261211_display_sample.csv.gz) · [definitions and source fingerprints](game3d_opportunity_performance_peer_v1_20261211_provenance.json).

**Return point:** Inspect whether the separation of opportunity, performance and realized peer production addresses the motivating question. Keep the low-minute players, preserve the existing season-level comparisons, and resolve the meaning of the peer axis before fitting a new score or changing eligibility. No manuscript was edited.
