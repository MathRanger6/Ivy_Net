# Now, let’s back way up

**Chapter 4 in plain English**  
Last updated 17 December 2026

## Performance, recognition and advancement

Our question started with two equally talented people in different surroundings. The basketball experiments have given us a reason to ask a second question. **When, exactly, does a person have to stand out?**

## 1. What were we trying to discover?

Imagine two equally talented basketball players. One plays alongside four exceptional teammates. The other plays alongside four fairly ordinary ones. Both score at about the same rate in the minutes they play. Could the first player have a harder time distinguishing himself sufficiently to advance?

That is the idea behind **scarcity of distinction**. An individual’s ability to distinguish himself may depend on the opportunities he receives, what he accomplishes with those opportunities, how his accomplishments differentiate him from his peers, and whether those accomplishments are recognized. The people around him may influence every one of these processes.

**In this experiment, however, we concentrate on a narrower part of the problem.** We take individual performance as given and investigate how the surrounding competitive environment influences an individual’s competitive standing and, ultimately, his chances of advancement.

> **If I already know how well you performed, can I improve my prediction of whether you will advance by knowing how strong your surrounding competitors are?**

Chapter 3 lets us compare people with similar measured performance in different peer environments. Chapter 4 asks how a proposed selection rule would produce those outcomes and how well it forecasts outcomes for people we left out of the fit.

The records let us distinguish three events.

| Stage | What happens? | What the records can show |
|---|---|---|
| **Performance** | What did the person do with the opportunity? | Basketball gives us minutes, points and scoring rate. Army ratings do not independently measure everything a captain accomplished. |
| **Recognition** | How was that work judged or rewarded? | We can see a captain’s next rating. We have no equivalent assessment by a scout before the draft. |
| **Advancement** | Did the person receive a scarce place? | We see an NBA draft pick or promotion to major in the Army’s active component. |

Opportunity matters before any of these comparisons. Ten points in five minutes are a real accomplishment. We cannot tell from that appearance what the player would have done with thirty minutes. A stronger roster could change his minutes, his role, the shots he takes and the attention he receives. By the time we compare scoring rates, part of the story may already have happened.

## 2. What did we build, and why?

We vary one feature at a time. **SCORE** assigns scores and **SELECT** awards places. A change in score can alter a player’s chances without changing who advances.

| Quantity | The question it answers |
|---|---|
| Threshold $\theta$ | At what performance level does a player’s contender weight reach ½? |
| Sharpness $\gamma$ | How fast does the weight rise near $\theta$? A larger $\gamma$ makes it rise faster. |
| Penalty $\lambda$ | How much does each unit of roster pressure reduce a player’s score? |
| Capacity $K$ | How many places are available? |
| Temperature $t_{\mathrm{sel}}$ | How strongly does SELECT favor higher scores? Higher temperatures leave more to chance without telling us why outcomes vary. |

**Who counts?** For each player $h$, we convert his scoring rate $A_h$ (points per minute standardized within season) into a contender weight $v_h$. On team $j$, $C_j$ averages those weights over all $n_j$ eligible players. Excluding player $i$ gives the leave-one-out (LOO) average $L_i$.

$$
v_h=\frac{1}{1+\exp[-\gamma(A_h-\theta)]}\qquad C_j=\frac{1}{n_j}\sum_{h\in j}v_h\qquad L_i=\frac{n_j C_j-v_i}{n_j-1}
$$

| SCORE | Selection score | Whose contender weights count? |
|---|---|---|
| M0 | $S_i=A_i$ | None. We use the player’s own scoring rate alone. |
| M1 | $S_i=A_i-\lambda C_j$ | All eligible players on the team, including player $i$. |
| M2 | $S_i=A_i-\lambda L_i$ | Only player $i$’s eligible teammates. |

With performance of 1.50 and pressure of 0.20, setting $\lambda=1$ gives a score of $1.50-1(0.20)=1.30$. At $\lambda=0$, the same player keeps his score of 1.50.

**SELECT.** Player $i$’s chance $p_i$ of winning the **next place** is his selection weight $w_i$ divided by the total weight of everyone still eligible across all teams ($R$). We remove the winner and repeat until we fill all $K$ places.

$$
w_i=\exp(S_i/t_{\mathrm{sel}})\qquad p_i=\frac{w_i}{\sum_{h\in R}w_h}
$$

## 3. Can we detect something we know exists?

We kept real scoring performances and real teammates because the way players cluster on actual teams affects how much we can learn. We manufactured the winners because that gave us something the actual draft cannot give us. **We knew which rule selected every list.** We could give the estimation procedure a list without revealing its rule and see whether it could recover the answer.

We ran 2,000 drafts under each rule. Each draft awarded 615 places among the same 22,795 players, about 2.7%. Temperature was 0.70. The two pressure rules used a penalty of one. We used separate drafts with no penalty to set a standard for detection. This helped us avoid mistaking ordinary variation for evidence of pressure.

| Draft rule | What we learned from the winners |
|---|---|
| No penalty | We correctly reported no detectable pressure in 1,899 of 2,000 drafts (94.95%). We raised 101 false alarms. |
| Full-group pressure | We detected **some** pressure in 1,068 of 2,000 drafts (53.4%). We identified the full group in 621. |
| Teammate-only pressure | We detected **some** pressure in 1,189 of 2,000 drafts (59.45%). We identified LOO in 665. |

Detecting pressure and identifying who counted toward it were two different achievements. We missed pressure in more than four out of ten drafts under **each** rule that actually used it. These are detection rates for this particular experiment. They do not give the probability that a real draft contains a hidden penalty.

Why was the signal so subtle? With players and random draws held fixed, adding either penalty changed who received about 16 of 615 places on average. Switching directly between the pressure rules changed about nine. Picture the player who lost the last place and the one who took it. Their outcomes changed completely. An investigator handed one list sees hundreds of names that would also have appeared under the other rule.

[See the classification figure and the counts behind it](../Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md#can-the-winners-reveal-which-pressure-rule-we-used).

## 4. What surprised us about temperature?

Could the model compensate for counting the wrong people by changing the penalty? We **told it a penalty was present** and asked it to choose between M1 and M2 for every such draft, even those it had missed. Each rule was equally common. Guessing would give 50% on average.

| What the model had to estimate | Correct choice |
|---|---:|
| Neither value, both supplied | 67.7% |
| Penalty strength alone | 67.7% |
| Temperature alone | 57.0% |
| Penalty strength and temperature together | 56.1% |

Estimating the penalty alone barely changed the result. **Allowing temperature to adjust made the two rules much harder to tell apart.** The simulated drafts themselves stayed the same throughout this check.

Consider two teammates. Full-group pressure subtracts the same amount from both, preserving their score gap. Under LOO the weaker scorer counts the stronger one among his rivals, while the stronger scorer counts the weaker one. That widens the gap. A higher temperature makes a wider gap less decisive. Two models can therefore assign similar chances of selection for different reasons.

This is an **identifiability** problem. Given the winners, how confidently can we tell which rule produced them? We learned where our method struggles. How NBA selectors weigh teammates remains open. [Temperature comparison](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/temperature_diagnostic.png).

## 5. What happened when we used actual draft outcomes?

Here we let earlier players teach us the relationship and asked whether it helped with later players. We kept one final eligible college season per player from the original 2009–2021 college records. Scoring rate was total season points divided by total season minutes, standardized within season. We used the extended draft lookup through 2025 and counted recorded selections from the final season’s year through four years later.

| Purpose | Final observed seasons | Players | Recorded selections |
|---|---|---:|---:|
| Fit on earlier players | 2009–2013 | 7,423 | 235 |
| Evaluate later forecasts | 2018–2020 | 4,961 | 150 |
| Check the file boundary | 2021 | 4,272 | 123 |

Training follow-up ended in 2017. We treated 2021 separately because the file can end before a player’s college career does. The earlier draft rate implied 157 places across the main test cohorts. We observed 150. These are forecasts of eventual selections grouped by college season. The 615 places in the simulation came from the older, pooled sample.

**Did the predictions mean anything?** Among the 932 later players above the training population’s 80th percentile in scoring rate, we forecast about 108 draft selections and observed 107. That is encouraging agreement for a group. Getting the total right leaves open whether we correctly distinguished the individuals who would be drafted.

We also compared each player’s predicted probability with his eventual yes-or-no outcome. The Brier score averages the squared errors. A smaller value means better probability forecasts. Giving everybody the earlier draft rate of 3.17% produced a Brier score of 0.029324. Using own scoring gave 0.028329, about **3.4% less error** overall. It helped in 2019 and 2020 and hurt in 2018. The estimated gain was 0.000995, with a 95% interval from −0.000855 to +0.003002 when we resampled schools. That interval includes zero. The group result is encouraging, and the size of the broader forecasting advantage remains uncertain. [Additional baseline check](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/baseline_check.json) · [Calculation](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/baseline_check.py).

**Did pressure improve the predictions?** No. Both penalty models chose zero and estimated the same temperature as M0 (0.8103). Leaving each player out changed **all 4,961 pressure values** and **none of the 4,961 predicted probabilities**. Different players still had different chances. For any one player, all three forecasts agreed. In the [actual 12-player example](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/worked_example.json), pressure fell from 0.138 to 0.112 and his predicted chance stayed at 6.81%.

The earlier data favored a bonus for stronger teammates at a given scoring rate. Zero was the smallest penalty allowed. Letting the model give a bonus made the later predictions slightly worse on average under both definitions, with both uncertainty intervals spanning a tie. The exact tie in the penalty models follows from multiplying pressure by zero. It requires no temperature compensation.

We checked LOO on the same test players we had already examined. That makes it a sensitivity check. The [three-model record](../Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md#does-leaving-the-player-out-improve-draft-predictions) includes the figure, uncertainty and separate 2021 results.

## 6. What does zero leave open?

- **There may be little or no additional disadvantage here.** Selectors may recognize strong players across a wide range of teams. We have to take the lack of predictive improvement seriously.
- **There may be an effect we have difficulty detecting.** Our simulations show how that can happen. They cannot establish that it happened in this historical sample.
- **We may be looking too late.** A crowded roster may already have shaped opportunities, performance and visibility. Knowing the resulting scoring rate may leave little additional information for a team average to contribute.

The model did not establish a causal peer effect. Nor did it discover the threshold at which pressure begins. We set the threshold at the 90th percentile of training performance and fixed sharpness at two. Changing those settings until these same test players give a preferred answer would leave us needing a fresh test.

## 7. Why the Army gives us a second question

Imagine two captains entering company command with comparable prior evaluation histories. One joins an unusually strong group of captains. The other joins a more ordinary group. We predict that the captain among stronger peers is less likely to receive the highest assessment on his **next** Officer Evaluation Report. Separately, we predict he is less likely to **pin on major** within the follow-up period. Either prediction could be wrong.

An evaluation is recognition of work already done. It then becomes part of the record available for an advancement decision. In basketball we observed a scoring rate and a draft decision. In the Army we may be able to observe that intervening act of recognition as well.

Suppose pressure predicts the next rating and adds little to a later promotion forecast once the new rating is already in the record. That pattern would be consistent with competition shaping the record as it forms. To examine that possibility, first forecast both outcomes from the same earlier date. Only then ask, in a separate later forecast, how much information remains once the new rating is known. Comparing two estimates at different stages cannot by itself prove how the effect traveled.

## 8. What belongs in Chapter 4?

We have built a mechanism, traced how changing its parameters can cost someone a place, shown when recovering that mechanism is difficult, isolated the role of temperature and tested forecasts on real outcomes. Those results belong in the dissertation even though neither penalty improved the basketball forecasts. The empirical location of $\theta$ and the presence of a predictive pressure penalty remain open.

**The question to carry forward is when distinction becomes scarce.** Is it when a person gets the chance to demonstrate performance, when someone recognizes it, or when a scarce advancement place is awarded? The [two Army predictions](../Branch_Documents/20261217_Ch4_Army_Predictions_MOD-13.md) address the second and third stages. The captain’s prior rating history remains a record of earlier recognition. It cannot independently measure every aspect of performance.
