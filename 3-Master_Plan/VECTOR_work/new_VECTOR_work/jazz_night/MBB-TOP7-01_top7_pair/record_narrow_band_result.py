"""Append the completed narrower-band result to the authoritative branch record."""
from pathlib import Path
import json
import pandas as pd
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'sports').is_dir())
t=pd.read_csv(OUT/'narrow_z2_3_HERO_counts.csv')
assert t.n.sum()==733 and t.drafts.sum()==135
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
s=p.read_text();heading='### 10 December 2026 — 733-player narrower-band comparison built'
assert heading not in s
s+='''

### 10 December 2026 — 733-player narrower-band comparison built

**Purpose and authorization:** Charles asked to plot the verified 733-player z = 2–3 subset across leave-one-out peer environments, retaining the current settings and showing counts and uncertainty. This moves from the broad top-7% overview to a narrower candidate performance band.

![733-player narrower-band HERO comparison](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_HERO.png)

**The single analytic change:** Restricted the saved 1,596-player top-7% membership to 2 ≤ own standardized PPM ≤ 3. This retains 733 unique players and 135 draftees (18.4%). All-college coverage, 2009–2021, one final eligible observed record per player, >10 recorded team games, and ≥20 player-team-season minutes remain unchanged. Own scores retain their original full-season standardization; they were neither clipped nor rescaled within the band.

**What stayed fixed on the peer axis:** Retained each player's saved full-roster LOO score and the historical 1st–99th percentile winsorization. Peers were not recomputed using only band members. We declared before viewing rates that we would retain the exact 11 peer intervals from the top-7% HERO (four wider lower intervals, seven finer upper intervals). Every retained player's peer-bin assignment was checked against the preceding plot. This is not a new quantile binning within the narrower band, and it is not the historical Panel 7 sample of 534 repeated player-season records.

**Presentation:** Kept blue/orange meanings and included players/drafted counts. Hatched the two bins with fewer than 30 players. Pointwise 95% Wilson intervals use z=1.96, as before; they are not adjusted for teammate clustering. The y maximum increased from 40% to 50% solely to show the upper interval in bin 9 (42.1%) and its label without clipping. The dashed line now marks this subset's 18.4% draft rate. No bin was dropped or merged.

**Exact counts from lower to higher peer environment:** 8/46, 10/68, 16/106, 23/129, 22/107, 18/99, 15/65, 12/48, 8/32, 1/13, and 2/20. Corresponding rates: 17.4%, 14.7%, 15.1%, 17.8%, 20.6%, 18.2%, 23.1%, 25.0%, 25.0%, 7.7%, and 10.0%.

**What we learned:**

- The observed shape rises irregularly from roughly 15–18% in the lower peer bins to 23–25% in bins 7–9, followed by lower rates in the last two peer bins. Narrowing own performance therefore retains a visible high-peer-tail decline on this fixed-bin display. It is not a smooth or strictly monotonic inverted U: the last bar rises slightly from the penultimate bar.
- The tail is sparse: bin 10 has one drafted player out of 13 (95% interval approximately 1.4–33.3%), and bin 11 has two out of 20 (approximately 2.8–30.1%). The visible difference is suggestive descriptive evidence, not an established statistically reliable downturn. No significance test, fitted curve, or causal claim was added.
- Own-performance bin means range approximately from z=2.313 to 2.420 across these peer intervals. That is useful context for comparability, but a common range and similar means do not guarantee matching score distributions or eliminate other differences between environments. These remain observed scoring rates, not identical latent talent.
- This result follows the top-7% comparison on the same data construction. It does not establish that z = 2–3 is the uniquely relevant band of excellence, or locate an empirical/model-fitted theta. Its 18.4% selection rate is conditional on the band, not the full-population draft rate.

**Validation and files:** Verified 733 unique players, 135 positive outcomes, complete coverage of all 11 bins, and unchanged peer-bin membership relative to the saved top-7% file. Inspected the rendered plot for legibility and full uncertainty intervals. [PNG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_HERO.png), [SVG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_HERO.svg), [counts/intervals/edges and own-score means](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_HERO_counts.csv), [player membership](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_player_membership.csv.gz), [provenance](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_provenance.json), and [reproduction script](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/build_narrow_band.py).

**Current return point:** Review this candidate-band comparison before changing any further settings. The completed progression is now: full population → top-7% naive/HERO pair → z = 2–3 peer comparison on a nested subset. The sparse upper bins and remaining within-band performance variation are recorded limitations, not reasons to search for a prettier curve. No manuscript edits, cross-domain changes, model fits, or figure locks were made.
'''
p.write_text(s)
assert heading in p.read_text()
print('Updated branch record:',p)
