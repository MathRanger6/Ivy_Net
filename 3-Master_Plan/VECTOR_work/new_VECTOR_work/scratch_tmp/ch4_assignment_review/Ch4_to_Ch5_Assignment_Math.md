# From Chapter 4 to Levine–Gates | Assignment and sorting

14 December 2026 · [Chapter 4 guide](Chapter_4_Desk_Guide.md) · [Chapter 5 planning document](../../05_Assignment/notes/Ch5_LG_Model_Exploration_for_Alex.docx)

This handoff preserves the mathematics behind Figure 4-6 for use in Chapter 5. Equation numbers below identify the earlier §4.6 in the tracked draft. Chapter 4 retains the six-player illustration, the distinction between assignment preference and realized sorting, and the two selection comparisons. Appendix 4A.6 retains the derivation of the random-assignment benchmark.

## Fixed roster sizes and one membership per player

The bipartite network links each of $N$ players to one of $J$ teams. Player $i$ has fixed performance $A_i$. Team $j$ has a positive integer capacity $n_j$, with $\sum_{j=1}^J n_j=N$ (former 4.28). Each player has one membership and each completed team has exactly $n_j$ members. The separate advancement rule awards $K$ places across teams.

## Assignment probabilities and updating the team mean

Draw a random order of the players. Before step $m$, team $j$ has $R_j(m)$ openings. Its centroid $T_j(m)$ is the mean performance of current members. An empty team uses the population mean $\bar A$ as a temporary reference. For arriving player $i$, the distance and similarity weight (former 4.29–4.30) are

$$
d_{ij}(m)=|A_i-T_j(m)|,\qquad w_{ij}(m)=\exp[-\rho d_{ij}(m)],\qquad \rho\ge0.
$$

Each remaining place carries the same weight within its team. Sum these weights for each team, then divide by their total over all teams (former 4.31).

$$
p_{ij}(m)=\frac{R_j(m)w_{ij}(m)}{\sum_{h=1}^J R_h(m)w_{ih}(m)}.
$$

A full team receives zero probability. At least one opening remains before each draw. At $\rho=0$ each remaining place is equally likely. Positive $\rho$ favors proximity in performance. The preference depends on the player characteristic and the current centroid. An existing membership contributes to the centroid and removes one opening. There is no additional reward for having already attracted more members.

Draw a team according to these probabilities and subtract one opening. For $q>0$ previous members the updated mean (former 4.32–4.33) is

$$
T_j^{new}=\frac{q T_j^{old}+A_i}{q+1}
=T_j^{old}+\frac{A_i-T_j^{old}}{q+1}.
$$

For $q=0$ the first arrival sets $T_j^{new}=A_i$ (former 4.34). The initial reference contributes no observation. The same gap moves a larger team's centroid less. Repeating the draw fills all teams exactly.

## Realized sorting

Let $g(i)$ be the team of player $i$ and $T_j$ its final mean. For positive total variation the fraction attributable to differences in team means (former 4.35–4.37) is

$$
H_{sort}=1-\frac{\sum_i(A_i-T_{g(i)})^2}{\sum_i(A_i-\bar A)^2}
=\frac{\sum_j n_j(T_j-\bar A)^2}{\sum_i(A_i-\bar A)^2}.
$$

For each player on team $j$, write $A_i-\bar A=(A_i-T_j)+(T_j-\bar A)$. On squaring and summing within the team, the cross term vanishes because $\sum_{i:g(i)=j}(A_i-T_j)=0$. Summing over teams gives

$$
\sum_i(A_i-\bar A)^2=\sum_i(A_i-T_{g(i)})^2+\sum_j n_j(T_j-\bar A)^2.
$$

The index runs from zero for equal team means to one for no within-team variation. It is undefined when all performances coincide. At zero similarity preference, uniform assignment to fixed nonempty teams gives $E[H_{sort}]=(J-1)/(N-1)$ (former 4.38, Appendix 4A.6). Even unequal capacities give this expectation. Individual draws vary around it.

## Checks against Figure 4-6 and the simulations

- At step 3, with two openings per team and $\rho=2$, P6 has distances 1.8 and 1.2. The probability of Group 2 is $1/(1+e^{-1.2})=0.7685$ to four decimal places. After P6 joins, the mean of +0.3 and +1.5 is +0.9.
- The finished teams have means −0.9 and +0.9. Total variation is 6.30. Between-team variation is 4.86, or 77.14%. Exchanging P1 and P6 gives means +0.1 and −0.1 and between-team variation 0.06, or 0.95%. This illustrative swap is separate from the simulation runs.
- In §4.7, switching pressure off and on uses identical memberships. Varying assignment preference uses paired arrival orders and random numbers. The [paired assignment code](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/code/rho005_v1/ASSORT_20260927_rho005_v1.py) fixes the threshold at the seasonal 99th percentile. The [scarcity comparison](../../../3-Master_Plan/VECTOR_work/new_VECTOR_work/assort_analysis/code/rho_scarcity_v1/ASSORT_20260927_rho_scarcity_v1.py) reuses the same pressure values at 50% and 1% selection.
