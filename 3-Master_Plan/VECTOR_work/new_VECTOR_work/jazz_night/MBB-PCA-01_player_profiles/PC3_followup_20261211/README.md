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

![PC3 distributions by recorded draft status](PC3_distributions_by_draft_status.png)

Both groups are concentrated near zero and have similar overall distributions. The lowest PC3 tenth contains 61 of the 795 recorded draftees in final season (7.67%) and 63 of 795 in all seasons (7.92%). The rest of that tenth is 2,775 and 2,773 players respectively without a recorded draft. PC3 alone does not visibly separate the outcome groups; no formal equivalence claim or classification accuracy is implied.

### The same low PC3 score can describe quite different players

![Low-PC3 players in original scoring-rate and minutes coordinates](PC3_tail_in_original_performance_minutes.png)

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

- [Player membership, PC3 tail and explicit-profile flags](PC3_player_membership.csv.gz)
- [Outcome-group and subset summaries](PC3_profile_summaries.csv)
- [Cross-tabulation of low-PC3 membership and the explicit profile](PC3_tail_vs_explicit_profile.csv)
- [Definitions, cutoffs and preservation checks](provenance.json)

Checks reconstructed PC3 from the saved coefficients, verified unique player records and full histogram accounting, and confirmed the prior fit, source data, labelled scores and all earlier PCA figures were unchanged. Both new figures were visually inspected. No manuscript or interactive explorer was edited.

