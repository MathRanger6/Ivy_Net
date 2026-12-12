from pathlib import Path
import csv,json,hashlib
O=Path(__file__).resolve().parent
D=O/'player_centroids_v1_20261211'
A=D/'own_band_045_050_peer_rates_EW8_20261211'
rows=list(csv.DictReader((A/'bin_rates_counts_and_comparability.csv').open()))
text="""### 11 December 2026 — draft rates within the 0.45–0.50 centroid PPM band

#### Question and motivation

Charles asked: “Let's plot draft rates across peer environments for the 0.45–0.50 PPM band, with counts and uncertainty, for both season views. Check minutes and own PPM across bins, keep the earlier plots, and update our branch record.”

The purpose is to compare recorded selection among players with similar observed own scoring rates in different teammate environments. This follows the LOO audit, which showed why negative own-versus-peer regression slopes should not themselves be interpreted as congestion. We retain low-minute players because limited opportunity alongside strong realized performance is part of the research question. This is not a search for filters that manufacture an inverted U.

#### Locked definitions and display choices

- Own band: 0.45 ≤ arithmetic mean game PPM < 0.50. This is the mean of game ratios, not total points divided by total minutes.
- One equally weighted observation per player per view. All seasons averages the eligible games across 2009–2025; final eligible season uses the existing final player-team-season choice. All coordinates use the same eligible positive-minute games.
- Peer coordinate: each player's arithmetic mean of the saved same-game leave-one-out teammate PPM. It is realized peer scoring performance, not fitted roster pressure or pregame talent.
- Existing eligibility is unchanged. No new game-count or minutes floor, no removal of low-minute players, and no change to outcome labels.
- Eight common equal-width bins span 0.18–0.61, the pooled observed support rounded outward to hundredths. Exact edges: 0.18, 0.23375, 0.28750, 0.34125, 0.39500, 0.44875, 0.50250, 0.55625, 0.61. Bins are left-closed/right-open, with the final upper boundary included. Axis labels are rounded.
- The band was selected in the previous entry; peer headcounts were inspected and these edges chosen before calculating peer-specific draft rates. The marginal distribution of own PPM among draftees informed the earlier band choice, so this remains exploratory rather than preregistered.
- Full-range plots retain all eight bins. A companion detail plot shows bins 1–4 without rebinning, covering 1,278 of 1,298 all-season players and 1,890 of 1,929 final-season players. It supplements, not replaces, the full plot.
- Error bars are pointwise 95% Wilson binomial intervals. They are not adjusted for shared teams/games or multiple comparisons. The accompanying PPM/minutes bars describe distributions (median, middle 50%, 10th–90th percentiles), not confidence intervals.

#### Results and full accounting

All seasons includes 1,298 players and 137 recorded draftees (10.55%). Final eligible season includes 1,929 players and 164 recorded draftees (8.50%). Only 582 players are in both bands; these are not matched-player estimates of changing the averaging period.

| View | Bin | Peer PPM interval | Drafted / players | Draft rate | 95% Wilson interval | Mean own PPM | Median minutes/game |
|---|---:|---|---:|---:|---:|---:|---:|
"""
for r in rows:
 view='All seasons' if r['view']=='All seasons' else 'Final season'
 interval=f"{float(r['peer_left']):.5f}–<{float(r['peer_right']):.5f}" if int(r['peer_bin'])<8 else '0.55625–0.61000 (inclusive upper)'
 text+=f"| {view} | {r['peer_bin']} | {interval} | {r['recorded_draftees']} / {r['players']} | {float(r['draft_rate']):.2%} | {float(r['ci95_low']):.2%}–{float(r['ci95_high']):.2%} | {float(r['own_ppm_mean']):.4f} | {float(r['minutes_median']):.2f} |\n"
text+="""

#### What we learned

The three well-populated middle bins (2–4) show increasing recorded draft shares in both views: 7.0%, 11.9%, 16.7% in all seasons and 5.7%, 9.5%, 13.3% in final season. This is a descriptive pattern, not an estimated causal benefit of stronger peers.

All four upper bins have zero recorded drafts: together 20 all-season players and 39 final-season players. The first of those bins contains 16 and 30 players respectively; the remaining bins contain only 1–6 apiece. The 0/30 final-season bin has a Wilson upper bound of 11.35%, while 0/1 has an upper bound of 79.35%. Thus zero observed drafts does not establish a zero underlying probability, and the high-end shape cannot be treated as a well-established threshold or stable inverted U.

Own PPM is closely aligned in bins 2–4: mean values are approximately 0.470–0.473 in both views, with substantial overlap of the within-band distributions. This removes a large change in average own scoring rate as an immediate explanation of the middle-bin pattern, but does not equate talent, roles or measurement precision.

Opportunity differs materially. Median mean minutes fall across bins 2–4 from 29.1 to 27.3 to 21.5 in all seasons, and 31.4 to 29.5 to 25.5 in final season. In bin 5 they fall further to approximately 4.1 and 4.8 minutes. Median observed game counts in bin 5 are nine in both views, versus 66/82/41.5 in all-season middle bins and 31/32/31 in final-season middle bins. The upper peer tail therefore combines stronger realized teammate scoring with limited playing time and fewer observed games for many focal players.

This is precisely why the opportunity check matters to the scarcity-of-distinction question. It motivates examining these players and their game experiences without deleting them. It does not establish that stronger teammates caused limited opportunity or nonselection. Roles, team selection, opponents, measurement variation, and other factors remain possible explanations.

Draft follow-up remains as inherited: 277 all-season band members and 430 final-season band members have last observed seasons in 2024–2025. This is a recency count, not an adjudicated count of remaining eligibility or censoring. The outcome is “recorded draft by 2025”; no recorded draft is not necessarily lifetime nonselection. No follow-up exclusion was introduced here.

#### Decisions and next question

Keep this band, all eight bins, both season views, and the low-minute players. Do not rename this interval an established band of excellence or infer a model threshold from its turning point. The comparison establishes that similar mean game scoring rates coexist with quite different opportunity distributions.

A useful next question is whether the middle-bin pattern and upper-tail nonselection persist within comparable opportunity ranges, while keeping low-opportunity players visible as their own group. That would separate descriptions of opportunity from peer environment without silently excluding the very players of interest. It has not been run in this step.

#### Outputs and checks

"""
files=[
('Full eight-bin rates, counts and uncertainty','draft_rates_EW8_full_range.png'),
('Detail of the populated range, unchanged bins','draft_rates_EW8_populated_range.png'),
('Own-PPM and minutes distributions across bins','own_PPM_and_minutes_across_EW8_bins.png'),
('Complete bin counts, rates, intervals and comparability summaries','bin_rates_counts_and_comparability.csv'),
('Selected player membership and centroid values','band_player_membership.csv.gz'),
('Cohort totals','cohort_totals.csv'),
('Provenance, interval validation and preservation fingerprints','provenance.json')]
for label,f in files:text+=f"- [{label}]({f}).\n"
text+="""
Checks reconciled band totals and all bin assignments, verified Wilson intervals against statsmodels, and confirmed prior figures, source centroids and the existing interactive explorer were unchanged. Figures were visually inspected and footer spacing corrected. No manuscript or interactive explorer was edited.
"""
(A/'README.md').write_text(text)
prefix='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/player_centroids_v1_20261211/own_band_045_050_peer_rates_EW8_20261211/'
for _,f in files:text=text.replace(']('+f+')',']('+prefix+f+')')
(A/'branch_append.md').write_text(text)
pointer='\n\n### 11 December — narrow-band draft-rate comparison\n\nSee [0.45–<0.50 PPM band: rates, uncertainty, own performance and minutes](own_band_045_050_peer_rates_EW8_20261211/README.md). Earlier plots and the interactive explorer remain unchanged.\n'
readme=D/'README.md'
if pointer not in readme.read_text():
 with readme.open('a') as f:f.write(pointer)
print('Saved full findings, tables, motivation and branch append payload.')

