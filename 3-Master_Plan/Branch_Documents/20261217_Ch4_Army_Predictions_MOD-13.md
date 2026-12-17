# Two Army predictions about scarcity of distinction

**17 December 2026 · Version 1 · Chapter 4, MOD-13**

**Status.** We wrote these predictions before running either new Army test or opening Army outcome files for this work. Earlier Army promotion plots helped motivate the question. This is a dated internal plan for two new tests on a previously studied population. Charles and Alex still have to decide whether the replication belongs in the dissertation or the future paper.

## What we predict

Imagine two active-component captains with the same number of completed captain evaluations and the same share of top ratings at the same point in their careers. One serves among captains whose prior records make more of them serious contenders. The other serves among less distinguished peers. Before either captain’s next evaluation closes, make two forecasts.

**R1 · Recognition.** Among captains who receive a qualifying next evaluation, the captain in the stronger peer environment will have a **lower probability of receiving the highest senior-rater assessment on that next report**, on average.

**A1 · Advancement.** Starting with the same information, the captain in the stronger peer environment will have a **lower probability of effective promotion to major in Component 1 within the follow-up period**, on average.

These are two separate directional predictions. Either can fail. For each, also ask a harder practical question. **Does using peer information actually improve the probabilities we assign to later officers?** Record direction and forecast accuracy separately. A fitted negative association alone cannot answer the forecasting question.

## Why the timing matters

A captain does work, a senior rater recognizes some of it in an assessment, and a promotion decision may later depend on that record. We observe assessments and promotion dates. Two captains with similar prior assessments have comparable records of **recognition**. Unobserved differences in work, opportunity, assignment and talent can remain.

For both primary tests, use the same information cutoff for a given officer. Imagine a captain with three completed reports, two of them top ratings. A fourth is in progress. His starting record is two of three. Whether the fourth is a top rating is the first question. Whether he pins on major is the second. Even if that fourth report ultimately raises his record to three of four, both original forecasts must still use two of three.

## Proposed operating rules before seeing outcomes

The predictions above are the commitments. The following dates, windows and analysis choices are **proposed defaults for an executable first test**. They do not describe an existing Vantage implementation. Verify feasibility using the data dictionary, coverage dates and outcome-masked counts. If a default is infeasible, record the change, reason and date in a new version before revealing outcomes. Retain this version.

| Decision | Proposed primary rule |
|---|---|
| Forecast date $t$ | One row per officer. Use the first quarterly snapshot on or after 24 months from effective captain date, before month 27. Two years allows a prior record to form while leaving career time to observe both events. |
| Eligibility at $t$ | Captain in Component 1 at the first and every observed captain snapshot through $t$, still a captain at $t$, with verified service coverage, at least one usable prior captain report and a verified peer group. Log gaps, conflicting grade dates and unresolved component codes. |
| Comparable histories | Use the number of distinct prior qualifying reports and their top-box share. Compare like histories at the same career point and within calendar cohorts. A zero share with reports is informative. No usable reports means unknown. |
| R1 window | First subsequent qualifying captain report with a closing date strictly after $t$ and no later than 18 months afterward. This allows one annual cycle plus six months for variation in report timing. |
| A1 window | From just after $t$ through its sixth anniversary. This follows a captain to roughly eight years in grade. It defines advancement by a deadline, with no claim about lifetime promotion. |

Use only records available by $t$ for inputs. A report must have closed and been available by then. If entry dates are unavailable, document what the closing date can establish and label any closing-date reconstruction retrospective. An evaluation that closes later cannot supply a predictor, a future senior rater’s identity or a future peer list. Guard against retrospectively filled fields, including promotion indicators. A component change after $t$ cannot erase an officer from the forecast population. This differs from any retrospective whole-career Component 1 screen used to describe the historical sample. Document the difference.

### Who is in the group?

1. Identify **other Component 1 captains** who verifiably share the focal captain’s senior rater and rating assignment at $t$. Confirm grade, active dates and the senior rater’s assignment. Use assignment and unit history to check the relationship. A shared unit alone cannot establish it. A shared identifier across two jobs can combine unrelated captains.
2. Check an ordinary group, an oversized group and a change of command. In the Brown–Davis example, a captain in Davis’s earlier division job should not enter the brigade group simply because Davis later signs both reports. A change of commander alone need not separate continuing peers. Quantify ambiguous membership across the file before applying a rule. If the records cannot establish membership as of $t$, report that limitation and propose a separately labeled proxy before proceeding. One forecast-date exposure is primary. A quarterly running average and a last-three-month comparison are separate exploratory ideas.
3. Build the roster from all contemporaneous eligible captains, including peers who never become forecast cases. Require at least three distinct other captains with usable prior records for the primary comparison. Report the numbers available, unscored and excluded. Use one contribution per person. Three peers is a comparability convention for this study.
4. For both focal officers and peers, count distinct completed, captain-rated Component 1 Officer Evaluation Reports (OERs) with a valid senior-rater identifier and interpretable overall assessment. Exclude lieutenant and major evaluations. Verify form-specific top-box mappings, dates, corrections and missing checks before analysis. A missing box cannot be coded as an unfavorable rating. Do not use the senior rater’s own performance history.

### What counts as an outcome?

- **R1.** Score one if the first qualifying next OER carries the highest senior-rater box and zero for another valid box. Use the earliest closing date without inspecting the box value. Resolve duplicate versions by documented administrative rules. Flag an unresolved order, missing assessment or an ambiguous first eligible report. Do not skip a missing target in search of a later answer. A captain who leaves, changes component or makes major before a qualifying report, or has no report within the window, may have no observable R1 outcome. Show those counts separately and compare report availability by starting pressure. R1 describes recognition conditional on an observable next report.
- **A1.** Score one for a verified effective date of rank to major in Component 1 within the window. A promotion list, promotable status or promotion solely in Components 2 or 3 does not qualify. With complete event coverage, retain an eligible officer who leaves without qualifying promotion as zero. Separate unknown follow-up from a known absence of promotion. Report exits and unknowns by starting pressure. Keep A1 eligibility independent of receiving a subsequent OER or its rating.

## How we will judge each prediction

**Set the calendar split without looking at success rates.** Use the last two complete calendar years of forecast dates with administrative coverage for the full six-year follow-up as the common test years. Fit on earlier forecast cohorts whose full follow-up closes before the first test date. Leave intervening cohorts out. Use the same split for R1 and A1. Document dates, prior descriptive exposure and the number of available cohorts before any fit. If there is insufficient chronological separation, report that and amend the design before testing. Do not describe a reused cohort as an independent replication.

**Measure pressure before selection.** Standardize each captain’s prior top-box share using the training population’s mean and standard deviation. Call that value $A_i$. Retain the report count so identical proportions based on different numbers of evaluations can be distinguished. For each member $h$, calculate a contender weight

$$
v_h=\frac{1}{1+\exp[-\gamma(A_h-\theta)]}.
$$

For comparability with basketball, fix the midpoint $\theta$ at the training 90th percentile and sharpness $\gamma=2$. Report ties at the threshold, especially a pileup at a perfect record. This choice tests one specification. It does not estimate the location of the transition.

- **M0** uses the captain’s own prior history.
- **M1**, the primary pressure comparison, adds the average contender weight of the eligible full group, including the captain.
- **M2**, the prespecified sensitivity check, averages the other captains’ weights only. This is leave-one-out (LOO). Keep the same eligible officers, dates and outcomes within each comparison. Report both definitions even if only one appears favorable. At fixed own history and group size, stronger peers increase both measures.

**Direction.** For R1 and A1 separately, compare stronger and weaker groups within the same forecast quarter and prior history. Use the top-box count and report count to define exact history strata. Estimate the signed association between the outcome and the full-group pressure measure, adjusting for group size. Estimate a linear probability model with a separate intercept for each stratum and a linear adjustment for group size. Use only strata with pressure variation. Report the slope in percentage points per 0.10 pressure units as a change of scale, and show the observed pressure range. Report overlap and the share of officers contributing. A negative slope is the predicted direction. A precise positive slope counts against the prediction. A wide interval spanning zero is inconclusive. This diagnostic allows either sign. The constrained model alone cannot reveal an opposite direction.

**Forecasts.** Fit separately for the two outcomes. Keep the same prior-record terms in all models, using $A_i$ and log report count. In SCORE, subtract $\lambda C_i$ from the common own-record specification, with $\lambda=0$ in M0 and a separately fitted $\lambda\geq0$ in M1 and M2. Keep the coefficient on $A_i$ at one. In SELECT, draw without replacement with remaining candidates’ probabilities proportional to $\exp(S_i/t_{\mathrm{sel}})$, where $S_i$ denotes the score and $t_{\mathrm{sel}}$ the selection temperature. Estimate a separate positive temperature for every fit. Apply the full-group safeguard $\lambda\gamma\leq4n_{\min}$ on the original pressure scale. Estimate nuisance coefficients from training only.

For a Chapter 4 fixed-capacity comparison, group candidates by forecast quarter across senior raters. Fit to the unordered set of successes conditional on each training quarter’s count. Forecast places from the training success fraction for that endpoint times the comparison population, rounded by quarter. For R1 the comparison is conditional on an observable report. Freeze predictors for everyone before determining whose report can be scored. Use no future boxes, actual test success totals or later peer assignments to set capacity. For A1 use all eligible officers with verifiable follow-up. These are modeled cohort totals. They do not assert an Army quota. **Fixing a separate number of winners inside every senior rater’s group would cancel a shared M1 penalty for all its members.** That design cannot answer the proposed question.

Compare each probability with the recorded zero or one. Average the squared errors to obtain the Brier score. Define the gain as M0 error minus M1 error on the **same officers**. Positive values favor pressure. Repeat with M2. Report counts, observed rates, average predictions, calibration, fitted penalties, temperatures, gains and uncertainty for each endpoint and each test year. Use all eligible later cases for the main comparison. The signed analysis can have a smaller overlap sample. Identify it explicitly.

**Uncertainty and decisions.** Use 6,000 paired resamples of senior-rater identifiers, carrying their officers and all periods together and holding trained predictions fixed. Preserve calendar strata when recomputing slopes. Report the number of clusters, concentration, and limitations from shared units, changing commanders and common cohorts. If effective support is too thin, describe the estimates without declaring a clear result. For the two directional tests, use two-sided 97.5% intervals each to protect the pair at the 5% level. Use the same convention for the two primary gains, reported as a separate family. Call a direction supported only if its interval is below zero. Call prediction improved only if the gain interval is above zero. M1 versus M0 is primary for each outcome. A positive penalty estimate, a favorable subgroup or a better training fit alone is insufficient. An exact tie at zero penalty is a statement about the fitted forecasts.

## What must happen before testing actual outcomes

1. **Audit the records with target outcomes masked.** Resolve date availability, grade, assignment, eligibility, report coverage, top-box definitions and follow-up. Retain an exclusion flow for each endpoint. Record the source version, split, capacity rule, fitting code, seeds and version of this plan. Check for zero variation, insufficient groups and quarters with no usable selection contrast. Report any unidentifiable quantity rather than substituting another outcome.
2. **Test recovery on the verified groups.** For each endpoint, use the planned cohorts, prior histories and plausible capacities based on training data alone. Before opening test outcomes, simulate M0 with zero penalty and M1 and M2 with a penalty of one. Use temperature 0.70 as a reference, then estimate it in each fit. Repeat 2,000 times per rule. As in the basketball recovery test, calibrate a cutoff on 3,999 separate M0 simulations per endpoint. Use the 3,800th ordered value of twice the larger log likelihood gain over M0. Above that cutoff, credit detection and report which pressure rule fit better. Record ties separately. Keep false alarms, missed penalties, confusion between rules and held-out gains separate. State which settings were recoverable. Basketball detection rates cannot substitute for this check.
3. **Evaluate R1 and A1 together under the recorded plan.** Train on earlier cohorts, freeze predictions, then score later outcomes. Do not tune A1 after seeing R1. Report both, including ties, adverse findings and missingness. If data access or coverage blocks a test, record it as untested.

## How we will read the results

| If the predicted pressure association appears in… | Interpretation to investigate |
|---|---|
| R1 and A1 | Earlier pressure is informative at both stages. The comparison alone cannot identify the pathway. |
| R1 alone | Distinction may be harder to earn on the next evaluation. Evidence of an additional promotion disadvantage remains limited. |
| A1 alone | Examine later selection, other evaluations and whether the next report captures the relevant recognition. |
| Neither | Report the limits of prediction, the recovery results and the range of effects consistent with the estimates. Do not infer that peers never matter. |

**A separate later question.** Does any apparent promotion disadvantage diminish once the new assessment enters the record? If pursued, set a second common forecast date 18 months after $t$, retain still-eligible captains with an observed report and compare promotion forecasts over the remaining original window on those same captains, with and without the new assessment. Keep the original pressure measure fixed. Report losses before the second date. This secondary analysis cannot establish causal mediation. The primary A1 forecast never uses the new assessment.

**Where this fits.** The [Chapter 4 explanation](Ch4-MODEL-01_fixed_rosters_and_selection.md#performance-recognition-and-advancement) gives the basketball motivation. The [original Vantage plan](Ch4-MODEL-01_fixed_rosters_and_selection.md#planned-army-replication-on-vantage) records the starting point. The [Army questions for CODA](../../5-Manuscript/03_Data_and_Empirics/notes/20261204_Ch3_CODA_Army_Open_Questions_Checklist.md) address historical implementation. The [Chapter 4 checklist](../../5-Manuscript/04_Model/notes/Chapter_4_Open_Work_Checklist.md) keeps MOD-13 open.
