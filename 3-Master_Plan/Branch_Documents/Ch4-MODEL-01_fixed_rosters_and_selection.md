# Chapter 4 exploration 01 — When does roster pressure change who advances?

**17 December 2026 · Start here.** [Now, let’s back way up](#now-lets-back-way-up) · [Print the Word copy](../re_entry/Ch4_Now_Lets_Back_Way_Up.docx) · [Running explanation](../re_entry/Ch4_Now_Lets_Back_Way_Up.md) · [Two Army predictions](#two-predictions-for-army-captains) · [Dated plan](20261217_Ch4_Army_Predictions_MOD-13.md)

**17 December 2026 · Recorded outcomes.** [Does leaving the player out improve draft predictions?](#does-leaving-the-player-out-improve-draft-predictions) · [Figure](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/observed_loo_comparison.png) · [Paired results](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/paired_scores.csv)

**17 December 2026 · Simulated outcomes.** [Can the winners reveal which pressure rule we used?](#can-the-winners-reveal-which-pressure-rule-we-used) · [Three-rule comparison](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/three_rule_recovery.png) · [Temperature check](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/temperature_diagnostic.png)

**17 December 2026** · [Who counts toward roster pressure?](#who-counts-toward-roster-pressure) · [Two-page brief for Alex](../../5-Manuscript/04_Model/notes/20261217_Ch4_Roster_Pressure_for_Alex.pdf)

**Start here for the five-run rollup.** [What we learned, what belongs in Chapter 4, and what to test next](#five-experiments-on-scarcity-of-distinction).

[Planned Army replication on Vantage](#planned-army-replication-on-vantage).

[How to interpret the 2.7% draft rate before prediction](#what-basketball-can-tell-us-before-the-prediction-test).

**14 December 2026. Recorded outcomes.** [First held-out test on recorded NBA draft outcomes](#first-held-out-test-on-recorded-nba-draft-outcomes). **Earlier recovery test:** [Synthetic recovery before fitting basketball outcomes](#synthetic-recovery-before-fitting-basketball-outcomes). **Earlier temperature comparison:** [Selection temperature on fixed rosters](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/selection_temperature_EW8.png). **Earlier capacity comparison:** [Capacity, replacements and where losses fall](#14-december-2026--completed-capacity-comparison). **Earlier sharpness sweep:** [Contender sharpness, pressure and selection](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/pressure_selection_gamma_EW8.png). **Earlier threshold sweep:** [Pressure and selection under three contender thresholds](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/pressure_selection_theta_EW8.png). **Earlier fixed-roster λ comparison:** [Read the results and figure](#14-december-2026--completed-fixed-roster-λ-comparison).

Charles and Alex want to follow the model all the way from a candidate’s performance to one of the available places. Two equally strong players can occupy quite different rosters. How much does that difference matter when the same people compete for the same places? We began by tracing what last week’s basketball work could already tell us. The most important discovery in the older model files was that we have already varied the penalty, simulated selection on real teams, and even compared the names of winners. Each answered a different part of the question.

**Original plan, before the run.** Reconcile the frozen December player and bin memberships with the October selection baseline. Then compare the same players under zero and positive congestion penalties, with the peer axis, temperature, rosters and number of places held fixed. [Observed eight-bin counts][ew] · [Frozen bin rules and source fingerprints][ewmeta] · [Corrected selection baseline][jn3]

## Start here — the three experiments in plain English

**What are we trying to understand?** Imagine two players who score at about the same rate. One plays alongside several other strong scorers. The other stands out on his team. If only so many players can advance, could that difference change who gets a place? “Scarcity of distinction” is our idea that performing well and standing out among the people around you can matter separately. These experiments let us see what happens when we build that idea into the selection rule.

**How do I read the plots?** First choose a band of players with similar scoring rates. The 1–2 SD band contains players whose season points per minute were one to two standard deviations above their season’s average. The 2–3 SD band contains the next higher group. Read across a band from left to right. Players in the first bin had the lowest average teammate scoring rates and those in the eighth had the highest. We leave the player himself out when calculating that teammate average. The pressure curves answer a second question about the whole roster, including him. How strongly does each person count as a contender under the rule we are trying? Averaging those contributions gives the team’s pressure. A player keeps his teammates, scoring record and horizontal position every time we change a rule.

**λ (lambda) — How much does it cost a player to be on a crowded roster?** At zero, roster pressure costs him nothing. Turning λ up means the same pressure takes more off his selection score. To see who changes places, imagine replaying one draft twice. Give every player exactly the same good or bad break in both replays and change only the penalty. Then repeat that paired comparison with fresh breaks. Turning λ from zero to one changed who held about 16 of the 615 places on average across the full candidate pool.

**How can 16 places change hands while the last two bins finish almost level?** Picture one player getting in and another from the same bin losing his place. The names changed and the bin still has the same number of winners. Swaps elsewhere in the pool can also leave those last two bins untouched. In the actual simulation, both of the strongest-peer bins in the 2–3 SD band lost ground. The next-to-last went from 23.33% to 20.36%. The last went from 24.40% to 20.26%. The last bin started a little ahead and fell a little farther. That is how they ended up almost level. Counting changed names tells us something that comparing two final heights cannot. [See the λ figure](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/fixed_roster_lambda_EW8.png)

**θ (theta) — How good does a teammate have to be to count substantially as competition?** Think of a team with several good scorers. With the bar at the 80th percentile, several might contribute appreciably to pressure. Raise it to the 98th and the very same team can look much less crowded. The bar is a midpoint. Someone right at it counts half, and players on either side count a little more or less. In our run, raising the bar reduced pressure on every team. There were still only 615 places. Among the 2–3 SD players, the modeled selection gap between the weakest and strongest peer environments narrowed from 6.66 to 2.26 percentage points. The bigger change was visible across the breadth of the figure. The two rightmost bins stayed close together. [See the θ figure](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/pressure_selection_theta_EW8.png)

**γ (gamma) — How differently do we count players on either side of that bar?** Leave the bar at the 90th percentile and picture two teammates, one half a standard deviation below it and one half a standard deviation above. With a gradual rule, they contribute about 0.44 and 0.56 on a scale from zero to one. With a sharp rule, those same teammates contribute about 0.02 and 0.98. Now read the pressure and selection plots side by side. Sharpening the rule lowered average pressure in all 16 groups shown. Yet in the 2–3 SD band the two rightmost selection rates stayed within a third of a percentage point of each other at every setting. A large change in how the model counts a teammate can produce a small change in the difference between two groups’ chances of selection. [See the γ figure](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/pressure_selection_gamma_EW8.png)

**What can we take away about real players?** The model shows one way a player can lose a scarce place when his own performance stays the same. We also know where that explanation falls short. In the real draft data, 10 of 43 players in the next-to-last bin were drafted, compared with 2 of 25 in the last bin. None of these settings reproduced that steep drop. Two selections give us an imprecise estimate of the last group’s draft share. Its 95% interval runs from 2.2% to 25.0% and applies to that group’s 8% share. Playing time also differed between the groups. Median season minutes fell from 892 to 340. The simulations show how the proposed mechanism works. Whether it explains what happened to those particular players remains open.

For each new experiment, keep the everyday question, a concrete example, an explanation of how to read the figure, and what the result lets us conclude alongside the technical record.

[Next experiment in plain English — when does a loss of distinction cost a place?](#14-december-2026--next-question-when-does-a-loss-of-distinction-cost-a-place)

## December 9–11 — What did we actually vary?

Each row groups runs that changed the same thing. The source records preserve individual settings, figures, unsuccessful attempts and code paths. PPM means points per minute. A player’s season scoring rate divides total points by total minutes. A mean of game scoring rates gives a five-minute appearance the same weight as a thirty-minute appearance. A leave-one-out (LOO) teammate mean excludes the player whose outcome we are examining.

| Comparison | What changed | What the outcome measured and what we learned |
|---|---|---|
| Scoring by position | Guards, forwards and centers, with all players and both recorded draft-status groups. The eight position matrices crossed final season or career window with pooled PPM, game PPM, points or minutes. The final-season check also used within-season standardized PPM. | These are distributions of performance and opportunity. Guards and forwards overlapped closely. Full-cohort raw season PPM medians were .310, .312 and .278 for guards, forwards and centers, respectively. There were only 44 drafted centers with that position label. Position is relevant to measurement, and none of these panels estimates a position effect on selection. [Position matrix][pos] · [Distance and membership checks][poscheck] |
| Individual games and matched pairs | Pairs A–G moved from deliberately contrasting scorers to matching career PPM, position, or final-season performance and game count. Trials changed the teammate mean from equal- to minutes-weighted, swapped axes, divided by team PPM, and examined points, a five-minute floor or imputed game BPM. | Each dot is a game and the line describes within-player scoring alongside teammates that night. The forward career-PPM match had nearly flat raw associations. Dividing both rates by the same team rate imposed an accounting relationship. Imputed game BPM shares information with PPM. Preserve the raw comparisons and the reason the normalized lines were set aside. [Game memo, pairs A–G and manifests][pairs] |
| Pass A, series A–C | On all eligible teams, varied season-minute minimums, team-game coverage, starting year and one final row versus all player-seasons. Also applied the minutes ladder to teams with a linked draftee. | Observed draft shares by own scoring or teammate quality, and the fitted quadratic coefficient. Raising the final-season minutes floor from 20 to 200 reduced 22,795 players to 17,912 and changed the curve. Across all seasons, a player can contribute several rows bearing the same eventual draft label. These runs change whom the bars represent. [Pass A, run tables A–C][passa] |
| Pass A, series D–E and legacy figures | Restricted teams to those with a linked draftee, varied 2009–21 versus 2015–21, substituted total points for PPM, and varied equal-width or equal-count bins. Earlier displays also varied scoring metrics and clipping. | On the restricted teams, the PPM quadratic coefficient went from +.0316 to −.0229 when the starting year moved to 2015. With points in the latter window it was −.1399 across three displays even as the peak bar moved. A fitted coefficient, the highest observed bar and an individual’s selection probability are three different quantities. [Pass A, series D–E and exact files][passa] |
| Top 7% and choice of band | In the frozen 2009–21 cohort, plotted the same 1,596 high scorers and 246 draftees against own scoring and then LOO peer scoring. Examined where the 615 picks came from in the full cohort. | The own-performance gradient was clearer. The final peer bin contained 3 picks among 31 players. Although the 2–3 SD group had a relatively high draft rate, 454 of 615 draftees scored below 2 SD. This motivated the comparison with the 1–2 SD group. [Top-7% branch][top] |
| Comparable scorers and peer bins | Compared 1–2 SD, 2–3 SD, an intermediate 1.5–2.5 SD band, and narrower half-SD bands. Changed the number and construction of bins, and repeated selected displays for the better-covered 2014–21 window. | For the frozen eight equal-width bins, 1–2 SD contained 291 picks among 3,342 players and ended at 30/220 then 12/86. The 2–3 SD band contained 135 among 733 and ended at 10/43 then 2/25. The pointwise 95% Wilson interval for the final 8% share is 2.2–25.0%. Changing bin edges reallocates the same players. [Bin counts][ew] · [Window and band chronology][top] |
| Draft follow-up and cohort expansion | SCOUT traced the new register, linked 181 picks, and separated two products. A changed only draft follow-up through 2025. B also extended college records through 2025 and recomputed final seasons. Subsequent plots compared including or excluding 2024–25 final seasons. | A retained 22,795 players and raised positives from 615 to 688. The original 733 gained one positive, outside the upper peer tail. B had 28,355 players and 795 recorded selections. Its 2–3 SD band had 918 players and 162 selections. B flagged 6,056 recent players with no selection recorded by 2025. Historical class labels lacked the coverage needed for the proposed freshman–junior restriction, so that comparison stopped at the audit. [Source search][ext] · [Link QA][links] · [Product definitions][epoch] |
| Peer pool size, comparability and game coverage | For the lower four half-SD bands, compared pool sizes, own scoring and minutes in common eight-bin displays. Inspected short-minute records individually in the 2–2.5 SD upper peer bins. Dropping the 3–3.5 band or changing the y-axis was a display choice. | Median peer count was 11 in each band, with the middle half at 10–12. Minutes varied considerably. The audit found genuine limited participation, discrepancies in minutes, and cases where the last eligible season preceded a later box record. Keep low-minute players who pass the existing eligibility rule. Record genuine data errors separately. [Comparability and audit trail][top] |
| Game-level opportunity and peer context | Compared minutes with points and with PPM, across four ranges of other teammates’ same-game PPM, for all eligible seasons and the final eligible season. Used separate and overlaid draft groups, within-group percentages, frequency towers and scale changes. | Counts measure player-game appearances. Percentages measure how frequent a combination was within its stated denominator. Taller towers can reflect more games by the same player. These figures show brief productive appearances and the opportunity available. Same-game membership gives no on-court stint alignment. [Game-experience chronology and figures][top] |
| One centroid per player and the LOO audit | Averaged game minutes, game PPM and other teammates’ same-game PPM per player. Compared final versus all seasons, plotted the two outcome groups, fitted descriptive OLS lines, then recomputed the comparison with the shared team mean. | The four negative own-versus-peer slopes changed sign with the shared mean. Leaving a high scorer out mechanically lowers the remaining average within a team-game. In the 0.45–0.50 mean game PPM band, upper peer bins had zero recorded picks among 39 final-season players and 20 all-seasons players. Opportunity differed sharply across bins. These were observed player profiles and shares. [Centroid, OLS and fixed-band runs][top] |
| PCA, PC3 and game histories | Fit principal components to standardized mean minutes, own game PPM and teammate game PPM, with one row per player and draft labels hidden until after fitting. Inspected PC3, then explicitly selected high-rate, low-minute players and compared teammates’ scoring on appearance days with other games. | Component scores described overlap and opportunity. The explicit final-season cutoffs (≥0.45 own mean game PPM and <10 mean minutes) identified 436 players. Among 435 with a paired comparison, 333 experienced higher teammate scoring on the days they played. The median within-player gap was +0.0361 PPM. This identifies a difference in observed exposure. It leaves open why the player received those minutes or how scouts evaluated him. [PCA and histories][pca] · [Paired results][paired] |

**The observed comparison to preserve.** The points show recorded draft shares. The same horizontal intervals will be used for the proposed modeled curves.

![Observed draft shares in the two frozen performance bands][empfig]

## Model runs that come closest

| Saved run | What varied and what was measured | What carries forward |
|---|---|---|
| Generated rosters, Pass B | One fixed 5,600-person population, seed 42, deterministic global top 560. The score penalty λ took values 0, .25, .55 and 1. Selection in the highest full-pool-mean bin fell from 35.71% to 27.71%, 15.43% and 1.71%. | Direct evidence that changing λ can move final outcomes under declared assumptions. The population was generated, own performance was mixed, and the plotted axis included self. [Settings and rates][passb] |
| Threshold, scarcity and selection uncertainty | Crossed θ = .50, .72, .90 with K/N = 1%, 10%, 40% in the synthetic experiment. At 1%, the peak pool-mean bin moved 6 → 9 → 12. At 40% it stayed in bin 16. Separately, PD20 varied temperature at fixed λ values on assigned rosters, including cold-limit checks. | Good precedents for measuring what changes and what stays put. A grid of assumed thresholds measures sensitivity. Predicting θ requires a separate test. [Threshold by scarcity][theta] · [Temperature runs][pd20] |
| August actual-roster replay | Replayed selection on observed college rosters using previously fitted scoring coefficients, varied temperature and compared weighted draws, deterministic ranking and Bernoulli selection. The recorded aggregate empirical and simulated peer curves were both broadly flat at the default temperature. | The August team already implemented real-roster replay. Its season/career selection accounting, fitted score, and aggregate readout differ from the December within-band figure. [Historical results and limitations][replay] |
| September 2015 actual-roster check | On 4,267 players and 351 teams, compared ability-only top 45 with the top 45 under a previously fitted congestion score. The lists shared 43 names. Both captured the same three actual picks. | Changing *who* wins and improving agreement with observed selections are separate findings. The fitted expression used its own scaling, and 2015 contributed to estimation. [2015 comparison][2015] |
| Chapter 4 worked example | Nine candidates on three fixed rosters. At λ ≈ .336, P7 replaces P2 in the top three. At λ ≈ .617, two candidates exchange rank and both stay selected. A separate example changed K and imposed a performance-quantile rule for θ. | A score crossing can leave membership unchanged. Follow the score adjustment through all places awarded. [Worked figures][worked] · [Scarcity example][scarcity] |
| October pressure-axis comparisons | Varied the threshold quantile (.80, .90, .98) and sharpness (.5, 2, 8), plus shared versus LOO pressure and the plotted subsets. The saved sensitivity CSV tabulates **observed** positives, players and rates after moving them among pressure bins. | Reuse the roster construction, verify its reference distribution and keep the observed peer axis fixed when varying λ. Reassigning observed outcomes to newly defined bins and rerunning selection answer different questions. [Settings][rpset] · [Actual sensitivity output][rptable] |
| October performance-only benchmarks | On the frozen 22,795, deterministic top 615 put every winner in the highest own-score bin. Corrected JN-03 varied nine temperatures, drawing exactly 615 distinct players in each of 12,000 repetitions per temperature. Highest-bin inclusion was 39.54%, 21.24% and 6.00% at the three featured temperatures. | Reuse the validated, unclipped selection rule and player-level inclusion output. This tests uncertainty with performance-only scores. The illustrative temperatures remain unfitted. [Progression][jn] · [Corrected implementation and validation][jn3] |

**The historical penalty sweep.** These are modeled selection rates on a generated population, plotted against the full group mean. The figure shows why reproducing the December comparison requires a different population and readout.

![Historical Pass B selection rates under four penalties][passbfig]

## First missing experiment — change the penalty and follow the same players through selection

**Question.** In the two own-performance bands already printed in Chapter 3, how much does stronger roster pressure change the chance of receiving one of the 615 places, and in which peer environments? No saved result reviewed here combines the frozen December band membership and bins, full original rosters, shared pressure in the score, and a paired λ sweep through stochastic selection.

1. **Lock the people and their environments.** Select from all 22,795 frozen candidates. Reproduce the 3,342 and 733 band members and all 16 observed bin counts. Use the saved eight bin edges and each player’s existing LOO horizontal coordinate. Calculate shared pressure on the full eligible team-season roster, including the focal player and eligible teammates whose own final season falls in another year. Building rosters from final-season rows alone would drop some of those teammates. Confirm the source roster keys, performance scale, and which peer values received the historical clipping before scoring.
2. **Specify one change.** For each player score S = A − λC, where C is the full-roster mean of sigmoid competitive relevance. As a proposed first illustration, use the frozen final-candidate 90th percentile of A for θ, γ = 2 on the within-season standardized performance scale, and selection temperature 0.7. Record the numerical θ and the distribution of C. Compare λ = 0, 0.5 and 1.0 in units of standardized performance per unit of C. These values are illustrative, selected before viewing the new curves. At temperature 0.7, the λ = 0 arm must reproduce corrected JN-03 inclusion within Monte Carlo error. Compare using identical random draws across arms and independent repetitions across draws of complete winner sets.
3. **Make the comparison visible.** Draw exactly 615 distinct winners from the pooled population in each repetition. Then summarize final inclusion in the original eight peer bins, separately for 1–2 and 2–3 SD. Use common axes across bands and overlaid curves for λ within each band. Show observed draft shares, player and roster counts, minutes and mean own performance per bin. Label observed Wilson intervals separately from Monte Carlo uncertainty in the paired modeled differences. The 615 places are a pooled benchmark across the study period.
4. **Define the readout before looking.** Report the percentage-point change from λ = 0 in each bin. For the upper band, compare how much that change differs between the final two bins and count how many winner places change hands per paired draw. Verify equal scores and identical draws produce identical winners when λ is unchanged. Read a flat curve, a rise, a broad decline or a sparse last-bin drop on its own terms. A λ-induced decrease shows a consequence of the stated model. Even a close match to 2/25 would leave empirical causation and out-of-sample prediction open.
5. **Stopping point.** Save one matched display, counts, membership keys, settings and checks. Record what changed, where it mattered, and what remained unresolved. Revisit θ, γ, selection temperature and scarcity individually only after interpreting this comparison. Park group reassignment, game-history/PCA extensions and an empirical prediction of θ as separate questions. No new filter is needed to start.

**Why the experiment can teach us something even with a flat result.** A common penalty preserves ranking within a roster. Between rosters, opportunities can change hands when candidates near the selection boundary face different pressures. If most players within these bins face similar pressure, or the affected candidates have little chance of winning under either score, a sizable change in λ may produce little visible difference. That would explain a limit of the mechanism in this population.

## Source trail

The two December branch records retain the chronological decisions. The three EXPLOR memos supply the runs on game scoring, sample sensitivity and position. SCOUT’s source, linkage and cohort handoffs trace the draft outcome. The older model records above are included because they supply the closest tests of the proposed mechanism. This opening entry reviews the evidence available before the run. The dated results entry follows.


Alex’s October discussion asks for curves on common axes and a quantitative account of what moves. The November discussion separates ranking and selection from group formation. [Paper Directions 49][pd49] · [Paper Directions 52][pd52]

[ew]: <../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/bands_1_2_vs_2_3_EW8_counts.csv>
[ewmeta]: <../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/bands_1_2_vs_2_3_EW8_provenance.json>
[jn3]: <../VECTOR_work/new_VECTOR_work/jazz_night/08_JN03_stochastic_gibbs/README.md>
[pos]: <../../5-Manuscript/03_Data_and_Empirics/notes/EXPLOR_position_distribution_matrix_20261210.md>
[poscheck]: <../../5-Manuscript/03_Data_and_Empirics/notes/20261209_PEER_Response_Ch3_PPM_by_position.md>
[pairs]: <../../5-Manuscript/03_Data_and_Empirics/notes/20261209_Ch3_EXPLOR_game_ppm_vs_same_game_LOO_teammate_ppm.md>
[passa]: <../re_entry/HEROs_and_PASSes/pass_a/sensitivity/EXPLOR_pass_a_sensitivity_20261210.md>
[top]: <MBB-TOP7-01_top7_naive_HERO_pair.md>
[ext]: <../re_entry/SCOUT_and_COMPASS/20261210_SCOUT_draft_register_extension_through_2025.md>
[links]: <../../5-Manuscript/03_Data_and_Empirics/notes/20261210_Ch3_SCOUT_draft_link_2022_2025.md>
[epoch]: <../../5-Manuscript/03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md>
[pca]: <MBB-PCA-01_player_profiles.md>
[paired]: <../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/target_game_histories_20261211/player_paired_summaries.csv>
[passb]: <../re_entry/HEROs_and_PASSes/pass_b/PASS_B_lambda_ablation_summary.txt>
[theta]: <../re_entry/HEROs_and_PASSes/theta/THETA_KN_sweep_summary.md>
[pd20]: <../re_entry/HEROs_and_PASSes/pd20_temperature/README.md>
[replay]: <../re_entry/HEROs_and_PASSes/MBB_empirical_roster_select_replay.md>
[2015]: <../VECTOR_work/new_VECTOR_work/assort_analysis/docs/results/ASSORT_20260927_empirical_selection_replay_v1_report.md>
[worked]: <../VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/figure_captions.txt>
[scarcity]: <../VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/figure_4_5_3_caption.txt>
[rpset]: <../VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/roster_pressure_comparison/latest_run.json>
[rptable]: <../VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/roster_pressure_comparison/runs/20261025_190533_798263/sensitivity_bin_counts.csv>
[jn]: <../VECTOR_work/new_VECTOR_work/jazz_night/JN_progression.md>
[empfig]: <../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/bands_1_2_vs_2_3_EW8.png>
[passbfig]: <../re_entry/HEROs_and_PASSes/pass_b/PASS_B_lambda_ablation_selection_by_pool_mean.png>
[pd49]: <../../transcripts/20261023_Paper_Directions_49_otter_ai_transcript.docx>
[pd52]: <../../transcripts/20261104_Paper_Directions_52_otter_ai_transcript.docx>

## 14 December 2026 — Completed fixed-roster λ comparison

**Why we ran this.** The December basketball figure asks what happened to similarly productive scorers in different peer environments. The August simulated-roster sweep asks whether a congestion penalty can change who wins. This run connects those questions. It asks how much increasing the penalty changes *final inclusion* for the exact players and bins in the December figure.

**Earlier plots available.** Use the [observed 1–2 and 2–3 SD figure][empfig] to establish the empirical question and [Pass B’s λ sweep][passbfig] to illustrate the earlier generated-roster experiment. The [threshold-by-scarcity plot](../re_entry/HEROs_and_PASSes/theta/THETA_KN_sweep_peak_bin_lines.png) shows where a peak *bin* moved. The [corrected JN-03 plot](../VECTOR_work/new_VECTOR_work/jazz_night/08_JN03_stochastic_gibbs/JN03_PPM_observed_topK_gibbs_Q16.png) shows selection temperature on the own-scoring axis. The [2015 actual-roster figure](../VECTOR_work/new_VECTOR_work/assort_analysis/outputs/empirical_selection_replay_2015/ASSORT_20260927_empirical_selection_replay_v1_peer_bin_comparison.png) shows binned selection rates. The [2015 report][2015] gives the winner overlap. For the opportunity question, use the [paired game-history figure](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-PCA-01_player_profiles/target_game_histories_20261211/paired_peer_scoring.png). Each figure addresses a distinct comparison.

**What stayed fixed.** The frozen 2009–2021 pool contained 22,795 candidates competing for 615 places across the pooled study window. The existing pressure function ran on 54,582 player–team–season records from 4,534 team-seasons before attaching pressure to each candidate’s final eligible row. Every candidate kept the same own PPM z-score and original full roster in every run. The shared mean of sigmoid relevance included the focal player. Its threshold was the frozen candidate 90th percentile, θ = 1.4380 SD, with γ = 2. The original eight horizontal bins use the saved leave-one-out teammate-performance values, including their historical 1st/99th-percentile treatment. The score uses the original performance values for the relevance calculation. The median candidate’s roster pressure was .1343, and the 10th and 90th percentiles were .0810 and .2046.

**What changed.** λ took values 0, 0.5 and 1 in S = A − λC. At fixed temperature 0.7 we selected 615 distinct people without replacement on each of 12,000 repetitions per setting. An exponential race gives the same successive weighted-draw law as corrected JN-03. We reused each repetition’s candidate-specific random shocks across all three λ values, then drew fresh shocks for the next repetition. This pairing allows us to count places that changed hands and to estimate the uncertainty in the change from zero penalty.

![Observed shares, modeled shares and paired changes across the original eight peer bins](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/fixed_roster_lambda_EW8.png)

**Reading the figure.** Each open circle shows observed picks divided by players, with its pointwise 95% Wilson interval. The colored curves show mean modeled inclusion over repeated selections. The lower row shows each positive-λ curve minus its λ = 0 counterpart, in percentage points. Its shading gives the pointwise 95% Monte Carlo interval over paired repetitions. Simulation intervals quantify numerical precision at these fixed settings. They do not incorporate uncertainty about rosters, parameters or the model. The counts beneath each column are observed picks/players. The linked bin table also gives distinct team-seasons, median minutes, mean own performance, mean shared pressure, mean simulated picks and all interval endpoints.

| Own performance and peer bin | Observed picks / players | λ = 0 | λ = 0.5 | λ = 1 |
|---|---:|---:|---:|---:|
| 1–2 SD, bin 7 | 30/220 (13.6%) | 6.85% | 6.51% | 6.18% |
| 1–2 SD, bin 8 | 12/86 (14.0%) | 6.08% | 5.61% | 5.16% |
| 2–3 SD, bin 7 | 10/43 (23.3%) | 23.33% | 21.83% | 20.36% |
| 2–3 SD, bin 8 | 2/25 (8.0%) | 24.40% | 22.28% | 20.26% |

**What changed for comparable players?** In the 2–3 SD band, increasing λ to 1 reduced modeled selection by 2.96 points in bin 7 and 4.13 points in bin 8 (bin 8 paired 95% Monte Carlo interval for the change −4.20 to −4.06 points). Since both bins lost ground, the last-minus-previous modeled gap moved only 1.17 points downward (paired interval −1.25 to −1.09). It went from +1.07 points at λ = 0 to −0.10 points at λ = 1. That final modeled gap has a Monte Carlo interval of −0.28 to +0.07 points. In the 1–2 SD band the strongest-peer bin fell by 0.92 points relative to baseline, whereas its observed share was slightly above the preceding bin.

**What did we learn about scarcity of distinction?** Stronger penalties redistributed a fixed supply of places toward players in lower-pressure environments. Relative to the same random draw at λ = 0, an average of 8.25 places changed hands at λ = 0.5 and 16.39 at λ = 1. For the upper band, the mechanism produced a penalty in the expected direction while yielding an almost level final pair of bins. The observed end drop was 15.26 points and its last share rested on 2/25 (Wilson interval 2.2–25.0%). The last two bins represented 35 and 17 team-seasons, respectively, and median recorded season minutes fell from 892 to 340. The data allow considerable uncertainty about the empirical end drop. This comparison holds everyone’s opportunity record fixed across simulations; minutes still differ between the observed bins.

**Checks and return point.** All 4,075 band members matched on player/team/season, scores, minutes, peer values and observed outcomes. All 16 bin denominators and numerators reproduced. At λ = 0 the largest discrepancy from the independent corrected JN-03 reference across its 16 own-performance bins was 0.013 percentage points (largest standardized discrepancy 2.15 combined Monte Carlo standard errors or less). Equal scores under identical random shocks reproduced the same winners. Preserve this first result as the reference. The remaining question for discussion is whether the small change in the last-bin gap is the consequence the chapter needs to explain. These runs do not estimate λ or predict θ.

[All 48 modeled bin summaries and counts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/bin_results.csv) · [Paired endpoint and replacement contrasts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/paired_results.csv) · [Baseline checks](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/baseline_validation.csv) · [Settings and input hashes](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/settings.json) · [Candidate inputs and memberships](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/candidate_inputs.csv.gz) · [Simulation](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/run.py) · [Plot](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/plot.py)

## 14 December 2026 — Who counts as a contender? Three thresholds at fixed λ

**Question and decision before the run.** The previous λ sweep moved selection in both of the two strongest peer bins. We asked whether a higher performance threshold would distinguish rosters containing several good players from rosters containing exceptional players. We fixed λ at 1 and used the 80th, 90th and 98th percentiles of measured scoring performance among the same 22,795 final-season candidates. The resulting sigmoid midpoints were 0.92519, 1.43802 and 2.32761 within-season SD. At the midpoint a player contributes 0.5 units of competitive relevance. Each player’s contribution changes smoothly around it.

**Design.** The shared pressure for each team-season is the average relevance of all eligible roster members, including the focal player. We computed it before attaching candidates’ final-season records. The left-hand curves average those shared values across candidates in each saved peer bin. Consequently, two candidates on the same roster contribute that roster’s value twice if they fall in the same cell. The horizontal bins still use the frozen leave-one-out teammate score. We preserved γ = 2, temperature = 0.7, 615 pooled places, all full rosters, both own-performance bands, all eight bin edges, and 12,000 paired draws per setting. Only θ varied.

![Mean roster pressure and final inclusion at three threshold percentiles](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/pressure_selection_theta_EW8.png)

**Results in the last two peer bins of the 2–3 SD band.** Observed outcomes stay fixed at 10/43 in bin 7 and 2/25 in bin 8. The last column gives the modeled bin 8 rate minus the bin 7 rate, with a pointwise 95% Monte Carlo interval in percentage points.

| Threshold | Mean pressure, bin 7 → 8 | Modeled selection, bin 7 → 8 | Difference in selection (points) |
|---|---|---|---|
| P80 | .386 → .436 | 19.98% → 19.62% | −0.36 [−0.53, −0.19] |
| P90 | .271 → .311 | 20.36% → 20.26% | −0.10 [−0.28, +0.07] |
| P98 | .124 → .151 | 21.49% → 21.69% | +0.20 [+0.02, +0.38] |

**What we learned.** Higher thresholds reduced pressure in every roster. Among the 2–3 SD players, moving from P80 to P98 narrowed the pressure difference between the two strongest peer bins from .050 to .027. The chance of selection depends on a player’s standing relative to the whole candidate pool. While the threshold change lowered pressure everywhere, modeled selection in the weakest peer bin fell from 26.28% to 23.95% and selection in the strongest rose from 19.62% to 21.69%. The 1–2 SD band showed a smaller redistribution: the corresponding endpoints moved from 7.35% to 6.81% and from 4.89% to 5.62%. Relative to P90, P80 and P98 changed an average of 7.02 and 8.98 of the 615 places per matched draw, respectively.

**Interpretation and stopping point.** The threshold changes how many players contribute substantially to shared pressure. Here it changed the broad weak-to-strong contrast more than the separation of the top two bins. Across the three settings, the upper-band endpoint gap ranges from −0.36 to +0.20 points. The observed 15.26-point drop rests on two selections in the last bin, whose observed 95% Wilson interval is 2.2–25.0%. These are illustrations of model behavior under fixed assumptions. The empirical value of θ remains open.

**Verification and uncertainty.** Reconciled the original candidate, full-roster and band file hashes, all 16 observed numerators and denominators, candidate scores and peer values. The P90 mean pressures, modeled bin shares and Monte Carlo bounds reproduced the preceding λ = 1 run to within 1e−13. The pressure curves are calculated exactly for the retained rosters. The modeled confidence bands quantify Monte Carlo precision for the mean inclusion rates; the Wilson intervals apply to the observed shares.

[All 48 bin summaries, counts and intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/bin_results.csv) · [Paired endpoint differences and winner replacements](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/paired_contrasts.csv) · [Frozen settings and hashes](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/settings.json) · [Run](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/run.py) · [Plot](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_theta/plot.py)

## 14 December 2026 — How sharply do players count as contenders?

**Why we ran this.** The threshold sweep left the two strongest peer bins close in modeled selection. Charles asked whether a more abrupt transition around the same threshold would distinguish their rosters. We used γ = 0.5, 2 and 8, the gradual, reference and sharp settings previously used in the exploratory sensitivity plots. All three give a player at θ exactly half weight. To give the sharpness a basketball-scale interpretation, a player half a performance SD above θ contributes about 0.56, 0.73 or 0.98, respectively. Half a SD below θ, the corresponding contributions are 0.44, 0.27 and 0.02.

**What stayed fixed.** λ = 1, θ = 1.43802 SD (the 90th percentile among the 22,795 frozen candidates), selection temperature 0.7, and 615 pooled places. Each arm used the same 12,000 full selections with candidate-specific random shocks paired across settings. Only γ changed. Full team-season rosters supplied the shared mean relevance used to score candidates. The horizontal axis used the saved leave-one-out peer-performance bins. The 1–2 and 2–3 SD bands retained 3,342 and 733 players. Each pressure point averages the shared pressure experienced by players in the cell.

![Roster pressure and simulated selection under gradual, reference and sharp contender transitions](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/pressure_selection_gamma_EW8.png)

**What happened in the two strongest peer environments?** Among 2–3 SD scorers, bin 7 had 10 observed picks among 43 players and bin 8 had 2 among 25. The final column gives modeled bin 8 minus bin 7, in percentage points, with its paired pointwise 95% Monte Carlo interval.

| Sharpness γ | Mean roster pressure, bin 7 → 8 | Modeled selection, bin 7 → 8 | Bin 8 minus bin 7 (points) |
|---|---|---|---|
| 0.5 | .399 → .423 | 21.86% → 22.17% | +0.31 [+0.13, +0.49] |
| 2 | .271 → .311 | 20.36% → 20.26% | −0.10 [−0.28, +0.07] |
| 8 | .237 → .261 | 19.99% → 20.31% | +0.31 [+0.14, +0.49] |

In the 1–2 SD band the strongest-bin modeled rates were 5.56%, 5.16% and 5.24%. All three curves are below the 12/86 (13.95%) observed share there. Black whiskers show pointwise Wilson uncertainty for the observed shares. Shading measures Monte Carlo precision for mean modeled inclusion under each fixed setting. Pressure is determined exactly by the frozen rosters and chosen parameters.

**What we learned about distinction.** With a gradual transition, even players well below the threshold contribute appreciable pressure. Sharpening the transition increased the weight of above-threshold players and reduced the weight of below-threshold players. Average pressure fell in all displayed cells. What matters for selection is how much the penalty changes relative to competing rosters. In the upper band the pressure gap between bins 7 and 8 was about .024, .040 and .024, respectively. Sharpening the rule from 2 to 8 narrowed that gap. Under all three settings the two modeled selection rates remained within one-third of a percentage point of one another. Compared with γ = 2 under the same random draws, γ = 0.5 and 8 each replaced about 10 of the 615 winners on average. That combination illustrates how individual names can change even when the aggregate endpoints are nearly level. This sweep supplies no evidence for choosing a fitted γ from the observed 2/25 endpoint.

**Verification and return point.** Checked the input hashes, focal identities, observed counts and peer values against the frozen records. At γ = 2 all 16 mean pressures, modeled selection rates and corresponding Monte Carlo bounds exactly matched the saved P90 output at CSV precision. Preserve the three curves together with the earlier λ and θ runs. All three sweeps now speak to the difference between moving pressure, changing a winner and producing a steep downturn in the last two bins.

[All bin counts and intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/bin_results.csv) · [Paired endpoint and winner contrasts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/paired_contrasts.csv) · [Settings and source hashes](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/settings.json) · [Simulation](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/run.py) · [Figure code](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_gamma/plot.py)

## 14 December 2026 — Next question: when does a loss of distinction cost a place?

**Proposed comparison.** Vary K, the number of places awarded from the same 22,795 candidates. The three completed runs changed how the model assigns a cost to sharing a roster with other strong players. All three awarded 615 places. That leaves a question about the selection decision itself. If a crowded roster moves a player down the list, under what circumstances does he actually miss out?

**Picture one player.** Imagine replaying the same selection twice, giving every player the same luck both times. Suppose a player ranks 610th when we use his own performance alone and 620th when we also count roster pressure. If 308 places are available, he misses in both replays. With 615 places, the pressure adjustment costs him a place. With 1,230 places, he gets in both times. His performance, teammates and ten-place slide are identical in all three cases. What changed is where the last available place falls. Another player farther up the list could be affected when only 308 places are available. This example explains why the performance band most affected could move as places become scarcer. It leaves the direction and size of the actual result for the experiment.

**How we would test it.** Try 308, 615 and 1,230 pooled places, approximately half, the observed count and twice the observed count. These are illustrative capacities across the full study window. Keep the real rosters, both own-performance bands, the eight peer bins, θ at the 90th percentile, γ at 2 and selection temperature at 0.7. At each capacity, replay the same draws with λ = 1 and with the existing performance-only reference, λ = 0. Reuse the random draws across capacities too. In each paired replay the roster pressures and the two selection orders can be calculated once, then read at three different cutoffs. The 615-place comparison should reproduce the saved λ result.

**What we would look for.** Giving out extra places raises selection rates by construction. The informative comparison is the change attributable to pressure *at each capacity*. For each band and peer bin, show the percentage-point change from the performance-only replay, with the same player counts and paired simulation intervals. Also report how many places changed hands across the whole field and what fraction of the available places that represents. Does the largest pressure-related loss shift between the 1–2 and 2–3 SD players as the cutoff moves? Does it concentrate among players with stronger teammates? If the differences stay small across all three capacities, that too tells us something about how much this mechanism can explain on these rosters. Only 615 corresponds to the actual draft count. The other two comparisons describe hypothetical selection systems.

**Why this comes next.** Earlier synthetic runs varied the share selected and tracked which peer bin peaked. Here we can follow the same people on their observed teams and count when a change in standing becomes a change in selection. Selection temperature can be explored separately to ask how reliably a better score wins a place. The capacity experiment above is proposed and awaits a run.

## 14 December 2026 — Completed capacity comparison

**What changes when more places are available?** Imagine laying two lists of the same players side by side. The first list uses scoring performance alone. The second also accounts for how hard it is to stand out on each player’s roster. Draw a line after name 308 on each list and count the players who made the first list but missed the second. Then move both lines to 615 and to 1,230. Within each replay the players, their teammates, their scores and even their lucky breaks stayed the same. Only the position of that line changed.

| Places available | Mean places changing hands (95% simulation interval) | Share of places | Losses among 1–2 SD players | Losses among 2–3 SD players | Losses outside both bands |
|---:|---:|---:|---:|---:|---:|
| 308 | 8.63 (8.60–8.67) | 2.80% | 2.43 | 3.54 | 2.67 |
| 615 | 16.39 (16.34–16.44) | 2.66% | 5.35 | 6.88 | 4.17 |
| 1,230 | 30.14 (30.07–30.21) | 2.45% | 11.73 | 11.64 | 6.77 |

Each replacement counts once. One player leaves and one enters. Entries are means across 12,000 paired replays and displayed counts are rounded independently. The intervals describe simulation precision at the fixed model settings. The 615 places correspond to the recorded total across the study window. The other capacities are hypothetical.

![Loss counts and changes in selection rate by capacity, own performance and teammate performance](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_capacity/capacity_losses_EW8.png)

**Why do the two rows look different?** The top row asks how many people in each group lost a place. The bottom asks how much the group’s selection rate changed after counting both losses and gains. Take the 2–3 SD players at the actual capacity. Bin 5, with 150 players, lost the most people, about 1.77 per replay. Bin 8 had only 25 players and lost about 1.03, with no offsetting gains in those replays. Losing roughly one person out of 25 brought their modeled selection rate from 24.40% to 20.26%. That is why the biggest head count and the biggest decline in a player’s chance can occur in different bins.

**Where did the losses fall?** At all three capacities the largest number of losses occurred in bin 7 for the 1–2 SD band and bin 5 for the 2–3 SD band. In both bands, the net selection change grew steadily less favorable as teammates got stronger. For the strongest-peer bin in the upper band the penalty was 2.14, 4.13 and 6.45 percentage points as capacity grew. The corresponding penalties in the lower band were 0.43, 0.92 and 1.96 points. The complete bin table preserves the number of candidates, mean losses and entrants, the two selection rates and paired uncertainty for their difference.

**What did we learn about scarcity of distinction?** The tighter competition reassigned a slightly larger fraction of all available places. The more generous competition reassigned more people in absolute terms. Across these cutoffs the same group of 25 high scorers with the strongest teammates experienced the largest decline in selection rate among the groups displayed. Opening more places actually made the pressure penalty larger in percentage points for that group. Their opportunity to be selected grew as the cutoff moved deeper into the field, and the advantage they would have enjoyed without a roster penalty grew faster. Within these two bands the experiment identifies a consistent location for the largest modeled penalty. It leaves open where the most affected band lies across the full range of player performance and whether peer pressure explains real draft decisions.

**Reproduction check.** Used the saved full candidate file with the exact original pressure scores, band memberships and peer bins. Held θ at the 90th percentile, γ at 2 and temperature at 0.7. Paired λ = 0 and 1 under identical candidate-specific shocks, read the same two rankings at all three cutoffs, and drew fresh shocks for the next replay. Confirmed the selection totals at every cutoff, one entrant per exit, and net change equal to entrants minus exits in every cell. The 615-place run reproduced the previous 16.38683 replacements per replay and the prior selection rates for both arms in all 16 cells.

[All eight bins for both bands](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_capacity/peer_bins.csv) · [Full-field and band totals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_capacity/turnover.csv) · [Settings and input fingerprint](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_capacity/settings.json) · [Simulation](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_capacity/run.py) · [Figure code](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_capacity/plot.py)

## 14 December 2026 — How reliably does a score advantage turn into selection?

**What prompted this experiment?** Moving the last available place changed the cost of playing on a strong roster. This time we put the line back at 615 and asked what happens when the selection process follows the players’ scores more or less closely. Temperature controls that part of the model. Imagine two players whose scores are close. At a low temperature, the one with the higher score wins more reliably. At a high temperature, the lower-scoring player more often gets the place. A roster adjustment of the same size can therefore matter a great deal in one selection process and very little in another.

**What did we replay?** We used the three illustrative temperatures featured in the earlier performance-only basketball experiment. At each temperature, the same 22,795 players competed for 615 pooled places, first on their own performance and then with the shared roster penalty included. Across 12,000 replays we paired each player’s random draw across all six settings. Own scores, roster pressure, both bands and all eight peer bins stayed fixed. We kept θ at the 90th percentile and γ at 2, and compared λ = 0 with λ = 1.

![Mean modeled selection with and without roster pressure at three temperatures](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/selection_temperature_EW8.png)

**How do I read the curves?** Read down the left column to see the two scoring bands when scores carry the most weight. Read across a row to follow the same players as selection becomes less predictable from their scores. Within each panel, compare the two curves at the same peer bin. Their vertical separation tells us how much counting roster pressure changes that group’s selection rate. The companion figure puts those differences on a common scale.

![Paired percentage-point change from counting pressure in each peer bin](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/paired_temperature_effect_EW8.png)

| Temperature | Places changing hands across the full field (mean and 95% simulation interval) | Change in strongest peer bin, 1–2 SD (86 players) | Change in strongest peer bin, 2–3 SD (25 players) |
|---|---:|---:|---:|
| 0.25 | 22.76 (22.70–22.82) | −0.98 points | −11.13 points |
| 0.70 | 16.39 (16.34–16.44) | −0.92 points | −4.13 points |
| 2.50 | 4.98 (4.96–5.01) | −0.22 points | −0.39 points |

**What did we learn about scarcity of distinction?** Take the 25 high scorers playing alongside the strongest teammates. At low temperature their modeled selection rate fell from 57.44% to 46.31% when we counted roster pressure. In the same scoring band the 49 players in the weakest peer bin gained 4.85 percentage points. At high temperature the pressure-related loss among the 25 was only 0.39 points and the gain among the 49 was 0.05 points. The players and the pressure on their rosters were identical in these comparisons. What changed was how reliably the selection process translated the resulting score differences into places. This is one condition under which a scarcity of distinction could matter especially strongly for otherwise high-performing players.

**Two different drops are easy to confuse.** The 11.13-point loss compares the same 25 people with pressure switched off and on. If we instead keep pressure on and move from peer bin 7 to bin 8 at low temperature, the modeled rates are 47.51% and 46.31%. That decline is about 1.2 points. The observed draft shares were 10/43 and 2/25, a decline of about 15.3 points. The experiment can produce a substantial modeled cost for a given roster while still leaving much of the observed end-of-curve drop unexplained. These temperatures illustrate sensitivity. The actual draft temperature remains unestimated.

**Checks and return point.** Every arm awarded 615 distinct places per replay and each exit had a corresponding entrant. At T = 0.7 the saved 615-place comparison reproduced across all 16 cells, including selection rates, losses, gains, paired changes and simulation bounds. Each shaded interval describes numerical precision over the replays at fixed settings. It does not quantify uncertainty about how the actual draft operates.

[Bin counts, both curves and paired intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/peer_bins.csv) · [Replacements and band totals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/turnover.csv) · [Settings and input fingerprint](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/settings.json) · [Simulation](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/run.py) · [Figure code](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/plot.py)

## Five experiments on scarcity of distinction

**14 December 2026 · What we can write now**

Imagine two players who score at the same rate. One has several teammates who also look like credible draft candidates. The other stands out on his team. In our model, the first player can receive a lower selection score even though he performed just as well. That matters if the two teams’ players compete for the same places and the difference in score is enough to change who gets one. A shared team penalty preserves the order of players on that team. It can change their standing against players elsewhere. That is the sense in which distinction can be scarce even when strong performance is plentiful.

We followed the same 22,795 basketball players on their actual rosters. We looked especially closely at 3,342 scorers in the 1–2 standard-deviation band and 733 in the 2–3 band. Within each band, the eight bins order players by the average scoring of their other teammates. The model separately calculates pressure from the whole roster, including the player himself. Holding those players and bins fixed let us ask five different questions about the same selection process.

| What we changed | What we learned in everyday terms |
|---|---|
| **λ · How much does a crowded roster cost?** | With 615 places, turning on the reference penalty changed about 16 winners per replay. Yet in the upper scoring band the two strongest-peer bins both lost ground and ended at almost the same selection rate, 20.36% and 20.26%. A nearly flat line can conceal real changes in the simulated list of winners. |
| **θ · How good must a teammate be to count substantially?** | Raising the bar from the 80th to the 98th percentile made every team look less crowded. In the upper band the selection gap between the weakest and strongest peer environments narrowed from 6.66 to 2.26 percentage points. Where we set the bar matters across the range of teams. None of these assumed values locates the real threshold. |
| **γ · How abruptly does someone start to count?** | A gradual rule gives two teammates on opposite sides of the bar similar weights. A sharp rule can count one almost fully and the other hardly at all. Changing that rule replaced about ten winners relative to the reference setting in either direction we tried. The two strongest-peer bins in the upper band still finished within a third of a percentage point of each other at every setting. |
| **K · How many places are there?** | With 308, 615 and 1,230 places, pressure changed about 9, 16 and 30 names, respectively. More people changed places as selection expanded, while the fraction of places changing hands fell from 2.80% to 2.45%. A player who slips ten places only loses the opportunity if the cutoff falls between his two positions. |
| **Temperature · How reliably does a score advantage carry through to selection?** | At the same 615 places, counting pressure changed about 23 winners when the selection rule followed scores closely, 16 at the reference setting and 5 when selection was less predictable. For the same 25 high scorers with the strongest teammates, the pressure penalty shrank from 11.13 to 4.13 to 0.39 percentage points. Their teammates stayed the same throughout. |

**What belongs in Chapter 4.** Lead with the observed basketball benchmark. If we simply take the top 615 scorers, all 615 come from the highest of 16 own-performance groups. In the data, 387 drafted players came from the other fifteen groups. That gives the reader a reason to introduce uncertainty. Then follow one player from scoring rate to roster pressure to selection, and use the fixed-roster λ figure as the main worked comparison. It connects the observed Chapter 3 players directly to the model. Pair the curves with the count of changed winners so the reader sees what a bin average can conceal. The temperature comparison earns a supporting figure because it shows when the same pressure has a large or small consequence. Summarize θ, γ and K in a few sentences or a table and retain their full curves with the supporting material. These are recommended figure choices for Charles and Alex under MOD-08. [Fixed-roster λ figure](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/fixed_roster_lambda_EW8.png) · [Temperature comparison](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_temperature/paired_temperature_effect_EW8.png)

**Where the evidence stops.** In the observed upper band, 10 of 43 players were drafted in peer bin 7 and 2 of 25 in bin 8, a drop of 15.26 percentage points. At low temperature, counting pressure lowered the simulated rate for those same 25 players by 11.13 points. That answers a different question. With pressure on, the comparable modeled drop from bin 7 to bin 8 was only 1.20 points. The observed 8% share in bin 8 has a 95% interval of 2.2% to 25.0%, and median playing time differed between the bins (892 versus 340 season minutes). The model demonstrates a way that equally productive players on different teams can have different chances. The evidence leaves open why those particular players were drafted and whether there is a reproducible downturn or a particular band of excellence.

**What to test next, in order.**

1. **Can we predict selection from own performance alone?** Agree on the prediction target and evaluation sample before fitting anything (MOD-06 and MOD-09). My recommendation is to estimate temperature on training players with a selection rule consistent with awarding a fixed number of places without replacement. Test how well the resulting inclusion probabilities describe draft outcomes on held-out players or cohorts with complete follow-up. Define the eligible pool and available places for that test in advance. The 615 places here span the pooled study window. The earlier season-based Bernoulli fit answers a different statistical question.
2. **Does knowing the roster improve that prediction?** Give the performance-only model, a simple average-teammate model and the refined roster-pressure model the same training data, test players and capacity. Agree on one primary measure, such as mean squared error of predicted draft probabilities against actual outcomes (the Brier score). Also show predicted and observed rates and player counts in the prespecified bands. That lets a small, interesting bin inform interpretation while keeping it from deciding which model wins (MOD-03, MOD-05 and MOD-07). If the pressure model adds little, that is a result worth reporting.
3. **What exactly do we want to predict about θ?** θ is the performance level at which a teammate counts halfway as a contender. An observed peak in draft rates is a location on the peer axis. Those quantities have different meanings and units of interpretation. If we claim to locate θ, check whether the training data actually distinguish it from nearby values given λ, γ and temperature. If we claim to predict a band or downturn, name its location or contrast before opening the test outcomes, and evaluate it with counts, uncertainty and a playing-time check. Charles and Alex can place that test in Chapter 4 or the later fitting chapter (MOD-09).

**Writing decision.** The conditional mechanism and its limits are ready to write. The first empirical task is the performance-only prediction benchmark. Additional grids of parameter combinations and transfer to other domains can stay with the future paper unless a specific dissertation claim requires them (MOD-12). [Chapter 4 desk guide](../../5-Manuscript/04_Model/notes/Chapter_4_Desk_Guide.md) · [Chapter 4 open-work checklist](../../5-Manuscript/04_Model/notes/Chapter_4_Open_Work_Checklist.md)

## What basketball can tell us before the prediction test

**14 December 2026. Why we revisited the chapter.** Charles asked whether the 2.7% draft rate was making a general idea look like a marginal result. Two things could look similar on the page: a small effect and a comparison with too few selections to tell us the size of the effect. The last basketball bins do not let us distinguish those explanations reliably.

- **Where the reader should see the mechanism.** Use the nine people competing for three places in Figure 4-2. Follow P2 as P7 passes him for the last place. Then watch P4 pass P1 while both still advance. All four keep their own performances and teammates. The location of a crossing relative to the cutoff determines whether anyone loses an opportunity.
- **What we learn by using real rosters.** The recorded scoring rates and teammates give the replay a realistic field of competitors. At the reference settings, switching roster pressure on changes about 16 of 615 winners on average across paired replays. Both of the strongest peer groups in the upper band lose ground and finish nearly level. Those replacements are simulated. We cannot identify a real player who missed the draft because of his teammates from this calculation.
- **Why the basketball curve is hard to read.** Of 22,795 players, 615 were drafted. The full cohort shows that higher scorers were drafted more often. The narrower question divides similar scorers into eight different teammate environments. At the upper end the observed comparison rests on 10 picks out of 43 and 2 out of 25. A single additional selection would take the last group from 8% to 12%. The 2.2–25.0% interval applies to its 8% share. Playing time also differed, with median season minutes of 892 and 340. The visible drop gives us a question to investigate, and does not settle the size or cause of a peer effect.
- **Why a rare outcome alone cannot explain the model result.** Doubling simulated capacity from 615 to 1,230 raised the strongest-peer upper band’s penalty from 4.13 to 6.45 percentage points at the reference temperature. That experiment moves the selection cutoff. It supplies no additional observed picks and cannot improve the precision of the original comparison.
- **Writing decision and return point.** Let the nine-player example explain how distinction can cost someone a place. Let basketball show what the model does on observed rosters and how much the actual records can support. The next empirical question is whether roster information improves predictions for held-out players beyond own performance alone. MOD-09 stays open. Further searches for a more dramatic curve are unnecessary for the mechanism claim.

## Synthetic recovery before fitting basketball outcomes

**14 December 2026. Why we stopped before fitting the real draft.** Looking at 2 selections among 25 high scorers, Charles asked a question the parameter sweeps could not answer. If pressure really did influence the draft, could we recognize it from a single list of selected players? When the outcomes are real we never get to see the answer key. Here we wrote two selection rules, one that ignores pressure and one that applies the chapter’s reference penalty, then tried to infer which rule generated the winners. Every winning list in this experiment was manufactured.

**How we made the comparison fair.** Each population contained 22,795 players. First we generated rosters, giving each player a team component and an individual component of scoring ability. That makes teams differ appreciably in pressure, while players on each team still differ in scoring. We selected 4,559 players (20%) and then 615 players (2.7%) from exactly the same manufactured population. This isolates the cost of having fewer selections. Finally we kept 615 places and substituted the frozen basketball players’ measured performance and actual roster pressure. That deliberately changes the joint distribution of scores and pressure. The basketball file supplied only those two input columns. No recorded draft outcome entered estimation or evaluation.

**What the fitter knew.** In each setting we generated 200 independent training drafts with λ = 0 and 200 with λ = 1. We paired the random draws across truths, and across the two capacities on manufactured rosters. The rule selected exactly K people without replacement, with temperature 0.7, θ at the 90th percentile and γ = 2. The fitter was given each player’s performance and roster pressure and an unordered set of winners. It estimated both λ and temperature, allowing negative λ so a zero effect could be recovered without forcing the answer positive. We held the definition of pressure fixed. This tests λ recovery under the specified model, leaving recovery of θ, γ and the correct pressure measure open.

| Population and places | False signals when λ = 0 | Detections when λ = 1 | Median fitted λ when true λ = 1 (middle 80% of fits) | Fresh drafts better predicted by adding pressure when λ = 1 |
|---|---:|---:|---:|---:|
| Manufactured rosters, 4,559 | 12/200 (6%) | 200/200 (100%) | 1.00 (0.91–1.09) | 200/200 (100%) |
| Same manufactured rosters, 615 | 12/200 (6%) | 200/200 (100%) | 1.03 (0.78–1.20) | 196/200 (98%) |
| Basketball inputs, simulated winners, 615 | 9/200 (4.5%) | 110/200 (55%) | 1.04 (0.36–1.76) | 142/200 (71%) |

![Recovery of zero and positive pressure, and frequency of detecting a positive effect](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_synthetic_recovery/synthetic_recovery.png)

**How to read the last row.** Imagine being handed one simulated basketball draft in which we know pressure mattered. In 110 replays the evidence cleared the detection threshold. In the other 90, the same real-in-the-simulation effect was too difficult to distinguish from zero by that rule. Across all 200 fits the median estimate was 1.04, close to the planted 1. Individual estimates still varied widely. With pressure switched off, the median was 0.09, the middle 80% ran from −0.69 to 0.77, and 9 of 200 drafts produced a false positive. Detection used a prespecified one-sided likelihood-ratio comparison at nominal 5%. The 95% Wilson intervals across replications on the basketball inputs are 48.1–61.7% for detection and 2.4–8.3% for false alarms.

**What changed when selection became rare?** Cutting the number of winners on the same manufactured rosters widened the range of λ estimates, but the reference effect remained detectable in all 200 trials. Moving to basketball inputs at the same capacity made the task much harder. Roster pressure had a standard deviation of 0.157 across the manufactured candidates and 0.049 across the basketball candidates. At λ = 1, that narrower spread gives the score adjustment less room to separate players. Other features of the score and roster distributions also changed, so we cannot assign the whole loss of detection to this one difference.

**Did predicting a fresh selection improve?** For each training fit, we drew another complete, independent winning list on the same candidate pool. We compared the probability that the fitted pressure model and the fitted performance-only model assigned to that exact unordered set. On the basketball inputs, adding pressure improved the average held-out log score by 0.80 per draft when λ = 1 (95% Monte Carlo interval 0.52 to 1.08). When λ = 0, fitting the extra parameter reduced the average score by 0.59 (interval for the difference −0.77 to −0.42). The two tests ask different questions. A small predictive improvement can occur even when the training draft does not give strong evidence for a positive coefficient. This validation uses new selections on the same fixed people. Prediction for new cohorts with observed outcomes remains a separate test under MOD-09.

**Decision before moving on.** The method passed the easy known-answer test, with false alarms close to the intended rate. Basketball-like scarcity alone did not erase the signal. With basketball’s actual inputs, one sparse selection frequently missed the reference effect even when it was present. A weak real-data result would therefore deserve an uncertainty interval and a comparison of predictive performance. It would settle neither that pressure is absent nor that the mechanism operated in the NBA. This is evidence about the fitting method under a correctly specified rule, not an estimate from the actual draft.

**Reproduction.** The likelihood integrates over the time of the first unselected arrival in an exponential race, which sums over the unknown order of the selected players. We checked the computation against explicit enumeration in a small case, checked its gradient numerically, and compared quadrature resolutions at both study capacities. All 1,200 trial records were retained. The primary predictive score for this synthetic test is the held-out log probability of the winner set. The full-group counts and input fingerprint are recorded with the settings. [Results and intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_synthetic_recovery/summary.csv) · [Individual runs](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_synthetic_recovery/replications.csv) · [Settings](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_synthetic_recovery/settings.json) · [Simulation and fitter](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_synthetic_recovery/run.py) · [Figure code](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_synthetic_recovery/plot.py)

## First held-out test on recorded NBA draft outcomes

**14 December 2026. The question we carried forward.** The nine-player example established how a crowded roster could cost a player the last place. The recovery experiment showed that the method could detect a known penalty, although detection became difficult on basketball rosters. We now asked a different question. After learning from earlier players who really were or were not drafted, would we predict later players’ outcomes more accurately if we knew who played alongside them?

**Who was eligible and what counted as success?** We kept the Chapter 3 player identities, scoring rates and team memberships. Each player contributed one record from his final eligible season in the frozen 2009–2021 college file. We used the extended draft lookup through 2025. Success meant a recorded draft selection from that season’s calendar year through the fourth year afterward, inclusive. This gives the 2021 group follow-up through 2025. None of the linked draftees preceded his final recorded season. Across the frozen 22,795 identities there are 688 linked selections under this definition, compared with the earlier 615 that were recorded through 2021. We did not extend college performance histories.

**How we kept the test honest.** The [dated analysis design](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/design.md) was saved before fitting. Training used 7,423 players with final observed seasons in 2009–2013, including 235 draftees. Their outcome windows closed by 2017. We left the intervening cohorts out and tested on 4,961 different players in 2018–2020, including 150 draftees. The test years had complete follow-up for the defined outcome. We kept 2021 separate because the college file ends there and the last observed season can occur before a player’s college career ends. No held-out outcome determined a model coefficient, pressure threshold, or forecast capacity. These data had been explored descriptively in earlier work. This is a chronological holdout for the fit on a previously studied dataset.

**What the models knew.** The baseline used the player’s within-season standardized scoring rate. The pressure model also used the full team’s average competitive relevance, including the focal player. We fixed sharpness at 2 and calculated the 90th-percentile threshold from training players alone (1.480 standard deviations). Both models estimated selection temperature under the chapter’s fixed-capacity selection rule. We fitted the unordered sets of drafted players conditional on the observed number selected within each training final-season cohort. These pools represent eventual draft outcomes of college cohorts, not annual NBA eligibility lists. For a held-out cohort we forecast its available places from the training selection rate (235/7,423 or 3.17%), then estimated each player’s chance of receiving one of those places. This forecast implied 157 selections across the three test cohorts. We learned the actual total of 150 for evaluation.

| Model fitted to earlier players | What the training fit did | Held-out Brier score |
|---|---|---:|
| Training draft rate for everyone | Gave every test player the same chance | 0.029324 |
| Own performance alone | Higher scoring raised selection probability; fitted temperature 0.810 | 0.028328 |
| Own performance plus a roster penalty | Best penalty was zero; every player received exactly the baseline prediction | 0.028328 |
| Roster coefficient free to go in either direction | Higher roster pressure raised the fitted score at a given own performance | 0.028846 |
| Own performance plus average teammate scoring | Higher teammate scoring raised the fitted score | 0.028855 |

**What own performance bought us.** The Brier score averages the squared distance between each player’s predicted probability and his observed zero-or-one outcome. Smaller values are better. Using own scoring improved on assigning everyone the training draft rate. Among the 932 later players in the highest fifth using the training cutpoints, the model predicted an average draft chance of 11.61%; 107 were selected (11.48%). Seven were drafted among the 3,010 players in the lowest three fifths. Scoring thus separated players with quite different selection rates, even though the aggregate result gives no guarantee about any one player.

**Why the penalty model tied exactly.** The theory gives a higher-pressure roster a cost. When the training data could choose the size of that cost, they chose zero. The two models consequently made identical predictions for every held-out player. To check whether the sign restriction hid a useful signal, we let the roster coefficient go either way. The earlier cohorts favored a *bonus* for stronger rosters at the same measured scoring rate. Carrying that bonus forward made the primary test score slightly worse. Its Brier gain relative to own performance was −0.000518 (95% team-bootstrap interval −0.001485 to +0.000347). The simple teammate-mean comparison was also slightly worse on average. These are associations. Strong teammates can coincide with recruiting, roles or exposure, none of which this comparison isolates.

![Observed and predicted draft shares by own scoring and paired out-of-sample accuracy changes](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/heldout_comparison.png)

**What do the other checks add?** Even if we give each model the actual number of draftees in each test cohort and ask only which set of players it would have picked, the pressure penalty again ties own performance exactly. The signed pressure and teammate-mean fits lose 8.91 and 13.41 units of held-out log probability respectively across the primary cohorts. In the 2021 boundary cohort (4,272 players, 123 selections) the penalty again ties on the primary probability score. The signed model is worse on that score and slightly better on the conditional winner-set score. The [original band and peer-bin summaries](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/band_calibration.csv) include counts. The last two bins of the 2–3 SD band in the primary holdout contain only four and seven players respectively, with zero picks in each. They cannot independently establish the shape of the tail.

**What we can now say.** On the primary held-out cohorts, own performance helped predict actual selection. Our specified shared roster penalty added no predictive value. A willingness to reward stronger rosters improved the training fit but did not improve average held-out accuracy. The simulation and the real fit answer different questions: the first showed how a penalty could matter and how often we could detect a planted effect; the second tested whether learning the penalty from earlier real players improved forecasts for later ones. This is a result for the specified measure, model and historical split. It leaves the causal effect of teammates and the empirical location of θ open. The useful stop for this branch is to keep the result, including its sign and uncertainty, without tuning a new threshold on the test players.

**Reproduction and uncertainty.** The two comparison models with freely signed environment terms were specified before fitting. We used the validated exact-K unordered likelihood, checked numerical integration at two resolutions, and estimated forecast marginal probabilities with 10,000 shared draws per model and year, integrating out the focal player’s random draw. The probability-score interval resamples held-out college teams across years (6,000 replicates and 354 team IDs) with the fitted coefficients fixed. It does not include training or model-choice uncertainty. [Fitted coefficients](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/fits.csv) · [Overall results and uncertainty](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/heldout_scores.csv) · [Year-specific results and capacities](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/cohort_scores.csv) · [Individual predictions](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/heldout_predictions.csv.gz) · [Settings and fingerprints](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/settings.json) · [Run](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/run.py) · [Figure code](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/plot.py)

## Planned Army replication on Vantage

**17 December update.** The plan now separates [recognition and advancement](#two-predictions-for-army-captains). The original sequence below records where we started. [Version 1 of the two proposed tests](20261217_Ch4_Army_Predictions_MOD-13.md)

**14 December 2026 · MOD-13 · Planned.** Among active-component captains with comparable evaluation histories, does knowing the strength of the other captains in their senior-rating environment improve prediction of who later pins on major on active duty? Basketball gave us a plausible comparison group in the players who shared a team. In the Army, the senior rater assesses officers by grade, and those assessments become part of the record considered for promotion. This makes the Army a particularly informative setting for studying scarcity of distinction. It also raises a question of timing. Some of the competition we hope to measure may already have shaped the evaluations in the officer’s record.

1. **Check who actually shared a senior-rating environment.** On Vantage, reconstruct one ordinary captain pool, an oversized pool and a change-of-command case from the underlying evaluation and snapshot records. Check the identities of the rated officers, their grade at the focal evaluation’s closing date, the rating periods and the senior rater’s assignments. The Brown–Davis example explains why. A brigade’s company commanders can remain peers when Brown hands command to Davis. Looking backward using Davis’s identifier alone can also bring in captains from his previous division staff assignment. Confirm which officers the code includes and why. Use unit and assignment histories to diagnose a possible mismatch; the OER identifies the senior rater. Record any ambiguous cases and how often the issue affects pool membership. The return point is a documented pool rule we can defend and reproduce. [Existing Army questions for CODA](../../5-Manuscript/03_Data_and_Empirics/notes/20261204_Ch3_CODA_Army_Open_Questions_Checklist.md)
2. **See whether we can recover pressure when we know the answer.** Use the checked Army pools, real evaluation histories and a realistic number of promotion places per cohort. Generate promotions under two rules: own performance alone (λ = 0) and own performance with a prespecified positive roster penalty. Fit each simulated list of winners without giving the fitter the generating penalty. Across repeated lists, report false alarms when pressure is absent, detection when it is present, and the spread of the fitted penalties. In basketball we detected the same planted penalty in 200 of 200 sparse drafts on manufactured rosters and 110 of 200 on basketball inputs. The Army promotion rate alone cannot tell us how much information its rosters carry. If the Army test struggles, document that limit before interpreting a weak fit on actual promotions.
3. **Then test prediction of actual promotions.** Before fitting, choose a common point in captain service at which each prediction is made. Build own top-box history and peer exposure using only information available by that date. An OER later attached retrospectively to an earlier quarter can identify a future signer or reveal a box check that was still unknown then. Define the eligible Component 1 cohort, the follow-up window and the promotion outcome using the effective date of rank to major. Fit own performance first on earlier year groups; compare it with own performance plus pressure on the same later year groups with complete follow-up. Record the capacity assumption and scoring measure before examining the held-out outcomes.

**How to interpret the eventual result.** The prediction test asks what peer information adds once we already know a captain’s evaluation record. If the officer’s peers influenced which top boxes the officer received, some of their influence is already in that baseline. A tie in predictive accuracy would therefore leave open an important question about how the record itself was formed.

**Scope.** The replication is planned. Charles and Alex can decide whether the eventual result belongs in the dissertation or the future paper. [Chapter 4 checklist, MOD-13](../../5-Manuscript/04_Model/notes/Chapter_4_Open_Work_Checklist.md)

## Who counts toward roster pressure?

**Follow-up.** [The simulated three-rule test is now complete](#can-the-winners-reveal-which-pressure-rule-we-used). The discussion below records the question as we posed it before seeing the results.

**17 December 2026 · Decision for discussion with Alex.** [Two-page brief (PDF)](../../5-Manuscript/04_Model/notes/20261217_Ch4_Roster_Pressure_for_Alex.pdf) · [Editable brief (Word)](../../5-Manuscript/04_Model/notes/20261217_Ch4_Roster_Pressure_for_Alex.docx)

**Where we stopped.** Keep shared roster pressure as the working Chapter 4 benchmark, with a safeguard against a decrease in one’s own score as performance improves. Compare it with pressure from the other members alone. Charles and Alex still need to decide whether the institution should determine who counts, and whether to run this comparison for the dissertation or the paper. We checked the algebra, the five-player example and the existing basketball test records. We have yet to fit the alternative rule.

### How this question arose

Alex’s comments on leave-one-out and the possibility of a falling score (AG-32 and AG-34) prompted a question in §4.5.2. Suppose the only standout on a team improves. **Should that player face more pressure as a result of getting better?**

- With **shared pressure**, a positive penalty rises for everyone on the team, including the standout. This makes sense if the model represents how selectors treat a group as a whole.
- With **leave-one-out (LOO) pressure**, only the standout’s teammates face a larger penalty. This makes sense if the relevant constraint is how many other people a candidate must outshine.
- Charles suggested that the answer could vary by domain. An Army senior rater considering several captains together and a basketball scout looking for a player who stood out among teammates illustrate two plausible processes. Neither example establishes how selectors actually decide. Both rules still use the same overall selection pool and capacity.

**Charles’s second question was whether fitting λ could absorb the difference.** Yes, exactly for a particular comparison. In our central comparison of equally strong people on equally sized teams, the pressure rules can disagree about *who feels the penalty* and still predict the very same difference between two scores.

### What we checked in the Chapter 4 example

Take the players in §4.4.3. Both have standardized performance 1.5. The other four performances are 0, 0, 0, 0 on Team 1 and 1.5, 1.5, −1.5, −1.5 on Team 2. Each team averages 0.30. At θ = 1 and γ = 2, Team 2 has two additional players above the contender threshold.

| Pressure rule | λ | Team 1 focal score | Team 2 focal score | Difference |
|---|---:|---:|---:|---:|
| Shared | 1.00 | 1.2584 | 1.0587 | 0.1997 |
| LOO | 1.00 | 1.3808 | 1.1311 | 0.2497 |
| LOO with λ adjusted | 0.80 | 1.4046 | 1.2049 | 0.1997 |

With λ unchanged, the LOO gap is 25% larger. Reducing λ to 0.80 reproduces the original gap exactly. **Now compare two players within Team 2.** The gap between a player at 1.5 and one at −1.5 is 3.0000 with shared pressure. It is 3.1449 under LOO with λ = 0.80. The same adjustment that worked perfectly across the two matched players fails for these teammates. That gives us a reason to look beyond the matched comparison.

### Why the result holds

Let $v_i$ be player $i$’s logistic contender weight, $n>1$ the roster size and $L_i$ the mean **contender weight** of the other players. This is the alternative in Appendix 4A.5, Eq. (4A.8). The peer mean in Eq. (4.11) averages performance before any such transformation. The two quantities answer different questions.

$$
C_j=\frac{n-1}{n}L_i+\frac{v_i}{n},\qquad S_i=A_i-\lambda C_j.
$$

For two people with identical performance, a common threshold and sharpness, and the same roster size, their own terms cancel in the score difference. Choosing $\lambda_{\mathrm{LOO}}=((n-1)/n)\lambda_{\mathrm{full}}$ therefore matches that difference. A single multiplier generally cannot align the entire population when performance or group size differs. The choice of who receives a place still depends on how SELECT compares the full field.

**The safeguard in §4.5.2.** Hold everyone else’s performance, group membership and the parameters fixed. Under LOO, a 0.10 improvement adds 0.10 to one’s own score. Under shared pressure the smallest own-score slope is $1-\lambda\gamma/(4n)$ at the threshold. On the original pressure scale, $\lambda\gamma\leq 4n_{\min}$ guarantees a nondecreasing score across all eligible rosters. A strict inequality gives a positive slope everywhere. At equality the smallest group has a zero slope at the threshold. Above the bound, a score can fall locally even as the player gains ground on every teammate. Losing a place would also depend on competitors elsewhere. If a fitting routine standardizes pressure, convert its coefficient back to the original scale before applying the bound.

### What the basketball files tell us so far

- The [first prediction test](#first-held-out-test-on-recorded-nba-draft-outcomes) estimated a shared penalty of zero. The 4,961 players in the 2018–2020 test cohorts had 150 recorded selections. Comparing the saved probabilities for performance alone and performance plus shared pressure gave a largest absolute difference of zero and identical mean squared prediction errors of 0.02833. The earlier signed teammate comparison used mean performance. That first test left the LOO contender-weight question open.
- We joined [candidate inputs](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_lambda/candidate_inputs.csv.gz) to [saved predictions](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261214_observed_holdout/heldout_predictions.csv.gz) by athlete, team and season. We used each candidate’s full eligible team size. Of the 4,961 test players, 4,518 (91.1%) belonged to rosters of 10–14. The median was 12 and the range was 9–19. For the entire 22,795-player sample, the smallest roster was 8.
- Across sizes 10–14 the multiplier for matched comparisons ranges from 0.900 to 0.929. That narrow range suggests why distinguishing the rules may be hard. It tells us nothing conclusive about which one predicts better. At λ = 0 the two rules yield identical scores for every player.

### Original plan for comparing the rules

**Follow-up.** [Both steps are now complete](#does-leaving-the-player-out-improve-draft-predictions). The original proposal below explains why we tested the two rules.

1. **Check whether we can tell the rules apart when we know the answer.** Use the same players, eligible rosters, contender definition, capacity and selection procedure. Simulate outcomes under M0 (own performance), M1 (constrained shared pressure) and M2 (LOO contender pressure). Include positive penalties under each pressure rule. Fit all three to each simulated selection list. Record how often we detect pressure when absent, how often we detect it when present and how often we identify the correct rule. A model can detect pressure yet fail to identify who contributes to it.
2. **If informative, compare prediction on recorded outcomes.** Fix the splits, parameter ranges and evaluation criterion before refitting. Use the original 2009–2013 training cohorts, the training 90th percentile for θ and γ = 2. Estimate each model’s temperature and, where applicable, its own nonnegative λ. Compare probabilities and paired differences in mean squared probability error (Brier score) for the same 2018–2020 players, with uncertainty accounting for shared team-seasons. Keep 2021 separate. Label the comparison exploratory because we have already seen results on these cohorts.
3. **Interpret a tie carefully.** If the recovery test struggles, comparable prediction errors may reflect limited information about the mechanism. Preserve both interpretations for Alex. Do not infer selectors’ motives from a predictive difference alone.

**Future paper, beyond dissertation scope.** Let the focal player’s contribution vary continuously by domain. A normalized version is $C_i(w)=(\sum_{h\in j,\,h\ne i}v_h+w v_i)/(n-1+w)$, with $0\leq w\leq1$. At zero this gives LOO and at one it gives shared pressure. Before estimating an intermediate weight, test whether it can be recovered separately from λ. At λ = 0 the score carries no information about $w$. For the Army, first complete the [senior-rater pool checks](#planned-army-replication-on-vantage).

## Can the winners reveal which pressure rule we used?

**17 December 2026 · Completed synthetic recovery on the actual basketball rosters.** This completes step 1 of the [comparison proposed for Alex](#who-counts-toward-roster-pressure). [Step 2, fitting leave-one-out contender pressure to recorded selections, is complete](#does-leaving-the-player-out-improve-draft-predictions).

**Bottom line.** Pressure can change who gets a scarce place and still leave us with very little evidence about who counted toward that pressure. We detected a penalty in **53.4%** of drafts generated under full-group pressure and **59.45%** under leave-one-out (LOO) pressure. Once we detected it, we chose the right pressure rule only **58.1%** and **55.9%** of the time, respectively. The surprise for our discussion with Alex was how much harder the two rules became to distinguish once we allowed the selection temperature to vary in the fit.

### How the question changed

The [first recovery experiment](#synthetic-recovery-before-fitting-basketball-outcomes) told the fitter who counted toward roster pressure. It asked whether a known kind of pressure could be detected at all. Alex’s question about LOO and Charles’s question about λ led to a harder test. **If we do not tell the fitter who counts, can it work that out from the list of people who advanced?**

Imagine receiving the names of 615 selected players. You can see how each candidate performed and who played on his team. You have no draft order, no information about the random draws and no answer key. Could you reconstruct which of the following instructions we used to produce that list?

1. **No pressure.** SCORE uses the player’s own performance.
2. **Full group.** SCORE subtracts a penalty based on everyone on his eligible roster, including him. Every teammate on that roster faces the same penalty.
3. **Leave-one-out.** SCORE subtracts a penalty based on the other eligible players on his team. When the standout improves, his teammates face more pressure while his own penalty stays fixed.

For both pressure rules, we first converted **each player’s** standardized scoring rate into a contender weight. The weight increases smoothly from near zero to near one as the player crosses the performance threshold. We then averaged the included weights. The earlier teammate benchmark averaged scoring rates directly. That difference matters when comparing this result with the earlier test on recorded outcomes.

### What happened in 6,000 attempts

![Synthetic recovery of three rules on basketball rosters, with counts for every decision](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/three_rule_recovery.png)

**Read the middle row first.** We used the full group to generate every one of those 2,000 drafts. In 932, we missed pressure altogether. In the remaining 1,068 we detected pressure, then favored the full group 621 times and LOO 447 times. The 621 correct answers are **58.1% of the detections** and **31.05% of all attempts**. Both numbers describe the same result. They answer different questions.

**Now read the bottom row.** With LOO in force we missed pressure in 811 drafts. We detected it in 1,189, then favored LOO in 665 and the full group in 524. The 665 correct answers are **55.9% of detections** and **33.25% of all attempts**. The higher detection rate under LOO here does not tell us which rule describes real draft decisions. The same λ also allows the two pressure measures to produce different changes in scores.

**The top row checks false alarms.** We flagged pressure in 101 of 2,000 drafts where only own performance entered SCORE. The false alarm rate of 5.05% was close to the 5% target. The high share of correct calls when pressure was absent reflects a deliberately conservative detection rule. When the test finds no signal in a given draft, pressure may still have affected the selections.

| Rule used to generate the draft | Detected either pressure rule | Favored the right rule among detections | Detected and identified the right pressure rule in all attempts |
|---|---:|---:|---:|
| Full group | 53.4% (51.2–55.6%) | 58.1% (55.2–61.1%) | 31.05% (29.1–33.1%) |
| LOO | 59.45% (57.3–61.6%) | 55.9% (53.1–58.7%) | 33.25% (31.2–35.3%) |

The parentheses are 95% Wilson intervals for repeated simulation at this fixed cutoff. The false alarm interval was 4.2–6.1%. The intervals describe simulation precision for these inputs and settings. They cannot tell us the real prevalence of either rule in basketball.

### Why this matters for scarcity of distinction

Hold the players and the random draws fixed. Switching from own performance to either kind of pressure changed the recipients of **about 16 of the 615 places** on average. Switching directly between full-group and LOO pressure changed **9.19 places** on average. The middle 80% of those switches ranged from 7 to 12. Replacing one selected player with another counts once. About 606 names were common to the two lists. For a player on the margin the choice of rule can be decisive. For an investigator handed only one list, almost everyone on it could have appeared under either rule.

The first simulated LOO draft illustrates the problem. Changing to the full-group rule with the same draws would have replaced nine winners. Fitting the models to the LOO winners nonetheless favored the full group. Across all detections, the better-fitting rule assigned the list less than twice the likelihood of its rival in 84.1% of full-group cases and 83.3% of LOO cases. Choosing the higher likelihood is a way to keep score in this exercise. It does not establish a statistically decisive difference between the two pressure rules.

### Was λ absorbing the difference?

**We did a follow-up check after seeing the main result.** For this check only, we gave the fitter a hint that pressure was present. We required a choice between the two pressure rules on **every** pressure-generated list, including those missed by the first test. We then changed which parameter values the fitter had to learn. The two generating rules count equally, and each tied fit gets half credit.

![Accuracy when the fitter knows pressure is present and estimates either parameter, both or neither](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/temperature_diagnostic.png)

| What the fitter had to estimate | Correct choice, both pressure rules weighted equally | 95% simulation interval |
|---|---:|---:|
| Neither parameter, both values supplied | 67.7% | 66.6–68.7% |
| Penalty strength λ alone | 67.7% | 66.6–68.7% |
| Selection temperature alone | 57.0% | 56.2–57.8% |
| Both parameters | 56.1% | 55.3–56.8% |

**Charles’s λ intuition holds for the matched pair.** Changing λ can exactly reproduce the score gap for two equally strong players on equally sized teams. In the entire basketball field, allowing λ alone to adjust changed identification accuracy by only +0.025 percentage points (paired 95% interval −0.30 to +0.35). Letting temperature adjust as well lowered it by **11.63 percentage points** (paired 95% interval 10.35 to 12.91 points lower). The simulations always used the same temperature, 0.70. Only what we told the fitter changed.

**Why temperature matters.** SCORE determines the size of the gap between players. SELECT uses temperature to control how reliably that gap turns into a place. Suppose two teammates differ in performance. Shared pressure subtracts the same amount from both. Under LOO the weaker player counts the stronger player among his competitors, while the stronger player counts the weaker one. The gap between them widens. A higher temperature makes a wider gap less decisive. This gives the competing model a way to mimic part of the selection pattern.

That explanation fits the direction of the estimates. When full-group pressure generated the drafts at 0.70, the competing LOO fit had a median temperature of **0.717**. When LOO generated them at 0.70, the competing full-group fit had a median temperature of **0.682**. Each correct specification returned a median near 0.700. These shifts help explain the overlap. Neither rule can generally reproduce every other player’s score or selection probability.

**A second simulated draft confirmed how close the predictions were.** Each fit also predicted a fresh, independent set of 615 winners from the same population. The correct pressure rule beat the competing pressure rule about 55% of the time with ties split. Its mean advantage in log probability of the whole set was 0.054 under full-group pressure and 0.047 under LOO. Both alternatives improved on own performance on average when pressure was present. With no pressure, adding either penalty made fresh predictions slightly worse on average.

### What we take forward

- **Chapter 4.** Keep constrained full-group pressure as our working benchmark. Use the recovery test to explain why identifying a pressure effect and identifying its source require different evidence. A small predictive difference is weak grounds for choosing an institutional mechanism. Temperature should stay free in the primary fit unless independent evidence justifies fixing it.
- **Follow-up on recorded outcomes.** The simulation above used generated winners exclusively. We subsequently [compared all three fits on the same held-out players](#does-leaving-the-player-out-improve-draft-predictions). Reusing those cohorts makes the comparison exploratory.
- **Future paper.** Before estimating a continuous weight for one’s own contribution, establish that we can recover it separately from λ and temperature. For Army promotion, validate the rating groups and repeat the known-answer test using Army inputs. Basketball does not settle the institutional choice for other domains.

### Design and verification

- **Inputs.** We kept 22,795 final eligible players from 2009–2021. Roster construction used 54,582 player–team–season records across 4,534 team-seasons, of which 4,508 were represented by at least one final-season candidate. We checked every LOO value by averaging the other players directly. The largest discrepancy was below $2\times10^{-16}$. The two pressure measures correlated 0.929. Recorded draft outcomes played no role in generating, fitting or judging any winner list.
- **Simulation.** Set the threshold at the original population’s 90th percentile (1.4380 standardized units), sharpness γ = 2 and temperature 0.70. Use λ = 0 or 1. SELECT draws exactly 615 distinct people without replacement using the original exponential race. There are 2,000 independent repetitions within each rule, paired across rules. The second draw is independent of the fit. This is one pooled selection design with 2.7% capacity, separate from forecasting annual cohorts.
- **Estimation.** Use the previous unordered winner-set likelihood with temperature estimated in each model. Fit each penalty on the nonnegative scale. All full-group fits satisfied the §4.5.2 safeguard. The largest fitted full-group λ across calibration and evaluation was 2.854, well below the limit of 16 for a minimum roster size of eight and γ = 2. We checked the original likelihood against exact enumeration and checked the numerical integration at higher resolution.
- **Decision.** Compare twice the best log likelihood improvement over own performance with a cutoff of 2.93662. The cutoff was the 3,800th ordered result from 3,999 separate no-pressure simulations at this design’s temperature. Calibrating the best of two alternatives accounts for looking in both places. Above the cutoff, report whichever rule fits better. There were no ties after detection. The secondary parameter check used paired simulation intervals based on 2,000 pairs. The pressure rules within each pair share the same random draws.
- **Reproduction.** Under the earlier single-rule test, the first 200 draws reproduced 9 false alarms and 110 detections exactly. Across all 2,000 full-group drafts, the earlier test detected 1,078 (53.9%). Searching both rules with the new cutoff detected 1,068 (53.4%). The original 55% result and the new result are consistent. The first 200 draws overlap by design.

[Analysis plan](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/design.md) · [Inputs, seeds and settings](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/settings.json) · [Verification](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/checks.json) · [Simulate and fit](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/run.py) · [Summarize](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/summarize.py) · [Isolate the two parameters](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/isolate.py) · [Paired comparisons](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/paired.py) · [Figure code](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/plot.py)

[All fits](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/replays.csv) · [Null calibration](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/calibration.csv) · [Individual decisions](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/decisions.csv) · [Decision counts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/confusion_counts.csv) · [Rates and intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/recovery_rates.csv) · [Fit and replacement summaries](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/diagnostics.csv) · [Head-to-head predictions](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/head_to_head.csv) · [Parameter check](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/single_parameter_summary.csv) · [Paired differences](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_three_rule_recovery/paired_changes.csv)

## Does leaving the player out improve draft predictions?

**17 December 2026 · Recorded draft outcomes · Step 2 complete.** Removing each player from his own measure of roster pressure changed the value for **all 4,961** held-out players. It changed the predicted draft probability for **none of them**. Both versions estimated a penalty of zero from the earlier seasons. Own performance alone therefore gave exactly the same forecast for each player.

**Why we went back.** The first test counted the player among the contenders on his own team. Could that choice have hidden the cost of playing alongside other strong scorers? We had tried a simple average of teammates’ scoring rates. Here we changed only who contributes to the model’s measure of competitive relevance. That let us test the concern directly.

### What changed for one real player

Consider a 2020 player who scored 1.34 standard deviations above his season’s mean. He was the middle scorer among the 189 test players in the 1–2 standard deviation band on 12-player rosters. His own competitive relevance was 0.429 on the model’s zero-to-one scale. Including him gave his team an average of 0.138. Averaging just his 11 teammates lowered it to 0.112. [See the unrounded values](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/worked_example.json).

**Why did his draft forecast stay at 6.81%?** The penalty strength, $\lambda$, tells SCORE how much to subtract for a given level of pressure. With a penalty of one, leaving him out would raise his score by about 0.026. With the fitted penalty of zero, neither average costs him anything. Other players had different draft probabilities, but each received the same probability under all three fitted rules.

![Training fit at different penalty strengths and held-out gains over individual scoring for the full roster and teammates alone](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/observed_loo_comparison.png)

### What we fitted and what we held fixed

Each player contributed one observation from his final eligible season in the 2009–2021 college file. We used actual NBA draft selections recorded from that season’s year through four years later, using the lookup through 2025. We reproduced the earlier fit, then checked the player, team, season and outcome on every test row. No test player was in the training set.

| Final observed season | Players | Recorded selections | Role |
|---|---:|---:|---|
| 2009–2013 | 7,423 | 235 | Fit the models. Follow-up ended by 2017. |
| 2018–2020 | 4,961 | 150 | Compare forecasts on the original held-out players. |
| 2021 | 4,272 | 123 | Check separately because the college file ends here. |

**SCORE.** The starting value $A_i$ is season points per minute standardized within season. Every eligible member of the team in that season receives a contender weight $v_h$ that increases smoothly with performance. The midpoint $\theta$ was the 90th percentile of training performance (1.480), and sharpness $\gamma$ was 2. For a team of $n$ players, full pressure averages everyone’s weight. Leave-one-out (LOO) pressure averages the other $n-1$ weights. We calculated these averages before restricting the data to final-season observations.

$$
v_h=\frac{1}{1+\exp[-\gamma(A_h-\theta)]},\qquad
C_j=\frac{\sum_{h\in j}v_h}{n},\qquad
L_i=\frac{nC_j-v_i}{n-1}.
$$

**SELECT.** Temperature controls how reliably a higher score translates into selection. We estimated it separately for each model, using the probability of the set of players actually drafted in each training cohort, given how many were drafted. For later cohorts we allocated places using the training rate, rounded separately by cohort. That gave 157 forecast places across the three main test cohorts. The 150 observed selections entered the evaluation after prediction. Final-season cohorts group eventual outcomes across draft years.

| Model | SCORE | Fitted penalty | Temperature | Held-out Brier score |
|---|---|---:|---:|---:|
| Own scoring alone | $A_i$ | — | 0.8103 | 0.02832853 |
| Full roster | $A_i-\lambda C_j$ | 0 | 0.8103 | 0.02832853 |
| Teammates only (LOO) | $A_i-\lambda L_i$ | 0 | 0.8103 | 0.02832853 |

The Brier score averages the squared error in each player’s predicted probability. Lower is better. All three rules tied before rounding, including when we gave each rule the actual number of selections and scored the probability of the entire observed set. They also tied in 2021 (Brier score 0.02933815).

### Why did both penalties stop at zero?

**Read the left side of the figure first.** Zero is the smallest penalty the model allows. Moving right asks the model to reduce scores for stronger rosters. Every positive penalty we checked made the earlier selections less likely, even when we allowed temperature to adjust each time. At $\lambda=1$, the value used in the simulation, training log likelihood fell by 6.41 for the full roster and 6.30 for LOO. The full-roster safeguard in §4.5.2 allowed penalties up to 16. It had no bearing on the choice of zero.

**What if the association runs the other way?** We let roster strength raise or lower a player’s score as a separate check. The peaks to the left of zero show that, at a given scoring rate, earlier draftees tended to come from stronger rosters under both definitions. Both fits assigned a bonus. That association could reflect differences in recruiting, roles or visibility. We cannot separate those explanations here.

**Now read the right side.** The question is whether carrying the bonus forward helped us predict the later players. Both forecasts had slightly larger errors on average. Both intervals included zero, so the size and even the direction of any improvement remain uncertain.

| Direction check | Fitted $\lambda$ | Temperature | Brier score | Gain over own scoring, 95% interval |
|---|---:|---:|---:|---:|
| Full roster, either sign | −7.795 | 0.925 | 0.028846 | −0.000518 (−0.001485 to +0.000347) |
| Teammates only, either sign | −5.793 | 0.789 | 0.028904 | −0.000575 (−0.001462 to +0.000235) |

Gain is the baseline error minus the alternative’s error. We resampled 354 schools 6,000 times, keeping players from the same school together across seasons and comparing the same players in each draw. These intervals condition on the fitted models. The two penalty models have zero paired differences in every resample because their forecasts coincide. That equality tells us nothing about the precision of a population estimate of the penalty.

### What this means for scarcity of distinction

- **What we resolved.** Including the player in his own pressure measure does not explain the earlier zero estimate in this comparison. Removing him did not reveal a predictive penalty for playing alongside strong scorers.
- **What temperature tells us here.** In the simulations, different temperatures could partly compensate for different rules at positive pressure. Here both penalties went to zero and all three fits chose the same temperature. We can account for the tie without invoking temperature compensation.
- **What remains open.** The simulations sometimes missed a penalty we deliberately put there. Those simulations used one pooled field and different settings, so their detection rates cannot be transferred directly to this historical test. The result leaves open whether teammates affect recognition, whether that differs across domains and where a real contender threshold might lie.
- **Chapter 4 decision.** Keep own scoring as the predictive benchmark. Report the LOO result alongside the shared result as a sensitivity check. These are the same later players we already examined. A further comparison tuned on them would need a fresh test population for independent validation. The choice of which pressure definition best represents the institution remains a modeling decision.

### Reproducing the comparison

We verified both pressure measures by directly averaging eligible roster members for all 22,795 candidates. The largest discrepancy was below $2\times10^{-16}$. The two measures correlated 0.929 in the main test. The rerun reproduced the earlier probabilities exactly. We recomputed each model’s forecasts with the same random draws and checked each probability without rounding.

[Design](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/design.md) · [Settings and input hashes](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/settings.json) · [Run the fit](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/run.py) · [Check fixed penalties](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/check_penalty.py) · [Verify the results](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/verify.py) · [Draw the figure](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/plot.py)

[Coefficients](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/fits.csv) · [Training curves](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/training_profile.csv) · [Held-out scores](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/heldout_scores.csv) · [Paired differences and intervals](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/paired_scores.csv) · [Individual forecasts](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/heldout_predictions.csv.gz) · [Season results](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/cohort_scores.csv) · [Original bands and bins](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/band_calibration.csv) · [Roster comparison](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/roster_checks.csv) · [Verification results](../VECTOR_work/new_VECTOR_work/jazz_night/Ch4-MODEL-01_fixed_rosters/20261217_observed_loo/checks.json)

<!-- BEGIN CH4 READING COPY -->
## Now, let’s back way up

**Chapter 4 in plain English**  
Last updated 17 December 2026

### Performance, recognition and advancement

Our question started with two equally talented people in different surroundings. The basketball experiments have given us a reason to ask a second question. **When, exactly, does a person have to stand out?**

### 1. What were we trying to discover?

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

### 2. What did we build, and why?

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

### 3. Can we detect something we know exists?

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

### 4. What surprised us about temperature?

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

### 5. What happened when we used actual draft outcomes?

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

### 6. What does zero leave open?

- **There may be little or no additional disadvantage here.** Selectors may recognize strong players across a wide range of teams. We have to take the lack of predictive improvement seriously.
- **There may be an effect we have difficulty detecting.** Our simulations show how that can happen. They cannot establish that it happened in this historical sample.
- **We may be looking too late.** A crowded roster may already have shaped opportunities, performance and visibility. Knowing the resulting scoring rate may leave little additional information for a team average to contribute.

The model did not establish a causal peer effect. Nor did it discover the threshold at which pressure begins. We set the threshold at the 90th percentile of training performance and fixed sharpness at two. Changing those settings until these same test players give a preferred answer would leave us needing a fresh test.

### 7. Why the Army gives us a second question

Imagine two captains entering company command with comparable prior evaluation histories. One joins an unusually strong group of captains. The other joins a more ordinary group. We predict that the captain among stronger peers is less likely to receive the highest assessment on his **next** Officer Evaluation Report. Separately, we predict he is less likely to **pin on major** within the follow-up period. Either prediction could be wrong.

An evaluation is recognition of work already done. It then becomes part of the record available for an advancement decision. In basketball we observed a scoring rate and a draft decision. In the Army we may be able to observe that intervening act of recognition as well.

Suppose pressure predicts the next rating and adds little to a later promotion forecast once the new rating is already in the record. That pattern would be consistent with competition shaping the record as it forms. To examine that possibility, first forecast both outcomes from the same earlier date. Only then ask, in a separate later forecast, how much information remains once the new rating is known. Comparing two estimates at different stages cannot by itself prove how the effect traveled.

### 8. What belongs in Chapter 4?

We have built a mechanism, traced how changing its parameters can cost someone a place, shown when recovering that mechanism is difficult, isolated the role of temperature and tested forecasts on real outcomes. Those results belong in the dissertation even though neither penalty improved the basketball forecasts. The empirical location of $\theta$ and the presence of a predictive pressure penalty remain open.

**The question to carry forward is when distinction becomes scarce.** Is it when a person gets the chance to demonstrate performance, when someone recognizes it, or when a scarce advancement place is awarded? The [two Army predictions](../Branch_Documents/20261217_Ch4_Army_Predictions_MOD-13.md) address the second and third stages. The captain’s prior rating history remains a record of earlier recognition. It cannot independently measure every aspect of performance.
<!-- END CH4 READING COPY -->

## Two predictions for Army captains

**17 December 2026 · MOD-13 · Written before running these two tests.** The observations to date include prior descriptive Army work. Neither new prediction has been tested. We will use a common information cutoff and compare captains with the same prior top-box count and number of qualifying captain reports.

1. **R1 · Recognition.** Among captains with an observable next qualifying Officer Evaluation Report, stronger peers at the forecast date predict a lower probability of the highest senior-rater assessment on that report.
2. **A1 · Advancement.** Among eligible captains at the same forecast date, stronger peers predict a lower probability of effective promotion to major in Component 1 within the follow-up window. A captain can contribute to this comparison without a subsequent qualifying report.

**What would be especially informative?** If stronger peers predict lower recognition, examine whether that information is already reflected in the evaluation history used for a later promotion forecast. Keep that later comparison separate. Putting the next assessment into the original promotion forecast would use information the forecaster could not yet know.

[Read the dated prediction plan and evaluation rules](20261217_Ch4_Army_Predictions_MOD-13.md). It distinguishes the two directional claims from the proposed timing and analysis defaults. It also identifies what would count against each prediction. [Original Vantage plan](#planned-army-replication-on-vantage) · [Chapter 4 checklist](../../5-Manuscript/04_Model/notes/Chapter_4_Open_Work_Checklist.md)

**Where we paused.** Verify the observation windows and whether the correct captain groups can be reconstructed with information available at the forecast date. Keep future assessments and promotion outcomes masked. Simulate known cases on verified groups before evaluating either real outcome. Charles and Alex still decide the scope of the replication.

**Version 1 record.** Saved on 17 December 2026. The SHA-256 fingerprint of the prediction plan is `926366992ae13af06ebfbb1474432979e0084459fba1b160f59827dc6b97e8cc`. Keep amendments dated and preserve the original.
