# How to investigate a question without losing the writing

[Start](00_START_HERE.md) · [Evidence map and plots](01_Research_and_Dissertation_Master_Index.md#reproduce-the-evidence-trail) · [Original branch template and examples](../../5-Manuscript/03_Data_and_Empirics/notes/Chapter_3_Desk_Guide.md) · [Chapter 4 experiment branch](../../3-Master_Plan/Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md)

**Before opening a new analysis, name the sentence or decision the result could change.** The branch record lets us explore freely and still find our way back. Record intent before seeing results. Preserve what failed and what surprised us.

## Route the question

1. **Must resolve now.** A wrong denominator, time leakage, a misleading comparison or an unsupported claim prevents the reader from trusting a central result. Verify it or bound the claim and mark the remaining need in the chapter.
2. **One bounded check.** A small comparison could change a specific decision. Fix what varies, the reference case and the stop rule. Return to the paragraph when the check is complete.
3. **Record for later.** A good idea that expands the population, unit, data acquisition or estimand can wait. Save its motivation, location and possible test. Ask whether Charles and Alex must decide its scope.

These categories guide the next action. The chapter checklist separately distinguishes required work, decisions and future-paper work. Do not promote an interesting exploratory result into a dissertation requirement without a reason.

## A reusable branch entry

Copy into the relevant dated branch only when authorized. Add to the sequence. Keep prior runs and figures. For an old exploration mark each assertion **documented**, **author recollection**, **inferred** or **unknown**. Identify a recreation by its new date.

~~~text
Branch ID, date, owner and parent record
Question in ordinary language
What prompted it and what would change our mind
Draft section, checklist ID, scope and exact sentence to return to
Population, unit, dates, eligibility and outcome horizon
How opportunity, own performance, peers and outcome are measured
When each input becomes knowable and who belongs to each group
Reference case, one planned change, fixed settings and expected direction
Evidence plan, uncertainty, failure criteria and stopping point

Saved paths for input manifest, code/version, command, settings and seed
Output paths for counts, full table, plots, checks and earlier versions
Who and what survived each step, denominators and missingness
What happened, with numbers and uncertainty
What surprised us, even if contrary to the expected shape
What this allows us to say and what remains unidentified
Decision, follow-up owner, next question and return to writing
~~~

Look for the original decision, run metadata, count table, saved command and actual code before considering a rerun. Current defaults alone cannot establish how an old figure was made. For the imaginary example Charles uses, see [Chapter 3 desk guide](../../5-Manuscript/03_Data_and_Empirics/notes/Chapter_3_Desk_Guide.md), lines 230–263. For a completed sequence use [Top 7% and subsequent branches](../../3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md), lines 837–1028.

## Keep the model objects distinct

For the basketball calculation, A is season points divided by season minutes and then standardized within season. Build the eligible team-season roster before restricting focal observations. A teammate may contribute during a season that is not his own final season.

| Quantity | Definition and use |
|---|---|
| Peer performance | Mean standardized scoring of other qualifying teammates. It orders the eight bins in the fixed-roster comparison. |
| Contender weight | v = 1 / (1 + exp(−γ(A − θ))). The midpoint θ gives half weight. γ sets steepness. |
| Full pressure C | Mean of all n roster weights, including the focal player. All teammates face the same penalty. |
| Teammate-only pressure L | For n > 1, Lᵢ = (nC − vᵢ)/(n − 1). Check against direct averaging. Specify how to handle a singleton before analysis. |
| SCORE | M0 uses Aᵢ. M1 uses Aᵢ − λC. M2 uses Aᵢ − λLᵢ. At λ = 0 the pressure rules reduce to M0. |
| SELECT | For positive temperature t, give each remaining player weight exp(Sᵢ/t). Draw proportionally, remove the winner and repeat until K distinct places are filled. The next draw and eventual inclusion are different probabilities. |

Follow [Separate environment, score and selection](../../3-Master_Plan/BINDING_Selection_is_its_own_step.md), [Standalone Markdown companion](../../3-Master_Plan/re_entry/Ch4_Now_Lets_Back_Way_Up.md), §2, and the code for the named run. Threshold, pressure, peer-axis location, bin cutoff and a peak in an observed curve describe different things. A gate on the focal sample does not automatically redefine the roster.

## The four tests that must stay separate

### A · Can the rule change winners?

On December 14, keep 22,795 final eligible players and their real rosters. Retain 3,342 players in 1–2 SD and 733 in 2–3 SD for reading the same eight equal-width bins. The selection pool is larger than those two bands. Compare corresponding draws, retaining the same random shocks within a comparison. Track the selections in each bin and count each displaced place once. At fixed K, losers and replacements are equal in number.

| Change | Reference and variants | What it establishes in this run |
|---|---|---|
| [Penalty λ](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/paired_results.csv) | 0, 0.5, 1 | About 16 places changed at 1 versus 0. Similar tail rates can hide individual changes. |
| [Threshold θ](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/settings.json) | 80th, 90th, 98th percentiles | Raising the threshold reduces average weight. These are assumed definitions of contention. |
| [Sharpness γ](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/settings.json) | 0.5, 2, 8 | Increasing sharpness separates weights either side of θ. A large change in weight need not move a player across the selection boundary. |
| [Capacity K](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_capacity/settings.json) | 308, 615, 1,230, with and without pressure | About 9, 16 and 30 places changed. Also report the fraction of all places. |
| [Temperature](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/settings.json) | 0.25, 0.70, 2.50, with and without pressure | About 23, 16 and 5 places changed. A score advantage matters less as temperature rises. |

Read the recorded settings for the row. Reference λ = 1, θ at the pooled 90th percentile (about 1.438), γ = 2, K = 615 and temperature 0.70. The curves average repeated simulated selections. Monte Carlo uncertainty describes the simulation. The observed confidence interval for an actual draft share answers a separate question.

### B · Can we detect a penalty that we put there?

The [first recovery table](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_synthetic_recovery/summary.csv) compares manufactured rosters at two scarcity levels with actual basketball rosters and simulated winners. The 55% figure is 110 detections in 200 basketball-roster trials with pressure present. A later [three-rule design](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/design.md) uses new calibration and 2,000 lists per generating rule. Keep the experiments separate.

For the later test, supply the real performances and rosters. Generate lists with known M0, M1 or M2, then hide the rule. Supply θ and γ to keep the contender definition fixed. Estimate temperature under each model and λ for the pressure rules. Compare improvement over M0 using a cutoff calibrated on separate no-pressure simulations. If pressure clears it, choose the better pressure rule.

| Truth | No pressure called | Full called | Teammates called | Interpretation |
|---|---:|---:|---:|---|
| M0 | 1,899 | 52 | 49 | 101 false alarms out of 2,000 |
| M1 | 932 | 621 | 447 | 1,068 detections, 621 correct forms |
| M2 | 811 | 524 | 665 | 1,189 detections, 665 correct forms |

Source [Which rule generated the list?](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/confusion_counts.csv). A detection can identify the wrong form. Never use 621/1,068 and 621/2,000 interchangeably.

### C · Can we tell which pressure rule did it?

Here we supply the entire winner list and reveal that pressure exists. Only M1 and M2 remain. Each of 4,000 simulated drafts is one question. Half came from each rule. A fair coin averages 50%. Score tied fits with half credit.

| Settings the computer estimated | Correct generating rule |
|---|---:|
| Neither λ nor temperature | 2,706 of 4,000, or 67.7% rounded |
| Only λ | 67.7% |
| Only temperature | 57.0% |
| Both | 56.1% |

See [Temperature diagnostic](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/single_parameter_summary.csv). M1 preserves a pair of teammates’ score gap. Under M2 the stronger player excludes his own larger weight, widening the gap when the penalty is positive. Higher temperature can dampen that advantage. This explains why adjustment of temperature can make the rules hard to distinguish. These percentages score **whole-list rule identification**. No individual draft prediction was scored here.

### D · Does adding pressure improve a forecast?

Use [December 17 observed design](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/design.md) and [Later teammate-only forecast](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/heldout_scores.csv). With real outcomes, learn from earlier players. Lock the settings and forecast later players. MLE, maximum likelihood estimation, chooses the settings that make the known training selections most probable. For each training season the likelihood concerns the selected set given its size. The draft order is not used.

| Final college season | Players | Recorded selections | Role |
|---|---:|---:|---|
| 2009–2013 | 7,423 | 235 | Fit using outcomes through 2017 |
| 2018–2020 | 4,961 | 150 | Primary chronological test |
| 2021 | 4,272 | 123 | Separate end-of-file check |

The outcome window runs from the season year through four years later using draft information through 2025. The gap keeps training follow-up earlier than testing. The displayed groups do not exhaust the 22,795. For the forecasts apply the training rate to each later cohort, rounding separately. The resulting 157 places differ from the 150 selections actually observed.

θ was fixed at the training 90th percentile (about 1.480) and γ at 2. [Fitted coefficients](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/fits.csv) shows the best permitted nonnegative penalty was zero under both definitions. All three fitted temperatures were about 0.8103. Every primary player received the same probability under all three rules. Average squared probability error, the Brier score, was about 0.028329 for each. The signed alternatives answer a different question. The December 17 M2 comparison reuses the December 14 test players and is exploratory.

The [constant-rate check](../../3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/baseline_check.json) gives 0.029324 for a forecast that assigns the training rate to everyone. The improvement for own performance was about 0.000995. Its school-bootstrap interval spans zero. Avoid claiming a decisive general predictive gain. Zero fitted penalty neither settles what scouts value nor estimates a universal threshold.

## Conditions for a new domain

Read [Two Army predictions](../../3-Master_Plan/Branch_Documents/20261217_Ch4_Army_Predictions_MOD-13.md) before viewing proposed outcomes. Resolve the dissertation placement under MOD-13, keep future outcomes masked during timing and split checks, and record any change as a dated amendment. Verify captain grade, role, component, report dates, the unit and which facts were available at prediction time. Include ordinary, oversized and change-of-command histories. A retrospective attachment can reveal information unavailable at the forecast date.

Test known zero and positive penalties on those verified pools before interpreting a fit. Measure recovery, false alarms and uncertainty. R1 concerns next qualifying recognition and A1 effective Component 1 promotion. For each distinguish the direction of association from predictive improvement on later officers. Keep protected data in the approved environment.
