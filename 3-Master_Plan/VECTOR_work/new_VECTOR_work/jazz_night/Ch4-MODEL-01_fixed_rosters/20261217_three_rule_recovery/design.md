# Can a simulated draft reveal who counts toward roster pressure?

17 December 2026 · Analysis plan written before generating the three-way results.

## Hold the population and the selection procedure fixed

Use the original 2009–2021 fixed-roster recovery design. Keep the 22,795 players’ final eligible performances, their complete eligible team-season rosters, 615 places, the frozen 90th-percentile threshold (1.4380214456240026), sharpness 2 and generating temperature 0.7. Each player competes for selection once. A teammate can contribute to roster pressure even if their final season occurs later. Never use recorded draft labels. This experiment concerns the pooled basketball replay, separate from forecasting for later cohorts.

Form each member’s contender weight by applying the logistic function to twice their standardized performance minus twice the threshold. Check the full and leave-one-out (LOO) means against the original roster rows. SCORE uses own performance alone (M0), own performance minus the full mean (M1), or own performance minus the mean of all other eligible teammates’ weights (M2). Both pressure arms have λ = 1. SELECT samples exactly 615 winners without replacement using the previous exponential race. Pair the random shocks across the three generating rules. Use 2,000 independent replications per rule including the earlier 200 basketball draws, plus a fresh independent winning set per fit for predictive checks.

## Recover from one unordered set of winners at a time

Fit all three models to the same winner identities using the earlier unordered-set likelihood. Estimate temperature separately in each fit and a nonnegative pressure penalty in each pressure fit. Check the shared slope safeguard λγ ≤ 4 times the smallest eligible candidate roster size. Check numerical accuracy and reproduce the earlier one-sided full-only test on the first 200 trials. The fitter sees neither the generating rule nor the shock values.

1. Use twice the larger improvement in maximized log likelihood over M0 to detect either kind of pressure. Calibrate one common cutoff using the 3,800th smallest statistic from 3,999 independent M0 drafts at the design temperature on the same fixed inputs. Under exchangeability this targets 5% false alarms for searching both alternatives. Keep calibration separate from all reported recovery rates.
2. Below or at the cutoff report no detection. Above it report the pressure model with the higher likelihood. This is a choice of better fit, with no separate significance requirement between M1 and M2. Report the full confusion table, the share detecting either pressure, correct recovery among all trials and correct attribution conditional on detection. Keep exact ties separate. Show Wilson 95% Monte Carlo intervals for proportions. Compare with the original one-sided single-rule threshold as a check.
3. As a diagnostic, tell the classifier pressure is present and force the two fitted pressure rules to compete on every positive trial. Give ties half credit. Also compare the two rules when told both true parameter values. Record how many places actually change hands for the same random draws and how the fitted parameters change when the competing rule is used. Compare predictions for a second independent simulated draft on the same people using log probability of the whole unordered set. Keep that second draw out of model choice.

This tests detectability at specified parameter values. The 6,000 trials are simulations on one population. They cannot establish which process NBA scouts use. Fitting recorded outcomes, changing group definitions and estimating an intermediate own weight remain separate decisions.
