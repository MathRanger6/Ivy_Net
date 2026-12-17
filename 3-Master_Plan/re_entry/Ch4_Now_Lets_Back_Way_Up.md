# Now, let’s back way up

**Chapter 4 in plain English**  
Last updated 17 December 2026

## 1. What were we trying to discover?

Imagine two equally talented college basketball players who score at the same rate when they play. On one team, that scoring rate makes a player stand out. On the other, four teammates score just as well. Does the player on the second team have a harder time getting drafted?

We call the difficulty of standing out among other strong performers **scarcity of distinction**. At what point on the way to the draft might that difficulty change a player’s prospects?

To follow a player from the bench to the draft, we need to distinguish four things. College box scores tell us how long he played and how many points he scored. NBA draft records tell us whether a team selected him. Between those observations lies a judgment we cannot see directly.

| Stage | What are we asking? | What can we observe in basketball? |
| --- | --- | --- |
| Opportunity | What chance did he get to show what he could do? | Minutes on the court give us one measure of opportunity. |
| Performance | What did he do with that opportunity? | We can calculate his points per minute from his points and playing time. |
| Recognition | Did his performance distinguish him in the eyes of a scout? | We have no individual scouting assessments for these players. |
| Advancement | Did he get one of the available places? | We can check whether an NBA team drafted him. |

**Suppose a player scores ten points in five minutes.** He delivered when he got the chance. We know what he did in those five minutes. We cannot tell from that game whether he could sustain that rate for thirty minutes, why he played only five, or what a scout made of his performance.

His teammates may already have influenced how often he got on the court and which shots he took. For this study we take his recorded scoring rate as given.

In Chapter 3 we compared draft rates among players who scored at similar rates on teams of different strengths. In Chapter 4 we compare two ways of forecasting a player’s draft chances. One uses his scoring rate alone. The other also uses the scoring rates of his teammates.

> **If I already know how well you performed, can I improve my prediction of whether you will advance by knowing how strong your surrounding competitors are?**

## 2. What did we build, and why?

How could two equally productive players have different chances in the same draft? We start with scoring alone and then try two ways to account for teammates. That gives us three versions of the same model.

**SCORE** determines each player’s standing. **SELECT** uses those scores to award a limited number of places across all teams. We use the same selection procedure in all three versions.

We divide each player’s total season points by his total season minutes. A standardized rate of 1.5 means he scored 1.5 standard deviations above the season average.

Each player gets a weight between zero and one. A stronger scorer counts more as a contender. We call the average weight on a team **roster pressure**. The five settings below govern how the model works.

| Quantity | The question it answers |
| --- | --- |
| Threshold θ | At what scoring rate does a player count as half a contender? |
| Sharpness γ | How quickly does the weight rise near that threshold? |
| Penalty λ | How much does roster pressure lower a player’s score? |
| Capacity K | How many places can SELECT award? |
| Temperature $t_{\mathrm{sel}}$ | How strongly does a score advantage favor a player? |

**Roster pressure.** Player $h$ with standardized scoring rate $A_h$ receives weight $v_h$. On team $j$, $C_j$ averages those weights over all $n_j$ eligible players. Excluding player $i$ gives the leave-one-out (LOO) average $L_i$.

$$
v_h=\frac{1}{1+\exp[-\gamma(A_h-\theta)]}\qquad C_j=\frac{1}{n_j}\sum_{h\in j}v_h\qquad L_i=\frac{n_j C_j-v_i}{n_j-1}
$$

M0 ignores pressure. M1 includes the player in the team average. M2 leaves him out.

| SCORE | Selection score | Whose contender weights count? |
| --- | --- | --- |
| M0 | $S_i=A_i$ | None. We use the player’s own scoring rate alone. |
| M1 | $S_i=A_i-\lambda C_j$ | All eligible players on the team, including player $i$. |
| M2 | $S_i=A_i-\lambda L_i$ | Only player $i$’s eligible teammates. |

With performance of 1.50 and pressure of 0.20, $\lambda=1$ gives a score of $1.50-1(0.20)=1.30$. At $\lambda=0$, the same player keeps his score of 1.50.

**SELECT.** Player $i$’s chance $p_i$ of winning the **next place** is his selection weight $w_i$ divided by the total weight of everyone still eligible across all teams ($R$). We remove the winner and repeat until we fill all K places.

$$
w_i=\exp(S_i/t_{\mathrm{sel}})\qquad p_i=\frac{w_i}{\sum_{h\in R}w_h}
$$

At higher temperatures, a score advantage counts for less. Chance plays a larger role. Could we tell from the winners alone whether roster pressure mattered?

## 3. Can we detect something we know exists?

Suppose we find no sign of a roster penalty in the NBA draft. Would that mean the penalty was absent? To find out how easily we could miss one, we first needed a draft in which we knew the answer.

> **We kept the real players and their real teammates. We chose the rule ourselves and used it to generate the winners. Then we hid the rule and tried to recover it.**

**Why keep the real teams?** If strong scorers tend to play together, a player’s scoring rate already tells us something about his teammates. Inventing teams could make the two influences easier to separate than they are in college basketball.

**Step 1. Set up the competition.** We used 22,795 players from 2009–2021, each in his final eligible season. Each competed once. His roster included eligible teammates who finished college later. We kept the 615 places (2.7%) from Chapter 3 and set aside the real winners.

**Step 2. Make the lists.** We ran 2,000 drafts under each rule. M0 used scoring alone. M1 and M2 imposed a penalty of λ = 1. We used a temperature of 0.70 throughout. That gave us 6,000 lists, each with 615 names.

**Step 3. Work backward.** We gave the computer one list at a time, along with every player’s scoring rate and roster. We **fitted** each rule by finding the settings that made that exact list most likely, regardless of draft order. This method is called **maximum likelihood estimation**.

We estimated temperature for every rule and λ for M1 and M2. To keep the definition of a contender fixed, we used the 90th percentile for θ and 2 for γ throughout.

**Step 4. Check the answer.** A pressure rule had to explain the list sufficiently better than M0. We set that standard using separate M0 drafts, aiming for a false alarm about 5% of the time. When a penalty cleared that standard, we chose the better-fitting pressure rule.

| Draft rule | What we inferred from 2,000 lists per rule |
| --- | --- |
| M0  Scoring alone | We reported no penalty 1,899 times and raised 101 false alarms. |
| M1  Full team | We detected pressure 1,068 times (53.4%). We correctly identified M1 in 621 of those cases. |
| M2  Teammates | We detected pressure 1,189 times (59.45%). We correctly identified M2 in 665 of those cases. |

Fitting M1 to the M1 lists gave median estimates of 1.01 for λ and 0.70 for temperature, close to the values we used. Yet the middle 80% of the penalty estimates ranged from 0.28 to 1.75. One list could mislead us.

**We missed a penalty we had deliberately imposed in more than four out of ten drafts under each pressure rule.** Even when we detected it, we often chose the wrong rule. Why were the two rules so hard to tell apart?

[See which rule we chose for each kind of simulated draft.](../Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md#can-the-winners-reveal-which-pressure-rule-we-used)

## 4. What surprised us about temperature?

Picture two lists of 615 names with 606 names in common. That is roughly how similar the M1 and M2 drafts were. We replayed each draft with the same players and the same lucky or unlucky breaks. Adding either penalty changed who got about 16 places on average. Switching between M1 and M2 changed about nine.

The choice of rule can decide a player’s future and still leave few clues for someone trying to infer the rule from the list.

**What if we told the computer that pressure mattered?**

We took the same 4,000 drafts generated with pressure, 2,000 under each rule. We gave the computer all 615 names on each list and ruled out M0. Its only question was **which rule produced this list, M1 or M2?**

Each list counted as one question. A fair coin would get about 2,000 of those 4,000 questions right (50%). We expected the computer to have trouble if it could adjust λ to compensate for counting the wrong people. We tested that idea by changing what we told it about the two settings.

| What the model had to estimate | Correct rule identifications |
| --- | --- |
| Neither. We supplied λ and temperature. | 67.7% |
| Only the penalty, λ | 67.7% |
| Only the temperature | 57.0% |
| Both λ and temperature | 56.1% |

We gave half credit when both rules explained a list equally well.

With both settings supplied, the computer identified the rule for **2,706 of 4,000 drafts**. Asking it to estimate λ alone barely changed the result. Asking it to estimate temperature alone cost almost 11 percentage points.

**How could temperature disguise the difference?**

Consider two teammates who score at different rates. M1 subtracts the same penalty from each, so their score gap stays the same. Under M2 the weaker scorer counts the stronger one as a rival. The stronger scorer leaves himself out and counts the weaker one. A positive penalty widens the gap between them.

A higher temperature can make that wider gap count for about as much as the original, narrower gap. When M1 generated the winners at 0.700 and we fitted M2, the median temperature rose to 0.717. When M2 generated the winners at 0.700 and we fitted M1, it fell to 0.682. These estimates come from fitting both settings together.

Two rules can give players similar chances for different reasons. This is an **identifiability problem**. Even if we cannot tell which rule produced the winners, could one of those rules still help us forecast a real draft?

[See how the temperature estimates shifted under the competing rules.](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/temperature_diagnostic.png)

## 5. What happened when we used actual draft outcomes?

> **Once we knew a player’s scoring rate, adding either roster penalty left his predicted chance of being drafted unchanged. This happened for every one of the 4,961 players we tested.**

We used the known outcomes of earlier players to fit each model. We then froze those settings and forecast the chances of later players without using their outcomes.

**Who counted as drafted?**

We used one final eligible college season per player from the 2009–2021 records. We extended the draft records through 2025 so we could look for a selection in the year of that season or any of the next four years. For a player who finished in 2013, we checked drafts through 2017.

| Purpose | Final season | Players | Drafted |
| --- | --- | --- | --- |
| Estimate the settings | 2009–2013 | 7,423 | 235 |
| Test the forecasts | 2018–2020 | 4,961 | 150 |
| Check the last year separately | 2021 | 4,272 | 123 |

The first group’s follow-up ended in 2017, so we began the test with 2018. We kept 2021 separate because the college file ends there. For a returning player, the last season we see could be well before his last college game.

**What did we learn from the 235 known selections?**

We gave the computer the performances and rosters of all 7,423 players and identified the 235 who were drafted. We held the number drafted from each college season fixed. We used maximum likelihood estimation, just as in §3, to find the settings that made those particular selections most likely across all five seasons.

We set the threshold at the earlier players’ 90th percentile and kept sharpness at 2. We let temperature vary under every rule. Under M1 and M2 we allowed pressure to lower a score or leave it unchanged.

**Both pressure rules chose λ = 0.** Among the penalties we allowed, any positive penalty made the observed selections harder to explain. All three rules settled on a temperature of 0.8103.

**How did we forecast the later players’ chances?**

The earlier draft rate of 3.17% gave us 157 places across the three later seasons after rounding each season separately. For each player we simulated the competition for those places 10,000 times. We averaged his chances of winning a place across those simulations.

Consider [one player on a 12-player team](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/worked_example.json). His pressure fell from 0.138 to 0.112 when we left him out. Multiplying either value by zero subtracts nothing from his score. His forecast stayed at **6.81%**. Other players had different chances, but each player got the same forecast under all three rules.

**How useful were those forecasts?**

Three models can agree and still give poor forecasts. We therefore asked how much we gained by knowing a player’s own scoring rate in the first place.

The earlier draft rate led us to expect 157 selections. We observed 150. That comparison tells us how well we anticipated the number of available places. It tells us little about which players were likely to fill them.

**Did we get the stronger scorers right as a group?** Among the 4,961 later players, 932 scored above the earlier group’s 80th percentile. Adding up their chances gave us about 108 expected selections. We observed 107. We could still have given high chances to the wrong players.

**Did we do better player by player?** We compared each forecast with the outcome, coded 1 for drafted and 0 otherwise. We squared each difference and averaged across players. This is the **Brier score**. Smaller errors give a lower score.

**Brier scores.** Give everyone the earlier draft rate of 3.17% (0.029324). Use individual scoring alone or either penalty model (0.028329).

Using scoring reduced average error by **3.4%** in this sample. It helped in 2019 and 2020 and hurt in 2018. Resampling whole schools gave a 95% interval for the reduction of −0.000855 to +0.003002 around our estimate of 0.000995. The interval includes zero, so the advantage may not carry over to other groups.

We also let a strong roster earn a bonus. That helped explain the earlier selections but slightly worsened both sets of later forecasts. Both uncertainty intervals included a tie.

We tried the teammate-only rule after seeing the first results. It checks how much our answer depends on the definition of pressure. An independent test would require new players.

[Forecast errors](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/baseline_check.json)     [Calculation](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/baseline_check.py)     [Three-model comparison and separate 2021 results](../Branch_Documents/Ch4-MODEL-01_fixed_rosters_and_selection.md#does-leaving-the-player-out-improve-draft-predictions)

## 6. What does zero leave open?

For our two penalty rules, **roster strength added no predictive value once we knew the player’s scoring rate**. A penalty may have little influence at that stage. We also know from §3 that our method can miss a real penalty. Those simulations cannot tell us whether we missed one here.

Return to the player who scored ten points in five minutes. By the time his scoring rate enters our model, his coach has already decided when to play him. A scout may already have formed an opinion. These comparisons cannot establish cause and effect. Could competition matter most at one of those earlier decisions?

## 7. Why the Army gives us a second question

In basketball we can follow a player from his box score to the draft, but we cannot see the judgment a scout made along the way. The Army gives us an opportunity to observe a judgment before the decision to advance someone.

An Army captain’s Officer Evaluation Report records a senior officer’s assessment. That assessment recognizes work the captain has already done. It also enters the record that a promotion board can consider later. We can therefore ask separately whether peers help us forecast **recognition** and whether they help us forecast **advancement**.

**Two predictions we can test**

Imagine two active-component captains at the same stage of their careers. Each has received the highest senior-rater assessment on two of three completed reports. They have comparable records of recognition. We cannot infer that their abilities or assignments were identical.

A fourth report is in progress. One captain serves among peers with stronger prior evaluations. Using only what we know today, we make two predictions about that captain.

**Recognition.** Among captains who receive a qualifying next report, he has a lower chance of receiving the highest senior-rater assessment on that report.

**Advancement.** He has a lower chance of promotion to major in the active component within the specified follow-up period.

Both forecasts start at two out of three. If his fourth report earns the highest rating, we can later make a new promotion forecast using three out of four. Comparing those forecasts could show when peer information helps. It could not prove how the effect arose.

Before testing either prediction, we must verify which captains actually shared a senior rater at that time. The same officer may have rated different groups in successive assignments. Before using real outcomes, we will check whether we can recover a penalty we impose on those rosters in a simulation.

[Read the two Army predictions and the proposed tests.](../Branch_Documents/20261217_Ch4_Army_Predictions_MOD-13.md) These tests remain open.

## 8. What belongs in Chapter 4?

A roster penalty can change who gets a scarce place in a simulated draft while leaving most names on the list unchanged. That helps explain why it was difficult to recover the rule, especially when we also had to estimate temperature.

In the basketball forecasts, both rules gave every player exactly the same chance he received from scoring alone. We chose the contender threshold in advance, so we have yet to establish whether a threshold exists in the data or where it lies.

> **The question we carry forward is when a person has to stand out. Does competition shape who gets the opportunity, whose work earns recognition, or who ultimately advances?**
