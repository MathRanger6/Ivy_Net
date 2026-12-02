# CODA handoff: first Army roster-pressure experiment

**From:** NVECTOR, at Charles’s request  
**To:** CODA  
**Date:** 17 November 2026  
**Status:** Specification for an exploratory implementation; no new Army analysis has been run for this handoff.

## Purpose and scope

Charles wants to examine whether the concentration of competitively relevant officers in a peer group helps describe promotion outcomes. Start simply: inspect individual performance, A_i, in the eligible population and among officers promoted, use those distributions to propose a small number of trial thresholds, and calculate the fraction of group members above each threshold. Compare shared and leave-one-out roster pressure on the same sample.

This is an empirical exploration, not a fitted selection model or a search for a guaranteed downturn. Preserve weak, flat, and contrary results. Do not change the existing score, selection procedure, outcome coding, or production peer measures. Sigmoid smoothing, gamma, lambda, and model fitting are later work.

The 10–12 November peer-axis notes deferred B4 roster pressure. Charles now requests this first B4 experiment. This changes that sequencing instruction for this experiment; it does not establish that the B1–B3 comparisons have been completed or that any axis is the final dissertation standard.

## Read these definitions before coding

1. Read [Peer context axes across domains](../../../3-Master_Plan/re_entry/PEER_INFLUENCE_AXES_MISMATCH.md), especially **B4 — Roster pressure based on competitive relevance**, **What roster pressure does and does not measure**, and **Keep pool membership separate from the axis choice**. These provide the explicit construct, shared/LOO distinction, and timing qualifications.
2. Consult the roster-pressure and competitive-relevance passages in the [current model chapter](../../04_Model/drafts/Model_Chapter_Shared_Working_Draft.docx) for their scientific motivation. Search those terms rather than relying on section numbers that may change.
3. Inspect `add_roster_pressure` in the [existing basketball implementation](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/roster_pressure_comparison/roster_pressure_analysis.py). It computes individual sigmoid relevance and then `rp_shared` and `rp_loo`. Use it to understand the aggregation; do not copy basketball membership, performance scale, filters, or thresholds into the Army analysis.

The established smooth construct is v_h = 1 / (1 + exp[-gamma(A_h - theta)]), averaged across the full group or across the other members. Section 3 below specifies the deliberately simpler binary experiment requested now. Roster pressure is neither a peer-performance mean nor own performance minus that mean.

## Implementation and upload arrangement — Charles’s explicit direction

Build the calculation and plotting in a **separate uploadable script/module**, called by a short cell in `520_pipeline_cox_working.ipynb`. A separate callable notebook is acceptable if the existing Vantage workflow requires it, but an importable Python module is preferred. Keep the substantive implementation out of 520; its cell should supply the existing dataframes, configuration, and output location and invoke the module. Keep settings for theta, bands, columns, and membership visible and documented.

**Charles will upload the files we create. Do not ask him to mirror or retype the implementation by hand on Vantage.** Supply the module, the prepared 520 caller cell/notebook change, required dependencies, and a short upload/run checklist as one coherent package. Identify the exact upstream 520 stage and inputs after inspecting the current pipeline; do not invent a cell number or assume the focal dataframe contains the full peer roster.

Check the calculation locally using synthetic examples where Army data are unavailable. Distinguish those checks from a successful Vantage run. Troubleshoot environment-specific issues after Charles uploads and runs the package; incorporate any resulting fixes back into the maintained source so the uploaded and local versions remain traceable. Follow repository notebook-editing requirements when preparing the caller.

## 1. Establish the run and the units before calculating pressure

Use one identified version of the Army pipeline and record its configuration, filters, input versions, and run identifier. Charles is recovering the SQL scripts called by the pipeline so that filtering and joins can be traced. Identify any dependencies still unavailable rather than reconstructing them from memory.

Write down these choices in the run record:

- The actual column supplying A_i, its formula, units, observation date, assessment count, and any standardization. Confirm whether it is the cumulative senior-rater top-box proportion in this run. Do not substitute the own-minus-peer difference or the congestion-adjusted score S_i.
- The focal officers and observation rule: one declared observation per officer, or explicitly defined officer-time records. Repeated records must not silently give long careers greater weight in a population distribution.
- The peer membership and time rule. Verify the current implementation rather than assuming a senior-rater identifier alone defines a common group. Distinguish a common roster at a specified time from overlapping focal-specific evaluation windows.
- The performance information available at the declared observation time. Do not inadvertently use assessments recorded after the promotion outcome when describing a prospective relationship. If reproducing a retrospective historical specification, label it and flag the timing limitation.
- The promotion outcome, follow-up window, censoring and competing-event treatment. “Not observed promoted” is not automatically a resolved failure to promote.

Keep the eligible peer reference roster separate from the focal plotting sample. Calculate pressure from the full declared reference roster before restricting focal officers to an own-performance band or selecting their final plotting record. Audit multiple evaluation rows so an officer is not counted repeatedly within the same roster merely because the report joins produced several rows.

**Component issue already open:** CODA’s review found no global Regular Army-only screen in the current 502→520 path. Regular Army rows are used for some year-group and duplicate-date checks, which is not the same as restricting the final sample. Preserve and document the implemented sample for this comparison; do not silently add a new component filter or label the sample Regular Army-only without verifying it.

## 2. Inspect A_i and propose trial theta values

Show the eligible-population and promoted-officer A_i distributions on the same performance scale, using common histogram edges and an empirical cumulative distribution if helpful. Use normalized distributions to compare shape, and report the underlying officer counts. The promoted subset must come from the same declared population and observation rule.

Also retain the own-performance versus observed promotion display. A distribution of A_i among promoted officers describes P(A_i | promoted); it is not itself P(promoted | A_i). Keep those two displays and interpretations distinct.

Use the distributional overlap, separation, and observed support to propose a small, named set of trial thresholds—ideally three initially. Explain the reason for each numerical value. Record whether it is a raw-scale cut or a quantile, and identify the reference population and quantile calculation. Inspect the distributions first; this handoff does not prescribe numerical theta values.

Choose and record the first threshold set before inspecting the roster-pressure outcome curves. Using promotion outcomes to inform these choices is exploratory, not independent validation or an estimate of the uniquely correct theta. Later revisions must be dated and justified, with previous results retained.

For every threshold report the eligible count, valid-A_i count, and numbers below, equal to, and above theta, plus the actual fraction above. Report these separately for the promoted subset where disclosure rules permit. Top-box proportions can be discrete and tied; a nominal quantile need not yield the nominal percentage above it. Assessment coverage also matters: a proportion based on one report is less informative than one based on many reports. Retain the existing coverage rule and describe it rather than changing it to obtain a preferred pattern.

The observed promotion fraction may be useful context. It is not automatically an annual capacity K/N, and theta is not automatically the corresponding performance quantile. Do not equate the local evaluation group with the complete promotion competition pool.

## 3. Define the first experiment: binary competitive relevance

For each member h with valid measured performance, define

$$
b_h(\theta)=\mathbf{1}\{A_h>\theta\}.
$$

The initial convention is strictly **above** theta. Equality contributes zero; missing performance is not zero. Declare this convention in code and captions. If a different equality rule is later examined, label it as a separate sensitivity comparison.

This is a hard-threshold version of competitive relevance, not a promotion probability. It approximates the sharp-transition idea behind the sigmoid, but is not identical at ties: the sigmoid assigns one-half at A_h = theta even as gamma grows. Do not describe this binary run as a finite-gamma sigmoid fit. Mark gamma as “not used—binary threshold.”

For a fixed roster G_j containing n_j valid, distinct members, including focal officer i:

### Shared roster pressure: includes self

$$
C_{\mathrm{RP,shared},j}(\theta)
=\frac{1}{n_j}\sum_{h\in G_j}b_h(\theta).
$$

Apply this value to officer i through their group membership. Every member of the same actual roster at the same time receives the same shared value. It measures the proportion of that roster above theta, including i.

### Leave-one-out roster pressure: excludes self

$$
C_{\mathrm{RP,LOO},i}(\theta)
=\frac{\sum_{h\in G_j}b_h(\theta)-b_i(\theta)}{n_j-1},
\qquad n_j>1.
$$

It measures the proportion of the other members above theta. It can differ between officers in the same group. For n_j = 1, the leave-one-out value is undefined, not zero.

These are explanatory labels for this handoff, not instructions to rename the manuscript notation. Suggested new column names are `rp_binary_shared` and `rp_binary_loo`, accompanied by theta and the numerator and denominator for each calculation. Retain above-threshold counts as diagnostics; a count of contenders and a proportion of contenders are different measures.

If reference sets are focal-specific, label the first measure “self-inclusive roster pressure at the focal anchor.” Do not claim it is shared across an entire senior-rater group. The formulas require a roster containing the focal officer with a valid A_i; otherwise flag the construction and missingness explicitly.

## 4. Keep the other axes distinct

- **B1: T_j** — full-group mean performance, including self.
- **B2: C_LOO,i** — mean performance of the other members.
- **B3: A_i minus the LOO peer mean** — relative performance, the axis behind the reviewed historical Army HERO.
- **B4-shared / B4-LOO** — average competitive relevance, here using the binary threshold, with self included or excluded respectively.

Roster pressure transforms each member’s A_h first and then averages. Thresholding T_j is a different calculation. Stored peer means alone cannot recover how many members exceed theta; obtain individual peer performances and memberships or sufficient threshold-specific aggregates. A new B4 plot is not a relabeled replication of the historical B3 result.

## 5. First comparison plots

**Formatting requirement:** Match the latest Army plots Charles and CODA have just created. Reuse their plotting helpers and visual conventions: fonts and sizes, colors, figure dimensions, bar/line treatment, interval appearance, count annotations, titles, legends, footer placement, and export resolution. This is an extension of that figure family, not a new visual design. Preserve readable scales appropriate to the quantity and align scales across directly compared panels.

Start by inspecting [army_hero_slide_plot.py](../../../talent/re_entry/army_hero_slide_plot.py), [army_basic_plots.py](../../../talent/re_entry/army_basic_plots.py), [hero_plot_style.py](../../../sports/scripts/hero_plot_style.py), and the [mosaic builder](../../../sports/scripts/build_data_story_mosaic.py). The Army HERO script imports the shared style helper. Confirm which versions and representative output files produced the latest approved plots, and record those references in the walkthrough; the filenames alone do not establish which run is latest. Adapt the distribution display to that same style. Fit the new theta/self-inclusion annotations into the existing caption and footer arrangement without crowding the data.

For each declared theta, show promotion outcomes against shared and LOO roster pressure side by side. Use the same focal officers with valid values for both measures, the same outcome definition, and common pressure-bin edges. Report how many officers were excluded from that paired comparison and why. Start with one documented binning scheme; do not force equal-count bins through a heavily tied pressure distribution.

Keep the pressure axis on 0–1 and use a common outcome scale across directly compared panels. Show bin counts, promoted counts, the outcome estimate and its uncertainty, and visibly flag sparse bins. Plotting labels must state the performance measure, theta and its reference population, strict inequality rule, self-inclusion, peer/time definition, cohort, and outcome horizon. Provide the overall actual fraction above theta and a companion count report for each focal band.

Include an all-eligible display and overlays for a small set of declared own-performance bands. The bands and theta are separate settings: moving theta must not silently move the focal bands. Do not import basketball’s top-7%, top-3%, or standard-deviation bands as Army defaults. Record the band edges and counts, and call them exploratory performance bands until their interpretation is justified. A band approximates holding A_i fixed; it does not do so exactly.

Match uncertainty to the outcome estimator and sampling structure. Do not treat repeated officer observations as independent trials. If using crude observed proportions, label their follow-up limitations. If using cumulative incidence, retain the competing-risk estimator and common time horizon and label it explicitly. Do not quietly replace one outcome with the other or treat censoring as nonpromotion.

## 6. Checks and deliverables

Before interpreting plots, check unique roster membership, nonmissing denominators, pressure bounds, singleton handling, and the identity

$$
(n_j-1)C_{\mathrm{RP,LOO},i}
=n_jC_{\mathrm{RP,shared},j}-b_i.
$$

Hand-check several small rosters, including an officer at theta, a singleton, and missing A_i. With a fixed roster and denominator, pressure must not increase when theta increases. Compare shared and LOO on the identical peer construction; do not confound self-exclusion with a membership or timing change.

Deliver one clearly named experiment folder containing the configuration, reproducible implementation, distribution figures, threshold counts, paired pressure figures and their aggregate bin data, and a short running Markdown walkthrough with embedded plots. Follow repository notebook-editing rules for any implementation; this handoff does not waive them. Keep protected officer-level records within their approved environment and export only permitted products.

The walkthrough should say: what we wanted to learn; what sample and definitions we used; why we chose each threshold; what each comparison showed; what changed from the preceding run; and what remains unresolved. Keep a recognizable baseline and label subsequent runs by their actual changes. Do not overwrite historical measures or replace earlier figures without preserving their explanation.

**First checkpoint for Charles:** show the A_i distributions, coverage/count summary, and proposed trial thresholds with their rationale. Then implement the agreed initial set and present all its shared/LOO results. Model fitting and claims of a universal cross-domain congestion measure remain open.

## Background to consult

- [Peer context axes across domains](../../../3-Master_Plan/re_entry/PEER_INFLUENCE_AXES_MISMATCH.md): definitions, historical Army B3 provenance, and time-specific membership caveats. The present request advances the limited B4 experiment beyond that memo’s earlier deferral.
- [Peer context preparation](../../../3-Master_Plan/re_entry/Peer_Context_prep_for_battle.md): related cross-domain preparation; verify implementation against the current run.
- [Environment, scoring, and selection remain separate](../../../3-Master_Plan/BINDING_Selection_is_its_own_step.md): an empirical HERO curve is not the generative score or selection equation.
- [Army section draft](../drafts/20261115_Ch3_army_section_DRAFT.docx): current methods account and unresolved sample, linkage, and component questions.

This handoff requests a defined exploratory comparison. It does not settle the performance scale, historical component discrepancy, peer timing, trial theta values, or final outcome estimator by implication.

**17 November clarification:** Charles specified explicit definition sources, a separate uploadable implementation called from 520 without manual code mirroring, and formatting consistent with the latest Army plot family. These requirements are now included above; no code or notebook was changed by this handoff revision.
