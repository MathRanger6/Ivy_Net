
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

![Observed draft share in 16 groups ranked by Charles's proposed score](S_i_Q16.png)

[Player scores](MBB_player_scores.csv) · [Group counts and Wilson intervals](S_i_Q16.csv) · [Equal-width plot](S_i_EW16.png) · [Earlier threshold](S_i_p90_Q16.png) · [Settings and input fingerprints](settings.json) · [Calculate](score.py) · [Plot](plot.py) · [Verify](verify.py)


### Corrected horizontal axis • Draft share by the adjustment alone

Charles wanted to see how the observed draft share varies with the adjustment itself. The earlier plot used the entire selection score. For this plot we remove the leading own-performance term and the multiplier λ. The horizontal variable is $X_i=-[C_j-(A_i-C_{\mathrm{LOO},i})]$. The inner difference compares the player with his other teammates on the same team that season. The full roster contributes to pressure at θ = 0 and γ = 2. Zero means that the player's advantage over his teammates equals the roster pressure on these scales.

We regrouped the same 22,795 players by X and counted the same 615 observed selections. Each dot sits at the median X of its group. In the highest of 16 equal-count groups, 191 of 1,424 players were drafted (13.41%). Own performance still enters the inner difference, so the rising curve alone cannot establish whether peer information improves prediction.

![Observed draft share by the adjustment alone](adjustment_Q16.png)

[Player file with X_adjustment](MBB_player_adjustments.csv) · [Counts and Wilson intervals](adjustment_Q16.csv) · [Equal-width plot](adjustment_EW16.png) · [Equal-width counts](adjustment_EW16.csv) · [Reproduce](adjustment.py)


### How far above or below his teammates did each player score?

We removed roster pressure from the horizontal axis to see what the performance gap alone shows. For each player, $A_i-C_{\mathrm{LOO},i}$ subtracts the average standardized scoring rate of his other eligible teammates that season from his own. Zero means he matched their average. We kept all 22,795 players and the same 615 observed draft selections.

The highest of 16 equal-count groups included 201 drafted players out of 1,424 (14.12%). Subtracting roster pressure in the previous plot put 191 draftees in the highest group (13.41%). The players in that group can change when we change the ranking. These counts describe how the two measures sorted the recorded outcomes. They cannot tell us whether roster pressure affected a draft decision.

![Draft share by own scoring rate minus the teammate mean](gap_Q16.png)

[Equal-width plot](gap_EW16.png) · [Group counts and Wilson intervals](gap_Q16.csv) · [Player data](MBB_player_gap.csv) · [Reproduce](gap.py)


### Twelve equal-width bins for the adjustment

We changed only the number of equal-width bins from 16 to 12 to check the apparent downturn. With $-[C_j-(A_i-C_{\mathrm{LOO},i})]$ on the horizontal axis, the observed draft share reached 27 of 141 (19.15%) in bin 9. The next three bins contained 4 of 23, 1 of 6 and 0 of 1. The decline is visible, but only 30 players lie beyond bin 9 and the intervals are wide.

![Draft share in twelve equal-width bins](adjustment_EW12.png)

[Bin counts and Wilson intervals](adjustment_EW12.csv) · [Reproduce](adjustment_EW12.py) · [Original 16-bin plot](adjustment_EW16.png)


### Ten and eight equal-width bins for the adjustment

Does the apparent decline survive moving the bin boundaries? We kept the same adjustment $-[C_j-(A_i-C_{\mathrm{LOO},i})]$, the same horizontal range, and all 22,795 players and 615 draft selections. We verified that each eight-bin count equals the sum of its two corresponding 16-bin counts for both players and selections.

With ten bins, the share rises from 14 of 67 (20.90%) to 3 of 13 (23.08%). With eight bins, it falls from 67 of 351 (19.09%) to 5 of 29 (17.24%). In both plots the last bin contains the same single player with no recorded selection. The rise through the more populated bins persists. The direction just before the last bin depends on where the boundaries fall, so we cannot draw a reliable conclusion about a downturn.

![Ten equal-width bins](adjustment_EW10.png)

![Eight equal-width bins](adjustment_EW8.png)

[Ten-bin counts](adjustment_EW10.csv) · [Eight-bin counts](adjustment_EW8.csv) · [Reproduce](adjustment_EW10_EW8.py)

