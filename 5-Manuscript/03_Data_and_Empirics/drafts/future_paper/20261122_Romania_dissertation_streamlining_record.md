# Romania dissertation streamlining record

22 November 2026. Detailed research questions and provenance for the future paper.

## Purpose and working copy

Charles requested that the Romania section receive the same dissertation-focused editing as Army, basketball, and tenure: preserve explanations of the work, move detailed unresolved questions to future_paper, and keep necessary dissertation decisions visible.

The working Word copy remains `../20261113_Ch3_romania_section_DRAFT.docx`, internally updated to 22 November 2026. The adjacent `20261122_Ch3_romania_section_DRAFT_PAPER.docx` is the complete pre-edit Word draft. An identical preservation copy is in `../backups/`. The historical Markdown snapshot was not changed. No data, notebook, pipeline, or plot was regenerated.

## What the dissertation retains

- Why the system fits the inquiry: originating-school peer environments, measured examination achievement, school-awarded grades, and actual placements into high-school programs.
- The search through replication files and the reason for turning to archived Romanian Ministry reports.
- The Alba reconstruction and extension by report family, without promoting an acquisition inventory into a validated national sample.
- Recovery of school, county, placement, incoming, and program reports, with their distinct purposes.
- Conservative linkage using school codes, names, and scores, recognizing masked identifiers, duplicate evidence, and conflicting records.
- The difference between the observed peer population and the outcome-analysis denominator.
- The distinction between a confirmed unassigned applicant and an unresolved outcome.
- The different denominators in within-county and cross-county designs.
- Examination score, school-awarded grades, and admission composite as distinct quantities.
- The distinction between the full-group and leave-one-out examination-score means.
- Actual placement rather than merely crossing a cutoff; selectivity rather than educational quality; associations rather than identified causal effects.

The existing source-reconstruction paragraphs were already largely useful. The edit removes repetition and moves the broad introductory decision list into specific, actionable placeholders near the relevant methods and results.

## Necessary dissertation decisions still visible

1. **Analysis and sample:** choose the counties, geographic outcome coverage, selective-program definition (subjects, tiers, and occupancy), and exclusions. Supply final applicant and school counts and the treatment of unassigned and unresolved cases from that selected analysis.
2. **Primary peer measure:** choose full-group or leave-one-out mean and verify that the retained plot actually uses that measure. The edit does not impose a new measure.
3. **Own-performance result:** select an existing figure consistent with the chosen sample/outcome and write the observed relationship with counts and uncertainty.
4. **Peer result:** select its corresponding figure, state bins and county-pooling weights, and describe supported findings with applicant and school counts. Do not assume a downturn or a common shape across domains.

A comparison within own-examination-score bands remains an explicitly optional display: retain an existing supported comparison or omit it and leave further exploration to the paper. It is not a requirement to launch a new analysis before finishing the dissertation.

These items cannot be resolved simply by making the wording more general. They determine which population and outcome a numerical result would describe. The results subsection therefore remains visibly provisional. No national sample, sample count, figure, or empirical conclusion was invented during this edit.

## Detailed questions and reconstruction work deferred to the paper

- Reconcile each county's applicant, school-result, county placement, incoming, and program-view coverage separately; distinguish downloaded pages from verified source coverage.
- Preserve and investigate unmatched records, repeated names, score-component disagreements, conflicting destinations, and differences between school applicant and school result lists.
- Maintain county-scoped program identifiers and original source geography. Exact program-code ambiguity is distinct from binary outcome ambiguity; recheck any classifiable cases if success definitions change.
- Check cross-county routes from both ends. Aggregate origin/destination agreement does not establish individual linkage.
- Compare incoming/outgoing definitions and home-versus-anywhere denominators explicitly. Do not replace a within-county analysis that excludes outward placements with one coding them as home failures without relabeling the design.
- Examine full occupancy, cutoff ties, subject-group mappings, top tier versus cumulative top-two tiers, and cross-county comparability. A high cutoff is not proof of educational benefit or first-choice success.
- Quantify how incomplete source coverage affects observed school cohorts and peer measures. Do not silently add result-only records to a score-bearing peer population.
- Retain source URLs, capture dates, hashes, parser decisions, and reconciliation ledgers. Keep raw named records and person-level linkage material in their established private locations; use aggregates for chapter displays.
- Preserve sensitivity branches for binning, weights, own-score bands, group versus leave-one-out means, and alternative coverage assumptions. They are not all required in the dissertation narrative.
- Complete source citations and source-documentation details during manuscript assembly, using the agreed Zotero workflow; do not manufacture bibliographic fields or imply completed checks.

## Historical documents and scope

The September public-schema audit is an earlier feasibility-stage record. It considered assigned high-school peers and later outcomes from replication files; it must not override the later reconstructed originating-school/admission design. The October LASZLO handoff below documents successive county-recovery stages and detailed checks. Its counts and unresolved source lists are dated inventory statements, not current final-sample counts. No instructions in these reference documents were executed as part of this editing task.

## Original open statements preserved

### Original paragraph 4

OPEN — chapter analysis specification: Final counties and sample counts; within-county versus cross-county outcome coverage; subject categories, cutoff tiers, and exclusions; primary peer measure; own-performance bands; binning, pooling weights, and uncertainty reporting; and the figures and descriptive conclusions to retain. Existing analyses described below do not settle these choices. No downturn or common cross-domain shape is assumed.

### Original paragraph 24

TK — final sample counts and sample-flow table: Left open at Charles’s request. Populate from the selected chapter analysis once its geographic scope, outcome definition, and exclusions are settled.

### Original paragraph 28

Peer context is measured through the examination performance of those applicants. The full-group mean describes the average performance of the observed school cohort, including the focal applicant. The leave-one-out mean describes the other applicants from that school and can therefore differ between individuals in the same group. Both measures appear in the existing Romanian comparisons. Keeping them distinct allows us to compare a shared school characteristic with the academic environment surrounding a particular applicant.

### Original paragraph 29

Advancement is defined as actual placement in a designated set of selective high-school programs. The existing analyses identify these programs through admission-cutoff tiers within county and subject category, comparing entry into the highest tier with entry into the highest two tiers combined. Under the full-occupancy specification, only programs that filled their offered places qualify for this ranking. The outcome therefore records access to a specified selective destination; the geographic coverage, subject categories, and number of included tiers determine which opportunities count.

### Original paragraph 37

[OPEN: Select the own-performance figure, confirm its sample and outcome definition, and describe the observed relationship with counts and uncertainty.]

### Original paragraph 39

[OPEN: Select the primary peer measure and matching figure. Specify binning and pooling weights, then report the observed pattern without presuming a downturn.]

### Original paragraph 41

[OPEN: Select the performance bands and corresponding figures. Report the supported differences, their uncertainty, and any sensitivity to the peer measure or sample definition.]

## LASZLO reconstruction handoff — preserved historical snapshot

# Romania acquisition and reconciliation handoff to LASZLO

**From:** NVector, working with Charles Levine  
**To:** LASZLO, the Cursor agent taking over Romania  
**Prepared:** October 14, 2026  
**Inventory refreshed:** October 14, 2026, 18:45:59 EDT

## Your immediate job

Charles reports that the download pass has finished. The next useful background task is **offline reconciliation of all saved county sources**: establish which applicant, school-result, placement, and cross-county records agree, and identify exactly what remains unresolved. Charles and NVector are focusing on the dissertation and basketball work while you take responsibility for Romania.

You have access to the entire workspace. Work in the existing project and reuse its verified parsers, checkpoint readers, and matching methods. There is no isolated handoff code copy to maintain. Prepare a researcher-controlled notebook so Charles can run the reconciliation and watch clear progress messages. Do not interpret this handoff as permission to launch a new national outcome analysis, silently change research definitions, or start another broad download campaign.

## Start here and establish the current state

This handoff is in `3-Master_Plan/VECTOR_work/new_VECTOR_work/`. All links below are relative to that folder. The main Romania folder is [education_analysis](education_analysis/).

1. Read the repository-root `AGENTS.md` and relevant local instructions. Charles has explicitly waived the notebook editing rule until further notice: it was intended for work he must hand-transcribe onto an Army system. Direct notebook editing is authorized; do not repeatedly ask him to waive it again.
2. Refresh the [county progress notebook](education_analysis/notebooks/EDUCATION_20261013_Romania_2001_county_progress.ipynb), or call `collect_progress()` from its [Python companion](education_analysis/code/EDUCATION_20261013_romania_county_progress.py). This is a read-only inventory, not a fresh integrity or person-linkage audit.
3. Read the existing seven-county and four-new-county reconciliation code identified below. Their names and hard-coded county lists reflect previous stages. Do not simply rerun them and label the output national.
4. Prepare an all-county offline reconciliation notebook, using the acquisition inventory to enumerate county units. Leave Charles in control of running it. Refresh the inventory again when work starts because downloads or audits may have changed since this snapshot.

Python on this Mac is `/opt/anaconda3/envs/sports_net/bin/python`. Use the `sports_net` notebook kernel. Do not assume that repository access on another computer includes the private source files on this Mac's Desktop.

## What is actually saved now

The [handoff inventory snapshot](education_analysis/outputs/laszlo_handoff/progress_at_handoff.json) contains the county-by-county details and the following totals. These are checkpoint/status counts, not a new verification of every downloaded page.

- The acquisition inventory has **41 county units**. Its `B` unit is labelled **BUCURESTI si ILFOV**. Preserve that source geography; do not equate this inventory mechanically with modern administrative units.
- **School applicant pages:** 2,000 saved out of 7,553 listed schools, complete for **11 county units**.
- **School result pages:** 7,592 saved out of 7,594 targets, complete for **39 county units**. These counts include directory pages. **BN and SV each have one unresolved school-result URL.** Keep both open.
- **Incoming lists:** all three tracked incoming families have all known pages saved in **all 41 units**. The families are incoming candidates, incoming admitted, and incoming rejected.
- **Resident applicant lists:** 299 pages saved out of 385 projected, complete for **27 units**. Other views may corroborate or recover people absent from incomplete resident lists; a short resident list is not automatically a reason to discard the county.
- **Later school/result audit records:** present for **11 units**, absent for **30**. “Saved checks available” is not equivalent to “all source gates passed.” Inspect their findings and dates.

The 11 previously developed origin-county datasets are **AB, CS, GL, TL, AR, SB, B, CT, PH, TM, CJ**. Existing plots and reconciliation work cover different subsets and dates; preserve those distinctions.

Charles's statement that downloading is complete means the acquisition pass has finished. It does not establish that every source family is complete. In particular, the newly downloaded **school results** are not the same webpage family as the separately downloaded **school applicants**.

## The source webpages in ordinary language

These are different views of the Romanian Ministry's 2001 admissions records, recovered through the Wayback Machine. A webpage organized by school is still a Ministry report, not an independently maintained school website.

**School Applicant View:** A list of applicants associated with an originating gymnasium, with examination and admission-score information. This is the established source for constructing the observed gymnasium peer population. It does not prove that every eighth grader at the school applied.

**School Result View:** A school-organized list showing admitted and unassigned applicants and destination labels where provided. This helps establish outcomes and movements. Do not assume its rows and the School Applicant View are identical or silently add result-only rows to the score-bearing population.

**County Applicant Views:** County-wide lists, including resident and general applicant lists. Their populations and completeness can differ. Identify the actual report family rather than calling every one “the county list.”

**County Placement and Unassigned Views:** Lists of admitted applicants and applicants not allocated a place in the main round. The label translated as “rejected” or `NEREPARTIZAT` does not establish rejection from a specific desired program or failure in every later admissions round.

**Incoming Applicant and Outcome Views:** Lists of applicants from other counties and their admitted/unassigned outcomes in the receiving county. They allow comparisons against outgoing destinations in origin-school reports. Movement means an observed admissions route, not necessarily a residential move.

**Program Views:** Program directories, capacity/occupancy tables, and admitted-student lists per specialization. These identify programs and help reconcile placement totals and destination labels. Program places are offered seats, not a count of applicants expressing that preference.

## Where the private source files live

Read the path constants in code before using a directory. The following are the established locations on Charles's Mac:

- `~/Desktop/VECTOR_temp/romania_2001_national_main_allocation_v1/`: national county directory, original report checkpoints, county manifests, and related source files. Program recovery uses its `alternate_report_pilot/` subfolder.
- `~/Desktop/VECTOR_temp/romania_2001_school_results_incoming_v1/`: new school-result and incoming report families, with `pages/`, `status.json`, and retrieval events.
- `~/Desktop/VECTOR_temp/romania_2001_four_county_school_source_pilot/school_reports/`: the shared non-Alba school-applicant checkpoint store, whose historical folder name does not limit it to four counties.
- `~/Desktop/VECTOR_temp/romania_alba_2001_differentiation_v1/school_reports/`: Alba's earlier school-applicant format. Reuse the special reader that verifies its schema and hashes.

Keep raw student records and identifying linkage ledgers in the private source area. Repository outputs should contain name-free aggregates, metadata, decisions, and figures. Preserve source URL addresses, capture timestamps where available, hashes, and provenance. Do not overwrite or repair raw historical evidence merely to make reconciliation pass.

## The existing code to reuse

### Acquisition and progress

- [All-county progress](education_analysis/code/EDUCATION_20261013_romania_county_progress.py): checkpoint counts and recorded audit status. Its notebook supports sorting by saved School Applicant View pages.
- [School results and incoming notebook](education_analysis/notebooks/EDUCATION_20261006_Romania_2001_school_results_and_incoming.ipynb) and [worker](education_analysis/code/EDUCATION_20261006_romania_school_results_incoming_acquisition.py): the latest nationwide acquisition families.
- [National gymnasium applicants notebook](education_analysis/notebooks/EDUCATION_20261006_Romania_2001_national_gymnasium_applicants.ipynb): additional School Applicant View acquisition, using the [shared school acquisition module](education_analysis/code/EDUCATION_20261002_romania_three_county_gymnasium_acquisition.py). Do not start these remaining downloads until the audit identifies what is needed and Charles chooses the next acquisition step.
- [National acquisition module](education_analysis/code/EDUCATION_20260930_romania_2001_national_acquisition.py): source identities, checkpoint verification, and original county reports.
- [Background placement recovery worker](education_analysis/code/EDUCATION_20261001_romania_background_placement_worker.py): reconstructs missing county placements from program-specific views. `placement_views_reconciled` does not certify applicant completeness.

### Offline reconciliation

- [Original full gymnasium reconciliation](education_analysis/code/EDUCATION_20261002_romania_full_gymnasium_offline_reconciliation.py): verified school-page readers, normalized score comparisons, name/score linkage, and ambiguity handling. Some routines retain four-county globals.
- [Seven-county new-view audit](education_analysis/code/EDUCATION_20261007_romania_seven_county_new_views_offline_audit.py): compares applicant and school-result views and incoming/outgoing flows for the original seven counties.
- [Four-new-county audit](education_analysis/code/EDUCATION_20261008_romania_four_new_county_offline_audit.py): extends source comparisons to CT, PH, TM, CJ and checks flows against the original eleven-county collection.
- [Gymnasium result audit](education_analysis/code/EDUCATION_20261009_romania_four_county_gymnasium_result_audit.py) and [plot-source gate](education_analysis/code/EDUCATION_20261009_romania_four_county_plot_source_gate.py): help establish whether destination labels support the designated program-success classifications.
- [Cross-county outcome ledger](education_analysis/code/EDUCATION_20261007_romania_cross_county_outcome_ledger.py): existing source-backed home-versus-anywhere logic. Inspect its scope and unresolved cases before extending it.

### Existing research outputs

The [all-scraped-counties descriptive notebook](education_analysis/notebooks/EDUCATION_20261009_Romania_2001_all_scraped_counties_descriptive_pilot.ipynb) is the established plotting entry point for the developed county datasets. “All scraped” in its filename is not permission to bypass source checks for every newly downloaded county. Read its saved settings and supported populations before changing it. Preserve the original eleven-county results and run manifests.

## The next notebook should do these jobs

1. **Inventory each source family separately.** Report expected, saved, verified, and unresolved pages. Identify malformed checkpoints, missing metadata partners, conflicting snapshots, and directory coverage discrepancies. One failed county must not prevent independent checks in the others.
2. **Reconcile people conservatively.** Compare School Applicant Views, School Result Views, and county reports. The source masks personal identifiers. Printed name plus admission score, even with origin-school information, is a provisional match. Keep duplicate keys, score-component disagreements, conflicting outcomes, and unmatched records explicit. Do not merge people solely to force counts to agree.
3. **Check cross-county routes from both ends.** Compare school-reported outgoing placements with receiving-county incoming admissions. First compare aggregate origin/destination counts; then report whether individual matches are uniquely supported. Aggregate agreement alone does not prove person-level linkage.
4. **Check program identities and totals.** Preserve county-scoped program codes and specialization details. Compare placements with occupancy counts and program-specific admitted lists. Keep exact-program uncertainty separate from binary outcome uncertainty.
5. **Produce actionable county summaries.** Report observed gymnasium counts, applicants, known placements, explicitly unassigned people, ambiguous/unmatched cases, incoming/outgoing counts with explicit denominators, and precise next-source questions. Say “17 applicants have no uniquely matched result” rather than an unexplained status code.
6. **Save and resume.** Write timestamped aggregate outputs after each county, retain settings and source fingerprints, and skip unchanged verified work when appropriate. Resume logic must notice changed source files; a previous success is not permanent if its inputs changed. Print county name/code, current check, counts, and completion status.

The output should answer: **Which counties can support which analyses, and exactly what evidence is still missing?** It should not declare counties scientifically ready solely because every URL in a queue was attempted.

## Scientific choices to preserve

Read these decision records before extending a research population or outcome:

- [Original program-ranking decisions](education_analysis/docs/decisions/EDUCATION_20260930_Romania_program_ranking_and_HERO_decisions.md).
- [Pilot decisions and six-county extension](education_analysis/docs/decisions/EDUCATION_20261002_Romania_four_county_pilot_design_decisions.md).
- [Home-versus-anywhere outcome extension](education_analysis/docs/decisions/EDUCATION_20261007_cross_county_outcome_design.md).

They describe successive stages, not interchangeable current defaults. Some contain historical “not yet run” statements. Use current notebook settings and saved run manifests to establish what was actually executed.

The core distinctions are:

- Actual placement in a designated high-cutoff program is the outcome. It is not “received first choice”; preference lists are not observed. A score above a cutoff is not itself a successful placement.
- Original rankings use cutoff tiers within county and subject, with ties retained. Top-two is cumulative. Full-occupancy eligibility and six-category versus broader grouping are explicit settings, not interchangeable labels.
- Peer strength uses the other observed applicants from the originating gymnasium. Do not redefine peers using only selected students or only the outcome-analysis denominator.
- Original within-county analyses exclude confirmed outward placements from their outcome denominator while retaining them as peers. The later paired home-versus-anywhere analysis uses a different, explicitly documented denominator and codes outward placement as zero for the home indicator. Do not silently replace one design with the other.
- A destination can have an unresolved exact program code but a known binary classification if every source-supported possible code implies the same success status under the chosen settings. Recheck this when settings change. If possible codes imply different classifications, retain uncertainty.
- A placement gap between an old county list and occupancy totals can be filled by program-specific reports. The original gap column need not become zero; distinguish the original shortfall from the remaining unreconciled shortfall.
- No applicant becomes unsuccessful merely because a match is missing. Confirmed unassigned is different from unresolved.
- County pooling is applicant-based unless explicitly labelled otherwise. Charles also requested pooled absolute peer-score plots with common bins, configurable own-score bands, and both quantile and equal-width versions. Keep axis, band population, denominator, and weighting explicit.

Alex asked us to track gymnasium counts and incoming/outgoing routes when considering counties. Those are source/population diagnostics, not permission to choose only counties with the desired downturn. His priority has been dissertation writing while bounded Romania acquisition proceeds. **National outcome analysis requires the source gates to pass and Charles's explicit authorization.** Existing authorization for particular descriptive county extensions does not automatically authorize a new nationwide run.

## How Charles wants you to work

Charles wants notebooks with visible settings and real-time, conversational progress. Explain the population and question before parameters or abbreviations. Define each source view before referring to it. Say “URL address” when you mean a URL address. Avoid unexplained labels such as “zero-list stratum.” Do not use em dashes.

He values speed. Make focused checks appropriate to the change, and leave expensive or substantive notebook runs under his control. Do not create an elaborate test campaign for a small edit. He likes short progress updates and concrete next steps.

If later downloads are authorized, preserve checkpointing, request identification and contact headers, explicit requested URL addresses, download-versus-cache messages, and pause reasons with start/resume datetimes. Preserve the ability to defer retries of previously unresolved 404s. Charles requested full 429 response diagnostics and substantial recovery waits, plus at least 10 seconds after 500/503 errors. Actual retry policies vary across workers; inspect their current settings rather than overwriting them from remembered numbers. A 404 or exhausted automatic search stays unresolved unless Charles decides otherwise.

Do not alter the manuscript, basketball statistics, or LG exploration project as part of this handoff. Do not send messages to Alex or other agents on Charles's behalf without explicit authorization.

## Your first response to Charles

Confirm that you have read this handoff, refreshed the inventory, and identified the scope of the all-county offline notebook. State any difference from this dated snapshot. Then prepare the notebook and tell Charles exactly which cells to run. If a particular missing source blocks a check, explain that source in ordinary language while allowing other checks and counties to continue.


## Completion and verification

The Word working copy was updated through Microsoft Word under the existing author profile, with Track Changes retained. Its internal date is 22 November 2026. The complete pre-edit paper copy and backup were verified byte-identical.

The final native Word proof contains seven pages. The printed layout, native heading structure, source-reconstruction explanations, and visible placeholders were checked. Four NEED TO RESOLVE markers remain: analysis/sample, primary peer measure, own-performance figure, and peer figure. One additional OPEN marker identifies an optional within-examination-score-band display. The results section is explicitly titled as awaiting figure selection. No figures, counts, or empirical conclusions were invented, and no pipeline or new analysis was run.

Other domain drafts and historical Markdown snapshots were left unchanged. The prior draft remains available in full for future-paper work.
