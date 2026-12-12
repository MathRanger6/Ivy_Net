# PEER handoff — Chapter 3 PPM distributions by basketball position

**Date:** 9 December 2026  
**From:** Charles and NVECTOR  
**To:** PEER  
**Status:** Task specification; new comparisons have not yet been run.

**Standing manuscript boundary:** PEER must not make changes to any manuscript document, in Word, Markdown, or another format, or accept/reject manuscript tracked changes. Manuscript files are read-only references for PEER. If findings warrant revisions, provide suggested wording and precise locations in the response note for Charles and NVECTOR to review. This is a standing role boundary, not a temporary restriction.

## Purpose and question

Quantify how different points-per-minute (PPM) distributions are across guards, forwards, and centers on the canonical Chapter 3 basketball sample. Charles recovered the 2015 position figure and wants a focused numerical comparison to support the manuscript's discussion of why PPM was considered usable across positions.

The question is distributional similarity and difference, not whether position has no relationship with draft selection. Do not assume visual overlap establishes equivalence or choose methods to obtain a reassuring result. The draft's claim about overall and drafted/non-drafted position comparisons remains subject to verification; the recovered 2015 figure alone does not establish all of it.

## Read these first

- [Current basketball Word draft — align the analysis and proposed methods wording to this document](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/20261202_Ch3_basketball_section_DRAFT.docx>)
- [Chapter synopsis — broader purpose, including same performance, different peers](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/20261202_Ch3_chapter_synopsis_DRAFT.docx>)
- [SCOUT evidence check — canonical data, outcome, membership, and filter-order evidence](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261203_SCOUT_Response_Ch3_basketball_evidence_check.md>)
- [Evidence update and decisions — qualifications to the evidence check](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261203_Basketball_SCOUT_evidence_update_and_decisions.md>)
- [Questions for SCOUT — see the 8 December position-comparison verification request](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261203_Questions_for_SCOUT_Ch3_basketball.md>)

The Word draft is the current prose reference despite its December 2 filename; Charles has been personally editing it on December 8–9. Older Markdown drafts and preserved paper drafts may lag. Read the current saved Word content and its OPEN position-comparison note in X.5. Do not edit Word or accept tracked changes. Flag any disagreement between draft wording and reproducible evidence.

This is a narrow follow-up to the December 8 locate-only request: Charles now authorizes a new, separately saved canonical-sample position comparison. It does not authorize unrelated sweeps or replacement of the chapter's existing figures.

## Exact population and outcome

- College seasons 2009–2021; all eligible colleges, not only colleges with a draftee.
- More than ten recorded team games; at least twenty total recorded minutes for a player–team–season, not twenty minutes per game.
- One final eligible observed season per player, following the canonical team-selection and tie-breaking procedure. The documented rule selects the most-minutes team where needed; verify its actual implementation.
- Expected reference population: 22,795 unique players, including 615 with a recorded draft match. Verify player membership and outcome labels against the canonical saved artifacts identified in the evidence notes. Equal totals alone do not prove identical samples. Report discrepancies rather than forcing the totals.
- Retain the frozen draft lookup and its outcome definition through 2021. Label the comparison group as players without a recorded draft match; do not imply all were independently verified never drafted.
- Attach position from the retained player/team/season, not an arbitrary career-wide label. Document missing, hybrid, or inconsistent labels and excluded counts. Do not silently reassign them.
- Preserve within-season standardization calculated using the full qualifying player–team–season reference population before final-season selection. Do not restandardize within position, draft-status subgroup, or the final-season subset.

## Recovered historical work

- [2015 position comparison script](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/code/ASSORT_20260927_ppm_by_position_v1.py>)
- [2015 figure](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/outputs/ppm_by_position_2015/ASSORT_20260927_ppm_by_position_v1_distribution.png>)
- [2015 plotted player values](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/outputs/ppm_by_position_2015/ASSORT_20260927_ppm_by_position_v1_player_values.csv>)
- [2015 descriptive report](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/docs/results/ASSORT_20260927_ppm_by_position_v1_report.md>)
- [2015 position run record](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/docs/run_records/ASSORT_20260927_ppm_by_position_v1_run_record.json>)
- [2015 upstream population and cleaning record](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/docs/run_records/ASSORT_20260927_rotation_audit_v1_run_record.json>)

The 2015 plot contains 2,310 guards, 1,602 forwards, and 347 centers; eight additional records have hybrid/unavailable labels. It uses raw season PPM and has no drafted/non-drafted split. The upstream record specifies the same basic games/minutes thresholds but a team choice based first on distinct positive-minute games, then minutes, and separate minutes-recovery handling. Reconcile these differences with the Chapter 3 construction; do not treat this historical population as the canonical final-season sample. Preserve every historical artifact.

## Requested analysis and figures

1. Show position distributions for (a) all retained players, (b) recorded draftees, and (c) players without a recorded draft match. Use consistent styling, axis limits, and bin edges within each performance scale. Normalize percentages within each position/status group so unequal group sizes do not determine histogram heights. Report group counts, medians, and interquartile ranges. Clearly identify small or unavailable groups.
2. Use canonical season-standardized PPM for the principal comparison. Also supply raw PPM plots and numerical results for interpretation in scoring-rate units. Standardization across seasons must remain exactly as defined above.
3. For guard–forward, guard–center, and forward–center, calculate the one-dimensional Wasserstein distance and two-sided Kolmogorov–Smirnov distance D from the individual values, not histogram bins. Repeat for each status group and both scales. Report signed median differences alongside these distances so the direction of any shift is visible.
4. Explain Wasserstein distance in the units of the chosen performance scale. Explain KS D as the maximum absolute gap between empirical cumulative proportions. Neither distance requires arbitrary histogram bins. Do not attach an unsupported universal threshold for a 'small' or 'acceptable' difference.
5. Lead with effect magnitudes. Descriptive distances are sufficient for this first pass. Do not interpret a nonsignificant test as equivalence. If adding inferential intervals or p-values, justify the sampling target and account for dependence among teammates and the season structure; do not automatically use independent-observation p-values as the conclusion.

Technical references: [SciPy Wasserstein distance](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.wasserstein_distance.html) and [SciPy two-sample KS distance/test](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.ks_2samp.html).

## Deliverables and documentation

- A separate reproducible script or existing-code extension that leaves historical outputs unchanged; no notebook edits are required by this task.
- Clearly labeled PNG figures, group-summary and pairwise-distance CSVs, and an analysis manifest recording input paths/fingerprints, cohort verification, settings, position mapping, exclusions, software versions, and exact reproduction command.
- A short response note in this Chapter 3 notes folder, named `20261209_PEER_Response_Ch3_PPM_by_position.md`. State what was done, why, what changed from the historical 2015 example, what the results show, and the limits of interpretation. Link the output folder and files so Charles can follow this branch later.
- Suggested manuscript wording, distinguishing evidence now verified from statements still open. Report genuine differences as clearly as overlap.

## Boundaries

Keep this to one documented comparison. Do not change the performance metric, sample window, canonical filters, draft register, cohort membership, or canonical chapter figures. Do not start new playing-time or parameter sweeps. Do not edit the manuscript. Identify issues that prevent a faithful reproduction, but continue independent preparation where possible.

This analysis can describe how PPM differs across recorded positions. It cannot alone establish comparable measurement of latent talent, position-independent draft prospects, or the same-performance/different-peers result. Keep those questions distinct.
