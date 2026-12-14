# Chapter 3 desk guide — Data and empirics
Updated 14 December 2026

[Return to the dissertation overview](../../00_Project_wide/Dissertation_Desk_Guide.md)

**What is still outstanding in Chapter 3?** Open the [Chapter 3 Open Work Checklist](Chapter_3_Open_Work_Checklist.md). Each item carries the same ID as its note in Word. Start with **Required for dissertation** when writing, **Decision for Charles and Alex** when reviewing together, or **Future paper — beyond dissertation scope** when setting an idea aside.

Use this desk guide for the argument and the order of the figures. Use the branch records to recover what prompted an experiment, what changed, and what we learned.

## 1. The story, the chapters, and the plots

**Central question:** Among people with comparable measured performance, how does advancement vary with the peers around them? Establish what the data support, whether or not a strong inverted U appears.

Section 9 explains how to handle a new research question that arises while writing. PPM versus BPM remains parked at Charles’s request.

### Where this belongs in the dissertation
- **Introduction and literature:** Why the question matters; Army experience motivated the research question, while the evidence must establish the findings.
- **Chapter 3, Data and empirics:** Explain the systems and data construction, then present own-performance, peer-environment, and within-performance comparisons across Army, basketball, tenure, and Romania.
- **Chapter 4, Model:** Start with performance-only scoring and deterministic selection, introduce stochastic selection, then motivate congestion and additional ingredients by what simpler versions fail to explain.
- **Later contributions:** LG/group formation; connecting the model to data, fitting and prediction; survival analysis of timing and departure; synthesis. Their final numbering and allocation to chapters versus sections remain open. Do not treat the older work map as an approved final contents page.

### The five-step basketball progression
**1. Establish the full-population relationships.** The naive plot shows draft rate versus own performance. The HERO plot shows draft rate versus peer environment. They describe different horizontal axes on a common eligible population; neither by itself holds own performance constant.

**2. Zoom into a meaningful high-performance population.** The observed draft share is 615 of 22,795, about 2.7%, not an annual quota. The top 7% is our historical exploratory viewing window. Figure X.3 shows both views for the same 1,596 players, including 246 draftees. This selects a population; it is not merely enlarging an axis. Seven percent is not an estimated draft boundary or a final band-of-excellence definition.

**3. Distinguish candidate performance bands, including below the historical zoom when supported by the data.** Investigate exceptionally high performers, the proposed band of excellence (strong contenders whose advancement may be especially sensitive to peers), and an appropriate lower comparison band. These descriptions are hypotheses to operationalize, not established player types or guaranteed draft outcomes.

**10 December evidence update — where to look:** The full-sample check found 291 of 615 draftees (47.3%) at own PPM z = 1–2, compared with 135 (22.0%) at z = 2–3. The median draftee is at z = 1.447. The historical top-7% window contains only 40.0% of draftees, so it cannot bound all subsequent candidate bands. Figure X.4 gives the reason for examining both the 1–2 and 2–3 bands. Estimating the boundaries of a band of excellence remains a modeling question. Draft concentration does not establish where peer sensitivity is greatest. Exact counts, the paired distribution/rate figure, and the reasoning are in the [current branch record](../../../3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md#10-december-2026--are-we-looking-too-high-for-the-band-of-excellence). This is a bounded extension of B2, not a metric switch or a cross-domain change.

**4. Compare similar performance across peer environments.** Plot draft rates across peers within each declared band, preferably with directly compared curves on common axes. Show counts, uncertainty, and remaining variation in own performance. This is the chapter's required same-performance, different-peers comparison; it remains descriptive, not a causal experiment.

**Exploratory 16-bin result, 10 December.** The [1–2 versus 2–3 SD comparison](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/bands_1_2_vs_2_3_EW16.png) now uses the exact same 16 equal-width LOO peer intervals for both groups. The lower band's last three rates are 17.6%, 13.3%, and 14.6%; it does not reproduce the upper band's sharp terminal drop. Counts and uncertainty remain visible, and own-score composition still varies within each band. This extends the exploratory evidence without locking a band. The [branch record](../../../3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md) preserves the question, methods, counts, interpretation, and earlier versions.

**Dissertation comparison, 14 December.** Figure X.5 uses eight equal-width teammate-performance bins for both scoring bands on the 2009–2021 final-season sample. In the highest teammate-performance bin for the 2–3 band, 2 of 25 players were drafted. The 95% interval of 2.2%–25.0% describes the uncertainty around that bin’s 8% draft share. [Basketball draft, X.7](../drafts/20261202_Ch3_basketball_section_DRAFT.docx)

**5. Fit and evaluate the model.** Later ask whether the model explains these relationships and estimates where peer sensitivity is greatest. A relevance threshold, performance-band borders, and an empirical peak need not be the same quantity. Predictive claims require evaluation beyond reproducing the data used to fit the model.

### Where panels 7, 8, and the full mosaic fit
- **Historical panel 7:** Own-performance z = 2 to 3, draft rate across peers. A bounded-band exploration for steps 3-4; not yet a validated definition of excellence.
- **Historical panel 8:** Top 7% own performance, draft rate across peers. A high-performance zoom for step 2; it is not a naive plot and not exact control of own performance.
- **Historical panel 9:** Broader HERO result; some mosaics use a paired naive/HERO image. Check the manifest for the particular saved deck.
- **The full nine-panel mosaic:** A diagnostic overview: cohort; own/team performance; peer distribution; where draft mass lies in own-performance space; sorting/overlap; roster size; then panels 7-9. It helps inspect a domain, not dictate manuscript order. It is not nine independent results that must all enter the chapter.

**Story order is not panel-number order:** full-population naive/HERO -> top-7% zoom (panel-8 idea) -> bounded comparisons (panel-7 idea) -> model. This historical mosaic is different from the new nine-cell position-distribution grid and from theta/gamma sensitivity grids.

<!-- PAGEBREAK -->

## 2. Separate the measurement decisions

**One final row per person is a counting decision. The history summarized on that row is a different decision.** We can retain one outcome per player while comparing final-season performance with an observed-career summary. We do not have to duplicate the player's draft outcome across seasons to use career information.

### Current basketball baseline, not a claim of universal optimality
The Chapter 3 reference is 2009-2021, all eligible colleges, more than ten captured games per team-season, at least 20 total minutes per player-team-season, and one final eligible observed record per player. Transfer ties use the highest-minutes team in that season. There are 22,795 players and 615 recorded draftees. Own performance is season PPM standardized within season; the comparison peer axis is leave-one-out teammate performance. Preserve the exact clipping, roster construction, and bin definitions of any figure being compared.

This baseline is our return point. It does not establish that PPM is the best basketball measure or that min20 identifies regular rotation players. Twenty minutes is a total-season eligibility floor, not twenty minutes per game.

### What the candidate measures tell us
**Points per minute (PPM):** Scoring output relative to playing time. Compute season or career PPM as total points divided by total minutes, not an unweighted average of game PPM. PPM does not measure all contributions, and very small denominators can produce extreme game rates.

**Raw points:** Scoring volume. Specify points per game, season totals, or observed-career totals; they answer different questions. Totals combine scoring rate with playing time, games, and coverage. That can be relevant, but it changes the interpretation.

**Minutes:** Opportunity and participation, influenced by role, availability, and coaching decisions. Minutes help diagnose unstable rates and distinguish occasional participants from regular players. They are not a pure independent measure of talent.

**BPM:** An alternative broader box-score measure to examine separately. Its availability changes the sample in our stored data. A PPM/BPM comparison should distinguish a change in metric from a change in coverage. No evidence reviewed here establishes a universally best metric.

### Four clocks and units to specify
- **Outcome row:** One player, one recorded draft outcome, versus repeated player-seasons or games. Repeated rows give longer observed careers more influence unless the analysis explicitly handles that weighting and dependence.
- **Own-performance history:** Final eligible season versus all observed eligible career games. Final season describes a later observed stage; career pooling summarizes accumulated scoring and may dilute development. An observed career is not necessarily a complete career.
- **Peer membership:** Who counts as a teammate at the relevant date? Season roster, game participants, or actual overlapping court time are distinct groups. A box score alone does not establish simultaneous on-court exposure.
- **Exposure aggregation:** Terminal environment versus an average or total over games, seasons, or quarters. An average describes typical intensity; a total also reflects duration. Equal-time, minutes-weighted, and report-weighted summaries are different estimands.

### Cross-domain alignment
Army running evaluation ratios and tenure career publication rates summarize histories; the basketball baseline summarizes a season. That difference must be stated, not silently called identical measurement. Cross-domain comparability requires a clear common question and explicit domain-specific observation windows, not necessarily identical calendar lengths.

**Useful bounded check already available:** Compare final-season pooled PPM (A1) with observed-career pooled PPM (B4) in the new position matrix. Keep the same player cohort, and check whether transfers, game eligibility, and source coverage match before calling it a pure change of time horizon. For forecasting, all histories must stop before the target outcome; retrospective descriptive data need their actual timing stated.

<!-- PAGEBREAK -->

## 3. What the recent explorations contribute

These are readings of the three supplied exploration reports, not independent reproductions of their numerical results. None replaces the chapter baseline automatically. Labels such as "best inverted-U" in an exploratory memo describe an observed shape, not a criterion for choosing the scientific population.

### A. Position and metric distributions - 10 December
**Question answered:** How do scoring rate, points, and minutes vary by position and draft status, across final-season and observed-career scopes?

The position matrix starts from the canonical 22,795-player membership. Its A1 panel summarizes raw final-season PPM and B4 summarizes raw observed-career PPM. Other panels show per-game PPM, points, or minutes. The report explicitly distinguishes pooled ratios from averages of game ratios. Position labels come from the final record for pooled plots and game-specific records for game plots.

**Use:** Diagnose what each metric and time window represents. A1 versus B4 is directly relevant to Charles's final-season/career question. Per-game histograms weight players with more game records more heavily than player-level histograms.

**Does not establish:** Which metric best identifies talent, whether position has no effect on selection, or whether peers influence advancement. No new adoption decision is made here.

### B. Pass A sensitivity - 10 December
**Question answered:** How do the naive and HERO descriptions change with minutes requirements, season window, all colleges versus draftee-producing colleges, record unit, and PPM versus points?

The memo reports a weak/roughly flat fitted curvature for the canonical PPM all-college final-season baseline. Higher minutes cutoffs do not recover a strong inverted U there. More conspicuous declines appear in some restricted draftee-college/later-window analyses. Those restrictions change the population being described. Restricting colleges based on observed draft production also uses outcome information to define the sample.

**Use:** Show which descriptions are sensitive to reasonable construction choices and identify where population differences matter. A negative quadratic coefficient alone does not establish a visible interior maximum or a well-supported downturn over the observed range.

**Does not establish:** That the configuration with the most dramatic downturn is the correct one. All-player-seasons is not universally a "wrong" unit; it answers a different question and requires handling repeated outcomes and dependence.

### C. Same-game PPM and teammate PPM - 9-10 December
**Question answered:** Within selected players' game histories, how does focal scoring covary with teammates' scoring on the same night? The memo explores matched pairs, weighting, and points as well as PPM.

**Use:** Understand game variability and possible building blocks for time-varying exposure. A minutes-weighted teammate PPM is teammates' total points divided by teammates' total minutes; it differs from equally averaging each teammate's rate.

**Does not establish:** Draft probability versus peer environment, a causal peer effect, or a cumulative career-exposure result. The report says cumulative game-by-game exposure was discussed but not built in that pass. Its team-normalized negative pattern is constrained by an accounting identity. The imputed "game BPM" variant is not observed game BPM and should not be treated as independent validation.

### The distinction that prevents another detour
**Same-game scoring association is not the same question as cumulative peer exposure predicting eventual selection.** To study the latter, define credible time-specific peers, accumulate their measured quality under a declared weighting rule, then relate that player-level history to advancement. This is a new measurement branch, not a relabeling of the existing scatterplots.

<!-- PAGEBREAK -->

## 4. Army branch: credible pools before cumulative exposure

**Charles's concern:** A senior rater can move from job A to job B. Attaching that person's identifier retrospectively to whole OER periods may combine captains who never shared the same organizational rating environment. The exact contamination depends on which report windows overlap the implemented anchor date; a move does not automatically contaminate every pool.

This is a peer-membership question. Separately, Charles wants to compare terminal captain peer context with a running average of the environments experienced during captain service. Averaging over time cannot repair misassigned membership; it can propagate it.

### The proposed last-three-months alternative
Record this as a candidate sensitivity rule, not an implemented solution: reconstruct the relevant peer group over the last three months before the focal OER closes.

"Last three months" is not yet a complete rule. It could mean captains whose reports close in that window, captains whose rating intervals overlap it, or captains actually assigned to the relevant rating organization during it. Those sets need not coincide. A shorter window may reduce mixing, but cannot by itself prove common assignment, the correct grade, or actual contemporaneous senior-rating responsibility. It could also turn a peer roster into a sample of report completions.

### A proposed publication check for a senior rater who changed assignments
Use one senior rater with a known move between assignments. For one focal OER, compare the existing inferred peer set with the proposed three-month set. Label which peers actually belong to job A or job B using the available dated assignment/organization evidence. Report people retained, removed, and still ambiguous. Use deidentified examples in shared outputs.

Then resolve, in order:
- **Membership:** Which people shared the intended rating environment, and what evidence dates that relationship? Senior-rater identity alone is insufficient if it spans assignments.
- **Grade and anchor:** At what date must focal officer and peer be captains? Keep snapshot grade distinct from grade at OER close. Verify the run, not only the intended rule.
- **Performance timing:** Which completed assessments are available at each date? If later reports are painted backward, describe the exposure as retrospective; do not present it as information available for prediction at that earlier date.
- **Accumulation:** Average valid quarterly peer measures, or use another declared weighting rule. Explain missing quarters, unequal interval lengths, and whether the final object is mean exposure or duration-weighted total exposure.

### What belongs in the dissertation now
The retained historical November 16 B2 figure must be described using its actual historical construction. Later fixes cannot be attributed to it without a rebuild. Detailed provenance can remain in the future-paper work, but a membership error that materially changes what a dissertation figure measures is an essential issue, not optional polish.

For Chapter 3, CODA’s historical-run checks are ARM-A4 and ARM-A5. The moving-rater audit and alternative pool definitions are filed under ARM-B45 for publication. ARM-B6 covers cumulative exposure. [Army evidence checklist](20261204_CODA_Army_Open_Questions_Checklist.md)

<!-- PAGEBREAK -->

## 5. Our return point and how to avoid losing the thread

### What is decided, what is proposed
**Current working baseline:** Chapter 3 PPM, all eligible colleges, 2009-2021, one final eligible record per player, existing games/minutes rules, recorded draft outcome. The five-step story on page 1 records Charles's December 10 clarification.

**Required:** Same-performance, different-peers comparisons in the four domain drafts. Neither the presence nor the strength of a downturn is predetermined.

### Where the four comparisons stand on 14 December

- **Army.** The retained B2 figure uses 16,416 officers. The November 16 promotion count and historical construction still need verification. The matched own-performance figure and the within-performance comparison remain open (ARM-A7 and ARM-A8).
- **Basketball.** X.7 now goes from the full sample to the top-7% pair, then shows where draftees fall before comparing players in two scoring bands. The required items are source citations and final numbering of the position figure. Game histories, player profiles from principal component analysis, and extended follow-up are preserved for the paper (MBB-04). [Top-7% branch](../../../3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md) and [player-profile branch](../../../3-Master_Plan/Branch_Documents/MBB-PCA-01_player_profiles.md).
- **Tenure.** The 389-person peer sample spans 46 departments. Figure X.1 uses the 279 people with both an own rate and a peer rate, across 41 departments. The next figure uses those same 279 and their original peer rosters (TEN-05). The subsequent comparison holds own career publication rate within bands (TEN-06).
- **Romania.** The counties, placement coverage, selective-program definition, and main peer measure are decisions for Charles and Alex (ROU-02 and ROU-04). Those choices determine the denominators for the own-score, peer, and within-score-band figures.

For current item status and the matching Word locations, use the [Chapter 3 Open Work Checklist](Chapter_3_Open_Work_Checklist.md).

### A small record for each new branch
Before another run, write: **Question; one change; what stays fixed; what evidence would change our decision; where we return.** Afterward, add: **result; interpretation; adopted / parked / unresolved; output path.** Change related quantities together only when necessary, and name the coupling. For example, changing the eligible roster may change both a player's score and peer mean.

Use the reusable template in Section 6. Section 7 is an invented worked example; Section 8 demonstrates a reconstruction from actual saved evidence. Add real records to the existing walkthrough or relevant domain log, with links back here, rather than creating a new folder for every question.

Keep explanations of work in the dissertation. Keep exploration history and unresolved technical detail in the walkthrough or relevant checklist. A new plot does not silently supersede a manuscript figure. Selection of a metric or population should follow its meaning, data validity, and declared research question, not the prominence of an inverted U.

### Where the existing documents fit
- **This desk guide** explains the chapter sequence and the reason for each comparison. The [Chapter 3 Open Work Checklist](Chapter_3_Open_Work_Checklist.md) tracks what remains to finish the chapter.
- **JN_progression.md:** Model-building progression. Its last recorded sync is October 27: JN-01 and JN-02 locked; corrected JN-03 ready for review; no temperature fit recorded there. Those are document statuses, not a fresh audit of every later model artifact.
- **Jazz_Night_Experimental_Walkthrough.md:** Historical experiments and why settings changed. It contains the all-season/final-season and PPM/BPM comparisons. Do not repeat them without checking what is already recorded.
- **Chapter 3 synopsis and domain drafts:** Reader-facing chapter argument and required comparisons. The synopsis is `20261202_Ch3_chapter_synopsis_DRAFT.docx` in Chapter 3 `drafts/`.
- **Dissertation work map:** `5-Manuscript/00_Project_wide/VECTOR_PD44_Dissertation_Work_Map_and_Model_Chapter_Outline.md`. Useful architecture; older statuses and provisional chapter structure.

### Evidence and pointers
Repository root: **Cursor Workspace PDE**. This chapter guide and its open-work checklist live together in `5-Manuscript/03_Data_and_Empirics/notes/`.

- [Jazz-night progression](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/JN_progression.md) and [experimental walkthrough](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Jazz_Night_Experimental_Walkthrough.md).
- [Chapter 3 synopsis](../drafts/20261202_Ch3_chapter_synopsis_DRAFT.docx).
- [Historical basketball mosaic map](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/data_story/README.md).
- [SCOUT December 3 basketball evidence check](20261203_SCOUT_Response_Ch3_basketball_evidence_check.md).
- [Current Army checklist](20261204_CODA_Army_Open_Questions_Checklist.md).
- Supplied PDFs in `Desktop/Stuff I've Tried/`: `20261209_EXPLOR_game_ppm_vs_same_game_LOO_teammate_ppm.pdf`; `EXPLOR_pass_a_sensitivity_20261210.pdf`; `EXPLOR_position_distribution_matrix_20261210.pdf`. Reviewed as exploratory reports; numerical outputs not rerun for this guide.

**Change record - December 10:** Consolidated the chapter map, five-step high-performance progression, plot roles, metric/time choices, three exploration reports, and proposed Army three-month check. No manuscript, pipeline, figure, threshold, or historical lock changed.

<!-- PAGEBREAK -->

## 6. Reusable branch record

**Copy this for each substantive question.** Fill in the first half before running anything and the second half afterward. Short answers are enough. This is a memory aid, not a requirement to write another methods chapter.

### Before exploring
**ID and plain-language title:** [A stable short ID and the question in ordinary words.]

**Dates and owner:** [Started / updated; agent or person responsible. For a reconstruction, give both the original date, if known, and the reconstruction date.]

**Status:** [Planned / running / completed / parked / unresolved / superseded.]

**Priority and reopening condition:** [Must resolve now / one bounded check / recorded for later. Why this category? What evidence would move it? See Section 9.]

**Question and reason:** [What are we trying to learn? Why does it matter to the chapter or measurement?]

**Starting point:** [The current figure or analysis, its population, performance measure, peer measure, observation unit, outcome, and relevant time window. Link to the baseline rather than copying every setting.]

**What changes:** [One intended change. Identify any unavoidable coupled changes, such as losing players when switching to a metric with missing data.]

**What stays fixed:** [Cohort identities where possible, eligibility, outcome, weighting, bins, peer construction, and display settings. State which cannot remain fixed.]

**What would influence the decision:** [Coverage, validity, stability, substantive interpretation, or prediction under a declared evaluation. Do not define success as recovering the desired downturn.]

**Return point:** [The task and baseline we will resume when this check ends.]

### After exploring
**What actually ran:** [Exact output folder, saved command/configuration, input identity or fingerprint where available, counts, and deviations from the intended comparison.]

**What we found:** [A few sentences and a link to the plot/counts. Include an uninteresting or negative result. Distinguish findings from explanations.]

**Interpretation and limits:** [What does the result answer? What does it not answer?]

**Decision and who made it:** [Adopted / retained baseline / parked / unresolved. Distinguish a recommendation from Charles's recorded decision. Name what changes in the manuscript, if anything.]

**Remaining question or reopening condition:** [The specific missing evidence, or what new evidence would justify revisiting this branch.]

**Where we returned:** [What we actually resumed; if a new branch is necessary, link it explicitly.]

### Evidence labels for reconstructed records
Use **documented** for a saved statement or artifact, **author recollection** for Charles's account, **inferred** for our interpretation, and **unknown** where evidence is missing. A saved plot can establish what was displayed without establishing why it was chosen. A saved script's current defaults do not prove an old run's settings.

**Recovery order:** Search the existing walkthrough, notes, plot metadata/counts, saved commands, and relevant SCOUT/PEER/CODA conversation first. If necessary, ask Charles one targeted question. Rerun only if the missing answer still affects a current decision. Label a new recreation with its actual date; do not pass it off as a recovered historical result.

<!-- PAGEBREAK -->

## 7. Imaginary example - final season or career PPM?

**ILLUSTRATION ONLY. The findings and decision below are invented to demonstrate the template. No such comparison was run for this example, and it does not establish a real decision to retain final-season PPM.**

**ID / status / owner:** EXAMPLE-ONLY / completed in this fictional account / basketball analyst. Do not add this example to the actual findings register.

### Question and starting point
Does final-season scoring adequately represent performance for our draft comparison, or would an observed-career summary better serve the question?

The starting point uses one final eligible record per player and final-season PPM. That baseline remains in place during the check.

### What changes and what stays fixed
Compare two raw scoring summaries for the same players: final eligible season total points divided by minutes, and total points divided by minutes across all eligible observed career seasons. Do not use an unweighted mean of game PPM.

Keep cohort identities, draft labels, and game-eligibility rules fixed. Each player contributes one value to each distribution. Explicitly check transfer aggregation and incomplete career coverage. This initial diagnostic does not change HERO plots or band membership; both summaries are shown on the raw PPM scale.

### What would influence the decision
Look for meaningful shifts in rankings, particularly among high performers, and examine whether they reflect development, low exposure, or incomplete coverage. The interpretation we want the measure to support matters more than whether one curve looks more dramatic.

**Return point before starting:** The top-7% naive/HERO comparison using the existing final-season baseline.

### Imaginary findings
Most players have similar rankings under both summaries. Some who improved markedly in their final season rank lower under career PPM. Several apparent discrepancies involve careers beginning before the available observation window.

**Imaginary evidence location:** [In a real record, insert verified paths to the paired plots, player-level comparison, settings, and counts. No output path is invented here.]

### Imaginary interpretation and decision
The two measures describe different stages of performance. In this fictional example, Charles retains final-season PPM for the current comparison because the intended question concerns the later observed stage. Career PPM remains a sensitivity analysis. Neither measure is declared universally superior.

**Remaining issue:** Check whether incomplete historical coverage materially changes the career comparison before drawing stronger conclusions.

**Where we return:** Resume the top-7% naive/HERO pair. Do not silently carry career PPM into later plots or recalculate performance bands with it.

### Why this record helps tomorrow
We can remember that career PPM was interesting without forgetting why we retained the baseline in this example. An unresolved branch would instead name the missing check and remain parked; it need not automatically suspend unrelated writing.

<!-- PAGEBREAK -->

## 8. Recovering earlier branches - a real starting example

**Yes: several branches already have enough evidence to reconstruct.** We need not recreate all the analysis or rely on memory. The example below is based on the existing walkthrough, not a new execution or independent revalidation of its counts.

### RETRO-MBB-01: one player record versus all player-seasons
**Reconstructed:** December 10, 2026. **Original date:** Not assigned precisely here; documented before the October 27 canonical-starter decision. **Status:** Historical comparison completed; later baseline choice recorded separately.

**Question - documented:** Charles asked whether the naive figures used all player-seasons or final player-seasons, and requested both views with the same PPM filters and eight bins.

**Starting point and intended change - documented:** The 2011-2021 comparison used PPM, the established games/minutes rules, 19,803 players and 520 distinct recorded draftees. Change the records entering the bars from one final eligible record to all eligible player-team-season records. Keep the player population and draft labels fixed.

**Important coupled change - documented:** Both views use eight bins, but quantile boundaries differ when the record distribution changes. The equal-width comparison holds numerical boundaries fixed. The final-record rule retains the highest-minutes team within the latest eligible season.

**Findings - documented:** Final records total 19,803, with 520 positive labels (2.63%). All player-team-season records total 46,306, with 1,133 positive labels (2.45%). The latter is a record-weighted rate; 1,133 is not a count of different draft selections. Both quantile curves rise with own performance. The walkthrough identifies repeated observations, differing quantile boundaries, and sparse tails as interpretation limits.

**Decision trail - documented:** At the end of that comparison, the observation-unit choice was still open. Later, the October 27 progression locked a 2009-2021 final-record starter with 22,795 players and 615 draftees. This was a later decision with a different window, not a result of the 2011-2021 comparison alone. The saved all-season comparison remains supporting exploration.

**Return point recorded on 10 December.** The next step then was the high-performance zoom using the final-season baseline. That comparison now appears in Figure X.3.

**Evidence:** [Walkthrough, Sections 5, 7, 9-10](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Jazz_Night_Experimental_Walkthrough.md); [saved comparison mosaic](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/03_ppm_all_vs_final_ps/PPM_8bins_final_vs_all_PS_mosaic.png); [recorded canonical lock](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/JN_progression.md). Exact historical execution settings should be checked in that output folder if reproduction is needed.

### Other recoverable branches - not an automatic work queue
- **PPM versus BPM - PARKED by Charles, December 10:** Walkthrough Sections 3 and 12 preserve the comparisons and missing-coverage qualifications. Leave both further testing and retrospective reconstruction of this branch aside for now.
- **Gibbs score-clipping correction:** Section 14 preserves the erroneous and corrected plots, counts, settings, and return point. This is an implementation correction, not a new scientific metric choice. Strong starting evidence.
- **Minutes thresholds, season windows, and draftee-college restrictions:** The December 10 sensitivity memo records settings and outcomes. Recover the decision, if any, separately; a plot labeled "best inverted-U" is not proof that its population was adopted.
- **Final-season versus observed-career distributions; same-game teammate scoring:** The supplied December 9-10 memos already record scope and limitations. They can become branch records without claiming that cumulative exposure was implemented.
- **Army rating-pool membership:** Combine CODA's historical-run evidence, Charles's recollections, and the current checklist. Keep the three-month proposal marked untested unless a saved implementation and result are found.

**Practical priority:** Recover branches that explain a current choice first. Do not turn this into a requirement to reconstruct every permutation before writing resumes. If no artifact survives, record the question and recollection honestly; recreate only when the answer is still needed.

**Update - December 10:** Added the reusable template, explicitly imaginary example, and one evidence-based retrospective record. No historical result was rerun or promoted into the manuscript.

<!-- PAGEBREAK -->

## 9. When a new question comes up during writing

**Must resolve now.** If the answer could change what a figure measures or who enters its denominator, record the affected claim in the [Chapter 3 Open Work Checklist](Chapter_3_Open_Work_Checklist.md) and work on the next supported passage while the evidence is retrieved.

**One bounded check.** Write down the question, the one comparison that would answer it, and where writing resumes. Keep the evidence in the branch record. Basketball provides a completed example: the distribution of draftees justified comparing the 1–2 and 2–3 bands in Figure X.5.

**Recorded for later.** When a question extends the study, preserve its motivation and evidence in the branch record. Use the future-paper category in the checklist for publication work you and Alex want to retain.

### How we sorted the questions on 10 December

The entries below preserve the reasoning and proposed order on that date. B1 and B2 became Figures X.3–X.5. The checklist at the top gives the current disposition of the remaining Chapter 3 items.

### A. Must resolve now
**Meaning:** Existing evidence raises a material question about what a retained result measures. Establish the relevant fact, correct the claim, or explicitly withhold that result. "Now" applies before relying on the affected claim; it does not mean all writing must stop.

**A1. Does the retained Army peer measure combine different assignments or grades?** The moving-senior-rater example and prior same-rank correction raise a concrete validity issue. CODA should establish whether the actual November 16 input used for the retained B2 figure is affected, using its saved configuration and a targeted membership audit. Later corrected runs do not prove the historical figure was corrected. Close with a supported definition and evidence of material impact, or qualify/withhold the affected interpretation until repaired. A new three-month rule is not the answer until tested.

**A2. Which history and dates feed the Army figure?** Confirm terminal versus cumulative peer exposure, dates used for rank and membership, completed-report versus retrospectively attached scores, and the evaluation history used in own/peer top-box ratios. These determine the meaning of the figure. Checking the existing run is essential; implementing a new cumulative measure is a separate later branch. Use CODA checklist A4-A5 rather than create a competing audit list.

**A3. Are the basketball comparisons actually comparable?** Before promoting a within-band plot, identify its parent cohort, one-player versus repeated-season unit, peer axis, clipping, and band. The top-7% saved candidate matches the canonical settings; older z = 2-3 displays use different restrictions. Label those historical differences now; resolve sample alignment before claiming a matched Chapter 3 comparison. No blanket rerun is required merely to retain them as exploratory evidence.

### B. One bounded check
**Meaning:** A specific, limited comparison can answer a decision we need to make. Specify its endpoint and return point. These are candidates in sequence, not simultaneous assignments.

**B1. High-performance zoom - FIRST basketball task.** Recover the top-7% naive and HERO pair on the canonical cohort. Check existing artifacts; identify any missing companion. Review counts and the information this population window reveals. End with the pair and a short branch record; do not expand into a threshold sweep.

**B2. Which bounded bands express the next question? - AFTER B1.** Use the existing own-performance distribution to propose interpretable exceptional/excellence/lower bands. Review support before running comparisons; then check own-performance variation within each peer bin and uncertainty. Historical z = 2-3 is a candidate, not a settled boundary. End with a declared descriptive specification, even if it yields no downturn.

**B3. Final-season versus observed-career performance - QUEUED.** Review the already available A1/B4 position distributions and their aggregation/coverage. Keep one player-level outcome in both. End by stating whether the existing evidence justifies a targeted paired comparison; do not automatically replace final-season PPM or rebuild HERO across domains.

**B4. Points, minutes, and low-exposure instability - QUEUED.** Read the existing distributions and minutes sensitivity results first. Identify whether a specific denominator or coverage problem affects the intended high-performance population. End with either one targeted audit or a documented decision that no immediate change is supported. Do not repeat a broad cutoff ladder solely to find a preferred curve.

**B5. Army three-month proposal - AFTER A1 identifies the relevant failure.** For one known senior-rater move, compare the current peer list with a precisely defined last-three-month set against dated assignment evidence. End with whether it reduces mixing, which legitimate peers it loses, and what remains uncertain. This is a diagnostic check, not adoption across the pipeline.

<!-- PAGEBREAK -->

## 9 continued. Questions parked on 10 December

### C. Recorded for later
**Meaning:** Preserve the question and its evidence without treating it as a present obligation. Reopen when the named trigger occurs. Parking does not establish that the existing method is optimal or excuse a demonstrated error.

**C1. PPM versus BPM - explicitly parked by Charles.** No new metric comparison or retrospective reconstruction now. Existing files remain available. Reopen when Charles chooses to revisit it or a specific material problem with the current scoring measure requires that discussion.

**C2. New cumulative game-level basketball exposure.** Potentially useful, but requires deciding game participants versus actual shared court time, peer scores, weighting, timing, and missing coverage. Same-game scoring scatter is not already this analysis. Reopen after the season-level question and peer definition are settled and a concrete need for exposure history is identified.

**C3. New Army cumulative-exposure specification or monthly reconstruction.** First establish valid membership and what the retained figure already uses. A newly chosen running average can wait; finer time resolution cannot repair wrong membership by itself. Reopen after A1-A2 and the focused B5 check, if needed. Existing cumulative outputs can be inspected as evidence without committing to a new implementation.

**C4. Changing the standard across all domains.** A useful basketball result does not commit us to rewrite Army, tenure, and Romania. Reopen after the change has a defensible meaning and demonstrated value in its original setting; assess comparability separately in each domain.

**C5. Automatically adopting the strongest inverted-U configuration.** Keep draftee-college, later-window, points, and minutes alternatives as sensitivity evidence. Reopen a population change only with a substantive sampling or data-quality reason, not because its curve is more dramatic. No decision here discards those experiments.

**C6. Switching the draft cross-section back to all player-seasons.** The historical comparison is already documented; the one-player baseline remains. Reopen only if the question becomes longitudinal and the analysis explicitly addresses repeated outcomes, exposure, and observation weighting.

**C7. Model-estimated excellence boundaries and theta.** This is planned later work, not abandoned. Reopen at the fitting/prediction stage after empirical variables, outcome, candidate pool, and likelihood are specified. Do not require fitted boundaries before showing honestly labeled exploratory bands, or equate a 2.7% pooled observed draft share with an annual quota.

**C8. Reconstructing every old branch and every provenance detail.** Recover the branches explaining current decisions first. Other reconstruction can wait unless it reveals a material contradiction in a dissertation claim. Detailed publication provenance remains valuable in the future-paper record.

### Work order recorded on 10 December
**Basketball:** B1 first. B2 follows once the high-performance zoom is understood. B3-B4 stay queued unless a concrete defect makes them necessary sooner. These checks are not prerequisites to writing every unaffected part of the chapter.

**Army:** CODA addresses the specific historical-run questions in A1-A2. Ask for evidence before changing the definition. B5 becomes useful if the identified failure supports testing it. No agent has been contacted or assigned work by this update.

**Across domains:** Make no automatic propagation. Each proposed adoption needs its own meaning, evidence, and recorded decision.

**Rule for moving a parked item:** Promote it when new evidence threatens a current claim or it becomes the next explicit scientific question. If it remains merely promising, preserve it without interrupting the active task. Update this sheet and the branch record together so the reason is not lost.

**Update - December 10:** Added the three-category priority sheet, classified the current questions, and explicitly parked PPM/BPM. No new analysis, historical-result validation, manuscript change, or cross-domain method adoption was performed.
