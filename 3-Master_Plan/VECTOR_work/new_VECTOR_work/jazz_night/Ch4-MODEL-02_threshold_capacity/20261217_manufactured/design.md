# Chapter 4 exploration 02 — Does the threshold move when places become scarce?

**17 December 2026 · Ch4-MODEL-02 · Manufactured populations · §4.5.3, Equation (4.23)**

## Why we opened this branch

Charles asked whether we could get $K$ into the analysis instead of choosing a threshold to match it. Alex raised that question twice, first about the probability of selecting $K$ people and then beside our count of places changing hands. The [previous branch](../../../../../Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md) varied the number of places at a fixed threshold and varied the threshold at a fixed number of places. Neither experiment located the strongest effect at each capacity.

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
5. **Sweep independently.** Fill 50%, 40%, 30%, 20%, 10%, 5%, 2.7%, 2% and 1% of places relative to the population. Search from −3 to +3 in 0.05 standard deviation steps. Evaluate the exact empirical percentile benchmark separately. Use the first 1,500 repetitions to locate peaks and the remaining 500 to check them against the benchmark and a fixed median threshold. Use paired uncertainty estimates and show how broad the peaks are. Check for boundary maxima.

**Why this design can teach us something.** Under deterministic selection, a lower performer can overtake a higher one only if the difference in their penalties exceeds their performance gap. Since pressure lies between zero and one, a gap of at least $\lambda$ between ranks $K$ and $K+1$ rules out any replacement. Capacity determines where to look for close competitors. Roster composition determines whether their penalties differ enough to change the list. The experiment lets us observe these two forces together.

