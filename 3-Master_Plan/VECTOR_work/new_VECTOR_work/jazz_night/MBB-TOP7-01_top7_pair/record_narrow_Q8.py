"""Document the binning comparison while preserving all preceding results."""
from pathlib import Path
import hashlib,json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'sports').is_dir())
meta=json.loads((OUT/'narrow_z2_3_Q8_provenance.json').read_text())
for name,h in meta['original_files_unchanged_sha256'].items():assert hashlib.sha256((OUT/name).read_bytes()).hexdigest()==h
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
s=p.read_text();heading='### 10 December 2026 — eight peer quantile bins, original retained'
assert heading not in s
s+='''

### 10 December 2026 — eight peer quantile bins, original retained

**Question and change:** Charles requested eight quantile bins for the same 733 players to avoid the very small upper-tail cells, shown alongside the existing fixed-interval plot. Changed only the assignment of peer scores to bins. All player identities, own-performance limits (z = 2–3), draft outcomes, full-roster leave-one-out scores, historical winsorization, time window, and eligibility rules are unchanged. The original plot, SVG, counts, membership and provenance files were preserved in place and their SHA-256 fingerprints checked before and after creation of the new outputs.

![Same 733 players: original fixed intervals versus eight quantile bins](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_fixed_vs_Q8.png)

**Binning and uncertainty:** Eight quantile intervals were computed from the saved peer scores within this 733-player band, without using outcomes to choose boundaries. Equal peer scores stay together; no ties were split. Each bin has 91 or 92 players. Both displays retain the same 0–50% vertical scale, the 18.4% reference line, and pointwise 95% Wilson intervals (z = 1.96; no teammate-cluster adjustment). The paired display redraws the original result from its saved counts; the original image file remains untouched.

**Color and axis clarification requested by Charles:** In the fixed-bin display, four blue intervals each span approximately 0.136 peer-score z units; seven orange intervals each span approximately 0.102. The bars occupy equal widths on the page despite unequal score widths. This gives finer resolution and relatively more display space to the upper peer range. Colors identify interval widths, not ability bands, player types, or significance. Heights show draft rates, not histogram counts or probability density. The eight-quantile-bin version uses one color: bins have approximately equal numbers of players but varying widths in peer-score units. Its bin-number axis is likewise not a uniform numerical peer-score axis.

**Quantile-bin counts from lowest to highest peer environment:** 16/92, 14/92, 12/91, 19/92, 18/91, 17/92, 21/91, 18/92. Rates are 17.4%, 15.2%, 13.2%, 20.7%, 19.8%, 18.5%, 23.1%, and 19.6%.

**What changed in the picture:** The dramatic-looking extreme-tail drop in the fixed-interval display becomes a modest final-bin decline, from 23.1% (21/91) to 19.6% (18/92). The final quantile bin's 95% interval is approximately 12.7–28.8%; the preceding bin's is 15.6–32.7%. No formal difference or shape test was run. This display does not establish a clear inverted U.

**Why the difference is informative:** The final quantile bin spans peer scores approximately 0.271–0.645 and contains 27 players/7 drafts from old bin 8, all 32/8 from old bin 9, all 13/1 from old bin 10, and all 20/2 from old bin 11. Thus the original two sparse extreme-tail bins (3 drafts among 33 players) are combined with 59 neighboring players containing 15 drafts, producing 18/92. The data were not removed or changed. Quantile binning provides more observations per bar at the cost of averaging over a broader upper-peer range. The original display isolates that extreme range but has much greater sampling uncertainty there. Neither view alone establishes whether the localized decline reflects a stable population relationship.

**Files:** [Paired PNG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_fixed_vs_Q8.png), [paired SVG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_fixed_vs_Q8.svg), [standalone Q8 PNG](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q8.png), [Q8 counts, boundaries, and intervals](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q8_counts.csv), [player membership](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q8_membership.csv.gz), [old-to-new bin counts](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_fixed_to_Q8_counts.csv), [settings and preservation checks](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/narrow_z2_3_Q8_provenance.json), and [reproduction script](../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/build_narrow_Q8.py).

**Return point:** Both versions remain available as a documented binning sensitivity comparison. Review them together; do not replace the old plot or select a preferred binning solely because it yields the desired shape. No further sweep, model fit, manuscript edit, or figure lock was made.
'''
p.write_text(s)
assert heading in p.read_text()
print('Branch record updated; original files verified unchanged.')
