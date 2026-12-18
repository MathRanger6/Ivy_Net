# Chapter 4 · Appendix 4B source register

Archived from the [Chapter 4 working draft](../drafts/Ch4_Model_Shared_Working_Draft.docx) saved on 18 December 2026. The two versions below preserve the wording, source numbering and MOD-11 notes from that draft. Figure and section references retain their displayed values at the time of the save.

- [Original appendix](#original-appendix) · 17 entries. The text recovered from tracked changes matches the [earlier Word backup](../backups/20261218_0328_Ch4_Model_before_inverted_U.docx). The backup supplies the original links.
- [Revised appendix](#revised-appendix) · 23 entries. This is the text displayed with the tracked revisions applied.

The link in original entry [13] follows the work map to its current folder. Its former location was `3-Master_Plan/VECTOR_work/new_VECTOR_work/VECTOR_PD44_Dissertation_Work_Map_and_Model_Chapter_Outline.md`.

## Original appendix

### Sources for the equations and completed results

The following notes identify the repository sources supporting the implementation and empirical statements in this chapter. They are a reproducibility record rather than an external literature bibliography. Algebraic deductions are stated and explained in the main text; they are not new simulation results. The entries identify the implementation or saved result underlying each claim.

Required for dissertation (MOD-11). After the figure decisions, reconcile equation and figure numbering, cross-references, captions and source citations. Add scholarly sources for the choice and assignment models. Preserve the repository references for reproducibility.

[1] The stochastic replay decision and distinction between temperatures are documented in [MBB_empirical_roster_select_replay.md](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/MBB_empirical_roster_select_replay.md), lines 370–418 and 454–462. The direct user instruction is preserved in [.specstory/history/2026-06-11_08-19-11-0400-compass.md](../../../.specstory/history/2026-06-11_08-19-11-0400-compass.md), line 331818, with the subsequent implementation authorization at line 332351. The lock was for empirical-roster replay; it does not retroactively change earlier deterministic runs.

[2] [PD20_softmax_K_winners_explainer.md](../../../3-Master_Plan/Alex_stuff/PD20_softmax_K_winners_explainer.md), lines 190–199, describes the observed-set likelihood for sequential proportional sampling. [PD20_notes.md](../../../transcripts/PD20_notes.md), lines 121–127, identifies the weighted without-replacement procedure as Plackett–Luce.

[3] [sports/tier1_pool_assignment.py](../../../sports/tier1_pool_assignment.py), lines 1111–1128 and 1131–1215, defines the shared helper. Score clipping occurs at line 1159; the positive-score cap at lines 1161–1165; deterministic fallback branches at lines 1193–1197 and 1203–1209; weighted sampling without replacement at line 1212. This caveat concerns the inspected helper and runs invoking it, not every SELECT implementation in the repository.

[4] [sports/scripts/pd21_draft_bernoulli_mle.py](../../../sports/scripts/pd21_draft_bernoulli_mle.py), lines 111–191 and 327–409, implements fixed-roster congestion, the exact board logits, softmax, the numerically clipped Bernoulli objective, and joint optimization. LOG_EPS is defined at line 60; the logit temperature guard is at line 164. The fixed-gamma optimization option and main dispatch are in the same script.

[5] [ASSORT_20260927_SCOUT_response_selection_population_and_reigning_alignment.md](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/docs/source_review/ASSORT_20260927_SCOUT_response_selection_population_and_reigning_alignment.md), lines 94–115, documents all-player-season rows and repeated ever-drafted labels. The loader is [sports/scripts/grandchild_selection_inverted_u_diagnostic.py](../../../sports/scripts/grandchild_selection_inverted_u_diagnostic.py), lines 89–122. It sets within-season standardized points per minute and fixes the initial panel bounds from FULL_PANEL_SEASON_MIN = 2011 and FULL_PANEL_SEASON_MAX = 2021 at lines 46–47. The later requested-window filter cannot restore excluded 2009–2010 rows. Historical input-season provenance remains to be confirmed rather than inferred solely from a filename.

[6] [sports/tier1_pool_assignment.py](../../../sports/tier1_pool_assignment.py), lines 772–781 and 870–912, implements logistic viability and full-team mean congestion. It clips the logistic argument to -500, 500 for numerical stability. The distinction from the leave-one-out HERO axis also appears in [MBB_empirical_roster_select_replay.md](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/MBB_empirical_roster_select_replay.md), lines 464–471.

[7] [sports/scripts/grandchild_selection_inverted_u_diagnostic.py](../../../sports/scripts/grandchild_selection_inverted_u_diagnostic.py), lines 139–158, specifies the season threshold, positive-outcome count, and max(1, count) guard. The MLE script invokes this routine before attaching congestion. This is a preprocessing rule, not a free threshold estimated by the optimizer.

[8] [REIGNING_PD21_rho_hsort_calibrate_2009_2021_mg10_min20_09_21_fit_bracket.json](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/reigning_hero/calibration/rho/REIGNING_PD21_rho_hsort_calibrate_2009_2021_mg10_min20_09_21_fit_bracket.json), lines 332–345, reports longitudinal rho = 0, simulated mean H_sort = 0.0823114512, and empirical mean H_sort = 0.0644102092. These are assignment-calibration results, not output-likelihood estimates.

[9] [REIGNING_PD21_draft_bernoulli_mle_2009_2021_mg10_min20_09_21.json](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/reigning_hero/calibration/mle/REIGNING_PD21_draft_bernoulli_mle_2009_2021_mg10_min20_09_21.json), lines 2–21 and 76–85, supplies the date, window label, counts, estimates, objective value, and convergence flag. Full stored estimates are gamma = 19.572332081866243, lambda = 1.3024305834948529, t = 1.0698967300656186, and log-likelihood = -8865.70116078651. The campaign label is also in [calibration/manifest.json](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/reigning_hero/calibration/manifest.json). [sports/scripts/reigning_hero_calibration.py](../../../sports/scripts/reigning_hero_calibration.py), lines 40–41 and 82–99, requests the 2009–2021 window. Read these alongside note [5] when describing the effective sample.

[10] [PD21_draft_bernoulli_mle_2013_2021.json](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/pd21_mle/PD21_draft_bernoulli_mle_2013_2021.json), lines 2–21, records the fixed-gamma fit: gamma = 18, lambda = 2.571500648851351, t = 1.065561586816066, 38,123 rows, 882 positive flags, and nine seasons. The older [PD21_draft_bernoulli_mle_2011_2021.json](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/pd21_mle/PD21_draft_bernoulli_mle_2011_2021.json) records a grid-best point with gamma = 10 fixed, lambda = 2, t = 1, and bfgs = null; it must not be substituted for the later joint estimate.

[11] [MBB_empirical_roster_select_replay.md](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/MBB_empirical_roster_select_replay.md), lines 374–387, explicitly distinguishes A/t - lambda L_C from the Gibbs weight exp(S/t). The coefficient identity in the chapter explains that mismatch algebraically; no equivalence of Bernoulli and exact-K likelihoods is asserted.

[12] [MLE_basics.md](../../../3-Master_Plan/MLE/MLE_basics.md), lines 208, 244–250, and 420–426, states that empirical fitting ended with the Bernoulli optimization, with no Phase B re-estimation, while describing exact-K estimation as an alternative. The later replay lock in note [1] kept that fitting procedure unchanged.

[13] [VECTOR_PD44_Dissertation_Work_Map_and_Model_Chapter_Outline.md](../../00_Project_wide/VECTOR_PD44_Dissertation_Work_Map_and_Model_Chapter_Outline.md), lines 197–201, requires an equivalence argument or justified approximation before claiming parameter transfer and flags implementation verification. The present account includes explicit descriptions of the verified mismatches without resolving them by assumption.

[14] ASSORT_20260927_three_season_mechanism_v1_report.md and ASSORT_20260927_selection_rate_comparison_v1_report.md, under assort_analysis/docs/results, document the fixed populations, 100 paired assignments per season, score settings, and winner changes. The consolidated account is ASSORT_20260928_Alex_Rehearsal_Stop_the_Presses_to_Three_Questions.md, Sections 6–8, under assort_analysis/docs/briefings. These are deterministic mechanism simulations.

[15] ASSORT_20260927_penalty_magnitude_v1_report.md documents the raw penalty scale relative to standardized individual performance. Numerical values quoted in Section 4.7 are taken from the completed report.

[16] ASSORT_20260927_penalty_bars_v1_report.md records the λ = 0, 1, 2, 4 comparison and the bin-support qualification. Figure 4-7 above is the saved 2015_penalty_bars.png under assort_analysis/outputs/penalty_bars_v1. The report identifies its specification, code, bin summaries, and execution record.

[17] ASSORT_20260927_rho_scarcity_v1_report.md records the paired ρ=1 versus 0.05 comparison at 50% and 1% selection, including changed-winner counts and their denominators. Figure 4-8 above is the saved 2015_relative.png under assort_analysis/outputs/rho_scarcity_v1. The report links the saved rates, population support, identity summaries, and run record.

---

## Revised appendix

### Computational methods and sources for reproducibility

The analyses presented in this chapter combine mathematical derivations, simulations using manufactured populations, simulations using observed individual performances and group memberships, and statistical estimation using recorded advancement outcomes. The following source notes identify the computational procedures and supporting records associated with each analysis. Together, they document how the populations were constructed, how the model was implemented, and how the reported results were obtained.

The distinction between simulated and observed advancement outcomes is particularly important for reproducibility. Several experiments retain observed individual performances while varying group membership or the selection mechanism. Others retain both observed performances and group memberships while generating hypothetical advancement outcomes. In Section 4.8.2, we evaluate the predictive performance of the estimated model using recorded advancement outcomes withheld during estimation.

Required for dissertation (MOD-11). Finalize scholarly citations for the selection and assignment models. Reconcile the source notes with the retained equations, figures, and computational experiments. Confirm the organization and accessibility of the supporting reproducibility materials. Preserve detailed implementation history and repository locations in the accompanying research records.

[1] Stochastic selection and empirical roster simulations. The implementation of Gibbs-weighted selection without replacement and the distinction between the estimated temperature of the historical Bernoulli model and the selection temperature used in simulation are documented in MBB_empirical_roster_select_replay.md, lines 370–418 and 454–462. 

[2] Selection without replacement. The sequential selection procedure follows the Plackett–Luce model described by Plackett (1975). The calculation of the probability of an unordered set of selected individuals is related to the derivation presented by Kool, van Hoof, and Welling (2020, Appendix B). 

[3] Historical selection procedure. The earlier implementation in sports/tier1_pool_assignment.py, lines 1111–1215, imposed restrictions on negative scores, the number of available selections, and the conditions under which stochastic selection was applied. Appendix 4A.1 describes these restrictions and their consequences for the historical simulations. 

[4] Historical Bernoulli estimation. The computational implementation of the Bernoulli likelihood presented in Appendix 4A.2 is contained in sports/scripts/pd21_draft_bernoulli_mle.py. The procedure calculates roster pressure from observed team memberships, constructs selection probabilities, and estimates the model parameters by maximum likelihood. Both fixed and estimated values of the transition sharpness parameter are supported. 

[5] Historical basketball estimation population. Reconstruction of the 2011–2021 estimation population yields 46,306 observations representing 19,803 distinct players. Of the 1,133 observations associated with eventual draft selection, 520 distinct players are represented, including 334 who contribute multiple observations. Applying the stored parameter estimates to this population reproduces the historical log-likelihood and all eleven season-specific counts of correctly identified selections. The population definitions and supporting observations are documented in ASSORT_20260927_SCOUT_response_selection_population_and_reigning_alignment.md and the archived all_ps_membership.csv.gz dataset. 

[6] [sports/tier1_pool_assignment.py](../../../sports/tier1_pool_assignment.py), lines 772–781 and 870–912, implements logistic viability and full-team mean congestion. It clips the logistic argument to -500, 500 for numerical stability. The distinction from the leave-one-out HERO axis also appears in [MBB_empirical_roster_select_replay.md](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/MBB_empirical_roster_select_replay.md), lines 464–471.

[7] [sports/scripts/grandchild_selection_inverted_u_diagnostic.py](../../../sports/scripts/grandchild_selection_inverted_u_diagnostic.py), lines 139–158, specifies the season threshold, positive-outcome count, and max(1, count) guard. The MLE script invokes this routine before attaching congestion. This is a preprocessing rule, not a free threshold estimated by the optimizer.

[8] [REIGNING_PD21_rho_hsort_calibrate_2009_2021_mg10_min20_09_21_fit_bracket.json](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/reigning_hero/calibration/rho/REIGNING_PD21_rho_hsort_calibrate_2009_2021_mg10_min20_09_21_fit_bracket.json), lines 332–345, reports longitudinal rho = 0, simulated mean H_sort = 0.0823114512, and empirical mean H_sort = 0.0644102092. These are assignment-calibration results, not output-likelihood estimates.

[9] Joint estimation of the historical Bernoulli model. The estimation record dated 28 August 2026 contains the jointly estimated congestion coefficient, transition sharpness, and temperature, together with the maximized log-likelihood and numerical convergence diagnostics. The results are preserved in REIGNING_PD21_draft_bernoulli_mle_2009_2021_mg10_min20_09_21.json. The effective estimation population is discussed in source note [5]. 

[10] Historical estimation with fixed transition sharpness. The earlier 2013–2021 estimation uses 38,123 observations and 882 positive draft indicators across nine seasons, with γ fixed at 18. The estimates are preserved in PD21_draft_bernoulli_mle_2013_2021.json. 

[11] [MBB_empirical_roster_select_replay.md](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/MBB_empirical_roster_select_replay.md), lines 374–387, explicitly distinguishes A/t - lambda L_C from the Gibbs weight exp(S/t). The coefficient identity in the chapter explains that mismatch algebraically; no equivalence of Bernoulli and exact-K likelihoods is asserted.

[12] Development of the estimation procedure. The original estimation of individual Bernoulli outcomes and the alternative formulation based on the probability of selecting a specified number of individuals are documented in MLE_basics.md. Appendix 4A.4 explains why the resulting parameter estimates require separate interpretation. 

[13] Estimation and out-of-sample prediction. The estimation populations, outcome definitions, parameter restrictions, and evaluation procedures underlying Section 4.8.2 are documented in the computational records for the observed basketball prediction experiment. The supporting files include design.md, fits.csv, heldout_predictions.csv.gz, and heldout_scores.csv in the directory 20261214_observed_holdout. These records document the estimated coefficients and comparative predictive accuracy of the individual-performance and roster-pressure models. 

[14] ASSORT_20260927_three_season_mechanism_v1_report.md and ASSORT_20260927_selection_rate_comparison_v1_report.md, under assort_analysis/docs/results, document the fixed populations, 100 paired assignments per season, score settings, and winner changes. These are deterministic mechanism simulations.

[15] ASSORT_20260927_penalty_magnitude_v1_report.md documents the raw penalty scale relative to standardized individual performance. Numerical values quoted in Section 4.7 are taken from the completed report.

[16] ASSORT_20260927_penalty_bars_v1_report.md records the λ = 0, 1, 2, 4 comparison and the bin-support qualification. Figure 4-7 above is the saved 2015_penalty_bars.png under assort_analysis/outputs/penalty_bars_v1. The report identifies its specification, code, bin summaries, and execution record.

[17] ASSORT_20260927_rho_scarcity_v1_report.md records the paired ρ=1 versus 0.05 comparison at 50% and 1% selection, including changed-winner counts and their denominators. Figure 4-8 above is the saved 2015_relative.png under assort_analysis/outputs/rho_scarcity_v1. The report links the saved rates, population support, identity summaries, and run record.

[18] Verification of stochastic selection. The corrected basketball simulation preserves the original individual performance scores and selects exactly 615 distinct players in each repetition. The comparison with the earlier implementation is documented in correction_before_after_bin_rates.csv, with computational validation recorded in validation.txt, under 08_JN03_stochastic_gibbs. These records support the comparison presented in Appendix 4A.1 and the corrected illustration in Section 4.3.2.

[19] Competitive-relevance threshold and selection capacity. The manufactured-population experiments presented in Section 4.5.4 and Figure 4-4 are documented in the 20261217_manufactured directory. The experimental design, parameter settings, simulated replacement fractions, and independent evaluation results are preserved in design.md, settings.json, curves.csv, and summary.csv.

[20] Parameter sensitivity on observed basketball rosters. The experiments underlying Figures 4-5a and 4-5b and the accompanying comparisons of congestion strength, competitive-relevance threshold, transition sharpness, selection capacity, and selection temperature are documented in Ch4-MODEL-01_fixed_rosters. Each experiment retains its population definitions, computational settings, and numerical results.

[21] Assortativity and the consequences of roster pressure. The manufactured-population experiments presented in Section 4.7.2 and Figure 4-6a are documented in the 20261217_assortativity directory. The supporting records include the assignment procedure, realized assortativity, performance interval overlap, replacement fractions, independent evaluation trials, and statistical comparisons between intermediate and extreme levels of assortativity.

[22] Recovery of known model parameters. The simulation experiments presented in Section 4.8.1 and Figure 4-9 are documented in the 20261214_synthetic_recovery directory. The computational records include the population construction, generating parameters, numerical likelihood evaluation, estimation procedure, and results of all 1,200 simulated drafts.

[23] Historical basketball performance bands. The player-season comparisons presented in Appendix 4A.9 and Figure 4-5 are constructed from the archived 2011–2021 basketball analyses using standardized scoring performance and leave-one-out teammate performance. The original bin boundaries, observation counts, draft indicators, and Wilson intervals are preserved in the source files identified by create_original_mosaic_panels_7_8.py.
