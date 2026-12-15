# Chapter 4 desk guide — Competitive congestion and advancement

15 December 2026 · [Dissertation overview](../../00_Project_wide/Dissertation_Desk_Guide.md) · [Working Word draft](../drafts/Ch4_Model_Shared_Working_Draft.docx) · [Open-work checklist](Chapter_4_Open_Work_Checklist.md) · [Experiment branch record](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md)

**Where to resume with Alex.** Read Figure 4-2, then Figures 4-5a and 4-10. They answer three different questions. Can a strong roster change who wins a place? How much does that happen under the model on the basketball teams we observed? Does adding roster pressure help predict who actually gets drafted? The performance-only selection figure now closes §4.3.2 (MOD-08 complete). The historical fit now occupies one paragraph in §4.8. Figure 4-6 now connects the six-player assignment to the experiments in §4.7. On the next read, check whether the distinction between average teammate performance and roster pressure is clear in §4.4 and the figures (MOD-03). The §4.4 summary and the first held-out prediction test are complete.

Use the **Word draft** for the reader’s argument and the printed proofreader notes. The **checklist** has one entry per open MOD ID, its scope and location. Update the note and checklist together when a decision is made. The **branch record** preserves what prompted each test, how it ran, the figures, and what we learned. This guide explains which evidence carries the chapter.

## How to connect the model to the evidence

At each transition between mathematics and data, give the reader a reason for the next step.

1. Explain the mechanism and what changes when we introduce it.
2. State the question the mechanism lets us investigate.
3. Introduce the example or population. Describe what we observed. When the analysis turns to a hypothetical experiment, mark that transition explicitly. Identify which inputs come from the data, what stays fixed, what changes and which outcomes the model generates.
4. Explain what the comparison shows and what it leaves unresolved.
5. Use the unresolved question to motivate the next development of the model.

In §4.3.2, we first describe where the 615 actual draftees fell among the 16 scoring groups. We then introduce a hypothetical experiment. We keep the same 22,795 players, their scores and the number of places fixed. Each rule determines who receives those places. Allowing uncertainty spreads selections across more scoring groups. Under the stochastic rule, players with identical scores still have equal chances. Section 4.4 asks how their teammates might change those chances.

## The argument in reading order

| Where | What the reader learns |
|---|---|
| §§4.1–4.3 · Start with performance | Ranking strictly by measured performance gives all the places to the highest scorers. Selection with uncertainty still favors strong performers while allowing other candidates to advance. One draw differs from inclusion among the final K winners. |
| §4.4 · Define competition for distinction | Two teams can have similar average scores but different concentrations of credible contenders. θ locates the midpoint of competitive relevance and γ sets how quickly relevance rises. Averaging relevance across the full roster gives a shared pressure. λ controls how much it reduces each member’s score. The selection rule then compares scores across groups for K common places. The summary walks through this sequence. |
| §4.5 · Show the mechanism, then its scale | In the nine-player example a small change in relative standing can cost a candidate the last place. On fixed basketball teams, changing only the penalty moved an average of 16.39 of 615 places at the reference settings. The rates for the last two peer bins nevertheless ended nearly level. Both bins could lose places to players elsewhere. The replay follows the same 1–2 and 2–3 SD scorers and separates modeled changes from observed draft shares. |
| §§4.6–4.7 · Ask whether sorting is necessary | Artificial assignment changes who plays together while keeping individual scores and team capacities fixed. In the configurations tested, pressure replaced some winners even with zero preference for similar teammates. Winner replacement can occur without a visible downturn in a binned curve. In §4.7 the contender threshold stays at the season’s 99th percentile even when the number of advancement places changes. |
| §4.8 · Test detection, then prediction | At 2.7% selection the known penalty was detected in 200 of 200 simulated drafts on manufactured teams and 110 of 200 on basketball inputs. The basketball rosters offered less variation in pressure. On actual outcomes the training fit chose a penalty of zero. Adding pressure gave identical predictions for the 4,961 later players. This limits the predictive claim for these cohorts. It leaves the mechanism’s existence in other settings open. |

## Which basketball data are in the figures?

The fixed-roster figures use 22,795 players from 2009–2021 and 615 draft selections recorded through 2021. For Figure 4-10, the same college records were linked to draft outcomes through 2025, yielding 688 selections across the full cohort before training and test restrictions. The separate 2009–2025 college sample contains 28,355 players and 795 recorded selections. Its recent final seasons have incomplete draft follow-up. The expanded college sample is available for a later sensitivity comparison. [Expanded-sample handoff](../../03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md)

**Leave-one-out derivation.** Section 4.4.1 defines the peer mean and links to Appendix 4A.5. The derivation there shows how subtracting the focal person’s performance from the group total and dividing by the remaining headcount gives the peer mean. MOD-14 is closed.

## Figure and back-matter decisions for the reading copy

| Material | Recommendation and reason |
|---|---|
| §4.3, JN-01/02 and JN-03 v2 | The main text presents the corrected stochastic illustration alongside the observed and deterministic benchmarks. On the saved comparison, 387 of 615 actual draftees fell outside the highest of 16 scoring groups. This gives the reader a concrete reason to introduce uncertainty. [Figure progression](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/JN_progression.md) |
| Figures 4-1 and 4-2 | Keep 4-2 as the main worked example. Keep 4-1 if readers need the visual explanation of θ and γ before following the nine candidates. |
| Figures 4-3 and 4-4 | Figure 4-3 is in Appendix 4A.7, with a pointer in §4.5.3. It shows how reducing capacity from three places to one and raising the contender threshold together change the nine-candidate example. The former Figure 4-4 has been replaced by a reference to Chapter 3 basketball Figures X.2 (full cohort) and X.3 (top 7%). |
| Figures 4-5, 4-5a and 4-5b | Historical **4-5** is in Appendix 4A with its sample definition and caption. Section 4.5 proceeds from the Chapter 3 observations to **4-5a** (fixed-roster pressure comparison) and **4-5b** (temperature) on the original 22,795-player cohort. |
| Figure 4-6 and §§4.6–4.7 | Follow P6 into Group 2, then see how it fills. Exchanging P1 and P6 would reduce the share of performance variation between teams from about 77% to about 1%. Section 4.7 first changes the penalty on fixed teams, then changes who plays together under a fixed scoring rule. The [Levine–Gates handoff](Ch4_to_Ch5_Assignment_Math.md) preserves the mathematical details for Chapter 5. MOD-10 is closed. |
| Figures 4-7 and 4-8 | Figure 4-7 is in Appendix 4A with its bin definitions, counts and caption. Section 4.7 explains how the apparent downturn depends on grouping and on the sparse last bin. Figure 4-8 follows in Appendix 4A. Section 4.7.4 retains the 2015 comparison. Changing assignment preference replaced about 58 of 2,134 winners on average at 50% selection and about 11 of 43 at 1% selection. |
| §4.8 and Figures 4-9 and 4-10 | Keep both figures together. The recovery test shows what signal the design can detect. The held-out test reports what it predicted from actual records. The main text explains why the early fit led to a change of method. Appendix 4A.2–4A.4 gives the likelihood, normalization and coefficients. Verification of the historical run’s effective seasons remains open under MOD-06. |
| Appendix 4A | Retain derivations cited by the argument, especially why a common group penalty cancels if winners are chosen entirely within each group. Collect historical implementation differences with the old fit. Move speculative alternatives to the publication record if no retained dissertation claim depends on them. |
| Appendix 4B | The file names, line numbers and implementation notes are valuable provenance. Preserve a working source register. Before the reading copy, decide which reproducibility entries need an appendix and replace editorial reminders with reader-facing citations. |

**Still open.** Charles and Alex decide whether predicting θ is a dissertation claim (MOD-09) and where the Army replication belongs (MOD-13). The fixed-roster experiments and basketball prediction already reported can be read on their own. Use the [checklist](Chapter_4_Open_Work_Checklist.md) for the remaining verification and the [branch record](../../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md) for the Army pool checks and recovery sequence.
