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



## 11 December 2026 — PC3 and high-scoring, low-minute players

### Question and purpose

Charles asked: “Let's look at PC3 and see what it tells us about the high-performing, low-minute players. Show drafted and non-drafted players, walk me through it in plain English, and update our new branch record.”

This follows the initial PCA finding that the third component contrasts playing time with scoring rate. The aim is to inspect that contrast using the original measurements, rather than assume that a low component score identifies a single kind of player.

### What remained fixed

The existing three-input PCA, standardization, component orientations and player scores were not refitted or changed. All 28,355 players remain in each season view. No low-minute exclusion, new game requirement, outcome relabelling, clustering or prediction model was introduced. This is a descriptive follow-up after labels were revealed, not a new blind discovery exercise.

The coefficient signs matter: final-season PC3 is approximately −0.656 times standardized own game PPM, plus 0.725 times standardized mean minutes, plus 0.210 times standardized peer PPM. The all-season coefficients are similar. Higher own PPM pushes this score down; more minutes pushes it up; peer PPM also pushes it up with a smaller coefficient. These are directions in the standardized data, not causal effects.

**Plain English:** PC3 acts like a balance between scoring rate and playing time, with some influence from the teammate environment. A player can land at its low end because he played very little and scored reasonably well, or because he scored exceptionally well despite playing substantial minutes. It is not a direct measure of “talent denied opportunity,” a minutes-adjusted residual, or an isolated congestion term.

### How we inspected it

1. Compared PC3 distributions for the two outcome groups, each normalized to 100%, using identical 0.2-wide bins across both season views.
2. Defined the lowest tenth of PC3 separately within each view using **all players**, not separate cutoffs for drafted and non-drafted players. Cutoffs are −0.738044 in final season and −0.742368 in all seasons; ties are included, giving 2,836 players in each tail.
3. Highlighted those players on the original minutes-versus-game-PPM plot, separating the two outcome groups so they cannot hide each other.
4. Added a transparent, concrete descriptive region: **mean game PPM ≥0.45 and mean minutes per game <10**. The 0.45 lower bound connects to the preceding high-scoring-band exploration; 10 minutes makes “low minutes” explicit. These are exploratory operational choices, not validated talent or opportunity thresholds. They do not exclude anyone.
5. Compared scoring, minutes, peer PPM and observed game counts within the highlighted groups.

### The PC3 distributions overlap

![PC3 distributions by recorded draft status](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PC3_followup_20261211/PC3_distributions_by_draft_status.png)

Both groups are concentrated near zero and have similar overall distributions. The lowest PC3 tenth contains 61 of the 795 recorded draftees in final season (7.67%) and 63 of 795 in all seasons (7.92%). The rest of that tenth is 2,775 and 2,773 players respectively without a recorded draft. PC3 alone does not visibly separate the outcome groups; no formal equivalence claim or classification accuracy is implied.

### The same low PC3 score can describe quite different players

![Low-PC3 players in original scoring-rate and minutes coordinates](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PC3_followup_20261211/PC3_tail_in_original_performance_minutes.png)

Colored points identify the lowest PC3 tenth. Gray points retain the rest of the same outcome group. The green area marks the explicit ≥0.45 PPM / <10-minute region; not every colored point belongs to it.

**Medians among the lowest PC3 tenth:**

| View | Recorded outcome | Players | Own game PPM | Minutes/game | Peer PPM | Observed games |
|---|---|---:|---:|---:|---:|---:|
| Final eligible season | No recorded draft | 2,775 | 0.400 | 7.10 | 0.308 | 15 |
| Final eligible season | Recorded drafted | 61 | 0.665 | 29.91 | 0.294 | 34 |
| All seasons | No recorded draft | 2,773 | 0.370 | 7.47 | 0.304 | 23 |
| All seasons | Recorded drafted | 63 | 0.604 | 25.51 | 0.300 | 39 |

The median draftee in the tail is therefore not a low-minute player. His exceptional scoring rate offsets substantial playing time in the PC3 calculation. The typical player without a recorded draft has much less playing time and a lower, though relatively elevated, scoring rate. Similar PC3 values do not establish comparable own performance or opportunity.

### The explicitly high-rate, low-minute group

| View | Players with PPM ≥0.45 and minutes <10 | Recorded draftees | In lowest PC3 tenth | Median own PPM | Median minutes | Median peer PPM | Median observed games |
|---|---:|---:|---:|---:|---:|---:|---:|
| Final eligible season | 436 | 0 | 434 | 0.531 | 4.73 | 0.346 | 9 |
| All seasons | 323 | 0 | 320 | 0.527 | 4.57 | 0.343 | 10 |

PC3's low end contains nearly all of this explicitly defined group: 434/436 in final season and 320/323 in all seasons. However, those players represent only 15.3% and 11.3% of the low-PC3 tail itself. The component is therefore a useful place to locate these players, but the tail is much broader than the desired profile.

**No recorded draftee satisfies both of these chosen thresholds in either view.** That is a descriptive fact about the current records and cutoffs, not evidence that such a player can never be drafted. Of these players, 105 in final season and 80 in all seasons have last observed seasons in 2024–2025. This is a recency count, not a verified count of remaining eligibility. Outcomes remain recorded draft status through 2025.

These are two views of the same underlying player population, not independent replications; the selected subsets differ.

### What this tells us about scarcity of distinction

The high-rate, low-minute profile exists in the data and is retained. The results justify keeping performance and opportunity separate: a high observed scoring rate does not guarantee substantial playing time or a recorded draft selection.

They do not establish why these players received limited minutes or were not recorded as drafted. Peer congestion, role, competition level, game situations, incomplete follow-up and other factors are not separated by PCA. Their small number of observed games is recorded as context; it is not used here to dismiss their performance or remove them.

The peer contribution is also important for interpretation: stronger realized peer PPM raises PC3, so the most negative PC3 values do not necessarily identify the strongest peer environments. PC3 is not a roster-pressure score. Rotating the inputs does not remove the algebraic dependence introduced by LOO.

**Decision:** retain PC3 and these diagnostics, but use the original PPM, minutes and peer coordinates when identifying comparable players. Do not replace that comparison with a single PC3 cutoff or call the low tail an overlooked-talent cluster.

If pursued further, a useful next step is inspecting the actual game histories of the explicit high-rate/low-minute group, keeping outcomes and exposure windows clear. No new filter or causal interpretation is authorized by this inspection alone.

### Files and verification

- [Player membership, PC3 tail and explicit-profile flags](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PC3_followup_20261211/PC3_player_membership.csv.gz)
- [Outcome-group and subset summaries](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PC3_followup_20261211/PC3_profile_summaries.csv)
- [Cross-tabulation of low-PC3 membership and the explicit profile](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PC3_followup_20261211/PC3_tail_vs_explicit_profile.csv)
- [Definitions, cutoffs and preservation checks](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/PC3_followup_20261211/provenance.json)

Checks reconstructed PC3 from the saved coefficients, verified unique player records and full histogram accounting, and confirmed the prior fit, source data, labelled scores and all earlier PCA figures were unchanged. Both new figures were visually inspected. No manuscript or interactive explorer was edited.

