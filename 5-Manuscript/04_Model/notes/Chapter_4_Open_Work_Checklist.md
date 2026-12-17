# Chapter 4 open-work checklist

17 December 2026 · [Chapter 4 desk guide](Chapter_4_Desk_Guide.md) · [Working Word draft](../drafts/Ch4_Model_Shared_Working_Draft.docx) · [Dissertation overview](../../00_Project_wide/Dissertation_Desk_Guide.md)

Read this checklist alongside the printed Word draft. Each open ID has the same scope and action in both places. When a decision closes, record the outcome here and update its Word note. The [desk guide](Chapter_4_Desk_Guide.md) gives placement recommendations. The [branch record](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md) preserves experiments, including the planned Vantage run.

## Required for dissertation

- [ ] **MOD-03 · Peer measure.** §4.4, Summary. Check that the text, equations and captions use the same definitions. The Chapter 3 peer axis averages other players’ scoring. The model averages competitive relevance across the full roster, including the focal player. Show how equal team means can conceal different numbers of contenders.

- [ ] **MOD-05 · Evidence for retained figures.** Appendix 4A, historical Figure 4-5. For each historical panel kept in the chapter, verify the cohort, unit of observation, selection rule and counts in the strongest-peer bins. Figure 4-5 uses repeated player-seasons and only teams with a recorded draftee. Figures 4-5a and 4-5b use one final-season record per player.

- [ ] **MOD-06 · Historical fit.** Appendix 4A.4, saved estimates. Confirm the effective seasons and code version for the historical fit against the original run input. The saved run label says 2009–2021, while the inspected loader and the eleven season batches point to 2011–2021.
  - [x] §4.8 explains the change of method in one paragraph. Appendix 4A.2–4A.4 contains the player-season outcome definition, full likelihood, normalization, threshold construction, estimates and coefficient-scale interpretation.

- [ ] **MOD-11 · Final reading copy and sources.** Appendix 4B, source register. After the figure decisions, reconcile equation and figure numbering, cross-references, captions and source citations. Add scholarly sources for the choice and assignment models. Preserve the repository references for reproducibility.
  - [ ] Verify the §4.6 pointer against the final Levine–Gates section in Chapter 5.

## Decision for Charles and Alex

- [ ] **MOD-07 · Claim about roster pressure.** §4.4, Summary. Decide whether the equal-mean example is sufficient for the dissertation’s claim about how pressure works. A claim of better prediction requires a comparison on the same held-out outcomes. Figure 4-10 reports the basketball result.

- [ ] **MOD-09 · Predicting the contender threshold.** §4.8, after Figure 4-10. Figure 4-10 uses the training 90th percentile for θ. Decide whether estimating θ or predicting it from scarcity belongs in the dissertation. If retained, specify the quantity to predict and an independent test. The location of a peak in draft rates is a different quantity.
  - [x] **Held-out basketball prediction test.** §4.8 and Figure 4-10 report the exact-K training fit and chronological evaluation. The fitted penalty was zero. Own scoring and the penalty model gave identical predictions for all 4,961 primary test players. [Fit, figure and validation record](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md#first-held-out-test-on-recorded-nba-draft-outcomes)

- [ ] **MOD-13 · Army replication on Vantage.** §4.8, after Figure 4-10. Decide whether replication belongs in the dissertation or the future paper. Check captain senior-rater pool membership across changes of command, then test recovery of known penalties on those pools before fitting actual promotions.
  - [x] **Record two predictions before testing.** On 17 December 2026 we specified [R1, next senior-rater recognition, and A1, effective promotion to major](../../../3-Master_Plan/Branch_Documents/20261217_Ch4_Army_Predictions_MOD-13.md). The [plain-English explanation](../../../3-Master_Plan/re_entry/Ch4_Now_Lets_Back_Way_Up.md) records why the distinction matters.
  - [ ] **Confirm the proposed timing and split with future outcomes masked.** Verify coverage for each endpoint and record any changes as a dated amendment before fitting.
  - [ ] **Validate pool membership.** Trace ordinary, oversized and change-of-command cases. Check captain grade, dates and assignments for mixing across a senior rater’s successive jobs.
  - [ ] **Run known-answer recovery on the verified pools.** Simulate zero and positive pressure on verified groups for both outcomes. Record false alarms, detection and uncertainty before interpreting an observed promotion fit.
  - [ ] **Evaluate next-report recognition.** Compare own history with pressure models on the same captains with observable reports. Show missing reports separately. Keep this report out of the original promotion forecast.
  - [ ] **Evaluate held-out promotions.** Fix a common pre-promotion prediction date, guard against retrospectively attached OER information, and compare own top-box history with own history plus pressure on later, fully followed year groups.

## Future paper — beyond dissertation scope

- [ ] **MOD-12 · Additional robustness tests.** §4.7, conclusion. For publication, examine interactions among the model settings and alternative definitions of pressure. Record the roster, scoring rule, capacity and outcome for each comparison.
  - [ ] **Only if game-level scoring becomes the standard (Chapter 3, MBB-04).** In §4.3.2, “points per minute, standardized within season” currently means total points divided by total minutes for each eligible player–team–season, standardized against that season’s eligible records. The comparison uses each player’s final eligible observed season. If this changes, state how games are weighted and when scores are standardized. Recheck the [Chapter 3 basketball methods](../../03_Data_and_Empirics/notes/Chapter_3_Open_Work_Checklist.md), peer definitions, model inputs, figures, captions and findings. Rerun affected comparisons before changing what they claim to measure. Keep historical figures labeled with the method actually used.

## Completed in the working draft

- [x] **MOD-10 · Group formation.** Section 4.6 keeps Figure 4-6, explains the six-player draw and distinguishes preference for similarity from the sorting that results. Section 4.6.4 introduces the two comparisons in §4.7. Appendix 4A.6 retains the random-assignment derivation. The [Levine–Gates handoff](Ch4_to_Ch5_Assignment_Math.md) preserves the assignment equations and variance decomposition for Chapter 5. Integration in Chapter 5 is separate from this placement decision.

- [x] **MOD-08 · Main-text figures.** The corrected JN-03 v2 comparison closes §4.3.2 and leads into roster pressure. The bars and curves use the frozen cohort and the saved simulation results. The individual placement decisions follow below.

- [x] **MOD-14 · Placement of the leave-one-out derivation.** §4.4.1 defines the peer mean and links to the full derivation in Appendix 4A.5, alongside the alternative congestion specifications.

- [x] **MOD-01 · Full model summary.** The end of §4.4 follows one candidate from measured performance through shared pressure and adjusted score to selection.
- [x] **MOD-02 · Chapter roadmap.** §4.1 now introduces fixed rosters, artificial assignment, recovery and the held-out test in reading order. The observed and deterministic benchmarks now appear together in §4.3.2.
- [x] **MOD-04 · Worked selection comparison.** Figure 4-2 follows nine fixed candidates through a change in standing. Figures 4-5a and 4-5b follow the consequences on observed rosters. The sensitivities distinguish who advances from the shape of a binned curve.

- [x] **MOD-08 · Figure 4-3 placement.** §4.5.3 points to the joint capacity–threshold comparison in Appendix 4A.7. Figure 4-2 remains the main-text nine-candidate example.

- [x] **MOD-08 · Figure 4-4 replaced.** §4.5 refers to Chapter 3 basketball Figures X.2 and X.3 for the observed comparisons and introduces the fixed-roster question in Figure 4-5a.

- [x] **MOD-08 · Historical Figure 4-5 placement.** The player-season figure and its caption are in Appendix 4A. Figures 4-5a and 4-5b remain in §4.5.

## Basketball data scope

The fixed-roster figures use 22,795 players from 2009–2021 and 615 draft selections recorded through 2021. For Figure 4-10, the same college records were linked to draft outcomes through 2025, yielding 688 selections across the full cohort before training and test restrictions. The separate 2009–2025 college sample contains 28,355 players and 795 recorded selections. Its recent final seasons have incomplete draft follow-up. A rerun on the expanded college seasons is an optional extension under MOD-12. If pursued, specify how recent players with incomplete follow-up enter the comparison. [Expanded-sample handoff](../../03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md)

- [x] **MOD-08 · Figure 4-7 placement.** The 2015 simulated binning comparison, counts and caption are in Appendix 4A. Section 4.7 retains one sentence on the visible downturn and the sparse last bin.

- [x] **MOD-08 · Figure 4-8 placement.** Appendix 4A holds the figure, caption and detailed simulation comparison. Section 4.7.4 retains the average changes in winner identity at the two capacities in 2015.

## Evidence already in hand

- [x] §§4.2–4.3 define scoring separately from selection, include the candidate in the current draw’s denominator, and distinguish that draw’s probability from final inclusion. An older comment about the denominator can be reviewed against the present wording.
- [x] §4.5 derives a sufficient condition for the adjusted score to increase with own performance under the shared full-roster specification. Appendix 4A.8 explains why a shared penalty cancels when places are allocated solely within each group.
- [x] §4.7 reports deterministic 2014–2016 simulations, including changes in winner identities with zero similarity preference. Those runs supply evidence for the declared settings. The stochastic, fixed-roster comparison now appears in §4.5 with Figures 4-5a and 4-5b, alongside the threshold, sharpness and capacity sensitivities.
- [x] JN-01 and JN-02 have recorded acceptance. JN-03 v2 corrected score clipping. The corrected figure is included in §4.3.2 (MOD-08 complete). The source notes distinguish the historical Bernoulli estimates from a fit of selection without replacement. [Development record](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/JN_progression.md) · [Fitting specifications](Ch4_COMPASS_to_VECTOR_MLE_Bernoulli_response.md)
