# Chapter 4 exploration 02 — Does the threshold move when places become scarce?

**17 December 2026 · Ch4-MODEL-02 · Manufactured populations · §4.5.3, Equation (4.23)**

[Army and basketball — Local congestion and the meaning of lambda](#local-congestion-and-the-meaning-of-lambda)

[Discussion after dot 16 — Positive distinction, roster pressure and the minus mean](#positive-distinction-roster-pressure-and-the-minus-mean)

**Latest experiment · [Does turnover peak at intermediate sorting?](#fourth-entry-where-the-inverted-u-appeared)** [See the results and overlap](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/sorting_and_overlap.png) · [See three sets of team intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/team_intervals.png) · [Compare thresholds](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/capacity_comparison.png)

With highest-score selection, the intermediate region beat both sorting extremes at all nine capacities. With weighted draws, turnover remained high even without overlapping team ranges. The result depends on how we select the winners.

**What we learned in the first experiment.** When similar performers tended to share rosters, the threshold that changed the most winners rose as places grew scarce. On randomly assigned rosters it stayed near the median. At the same 2.7% selection rate, the performance of the people around the last available place helped explain why those answers differed.

[See the peak locations](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/peak_threshold.png) · [See the curves](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/replacement_curves.png) · [Read the findings](#second-entry-what-we-found)

## Why we opened this branch

Charles asked whether we could get $K$ into the analysis instead of choosing a threshold to match it. Alex raised that question twice, first about the probability of selecting $K$ people and then beside our count of places changing hands. The [previous branch](Ch4-MODEL-01_fixed_rosters_and_selection.md) varied the number of places at a fixed threshold and varied the threshold at a fixed number of places. Neither experiment located the strongest effect at each capacity.

**If we make advancement harder, does roster pressure matter most when we also raise the bar for being a credible competitor?** Imagine awarding half the people a place, then awarding only the top few percent a place under performance alone. The selection boundary has clearly moved. We want to find out whether the threshold that causes the most people to trade places moves with it.

There are two questions here. Does the threshold rise at all? Does it rise all the way to the performance percentile implied by capacity? A positive answer to the first can coexist with a negative answer to the second.

## First entry · Design recorded before running

**Our benchmark.** Figure 4-3 in Appendix 4A sets the threshold at the performance percentile corresponding to $1-K/N$. When half advance, that gives the median. When 2% advance, it gives the 98th percentile. We will let the threshold range freely at every capacity and compare the results with that rule. A peak near the same point across capacities, a peak that moves only partway, and a broad flat region would each tell a different story.

**What we measure.** SELECT always fills exactly $K$ places. The probability of filling all $K$ is one. Which individuals receive them can change. Take the list selected on performance alone, then apply roster pressure and select again. If 8 of 10 names remain, 2 places changed hands, or 20%. Each replacement counts once. We seek the threshold that maximizes the average fraction replaced across repeated comparisons, with the same people on both sides of every comparison.

$$
D=K-|W_0\cap W_\theta|,\qquad
\theta^*(K)\in\arg\max_\theta \mathbb E[D/K].
$$

We average the replacement fractions at each threshold **before** locating the peak. Choosing a different best threshold in each trial would give us information we would never have in advance. This is a sensitivity question. A threshold chosen to move the most places has no automatic claim to predict actual outcomes.

### What varies, what stays fixed

1. **Make the people.** Give 3,000 people evenly spaced percentile ranks in a standard normal performance distribution. Use the same 3,000 scores throughout. Make 250 rosters of 12, with one group per person. No basketball outcomes or player records enter.
2. **Change who is grouped together.** In each of 2,000 independent repetitions, form one random assignment and one assignment that tends to put similar performers together. For the latter, order people by $0.75A_i+\sqrt{1-0.75^2}\,\epsilon_i$ with independent standard normal noise, then take consecutive groups of 12. Freeze each assignment across all capacities and thresholds in that repetition.
3. **SCORE.** Start with $A_i$. For the second list, subtract the average competitive relevance of everyone on the roster, including the individual. Use $v_i=1/(1+\exp[-2(A_i-\theta)])$, $C_j=\sum_{h\in j}v_h/12$, and $S_i=A_i-\lambda C_{g(i)}$. The comparisons use $\lambda=0$ and $1$, with sharpness $\gamma=2$ throughout.
4. **SELECT.** First take the highest $K$ scores. Separately use Chapter 4's weighted draws without replacement at temperature 0.7. In this second comparison, each individual keeps the same random draw for both lists, both roster assignments, every threshold and every capacity within the repetition. Changes between paired lists therefore reflect the score adjustment. The two selection procedures are analyzed separately.
5. **Sweep independently.** Select 50%, 40%, 30%, 20%, 10%, 5%, 2.7%, 2% and 1% of the population. Search from −3 to +3 in 0.05 standard deviation steps. Evaluate the exact empirical percentile benchmark separately. Use the first 1,500 repetitions to locate peaks and the remaining 500 to check them against the benchmark and a fixed median threshold. Use paired uncertainty estimates and show how broad the peaks are. Check for boundary maxima.

**Why this design can teach us something.** Under deterministic selection, a lower performer can overtake a higher one only if the difference in their penalties exceeds their performance gap. Since pressure lies between zero and one, a gap of at least $\lambda$ between ranks $K$ and $K+1$ rules out any replacement. Capacity determines where to look for close competitors. Roster composition determines whether their penalties differ enough to change the list. The experiment lets us observe these two forces together.

## Second entry. What we found

**The threshold moved with scarcity when similar performers tended to share rosters. With random rosters it stayed near the median.** Even with similar performers grouped together, the threshold moved only partway toward the performance cutoff. The same people and the same number of places produced different answers solely by changing their roster assignments.

![Threshold of greatest turnover across nine capacities and two selection rules](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/peak_threshold.png)

Read from left to right as places become scarcer. The dashed line is the rule in Figure 4-3. The two solid lines are where the simulations produced the most replacements. The shading includes every tested threshold that produced at least 98% of the largest mean replacement fraction for that condition. It describes the width of the peak. The last decimal of a broad peak deserves little weight.

| Share advancing | Capacity rule | Random, top scores | Similar, top scores | Random, draws | Similar, draws |
|---:|---:|---:|---:|---:|---:|
| 50% | 0.00 | 0.05 | 0.00 | 0.00 | 0.05 |
| 40% | 0.25 | 0.05 | 0.15 | 0.05 | 0.15 |
| 30% | 0.52 | 0.05 | 0.30 | 0.05 | 0.25 |
| 20% | 0.84 | 0.05 | 0.45 | 0.05 | 0.35 |
| 10% | 1.28 | 0.05 | 0.65 | 0.05 | 0.50 |
| 5% | 1.64 | 0.00 | 0.85 | 0.05 | 0.55 |
| 2.7% | 1.92 | −0.05 | 1.00 | 0.00 | 0.60 |
| 2% | 2.05 | −0.10 | 1.05 | 0.00 | 0.55 |
| 1% | 2.32 | 0.00 | 1.15 | −0.05 | 0.65 |

All entries after the share are thresholds in standard deviations. The capacity rule uses linear interpolation on the 3,000 scores. The remaining columns give peaks from the first 1,500 trials. With weighted draws the upward movement levels off at the scarcer end. The slight dip from 2.7% to 2% falls within broad overlapping peaks.

### What would we have missed by using only the percentile rule?

Take 81 places for 3,000 people. That reproduces the 2.7% selection rate familiar from basketball using entirely manufactured data. The capacity rule puts the threshold at the 97.3rd percentile. When similar performers shared teams, the largest changes came around the 84th percentile under deterministic selection and the 73rd percentile under weighted draws. Those percentiles describe where teammates begin to count strongly toward pressure. They say nothing about a minimum performance required to win.

We froze the thresholds from the search and compared them on 500 fresh assignments and draws. Each percentage below is the mean share of the 81 places that went to different people when pressure entered SCORE. The last column compares the chosen threshold with the capacity rule, paired within trial.

| Rosters and SELECT | At median | At 97.3rd percentile | At chosen θ | Difference in percentage points (95% interval) |
|---|---:|---:|---:|---:|
| Random, highest scores | 8.12% | 3.55% | 8.11% | +4.56 [4.39, 4.73] |
| Random, weighted draws | 4.75% | 2.42% | 4.75% | +2.33 [2.19, 2.46] |
| Similar, highest scores | 12.65% | 13.45% | 18.77% | +5.32 [5.13, 5.50] |
| Similar, weighted draws | 11.76% | 7.96% | 13.09% | +5.13 [4.94, 5.32] |

**In people.** Take the last row. With the rule from the appendix, about 6.5 of the 81 places changed hands on average. At the threshold chosen in our search, about 10.6 changed hands. That is about four additional replacements with exactly the same capacity. Against a fixed median, the gain was smaller, about one additional place (1.34 percentage points, paired 95% interval 1.21 to 1.46). The random rosters gave essentially the same answer at the median as at the chosen threshold.

![Mean percentage of places changing hands at each contender threshold](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/replacement_curves.png)

**Read the dots in two directions.** Their horizontal position tells us where pressure mattered most. Their height tells us how large a share changed hands. On random rosters the curves rise as scarcity increases even though the peaks barely move sideways. A larger percentage can involve fewer people. In the separate check with similar performers and weighted draws, the mean fell from about 86 replacements out of 1,500 places to about 11 out of 81 while the share rose from 5.74% to 13.09%.

### Follow-up after seeing the curves · Who surrounds people near the last place?

Consider the individual who just barely wins a place on performance alone. As we reduce capacity, a better performer occupies that position. **Does that person's surrounding group also get stronger?** We took the ten people just inside and the ten just outside the baseline selection boundary. For each person we averaged the performances of the other eleven roster members. We used the same 500 check trials. This follow-up describes those trials and was prompted by the result.

| At 81 places | Own performance near boundary | Mean of the other eleven | Peak θ |
|---|---:|---:|---:|
| Random, highest scores | 1.93 | −0.01 | −0.05 |
| Similar, highest scores | 1.93 | 1.08 | 1.00 |
| Random, weighted draws | 1.23 | 0.00 | 0.00 |
| Similar, weighted draws | 1.23 | 0.68 | 0.60 |

On random rosters, even an exceptional performer usually has an ordinary mix of teammates. Put the threshold very high and few of those teammates contribute much pressure. Group similar performers together and the people competing for the last place tend to have stronger teammates. Raising the threshold can then help distinguish one strong roster from another. Weighted draws admit a wider range of performers near the last place, and here the surrounding performers also averaged less. The original full-group pressure calculation is unchanged. We excluded the individual only to describe the other eleven in this follow-up.

### Where we left off

**Working hypothesis for Alex.** The performance of the people surrounding those near the selection boundary may help predict where pressure changes the most outcomes. Capacity tells us where to look. How people are grouped helps tell us whose performance we will find there. The observed proximity of the peer means and the peaks is a clue. This study has yet to establish a mathematical identity or a general prediction.

**Next test.** Before a fresh run, predict the peak using only the mean performance of the other eleven around the performance-only selection boundary. Compare that prediction with the fixed median and the capacity rule as the degree of sorting varies between and beyond our two settings. Score each prediction by the fraction of maximum turnover it captures on independent trials. At very high sorting, check whether similar pressure on adjacent competitors leaves much turnover to explain at all.

**Chapter 4 implication.** Retain the percentile rule as an illustrative assumption. We found no basis here for treating it as a universal consequence of SELECT. This experiment asks where the model changes the most winners. Estimating a threshold that forecasts actual advancement requires observed outcomes and a separate prediction test. These trials supply no evidence about real draft choices, Army promotions, or a causal penalty for strong teammates. The Word draft remains unchanged.

### Evidence and rerun

[Original design](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/design.md) · [Settings](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/settings.json) · [All 36 comparisons](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/summary.csv) · [Threshold curves](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/curves.csv) · [Teammate check](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/margin.csv) · [Trial counts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/replacements.npz)

Run [run.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/run.py), [analyze.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/analyze.py), [margin.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/margin.py), then [plot.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_manufactured/plot.py) from the experiment folder with the sports_net Python environment. The first script regenerates all data from seed 20261217. Weighted draws use the highest $K$ values of $S_i-t\log E_i$ with independent unit exponential draws $E_i$, reusing the same draws across conditions. This implements the successive weighted draws in §4.3.2. The measured stochastic turnover depends on this pairing.

The search evaluated 121 grid values at each of nine capacities, plus the exact benchmark thresholds. All peaks were interior. The scripts check winner-set differences directly on selected trials and verify a constant penalty leaves the ranking unchanged. The summary includes 600 paired bootstrap resamples of the search trials to show how peak locations vary, and pointwise 95% Student intervals for the mean differences on the separate check trials. These intervals quantify simulation uncertainty conditional on the chosen design. They do not cover uncertainty about real populations, alternative distributions, group sizes or pressure rules.


## Third entry · Does congestion matter most at intermediate sorting?

**17 December 2026 · Before the new runs.** Charles connected two ideas we had been developing separately. Teams have to differ enough for a player's surroundings to matter, yet comparable players must still be able to find themselves in different surroundings. Picture two people of equal ability. One stands out on a fairly ordinary team. The other plays alongside several stars. Could this contrast be most common somewhere between random assignment and complete sorting by ability?

**Our conjecture is an inverted U.** Random teams can still differ by chance. At first, sorting may increase the differences in pressure facing equally strong players. At the other extreme, players with nearly identical performances tend to have nearly identical teammates. That could leave fewer opportunities to reverse their ranking. There is a competing possibility. Under weighted draws, people with quite different performances can contend for the last place. Pressure could still change many outcomes on highly sorted teams even when their talent intervals barely overlap.

### What counts as evidence

- **Hold the rule still first.** Use the previous 3,000 scores, teams of 12, full-group pressure, penalty 1, sharpness 2, and the same nine capacities. In our primary comparison, fix the threshold at the population median throughout. Focus first on 81 places (2.7%) under highest-score selection and weighted draws at temperature 0.7. A different question is how much turnover is possible if we also choose the best threshold for each setting. We will show both.
- **Vary assignment only.** Rank people by $aA_i+\sqrt{1-a^2}\epsilon_i$, then take groups of 12, reusing the same noise and selection draws across settings. Test 21 values of $a$ from random to perfectly ordered, including 0.75 from the first run. This is a controlled sorting experiment. The input $a$ is distinct from the measured sorting index and from the Levine–Gates assignment process.
- **Measure the resulting teams.** Follow our [earlier sorting definition](../re_entry/HEROs_and_PASSes/grandchild_assign/GRANDCHILD_D_and_H_sort_interpretation.md). $H_{\rm sort}$ is the share of total performance variation accounted for by differences between team means. Even random rosters have some between-team variation. For [talent interval coverage](../../sports/scripts/empirical_team_interval_overlap.py), each team's interval runs from its lowest to its highest performance. Count how many *other* teams' intervals contain each person's performance. Average across everyone and separately across the ten people on each side of the unpenalized selection boundary. Also count the fraction of distinct team pairs whose ranges intersect. A range covering someone's score does not guarantee a teammate exactly at that score.
- **Test the proposed peak.** In 600 fresh paired trials, find the best interior assignment setting. Use another 600 trials to check whether its mean share of replacements exceeds both endpoints at the same capacity. For each selection rule, report both paired differences and use intervals adjusted across the four primary comparisons. Look at the full curves too. Be explicit if the best point is near an endpoint, if several settings tie in practice, or if a curve bends in unexpected ways. Sorting and overlap move together here, so we cannot identify the independent effect of either one.
- **Carry forward the prediction from the previous entry.** For each assignment, capacity and selection method, predict the pressure threshold using the average performance of the other eleven teammates of people around the original boundary, averaged over the 600 search trials. Round to the nearest grid value. On the fresh trials compare that prediction with the median, the capacity quantile and the grid winner frozen from the search. This tests prediction of model sensitivity. Real advancement outcomes remain a separate question.

[Design and settings for this run](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/design.md)



## Fourth entry. Where the inverted U appeared

**17 December 2026 · Results.** With the highest scores winning, roster pressure changed the greatest share of winners at intermediate sorting. That held at all nine capacities. With weighted draws, turnover generally stayed high even when team ranges ceased to overlap. **The way we SELECT determines how much this particular form of overlap matters.**

### Start with the people

Imagine the 81st and 82nd performers among 3,000. Without a penalty, one would get the last place under deterministic selection and the other would just miss out. Their performances are very close. How different could their two teams be?

![Three roster assignments for exactly the same people](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/team_intervals.png)

Every horizontal line spans the weakest to strongest performance on one team. The orange lines cross the boundary between ranks 81 and 82. In the first independent check trial, 76 teams straddled this line under random assignment, 47 at the intermediate setting and one at complete sorting. One team can straddle the boundary even when no two team intervals intersect. This illustration uses the first check trial, while the results below average over all 600.

### Hold the number of places and the threshold fixed

![Replacements and talent interval coverage at 2.7 percent capacity](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/sorting_and_overlap.png)

The horizontal axis measures how much of the variation in performance lies between teams. At the left, random assignment produces some differences simply because each team has only 12 members. At the right, we put the strongest twelve together, then the next twelve, and so on. All curves use exactly the same 3,000 performances.

**Read the green line on the left first.** At 81 places and a fixed median threshold, adding pressure changes about 6.5 names with random teams, 11.5 at the intermediate setting chosen in the search, and zero at complete sorting. A team penalty can readily reorder two closely matched people when their teams differ. With highly similar teammates, the two penalties can be almost identical.

| Assignment | Measured sorting | Other ranges covering someone near the cutoff | Spread of pressure near the cutoff | Places replaced |
|---|---:|---:|---:|---:|
| Random | 0.083 | 69.3 | 0.084 | 8.05% |
| Intermediate | 0.413 | 49.8 | 0.131 | 14.25% |
| Complete sorting | 0.999 | 0.0 | 0.001 | 0.00% |

Here the cutoff always refers to the unpenalized top 81. For each of the 20 people nearest it we counted the other teams whose ranges included their performance. Spread is the standard deviation of the 20 full-group pressures, averaged across trials. The teams at the middle setting have **less overlap than random teams, yet greater variation in the pressure facing comparable people**. That is the combination Charles was describing. A simple count of intersecting team pairs misses much of this change. Almost all pairs still overlap somewhere at the middle setting (98.8%). Where they overlap matters.

The middle is broad. Measured sorting of 0.36, 0.41 and 0.47 gave 14.18%, 14.25% and 14.29% turnover in the check trials. We marked the setting selected in advance, even when a neighboring point landed slightly higher in the new trials. We have evidence for an interior high region. The exact optimum remains uncertain.

### Why the orange line matters

For the same 81 places, weighted selection at temperature 0.7 gave 4.83% turnover on random teams, 12.62% at the high-sorting setting chosen in the search (0.867) and 12.26% at complete sorting. The decline was only 0.36 percentage points, about **three tenths of one place** per draw. Across nine capacities, only 81 and 30 places cleared both endpoints under this fixed threshold and our stated interval checks.

How can names change when intervals never overlap? A weighted draw can give people with quite different performances a chance at the same place. On the sorted teams, higher performers systematically face higher team penalties. Subtracting those penalties narrows score differences. That can change the draw even when the order of the strongest 81 by score stays intact. We held each person's random draw fixed between the two lists.

**Follow-up prompted by this finding.** At complete sorting and 81 places, we reconstructed all 600 weighted comparisons. The 5,956 outgoing selections averaged +1.85 standard deviations in performance and 0.96 in pressure. The incoming selections averaged −0.35 and 0.37. Each person can appear in many trials. This comparison counts selections. It illustrates how the total count can include a very different phenomenon from two similarly performing people in different environments. A count of all replacements alone cannot establish our same-performance explanation.

### How strong was the evidence?

We chose the best interior assignment using 600 search trials, then compared that frozen setting with random and complete sorting on 600 independent trials. The four primary paired differences below use Bonferroni-adjusted Student intervals with 95% simultaneous coverage under the usual approximation. All entries are percentage points of the 81 available places.

| Selection method | Interior minus random | Interior minus complete sorting |
|---|---:|---:|
| Highest scores | +6.20 [5.86, 6.54] | +14.25 [13.99, 14.51] |
| Weighted draws | +7.79 [7.48, 8.09] | +0.36 [0.17, 0.56] |

A precise small decline can still be small in practice. The additional comparisons use 36 contrasts per threshold rule for adjustment, with the four primary comparisons above evaluated separately. The intervals quantify variability across manufactured assignments and draws conditional on these scores. Comparing the endpoints tests an interior advantage. It does not require that every successive point increase and then decrease.

### What happens when we let the threshold move?

![Replacement share across capacities, with fixed and separately chosen thresholds](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/capacity_comparison.png)

In the lower row, each setting uses the threshold that produced the largest average turnover in its search trials. Under highest-score selection the interior advantage remained at all nine capacities. At 81 places the chosen interior setting moved from 0.41 to 0.75 on the sorting index, and its check-trial turnover rose to 19.45%. The completely sorted endpoint gave 1.23%. Under weighted selection, none of the nine capacities showed a reliable interior advantage over both endpoints when we allowed the threshold to move. At 81 places the fully sorted endpoint reached 18.22%.

This is why we should keep the two questions separate. Holding the threshold fixed tells us how the same model responds to assignment. Choosing a new threshold at every setting asks how much turnover we can produce there. Both results depend on the model settings. Neither establishes that an organization chooses a threshold to maximize turnover.

### Did our earlier prediction work?

Before running this sweep we proposed using the other eleven teammates around the unpenalized boundary to predict where pressure would matter most. We used their mean performance in the search trials to choose a threshold without inspecting any turnover values for that choice. We then evaluated it on the independent trials.

| Threshold rule at 81 places | Highest scores | Weighted draws |
|---|---:|---:|
| Population median | 7.76% | 10.36% |
| Capacity quantile | 9.83% | 8.31% |
| Teammates around the boundary | 13.45% | 12.63% |
| Full threshold search | 13.48% | 12.73% |

Here each number averages the replacement shares equally over the 21 assignment settings, which are more closely spaced at high sorting. The teammate rule captured about 99.8% and 99.3% of the respective search-based means. These ratios compare amounts of turnover, **not percentages of winners correctly predicted**. A broad peak can yield close replacement shares at different thresholds. The prediction concerns the model's sensitivity on new assignments from this same design. We have yet to test whether the rule travels to other populations, group sizes or assignment mechanisms.

### Where this leaves scarcity of distinction

The most useful next question is **how often does roster pressure change who wins between people of comparable performance?** A direct follow-up could count how many outgoing and incoming selections can be paired within a prespecified performance distance, without reusing anyone. Report that share alongside total turnover. A second design could hold measured sorting approximately fixed while altering interval overlap. This run varied both together. It cannot attribute the pattern independently to overlap. No real outcomes entered, and we made no changes to the manuscript.

### Reproduce and inspect the evidence

[Design](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/design.md) · [Settings](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/settings.json) · [Team overlap](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/overlap.csv) · [All 378 conditions](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/results.csv) · [Paired comparisons](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/endpoint_tests.csv) · [Prediction check](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/prediction_check.csv) · [Complete sorting follow-up](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/perfect_sort_check.csv) · [Illustrated rosters](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/example_teams.csv)

In the sports_net Python environment run [run.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/run.py), [analyze.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/analyze.py), [verify.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/verify.py), [endpoint.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/endpoint.py), [intervals.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/intervals.py) and [plot.py](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/plot.py) in that order. The twelve numbered data blocks preserve the trial counts. Use a fresh folder for new settings because the simulation resumes from existing blocks. Checks compared the overlap arithmetic against all pairs, pressure calculations against direct aggregation and counts against explicit winner sets. We verified all 378 result rows and 72 endpoint comparisons against the saved counts. At complete sorting with 150 or 30 deterministic places, every threshold yielded zero replacements. A first-grid value in those tied cases has no substantive meaning.

## Parked question from the green curve walkthrough — Deliberately balanced teams

**For later exploration. No new simulation run.** Charles asked what happens to the left of the first green dot. With 250 teams of 12, random assignment gives an expected $H_{\mathrm{sort}}=249/2999\approx0.083$. Individual random draws can go lower. What happens to the fraction of places that change hands if we deliberately make team averages more alike and move toward zero?

**Why it matters.** Two teams can have the same average performance $T_j$ and different roster pressure $C_j$. Can balancing team averages leave room for people of comparable ability to face different competitive environments?

**Starting check for a future run.** Give each team six pairs of opposite performance values from our symmetric population. At $\theta=0$ each pair's competitive relevance sums to one. Every team then has $T_j=0$ and $C_j=0.5$, so a common penalty leaves the ranking unchanged. This is an analytical check specific to that construction. Also try balancing means without forcing opposite pairs. Compare pressure differences near the cutoff, talent interval overlap and $D/K$ as balance varies. Keep the same people, 81 places, fixed median threshold and deterministic selection for the first comparison.

## Parked question from the green curve walkthrough — Is the rise and fall symmetric?

**Observation after dot 12.** Charles noticed that two very different ways of forming teams produced almost the same share of replacements. On the [green curve](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/sorting_and_overlap.png), the highest scores win 81 places among 3,000 people, with $\theta=0$, $\gamma=2$ and $\lambda=1$ for the pressure adjustment. These are means over the 600 check trials.

| Dot | Assignment input $a$ | Realized sorting | Other team ranges covering a candidate near the cutoff, on average | Places changing hands |
|---|---:|---:|---:|---:|
| 4, rising | 0.30 | 0.165 | 64.9 | 10.94% |
| 12, falling | 0.80 | 0.669 | 33.7 | 10.75% |

The midpoint on the realized sorting axis is about 0.417, within the broad summit. The two heights differ by only 0.19 percentage points. One pair suggests a question about symmetry. Many asymmetric curves also pass through the same height twice.

**Why keep this question?** On the rising side, many teams span comparable performances while their pressures may differ little. On the falling side, teams differ more overall while fewer span those same performances. Could different constraints produce similar turnover on opposite sides of the peak?

**Later test.** Choose the center from the search trials independently of this pair. Compare mean turnover at several equal distances to the left and right on the measured sorting axis, allowing for uneven spacing. Report paired uncertainty and restrict the comparison to distances observed on both sides. Examine local overlap and pressure differences alongside turnover. [Saved measurements](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/results.csv). No symmetry test has been run.

### Second symmetry observation after dot 13

The random teams at dot 1 and the highly sorted teams at dot 13 gave almost the same share of replacements. Yet the candidates near the cutoff fell within an average of 69.3 other team ranges at dot 1 and only 28.6 at dot 13. Here are both pairs from the same 600 check trials, with 81 places and the threshold fixed at the median.

| Rising and falling dots | Realized sorting, left and right | Midpoint | Places changing hands, left and right | Absolute gap |
|---|---|---:|---|---:|
| 4 and 12 | 0.165 and 0.669 | 0.417 | 10.94% and 10.75% | 0.19 percentage points |
| 1 and 13 | 0.083 and 0.745 | 0.414 | 8.05% and 8.16% | 0.11 percentage points |

The two midpoints fall near the same part of the summit even though the second pair spans a wider range of sorting. We noticed both pairs while reading the curve. Treat them as motivation for the planned test. Choose the center independently of both pairs and compare equally spaced points only where we have observations on both sides. Dot 1 is the leftmost observed point, so extending this comparison farther left would require the separate balancing experiment.

## The magnitude of pressure and its consequences

**The magnitude of roster pressure and the consequences of roster pressure are two different things.**

**Why Charles stopped at the fourteenth green dot.** We expected concentrating the strongest performers on the same teams to produce the most changes in who advanced. Instead, as the teams became very highly sorted, the green curve fell. To understand why, ask a different question. How much more pressure does one candidate face than the person competing with them for the last place?

**Return to Players 81 and 82.** Give them illustrative performances of 1.929 and 1.924 and the same high roster pressure of 0.950. With a penalty coefficient of one, SCORE gives 0.979 and 0.974. Both scores fell substantially. The gap is still 0.005. Equal penalties leave their order intact. Either player's standing relative to other candidates can still change.

For a higher performer $i$ and a lower performer $h$, the adjusted gap is

$$
S_i-S_h=(A_i-A_h)-\lambda(C_{g(i)}-C_{g(h)}).
$$

A reversal requires the difference in penalties to exceed the initial performance advantage. Under deterministic SELECT, changing the list of winners also requires someone to cross the selection boundary. A reversal entirely among winners or entirely among nonwinners changes no places.

**Evidence from the green curve.** At dots 9 and 14, the spread of pressure among the 20 people surrounding the original cutoff fell from 0.127 to 0.046, while turnover fell from 14.29% to 5.00%. Spread here means the average across trials of the standard deviation within those 20 people. This is consistent with the explanation. The sweep varies sorting and overlap together. The weighted draws showed why the deterministic finding needs that qualification.

**Chapter 4 writing priority.** State the sentence in bold above when interpreting the score difference in §4.4.4. Return to it when §4.5.3 introduces the count of places changing hands. [Chapter 4 desk guide](../../5-Manuscript/04_Model/notes/Chapter_4_Desk_Guide.md) · [Underlying measurements](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/results.csv)

## Positive distinction, roster pressure and the minus mean

**Discussion after green dot 16 · 17 December 2026.** Charles clarified what he originally meant by scarcity of distinction. **The scarce opportunity is to stand out favorably. A person can be easy to distinguish for the opposite reason.** We had left the word *positive* implicit. That mattered when we tried to explain why turnover fell as talented people clustered more tightly.

Charles recalled why he wanted the leave-one-out comparison in the first place.

> the idea of LOO was originally to allow for higher distinction to manifest itself, we just forgot that it can manifest itself both ways!!!!!!

### The player who made us stop

Keep one player's performance at 1.5 standard deviations above the population mean. Change only the eleven people around him. For clarity, give all eleven teammates the same performance in each illustrative case. Read the first four columns before looking at roster pressure.

| Team | Player | Mean of other eleven | Player minus that mean | Full-group roster pressure |
|---|---:|---:|---:|---:|
| A | 1.5 | 0.0 | +1.5 | 0.538 |
| B | 1.5 | 1.5 | 0.0 | 0.953 |
| C | 1.5 | 1.8 | −0.3 | 0.972 |

On **Team A**, he outperforms everyone. On **Team B**, he blends in. On **Team C**, he is again easy to pick out. This time *every teammate outperforms him*. He is still an excellent performer compared with the entire population. He is the lowest performer on his own team. Both descriptions are true.

Charles's third case changed the question. We had been asking, “How hard is it for him to stand out?” Now we also have to ask, **“In which direction does he stand out?”** Being different, being better, being recognized for it and receiving one of the available places are four distinct claims.

### Why the minus mean came back

Picture the original spreadsheet. In one column put the player's performance, $A_i$. In the next, average the performances of everyone else on his team. That second column is the **leave-one-out (LOO) peer mean**, $C_{\mathrm{LOO},i}$ in Equation (4.11). In a third column, subtract the second from the first.

$$
\text{Signed performance gap}_i=A_i-C_{\mathrm{LOO},i}.
$$

**Leaving him out keeps him from pulling his own comparison toward himself. Subtracting the peer mean reveals the direction.** Positive means above the teammate average, zero means equal to it, and negative means below it. The absolute size tells us how far apart the two numbers are. The gap may be a useful measure of the performance advantage available for positive distinction. Whether anyone notices or rewards it is an empirical question.

There is a small but important mathematical qualification to our recollection. Subtracting the full-team mean $T_j$ also preserves the sign. Including the player pulls that mean toward him, making either kind of separation look smaller. For $n_j>1$,

$$
A_i-C_{\mathrm{LOO},i}=\frac{n_j}{n_j-1}(A_i-T_j).
$$

For our twelve-person teams, Team A's gap grows from +1.375 to +1.5 and Team C's from −0.275 to −0.3. **LOO lets the full favorable or unfavorable gap show.** With equal roster sizes the multiplier is the same for everyone, so switching between these two gaps alone preserves deterministic rankings. With unequal sizes, the multiplier varies.

### Three questions to keep separate

1. **Who surrounds me?** The LOO peer mean describes how well my teammates perform. Compare players of similar own performance across different peer means, as in Chapter 3.
2. **Where do I stand among them?** The minus mean locates me above or below the teammate average. It cannot tell us how many teammates I outrank. A zero gap could mean eleven teammates all at 1.5, or five at 1.2, one at 1.5 and five at 1.8. Only in the first case am I indistinguishable from every teammate on this measure.
3. **How concentrated are credible competitors?** Roster pressure $C_j$ averages each member's competitive relevance, including the focal player, under Equations (4.12)–(4.13). The last column above uses $\theta=0$ and $\gamma=2$. Teams B and C both have high pressure. The signed gap immediately reveals that our player goes from tied with everyone to behind everyone. The pressure column by itself cannot tell us his relative standing.

A separate LOO version of **roster pressure** would average the other eleven *competitive relevance weights*. Equation (4.11) averages their *performances*. Keep these quantities separate when revisiting the earlier model comparisons.

### What this changes about our reading of Chapter 4

**The magnitude of roster pressure and the consequences of roster pressure are two different things.** Two people on very strong teams can face almost identical penalties. Their scores both fall, yet the original gap between them scarcely moves. People facing different penalties can trade places. Only changes across the selection boundary alter the deterministic list of winners.

The green curve counts those changes across the population. It does not measure how positively any particular individual stood out. Likewise, global assortativity describes the partition of the whole population. One unusual player on a uniform team can be either above or below his peers. Knowing the global sorting index cannot settle which situation he faces.

Keep this distinction visible when reading §§4.4.1–4.4.4. Equation (4.10) uses the full-group mean. Substituting the LOO performance mean into SCORE and setting $\lambda=1$ would produce the signed gap exactly. Equation (4.15) instead uses shared roster pressure. The example above is a conceptual comparison, with no change to the chapter's specification or the green-curve runs. See also [Appendix 4A.5 in the working draft](../../5-Manuscript/04_Model/drafts/Ch4_Model_Shared_Working_Draft.docx).

**Question to preserve for later.** When people perform equally well, does their opportunity to earn favorable recognition depend on their advantage over the average peer, on how many credible contenders surround them, or on both? At fixed own performance, the signed gap and peer mean carry the same information with the direction reversed. Before claiming a separate mechanism, look for cases with the same own performance and peer mean but different distributions of teammate performance. Keep opportunity to perform, measured performance, recognition and advancement distinct. This discussion alone establishes no effect on recognition or real selection outcomes.

**Walkthrough bookmark.** We paused after dot 16. Resume at dot 17 on the [green curve](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/sorting_and_overlap.png).

## Local congestion and the meaning of lambda

**17 December 2026 · Discussion before returning to green dot 17.** Charles clarified a premise he and Alex have held throughout the project.

> I think Alex and I have always seen congestion only as a local phenomenon

**Congestion is local. Its consequences can travel with the individual.** A senior rater can shape the record that a promotion board later sees. A coach can shape how much time a player has to build a record. Neither later decision-maker has to apply a separate penalty for the strength of the individual's peers for those earlier decisions to matter.

### Why the Army example changed the conversation

Charles recalled a wide range of talent inside Army units. A very good captain could stand out in one unit and have a much harder time earning the same recognition in a prestigious unit with more strong competitors. Even within one unit, the officers who compete for a particular senior rater's strongest assessments matter. The unit's reputation and average performance alone cannot tell us who those officers are.

Imagine 30 captains who all have the same underlying ability, 1.5. In Charles's thought experiment, the 25 spread across less competitive settings all receive a “gold star,” or highest senior-rater assessment. In the more competitive setting, only one of five receives it. Reading the two illustrative peer means as 1.0 and 1.2, the corresponding signed gaps are +0.5 and +0.3 if the means exclude the focal captain. Both captains stand above their peers' average. Neither average tells us how many other strong contenders are nearby or who gets a top rating. The gold stars are assumed outcomes for the example. They are neither observed frequencies nor consequences we can derive from the two means.

Follow one captain who missed the top rating. His ability in the example never changed. Once the report closes, the result can enter his evaluation history. Anyone considering him for promotion later can see a different record from that of an equally able captain elsewhere. **By the time we open the promotion spreadsheet, some of the local competition may already be in the individual performance column.**

### Is a coach allocating minutes doing the same thing?

Charles suggested that allocating playing time could reveal a coach's local assessment much as a senior rater's comparative judgment can reveal whom the rater distinguishes. The analogy is useful because both decisions distribute something scarce. The decisions create different kinds of information.

| Illustrative player | Minutes | Points | Points per minute |
|---|---:|---:|---:|
| A | 30 | 15 | 0.50 |
| B | 10 | 5 | 0.50 |

Minutes create an opportunity to perform. A player still has to score. A top rating records recognition of an officer's performance and potential. In this basketball example, dividing points by minutes gives the two players the same rate despite a threefold difference in opportunity and output. The minutes remain visible in the box score. A model using the rate alone cannot distinguish these two appearances.

The basketball fit uses **total season points divided by total season minutes**, standardized within season. The example illustrates the arithmetic. It does not change our analysis to a mean of game rates. Dividing by minutes removes the simple multiplication of rate by playing time. It cannot undo differences in role, opponents, game situations, opportunity to develop or uncertainty about a rate observed over few minutes. Minutes may also reflect injuries, tactics or a specialized role. Treating them as a pure ranking by the coach would require evidence.

**What does the draft decision reward?** Decision-makers could use scoring rate, total production, playing time, the strength of the roster, the role a player fills or projected potential. A scout might interpret ten minutes behind several exceptional teammates differently from ten minutes on another roster. We have not observed those judgments. We cannot assume that selectors use only the information in our performance column or that they penalize or compensate for a strong roster.

### Read the spreadsheet before interpreting the coefficient

| Question | Army | Basketball |
|---|---|---|
| Where is the local competition? | Among relevant contemporaneous captains in the senior-rating group | Among players on the team that season |
| What can be scarce locally? | Favorable recognition | Playing opportunities and a chance to stand out |
| What goes into the prior or own record? | Share of qualifying completed assessments receiving the highest rating | Season scoring rate, standardized within season |
| What later outcome are we trying to forecast? | Next top rating or promotion to major, in separate tests | Recorded draft selection |

Start with the simplified Chapter 4 score $S_i=A_i-\lambda C_i$. The pressure measure $C_i$ comes from the local group. For two people with equal starting scores, a pressure difference of 0.20 produces a score difference of $0.20\lambda$ in favor of the person under less pressure. Translating that gap into a change in advancement probability also requires SELECT, the other candidates and the available places.

1. **In the manufactured league we choose $\lambda$.** We give each person a fixed performance value before assigning teams. Setting $\lambda=1$ lets us observe what a specified adjustment does to the list of winners. It does not estimate the behavior of an actual board or scout.
2. **In the observed data we fit $\lambda$.** We ask how much additional downward adjustment for local pressure best fits the earlier outcomes given the individual record we supplied. Then we check whether that adjustment improves forecasts on later cases. The coefficient belongs to our scoring rule. It cannot by itself measure all the ways local competition affected the person before we saw the record.
3. **An Army officer's prior top-box share already reflects earlier recognition.** If we imposed a second penalty for the very same disadvantage and called both the total effect, we could count it twice. Including a candidate pressure term in a prediction test does not automatically double count anything. It asks whether pressure supplies additional information given what the record already contains.
4. **A basketball player's scoring rate leaves the volume of opportunity out of the starting score.** If one way local competition matters is through minutes, a rate alone cannot tell us how much opportunity was lost. A penalty fitted to draft outcomes cannot tell us whether minutes transmitted an effect, whether selectors accounted for roster strength, or whether a different peer measure would help.
5. **Compare questions before comparing numbers.** The Army and basketball performance scales differ, as do the decisions, pressure measures and selection environments. A larger numerical $\lambda$ in one fit would not by itself establish greater scarcity of distinction there.

### What the existing tests can tell us

**Army plan, still untested here.** Picture two captains who each have two top ratings on three completed reports. Freeze the information before the fourth report closes. Under [the existing Army prediction plan](20261217_Ch4_Army_Predictions_MOD-13.md), R1 asks whether local pressure helps forecast a top rating on the next assessment. A1 asks whether the same starting information helps forecast later Component 1 promotion to major. The fourth report stays out of both starting records. The plan fits penalties separately, holding the prior-record terms common across models. An additional signal for one outcome can coexist with little signal for the other. That pattern alone would not establish how much of a promotion effect passed through recognition.

**Basketball result already in hand.** In [the earlier prediction branch](Ch4-MODEL-01_fixed_rosters_and_selection.md), both the full-group and teammate-only pressure models selected the smallest allowed penalty, zero, at the chosen threshold and sharpness. Their forecasts for all 4,961 held-out players matched those from performance alone. The precise conclusion is that these pressure penalties added no predictive gain in that test. We cannot infer that local competition was absent or that dividing by minutes caused the zero.

### What to preserve for the writing pass

**Ask what has already happened to the person before the model reads the first column.** Keep the progression from opportunity to performance to recognition to advancement visible. The Army and basketball examples enter that progression at different points. The scarcity of positive distinction can affect an individual's record before any later selector sees it.

This entry records an interpretation and questions for later investigation. No new fit, change of performance measure, amendment to the Army predictions or manuscript edit was made. The green-curve walkthrough remains paused after dot 16.

## What if we reward positive distinction as well as subtracting roster pressure?

**17 December 2026 · Charles's proposed score · Observed basketball outcomes.** We paused before dot 17 to try a different question. Player 81 can stand above his teammates even when the roster as a whole contains many contenders. What do the actual draft rates look like if we give him credit for that advantage while still subtracting pressure? A player below his teammate average receives a downward adjustment from both terms.

$$
S_i=A_i-\lambda\left[C_j-(A_i-C_{\mathrm{LOO},i})\right]
=(1+\lambda)A_i-\lambda(C_j+C_{\mathrm{LOO},i}).
$$

**Read the spreadsheet from left to right.** We started with the same 22,795 final eligible college players and 615 recorded NBA selections from 2009–2021. We used all 54,582 eligible team-season rows to build their environments. The column A_i is season points per minute standardized within season. C_j averages competitive relevance over the entire team, including the player. C_LOO_raw averages the performances of the other players on that team in that season. The column minus_mean is the player's signed advantage. S_i is Charles's original expression and S_i_expanded is his rearrangement. They agree to rounding precision.

**Why calculate the peer mean again?** The saved poolq_loo values match the peer means after capping at the 1st and 99th percentiles. Restoring the literal mean changes that input for 482 final-season players, including five recorded draftees. We kept the original column and independently checked every new peer mean by removing the player and averaging his teammates.

**What we observed.** Keep the walkthrough settings of $\lambda=1$, $\theta=0$, $\gamma=2$. Order players by the new score and divide them into 16 equal-count groups following the canonical naïve figure. The top group contained 212 recorded selections among 1,424 players (14.89%). Ranking by own performance alone put 228 selections in the top group of the same size (16.01%). Switching to the earlier fixed-roster threshold of 1.438 with the new formula put 214 selections there (15.03%). The player lists change as the scores change. The outcomes stay fixed. The top-group comparison describes ranking at one cutoff. No penalty was fitted, no draft was simulated and no held-out improvement was tested.

**Reading caution.** With $\lambda=1$, own performance enters twice. Roster pressure and the teammate mean have different scales. An upward curve alone cannot establish that either peer term adds predictive information. The equal-width plot preserves score distances and shows the sparse upper tail, including an empty interval and a final interval with just one player.

![Observed draft share in 16 groups ranked by Charles's proposed score](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/S_i_Q16.png)

[Player scores](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/MBB_player_scores.csv) · [Group counts and Wilson intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/S_i_Q16.csv) · [Equal-width plot](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/S_i_EW16.png) · [Earlier threshold](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/S_i_p90_Q16.png) · [Settings and input fingerprints](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/settings.json) · [Calculate](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/score.py) · [Plot](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/plot.py) · [Verify](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/verify.py)


### Corrected horizontal axis • Draft share by the adjustment alone

Charles wanted to see how the observed draft share varies with the adjustment itself. The earlier plot used the entire selection score. For this plot we remove the leading own-performance term and the multiplier λ. The horizontal variable is $X_i=-[C_j-(A_i-C_{\mathrm{LOO},i})]$. The inner difference compares the player with his other teammates on the same team that season. The full roster contributes to pressure at θ = 0 and γ = 2. Zero means that the player's advantage over his teammates equals the roster pressure on these scales.

We regrouped the same 22,795 players by X and counted the same 615 observed selections. Each dot sits at the median X of its group. In the highest of 16 equal-count groups, 191 of 1,424 players were drafted (13.41%). Own performance still enters the inner difference, so the rising curve alone cannot establish whether peer information improves prediction.

![Observed draft share by the adjustment alone](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_Q16.png)

[Player file with X_adjustment](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/MBB_player_adjustments.csv) · [Counts and Wilson intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_Q16.csv) · [Equal-width plot](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW16.png) · [Equal-width counts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW16.csv) · [Reproduce](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment.py)


### How far above or below his teammates did each player score?

We removed roster pressure from the horizontal axis to see what the performance gap alone shows. For each player, $A_i-C_{\mathrm{LOO},i}$ subtracts the average standardized scoring rate of his other eligible teammates that season from his own. Zero means he matched their average. We kept all 22,795 players and the same 615 observed draft selections.

The highest of 16 equal-count groups included 201 drafted players out of 1,424 (14.12%). Subtracting roster pressure in the previous plot put 191 draftees in the highest group (13.41%). The players in that group can change when we change the ranking. These counts describe how the two measures sorted the recorded outcomes. They cannot tell us whether roster pressure affected a draft decision.

![Draft share by own scoring rate minus the teammate mean](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/gap_Q16.png)

[Equal-width plot](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/gap_EW16.png) · [Group counts and Wilson intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/gap_Q16.csv) · [Player data](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/MBB_player_gap.csv) · [Reproduce](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/gap.py)


### Twelve equal-width bins for the adjustment

We changed only the number of equal-width bins from 16 to 12 to check the apparent downturn. With $-[C_j-(A_i-C_{\mathrm{LOO},i})]$ on the horizontal axis, the observed draft share reached 27 of 141 (19.15%) in bin 9. The next three bins contained 4 of 23, 1 of 6 and 0 of 1. The decline is visible, but only 30 players lie beyond bin 9 and the intervals are wide.

![Draft share in twelve equal-width bins](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW12.png)

[Bin counts and Wilson intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW12.csv) · [Reproduce](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW12.py) · [Original 16-bin plot](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW16.png)


### Ten and eight equal-width bins for the adjustment

Does the apparent decline survive moving the bin boundaries? We kept the same adjustment $-[C_j-(A_i-C_{\mathrm{LOO},i})]$, the same horizontal range, and all 22,795 players and 615 draft selections. We verified that each eight-bin count equals the sum of its two corresponding 16-bin counts for both players and selections.

With ten bins, the share rises from 14 of 67 (20.90%) to 3 of 13 (23.08%). With eight bins, it falls from 67 of 351 (19.09%) to 5 of 29 (17.24%). In both plots the last bin contains the same single player with no recorded selection. The rise through the more populated bins persists. The direction just before the last bin depends on where the boundaries fall, so we cannot draw a reliable conclusion about a downturn.

![Ten equal-width bins](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW10.png)

![Eight equal-width bins](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW8.png)

[Ten-bin counts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW10.csv) · [Eight-bin counts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW8.csv) · [Reproduce](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_signed_score/adjustment_EW10_EW8.py)


## 18 December 2026 · What to take to Alex and what to test in Vantage

[One-page discussion brief with the two selection curves](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261218_Alex/output/pdf/Ch4_Alex.pdf) · [Simulation results](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/results.csv) · [Endpoint comparisons](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/endpoint_tests.csv) · [Threshold check](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/prediction_check.csv)

**The magnitude of roster pressure and the consequences of roster pressure are two different things.** Start with the 81st and 82nd people. An equal penalty leaves their order intact. A difference in penalties larger than the leader’s advantage can reverse them. To change the list, a reversal must also cross the selection boundary. In our simulation, intermediate sorting gave comparable candidates room to face very different pressures. Sorting and overlap varied together, so we have yet to isolate their separate contributions.

- **What rose and fell?** The fraction of places changing hands when we added pressure. The horizontal axis was sorting across teams. With 81 places and the median threshold, the highest-score rule changed 6.5 names on random teams, 11.5 at the intermediate setting chosen in the search and zero at complete sorting, on average. An intermediate setting beat both endpoints at all nine capacities. Under a weighted draw at temperature 0.7, about 10 places still changed hands at complete sorting. Score differences can shrink while rank order holds.
- **What could we anticipate?** Capacity locates the last place. The teammates of people near it helped locate a contender threshold that produced nearly as much turnover as a full search. At 81 places under highest-score selection, mean turnover in fresh trials was 13.45% using the teammate rule, 13.48% using the search and 9.83% using the capacity percentile. These are averages across 21 sorting settings. We have not demonstrated that the rule recovers a unique threshold or predicts actual winners.
- **What did the last basketball plots settle?** The upward or downward direction between the last two populated groups before the single-player bin changed with the bin boundaries. This weakens the case for an empirical downturn on that axis. The simulation asks a different question. We should keep the two figures and their claims separate.
- **What made us return to Army?** Distinction has a direction. A very good performer can be above average on one roster and below average on another. A captain’s top-box history may already carry the consequences of local competition for recognition. Basketball points per minute measures scoring rate and leaves the volume of playing opportunity out. A fitted penalty of zero in the earlier basketball prediction test cannot tell us whether either local process occurred.

### CODA follow-up in Vantage · Exploratory and pending

The [original Army figure](../re_entry/HEROs_and_PASSes/army_sandbox/ARMY_G1_pool_minus_mean_fwd_cif_b8.png) and [AWS copy](../re_entry/HEROs_and_PASSes/army_sandbox/aws_originals/cr_z_pool_minus_mean_fw_none_b8_ew_noOER_2002-2022_cif_bars.png) are identical. The historical x-axis standardized the difference between the officer’s own top-box share and the leave-one-out mean for the other captains. The top and bottom panels show final cumulative incidence of promotion and attrition. The historical downturn alone cannot show how much roster pressure a captain faced.

1. **Recover the reference result.** Trace the March configuration, eligibility, last-row convention, group membership, observation times and event coding. Reproduce the eight equal-width bins and both competing-risk curves. Check counts and cut points against the archived output. If the original run is unavailable, label a reconstruction and document differences. [CODA’s audit](../../5-Manuscript/04_Model/notes/20261018_Ch4_CODA_Response_NVector_Army_LOO_Questions.md)
2. **Check the senior-rater groups before computing pressure.** Verify that captains actually shared the rating assignment in time. Check for a senior rater moving between jobs. Keep the old replication separate from corrected groups. Retain the same eligible officers, timing and outcome methods across the following three displays. Document any loss of cases and repeat the baseline on that common sample.
3. **Make three plots.** Let $D_i=A_i-C_{\mathrm{LOO},i}$ be the signed difference in top-box shares. Let $C_j$ be the full group’s average competitive relevance, including the officer. Show (a) signed distinction, (b) pressure, and (c) Charles’s proposed $-[C_j-(A_i-C_{\mathrm{LOO},i})]$. Keep the leading negative sign so more favorable values lie to the right. Do not add another own-performance term. Before plotting, record the common performance scale, threshold, sharpness and relative weight. Do not silently subtract unscaled pressure from the archived z-score. Even with both components on a 0-to-1 input scale, a unit weight is a modeling choice. Show each component alongside the combination because both use information from the same group.
4. **Show the evidence behind each bar.** Give boundaries, officers, events, follow-up and uncertainty at a common supported time. Check sensitivity to moving bin boundaries. Keep officer-level data inside Vantage. Do not choose parameters by how closely a curve resembles an inverted U.
5. **Keep the prospective tests separate.** Follow the existing [MOD-13 prediction plan](20261217_Ch4_Army_Predictions_MOD-13.md) and run recovery on verified groups before fitting actual outcomes. Holding prior records comparable, does pressure help forecast the next top rating, later promotion to major, or both? A difference in predictive value would motivate further work on when recognition occurs. It would not establish a causal pathway.

No new Army outcomes were analyzed. This note leaves the dated predictions, dissertation scope and Word drafts unchanged.


## Reading the two green curves together

**18 December 2026 · The right-hand plot and the scarcity of positive distinction**

[Talking points for Alex, page 2](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261218_Alex/output/pdf/Ch4_Alex_Talking_Points.pdf) · [Original two-panel figure](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/sorting_and_overlap.png) · [Team examples](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/team_intervals.png) · [Measurements](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/results.csv)

**What surprised us.** Moving from random teams to intermediate sorting, fewer teams spanned the performances of people competing for the last place. Yet roster pressure changed more winners. The key question is whether two people close enough to trade places can face sufficiently different competition for the difference to matter.

![Share of places changing hands on the left and the number of other team ranges covering a player’s performance on the right](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/sorting_and_overlap.png)

### 1. What question does the right-hand plot answer?

Start with the same 3,000 simulated players, 250 teams of 12 and 81 places. We had two related ideas in mind.

- **Assortativity.** How strongly do players of similar ability tend to end up together? On both horizontal axes, realized sorting measures the share of performance variation that lies between teams. Random teams of 12 still differ by chance, so the first point is about 0.08. At the far right, the strongest 12 form one team, the next 12 another, and so on.
- **Talent interval overlap.** Each team has a range running from its lowest to its highest performance. Pick one player. **How many of the other 249 teams have a range that includes this player’s performance?** That count is what we average on the right. It can run from 0 to 249.

The left plot asks how many of the 81 places changed hands when we added pressure. Its vertical axis is a percentage. The right plot asks where else a given performance falls within a team’s range. Its vertical axis is a count of teams. To compare the plots, choose the same sorting value and the same color on both sides.

### 2. A basketball player on Team A

Suppose a basketball player on Team A has a performance of $A_i=1.5$. Leave his own team out. For each other team, find the lowest and highest individual performance. Here are six imaginary teams.

| Other team | Lowest | Highest | Does the interval include 1.5? |
|---|---:|---:|:---:|
| Team B | −1.2 | 2.1 | Yes |
| Team C | −0.8 | 1.7 | Yes |
| Team D | −1.4 | 1.3 | No |
| Team E | 1.6 | 2.5 | No |
| Team F | 0.2 | 1.9 | Yes |
| Team G | 0.8 | 1.6 | Yes |

Four of these six teams count. The highest scorer on Team D falls short of 1.5. Even the lowest scorer on Team E exceeds 1.5. Neither range covers our player. A team with players at 1.0 and 1.8 counts even if no one scores exactly 1.5.

Repeat the exercise across all 249 other teams. Suppose 87 teams qualify. Write 87 next to the player’s name on Team A. This illustrative number is one player’s contribution to the average. It tells us how many ranges cover him. It cannot tell us whether any team has a near-identical player, would recruit him or would recognize him. Counting pairs of teams whose ranges intersect anywhere would answer a different question.

### 3. Start with the dashed blue line

Do the same calculation for every player. Average over all 3,000 players, then over the 600 independent check trials at each sorting setting.

With random teams, the average player’s performance lies within the ranges of **210.7 other teams**, about 211. Most teams bring together a broad spectrum of ability. As we group more similar players together, the ranges get narrower. At complete sorting, the teams occupy disjoint intervals. The count is zero for everyone.

### 4. Why is the first green dot so much lower?

We care particularly about people competing for the last advancement opportunity. Start with the list based on performance alone, before applying pressure. Under the highest-score rule, select the top 81.

| Performance rank | Position in the original selection |
|---|---|
| 72 through 81 | Last 10 who won a place |
| 82 through 91 | First 10 who missed out |

Repeat the team-count exercise for just these 20 people. Their average performance is about 1.93 standard deviations above the population mean. Most random teams have no player that strong, so their ranges often end below these players’ performances. That explains why the green line starts at **69.3 other teams**, well below the all-player average of 210.7. The unit is still teams per player.

### 5. Why does the orange line start higher?

First draw the winners without pressure, using the weighted selection rule at temperature 0.7. Higher performers have better odds, and chance can change the order. Take the last 10 selected and the next 10 in that draw order. Use their underlying performances for the range calculation. The teams and the way we count overlap stay the same. The people near the cutoff can change.

Under random assignment the players around this boundary averaged about 1.24 standard deviations above the population mean, compared with 1.93 for the green group. The draw can bring more players from the middle of the distribution into the comparison. Many more team ranges cover those performances. The first orange point averages **156.5 other teams**.

At complete sorting the orange line on the right also reaches zero. On the left, the orange line still shows **12.26%** of places changing hands. Subtracting pressure can narrow score gaps and change the odds of selection even when the performance ranking survives. In each comparison we kept each person’s random draw fixed as we added pressure.

### 6. What the two green curves tell us together

Hold the contender threshold at the population median, sharpness at 2 and the pressure penalty coefficient at 1. Read the two green curves at the same three sorting settings. The pressure spread column comes from the saved trial results. It is the average within-trial standard deviation of the pressures facing the 20 players around the original cutoff.

| Assignment | Realized sorting | Other teams covering a player near the cutoff | Pressure spread near the cutoff | Share of places changing hands | Mean replacements out of 81 |
|---|---:|---:|---:|---:|---:|
| Random | 0.083 | 69.3 | 0.084 | 8.05% | 6.5 |
| Intermediate, marked setting | 0.413 | 49.8 | 0.131 | 14.25% | 11.5 |
| Complete | 0.999 | 0.0 | 0.001 | 0.00% | 0.0 |

**Overlap decreased, yet the consequences of congestion increased.** Between the first two rows, overlap fell from 69.3 to 49.8 other teams. The pressure facing people near the cutoff varied more, and the share of places changing hands rose by 6.20 percentage points. That is about five additional places out of 81. The marked setting came from 600 separate search trials. The high region is broad.

Two conditions appear to work together.

1. People close enough in performance to trade places must be able to find themselves in different competitive environments.
2. Those environments must differ enough in pressure for the extra penalty facing the stronger performer to outweigh that person’s initial advantage. To change who advances, the reversal must cross the selection boundary.

**Random teams.** Ranges overlap widely. Two players of comparable talent can readily play on different teams. But teams drawn from the same population tend to resemble one another on average, so the pressure differences around the cutoff are relatively modest.

**Complete sorting.** Teams differ sharply across the league. But players ranked 81st and 82nd are both on the team containing ranks 73 through 84. They face exactly the same full-group penalty. A large common penalty leaves their order intact. The 20 people around the cutoff span several teams, which is why their pressure spread can be tiny without being exactly zero. In these trials no one crossed the deterministic selection boundary at full sorting.

**Intermediate sorting.** Enough overlap remains for similarly talented players to face different teammates. Enough variation in roster pressure exists for those environments to change who wins the last place. This combination could explain why the highest-score rule produced the greatest turnover in the middle. One strong player may stand out positively on one team while an equally strong player blends in on another. Whether a decision-maker recognizes that difference is a separate empirical question.

**The magnitude of roster pressure and the consequences of roster pressure are two different things.** For two nearly tied candidates, the difference between their penalties can matter more than the size of either penalty alone.

**What remains to test.** We varied sorting and overlap together. We have evidence for an inverted U in simulated replacements under highest-score selection. The separate contribution of overlap remains open. Hold measured sorting approximately fixed and vary overlap around the cutoff. Also count replacements that can be paired within a prespecified performance distance without reusing people. Those checks would help establish whether similarly talented people facing different pressures account for the observed turnover. The weighted draw gives us a reason to ask that question separately for each selection rule.

[Original design](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/design.md) · [How we counted overlap and replacements](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/run.py) · [Endpoint checks](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261217_assortativity/endpoint_tests.csv) · [Talking points for Alex](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-02_threshold_capacity/20261218_Alex/output/pdf/Ch4_Alex_Talking_Points.pdf)

