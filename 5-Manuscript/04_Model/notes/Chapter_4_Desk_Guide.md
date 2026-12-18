# Chapter 4 desk guide — Competitive congestion and advancement

18 December 2026 · [Dissertation overview](../../00_Project_wide/Dissertation_Desk_Guide.md) · [Working Word draft](../drafts/Ch4_Model_Shared_Working_Draft.docx) · [Open-work checklist](Chapter_4_Open_Work_Checklist.md) · [Experiment branch record](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md)

**Where to resume with Alex.** Review §4.5.4 and Figure 4-4 against AG-37 and AG-38 (MOD-09). Decide whether the numerical evidence on scarcity and the threshold of greatest influence suffices for the dissertation. The §4.8.2 explanations for MOD-09 and MOD-13 are complete. See the [checklist](Chapter_4_Open_Work_Checklist.md) for the remaining review and final references.

**Reading sequence.** Follow Figure 4-2 from the nine-player example to the fixed basketball rosters in Figure 4-5a and the actual draft predictions in Figure 4-10. The performance-only figure closes §4.3.2 (MOD-08 complete). In §4.4 check that the text and captions distinguish average teammate performance from full-roster pressure (MOD-03).

Use the **Word draft** for the reader’s argument and the printed proofreader notes. The **checklist** has one entry per open MOD ID, its scope and location. Update the note and checklist together when a decision is made. The **branch record** preserves what prompted each test, how it ran, the figures, and what we learned. This guide explains which evidence carries the chapter.

## How to connect the model to the evidence

At each transition between mathematics and data, give the reader a reason for the next step.

1. Explain the mechanism and what changes when we introduce it.
2. State the question the mechanism lets us investigate.
3. Introduce the example or population. Describe what we observed. When the analysis turns to a hypothetical experiment, mark that transition explicitly. Identify which inputs come from the data, what stays fixed, what changes and which outcomes the model generates.
4. Explain what the comparison shows and what it leaves unresolved.
5. Use the unresolved question to motivate the next development of the model.

In §4.3.2, we first describe where the 615 actual draftees fell among the 16 scoring groups. We then introduce a hypothetical experiment. We keep the same 22,795 players, their scores and the number of places fixed. Each rule determines who receives those places. Allowing uncertainty spreads selections across more scoring groups. Under the stochastic rule, players with identical scores still have equal chances. Section 4.4 asks how their teammates might change those chances.

### Writing priority for §§4.4.4 and 4.5.3

**The magnitude of roster pressure and the consequences of roster pressure are two different things.**

In §4.4.4, lead the interpretation of the score difference with this sentence. Show how two large, equal penalties leave the original performance gap intact. In §4.5.3, bring the point back when introducing Equation (4.23). A change in relative order affects the list of winners only when it crosses the selection boundary. The [Players 81 and 82 example](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-02_threshold_and_capacity.md#the-magnitude-of-pressure-and-its-consequences) illustrates the distinction.

## The argument in reading order

| Where | What the reader learns |
|---|---|
| §§4.1–4.3 · Start with performance | Ranking strictly by measured performance gives all the places to the highest scorers. Selection with uncertainty still favors strong performers while allowing other candidates to advance. One draw differs from inclusion among the final K winners. |
| §4.4 · Define competition for distinction | Two teams can have similar average scores but different concentrations of credible contenders. θ locates the midpoint of competitive relevance and γ sets how quickly relevance rises. Averaging relevance across the full roster gives a shared pressure. λ controls how much it reduces each member’s score. The selection rule then compares scores across groups for K common places. The summary walks through this sequence. |
| §4.5 · Show the mechanism, then its scale | In the nine-player example a small change in relative standing can cost a candidate the last place. On fixed basketball teams, changing only the penalty moved an average of 16.39 of 615 places at the reference settings. The rates for the last two peer bins nevertheless ended nearly level. Both bins could lose places to players elsewhere. The replay follows the same 1–2 and 2–3 SD scorers and separates modeled changes from observed draft shares. |
| §§4.6–4.7 · Ask how grouping changes advancement | Pressure can change who advances even under random assignment. In §4.7.2, with θ fixed at the median, deterministic selection produces the most replacements at intermediate sorting. With stochastic selection, replacements persist even under complete sorting. Section 4.7.3 holds the scoring rule fixed and varies assignment preference at two levels of scarcity. |
| §4.8 · Test detection, then prediction | With a known penalty of one and 2.7% selected, the test detects pressure in all 200 simulated drafts on manufactured teams. On basketball inputs, 195 of 200 estimates are positive and 110 are statistically significant. For the actual drafts, the best nonnegative penalty is zero at the prespecified θ. Both models give identical predictions for all 4,961 later players. This leaves open whether congestion affects opportunities earlier. |

## Which basketball data are in the figures?

The fixed-roster figures use 22,795 players from 2009–2021 and 615 draft selections recorded through 2021. For Figure 4-10, the same college records were linked to draft outcomes through 2025, yielding 688 selections across the full cohort before training and test restrictions. The separate 2009–2025 college sample contains 28,355 players and 795 recorded selections. Its recent final seasons have incomplete draft follow-up. The expanded college sample is available for a later sensitivity comparison. [Expanded-sample handoff](../../03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md)

**Leave-one-out derivation.** Section 4.4.1 defines the peer mean and links to Appendix 4A.5. The derivation there shows how subtracting the focal person’s performance from the group total and dividing by the remaining headcount gives the peer mean. MOD-14 is closed.

## Figure and back-matter decisions for the reading copy

| Material | Recommendation and reason |
|---|---|
| §4.3, JN-01/02 and JN-03 v2 | The main text presents the corrected stochastic illustration alongside the observed and deterministic benchmarks. On the saved comparison, 387 of 615 actual draftees fell outside the highest of 16 scoring groups. This gives the reader a concrete reason to introduce uncertainty. [Figure progression](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/JN_progression.md) |
| Figures 4-1 and 4-2 | Keep 4-2 as the main worked example. Keep 4-1 if readers need the visual explanation of θ and γ before following the nine candidates. |
| Figures 4-3 and 4-4 | Figure 4-3 in Appendix 4A.7 changes capacity and threshold together. Figure 4-4 in §4.5.4 varies them independently to locate the threshold at which the most places change hands. Chapter 3 Figures X.2 and X.3 provide the basketball comparisons that the former Figure 4-4 illustrated. |
| Figures 4-5, 4-5a and 4-5b | Historical **4-5** is in Appendix 4A with its sample definition and caption. Section 4.5 proceeds from the Chapter 3 observations to **4-5a** (fixed-roster pressure comparison) and **4-5b** (temperature) on the original 22,795-player cohort. |
| Figure 4-6 and §§4.6–4.7 | Follow P6 into Group 2, then see how it fills. Exchanging P1 and P6 would reduce the share of performance variation between teams from about 77% to about 1%. Section 4.7 first changes the penalty on fixed teams, then changes who plays together under a fixed scoring rule. The [Levine–Gates handoff](Ch4_to_Ch5_Assignment_Math.md) preserves the mathematical details for Chapter 5. MOD-10 is closed. |
| Figures 4-7 and 4-8 | Appendix 4A retains Figure 4-7 on binning and Figure 4-8 on assignment preference. Section 4.7.3 retains the 2015 comparison. Changing assignment preference replaced about 58 of 2,134 winners on average at 50% selection and about 11 of 43 at 1% selection. |
| §4.8 and Figures 4-9 and 4-10 | Keep both figures together. The recovery test shows what signal the design can detect. The held-out test reports what it predicted from actual records. The main text explains why the early fit led to a change of method. Appendix 4A.2–4A.4 gives the likelihood, normalization and coefficients. The historical Bernoulli fit used 2011–2021. The assignment calibration used the full requested 2009–2021 window. MOD-06 is closed. The checklist records how the historical fit was reproduced. |
| Appendix 4A | Retain derivations cited by the argument, especially why a common group penalty cancels if winners are chosen entirely within each group. Collect historical implementation differences with the old fit. Move speculative alternatives to the publication record if no retained dissertation claim depends on them. |
| Appendix 4B | The file names, line numbers and implementation notes are valuable provenance. Preserve a working source register. Before the reading copy, decide which reproducibility entries need an appendix and replace editorial reminders with reader-facing citations. |

## Scope agreed by Charles · 18 December 2026

### MOD-07 · What does the team mean miss?

**Dissertation complete.** The example in §4.4.3 shows how groups with the same average performance can differ in their concentration of credible contenders. The paragraph following the example directs readers to §4.8 for the separate prediction question.

**Future paper — beyond dissertation scope.** Compare full-group mean performance and full-group roster pressure on the same held-out outcomes. Figure 4-10 uses a leave-one-out mean for its teammate scoring comparison.

### MOD-09 · What can scarcity tell us about θ?

**Dissertation.** Keep Figure 4-4. At the same 2.7% selection rate, the threshold that maximizes the share of places changing hands lies near the 50th percentile with random assignment. With assortative assignment it lies near the 84th percentile under deterministic selection and the 73rd under stochastic selection. Scarcity alone does not determine this threshold. [Threshold experiment](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-02_threshold_and_capacity.md#second-entry-what-we-found)

Figure 4-10 answers a separate question about predicting actual draft outcomes. We set θ at the training population’s 90th percentile before fitting. Section 4.8.2 explains that when λ stays at zero, the score equals individual performance for every θ. The fit at zero cannot distinguish thresholds. A different prespecified θ with λ re-estimated remains untested.

**Future paper — beyond dissertation scope.** Derive how scarcity, grouping and the selection rule affect the threshold of greatest influence. Separately assess whether θ, γ and λ can be estimated jointly and whether a predicted threshold improves forecasts on independent data. Review the distinction with Alex in light of [AG-37 and AG-38](Chapter_4_Alex_Comment_Review.md).

### MOD-13 · Where might congestion influence an Army career?

**Dissertation.** Close §4.8.2 by distinguishing recognition on a captain’s next evaluation from advancement to major. Present both as untested predictions for captains with comparable prior records. A record presented to a promotion board may already reflect earlier competition. Keep the [Chapter 3 Army verification and comparisons](../../03_Data_and_Empirics/notes/Chapter_3_Open_Work_Checklist.md#army) in scope.

**Future paper — beyond dissertation scope.** Follow the [dated Army predictions and test plan](../../../3-Master_Plan/Branch_Documents/20261217_Ch4_Army_Predictions_MOD-13.md). Validate senior-rater pools, test recovery of known penalties for both outcomes and evaluate forecasts on later cohorts. Report recognition and promotion separately, including null or contrary results.
