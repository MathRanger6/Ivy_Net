
## Fourth entry. Where the inverted U appeared

**17 December 2026 · Results.** With the highest scores winning, roster pressure changed the greatest share of winners at intermediate sorting. That held at all nine capacities. With weighted draws, turnover generally stayed high even when team ranges ceased to overlap. **The way we SELECT determines how much this particular form of overlap matters.**

### Start with the people

Imagine the 81st and 82nd performers among 3,000. Without a penalty, one would get the last place under deterministic selection and the other would just miss out. Their performances are very close. How different could their two teams be?

![Three roster assignments for exactly the same people](team_intervals.png)

Every horizontal line spans the weakest to strongest performance on one team. The orange lines cross the boundary between ranks 81 and 82. In the first independent check trial, 76 teams straddled this line under random assignment, 47 at the intermediate setting and one at complete sorting. One team can straddle the boundary even when no two team intervals intersect. This illustration uses the first check trial, while the results below average over all 600.

### Hold the number of places and the threshold fixed

![Replacements and talent interval coverage at 2.7 percent capacity](sorting_and_overlap.png)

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

![Replacement share across capacities, with fixed and separately chosen thresholds](capacity_comparison.png)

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

[Design](design.md) · [Settings](settings.json) · [Team overlap](overlap.csv) · [All 378 conditions](results.csv) · [Paired comparisons](endpoint_tests.csv) · [Prediction check](prediction_check.csv) · [Complete sorting follow-up](perfect_sort_check.csv) · [Illustrated rosters](example_teams.csv)

In the sports_net Python environment run [run.py](run.py), [analyze.py](analyze.py), [verify.py](verify.py), [endpoint.py](endpoint.py), [intervals.py](intervals.py) and [plot.py](plot.py) in that order. The twelve numbered data blocks preserve the trial counts. Use a fresh folder for new settings because the simulation resumes from existing blocks. Checks compared the overlap arithmetic against all pairs, pressure calculations against direct aggregation and counts against explicit winner sets. We verified all 378 result rows and 72 endpoint comparisons against the saved counts. At complete sorting with 150 or 30 deterministic places, every threshold yielded zero replacements. A first-grid value in those tied cases has no substantive meaning.

