# Player centroids of game experience — 11 December 2026

## The question and why it arose

Charles proposed a bridge from the game-level exploration back to individual players: each game already has coordinates describing opportunity, performance and the peer environment. Instead of plotting every game, place each player at the centroid of his games. Produce both all-season and final-season views.

The motivation is to retain the low-minute players whose high scoring rates amid strong teammates prompted the scarcity-of-distinction discussion, while making the unit on the graph match the unit of the draft outcome. The previous frequency charts represented game records, so a player with a longer observed career appeared more often. Here every retained player contributes exactly one dot in each view. This is an exploratory representation, not adoption of a new canonical performance measure or a fitted selection model.

## Exact construction

For each player and each view, average the following over the **same set of eligible positive-minute game records**:

1. Minutes played.
2. Game points divided by game minutes.
3. The saved same-game leave-one-out peer PPM: the equal-weight mean of other eligible teammates' valid individual game PPM.

Thus centroid = (mean minutes, mean game PPM, mean same-game peer PPM). Every game has equal weight within that player. Every player has equal dot size in the display. All-season averages use all retained games across 2009–2025; they are not equal-weight averages of season means. Seasons with more games contribute more games.

The third coordinate describes realized teammate performance. It is not the threshold-based roster-pressure measure from the model. The peer group is computed at the game level before any final-season restriction or split by draft status.

The final view uses the pre-existing final eligible player–team–season choice, including the existing highest-minutes team choice where needed. It does not redesign the final-season rule.

The existing team-season >10 games and player-team-season ≥20 minutes restrictions remain. There is **no new per-game minutes floor**, no new player exclusion, sampling or winsorization. Games with positive minutes and zero points contribute a zero game PPM. Zero-minute game PPM is undefined: those records remain in the source, but cannot enter this three-coordinate centroid. Each player's source count and count without a complete positive-minute coordinate are saved. All 28,355 retained players have at least one valid coordinate in each view, so this step loses no players.

### This changes the performance weighting

The mean of game PPM is generally different from total points divided by total minutes. For an imaginary two-game record of 10 points in 5 minutes and 15 points in 30 minutes, mean game PPM is (2 + 0.5)/2 = 1.25. Total points divided by total minutes is 25/35 ≈ 0.714. Neither number is an arithmetic error: one gives each game equal weight, the other weights each game's rate by its minutes.

The centroid implements Charles's proposed equal-game representation. The pooled ratio is saved alongside it for comparison, but is not substituted into the centroid's performance coordinate. A brief appearance therefore retains its full game-level weight. This may preserve the phenomenon of interest and also gives short appearances considerable influence; that weighting is explicit rather than hidden.

## Accounting and first observations

| View | Recorded draft status through 2025 | Players | Contributing games | Median games/player | Median mean minutes | Median mean game PPM | Median mean peer PPM |
|---|---|---:|---:|---:|---:|---:|---:|
| All seasons | No recorded draft | 27,560 | 1,799,860 | 60 | 17.407 | 0.281 | 0.311 |
| All seasons | Recorded drafted | 795 | 58,997 | 68 | 28.973 | 0.438 | 0.315 |
| Final eligible season | No recorded draft | 27,560 | 675,637 | 28 | 18.226 | 0.289 | 0.312 |
| Final eligible season | Recorded drafted | 795 | 26,203 | 34 | 31.719 | 0.483 | 0.311 |

These are medians of player-level coordinate means, not game-weighted medians. The two views contain the same player identities.

The clearest descriptive difference is in average playing time and own scoring rate: the draftee distribution occupies higher values, particularly in the final-season view. The marginal median peer averages are close in the two outcome groups, around 0.31 PPM. That does **not** answer whether comparable performers experience different outcomes in different peer environments; it does not establish an absence of peer effects. It does show why the three coordinates should remain separate rather than being combined into an unvalidated score.

Low-minute appearances remain represented: 20,691 players with no recorded draft and 196 draftees have at least one retained under-five-minute appearance in the all-season view; the corresponding final-season counts are 13,654 and 33. Some non-draftee centroids summarize only one game; the smallest draftee count is three in each view. A dot is a player summary, not a claim of equal measurement precision.

## What a centroid retains and loses

This gives a direct player-level link between average game experience and recorded draft outcome. It avoids counting a long career as more outcome observations.

It does not preserve within-player spread, ordering, changing roles, or the pairing of unusually high scoring performances with unusually strong peer games. Two players can share a centroid while having very different game histories. In particular, a centroid alone cannot say that a player's exceptional showing happened when peer pressure was strongest.

The export therefore also saves game counts, observed season range, minimum/maximum game minutes, standard deviations of all three coordinates, and population covariances of game PPM with peer PPM and with minutes. Original game records remain unchanged. These supplementary fields are retained for investigation; they are not used to weight or filter this display.

Recorded draft by 2025 is the same inherited outcome label; no recorded draft is not verified lifetime nonselection. Centroid charts are descriptive, not estimates of draft probability or causal effects. They do not yet supply the same-performance/different-peer comparison.

## Outputs and operation

- [Four-panel 3D comparison](centroids_3D_all_and_final.png): all-season and final-season rows; separate outcome columns; identical full-range axes; no dot sampling.
- [All-season planar projections](centroids_projections_all_seasons.png).
- [Final-season planar projections](centroids_projections_final_season.png).
- [Saved offline player explorer](player-centroids.html): open in Safari or Chrome via Finder. Drag rotates both outcome panels; choose season view and 3D or planar projection; search a player name or ESPN identifier, or click a dot to inspect his coordinates and game count.
- [Player-level centroid export](player_centroids.csv.gz).
- [Summary counts and medians](summary.csv).
- [Definitions and source fingerprint](provenance.json).

Live preview while the existing local server runs: http://127.0.0.1:8768/player-centroids.html . The saved HTML has embedded data and works without that server when opened directly in a browser.

Validation reconciled both views with the existing positive-minute game counts, confirmed unique player rows and identical player membership, independently recomputed a sample of centroids including the fewest-game cases, and verified source and prior figure fingerprints. Browser checks confirmed season switching, player lookup, planar projection and rotation. The saved static plots were visually inspected. No manuscript changed.

## Delivery correction for the preceding explorer

The earlier frequency explorer's canvas source link opened as code in Codex. A standalone browser version now exists at [frequency explorer](../explorer_browser/basketball-frequency-explorer.html), with the same embedded coordinate counts and tested controls. This is a delivery correction, not a data or method change. All preceding files remain.

## Return point

Inspect player identities and the broad relationship among mean minutes, mean game PPM and mean peer performance. Before promoting this to a main comparison, decide whether equal-game averaging matches the scientific question better than the existing pooled PPM and how much within-player variation must remain visible. Do not treat centroid aggregation itself as evidence that a peer effect has appeared or disappeared.



## Overlay addition — 11 December 2026

Charles requested a common 2D plot to see where recorded draftee and other-player centroids overlap. Added [minutes–PPM overlays for both season views](centroids_overlay_minutes_ppm_all_and_final.png) and an “Overlaid 2D / Separate panels” selector to the existing explorer. All 28,355 players, equal-game centroids, positive-minute eligibility and full axis limits are unchanged. The overlay can also show the other two planar projections.

Blue filled dots denote no recorded draft through 2025; orange open circles denote recorded draftees and are drawn last for visibility. Marker treatment differs deliberately; colored area is not normalized density, sample proportion or draft probability. The minutes–PPM projection averages over each player's peer environments; it does not fix peer performance.

The plotted groups overlap in minutes–PPM space, with recorded draftees concentrated toward higher minutes and scoring rates. Overlap in a two-coordinate projection does not mean identical third-coordinate peer exposure or identical game histories. The overlay is a descriptive aid, not a test of conditional selection.

All separate PNGs and data remain intact. The earlier browser version is also preserved as [original separate-panel explorer](player-centroids-separate.html); the updated explorer retains its separate-panel mode and 90-degree elevation.


## Peer-performance versus own-performance overlay — 11 December 2026

**Charles's question:** Put peer performance on the horizontal axis and own performance on the vertical axis, with both outcome groups overlaid, for all seasons and final eligible season. Preserve the preceding versions and document the comparison.

**Purpose:** The minutes–PPM overlay showed where players with different recorded outcomes occupy similar opportunity/performance coordinates. This projection instead shows where those outcomes lie in the joint distribution of each player's average own scoring rate and average same-game teammate scoring rate. It makes the peer coordinate visible while removing minutes from the displayed axes.

[All-season and final-season peer–own overlays](centroids_overlay_peer_own_ppm_all_and_final.png).

**Construction held constant:** Same 28,355 players in each view, including 795 recorded draftees; no additional eligibility restriction or sampling. Horizontal coordinate is each player's equal-game average of the saved same-game leave-one-out teammate PPM; vertical coordinate is his equal-game average of individual game PPM. These are the existing centroid coordinates. Horizontal limits are 0–0.7 and vertical limits 0–1.4 in both views, matching the existing separate peer–own projections. Blue filled dots denote no recorded draft through 2025 and orange open circles denote recorded draftees; orange is drawn last, with the same marker treatment as the preceding overlay.

**What is visible:** Recorded draftees occupy much of the same central peer-performance range as the larger group, but are concentrated higher on the own-performance axis. There is visible overlap between groups at similar own/peer coordinate combinations. The final-season draftee cloud is shifted toward higher own PPM relative to its all-season counterpart; the previously computed median player mean game PPM is approximately 0.438 across all seasons and 0.483 in final season. The two outcome groups' median peer coordinates remain near 0.31. These are descriptive locations, not fitted relationships or an overlap coefficient.

**What this comparison does not settle:** Neither own performance nor minutes is held fixed. Overlap in two centroid coordinates does not imply equal opportunity, equal underlying ability, equal game-to-game variability or equal draft follow-up. Nor do sparse orange points at extreme peer values by themselves establish reduced selection there: the number and characteristics of eligible players also matter. This is not a draft-rate curve or evidence of an inverted U. Visible color area is not normalized density or a selection probability. The peer coordinate remains realized teammate production rather than fitted roster pressure.

**Preservation and use:** The minutes–PPM overlay, all separate figures, original explorer and centroid data remain. The existing explorer supports this view under “Draft groups: Overlaid 2D” and “View: Peer PPM vs game PPM”; switch “Season view” for the two cohorts. The source centroid file's fingerprint was checked unchanged. The new two-panel figure was visually inspected.

**Return point:** Use this display to locate comparable own-performance regions and inspect individuals. A later restricted-band or adjusted comparison would be needed to examine selection across peer environments among comparable players; no new band or causal claim is chosen here.



## Dotted OLS fits for peer–own centroids — 11 December 2026

Charles asked to add orange and blue dotted ordinary least squares (OLS) lines to the peer-performance versus own-performance overlay, for both season views.

Each of four regressions fits **mean game PPM = intercept + slope × mean same-game peer PPM**, separately by season view and recorded draft status. Every player contributes one equally weighted observation; number of games does not weight the regression. Intercepts are estimated, not constrained to zero. All existing observations remain. Lines are drawn only between the minimum and maximum observed peer PPM in their respective groups. No confidence bands or significance claims are included.

| View | Group | Players | Intercept | Slope | R² |
|---|---|---:|---:|---:|---:|
| All seasons | No recorded draft by 2025 | 27,560 | 0.378336 | −0.302778 | 0.008112 |
| All seasons | Recorded drafted by 2025 | 795 | 0.719497 | −0.868917 | 0.065083 |
| Final eligible season | No recorded draft by 2025 | 27,560 | 0.416089 | −0.382850 | 0.012429 |
| Final eligible season | Recorded drafted by 2025 | 795 | 0.776121 | −0.917866 | 0.085404 |

[Both season views with dotted fits](centroids_overlay_peer_own_ppm_OLS_all_and_final.png) · [Exact coefficients and observed x-ranges](peer_own_OLS_coefficients.csv) · [Settings and preservation fingerprints](peer_own_OLS_provenance.json).

All four slopes are negative, and the orange slope is more negative in both views. The fitted linear relationships explain relatively little of within-group own-performance variation (approximately 0.8–1.2% for the blue group, 6.5–8.5% for the orange group). No test of differences between slopes was conducted.

These are unadjusted descriptive trends **within outcome groups**, not regressions of selection on peer performance. Minutes, team context and other differences remain uncontrolled. Conditioning on draft outcome and constructing peer measures from shared games matter to interpretation; the slopes do not establish peer suppression or a causal congestion effect.

The preceding figures without fits are preserved, along with a pre-fit browser snapshot. A checkbox in the current explorer toggles the lines in both overlaid and separate peer–own views. Other projections retain their previous meaning. The data are unchanged. OLS coefficients were checked against the centered covariance/variance identity; mean residuals were checked near zero. Static layout and browser controls were verified.



## LOO construction audit — 11 December 2026

All four slopes reverse sign with the inclusive mean; an exact decomposition shows opposing shared-mean and LOO-adjustment components. This is construction sensitivity, not an identified percentage of bias or causal congestion. [Read the full audit and figures](LOO_construction_audit_20261211/README.md). All prior plots and the existing explorer remain unchanged.


## Starting band recommendation — 11 December 2026

Recommend 0.45 ≤ mean game PPM < 0.50, final season primary: 1,929 players and 164 recorded draftees. Same all-season interval: 1,298 and 137. Counts and peer support were inspected before any peer-specific draft-rate curve. [Full rationale, candidates and caveats](own_band_choice_20261211/README.md).


### 11 December — narrow-band draft-rate comparison

See [0.45–<0.50 PPM band: rates, uncertainty, own performance and minutes](own_band_045_050_peer_rates_EW8_20261211/README.md). Earlier plots and the interactive explorer remain unchanged.
