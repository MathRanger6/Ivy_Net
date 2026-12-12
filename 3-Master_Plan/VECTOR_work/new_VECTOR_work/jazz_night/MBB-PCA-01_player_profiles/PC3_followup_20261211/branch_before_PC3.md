# MBB-PCA-01 — player profiles before revealing draft outcomes

**Opened:** 11 December 2026  
**Status:** Initial three-variable PCA completed; draft labels revealed only after the fit and unlabelled scores were saved. Exploratory, no clustering or prediction model fitted.  
**Parent exploration:** MBB-TOP7-01, particularly the player centroids, LOO construction audit, and narrow own-PPM-band comparison. All preceding results remain intact. No manuscript changes.

## Why Charles opened this branch

Charles asked whether the unsupervised learning he studied in graduate school could help identify player profiles, rather than continuing to specify every band by hand. The preceding 0.45–0.50 mean-game-PPM comparison held observed scoring rate fairly close but revealed substantial differences in playing time across peer environments. Its sparse upper tail did not yield a clear interpretation of congestion.

The new question is: **How do performance, opportunity and peer environment vary together across players, before we use draft outcomes to interpret the patterns?** After the unsupervised map is fixed, we can ask where recorded draftees appear. This is a change in the way we describe players, not a new filter intended to recover a preferred curve.

Charles's instruction: “Let's try PCA with one record per player, keeping draft status out until we look at the results. Which variables should we start with? Document our reasoning and actions in a new branch record.”

## Starting variables and why

| Dimension | Saved variable | Meaning | Reason for including |
|---|---|---|---|
| Observed own performance | mean_game_ppm | Arithmetic average of the player's game-specific points per minute | Preserves the game-level scoring-rate concept being explored |
| Playing opportunity | mean_minutes | Arithmetic average of minutes played per eligible game | Keeps opportunity visible rather than treating a similar scoring rate as equal exposure |
| Realized peer environment | mean_peer_ppm | Arithmetic average of same-game leave-one-out teammate PPM | Describes the teammate scoring environment accompanying those games |

Each centroid averages the same eligible positive-minute games across all three coordinates. Each player has equal weight in the PCA. Within a centroid, games have equal weight; seasons are not first given equal weight. Mean game PPM is not total points divided by total minutes.

The peer measure remains realized teammate production. It is not a pregame measure of latent talent, a fitted roster-pressure threshold, or a causal congestion effect. The LOO construction audit remains relevant.

**Why only three variables initially:** these directly represent the three dimensions Charles wants to keep separate. PCA on three inputs is a transparent first description, not an attempt to exploit every available basketball statistic. Raw point totals, pooled PPM and multiple overlapping scoring summaries would partly repeat information already present. Game counts, career length and total minutes can also describe coverage and accumulated opportunity. Variability measures may be useful later, but their precision depends on how many games were observed. They were not included in this first fit.

Player identifiers serve only for linkage. Draft status, draft year and pick are not inputs. Position, team, calendar year and names are not inputs. No top-7% or 0.45–0.50 restriction was used.

## Population and execution

Both views contain the same 28,355 distinct players, one row per player within each view. They were fitted separately, not stacked into 56,710 independent people.

- **Primary:** final eligible player-team-season, retaining the previously established final-season and team-selection rule.
- **Comparison:** all eligible games across the 2009–2025 college window.

All three inputs are complete and finite. No imputation or new exclusion was needed. Existing team-season and player-season eligibility remains unchanged. Low-minute players remain; no clipping, winsorization, log transformation, sampling or additional minutes/game threshold was introduced.

Actions, in order:

1. Saved the input-selection reasoning and procedure in [the specification](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/decision_before_fit.md).
2. Loaded only player IDs, season-view labels and the three input columns. Draft status was not read by the fitting process.
3. Standardized each input using its mean and population standard deviation within its season view.
4. Fitted deterministic full-SVD PCA, retaining all three components. Component signs were oriented so their largest absolute coefficient is positive; signs otherwise have no substantive meaning.
5. Saved unlabelled scores, coefficients, variance shares, plots, source fingerprints and the [frozen fit](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/fit_frozen.json).
6. Inspected the unlabelled maps and component weights.
7. Loaded draft labels in a separate step and joined them to the fixed coordinates. Did not refit, change features, change the sample, select axes using draft separation, or assign clusters.
8. Saved both an overlay and separate within-group percentage maps to avoid confusing the much larger non-recorded-draft group with a different distribution shape.

PCA centers but does not automatically put inputs on comparable scales; explicit standardization prevents the units of minutes from dominating merely because of their numerical magnitude. Standard scaling is sensitive to extremes. See [PCA documentation](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.PCA.html) and [StandardScaler documentation](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.StandardScaler.html). The installed implementation was scikit-learn 1.9.1; its version is saved with the fit.

## What the unlabelled analysis showed

![PCA unlabelled all pairs](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_unlabelled_all_pairs.png)

*Unlabelled player profiles in all three component-pair projections. Each row is a separate season-view fit; all players remain.*

| View | PC1 | PC2 | PC3 | First two combined |
|---|---:|---:|---:|---:|
| Final eligible season | 56.88% | 30.43% | 12.69% | 87.31% |
| All seasons | 55.94% | 30.98% | 13.08% | 86.92% |

These percentages describe variance in the **three standardized inputs**. They are not percentages of talent explained, draft outcomes predicted, or congestion accounted for.

![PCA component weights](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_component_weights.png)

*Component weights and variance shares. Coefficients describe combinations of standardized inputs, not effects on drafting.*

The coefficients are similar across the two views. For final season, the component scores are approximately:

- PC1 = 0.631 × standardized own PPM + 0.680 × standardized minutes − 0.373 × standardized peer PPM.
- PC2 = 0.413 × standardized own PPM + 0.113 × standardized minutes + 0.904 × standardized peer PPM.
- PC3 = −0.656 × standardized own PPM + 0.725 × standardized minutes + 0.210 × standardized peer PPM.

In plain language, the first direction emphasizes higher own scoring rate and more playing time alongside lower peer scoring rate. The second mostly follows peer scoring rate, with a positive own-scoring contribution. The third contrasts minutes with own scoring rate, with a smaller peer contribution.

**PC3 must not be discarded merely because it explains less variance.** The contrast between high observed scoring rate and limited opportunity is central to Charles's question. A lower-variance direction can still be substantively important. All three components and all pair projections were preserved.

The unlabelled plots visually resemble a continuous cloud with tails rather than clearly separated islands. This is a visual description, not a formal demonstration that no useful clusters exist. PCA itself does not discover or validate discrete groups.

As an initial description of extremes, the 284 players with the largest standardized squared distances from the mean contribute 6.53% of total squared distance in final season and 7.71% in all seasons. No one was removed. This is not a completed robustness test; alternative scaling could be considered later if needed.

## What happened when draft labels were revealed

![PCA draft status overlay](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_draft_status_overlay.png)

*Draft status revealed after fitting: orange rings identify recorded draftees; blue points identify players without a recorded draft by 2025.*

There are 795 players with recorded draft selections and 27,560 without a recorded draft in each view. Draftees concentrate toward higher PC1 and moderately positive PC2, but occupy a region that also contains many other players. This is enrichment within an overlapping population, not a discovered drafted-only cluster.

| View and recorded outcome | Mean own game PPM | Mean minutes/game | Mean peer PPM | Mean PC1 | Mean PC2 |
|---|---:|---:|---:|---:|---:|
| Final season, no recorded draft | 0.2959 | 18.40 | 0.3140 | −0.049 | −0.018 |
| Final season, recorded drafted | 0.4901 | 30.84 | 0.3116 | 1.684 | 0.638 |
| All seasons, no recorded draft | 0.2837 | 17.24 | 0.3127 | −0.048 | −0.021 |
| All seasons, recorded drafted | 0.4462 | 28.22 | 0.3146 | 1.649 | 0.737 |

The drafted players' higher average PC2 must **not** be read simply as stronger peers: PC2 also includes own PPM. Indeed, the group-average peer PPM values are close, and their direction differs between the two views. The original-variable summaries help prevent an overly simple interpretation of the rotated axes.

Percentage maps use 50 × 50 cells over the full coordinate bounds fixed from the unlabelled fit, with the same boundaries for both outcome groups within a view. Each group's cells sum to 100%, and the color scale is shared. These show where members of each group lie, not the probability of drafting at a given coordinate. Different fits and coordinate ranges across season views mean individual cells should not be treated as identical physical environments.

![PCA draft status reveal normalized](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_draft_status_reveal_normalized.png)

*Separate outcome-group distributions, normalized to 100% within each group. Color is the percentage of the group in each cell, not the probability of drafting.*

## Interpretation and decisions

This first pass organizes the dimensions coherently and shows that observed draftees are concentrated in a particular part of that joint distribution. It does not establish a new congestion result or show that unsupervised learning can predict draft outcomes accurately.

With three components from three inputs, PCA is a rotation of standardized information already present. A two-component display compresses that information; retaining all three preserves it. The earlier LOO arithmetic is not removed by rotating coordinates. Neither negative peer coefficients nor drafted-player concentration identifies a causal peer effect.

The outcome remains “recorded draft by 2025.” No recorded draft is not verified lifetime nonselection for all recent players. This is a retrospective descriptive fit using the whole observed population, not a prospective prediction exercise. No holdout accuracy, classification threshold, cluster count or causal estimate is reported.

**Decision:** retain this as an exploratory branch, with a clean three-variable baseline. Do not replace the manuscript's measures or figures on this evidence. Do not add many correlated statistics merely to improve visual separation.

**Next question, not executed here:** inspect the PC3 contrast alongside the original PPM and minutes coordinates to understand the high-scoring/low-opportunity players. If the scientific question calls for discrete profiles, clustering would be a separate step requiring stability checks and a defensible choice of inputs, rather than naming clusters from this picture. Additional variability or exposure-history inputs should be added only in separately recorded sensitivity runs.

## Saved artifacts and verification

- [Unlabelled PCA, all component pairs and both views](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_unlabelled_all_pairs.png)
- [Component coefficients and variance shares](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_component_weights.png)
- [Draft labels revealed on fixed coordinates, normalized groups](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_draft_status_reveal_normalized.png)
- [Draft-status overlay](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PCA_draft_status_overlay.png)
- [Unlabelled player scores](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/unlabelled_player_scores.csv.gz)
- [Scores with outcomes joined after fitting](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/player_scores_with_labels_revealed.csv.gz)
- [Exact coefficients and component correlations](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/component_weights.csv)
- [Variance explained](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/explained_variance.csv)
- [Original-variable summaries](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/input_summary.csv)
- [Input correlations](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/input_correlations.csv)
- [Post-reveal group summaries](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/post_reveal_group_summary.csv)
- [Frozen fit and source fingerprints](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/fit_frozen.json)
- [Verification of the separate label-reveal step](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/reveal_receipt.json)

Checks confirmed unique player IDs within each view, complete finite inputs, equal 28,355-player totals, standardized means and variances, orthogonal components, and full reconstruction from all three components. The outcome join was one-to-one and reconciled 795 recorded draftees per view. Every percentage-map count reconciled to its group total. Frozen fit artifacts were verified unchanged after revealing labels. All four figures were visually inspected. Source centroids, earlier plots, the interactive explorer and manuscripts were not changed.

