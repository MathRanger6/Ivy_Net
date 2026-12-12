# Leave-one-out construction audit — 11 December 2026

## Why we ran this check

Charles asked how much of the downward own-versus-peer PPM slopes, especially the steeper slopes among recorded draftees, comes from the leave-one-out (LOO) construction itself. The aim was to investigate a possible mathematical contribution before using those lines as evidence for scarcity of distinction. The preceding plots, fitted coefficients, player centroids and explorer remain unchanged.

## What was held fixed

The audit uses the exact same eligible positive-minute game records and both existing season views. Each view contains the same 28,355 players: 27,560 with no recorded draft through 2025 and 795 recorded draftees. All-season centroids use 1,858,857 game records; final-season centroids use 701,840. No minimum-minutes rule, final-season choice, draft outcome, sample, smoothing or weighting was changed. Centroid regressions still give every player equal weight.

Full team-game means were computed before restricting focal players by final season or draft status. For every eligible game appearance, the stored peer count equaled the number of other valid players in that team-game, and the stored LOO value matched direct reconstruction from those players. The original own and LOO centroids also matched their saved versions. **This audit found no error in the implemented LOO arithmetic.**

## 1. A paired construction comparison: all four slopes reverse sign

The inclusive diagnostic gives each game appearance its full team-game mean, including the focal player, and then averages that mean over the same games used for his original centroid. The vertical own-performance coordinate is unchanged.

| View | Recorded outcome group | Original LOO slope | Inclusive-mean slope |
|---|---|---:|---:|
| All seasons | No recorded draft | −0.302778 | +0.965258 |
| All seasons | Recorded drafted | −0.868917 | +0.546392 |
| Final eligible season | No recorded draft | −0.382850 | +0.954563 |
| Final eligible season | Recorded drafted | −0.917866 | +0.265226 |

![Original LOO and inclusive diagnostic](LOO_vs_inclusive_all_and_final.png)

The negative sign is sensitive to whether the focal player is included. That is a substantial diagnostic finding. **It is not evidence that the inclusive mean is an unbiased replacement:** including own performance on both axes introduces direct self-inclusion. The difference between the slopes cannot be reported as a percentage of bias or a causal effect. The horizontal variance changes too.

## 2. Exact decomposition at the player-centroid level

Let y_ig be player i's game PPM, M_g the full team-game mean including him, and n_g the number of eligible positive-minute players in the team-game. Then:

LOO_ig = M_g + (M_g − y_ig)/(n_g − 1).

Define the last term as the LOO adjustment. A player above his team-game mean gets a negative adjustment; a player below it gets a positive adjustment. Pool size controls the size of that adjustment.

Average the terms across exactly the same games for each player. This gives the exact centroid identity:

mean LOO_i = mean M_i + mean adjustment_i.

Within each outcome/season group, covariance with own-performance centroid therefore splits exactly into a shared-mean term plus an adjustment term. Divide both terms by the **same original LOO-centroid variance**, and they add to the original OLS slope:

| View | Outcome group | Shared-mean term / LOO variance | Adjustment term / LOO variance | Sum: original LOO slope |
|---|---|---:|---:|---:|
| All seasons | No recorded draft | +0.842876 | −1.145654 | −0.302778 |
| All seasons | Recorded drafted | +0.411728 | −1.280645 | −0.868917 |
| Final eligible season | No recorded draft | +0.822772 | −1.205622 | −0.382850 |
| Final eligible season | Recorded drafted | +0.192242 | −1.110108 | −0.917866 |

![Exact additive slope decomposition](LOO_slope_exact_decomposition.png)

These components are **not** the standalone inclusive-mean regression slopes in the first table: the denominators differ. The decomposition uses the original LOO variance throughout, specifically so the terms add.

For final-season draftees, +0.192242 − 1.110108 = −0.917866. The negative adjustment more than offsets a positive shared-mean association. This happens in all four groups. Because the two terms oppose one another, a ratio of the adjustment to the final covariance can exceed 100%. Such a ratio is **not a meaningful percent of the result that is artificial**. The underlying performance, roles, grouping and selection also determine these covariances.

### The steeper orange line is not simply a larger LOO penalty

In final season, the adjustment contribution is actually slightly less negative for draftees (−1.110) than for players with no recorded draft (−1.206). Draftees have a much smaller positive shared-mean contribution (+0.192 versus +0.823), yielding a more negative net slope. Across all seasons, both a smaller positive component and a more negative adjustment component contribute to the orange–blue difference.

This qualifies the earlier conjecture that the steeper orange line might simply reflect more intense competition among successful players. The slopes alone do not identify that mechanism.

## 3. Supporting within-team-game versus between-team-game check

This is a separate **game-record-weighted diagnostic**, not the player-weighted centroid regression. It must not be substituted for the preceding table.

Within a given team-game, the full mean and peer count are fixed. Even if we inspect only that game's draftees, only its other players, or only its final-season focal records, the centered LOO value equals minus the centered own value divided by the number of peers. Thus:

within-team-game covariance = −within-team-game own-PPM variance / peer count.

We checked that identity directly. We then decomposed game-level covariance into between-team-game and within-team-game components, weighting games by their number of retained focal records:

| View | Outcome group | Between-team-game covariance | Within-team-game covariance | Total |
|---|---|---:|---:|---:|
| All seasons | No recorded draft | +0.006247 | −0.006579 | −0.000332 |
| All seasons | Recorded drafted | +0.001290 | −0.002368 | −0.001078 |
| Final eligible season | No recorded draft | +0.005284 | −0.005606 | −0.000322 |
| Final eligible season | Recorded drafted | +0.000323 | −0.001498 | −0.001175 |

Units are PPM squared; values are rounded here. Exact values are saved in the CSV. Each within term matches the algebraic identity. Every between component is positive; every within component is negative and larger in magnitude.

This confirms that the observed negative game-level covariance is a net result of opposing components. It does not turn the positive between component into a causal peer benefit or the negative within component into a causal peer penalty.

## What we learned for scarcity of distinction

The downward lines are not clean standalone evidence that strong peers suppress performance or recognition. Their signs are tightly connected to the same-game peer construction and to how within-pool comparisons combine with differences across environments. The inclusive sign reversal and exact decomposition establish that sensitivity without changing the underlying players.

This does **not** establish that all negative association is a statistical artifact. LOO removes self-inclusion for a reason; including own performance would mechanically promote a positive association. In a population with independent individual performances, LOO need not create a negative association overall. The within-game identity can coexist with offsetting between-game variation. Consequently, neither this identity nor the inclusive comparison alone supplies a no-competition counterfactual.

The scarcity-of-distinction hypothesis remains open. Opportunity, role allocation, sorting, selection into draft outcome groups and the shared-game measurement could all contribute to the observed relationships. To separate those explanations, a later diagnostic could measure teammates from other games or otherwise define a justified null model. No permutation test, independent-game peer estimate or causal model was run in this audit.

For now, retain these centroids as descriptive summaries, retain the LOO and inclusive measures with their distinct meanings, and do not interpret the negative slopes as the missing evidence of congestion. The same-performance/different-peers selection comparison remains a separate question.

## Saved evidence and preservation

- [Original-versus-inclusive figure](LOO_vs_inclusive_all_and_final.png).
- [Exact slope decomposition figure](LOO_slope_exact_decomposition.png).
- [Player-level means, adjustments and membership](player_membership_and_components.csv.gz).
- [Centroid regression and covariance decomposition](centroid_covariance_decomposition.csv).
- [Supporting game-level decomposition](game_level_within_between_decomposition.csv).
- [Fingerprints of preserved source data, existing figures and current explorer](preservation_manifest.json).

Checks reconciled peer counts, direct LOO reconstruction, original centroids, exact covariance identities and game totals. Both new figures were visually reviewed. All protected prior files were verified unchanged. No manuscript was edited.

