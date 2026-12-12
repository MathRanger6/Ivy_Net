from pathlib import Path
import json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
heading='### 11 December 2026 — three-band EW8 and EW16 views with a tighter vertical scale'
entry='\n\n'+heading+"""

**Question and reason:** Charles asked to preserve the four-band plots, omit the purple 3.0–3.5 SD series, and enlarge the remaining curves visually. Purple's sparse 100% cell had required a 0–100% scale that compressed the three lower bands.

**What changed:** New EW8 and EW16 presentation variants show only blue 1.5–<2.0, orange 2.0–<2.5 and green 2.5–<3.0 SD. Both use 0–60% vertically, covering all observed proportions. Upper confidence limits exceeding 60% are marked by upward arrows (one in EW8, four in EW16); full untruncated limits are retained in the count tables. Hollow markers still identify cells with fewer than ten players; empty cells remain gaps.

**What stayed fixed:** The original count tables supply the curves directly. No rebinning, score standardization, winsorization, outcome update or peer recomputation was performed. Omitting purple as a focal-player series does not remove those players from the teammate environments used to calculate other players' saved LOO scores. Their contributions remain wherever included in the original peer construction. All four-band originals remain intact.

**Displayed population:** The three bands contain 2,417 players / 331 recorded draftees in the full 2009–2025 sample, and 1,983 / 294 after excluding 2024–2025 final observed seasons. These totals are smaller solely because purple is not displayed.

**Why retain the right-hand panel?** Charles asked again what this exclusion does. The full sample codes no recorded draft selection through 2025 as zero; a recent player could be drafted later. The right panel removes all players whose final observed season is 2024 or 2025, including already-drafted players. Removing only zeros would mechanically raise the rates. This checks whether the shape depends on recent cohorts with shorter follow-up. It is not a fixed-follow-up analysis, a censoring adjustment, or proof that all earlier outcomes are settled; the two panels also differ in cohort composition. For these three bands the exclusion removes 434 players, including 37 recorded draftees and 397 zeros.

**What this view makes easier to see:** EW8 gives a smoother view of the better-supported blue band and the orange/green terminal declines. The earlier-season blue endpoint is essentially flat (16/91 versus 4/23). EW16 exposes more within-range variation and sparse green tail cells; the earlier-season green peak is 2/4 (50%), followed by 1/6, an empty bin, and 0/7. The gap must not be read as a zero. Greater visual separation comes from the tighter axis, not stronger statistical evidence. Uncertainty remains wide in the upper tail. No preferred bin count, causal interpretation or band-of-excellence boundary is established.

"""
rel='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'
for n in [8,16]:
    stem=f'product_B_three_half_SD_1p5_3_9_25_EW{n}'
    m=json.loads((OUT/(stem+'_provenance.json')).read_text())
    assert m['preservation_verified'] and m['same_bin_counts_rates_intervals_verified']
    entry+=f'**{n} equal-width bins, three bands**\n\n![Three bands with {n} peer bins]({rel}{stem}_overlay.png)\n\n'
    entry+=f'[PNG]({rel}{stem}_overlay.png) · [SVG]({rel}{stem}_overlay.svg) · [counts and full intervals]({rel}{stem}_counts.csv) · [membership]({rel}{stem}_membership.csv.gz) · [provenance]({rel}{stem}_provenance.json)\n\n'
entry+=f'**Validation and return point:** Both images visually checked; every displayed count, rate and interval equals its corresponding original four-band value. Source and earlier artifact hashes verified unchanged. [Reproduction]({rel}build_product_B_three_band_views.py). Both requested views are complete; manuscript and canonical settings remain unchanged.\n'
s=p.read_text()
assert heading not in s
p.write_text(s+entry)
assert p.read_text()==s+entry
print('Recorded three-band views, preservation checks, and explanation of recent-cohort exclusion.')

