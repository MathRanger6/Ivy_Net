# Chapter 3 — Army officer promotion (section draft)

NVECTOR | 15 November 2026 | DRAFT for Charles | **Merged md + docx 17 November 2026** (canonical HERO in X.4, X.5, X.7)

Section numbers are placeholders until the chapter is assembled.

## X.1 Why this system fits

Army officer promotion connects evaluations produced within local rating relationships to advancement decisions made across a wider field of candidates. Officers serve in units and receive assessments from their rating chains, while centralized promotion boards compare eligible officers within the relevant competitive categories. The officers who shape an individual’s evaluation environment therefore need not constitute the full population competing for promotion. This separation makes the Army a useful setting for examining how an individual’s evaluated record and surrounding peer environment relate to subsequent advancement.

The analysis focuses on the transition from captain to major. Repeated personnel records identify officers’ ranks, assignments, and observation dates, while officer evaluation reports record assessments made during specified periods of service. Linking these sources allows us to follow officers through the promotion window and relate their recorded advancement to evaluations and peer environments observed during their careers. Cohort and observation-window restrictions determine how much opportunity each officer has had to reach major before the records end.

[OPEN: Confirm the final commissioning cohorts, observation window, and career-field coverage. The current 502-to-520 preparation does not impose a final Regular Army-only or continuous-active-duty component restriction. Quantify the retained component histories and resolve the intended promotion population before describing the final sample as Regular Army.]

The Army’s performance measure is itself an organizational evaluation. The proportion of an officer’s senior-rater assessments receiving the highest rating summarizes a record of recognized performance and potential, rather than an independently administered measure of achievement. That distinction is central to this setting: the local evaluation process is part of the relationship we seek to describe. The records allow us to examine how promotion varies with an officer’s own evaluation history and the evaluation histories of officers in the surrounding rating environment, while keeping those quantities distinct.

**Peer standardization (17 November 2026).** For the cross-domain headline figure, peer pressure is **B2**: leave-one-out mean of peers' evaluation signal, **z-scored**, **equal-width ten bins**, on **one row per officer** (last snapshot). **B1** (full-pool mean with self) and **B3** (own minus LOO) are sensitivity axes only. **B4** (smooth peer transform) is deferred. The March placeholder figure that plots own-minus-peer must **not** be cited as the canonical peer-environment display.

**[OPEN: Finalize peer-membership and timing rules for the chapter group definition. Final sample counts for the canonical display are fixed at the Slide2 export; broader cohort OPENs in X.4 remain.]**

## X.2 How the data were found

The Army analysis draws on administrative records available through the Army Analytics Group’s Person–Event Data Environment (PDE). These records bring together information needed to connect officers’ evaluated performance, organizational surroundings, and career progression. Their value for this study lies in that connection: promotion records identify advancement, while evaluation records provide information about the assessments and rating relationships accompanying an officer’s career.

Access to PDE developed through the author’s appointment as an assistant professor at the United States Military Academy (USMA). Senior leadership at West Point brought the environment to his attention, and its director explained the application process. The author completed the required project proposal, initial data scope, training, and certifications to obtain access.

On September 13, 2021, USMA’s Human Research Protection Program issued a “Not Research Determination” for the protocol “Army Talent Management – Network Science Analysis,” project control number 22-015. This was the sole formal determination received for the PDE project. The notice authorized data collection upon receipt and retained requirements for data protection and authorized sharing.

[OPEN: Add the date PDE access began and any required acknowledgment or access-agreement wording. Source for the determination: USMA notice dated September 13, 2021, project 22-015. A separate USMA dataset received later was not used in the dissertation and is not part of this analytical sample.]

Two complementary sources provided in a PostgreSQL database form the basis of the research file. The personnel table contained quarterly snapshots from 1999 through 2025, with more than 100 fields describing Soldiers across the Regular Army, Army National Guard, and Army Reserve. These repeated observations preserve career histories within the period covered by the table. The evaluation collection contained more than six million reports, recording assessments over specified periods of service and identifying the rating officials associated with those assessments. Linking the two sources allows us to place an officer’s evaluations within the personnel history and the changing rating environment.

The records were originally created for personnel administration rather than for this research question. Constructing the analytical data therefore required linking records across sources, reconciling their observation dates, and defining which officers belonged to the peer environment at a given time. These choices determine what the resulting measures describe and are documented separately from the administrative sources themselves.

## X.3 Sources and how they were linked

Linking personnel histories to evaluation records allows us to place an officer’s assessments within the career in which advancement occurs. The personnel file contains repeated observations of each officer, identified by a coded person identifier and a snapshot date. These observations record rank, component, career field, and unit assignment. Following the same identifier across snapshots provides the chronological structure for identifying service as a captain and subsequent promotion to major.

The author constructed the analytical files directly from the underlying relational tables. Initial investigation and SQL queries used Toad on Windows. Later, the Python libraries psycopg2 and SQLAlchemy connected queries to the database and brought their results into JupyterLab as pandas dataframes. Filtering and joining records in PostgreSQL reduced the volume transferred into Python, where further cleaning, variable construction, and analysis took place. Initial dataframe construction could require hours of execution, making this division between database queries and dataframe operations necessary for working with the full source collection.

Constructing a coherent table of officer evaluations required assembling information distributed across four relational tables. Data from the original two-page reports were split among these tables; some tables keyed on rated officers, while others keyed on unique evaluation identifiers. Additional lookup tables were constructed during preparation to support the SQL joins and interpretation of coded fields. SQL queries combined the report tables and lookup information into a coherent evaluation table for the target officer population.

[OPEN: Identify the contents of each of the four evaluation tables and document the join keys. Specify which tables use the rated-officer identifier, which use the unique evaluation identifier, and how those identifiers connect the report components. Inventory the additional lookup tables constructed for the evaluation joins, stating what each translated or linked and distinguishing them from lookup tables supplied with the source data. Confirm the checks that prevented duplicate or incorrectly linked evaluation records. The evaluation-rating lookup is described in X.5; the other tables remain to be documented.]

Officer evaluation reports supply the assessments and rating relationships associated with that history. Each report covers an evaluation period and identifies the rated officer, the rater, and the senior rater, together with their recorded assessments. The rated officer’s identifier links the report to the personnel history. Rater and senior-rater identifiers provide a separate connection among officers evaluated within a shared rating environment. Unit codes and organizational lookup files supplement those relationships with information about assignments and organizational structure.

The linkage must reconcile two different clocks: personnel snapshots describe an officer at an observation date, whereas evaluation reports describe a period of service. The historical analysis used completed evaluations to construct the performance history available by a snapshot date, while using evaluation periods covering that date to identify the associated senior rater. These assignments distinguish the assessments already recorded for an officer from the rating relationship used to place that officer among peers.

[OPEN: Verify the precise evaluation-to-snapshot rules in the standardized run, including overlapping reports, gaps in evaluation coverage, and changes of senior rater. Confirm that performance histories used to explain advancement contain only assessments available before the relevant outcome.]

The historical peer groups brought together officers assigned to the same senior rater on the same snapshot date. This provides an observable rating environment, but it need not reproduce the comparison pool recorded on an individual evaluation report. The distinction matters because changing who counts as a peer can change both the size of the group and its measured performance. The chapter therefore keeps the construction of the peer group separate from the choice of measure used to summarize it.

[OPEN: Select and validate the final peer-membership rule. Specify whether the chapter uses snapshot-based groups, groups aligned to evaluation periods, or a comparison of both; report how that choice affects coverage and group size.]

## X.4 Cleaning and the final sample

Constructing the Army sample requires a reliable career history and enough observation time to distinguish advancement from an outcome that has not yet occurred. Cleaning therefore proceeds in two stages. The first addresses inconsistencies in the personnel histories; the second defines the officers, observation periods, and evaluation records used in the promotion comparisons. Keeping these stages separate distinguishes exclusions caused by unreliable records from restrictions imposed by the research question.

Sample preparation sought officers whose career histories supported a comparable captain-to-major progression. The source tables covered all Army components and career fields. SQL restrictions reduced these records before transfer into pandas, with additional eligibility and quality checks applied afterward. Physicians, veterinarians, lawyers, and other career fields with different progression timelines were excluded from the intended comparison. These exclusions define the population of interest rather than treating distinct career systems as defective records.

Gaps in quarterly personnel snapshots prompted manual investigation of substantial samples of the affected officers. New appointment dates or changes in component usually accompanied the gaps in the careers examined, supporting their interpretation as interruptions or changes in service rather than isolated missing records. Officers with gaps were excluded from the comparison to focus on continuous career histories within the conventional captain-to-major progression. This restriction defines the career population to which the analysis applies; it does not imply that interrupted or changing careers are themselves erroneous records.

The scope of the gap screen changed across versions of the preparation. The earlier process checked continuity within the captain period. The current process checks for gaps between each officer’s first and last snapshots in the extract, across the retained career history. That broader screen can exclude an officer for an interruption outside the captain period.

Checks also addressed unusable identifiers or career-field codes, multiple appointment dates, and multiple dates of rank for captain. More than one date of rank can reflect a substantive change in career path. For example, an officer entering the Army’s physician-assistant program may leave the conventional rank sequence, be recommissioned as a first lieutenant, and later reach captain again with a new date of rank and year group. Such histories complicate identification of a single captain-to-major progression. Records across ranks were otherwise retained to reconstruct career milestones before restricting the analysis to observations at or after promotion to captain.

[OPEN: Verify the author’s recollection that approximately 150 officers out of roughly 30,000 screened had snapshot gaps and were excluded, and that no gaps were shorter than nine months. Confirm the screening stage and denominator; these are not final sample counts. Specify whether nine months refers to the interval between observed snapshots or the duration of missing coverage, and do not treat this recollected minimum as the programmed exclusion threshold. Document the appointment-date and component fields examined, the number and selection of careers manually reviewed, and how those indicators supported the break-in-service classification. Confirm the implemented gap-detection rule and report exclusions under the captain-period and full-observed-history definitions.]

[OPEN: Confirm the exact identifier, appointment-date, and captain date-of-rank exclusion rules in the standardized run. Distinguish multiple distinct dates from repeated copies of the same date. Identify the component and rank rows used for each check, and report the numbers of officers and observations removed at each stage.]

The intended active-duty population must be distinguished from the component restrictions actually implemented. An earlier preparation excluded an officer if any captain snapshot had a non–Regular Army component code. This rule was stricter than retaining Guard or Reserve officers who served continuously on active-duty orders while captains. The current preparation does not apply either rule: its extract can contain mixed-component histories, and Regular Army rows are used for appointment-based year-group construction and selected duplicate-date checks rather than for a final sample-wide component exclusion.

Consequently, retention of Guard or Reserve officers in the current sample depends on the other eligibility and quality checks, not on a dedicated continuous-active-duty rule. Missing year groups, career-field restrictions, evaluation coverage, and other filters can remove officers indirectly, but these effects do not establish a Regular Army-only population. The component composition of the final sample remains to be quantified.

Cohort selection must also be considered together with the end of the observation window: officers who became captains near the end of the records may not yet have had the opportunity to reach major. Restricting the cohorts reduces this problem but does not establish that every remaining career outcome is resolved. The final sample description must therefore distinguish officers who reached major, those classified as having exited before promotion, and those still observed without promotion when follow-up ended.

[OPEN: Finalize the commissioning cohorts, career-field exclusions, study-end date, and component eligibility rule. On Vantage, count final-sample officers with any non–Regular Army captain snapshot, describe their component histories, and compare the current sample with the older all-Regular-Army-while-captain restriction. A continuous-active-duty alternative would require an explicit operational definition and validation; component alone does not establish duty status.]

[OPEN: Preserve the implementation distinction identified in CODA’s review: legacy 501 THREEC excluded any officer with a non-R captain row; the current 502 → 520 → df_pipeline_11 path has no equivalent final component screen. In 502, R scopes appointment-based year-group construction and selected duplicate-date checks; the gap screen spans the full observed history. The separate 513 experiment’s Regular Army row filter is not part of this standard path. Executable code uses R for Regular Army; the overview’s A label is inconsistent. Verify these findings against the exact frozen configuration used for each reported figure, and record sample counts before and after the final decision.]

Evaluation coverage introduces a further restriction. An officer may have a usable personnel history but lack the evaluation records needed to calculate the performance measure. The historical displays excluded officers without the required evaluation information. Missing evaluation coverage must remain distinct from a recorded history containing no top-box assessments: the former leaves performance unmeasured, whereas the latter supplies an observed value. Peer measures likewise require enough linked information to establish both group membership and the performance of the officers included in that group.

[OPEN: Specify the minimum evaluation coverage, treatment of missing senior-rater assessments, and handling of officers without a defined peer measure. Document whether each restriction changes the focal sample, the population used to construct peer measures, or both.]

The descriptive comparisons use one observation per officer so that repeated personnel snapshots do not give longer-observed careers greater weight. In the historical promotion bars, officers still observed without promotion at study end remained in the denominator. Their inclusion means that the displayed proportion describes promotion observed within the study window, rather than an officer’s eventual probability of promotion. The final sample account will report these unresolved outcomes alongside promotion and exit counts.

[OPEN: Confirm the rule selecting each officer’s performance and peer-context observation for the chapter comparisons, including its timing relative to promotion or exit.]

[TK: Insert the final sample-flow counts, observation dates, evaluation-coverage summary, and numbers promoted, exited, and unresolved. Populate these from the selected standardized run; do not substitute historical figure counts for the final chapter sample.]


#### Canonical HERO display (cross-domain pair with basketball)

| Step | Rule |
|------|------|
| Row grain | One row per officer: **last snapshot** (Cell 11 export grain) |
| Peer axis | **B2** — `z_pool_loo_snr_fwd` (LOO pool mean forward signal-to-noise ratio, z-scored) |
| Pool floor | `min_pool = 3` |
| Bin floor | `min_group = 3` per displayed bin |
| Band | **Full sample** (not Band of Excellence dropout) |
| Outcome | **`last_event`** — promotion (`event = 1`) on that last snapshot |

Feather of record for z-columns: `df_pipeline_10_5_cox_zscored.feather` (or Cell 11 with `include_z_cols` when configured).

Lock: `5-Manuscript/Ship_Shape/CANONICAL_HERO_LOCK.md`.

## X.5 The four concepts

The Army records distinguish an officer’s evaluated performance, the group in which that performance is assessed, the measured characteristics of that group, and subsequent advancement. These quantities are related, but each describes a different part of the career environment.

Performance. Individual performance is represented by the proportion of an officer’s recorded senior-rater assessments that receive the highest rating, referred to as the top box. The numerator counts top-box assessments, and the denominator counts assessments with a recorded senior-rater rating. The historical measure accumulates completed evaluations available by the observation date. It therefore summarizes an officer’s evaluation history rather than performance on a single occasion. Because these assessments express organizational judgments of performance and potential, the measure captures evaluated standing rather than an independent measure of ability.

Changes in evaluation terminology were reconciled through a SQL lookup table that mapped equivalent ratings from the older and newer versions to a common set of categories. Although the label for the highest senior-rater rating changed, its code remained the same, and both versions counted as top-box assessments. Other rating codes differed between versions and required explicit mapping. The correspondence between categories was established using knowledge of the Army evaluation system, providing a consistent coding vocabulary for the combined evaluation records.

[OPEN: Identify the evaluation-form versions, their coverage dates, and the source codes and standardized categories in the rating lookup table. Document the mapping rules and any checks of their implementation; assess comparability across versions separately from the common coding vocabulary. Confirm the minimum number of assessments required, the observation date used for the chapter comparisons, and any subsequent standardization of the performance measure.]

Group. The group represents the officer’s local rating environment. In the historical construction, officers belong to the same group when they are associated with the same senior rater on the same snapshot date. Membership can change as officers move between assignments or rating relationships. This group need not coincide with an organizational unit or with the wider population considered for promotion to major. It identifies the environment in which evaluations are produced, while advancement is determined through a broader selection process.

[OPEN: Replace the historical description with the validated group-membership and timing rule selected for the chapter. State which officers are eligible to enter the group and how missing rating relationships are handled.]

Peer context. The performance of the surrounding officers can be summarized in several distinct ways. The full-group mean (**B1**) includes the focal officer’s own performance. The leave-one-out peer mean (**B2**) averages only the other members’ performance, describing the environment surrounding that particular officer. Subtracting this peer mean from the officer’s own performance produces a third quantity (**B3**): relative performance within the group. A standardized version of **B3** underlies an older Army display (March placeholder); its horizontal axis combines own performance with peer performance and must not be cited as the chapter’s canonical peer-environment measure.

**Canonical Chapter 3 figure:** **B2** only — `pool_loo_snr_fwd`, z-scored as `z_pool_loo_snr_fwd`, equal-width ten bins, one last-snapshot row per officer. **B1** and **B3** appear in the Army binning comparison deck (`5-Manuscript/Ship_Shape/b13_Plots_Army/`). **B4** (smooth peer transform) is not yet computed for Army.

Advancement. Advancement is recorded promotion from captain to major during the observation window, regardless of whether it occurs early or at a later promotion opportunity. The personnel history supplies the promotion date. The historical analysis separately classified officers who disappeared from the records before study end without a recorded promotion and officers who remained observed without promotion at study end. These categories distinguish recorded advancement, apparent exit, and an unresolved outcome. As described above, the historical promotion proportions retained unresolved officers in the denominator and therefore measure advancement observed during the available follow-up.

[OPEN: Reconcile promotion and exit coding with the final component definition. CODA’s review finds that the current major date-of-rank assignment can use a major snapshot in any component. Disappearance from the extract does not by itself establish departure from the Regular Army promotion pool. Identify promotions across component changes, verify apparent exits, and confirm the treatment of unresolved outcomes before interpreting the descriptive comparisons.]

## X.6 What this system cannot give us

The Army records connect evaluated performance, rating environments, and subsequent promotion, but those connections do not by themselves identify the causal influence of peers. Officers observed in different groups may also differ in prior performance, assignments, career opportunities, and other characteristics associated with advancement. Comparing officers within similar performance bands narrows one measured difference without making their career circumstances equivalent. An association between peer context and promotion therefore does not establish what would have happened to the same officer in a different group.

The performance measure also forms part of the institutional process under study. A top-box proportion summarizes judgments made by senior raters, whose assessments may reflect both the officer’s performance and the context in which it was observed. The available measure cannot independently separate underlying performance from recognition of that performance. Nor can a cumulative evaluation history distinguish how much an officer developed through earlier peer environments from how those environments affected the assessments received.

The constructed peer group provides a further boundary on interpretation. Officers associated with the same senior rater at an observation date need not constitute the precise comparison pool used for every evaluation, and that local environment is distinct from the wider promotion population. Consequently, a relationship between local peer performance and advancement does not establish a fixed number of promotion opportunities within each rating group. Its interpretation depends on the membership and timing rules used to construct the measured environment.

[OPEN: State the remaining discrepancies between the validated peer-group construction and the comparison pools recorded on evaluation reports. Report their extent where it can be measured.]

A single peer-context observation cannot represent an officer’s full history of exposure. Two officers with similar measured environments near the end of follow-up may have spent earlier years in quite different groups. The descriptive displays therefore cannot establish whether an observed relationship reflects a recent environment, sustained exposure, or a sequence of assignments. Those questions require analyses that retain the timing and duration of the changing peer relationships.

Finally, advancement is observed only within the available records. Officers without a recorded promotion at study end include unresolved careers, while disappearance from the extract may not always indicate departure from the intended promotion population. Differences in follow-up, evaluation coverage, record continuity, and component histories can therefore affect the observed proportions. Until component eligibility and event coding are reconciled, the current sample cannot be described as an exclusively Regular Army promotion population. The findings apply to the selected officers and observation window and do not automatically describe eventual promotion or generalize across career fields.

[OPEN: Quantify unresolved outcomes, uncertain exits, and uneven evaluation coverage in the final sample. Identify which limitations remain after the standardized checks and which can be examined through sensitivity comparisons.]

The canonical HERO outcome **`last_event`** codes promotion on the **last observed snapshot**, not the same estimand as basketball’s ever-drafted flag on a final season row. The cross-domain claim is **matched construction** on the display contract, not identical advancement definitions (see `CANONICAL_HERO_LOCK.md`).

## X.7 The descriptive result

**Canonical figure (cross-domain pair):** `5-Manuscript/Ship_Shape/b13_Plots_Canonical/Slide2.png`  
**Spec slug:** B2 · 10 bins · equal width · full · `last_event` · `z_pool_loo_snr_fwd`

On the filtered sample (**n ≈ 16,416** in the exported canonical run), promotion rate rises sharply across peer-quality bins from weak to strong LOO environments — a **monotone gradient** on B2, unlike the flat-to-mild basketball draft curve on the same display contract. End bins are thin (show **n** in bars; do not over-read the highest bin).

The displays below this headline in earlier drafts — own-performance bins, full-group versus leave-one-out comparisons, relative-performance (B3) reproduction, and band-of-excellence splits — remain useful sensitivity and motivation material. **Chapter 3’s matched cross-domain slide is B2 on this sample only.**

**Reproduction** (when Vantage is ready):

```bash
python talent/re_entry/army_hero_slide_plot.py \
  --axis b2 --direction fwd --scale z --band full \
  --n-bins 10 --bin-method equal_width --outcome last_event \
  --input big_dfs/df_pipeline_10_5_cox_zscored.feather
```

**Not for Ch3 headline:** March placeholder bars; B3 minus-LOO as the main peer slide; `ever_promoted` unless explicitly labeled as sensitivity.

**[OPEN: Confirm own-performance display, B1/B3 comparison deck, and band-of-excellence splits for appendix or supplementary material. Survival and competing risks belong in the separate survival chapter.]**

---

## Flags for Charles (Army)

1. **Prose ahead of Vantage PNG.** Slide2 export is the visual lock; rerun the reproduction command when convenient to refresh repo PNG under `talent/re_entry/output/hero/`.
2. **Executive summary** must **not** claim identical shape to basketball or tenure.
3. **B4** — mention only as future work if needed; no methods paragraph tonight.
4. X.4 OPEN brackets and TK sample counts still need Vantage freeze where they apply to the **full** chapter sample, not only the canonical HERO row set.
