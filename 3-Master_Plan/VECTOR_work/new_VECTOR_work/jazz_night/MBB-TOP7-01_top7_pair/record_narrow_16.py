"""Append this requested resolution comparison; do not replace earlier records."""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'sports').is_dir())
m=json.loads((OUT/'narrow_z2_3_Q16_EW16_provenance.json').read_text())
assert m['ymax']==.5
for name,h in m['preserved_files_sha256'].items():assert hashlib.sha256((OUT/name).read_bytes()).hexdigest()==h
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
s=p.read_text();heading='### 10 December 2026 — sixteen quantile and sixteen equal-width bins'
assert heading not in s
s+='''

### 10 December 2026 — sixteen quantile and sixteen equal-width bins

**Question and motivation:** Charles requested both Q16 and EW16 for the same 733 players, retaining the earlier plots. His concern was that quantile bins lose local detail where strong focal players face the strongest peer environments. We had tried Q8 in response to the earlier concern about very small tail counts, not because quantile binning had been established as the correct scientific standard. This run documents the tradeoff between resolution in peer-score units and observations per bin.

![Four preserved binning views of the same 733 players](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_four_binnings.png)

**Only analytic change:** Added 16 quantile intervals and 16 equal-width intervals on the existing saved LOO peer scores. Q16 uses quantiles within the 733-player band, retains ties together, and has 45–46 players per bin. EW16 divides the same observed peer-score range, approximately -0.6140 to 0.6447, into 16 intervals of width 0.0786684. Both methods use right-closed intervals with the lowest endpoint included. All bins are populated; no players or bins were dropped. All 733 unique players and 135 outcomes remain accounted for in both versions.

**Everything else held fixed:** Own PPM z = 2–3, original full-season score standardization, all eligible colleges, 2009–2021, one final eligible observed season, >10 recorded team games, ≥20 total player-team-season minutes, full-roster LOO means, historical 1st–99th percentile peer winsorization, and pointwise 95% Wilson intervals (z=1.96; no clustering adjustment). The new comparisons use the same 0–50% y scale. Own scores were not clipped or rescaled. Earlier plots, counts, memberships, and provenance files remain unchanged; fingerprints verify preservation. The upper plots in the four-view comparison reproduce the saved fixed-bin and Q8 counts.

**Q16 counts (drafted/players, lower to higher peer environment):** 8/46, 8/46, 7/46, 7/46, 5/45, 7/46, 10/46, 9/46, 10/45, 8/46, 8/46, 9/46, 11/45, 10/46, 9/46, 9/46. The final four rates are 24.4%, 21.7%, 19.6%, and 19.6%. The last two bars therefore do not show a further decline.

**EW16 counts:** 5/29, 4/20, 7/44, 7/52, 10/55, 14/87, 11/69, 17/83, 16/82, 14/68, 10/44, 8/32, 6/26, 4/17, 1/10, 1/15. The final five rates are 25.0%, 23.1%, 23.5%, 10.0%, and 6.7%. Bins below 30 players are hatched. The last two 95% intervals are approximately 1.8–40.4% and 1.2–29.8%; the visible tail decline remains imprecisely estimated.

**What we learned:**

1. Charles's concern about tail resolution is borne out by the boundaries. The last Q16 interval spans approximately 0.4002–0.6447 (width 0.2445), about 3.1 times the uniform EW16 width. Even Q16 groups much of the high-peer range together. Q8 was wider still. Equal-count binning improves the minimum count but does not preserve a constant local resolution along the peer-score axis.
2. EW16 shows a localized drop in the extreme peer range. It does not by itself establish a reliable effect: its last two bins contain one draftee each, and changing a small number of outcomes would materially alter their rates. Q16 has more balanced counts but averages over that localized range. These are complementary descriptive views, not competing proofs that the phenomenon exists or does not exist.
3. Bin numbers across methods are not equivalent environments. Saved numerical boundaries must accompany any direct tail comparison. The original and quantile plots use ordinal bin-number axes; EW16's uniform intervals preserve equal increments in the underlying peer-score scale.
4. The horizontal variable remains mean teammate performance excluding the focal player. A high mean does not uniquely identify a superstar teammate or count players above theta. This comparison cannot yet identify which roster compositions cause a pattern, fit BOE borders, or establish a causal effect.

**Outputs:** [Q16 versus EW16 PNG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q16_vs_EW16.png), [four-view PNG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_four_binnings.png), [Q16 versus EW16 SVG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q16_vs_EW16.svg), [Q16 counts/edges/intervals](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q16_counts.csv), [EW16 counts/edges/intervals](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_EW16_counts.csv), [joint player membership](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q16_EW16_membership.csv.gz), [settings and preservation evidence](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q16_EW16_provenance.json), and [reproduction script](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/build_narrow_16.py).

**Return point:** Review these requested views together before selecting a presentation standard. No method has been selected because it produces a stronger downturn. The scientific question is local variation across peer environments; bins are representations of the observations, not the mechanism. No additional sweep, shape test, fitted model, manuscript edit, or figure lock was made.
'''
p.write_text(s)
assert heading in p.read_text()
print('Recorded Q16/EW16 comparison; earlier files verified unchanged.')
