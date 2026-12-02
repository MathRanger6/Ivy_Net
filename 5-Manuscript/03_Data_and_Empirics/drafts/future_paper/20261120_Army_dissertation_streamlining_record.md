# Army dissertation streamlining record — 20 November 2026

## Purpose
Charles and Alex prioritized finishing the dissertation chapter. The existing PAPER Word copy remains the detailed research record. The dissertation keeps the account of data assembly, linkage, cleaning, measurement, and descriptive comparisons, while detailed provenance questions and experimental implementation decisions are preserved here. Moving a question does not resolve it.

## Figure selection
Use the earlier canonical B2 image from `5-Manuscript/Ship_Shape/b13_Plots_Canonical.pptx`, slide 2, preserving the underlying embedded PNG unchanged. This is the 16,416-officer EW10 terminal-event display, not the subsequent captain-restricted run. The selected image itself shows an upper-tail decline, notwithstanding older prose calling it monotonic. Counts in its last two bins are 62 and 8; no confidence intervals are drawn. The own-performance (naïve) companion was not found in that canonical folder or the inspected Army slide sets; a clearly labeled insertion placeholder remains pending the correct existing export. No replacement plot was simulated or generated.

## Deferred investigations and manuscript scope
Preserve detailed component screening and event-component questions; evaluation eligibility and history-reset questions; temporal/rank alignment; promotion during an OER; oversized pools; historical hierarchy corrections; lookup table inventories; missing-report handling; cumulative weighting; roster-pressure alternatives; and reproducibility metadata. These remain unresolved unless separately verified. The dissertation does not claim an exclusively Regular Army sample, an implemented closing-date captain filter, a causal peer effect, a stable upper-tail turning point, or fully observed daily exposure. Its concise limitations retain the consequences relevant to interpreting the chosen display.

The current full running CODA log is copied alongside this record as `20261120_Army_CODA_questions_preserved.md`. The user-created `_PAPER.docx` is unchanged. A pre-edit Word backup is saved in `drafts/backups`.

## Text removed or generalized
The following preserves every affected original paragraph verbatim. Paragraph numbers refer to the pre-streamlining draft, not the revised document.

### Original paragraph 2 — replace

Working draft updated 20 November 2026 | Interview clarifications and reported pipeline audit incorporated; OPEN items require verification.

### Original paragraph 3 — replace

Section numbers are placeholders until the chapter is assembled.

### Original paragraph 6 — replace

For most officers, promotion from captain to major is the first strongly competitive advancement decision, making the accumulated evaluation record particularly consequential. Officers typically reach this transition after nine to ten years of service, including approximately six years as captains. During that interval, they undertake assignments, develop professionally, and receive recurring evaluations that document their performance and potential. The captain years therefore provide a sustained period over which to observe officers’ evaluated performance and peer environments before a consequential selection decision.

### Original paragraph 7 — delete

[OPEN: Cite the applicable career and promotion guidance for the historical study period. Confirm commissioning cohorts, observation dates, occupational coverage, and actual active-duty eligibility before specifying the final population.]

### Original paragraph 9 — delete

The setting supplies the features needed to study this relationship: identifiable individuals, repeated performance assessments, structured local groups, and selection for a limited number of advancement opportunities across a wider population. It also permits observation of changing assignments over a career, allowing the peer environment near the promotion decision to be distinguished from the environments encountered earlier.

### Original paragraph 10 — delete

[OPEN: Final sample counts, peer-pool construction, and the selection of headline measures remain subject to the current validation. Earlier saved figures retain their provenance but do not establish that the revised construction has been implemented.]

### Original paragraph 15 — delete

[OPEN: Add the PDE institutional reference, historical purpose, research-access pathway, access start date, and required acknowledgment wording. Verified determination notices: USMA, September 13, 2021, project 22-015; Northeastern University, December 21, 2021, IRB #21-12-15. A later, separate USMA dataset was not used in the dissertation.]

### Original paragraph 19 — replace

The personnel source contains quarterly snapshots of Army service from 1999 through 2025, with each row describing one Soldier at a particular observation date. A consistent de-identified person identifier links successive observations, allowing careers to be reconstructed within the period covered by the source. More than 100 fields describe rank, component, occupational specialty, unit assignment, and dates associated with commissioning and promotion. Although observations are quarterly, the effective date of rank identifies promotion timing to the day. The analytical observation windows fall within this broader source coverage.

### Original paragraph 20 — delete

[OPEN: Recover the exact retained snapshot dates, commissioning cohorts, captain entry dates, and study-end date for each reported analysis. Source coverage is not the analytical window.]

### Original paragraph 22 — replace

Officer evaluation reports describe assessments made over a period of service, complementing the personnel snapshots recorded at particular dates. PDE held a broader collection of more than six million officer and noncommissioned officer evaluations. Some tables contained information specific to one report type, while others combined both types. Constructing the officer evaluation file required identifying the relevant reports and joining their components using evaluation and officer identifiers. Supplied and author-constructed lookup tables translated administrative codes into consistent categories and supported matching across records.

### Original paragraph 23 — delete

[OPEN—CODA: Confirm the source collection count, retained OER count, report-type restrictions, table inventory, and join keys. The author recalls approximately four to six OER tables and eight to ten PDE tables overall; do not present these as verified counts. Check distinct evaluation IDs and duplicate rows produced by joins. Superseded reports were understood to be rare and replaced in the source, not routinely adjudicated in this analysis.]

### Original paragraph 26 — replace

FMS Web tables obtained for 2015–2021 supplied the organizational hierarchy used to identify operational divisions and comparable formations and their subordinate units. The processing pipeline traced parent–subordinate relationships, reconstructed membership by fiscal year, and linked unit identification codes to their deidentified PDE counterparts. For earlier observations, the 2015 hierarchy supplied an initial mapping. Historical checks drew on unit information provided by COL Everett Spain for The Battalion Commander Effect (Spain, Mukunda, and Bates 2021), including battalion identifiers and brigade and division affiliations. Targeted corrections also drew on the author’s institutional knowledge and research into unit histories, and many of these adjustments were incorporated into the pipeline. Where no correction was identified, the original 2015 mapping was retained. Historical gaps and possible misclassification therefore remain. The broader eligible captain population was retained separately from operational subsets, since officers could move between operational and other assignments during their captain years.

### Original paragraph 27 — delete

[OPEN: Inventory the historical corrections and their supporting records, and verify which were retained in each reported pipeline version. Spain’s divisional reference identifies units that did not move home base or transform during 1991–2005; it is not a complete annual hierarchy for 2001–2015. Confirm source-year coverage for each reported run, the number of earlier assignments retaining the 2015 mapping, and unresolved or unmatched affiliations. Specify which results use the broader eligible population, operational assignments at a particular date, promotion while operationally assigned, or continuous operational service. Verify conflicting assignment records and resulting exclusions.]

### Original paragraph 28 — replace

Linkage reconciled personnel observations at quarterly dates with evaluations covering periods of service. All available snapshots were retained within those periods because rank, assignment, and other characteristics could change before a report closed. The forward evaluation history used cumulative assessments from reports completed on or before the snapshot. A separate retrospective attachment identified the report whose rating period covered that snapshot, even when the report closed later. Own performance and the evaluation used to define peer membership could therefore derive from different reports on the same quarterly observation.

### Original paragraph 29 — delete

[OPEN—CODA: Verify the forward and retrospective assignment rules in each reported run, including overlapping reports, unobserved intervals, and reports spanning promotion to captain. Distinguish the timing of own performance, peer performance, and membership. Do not describe retrospectively assigned assessments or rating identities as information already available at an earlier snapshot.]

### Original paragraph 30 — delete

The senior rater named on a completed report need not have held that role throughout its entire rating period. A replacement brigade commander can assume the same senior-rating responsibilities while the company commanders remain in the same organizational positions. Conversely, the same senior-rater identifier can appear in reports from successive assignments involving different groups. Retrospective assignment of that identifier therefore reconstructs an evaluation-based relationship, not a fully observed history of contemporaneous supervision or organizational continuity.

### Original paragraph 31 — delete

[OPEN—CODA: Trace rating-official transitions in actual records. Under the reported closing-date overlap rule, officers from an earlier assignment enter a focal pool only if their recorded evaluation windows cover the focal report’s closing date; a shared senior-rater identifier alone does not establish such mixing. Determine whether this mechanism contributes to the remaining oversized pools. Verify qualification-period exceptions against applicable dated guidance.]

### Original paragraph 32 — replace

X.4 Cleaning and the final sample

### Original paragraph 33 — replace

Constructing the Army sample requires a reliable career history and enough observation time to distinguish advancement from an outcome that has not yet occurred. Cleaning therefore proceeds in two stages. The first addresses inconsistencies in the personnel histories; the second defines the officers, observation periods, and evaluation records used in the promotion comparisons. Keeping these stages separate distinguishes exclusions caused by unreliable records from restrictions imposed by the research question.

### Original paragraph 34 — replace

Sample preparation sought officers whose career histories supported a comparable captain-to-major progression. The source tables covered all Army components and career fields. Physicians, veterinarians, lawyers, and other specialties with distinct progression timelines were excluded from the intended comparison. The scope of a restriction depended on its purpose: prior service in an excluded specialty could matter across the available career history, whereas the intended active-duty restriction concerned the captain period. These choices define the career population of interest rather than treating alternative career systems as defective records.

### Original paragraph 36 — replace

Gaps in quarterly personnel snapshots prompted manual investigation of substantial samples of the affected officers. New appointment dates or changes in component usually accompanied the gaps in the careers examined, supporting their interpretation as interruptions or changes in service rather than isolated missing records. Officers with gaps were excluded from the comparison to focus on continuous career histories within the conventional captain-to-major progression. This restriction defines the career population to which the analysis applies; it does not imply that interrupted or changing careers are themselves erroneous records.

### Original paragraph 37 — delete

The scope of the gap screen changed across versions of the preparation. The earlier process checked continuity within the captain period. The current process checks for gaps between each officer’s first and last snapshots in the extract, across the retained career history. That broader screen can exclude an officer for an interruption outside the captain period.

### Original paragraph 39 — replace

Checks also addressed unusable identifiers, multiple appointment dates, and multiple dates of rank for captain. More than one date of rank can reflect a substantive change in career path. An officer entering the physician-assistant program, for example, can leave the conventional rank sequence, be recommissioned at a lower grade, and later reach captain with a new date of rank. Such histories complicate identification of a single captain-to-major progression. Exclusions were applied to analytical records or officer histories, not to the underlying administrative source.

### Original paragraph 40 — delete

[OPEN: Verify the author’s recollection that approximately 150 officers out of roughly 30,000 screened had snapshot gaps and were excluded, and that no gaps were shorter than nine months. Confirm the screening stage and denominator; these are not final sample counts. Specify whether nine months refers to the interval between observed snapshots or the duration of missing coverage, and do not treat this recollected minimum as the programmed exclusion threshold. Document the appointment-date and component fields examined, the number and selection of careers manually reviewed, and how those indicators supported the break-in-service classification. Confirm the implemented gap-detection rule and report exclusions under the captain-period and full-observed-history definitions.]

### Original paragraph 41 — delete

[OPEN—CODA: Recover the diagnostic and exclusion rules from the SQL scripts and notebooks 501, 502, and the current preparation. Distinguish record-level from officer-level removal; historical from retained rules; duplicate rows from apparent person-identifier collisions; and manual inspection from formal validation. Confirm the scope of occupational, appointment-date, and rank-sequence checks and report exclusion counts.]

### Original paragraph 42 — delete

The intended active-duty population must be distinguished from the component restrictions implemented in each preparation. In the intended design, prior National Guard service as a lieutenant did not by itself exclude an officer who subsequently served continuously on active duty as a captain. An earlier preparation instead excluded an officer if any captain snapshot had a non–Regular Army component code. This was stricter than continuous active-duty service and could remove Guard or Reserve officers serving on active-duty orders.

### Original paragraph 43 — delete

Code review of the current preparation found no equivalent final component restriction. Regular Army rows were used for appointment-based year-group construction and selected duplicate-date checks, rather than for a sample-wide exclusion. Other filters can remove mixed-component histories indirectly, but these effects do not establish a Regular Army-only or continuously active-duty population. The retained component histories and promotion events therefore require reconciliation with the intended comparison.

### Original paragraph 44 — replace

For binary promotion comparisons, commissioning year groups were selected in relation to the observation window to give the included cohorts sufficient time to reach the expected promotion or separation decision. Published Army career timelines informed these restrictions, with additional follow-up allowed for variation across year groups. This design sought to avoid classifying officers as non-promoted merely because their promotion opportunity had not yet occurred. It does not remove the need to inspect exceptional careers or verify the follow-up actually available.

### Original paragraph 45 — delete

[OPEN—CODA: Recover the actual cohort restrictions and observation end date. The author recalls allowing approximately nine years after promotion to captain; verify whether that was an individual minimum or an allowance implied by the cohort selection. Cite the historical timeline used. Quantify retained mixed-component careers and verify active-duty status rather than equating it with component alone.]

### Original paragraph 46 — delete

[OPEN: Preserve the implementation distinction identified in CODA’s review: legacy 501 THREEC excluded any officer with a non-R captain row; the current 502 → 520 → df_pipeline_11 path has no equivalent final component screen. In 502, R scopes appointment-based year-group construction and selected duplicate-date checks; the gap screen spans the full observed history. The separate 513 experiment’s Regular Army row filter is not part of this standard path. Executable code uses R for Regular Army; the overview’s A label is inconsistent. Verify these findings against the exact frozen configuration used for each reported figure, and record sample counts before and after the final decision.]

### Original paragraph 47 — replace

The evaluation file contained annual reports and shorter reports associated with changes of assignment or rater. Evaluations lacking a senior-rater identifier were removed from the evaluation dataframe and did not contribute to report counts or performance measures. The current code review reports no separate captain-rated-report restriction on the cumulative evaluation history; restricting analytical snapshots to the captain-to-major interval does not itself impose that restriction. Missing evaluation coverage remains distinct from an observed history containing no top-box assessments: the former leaves performance unmeasured, while the latter supplies a measured value of zero. Evaluation and peer-count eligibility thresholds require confirmation for the selected run.

### Original paragraph 48 — delete

[OPEN—CODA: Confirm the author’s recollection that reports with a senior-rater identifier but no overall senior-rater box check were not counted, and that officers with no qualifying evaluations remaining were excluded. Identify filters, order, and exclusion counts. The current code review reports cumulative counts over the supplied evaluation file without a captain-only reset; reconcile this with the earlier recollection that lieutenant evaluations were omitted. Confirm the minimum evaluation count and report weighting in the executed run. The author recalls a minimum of three peers and exploratory thresholds from three to twenty with little change in curves; verify those runs, whether the threshold excludes the focal officer, and the treatment of undersized pools.]

### Original paragraph 49 — replace

The descriptive promotion comparisons use one observation per officer so that repeated snapshots do not give longer-observed careers greater weight. Officers who left active duty without promotion remain negative outcomes in the binary comparison; they are not removed merely because they departed. This differs from the earlier survival analyses, in which departure ended follow-up and was treated as censoring. The final sample account will distinguish promoted officers, departures without promotion, and officers still observed without promotion at study end.

### Original paragraph 50 — delete

[OPEN—CODA: The current code review reports that HERO selects the row with the largest stop time for each officer. For promoters, Cell 10 retains snapshots from promotion to captain through the date of promotion to major, assigns event = 1 to the last retained interval, and ends that interval at the exact major date of rank. There is no additional step forcing the terminal row’s recorded rank to captain. Verify retained counts and the effects of missing measures, minimum-pool rules, evaluation eligibility, and invalid intervals on final inclusion. Later competing-risk specifications require separate documentation.]

### Original paragraph 51 — replace

[TK: Insert the final sample-flow counts, observation dates, evaluation-coverage summary, and numbers promoted, exited, and unresolved. Populate these from the selected standardized run; do not substitute historical figure counts for the final chapter sample.]

### Original paragraph 52 — delete

Earlier display specification pending validation

### Original paragraph 53 — delete

[PROVENANCE: This table retains the earlier display settings for comparison, not a validated final sample. The z-scored export was df_pipeline_10_5_cox_zscored.feather, or the Cell 11 export with z columns. The subsequent pool audit requires these results to be checked before reuse.]

### Original paragraph 54 — delete

[REFERENCE: Earlier figure lock: 5-Manuscript/Ship_Shape/CANONICAL_HERO_LOCK.md. Preserve that run separately from any corrected construction.]

### Original paragraph 55 — replace

X.5 The four concepts

### Original paragraph 57 — replace

Performance. Individual performance is summarized by a running top-box ratio: cumulative senior-rater top-box assessments divided by cumulative qualifying senior-rater assessments. Under the forward convention, only reports completed by the snapshot enter the totals. Each qualifying report contributes equally, without weighting by its duration or the identity of the senior rater. The ratio follows the officer across assignments and senior raters; it is not reset at each new unit. Each officer contributes their ratio equally to a pool mean, rather than receiving more weight because they have more reports. The senior rater’s own performance record is not used. The measure summarizes evaluated performance and potential, not an independently administered measure of ability.

### Original paragraph 58 — delete

[OPEN—CODA: Confirm equal report weighting and distinct-report counting in the executed pipeline. Current code review describes cumulative counts over all eligible reports supplied for the officer, with no captain-rated-report filter. Establish whether upstream preparation restricts that history, including lieutenant reports. Forward attachment uses the latest report closing on or before the snapshot; an unfinished report does not yet contribute its assessment. Retrospective timing variants must be labeled separately. An exploratory sum of top-box totals was abandoned and is not the retained ratio measure.]

### Original paragraph 60 — delete

[OPEN: Identify the evaluation-form versions, coverage dates, source codes, and standardized categories in the lookup table. Document the mapping and its implementation checks; a common coding vocabulary does not by itself establish comparability across historical rating systems.]

### Original paragraph 61 — replace

Group. The intended peer environment is the senior rater’s captain evaluation pool at the focal report’s closing date, with both the focal officer and included peers holding captain rank at that date. That environment is retrospectively assigned to the quarterly observations covered by the report. This produces a quarterly exposure record from evaluation-based groups; it does not independently reconstruct membership during each earlier quarter. The present implementation combines a closing-date membership anchor with snapshot-rank matching, so correspondence between the implemented and intended definitions remains under examination.

### Original paragraph 62 — delete

Promotion within an evaluation period makes the distinction consequential. A former brigade commander consulted during this study described promotion to major while still in company command as exceptionally uncommon in his experience. The author’s professional experience also indicates that officers often attend the major’s course as promotable captains, already selected but awaiting effective promotion, and that captains pinning on major in other assignments are commonly already serving in major-level positions. The commander reported that an officer promoted during the rating period is rated and enumerated alongside other majors. These accounts motivate checking rank at the completed assessment rather than assuming that a captain snapshot identifies a captain-rated report. Their reported frequencies are practitioner observations, not measured sample frequencies.

### Original paragraph 63 — delete

The current pipeline review describes three distinct timing rules. The focal report’s closing date anchors evaluation-window overlap for pool membership. Recorded snapshot rank supplies the same-rank restriction, while forward peer performance uses completed evaluation histories available through the relevant snapshot. A terminal captain observation can consequently carry a retrospective link to an evaluation that closes after promotion, even though that unfinished report does not yet contribute to the officer’s forward performance ratio. This possibility requires a record-level check before the reconstructed pool is treated as the intended closing-date captain comparison group.

### Original paragraph 64 — delete

[OPEN—CODA: Verify the executed settings active_at_eval_thru and same_snapshot_rank, identifying the snapshot used for both focal and peer ranks and performance. No separate captain-rated-OER exclusion is reported in this code path. Trace one officer promoted strictly within an evaluation period: last retained snapshot and rank; promotion date; backward-linked report dates and rated rank; latest completed report; membership anchor; final event and HERO inclusion. Determine whether the report closing after promotion affects retrospective peer exposure and which filters remove observations. The prepared Vantage diagnostic has not yet supplied a real example; its schematic dates and ranks are not evidence.]

### Original paragraph 65 — replace

The reported same-rank pool-size field on the evaluation was not used to construct peer groups. The source collection contained both digitally generated reports and records processed through optical character recognition, and the pool-size field was found unreliable. Membership was reconstructed through linked rating identities and evaluation timing. Comparison with usable reported counts remains an outstanding validation task.

### Original paragraph 66 — delete

[AUDIT—Provisional construction results reported by CODA: For captain-coded rows with a senior-rater identifier, same-snapshot-rank matching reduced the median pool size from approximately 22 to 12, the 90th percentile from approximately 61 to 42, the 99th percentile from approximately 95 to 67, and the group-table maximum from 271 to 87. Unusually large pools remain. A separate 263-person group carried rank code 000 and is not a captain-pool result. Agreement between the saved output and manual reconstruction confirms reproduction of the implemented rules, not construct validity. OPEN: Verify denominators, focal-officer inclusion, rank coding, date alignment, and the remaining upper tail. Recover the earlier small-pool sensitivity runs before presenting robustness claims.]

### Original paragraph 67 — replace

Peer context. The full-pool mean includes the focal officer’s running top-box ratio. The leave-one-out mean averages only the other members’ ratios, describing the evaluated performance surrounding that officer. Own performance minus the leave-one-out mean measures relative standing instead. Earlier Army figures used own performance minus the full-pool mean, which had initially been interpreted as a leave-one-out peer measure. That correction changes the scientific interpretation of the horizontal axis: relative standing and surrounding peer performance answer different questions.

### Original paragraph 68 — delete

Roster pressure is a fourth construct that summarizes the concentration of competitively relevant performance within a defined pool. It requires transforming officer-level performance relative to a threshold before aggregation; it is not another name for the pool mean or for own-minus-peer performance. Its Army implementation remains an extension pending validation of membership and specification of the transformation and self-inclusion rule.

### Original paragraph 69 — replace

A final-snapshot measure describes the peer context near the observed outcome. A cumulative measure instead summarizes successive contexts along the captain career. The current experimental implementation weights snapshot peer means by increases in the officer’s completed evaluation count. It therefore represents evaluation-weighted context, not an ordinary average of time spent in each environment. The scientific intent is to compare accumulated evaluation context with the terminal context while keeping the underlying officer-level performance measure distinct.

### Original paragraph 70 — delete

[OPEN—CODA: Cumulative peer measures were reported rebuilt in the same run as the same-rank correction. Rebuilding does not resolve their interpretation. Verify evaluation-count increments, quarters with no newly completed report, the initial count weight, missing peer values, and attribution of earlier evaluations to the first observed pool. Quarterly assignment of an environment is distinct from weighting exposure by time spent in it. Distinguish cumulative own-minus-cumulative-LOO from an average of snapshot differences. Final summary measure, cumulative weighting, and roster-pressure settings remain open.]

### Original paragraph 71 — replace

Advancement. Promotion to major is identified from a personnel snapshot recording major rank and its accompanying effective date of rank. This establishes actual promotion timing rather than selection by a promotion board. A captain listed as promotable has not yet experienced the measured event. Subsequent promotion in the Reserve or National Guard is outside the intended active-duty success definition.

### Original paragraph 72 — replace

The earlier survival analyses measured elapsed time from effective promotion to captain until promotion to major or censoring. In the currently reviewed pipeline, promoted officers retain quarterly observations on or after promotion to captain and on or before promotion to major. The event is assigned to the final retained interval, whose end is the exact major date of rank rather than the next quarterly observation. Departure from active duty and continued service without promotion at study end ended follow-up at the last available snapshot in the earlier censoring treatment. Retirement and release from active duty were not separately distinguished. Quarterly records supplied changing characteristics, including age, while dates of rank supplied finer event timing.

### Original paragraph 73 — delete

The binary ever-promoted analysis asks a different question: whether an officer reached major on active duty within the observation window. An officer who left without that promotion remains classified as not promoted, regardless of performance or reason for departure. Career-continuity restrictions sought to exclude interrupted histories involving departure and later re-entry. The cohort restrictions described above were intended to give the included officers sufficient opportunity to reach the promotion decision.

### Original paragraph 74 — delete

[OPEN—CODA: Verify event dates, active-duty departure, and follow-up coding separately for each analysis. Current code review found that major dates of rank could be assigned from a major row in any component; reconcile this with the intended active-duty event. Verify missing or conflicting dates, post-captain rank-sequence exclusions, re-entry, and whether the last-event field retains earlier promotion. Do not equate censoring with a negative binary outcome or assume a competing-risk run used the earlier censoring rule.]

### Original paragraph 76 — replace

The Army records connect evaluated performance, rating environments, and subsequent promotion, but those connections do not by themselves identify the causal influence of peers. Officers observed in different groups may also differ in prior performance, assignments, career opportunities, and other characteristics associated with advancement. Comparing officers within similar performance bands narrows one measured difference without making their career circumstances equivalent. An association between peer context and promotion therefore does not establish what would have happened to the same officer in a different group.

### Original paragraph 78 — replace

The evaluation pool is a proxy for competitive context, not a complete record of daily interaction. Officers in the same senior-rater pool may perform different jobs, and a report’s final senior rater may not have held that role throughout its period. Routine replacement of a commander can preserve an organizational peer group, while reassignment of a senior rater can connect that person’s identifier to different groups over time. Neither continuity nor change in the identifier alone establishes continuity or change in exposure. Moreover, the local evaluation group is distinct from the wider promotion population; it does not imply a fixed number of promotions within each pool.

### Original paragraph 79 — delete

[OPEN: Quantify remaining membership, timing, and coverage discrepancies after the audit. Separate the conceptual choice of an evaluation-based pool from the accuracy with which the available records reconstruct it.]

### Original paragraph 80 — delete

A final-snapshot peer measure cannot represent an officer’s full exposure history. Cumulative measures can address that limitation only to the extent that the sequence of pools is reconstructed correctly and the weighting corresponds to the intended experience. Evaluation-count weighting emphasizes occasions when reports are completed, while time weighting would answer a different question. Neither approach, by itself, identifies a causal peer effect.

### Original paragraph 81 — replace

Finally, advancement is observed only within the available records. Officers without a recorded promotion at study end include unresolved careers, while disappearance from the extract may not always indicate departure from the intended promotion population. Differences in follow-up, evaluation coverage, record continuity, and component histories can therefore affect the observed proportions. Until component eligibility and event coding are reconciled, the current sample cannot be described as an exclusively Regular Army promotion population. The findings apply to the selected officers and observation window and do not automatically describe eventual promotion or generalize across career fields.

### Original paragraph 82 — delete

[OPEN: Quantify unresolved outcomes, uncertain exits, and uneven evaluation coverage in the final sample. Identify which limitations remain after the standardized checks and which can be examined through sensitivity comparisons.]

### Original paragraph 83 — delete

[OPEN: Reconcile the earlier display’s last-event outcome with the intended ever-promoted measure and identify the appropriate observation date. Cross-domain comparisons must state each domain’s outcome and follow-up definition rather than imply identical advancement processes.]

### Original paragraph 84 — replace

X.7 Descriptive results pending validation

### Original paragraph 85 — replace

The descriptive section will first establish how recorded promotion varies with an officer’s own evaluated performance, then examine peer context and comparisons within fixed performance bands. Results belong after the source, sample, and measurement definitions. The present audit leaves the final figure selection and numerical description open.

### Original paragraph 86 — replace

[PRIOR FIGURE: The earlier cross-domain Army display is 5-Manuscript/Ship_Shape/b13_Plots_Canonical/Slide2.png, using a standardized LOO axis, ten equal-width bins, and one last-event row per officer. Retain its original run specification while validating the revised pools.]

### Original paragraph 87 — replace

[OPEN: Reproduce the earlier display and the corrected construction on a documented comparison sample. The prior draft reported approximately 16,416 officers and a rising B2 gradient; those are historical run claims to verify, not final results under the selected pool definition. Report bin counts, uncertainty, and exclusions before characterizing a downturn or its absence.]

### Original paragraph 88 — replace

The early inverted-U display on own-minus-pool performance cannot establish the same relationship as an outcome plot against the leave-one-out peer mean. Subsequent comparisons must preserve this distinction and disclose changes in membership, timing, and sample construction. The final narrative should reflect the validated results, including weak or absent downturns, rather than assume the original shape will reappear.

### Original paragraph 89 — replace

[OPEN: Archive the historical reproduction command and run metadata with the audit; use the appropriate verified configuration for new results.]

### Original paragraph 90 — replace

[PROVENANCE: Earlier plotting entry point: talent/re_entry/army_hero_slide_plot.py; earlier input: df_pipeline_10_5_cox_zscored.feather. Exact command and output fingerprints remain in the run record.]

### Original paragraph 91 — replace

[OPEN: Select the own-performance, peer-context, fixed-performance-band, and terminal-versus-cumulative comparisons after validating their definitions. Roster-pressure results require an implemented and documented measure.]

### Original paragraph 92 — delete

[OPEN: Decide the substantive role of survival analysis in the dissertation. Explain timing and censoring here as measurement choices; place detailed survival findings where they contribute to the argument. Do not assume that every historical survival specification or exploratory display belongs in this chapter.]

### Original paragraph 93 — delete

Open decisions for the Army section

### Original paragraph 94 — delete

1. Reconcile closing-date captain eligibility with implemented snapshot-rank matching. Validate remaining oversized pools and trace promotion during an OER through outcome, performance, peer exposure, and final inclusion before freezing a result.

### Original paragraph 95 — delete

2. Recover final sample-flow counts, evaluation and peer thresholds, follow-up windows, and exclusions from the selected run; distinguish recollection from verified settings.

### Original paragraph 96 — delete

3. Choose and label the peer summary and cumulative weighting separately from pool membership. Implement roster pressure only after those inputs are established.

### Original paragraph 97 — delete

4. Retain the historical relative-standing and LOO figures with their provenance. Final descriptive claims and placement of survival results remain open.

## Completion
The Word draft was streamlined through Microsoft Word under the existing author profile with tracked changes. The native Word proof is 13 pages, including the unchanged embedded canonical B2 graphic and a concise caption. A labelled naïve-figure insertion point remains because the own-performance image has not been located. Formatting was checked visually; source and methods explanations remain. The dissertation caption omits the later experiment comparison, which stays in this record.
