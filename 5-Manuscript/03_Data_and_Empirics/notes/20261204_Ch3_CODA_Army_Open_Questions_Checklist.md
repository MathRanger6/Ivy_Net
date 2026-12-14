# Army proofreader checklist

Current as of 14 December 2026. The IDs match the notes printed beside the relevant passages in Word. When an item closes, record the evidence or decision here and retire its Word note.

## Required for dissertation

- [ ] **ARM-A5** (X.3, Code and evidence). For the 16 November figure, verify the evaluation overlap rule, membership date, focal and peer rank dates, peer score timing, exclusions and standardization. Use the historical input to establish which officers could enter a group.  
  **Done when** — Trace membership and score timing to the historical input and code.  
  **Evidence** — A5. See the CODA detail below.

- [ ] **ARM-A2** (X.4, Code and evidence). The intended rule required component 1 throughout observed captain service. Locate the actual component screen for the November input, reconcile the earlier code review, and verify how Active Guard Reserve cases were coded. Document any discrepancy.  
  **Done when** — Identify the historical component fields, mappings and eligibility screen.  
  **Evidence** — A2. See the CODA detail below.

- [ ] **ARM-A1** (X.4, Evidence). The run selected year groups 2002–2011 with the calendar filter off. Recover its input and configuration, actual observation dates, captain-entry restrictions and occupational code mappings. Use these to describe available follow-up.  
  **Done when** — Save the historical settings and observed endpoints.  
  **Evidence** — A1, A6. See the CODA detail below.

- [ ] **ARM-A6** (X.4, Data verification). Of 39,517 officers entering the figure filters, 37,169 had usable evaluations and 16,416 remained after the pool threshold. Recover the promotion count and percentage from the saved bin table, verify how each threshold of three counts officers, and report available major upstream counts.  
  **Done when** — Reconcile the numerator and denominator to the exported bins and verify the threshold convention.  
  **Evidence** — A5–A6. See the CODA detail below.

- [ ] **ARM-A4** (X.5, Code and evidence). Verify which completed senior-rater reports entered the focal and peer top-box ratios in November. Check the lieutenant-to-captain boundary, missing box checks, distinct reports, weighting, minimum coverage and effective dates.  
  **Done when** — Document the eligible reports and both ratios’ numerator and denominator.  
  **Evidence** — A4. See the CODA detail below.

- [ ] **ARM-A3** (X.5, Code and evidence). Verify how the November input selects the terminal observation and counts effective promotion to major in component 1. Check promotions after a component change and reconcile the coded outcome with the intended treatment of departures and still-serving officers.  
  **Done when** — Trace the effective promotion and component through to the historical terminal outcome.  
  **Evidence** — A3. See the CODA detail below.

- [ ] **ARM-A7** (X.7, Figure and coding). Figure A is pending. Plot own top-box performance for the same officers, terminal observations and outcomes as Figure B. Check own-score availability for all 16,416. If any are missing, present the pair on the common sample and document its counts and uncertainty.  
  **Done when** — Save the matched pair, membership reconciliation, bin counts and promotion counts.  
  **Evidence** — A7. See the CODA detail below.

- [ ] **ARM-A8** (X.7, Analysis and figure). Compare recorded promotion across peer environments within bands of own top-box performance. Keep peer rosters fixed when selecting officers. Document band choices, timing, exclusions, officer and group counts, and uncertainty. Report the observed pattern in either direction.  
  **Done when** — Present the conditional comparison with verified counts and uncertainty.  
  **Evidence** — A8. See the CODA detail below.

## Decision for Charles and Alex

- [ ] **ARM-A9H** (X.3, Decision). Figure B covers the broader eligible population. Decide whether the dissertation will also report an operational-unit comparison. If retained, document that comparison’s hierarchy vintages, assignment rule and missing affiliations.  
  **Done when** — Record the decision and verify any selected comparison.  
  **Evidence** — A9, B3. See the CODA detail below.

- [ ] **ARM-A9S** (X.5, Decision). Decide where substantive survival results belong in the dissertation. If retained, identify the run, event, censoring, covariate timing and any competing events, and add a cross-reference to the results.  
  **Done when** — Record placement and verify any survival results cited.  
  **Evidence** — A9. See the CODA detail below.

- [ ] **ARM-D1** (X.5, Decision). Decide whether the available follow-up warrants a sensitivity comparison excluding the 2010 and 2011 year groups. If requested, repeat the November specification for 2002–2009 and report how the sample and result change.  
  **Done when** — Record the decision and any requested sensitivity results.  
  **Evidence** — A1, B7. See the CODA detail below.

## Future paper — beyond dissertation scope

- [ ] **ARM-B1** (X.3, Research). The proposal gives approximate source populations. For the paper, reconcile table sizes, snapshot dates, SQL extracts and linkage checks against the underlying records.  
  **Done when** — Archive population and table counts with extract dates.  
  **Evidence** — B1. See the CODA detail below.

- [ ] **ARM-B3** (X.3, Research). For publication, catalogue the historical unit corrections, fallback assignments and unmatched affiliations by year.  
  **Done when** — Archive the crosswalk exceptions by year.  
  **Evidence** — B3. See the CODA detail below.

- [ ] **ARM-B45** (X.3, Research and coding). For publication, trace promotions during open reports and senior raters who changed assignments. Compare alternative pool definitions and inspect unusually large groups.  
  **Done when** — Quantify affected records and compare alternative peer memberships.  
  **Evidence** — B4–B5. See the CODA detail below.

- [ ] **ARM-B2** (X.4, Research). The draft describes how suspicious careers were inspected. For the paper, reconstruct the gap durations, inspection records and exclusions by rule before attaching exact frequencies to those checks.  
  **Done when** — Link each exclusion rule to code, examples and a count.  
  **Evidence** — B2. See the CODA detail below.

- [ ] **ARM-B6** (X.5, Research and coding). Figure B measures the terminal peer environment. For the paper, verify how cumulative exposure weights successive observations and investigate alternative peer measures, including roster pressure.  
  **Done when** — Trace a cumulative score across observations and record the alternative definitions tested.  
  **Evidence** — B6. See the CODA detail below.

- [ ] **ARM-B7** (X.6, Research and coding). For publication, compare historical and corrected constructions, test sensitivity to pool rules and sparse bins, and develop fuller survival and exit diagnostics.  
  **Done when** — Archive the sensitivity specifications and results.  
  **Evidence** — B7. See the CODA detail below.

## Evidence already in hand

- [x] The supplied settings identify year groups 2002–2011, a disabled calendar-date filter and a broad eligible cohort.
- [x] The historical plotting record establishes the plotting-stage counts. ARM-A6 tracks the remaining numerator and threshold checks.

[Earlier pipeline review](20261109_CODA_Response_Ch3_raw_to_dataframes.md) and [senior-rater pool construction notes](20261119_Ch3_Army_SNR_peer_pools_current_and_planned.md). The bin table to retrieve on Vantage is ARMY_HERO_b2_fwd_z_ew10_full_run1.csv.

## CODA technical questions retained from 7 December

Use the scope labels above when planning dissertation work. The original item numbers below remain available for CODA’s replies.

**Purpose:** finish a defensible dissertation account without requiring the entire publication audit first. Preserve explanations of the work. Resolve facts that determine what the retained figures measure, and defer detailed reconstruction and robustness work where it does not change those claims. If a deferred check reveals a material contradiction in a dissertation result, bring that specific issue back to Part A.

**Scope of this handoff:** answer from existing code, saved configurations, outputs, and earlier answers. No pipeline changes, new parameter sweeps, replacement figures, or manuscript edits are requested. Some necessary evidence is on Palantir/Vantage, not the Mac. Identify the smallest missing artifact or check rather than infer a historical run from current defaults. The required new comparisons below are deliverables to plan, not authorization to execute them in this evidence review.

## Start here: the historical result we are documenting

The retained Army result is the **16 November 2026 canonical B2 figure**, not the March own-minus-mean/CIF figure and not a later run with revised peer pools.

- Peer axis: `z_pool_loo_snr_fwd`; full performance range; z scale; **10 equal-width bins**; outcome `last_event`.
- The canonical lock records `talent/re_entry/army_hero_slide_plot.py` with `--axis b2 --direction fwd --scale z --band full --n-bins 10 --bin-method equal_width --outcome last_event --input big_dfs/df_pipeline_10_5_cox_zscored.feather`. This is the recorded reproduction specification; verify the historical input and implementation separately.
- Supplied run metadata: **39,517 officers before plotting filters; 37,169 after the zero-OER filter; 16,416 after minimum-pool filtering; 16,416 after the finite-axis filter.** Both `min_pool_size` and `min_group_size` are 3. Their precise counting convention remains open.
- The displayed bin counts are 60, 225, 881, 2,736, 4,965, 4,641, 2,181, 657, 62, and 8, totaling 16,416. The promotion numerator is still pending.
- Charles identified the supplied configuration as the November 16 configuration: **year groups 2002–2011; `filter_dates.enabled = False`.** The stored calendar bounds are inactive and are not the analytical coverage dates.
- Occupational configuration includes CA + CS + CSS and excludes the listed problematic codes MC/DC/VC/SP/AN/JA/CH/MS. `exclude_other_jobs_during_target_rank = False` in the supplied configuration; this does not describe every upstream career exclusion.
- No GTW-only, prestige-only, or named-division restriction is selected. Hierarchy processing being enabled does not itself make the figure a GTW sample.
- Saved bin output to recover from Palantir: `ARMY_HERO_b2_fwd_z_ew10_full_run1.csv`.

**Answer format for every item:** status; concise answer; evidence path and function/cell/configuration or saved output; which run the evidence describes; consequence for the dissertation wording. Use **verified historical run**, **current-code finding only**, **author-confirmed account**, or **still open**. These categories must not be treated as interchangeable. If unavailable, identify what Charles must retrieve from Vantage. Keep answers under the IDs below so the checklist stays usable.

## Part A — Dissertation essentials

### A1. Recover the historical run identity and actual observation window

- [ ] Identify the retained November 16 input, configuration/overrides, and relevant code version. Distinguish the saved figure metadata, the documented reproduction command, and evidence that the input was built under those settings.
- [ ] Report actual earliest/latest retained snapshot dates, any captain-entry restriction, and the study-end date. Do not substitute source availability (1999–2025) or the disabled date-filter bounds.
- [ ] Explain the follow-up afforded to year groups 2002–2011. Charles deliberately chose a liberal window and recalls approximately nine years of captain follow-up; establish whether this was an individual requirement or a consequence of cohort and study-end selection. Identify the historical timing reference if readily available. Do not assert complete resolution of every career merely from year-group labels.

**Enough to close:** a run-specific description of the cohort and observation window, with any unavailable historical evidence explicitly qualified. Dropping year groups 2010–2011 was discussed as a possible sensitivity check, not an approved replacement or completed analysis.

### A2. Reconcile component eligibility and AGR coding — December 3 addition

**Author-confirmed rule:** component 1 at the first and every subsequent observed captain snapshot; a captain snapshot in another component excludes the officer. Earlier Guard/Reserve service as a lieutenant does not alone exclude an otherwise eligible captain history.

- [ ] Locate where that rule was applied to the November 16 input, or report that the historical implementation differs. Earlier CODA inspection found no equivalent global component screen in the reviewed 502→520 path; a Regular Army condition used for year-group or duplicate-date checks is not a sample screen.
- [ ] Map the relevant source and derived component codes consistently, including numeric 1/2/3 and letter codes where used. Do not infer eligibility from active-duty status alone.
- [ ] Establish how AGR officers are coded in these records and whether the historical rule retained them. If the records cannot resolve this, state the limitation without guessing.

**Enough to close:** the eligibility actually implemented for this figure, reconciled with Charles's account. The intended rule is settled; its historical execution is what remains open.

### A3. Reconcile promotion and the terminal observation — December 3 addition

**Author-confirmed outcome:** effective promotion to major in component 1 counts as success. Promotion in components 2 or 3 does not. Eligible officers who leave without a qualifying promotion, and those still serving without one at observation end, remain non-promoted in the descriptive display. Board selection or promotable status is not the event.

- [ ] Verify that the historical `dor_maj` and terminal `last_event` enforce that definition. Earlier code review found that a major date could be assigned from another-component row; identify where that was prevented or corrected, or state the discrepancy.
- [ ] Confirm how one officer's terminal row is selected and whether `last_event` preserves the qualifying promotion event. Identify any material loss from invalid intervals, post-captain rank sequences, or final-row eligibility.
- [ ] Confirm the distinction between event timing at the effective major date and covariates on the retained snapshot. Do not describe a quarterly measurement as observed on the exact promotion day unless it was.

**Enough to close:** the binary outcome and observation rule used by the retained figure. Until reconciled, retain “recorded promotion” and distinguish the author-confirmed definition from verified implementation. A survival censoring code is not automatically the definition of a negative binary outcome.

### A4. Establish which evaluations enter the running top-box ratios — December 3 addition included

- [ ] **Lieutenant history:** were lieutenant evaluations excluded from both numerator and denominator, and did totals reset at promotion to captain? Check both the focal officer's ratio and peer ratios used in B2. A captain-only snapshot panel does not prove a captain-only evaluation history.
- [ ] **Eligible reports:** confirm treatment of a senior-rater identifier with no usable overall box check. Charles is certain reports without a senior-rater identifier were dropped; his recollection that reports with an identifier but no box were also uncounted needs code confirmation. Missing assessment must not silently become a non-top-box assessment.
- [ ] Confirm distinct qualifying reports counted once, equal report weighting, the operative top-box mapping, and any minimum qualifying-report count. Clarify officers with no qualifying reports versus officers with qualifying reports but zero top boxes.
- [ ] Confirm the historical timing of the selected own and peer score columns: completed reports through the snapshot versus an assessment assigned retrospectively to its evaluation period. Explain the implemented timing in ordinary language; the `fwd`/`bwd` names alone are insufficient.

**Enough to close:** a reproducible numerator, denominator, eligibility rule, and timing statement. Until the history start is verified, say “running ratio of qualifying evaluations,” not “captain-era evaluations only.” Detailed form-era inventories and every join audit remain in Part B.

### A5. Establish what historical B2 actually measures

- [ ] Confirm the grouping key, overlap rule, and membership anchor in the November 16 run. Was the anchor the focal OER closing date, snapshot date, or another date?
- [ ] Identify the dates and fields used for **focal rank, peer rank, focal performance, and peer performance**. Determine whether the historical run included other ranks. Charles's intended captain pool at OER close and later `same_snapshot_rank` matching are not established as equivalent.
- [ ] Confirm B2 excludes the focal officer and averages peers' performance, not the senior rater's own performance. Identify the z-standardization reference population and treatment of missing peer scores.
- [ ] Explain both threshold settings of three: people or observations, focal included or excluded, and when each filter is applied. State whether the eligible peer population is constructed before or after focal sample restrictions.

**Enough to close:** a truthful definition and limitation for the canonical figure. Later same-rank corrections and their smaller pools cannot be attributed retrospectively to November 16. A full investigation of every oversized pool can be deferred, but evidence that the plotted axis is materially misidentified cannot.

### A6. Complete the essential sample accounting — December 3 addition included

- [ ] Recover the **promotion count and percentage among the 16,416 officers** from the saved bin CSV or a demonstrably identical historical input. Check that bin totals sum to 16,416 and success counts sum to the reported numerator; do not estimate successes from bar heights.
- [ ] Explain the verified plotting-stage counts above, especially zero-OER and minimum-pool exclusions. Recover major upstream career-history/evaluation-coverage totals where already available; identify row versus officer counts explicitly.
- [ ] Report the minimum evaluation requirement and its effect if a saved count exists. If reporting departures and still-serving negatives separately, verify those counts; otherwise do not invent that breakdown.

**Enough to close:** an accurate figure denominator, numerator, key eligibility restrictions, and a concise sample flow. An exhaustive exclusion-by-exclusion reconstruction is Part B, not a prerequisite to retaining the work explanation.

### A7. Prepare the required matched naïve and B2 comparison

- [ ] Confirm availability of own running senior-rater top-box ratios for the exact 16,416 canonical B2 officers, on the same terminal observations and with the same `last_event` outcome and window.
- [ ] If own performance is missing for any, report the common-sample size, promotion count, and exclusions. Both comparison plots must use that identical common sample; retain the original 16,416-officer canonical figure as a documented baseline.
- [ ] Identify existing compatible plotting code and the fields needed for bin counts and uncertainty. If no matching naïve figure exists, leave it explicitly required rather than substitute another cohort's plot.

**Status:** required dissertation figure, not yet supplied by this checklist. Charles has already chosen a common officer sample; do not re-ask that decision.

### A8. Prepare the required same-performance, different-peers comparison

- [ ] Identify the usable joint sample and existing implementation for promotion across B2 peer environments within narrow bands of own top-box performance. State available counts and coverage needed to choose defensible bands.
- [ ] Keep the underlying peer population fixed when selecting focal performance bands. Distinguish terminal B2 from accumulated exposure and from own-minus-peer relative standing.
- [ ] List the remaining author decisions: band boundaries, binning/display, and uncertainty presentation. Do not choose definitions because they produce an inverted U.

**Status:** this comparison is required for the dissertation and must not disappear into future-paper work. This handoff requests an evidence/implementation assessment; actual figure generation and final band choices follow separately. Report the relationship whether or not it bends down.

### A9. Conditional essential: any survival or assignment-specific result retained

- [ ] **If a survival/competing-risk result is reported:** identify that result's own run, time origin, event, censoring/competing-event rules, and covariate timing. Explain how it relates to the descriptive promotion analysis without treating CIF estimates and binary bin proportions as interchangeable.
- [ ] **If a GTW/prestige/formation-specific result is reported:** verify the actual assignment restriction, hierarchy coverage, and missing-affiliation handling for that result. These are not additional restrictions on the broad canonical B2 sample.

Charles and NVECTOR decide what belongs in the dissertation. CODA supplies the corresponding methods evidence. A general account of the earlier research does not require every historical model to be revived.

## Part B — Future-paper investigations and detailed provenance

These remain open and preserved. They are not blanket blockers for Chapter 3. Their basic definitions, when needed for a retained result, are covered in Part A.

### B1. Full source, SQL, and linkage inventory

**7 December 2026 — Source-scale note from the proposal; verification deferred while table access is unavailable.** The August 7, 2024 proposal reports approximately 200,000 officers, 38,000 warrant officers, and 1.8 million enlisted Soldiers/NCOs; its research-plan section gives 201,038 officers. It also reports 6.9 million personnel evaluation reports spanning 24 years. These are documented proposal-stage figures, not newly verified source-table counts or the final captain sample. Source: [August 7 proposal](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/1-CL_Dissertation_Proposal/MS Word/Dissertation_Proposal_8_07_24_edited.docx>), PDE/data-source and research-plan sections.

- [ ] When table access resumes, reconcile the proposal's wording “84 quarterly snapshot records over 24 years.” Establish the number of distinct snapshot dates, actual coverage and any gaps, total Soldier–quarter rows, and distinct individuals for the relevant source extract. Do not multiply the proposal's population counts by 84 to invent a row count. Confirm the evaluation count's scope and distinct-report basis if reporting it as a verified current total. This source-scale clarification does not stop the ongoing Army prose edit; retain historical attribution or an open placeholder meanwhile.

- [ ] Inventory source tables, row grain, person/evaluation keys, retained fields, joins, report-type restrictions, and source-provided versus investigator-built lookups. Reconcile recalled 4–6 OER tables and 8–10 PDE tables; distinguish millions of combined OER/NCOER records from retained officer reports.
- [ ] Recover distinct-report and join-duplication checks, rare supersession handling, and authoritative versus superseded SQL/notebook/helper versions. Document form-era codes and harmonization checks without assuming common labels establish historical measurement equivalence.
- [ ] Locate remaining access dates, institutional source/acknowledgment references, and applicable existing export/publication guidance where needed. Charles supplies historical access details that code cannot establish; the verified determination letters are not an open question.

### B2. Detailed career-history and exclusion audit

- [ ] Recover officer- versus row-level filters for occupations, component histories, appointment/DOR conflicts, unusual rank sequences, apparent shared identifiers, and breaks in service; distinguish legacy 501 rules from 502 and subsequent runs.
- [ ] Verify the recollections of approximately 150 gap cases among roughly 30,000 officers and no gaps shorter than nine months. Separate elapsed time between snapshots, missing coverage duration, and the programmed exclusion threshold; compare captain-only and full-history gap definitions.
- [ ] Locate manual-inspection records, their selection/counts, indicators supporting actual breaks, negative checks, and saved exclusion counts. Do not turn spot checks into a documented census or formal validation claim.

### B3. Historical organizational reconstruction

- [ ] Inventory 2015-backfill corrections, supporting Spain records/unit histories, notebook implementations, unreconciled fallback assignments, and conflicting/missing UICs. Reconcile original 2015–2021 acquisition with later file vintages.
- [ ] Document snapshot/OER assignment precedence separately for rated officers, raters, and senior raters. Quantify coverage by historical year and operational-selection definition if assignment comparisons are pursued.

### B4. Evaluation attachment and boundary cases

- [ ] Audit overlapping reports, shared start/end dates, absent snapshots, report-to-snapshot multiplicity, and reports spanning captain entry or promotion. Distinguish report-through date from signature/processing availability if recorded.
- [ ] Trace a real promotion-mid-OER case on Vantage: last retained snapshot/rank, effective promotion date, attached backward report and rated rank, latest completed forward report, peer anchor, performance contribution, final event, and figure inclusion. The prepared `army_prom_mid_oer_vignette.py` is a lead, not completed evidence; its schematic is not a real officer record.

### B5. Senior-rater pool validity and alternatives

- [ ] Investigate remaining oversized captain pools, rank-sentinel buckets, deduplication, and senior-rater moves across assignments. A shared senior-rater ID alone does not prove inappropriate mixing; the relevant windows must also satisfy the implemented overlap rule.
- [ ] Compare the conceptual evaluation pool with reconstruction under closing-date versus snapshot anchors, rank at those dates, and organizational/position information where supportable. Changing senior raters need not change the actual peer cohort.
- [ ] Recover evidence for reported small-pool sensitivity and the effect of minimum peers from 3 to 20; quantify tails and exclusions before claiming robustness. The later captain-pool audit reported median/p90/p99/max of 12/42/67/87, but that is not a validation of the November 16 figure.
- [ ] Document practitioner accounts and applicable historical guidance concerning promotion during company command, promotable status, and rating at the new rank. Quantify frequencies if data permit; practitioner explanations are not measured frequencies.

### B6. Accumulated exposure and alternative peer measures

- [ ] Verify cumulative weighting: evaluation-count increments, initial weight, quarters without a new report, missing values, and attribution of earlier evaluations to the first observed pool. Do not call evaluation-count weighting time weighting.
- [ ] Distinguish cumulative own-minus-cumulative-LOO from an average of snapshot differences. Keep B1 shared mean, B2 leave-one-out mean, B3 relative standing, and B4 roster pressure separate; the older own-minus-mean axis was not B2.
- [ ] For roster pressure, document threshold/sharpness choices, performance distribution and scaling, shared versus leave-one-out construction, and the exposure aggregation. Treat mechanism selection and cross-domain standardization as research decisions, not tasks already settled by the canonical B2 figure.

### B7. Robustness, historical comparisons, and fuller survival work

- [ ] Compare historical and corrected constructions on documented common samples; examine cohort follow-up, evaluation coverage, sparse tails, binning, pool thresholds, and performance bands without selecting for an expected curve.
- [ ] Recover prior sensitivity artifacts before asserting that curves were unaffected. Preserve meaningful changes in sample and estimand alongside any future rerun.
- [ ] Develop fuller survival/competing-risk diagnostics, exit classification, re-entry handling, uncertain outcomes, and timing sensitivity if pursued for the paper. Any such result actually retained in the dissertation first needs A9; its essential specification cannot be deferred merely by labeling it future-paper work.

## Settled context — do not reopen these as unanswered interview questions

- PDE and FMS Web are the two main source environments. Numerous relational collections/lookups within PDE supported the work. OER identities define reported rating relationships; hierarchy data support organizational classification.
- The source provided coded ratings, not the narrative text. The retained performance construct emphasizes overall senior-rater top-box history. The senior rater's own performance record was not a peer-performance input.
- Charles supplied and verified both USMA and Northeastern determination notices. Preserve their exact determinations; do not reinstate an unresolved-approval placeholder.
- Historical FMS reconstruction used the 2015 mapping backward, targeted corrections using Spain's material and other research, and the original mapping when no correction was established. Complete annual validation was not claimed.
- Component eligibility and success definitions were clarified by Charles on December 3; A2–A3 concern execution, not another request for his intended rule.
- The broader canonical sample, disabled calendar filter, year groups, plotting-stage counts, and common-sample naïve/B2 decision are recorded above. The missing promotion count and historical implementation evidence remain open.
- A downturn is not a condition for reporting a result. The same-performance comparison is required regardless of shape.

## Evidence and historical records

1. [Current Army Word draft — December 3 additions included](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/Ch3_army_section_DRAFT.docx>).
2. [Earlier running CODA questions and interview clarifications](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261109_Ch3_Questions_for_CODA_raw_to_dataframes.md>).
3. [CODA's earlier raw-to-dataframes response](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261109_CODA_Response_Ch3_raw_to_dataframes.md>). Its historical run and code observations must not automatically be assigned to November 16.
4. [Preserved future-paper questions](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/future_paper/20261120_Army_CODA_questions_preserved.md>) and [streamlining record with deferred questions](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/drafts/future_paper/20261120_Army_dissertation_streamlining_record.md>).
5. [Canonical figure specification](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/Ship_Shape/CANONICAL_HERO_LOCK.md>) and [retained Army B2 figure](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/figures/Army_B2_canonical_20261116_source.png>).
6. [Peer-pool construction discussion](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261119_Ch3_Army_SNR_peer_pools_current_and_planned.md>), [cumulative peer definitions](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md>), and [roster-pressure experiment handoff](</Users/charleslevine/Library/CloudStorage/Dropbox/1-Documents/00- Dissertation/0-Next_Chapter/Code_and_Data/New SQL and PY Code/Cursor Workspace PDE/5-Manuscript/03_Data_and_Empirics/notes/20261117_Ch3_NVECTOR_to_CODA_Army_roster_pressure_first_experiment.md>).

**Suggested first response from CODA:** answer A1 and identify which historical artifacts are available. Then answer A2–A6 from that same run, followed by the implementation assessment for A7–A8. Flag A9 only for results being retained. Keep Part B available without allowing its full audit to displace dissertation completion.
