from pathlib import Path
import json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
heading='### 11 December 2026 — add three-band EW10 and EW12 on the same 0–60% scale'
entry='\n\n'+heading+"""

**Question:** Extend the three-band presentation to 10 and 12 equal-width bins, preserving all previous versions.

**Design:** Display blue 1.5–<2.0, orange 2.0–<2.5 and green 2.5–<3.0 own-PPM SD bands. Purple is omitted only as a displayed focal-player series; teammate scores are not recomputed. Both new figures retain the shared 0–60% y-axis, colors, counts, pointwise 95% Wilson intervals and small horizontal offsets of the preceding EW8/EW16 views. Upward arrows identify interval limits beyond the display (two in EW10; three in EW12). Full interval values remain saved.

**Population and follow-up unchanged:** Full 2009–2025: 2,417 players / 331 recorded draftees. Excluding all 2024–2025 final observed seasons, regardless of outcome: 1,983 / 294. Zero means no recorded selection through 2025, not lifetime nonselection. The right panel checks sensitivity to shorter follow-up in recent cohorts; it does not establish complete follow-up or adjust for censoring.

**What the comparison shows:** Removing purple makes the existing curves easier to inspect without changing their numerical values. At EW10 the orange final pair declines in both panels (full 6/21 to 2/16; earlier 6/19 to 2/11). At EW12 the orange final pair rises instead (full 1/12 to 2/14; earlier 1/11 to 2/9), after a decline from bin 10. This distinction remains important: a tail pattern should not be described as invariant to bin boundaries. Green ends with zero observed selections in both new views (0/9 full; 0/7 earlier); those small counts and wide intervals remain visible. These are alternative descriptive summaries of the same players, not independent confirmations or a selection of a preferred band.

"""
rel='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'
for n in [10,12]:
    stem=f'product_B_three_half_SD_1p5_3_9_25_EW{n}'
    m=json.loads((OUT/(stem+'_provenance.json')).read_text())
    assert m['preservation_verified'] and m['same_bin_counts_rates_intervals_verified'] and m['ymax']==.6
    entry+=f'**{n} equal-width bins, three bands**\n\n![Three bands with {n} peer bins]({rel}{stem}_overlay.png)\n\n'
    entry+=f'[PNG]({rel}{stem}_overlay.png) · [SVG]({rel}{stem}_overlay.svg) · [counts and full intervals]({rel}{stem}_counts.csv) · [membership]({rel}{stem}_membership.csv.gz) · [provenance]({rel}{stem}_provenance.json)\n\n'
entry+=f'**Validation:** Visually inspected both figures. Counts, rates and uncertainty match the preserved four-band source tables exactly. Existing three-band EW8/EW16 and all four-band plots and data passed hash-preservation checks. [Reproduction]({rel}build_product_B_three_band_views.py) with --bins 10 12.\n\n**Return point:** Three-band views now exist at 8, 10, 12 and 16 equal-width bins on a common 0–60% scale. Every previous version remains intact. No manuscript or canonical-settings changes.\n'
s=p.read_text()
assert heading not in s
p.write_text(s+entry)
assert p.read_text()==s+entry
print('EW10/EW12 three-band comparison appended; earlier branch entries preserved.')

