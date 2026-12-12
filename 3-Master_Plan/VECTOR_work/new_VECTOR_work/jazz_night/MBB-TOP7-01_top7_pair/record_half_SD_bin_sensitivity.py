from pathlib import Path
import json
OUT=Path(__file__).resolve().parent
ROOT=next(p for p in OUT.parents if (p/'datasets/mbb').is_dir())
p=ROOT/'3-Master_Plan/Branch_Documents/MBB-TOP7-01_top7_naive_HERO_pair.md'
heading='### 11 December 2026 — four-band overlay sensitivity: 12, 10 and 8 equal-width bins'
entry='\n\n'+heading+"""

**Question:** Keep the same four disjoint own-performance bands and compare 12, 10 and 8 equal-width peer-environment bins with the preserved 16-bin overlay.

**Only change:** The number and resulting boundaries of equal-width peer bins. The horizontal range stays fixed at the EW16 endpoints; each version uses common boundaries across all four bands and both panels. Player identities, final seasons, own scores, LOO peer scores, outcomes, band definitions, inherited winsorization, colors, counts and pointwise 95% Wilson intervals remain unchanged. All versions retain the same 0–100% vertical scale for comparison. Lines connect observed proportions; they are not fitted curves. Hollow markers indicate fewer than ten players.

**Unchanged samples:** Full 2009–2025: 2,496 players / 351 recorded draftees across the four bands. Excluding all 2024–2025 final-season players: 2,054 / 313. The exclusion applies regardless of outcome and removes 442 players including 38 draftees. Zero means no recorded selection through 2025. Excluding recent final seasons does not guarantee complete follow-up and is not a censoring adjustment.

**What we learned:**
- Coarser bins reduce some fluctuations and increase cell counts, at the cost of combining neighboring peer environments. These are alternative summaries of the same observations, not independent replications.
- The orange 2.0–2.5 SD band's endpoint is sensitive to the boundaries. With 12 bins, the full-sample final pair rises from 1/12 (8.3%) to 2/14 (14.3%); with 10 bins it falls from 6/21 (28.6%) to 2/16 (12.5%); with 8 bins it falls from 7/31 (22.6%) to 2/19 (10.5%). The earlier-season panel also rises at the endpoint with 12 bins and falls with 10 or 8. A claim of a stable final-bin decline would therefore overstate this evidence.
- The green 2.5–3.0 SD band ends with zero recorded selections in all three versions: full denominators 9, 9 and 10; earlier-season denominators 7, 7 and 7. This persists under these equal-width choices but remains a small-sample observation with wide uncertainty, not zero underlying draft probability.
- Purple 3.0–3.5 SD remains sparse. With 12 and 10 bins its penultimate cell is 1/1 and its final cell is 0/2 in both panels. Eight bins combines the tail into 2/3 and 1/3. The apparent 100% spike disappears simply by regrouping the same players. Even at eight bins, five of its eight cells have fewer than ten players.
- Blue 1.5–2.0 SD is better supported. At eight bins the earlier-season final pair is effectively flat: 16/91 (17.6%) and 4/23 (17.4%). This should not be described as a pronounced tail downturn.
- We have not selected a preferred bin count or a band-of-excellence boundary. All prior equal-width and quantile sensitivities remain relevant; this exploration is descriptive.

"""
rel='../VECTOR_work/new_VECTOR_work/jazz_night/MBB-TOP7-01_top7_pair/'
for n in [12,10,8]:
    stem=f'product_B_half_SD_1p5_3p5_9_25_EW{n}'
    m=json.loads((OUT/(stem+'_provenance.json')).read_text())
    assert m['preservation_verified'] and m['same_players_scores_outcomes_as_EW16_verified']
    entry+=f'**{n} equal-width bins**\n\n![Four performance bands, {n} equal-width peer bins]({rel}{stem}_overlay.png)\n\n'
    entry+=f'[PNG]({rel}{stem}_overlay.png) · [SVG]({rel}{stem}_overlay.svg) · [counts and intervals]({rel}{stem}_counts.csv) · [band summaries]({rel}{stem}_summary.csv) · [membership]({rel}{stem}_membership.csv.gz) · [provenance]({rel}{stem}_provenance.json)\n\n'
entry+=f'**Validation:** All three figures visually inspected. Player identities, scores and outcomes checked against preserved EW16 membership. Bin counts account for every band member. Combined middle-band counts reproduce the preceding 2–3 SD EW8/EW10 results. Source and previous artifact hashes remain unchanged. Reproduce with [the parameterized builder]({rel}build_product_B_half_SD_bin_sensitivity.py), using --bins 12, 10 or 8.\n\n**Return point:** Requested bin comparison complete. EW16 and every earlier version remain intact. No manuscript edits or canonical-setting changes.\n'
s=p.read_text()
assert heading not in s
p.write_text(s+entry)
assert p.read_text()==s+entry
print('Appended three bin comparisons; previous branch record preserved.')

