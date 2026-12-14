# Questions for CODA: from raw Army data to the analysis dataframes

> **Current checklist (4 December 2026):** [20261204_Ch3_CODA_Army_Open_Questions_Checklist.md](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261204_Ch3_CODA_Army_Open_Questions_Checklist.md>). Use that consolidated list for remaining CODA questions, including the December 3 additions. This document is retained as the historical interview and question record.

Charles | DRAFT for Charles to approve before sending | 9 November 2026

Chapter 3 of the dissertation (data and empirics) needs an Army data section that starts at the raw data and ends at the columns used in the promotion and attrition histograms. You built most of that chain. The code shows what each step does. It does not always show why, and some of it may have changed on the move from AWS to Palantir Army Vantage.

Please answer from the existing code, notebooks and saved runs. **No new analysis is requested.** Where the answer is "I don't remember" or "never checked," please say so.

The chain we are reading: notebooks 501, 502, 503, 504/509, 512, then `build_df_masters.py`, then 520, all under `talent/talent_pipeline/`.

## Running interview questions — added 18 November 2026

This is the continuing question list for Charles and CODA during the Army Chapter 3 rewrite. Keep answers here with the supporting code/configuration/run reference. The original November 9 questions remain below; read the existing `20261109_CODA_Response_Ch3_raw_to_dataframes.md` before repeating that work. No new analysis, code changes, or manuscript edits are requested by this list. Open items remain placeholders in the proposed prose until resolved.

### Clarifications supplied by Charles on November 18

- Career-history and data-quality filters first define the broader eligible captain population (the “Everybody Bin”). Operational or “go-to-war” (GTW) selections are additional subsets. Officers can move between operational and other assignments during their captain years; GTW is not automatically a fixed officer-level attribute. Available selections included assignment at promotion and continuous operational assignment. The exact selection for each chapter result remains open.
- FMS Web hierarchy tables cover 2015–2021. For 2001–2015, Charles manually researched unit membership to identify operational divisions and other included formations, including the Ranger Regiment and Special Forces, and their subordinate units. The purpose was formation-level membership, not reconstruction of every intermediate historical headquarters.
- OERs contain unit codes for the rated officer, rater, and senior rater, but those fields were not always reliable. Personnel snapshots helped locate all three during evaluation periods. FMS records supplied the broader formation membership; the OERs supplied the rating relationships.
- Charles explained that changing units closes the current evaluation because the rating relationship changes. All snapshots within evaluation periods were retained because other metadata could change while the unit remained the same, including rank and marital status. The original survival work considered these changing characteristics; use “time-varying covariates” unless a causal treatment interpretation is separately justified.
- Charles described assigning the ultimately completed OER's raters and results to snapshots during the period it evaluates. This is a retrospective representation of the evaluated period. He emphasized that timing choices are configurable. It is not yet a claim about the exact settings used by every historical or current result.

### Further clarification — source environments, relational tables, and ratings

Charles clarified that PDE and FMS Web are the two main source environments. PDE consolidates many formerly separate administrative datasets. The personnel snapshots and OER records are data collections within PDE, not two separate source environments. Evaluation records were distributed across multiple relational tables, and additional lookup tables supported translation of coded values into interpretable labels and matching across tables. Charles wrote SQL to perform these translations and joins. He estimates using at least 8–10 PDE tables overall and now recalls 4–6 OER tables; these are estimates pending a script/table inventory, not verified counts. Earlier references to exactly four OER tables should remain provisional until reconciled. Distinguish source-provided lookups from lookups Charles constructed; do not assume they were all one or the other.

Charles also confirmed the formal distinction between raters assessing performance and senior raters assessing potential, while emphasizing that these judgments overlap in practice. This is his account of the regulatory distinction; locate the applicable regulation/form-era references before adding a formal regulatory citation. Describe the evaluation-derived measure accordingly, without treating performance and potential as empirically separable merely because the forms distinguish them.

### Further clarification — overall box checks and unavailable narratives

Charles explained that both raters and senior raters complete multiple coded assessments and brief narratives. The final overall rating from each official is the salient box check for this study; do not use “box checks” as if all individual checkboxes had equal meaning. His account of board practice emphasizes the officer record brief, recent evaluations, and occasional letters, with substantial weight on the senior rater's overall rating and narrative. These relative-importance claims are practitioner explanations, not a measured weighting of board decisions or a verified regulatory requirement.

The supplied evaluation data included the coded boxes but did not include either official's narrative text. Natural-language analysis of narrative signals was considered, not implemented on these supplied data. Charles consulted fellow officers who were Army HR professionals; they judged the box checks likely to provide the strongest signals to capture. This consultation supports the substantive rationale for the chosen measure, but does not establish a quantitative comparison against narratives or imply that narratives have no additional information. Preserve narrative unavailability as a measurement limitation. The current draft emphasizes the senior-rater overall top-box history; document the exact fields, harmonization lookup, and reported-run timing through the existing open code questions.

### Ethics-review clarification — verified USMA and Northeastern determinations

**RESOLVED — verified November 19, 2026.** Charles supplied Northeastern University’s formal Notification of IRB Action dated December 21, 2021, IRB #21-12-15, naming Laszlo Barabasi and Charles Levine for “Army Talent Management – Network Science Analysis.” Signed by Nan C. Regina, Director of Human Subject Research Protection, the notice determines that the proposed activity, as described in the submitted documentation, is not research involving human subjects as defined by the Department of Health and Human Services. This verifies the determination reported in the August 2024 proposal and supersedes the earlier consultation-only wording.

**Verified Northeastern notice:** [Barabasi-Levine IRB#21-12-15 Determination Letter (December_21_2021)[8].pdf](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/5-IRB Process/NEU/Barabasi-Levine IRB#21-12-15 Determination Letter (December_21_2021)[8].pdf>). The formal-notice verification question is closed; use the notice’s determination wording in the manuscript.

**Verified primary notice:** `/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/5-IRB Process/USMA IRB Approval.pdf`. The email is dated September 13, 2021, subject “22-015 Not Research Determination,” concerning “Army Talent Management – Network Science Analysis.” It states that the protocol is not research according to 32 CFR 219 because its results will not be generalizable. It authorizes data collection upon receipt and retains data-protection, sharing-authorization, and study-change notification requirements. Use the notice's exact designation rather than relabeling it an exemption or a separate human-subjects determination. This records the historical notice; it is not a new regulatory assessment.

`IRB_Submission.pdf` in the same folder is a 337-page submission/supporting-material packet; its request form is not itself a determination. The signed/issued USMA notice controls the date, project number and designation used in the paragraph.

**Manuscript correction applied November 19, 2026:** The Army Word draft now records both institutions’ documented determinations. The unsupported Northeastern verification placeholder has been removed. The PDE access start date and other unrelated access/provenance questions remain open.

### Q18-1 — Which population produced each Chapter 3 result? OPEN, CODA

**Coverage clarification from Charles, November 18:** The personnel source spans 1999–2025. The dates actually used in the analyses fall within that range and must be confirmed by CODA. Keep source availability separate from the selected analysis window. For each reported run, identify the configured date restriction, the earliest/latest retained snapshot dates, the study-end/censoring date, and the commissioning-cohort restrictions; these need not be identical.

**Date placeholder:** [OPEN—CODA: Confirm the analysis window and retained snapshot dates for each reported Army result. The personnel source covers 1999–2025; do not use that full range as the analytical sample period without verification.]

Identify the saved figure/run, input frame, base configuration and overrides. State whether it uses the full career-filtered captain population or a GTW subset. For each operational restriction, specify its unit of application: snapshot, promotion-time assignment, any operational service, all captain service, or another rule. Include the component rule actually applied, observation window, cohorts, and available sample counts. Do not infer the current result from a remembered option or a configuration default.

**Placeholder:** [OPEN: Confirm with CODA the exact population, career filters, and operational-assignment rule for each Army result reported in Chapter 3.]

### Q18-2 — Which OER timing choices were used? OPEN, CODA

Confirm separately (a) rating-chain/peer membership, (b) focal-officer evaluation metrics, and (c) peer evaluation metrics for the Chapter 3 figures and any survival model discussed. Explain whether ratings describe their own evaluation period retrospectively or enter a history only after the evaluation period ends. Identify the exact columns and run overrides, and distinguish evaluation end from signature/processing availability if the latter is recorded. For survival uses, state which information is assigned to each risk interval and how intervals crossing promotion/exit are handled.

**Local code inspected November 18 (not a verification of a saved run):** `talent/talent_pipeline/add_cum_oer_metrics_mod_working.py`, function `assign_oer_to_snapshots_fast`, defines `*_fwd` from the latest evaluation ending on or before the snapshot, and `*_bwd` from an evaluation containing the snapshot. It builds both timing variants. `talent/talent_pipeline/pipeline_config.py` exposes `TB_ASSIGNMENT_MODE_SELF` and `TB_ASSIGNMENT_MODE_POOL`; the base setting currently reads `forward`. Its comments distinguish overlap-based pool membership from metric timing. Charles's phrase “paint forward from the start of the rating period” corresponds conceptually to the code's within-period/backward variant, not necessarily its `fwd` label. Verify downstream membership and selected columns rather than assuming these comments settle every path.

**Placeholder:** [OPEN: Confirm the evaluation-period, performance-history, and peer-membership timing settings used for each reported analysis.]

### Q18-3 — How were earlier operational memberships verified? PARTLY RESOLVED; correction inventory OPEN, Charles/CODA

**Charles’s account, November 19, 2026:** The 2015 FMS Web hierarchy was first applied backward to earlier years. Charles then consulted data supplied directly by COL Everett Spain for *The Battalion Commander Effect*, made targeted manual corrections, and used institutional knowledge from his Army service and additional online unit-history research, including Wikipedia. Where an earlier affiliation remained uncertain and no correction was identified, he retained the original 2015 mapping. Many reconstruction steps and adjustments were coded in pipeline notebooks, including 503 and 509. This establishes the fallback rule; it does not establish that every historical assignment was independently verified.

**Historical source inspected:** `2013-10-11 UIC Wide and Long Layout.xlsx` and its `_ Working.xlsx` counterpart, in the parent Code_and_Data directory. The `Long Layout-Divs` sheet includes Post, DIV, BDE, Task BDE, unit name, UIC and UICBN, plus activation, deactivation, deployment and notes fields. The original also contains `UICs-Div` and `UICs-Corps`. The divisional heading specifies units that did not move home base or transform during 1991–2005. These are supporting historical references, not complete annual coverage for 2001–2015. File location verified: `/Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/3-data/COL Spain`.

**Related publication read in Zotero:** Everett Spain, Gautam Mukunda, and Archie Bates. 2021. “The Battalion Commander Effect.” *Parameters* 51 (3): 101–114. The research-methods section (p. 105) describes using contemporary and historical organizational records to identify deployable battalions and their six-digit UICs. The publication supports the provenance of the shared material; it does not document Charles’s subsequent corrections.

**Local pipeline inspection, November 19 (read-only; no rerun):**
- `talent/talent_pipeline/503_hierarchies.ipynb` constructs parent–children maps by fiscal year, traverses subordinate units, creates formation lookups, and crosswalks clear unit codes to PDE identifiers.
- `talent/talent_pipeline/509_uic_tools_clean.ipynb` and `509_generate_uic_tools_working_20Mar.ipynb` include reconstruction of company, battalion, brigade and division relationships, with organizational handling for headquarters, direct-report companies, detachments, and other unit categories.
- `talent/talent_pipeline/pipeline_config.py` enables early-year division backfill with `backfill_fy = 2015`; `py_503_hierarchies.py` contains the corresponding merge logic. This confirms a configured mechanism, not the exact settings or execution of every historical run.

**Still OPEN:** Trace individual historical corrections to their sources and retained pipeline versions; confirm source-year coverage for each reported run (some current filenames refer to 2015–2026, whereas Charles described the earlier acquisition as 2015–2021); quantify earlier assignments retaining the initial mapping and remaining unmatched/conflicting affiliations; identify the operational-assignment rule used for each result. Do not describe this as complete historical reconstruction or claim every recollected correction has been located in code.

**Manuscript updated November 19, 2026:** The Word hierarchy paragraph now distinguishes coded reconstruction, supporting historical checks, the retained 2015 fallback, and remaining uncertainty. Related OPEN items remain in the draft.

### Q18-4 — How were missing or conflicting assignment records resolved? OPEN, CODA

For the rated officer, rater and senior rater separately, document the precedence of snapshot versus OER unit codes, treatment of absent snapshots, overlapping evaluations, and shared start/end boundaries. Identify checks preventing duplicated snapshot rows or repeated counting of one evaluation as multiple evaluations merely because it spans several quarters.

### Q18-5 — What evidence supports career-history exclusions? OPEN, Charles/CODA

Retain Charles's recollection that gaps were generally at least nine months, often accompanied by appointment/component changes, and involved roughly 150 of 30,000 officers, as recollection pending verification. Confirm the implemented gap rule, its time span, the multiple-date-of-rank exclusions, and saved counts. Record how manual checks distinguished breaks in service from missing records. Do not turn recalled values into verified sample totals.

### Q18-6 — Which PDE tables and lookup transformations were used? OPEN, CODA/Charles

Inventory the actual SQL scripts and their source/dependent tables. For each, identify the information supplied and the join or decoding purpose, separating personnel snapshots, OER report components, source-provided lookup tables, and investigator-created lookups. Reconcile the recollection of 4–6 OER tables and at least 8–10 total PDE tables with the implemented pipeline. Retain exact table counts as placeholders until checked; the chapter body should emphasize the substantive linkage and translation decisions, with detailed inventory available separately.

**Placeholder:** [OPEN: Verify the PDE table inventory and lookup transformations from the SQL scripts, including the number of OER component tables and which lookup tables were constructed for this research.]

### Answer convention

For each question, add: **Answer; evidence path and code/function or run configuration; status (verified code / verified saved run / Charles recollection / still open); consequence for manuscript wording.** Preserve differences between historical and current runs. We will continue the interview one question at a time in chat.

---

### 1  What the raw sources are

For each raw source feeding 501–503 and 512: what system or file it comes from, what one raw row represents (an officer, an officer on a date, an evaluation), the key that identifies a person, and which raw columns carry the dates. Please say which raw columns survive into the final panel and which are dropped.

### 2  What is kept and what is dropped, in order

List each filter in the order it is applied: commissioned officers only, branch, rank, year group, inconsistent appointment dates, officers with no evaluation (the `noOER` setting), and anything else. For each, give the reason. If row or officer counts after each step were ever saved, please point to them. A single flow table (raw rows, then officers kept at each step, then the final panel) is what the chapter needs most.

### 3  How promotion and attrition are defined from raw columns

- **Promotion (event 1):** which raw column or change defines it? A rank change between snapshots, a promotion date, or something else? Does it mean promotion to major at any time, or early (below-the-zone) promotion only? Which one is in the final promotion histogram?
- **Attrition (event 2):** how is an exit identified? Does an officer who disappears from the snapshots count as attrition, and how are real exits told apart from a gap in the data, a move to the reserves, or a change of ID?
- **Neither (event 0):** how many officers end the window with no event, and why?

### 4  How a top-box rating is built from evaluations

Which raw evaluation columns give the senior rater's box check, and which values count as the top box? How are rater and senior rater identities obtained (503 hierarchies, 504/509 unit codes, 512 enrichment)? Where are the identities least reliable, such as missing, reassigned or merged units?

### 5  Run of record

Which notebook, configuration and saved run produced `ARMY_G1_pool_minus_mean_fwd_cif_b8.png` and the matching attrition figure? Our reading of the repo is that it is the 20260320 export of 520, using the base year-group filter (2002–2011). Please confirm or correct. If you still have saved outputs, we also need the snapshot date range and, for each band, the number of officers still open at the end (no promotion and no exit).

### 6  What is authoritative and what is superseded

Which of 501–512 and which helper scripts are the pipeline of record, and which are earlier versions to ignore? If an older and a newer version both exist, which would you cite?

### 7  Known quirks a reader should be told about

Anything about the data a careful reader would be surprised by and that is not written down: gaps in snapshot dates, changes in how a field was recorded over time, de-identification effects, years with thin evaluation coverage, or identifiers that change.

### 8  What can be said in print

Is there any restriction on what the dissertation may say about the raw sources, such as field names, counts, or the structure of the evaluation file? If the Army Analytics Group or the Person-Event Data Environment has guidance on this, please point to it. We would rather know now than at the formatting stage.

### Files for reference

- `3-Master_Plan/re_entry/_DISPOSABLE_Ch3_data_empirics_thread.md` (what we have established so far)
- `current_documents/talent_documents/520_PIPELINE_COX_OVERVIEW.md`
- `3-Master_Plan/re_entry/ARMY_fwd_bwd_and_pool_fix_for_dummies.md`
- `3-Master_Plan/re_entry/HEROs_and_PASSes/army_sandbox/EXTRACT_MANIFEST.txt`
- `3-Master_Plan/VECTOR_work/new_VECTOR_work/20261018_CODA_Response_NVector_Army_LOO_Questions.md` (the earlier round; please do not repeat answers already given there)


## 19 November 2026 — Practitioner clarification: promotion during an OER period

**Provenance and status:** Charles reported a telephone conversation with a former brigade commander, then supplied additional professional context. This entry preserves those accounts; it is not an independent verification of regulations, historical frequency, or pipeline behavior. No manuscript or code change is implied.

### Former brigade commander's account, relayed by Charles

- A captain pinning on major while still in company command was almost unheard of in the commander's experience. Charles explicitly clarified that this observation concerned **company command**, not every captain-level assignment.
- When a captain is promoted during an OER period, the officer is rated and enumerated alongside other majors.

### Charles's additional explanation

Charles described a tendency to move officers to the major's course as soon as possible. Many attend while still captains with promotable status: they have appeared on the published major promotion list but have not yet reached their promotion sequence number. In his account, sequence numbers distribute actual promotions across monthly increments over the course of the year. Selection for promotion and effective promotion are therefore separate events.

For a captain outside company command who pins on major while remaining in a job, Charles explained that the position is usually already a major's position. If it is not, he regards that circumstance as generally not a vote of confidence. This is a practitioner interpretation, not a rule that every temporary below-grade assignment is an adverse signal. Either way, his account is that the officer is rated and enumerated as a major after promotion.

### Implications for the measurement question

The company-command example should no longer be presented as a common occurrence. The broader issue of promotion within an OER period remains relevant, including officers already serving in major-level positions.

These accounts support distinguishing the rank-specific comparison used for the completed OER from the peer environment reconstructed for earlier quarterly observations. They do not establish that an officer's earlier captain quarters should retrospectively be assigned a major peer group. Nor do they settle whether a captain already serving in a major-level position experiences competition best represented by rank, position, or both.

The dissertation's observed promotion outcome remains effective promotion to major identified from personnel rank and date of rank, not appearance on a promotion list. Promotable status and course attendance must not be substituted for the promotion event.

### Open verification for CODA and practitioner follow-up

1. Quantify OER periods spanning effective promotion from captain to major, distinguishing company command from other positions where reliable position information permits.
2. For those periods, compare rank at each snapshot, rank at report close, the recorded report rank, and effective promotion date. Show how alternative membership rules change one worked example.
3. Keep promotable captains distinct from officers who have actually pinned on major. Establish whether promotable status is available in the data; do not infer it from course attendance or job alone.
4. Obtain applicable dated guidance and additional practitioner accounts on box-check profiles and enumeration, including any exceptions. The current evidence is a reported conversation and Charles's explanation.

**Related current/planned pool specification:** [19 November senior-rater pool note](20261119_Ch3_Army_SNR_peer_pools_current_and_planned.md).


## 19 November 2026 — Army Word draft integration and selected pool definition

Charles authorized integration of the approved interview material into the live Army Word draft. The working document remains `../drafts/20261115_Ch3_army_section_DRAFT.docx`; Markdown is not a competing current manuscript.

**Advisor guidance rechecked:** PD52, 4 November, approximately 13:11–18:48: explain why each system fits the conceptual criteria, then provenance, processing, and mapping to variables before results. PD54, 17 November, approximately 05:07–09:03 and 13:32–16:28: emphasize consequential cleaning decisions and why the organizational level and variables are appropriate, not SQL-level implementation details. The revision starts with X.1 “Why this system fits.”

**Decision recorded today:** Charles selected the rank-specific senior-rater evaluation pool as the peer environment, informed by the completed report's comparison group. This is a choice of construct, not verification that the current all-ranks code recovers it. Quarterly rank and assignment-based alternatives, the commander's account, promotable status, major-level jobs, and completed-report enumeration are explained in X.5. Daily workplace competition can differ from this proxy. Technical anchor details and performance-information timing remain to be verified with CODA.

**Integrated material:** two source environments (PDE and FMS Web); combined OER/NCOER collection; source versus analytical dates; hierarchy linkage and operational subsets; report reconstruction and lookup tables; iterative inspections of retained and excluded careers; intended versus implemented component restrictions; prior enlisted service; evaluation thresholds; cumulative TB ratios; distinct pool, LOO, relative-standing, and roster-pressure measures; terminal versus evaluation-weighted cumulative context; observed promotion versus board selection; survival censoring versus negative binary outcomes; liberal cohort follow-up; and explicit current-versus-planned implementation limitations.

Unresolved recollections remain OPEN, including approximately nine years of follow-up, captain-only reset, spanning reports, evaluation and peer thresholds, pool-size sensitivity results, actual exclusions, and final counts. Earlier figure specifications remain labeled as prior-run provenance pending validation. No new empirical results, code changes, or revised canonical figure lock were produced by this document edit.

**Preservation:** edited through Microsoft Word under Charles's existing profile with tracked revisions. No revisions were accepted and no comments removed. Backup: /Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/backups/20261115_Ch3_army_section_before_interview_integration_20261119_131817.docx.


## 19 November 2026 — Evaluation eligibility and the role of unit codes

**Confirmed by Charles:** Once OER data became available, recorded senior-rater identity supplied the basis for reconstructing senior-rater pools, regardless of the assigned unit code recorded on the OER or personnel snapshot. Earlier prestige-unit exploration had used organizational hierarchies to infer supervisory relationships. Snapshot UICs and the hierarchy served the separate task of classifying operational versus other organizational assignments. Unit-code disagreement does not override the recorded senior-rater identity. The timing and rank rules for membership remain subject to the existing code checks.

**Confirmed by Charles with certainty:** OERs lacking a senior-rater identifier were dropped from the OER dataframe and were neither considered nor counted. This exclusion preceded report counts and own-performance and peer calculations; it was not limited to excluding a report from pool reconstruction. The Word draft now states this exclusion.

**OPEN—CODA, strong recollection:** Charles is approximately 99% certain that reports with a senior-rater identifier but no overall senior-rater box check were also not counted. Confirm the exact exclusion, stage and numerator/denominator behavior. Do not conflate missing or “No box check” with an observed non-top-box rating.

**OPEN—CODA, recollection:** Charles believes officers with no qualifying OERs remaining were excluded from the analytical sample. Confirm whether this is an officer-level removal or missing-measure retention, the implemented setting and run configuration, and the number excluded. Verify the sequence relative to missing-identifier and missing-box-check exclusions and the minimum evaluation threshold. Do not present this officer-level exclusion as code-verified yet.

**Word update:** Added the confirmed report exclusion and these two explicit placeholders to the evaluation-eligibility paragraphs. Other open threshold, weighting and timing questions remain unchanged.


## 20 November 2026 — Closing-date pools, retrospective quarters, and promotion during an OER

The Army Word draft was updated through Word with tracked changes. This entry supersedes earlier assumptions that captain-only OER filtering and closing-date rank matching were already implemented. The evidence below is CODA’s supplied code review and run report, not an independently inspected Vantage officer record.

### Intended definition and current implementation
Charles intends both focal officer and peers to be captains at the focal OER closing date. The resulting peer environment is retrospectively assigned to quarters covered by that report. Quarterly assignment is distinct from time-weighted cumulative exposure. A routine commander replacement can leave the organizational peer environment continuous; senior-rater identity alone does not establish continuity or change. The senior rater’s own performance is not used; Charles confirms equal weighting of qualifying reports.

CODA reports current settings `active_at_eval_thru` and `same_snapshot_rank`. Membership uses the closing-date overlap anchor, but rank matching uses snapshot rank. Confirm exactly which snapshots supply focal/peer ranks and scores. There is no separate captain-rated-OER exclusion or captain-only cumulative reset in the described Cell 4 path. Any upstream restriction remains to be verified. Do not describe the selected closing-date captain rule as already implemented.

### Reported pool audit
Captain-coded rows with a senior-rater identifier: median about 22 to 12; p90 about 61 to 42; p99 about 95 to 67; maximum in the group table 271 to 87. These are provisional audit results, with denominator, focal inclusion, and data version still to verify. A separate 263-person group consists of rank code `000`, not captains. MATCH confirms reproduction of implemented rules, not correctness of the scientific definition. Remaining oversized captain pools still require investigation. Cross-assignment mixing under the stated rule requires recorded windows spanning the focal closing date; a former shared rater alone is insufficient.

### Follow one promoted officer in this order
1. Identify the final retained snapshot and event interval. CODA reports snapshots between captain and major dates of rank, with event=1 on the last interval and its stop at the exact major date. No extra step forces that row’s rank to CPT.
2. Identify completed OERs contributing to forward own performance through that snapshot. CODA reports cumulative counts over supplied eligible reports without a captain-rated-report filter.
3. Identify the backward-linked report, its closing date, and its rated rank. A report closing after promotion may still supply the retrospective pool anchor without entering forward performance.
4. Establish which rank, pool-size, missing-value, evaluation-count, job, cohort, and component filters apply, and whether they remove the officer or change the available measures.
5. Confirm final HERO inclusion and event status; the terminal row is selected by largest stop time in the reviewed path.

The prepared diagnostic `talent/talent_pipeline/army_prom_mid_oer_vignette.py` is to run on Vantage after Cell 11 against `big_dfs/df_pipeline_11_cox_analysis.feather`. There is no Army feather on the Mac. A real trace remains OPEN while PDE is unavailable. CODA’s illustrative example had a last-snapshot date after its promotion date, contrary to the stated retention rule; it is not evidence about the real data. Different forward/backward OER IDs alone do not demonstrate promotion during a report. No new analytical filters were implemented in this manuscript update.
