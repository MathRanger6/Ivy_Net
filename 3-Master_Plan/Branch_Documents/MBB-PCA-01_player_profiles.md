# MBB-PCA-01 — player profiles before revealing draft outcomes

**Opened:** 11 December 2026  
**Status:** Initial three-variable PCA completed; draft labels revealed only after the fit and unlabelled scores were saved. Exploratory, no clustering or prediction model fitted.  
**Parent exploration:** MBB-TOP7-01, particularly the player centroids, LOO construction audit, and narrow own-PPM-band comparison. All preceding results remain intact. No manuscript changes.

## Plain-English rollup at pause

Paused 11 December 2026.

- **We started with the players’ experience.** For 28,355 college players, we measured how fast each player scored, how many minutes he played, and how fast his teammates scored in games he appeared in. We gave each player one observation and looked separately at his final eligible season and his full observed college career. We built both maps before revealing who was drafted.
- **Draftees tended to score faster and play more.** In the final-season view, the 795 recorded draftees averaged 0.490 points per minute (PPM) and 30.8 minutes per game. The other players averaged 0.296 PPM and 18.4 minutes. Many players from both groups occupied the same part of the map. The first two PCA dimensions captured about 87% of the variation in the three basketball measures in both views.
- **The third dimension (PC3) helped locate players who scored quickly with little playing time.** It also picked up exceptional scorers who played substantial minutes. In the lowest tenth of final-season PC3, the 61 recorded draftees had median playing time of 29.9 minutes per game. The other 2,775 had a median of 7.1. Looking back at actual minutes and scoring rates showed how different the players behind similar scores could be.
- **We identified 436 players who fit the profile directly.** In their final eligible season, they averaged at least 0.45 game PPM and under 10 minutes per game. The group medians were 0.531 PPM, 4.7 minutes, and nine observed games. None had a recorded draft selection through 2025. Follow-up was shorter for the 105 whose last observed season was 2024 or 2025. Applying the same cutoffs across all eligible seasons identified 323 players, also with zero recorded selections. The two views draw from the same population.
- **Their teammates scored faster in the games these players played.** Median teammate PPM was 0.346 for the 436, compared with 0.299 for the 3,848 players above the same scoring threshold who averaged at least 10 minutes. The difference held across all five narrower scoring bands we examined. About 40% of the 436 experienced teammate scoring in the population’s top tenth, compared with 3% of the higher-minute scorers.
- **Much of that difference depended on which games we observed.** For 435 players we could compare appearance games with other observed games on the same team’s schedule. Teammates scored faster in the appearance games for 333 of them (76.6%). Median teammate PPM was 0.346 in appearance games and 0.310 in the others. Of the 176 players above the earlier top-tenth benchmark during appearances, only 15 cleared that same benchmark in their team’s other games. One player appeared in every observed game.
- **For scarcity of distinction, we found the situation we wanted to study.** These players scored quickly during limited opportunities, often in games where teammates also scored quickly. We can document that combination. What produced their limited minutes and how scouts interpreted their performances remain open.
- **We paused at shared court time.** The box scores establish who appeared in a game. To learn who was on the floor together when points were scored, we need timed lineup changes. The local schedule flagged play-by-play for 3,629 of the 4,133 distinct appearance games. In one flagged game, the public feed had 323 events and no identifiable substitutions. Coverage of usable college lineup histories remains unverified.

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

![Peer environments of high-scoring low-minute players](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/high_rate_low_minutes_peers_20261211/peer_environments_distribution_and_scoring_bands.png)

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

- [Group counts, scoring, minutes, game coverage and peer percentiles](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/high_rate_low_minutes_peers_20261211/comparison_group_summaries.csv)
- [Within-own-PPM-band comparison](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/high_rate_low_minutes_peers_20261211/within_own_PPM_band_comparison.csv)
- [Complete empirical cumulative distributions](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/high_rate_low_minutes_peers_20261211/peer_ECDF.csv.gz)
- [Final-season membership and group flags](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/high_rate_low_minutes_peers_20261211/final_season_membership.csv.gz)
- [Definitions and preserved-file fingerprints](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/high_rate_low_minutes_peers_20261211/provenance.json)

Checks confirmed the same 436 target players, the 28,355-person final-season population, unique IDs, histogram-free cumulative accounting and unchanged source/PCA/earlier figures. The new plot was visually inspected. The manuscript and interactive explorer were not changed.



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

![Paired teammate scoring across appearance and other team games](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/target_game_histories_20261211/paired_peer_scoring.png)

Each point represents one player. Above the diagonal, teammates scored at a higher rate in the games that player appeared in. The variation below the line shows that the direction differs for some players.

**Revisiting the original cutoff.** We held the previous population cutoff fixed at 0.36215 peer PPM (the 90th percentile of the 28,355 final-season players’ appearance-based peer averages, computed before rounding). All 176 target players above it in appearance games had paired data. Only 15 of those 176 also crossed it in their other games. Overall, 18 of 435 crossed it in the other games and 37 of 436 crossed it across their full observed schedules. These comparisons use a common numerical benchmark. The 176 were initially identified using their appearance-game values, so a lower rate of repeat exceedance in another set of games can also reflect ordinary variability. The paired result above includes the entire target cohort with both types of games.

**Season context.** As a second benchmark we averaged each eligible team's game rates across the season, then took the median across teams in the same year. That reference uses all eligible scorers per team. For the focal players we used rates excluding themselves. In appearance games 321 of 435 exceeded that season-specific benchmark. In other games 200 did, and 172 exceeded it in both. The typical other-game environment was thus close to the middle of its year, while some players encountered consistently high peer scoring.

**What this changes.** The earlier finding describes the scoring environment during the games in which these players received an opportunity. Using that value as a description of their regular roster across the season would overstate teammate scoring for most of them. Game selection, opponents, game situations, and the smaller number of appearance games could each contribute. Box scores alone do not establish why a coach used a player or whether teammates limited his minutes or draft prospects. The observed difference is descriptive. Players sharing teams can share observations.

[Player comparisons](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/target_game_histories_20261211/player_paired_summaries.csv) · [Dated game histories and participation flags](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/target_game_histories_20261211/paired_game_history.csv.gz) · [Reconstruction script](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/target_game_histories_20261211/compare_histories.py)

