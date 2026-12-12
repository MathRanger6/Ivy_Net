# PEER response — Chapter 3 PPM distributions by basketball position

**Date:** 9 December 2026  
**To:** Charles and NVECTOR  
**From:** PEER  
**In reply to:** [`20261209_NVECTOR_to_PEER_Ch3_PPM_position_comparison.md`](20261209_NVECTOR_to_PEER_Ch3_PPM_position_comparison.md)

**Manuscript:** No Word/Markdown edits were made. Suggested wording below is for your review.

---

## What was done

1. Added a standalone driver: [`sports/scripts/ch3_ppm_by_position_comparison.py`](../../../sports/scripts/ch3_ppm_by_position_comparison.py) (reuses `pass_a_empirical_bundle._prepare_hero_panel` with **2009–2021**, **mg10**, **min20**, **ever** `Y_draft`, **`last-ps`** — same spine as the retained Ch.3 figures).
2. Attached ESPN `athlete_position_name` at each player’s **final observed** `(season, athlete_id, team_id)`; required one consistent label per key (0 inconsistent keys).
3. Produced **six** single-status three-panel histograms (G/F/C × all / drafted / no match × perf_z and raw PPM), **two** 3×3 composites (rows = position, columns = draft status; perf_z and raw PPM), plus group summaries, pairwise distances, player-level table, and manifest under:

   **`5-Manuscript/03_Data_and_Empirics/notes/outputs/20261209_ch3_ppm_by_position/`**

4. Left all **September 2015 ASSORT** artifacts untouched.

**Reproduce** (from repo root; needs Python with **SciPy**, e.g. `/opt/anaconda3/bin/python3`):

```bash
/opt/anaconda3/bin/python3 sports/scripts/ch3_ppm_by_position_comparison.py --run
```

Manifest: [`outputs/20261209_ch3_ppm_by_position/CH3_20261209_ppm_by_position_manifest.json`](outputs/20261209_ch3_ppm_by_position/CH3_20261209_ppm_by_position_manifest.json)

---

## Cohort verification

| Check | Result |
|--------|--------|
| Players after `last-ps` | **22,795** |
| Recorded draft matches (`Y_draft=1`) | **615** |
| vs `jazz_night/04_canonical_naive/canonical_player_membership.csv.gz` | **0** symmetric difference on `athlete_id`; draft counts match |

Panel path: 54,582 qualifying player–team–season rows → within-season PPM z on that full set → LOO (with pool winsor as in Pass A) → `filter_panel` → **`last-ps`** (max season; transfer tie → max minutes on that season).

---

## How this differs from the recovered 2015 ASSORT figure

| | **ASSORT 2015** | **This run (Ch.3 canonical)** |
|--|-----------------|--------------------------------|
| Seasons | 2015 only | **2009–2021**, one row per player |
| N (G / F / C panels) | 2,310 / 1,602 / 347 | **12,215 / 8,329 / 1,655** |
| PPM scale | Raw season PPM only | **Principal:** within-season **z**; **supplement:** raw PPM |
| Draft split | Not plotted | **All / Y=1 / no lookup match** |
| Hybrid labels excluded from panels | 8 | **596** (345 guard/forward, 214 forward/center, 16 not available, plus rare strings) |
| Population rule | Rotation-audit 2015 pool (4,267) | **Canonical** mg10 + min20 + `last-ps` |

The 2015 figure supports the **qualitative** memory that guard and forward **raw** scoring-rate histograms overlap; it is **not** the Ch.3 sample and did not include draft-status splits.

---

## Position counts (main panels only)

| Status | Guard | Forward | Center | Excluded hybrid/unavailable |
|--------|------:|--------:|-------:|----------------------------:|
| All | 12,215 | 8,329 | 1,655 | 596 |
| Recorded draft match | 288 | 258 | 44 | 25 |
| No recorded draft match | 11,927 | 8,071 | 1,611 | 571 |

**Small group:** **44** drafted centers — interpret center–guard/center–forward contrasts among draftees cautiously.

---

## Principal scale — within-season standardized PPM (`perf_z`)

**Medians (IQR)** on the final-season cross-section:

| Group | Guard | Forward | Center |
|-------|-------|---------|--------|
| All | −0.024 (−0.75, 0.74) | −0.013 (−0.74, 0.75) | **−0.286** (−0.95, 0.55) |
| Drafted | 1.48 (0.97, 2.07) | 1.42 (0.84, 1.92) | 1.41 (1.06, 1.92) |
| No draft match | −0.057 (−0.77, 0.69) | −0.055 (−0.77, 0.68) | **−0.332** (−0.97, 0.47) |

**Pairwise distances (all players, standardized z):**

| Pair | Median diff (A−B) | Wasserstein | KS **D** | KS p-value |
|------|-------------------|------------|---------|------------|
| Guard vs forward | −0.011 | 0.024 | 0.012 | 0.45 |
| Guard vs center | +0.262 | 0.196 | 0.097 | ≈ 1.6×10⁻¹² |
| Forward vs center | +0.273 | 0.203 | 0.105 | ≈ 1.3×10⁻¹³ |

Among **recorded draft matches**, standardized distributions are much closer (e.g. guard vs center Wasserstein **0.147**, KS **D** 0.14, **p** 0.39; **n_center** = 44).

**How to read the distances**

- **Wasserstein distance** (here, in **z units**): average amount of mass you would move to morph one empirical distribution into the other along the PPM-z axis. Guard–forward **0.024** is small; guard–center **~0.20** is visibly larger.
- **KS D**: maximum vertical gap between the two empirical CDFs (0–1). **D** = 0.10 means cumulative proportions differ by up to 10 percentage points somewhere on the line. **No fixed “acceptable” D** is claimed here.

**Do not** treat large KS p-values for guard–forward as proof of equivalence. **Do not** treat small p-values for center contrasts as proof of positional unfairness — centers are fewer and structurally lower on **scoring rate**; the analysis does not adjust for role or minutes.

---

## Supplement — raw season PPM

| Group | Guard median | Forward median | Center median |
|-------|-------------:|---------------:|--------------:|
| All | 0.310 | 0.312 | **0.278** |
| Drafted | 0.491 | 0.482 | 0.475 |
| No draft match | 0.306 | 0.307 | **0.274** |

Guard vs forward: medians within **0.002** PPM; Wasserstein **~0.0026** (all players). Center raw medians are **~0.03–0.04** PPM lower; KS tests vs guard/forward reject equality at conventional levels in the full and no-match groups (see [`CH3_20261209_ppm_by_position_pairwise_distances.csv`](outputs/20261209_ch3_ppm_by_position/CH3_20261209_ppm_by_position_pairwise_distances.csv)).

Histograms: per-status `CH3_20261209_ppm_by_position_{perf_z,raw_ppm}_{all,drafted,no_draft_match}.png`; **composites** `…_perf_z_composite_3x3.png` and `…_raw_ppm_composite_3x3.png`.

---

## Interpretation limits (unchanged from handoff)

- Describes **recorded scoring rate** by ESPN position label on the **final** team-season — not full talent, defense, or draft propensity.
- **`Y_draft=0`** = no entry in the frozen lookup through 2021, not verified never drafted.
- Does **not** establish that position is unrelated to **selection** (position could predict draft through channels other than PPM level).
- Does **not** validate the same-performance / different-peers placeholder.

---

## Draft vs current Word prose (X.5 / definitions block, ~page 8)

**Current draft text (verified 9 Dec):** States distributions were “visually similar” overall and by drafted/non-drafted; still contains **`[OPEN — SCOUT: POSITION COMPARISON PLOTS …]`**.

**Evidence now verified**

- Comparisons on the **canonical 22,795 / 615** sample **with draft-status splits** are saved (this run).
- **Guard vs forward:** raw and standardized distributions are **very similar** in shape and location for the full cohort and for players without a lookup match; among **recorded draftees**, standardized high-performer distributions overlap strongly.
- **Centers:** **materially lower** median standardized PPM and raw PPM in the full cohort and no-match group; **not** a separate “failure” of standardization — season z still leaves a center shift because centers score less per minute on average in this box-score measure.

**Still open / should be qualified**

- “Visually similar” for **all three** positions is **too strong** if read as G = F = C; **center** is shifted down on scoring rate.
- “Non-drafted” → prefer **no recorded draft match**.
- **596** players carry hybrid or non-standard position strings and are **not** in the three main panels (2015 had only 8 such rows).
- No equivalence test; KS p-values are reported for transparency but are **not** the headline.

---

## Suggested replacement text (for Charles/NVECTOR — **X.5**, replace position paragraph + remove OPEN block)

**Location:** `20261202_Ch3_basketball_section_DRAFT.docx`, definitions subsection immediately after the standardized PPM sentence (current block beginning “Player position was considered…”), **before** “Group. The group is the team…”

**Suggested prose:**

> Player position was considered as a potential source of systematic differences in the performance measure. Using ESPN game-box position labels on each player’s final observed team-season, we compared within-season standardized points per minute and raw scoring rates across guards, forwards, and centers on the same 22,795-player sample described above, overall and separately for players with and without a recorded draft match through 2021. Hybrid or unavailable labels (596 players) are summarized separately and are not reassigned to the three main categories. Among guards and forwards, distributions overlap heavily on both scales; among players with a recorded draft match, all three positions concentrate at high standardized scoring rates. Centers in the full cohort show lower median scoring rates than guards or forwards (roughly 0.03 points per minute and about one-quarter of a within-season standard deviation on the standardized scale), so the three labels are not interchangeable for this box-score measure. These comparisons describe observed scoring rates by recorded role; they do not establish statistical equivalence across positions, comparable measurement of non-scoring talent, or absence of any association between position and draft selection.

**Figures added (9 Dec 2026):** Manuscript `figures/` copies:

- **3×3 composite (recommended for Word):** [`../figures/Ch3_ppm_by_position_perf_z_composite_3x3_20261209.png`](../figures/Ch3_ppm_by_position_perf_z_composite_3x3_20261209.png)
- **All-players column only:** [`../figures/Ch3_ppm_by_position_perf_z_all_20261209.png`](../figures/Ch3_ppm_by_position_perf_z_all_20261209.png)
- **Captions:** [`../figures/Ch3_ppm_by_position_perf_z_all_20261209.caption.md`](../figures/Ch3_ppm_by_position_perf_z_all_20261209.caption.md) · index [`../figures/Ch3_ppm_by_position_figures_README.md`](../figures/Ch3_ppm_by_position_figures_README.md)

**Suggested in-text sentence** (after the position paragraph):

> Figure X.3 shows the comparison on the standardized scale for the full sample and by draft-record status.

**Remove entirely:** the `[OPEN — SCOUT: POSITION COMPARISON PLOTS …]` bracketed note once you adopt verified wording and insert the figure in Word.

---

## Deliverables checklist

| Item | Path |
|------|------|
| Script | `sports/scripts/ch3_ppm_by_position_comparison.py` |
| Manifest | `notes/outputs/20261209_ch3_ppm_by_position/CH3_20261209_ppm_by_position_manifest.json` |
| Group summary | `…/CH3_20261209_ppm_by_position_group_summary.csv` |
| Pairwise distances | `…/CH3_20261209_ppm_by_position_pairwise_distances.csv` |
| Player values | `…/CH3_20261209_ppm_by_position_player_values.csv` |
| Figures (6 per-status PNG + 2 composite) | `…/{perf_z,raw_ppm}_{all,drafted,no_draft_match}.png`; `…/{perf_z,raw_ppm}_composite_3x3.png` |
| **Manuscript figure (3×3 composite)** | [`../figures/Ch3_ppm_by_position_perf_z_composite_3x3_20261209.png`](../figures/Ch3_ppm_by_position_perf_z_composite_3x3_20261209.png) |
| **Manuscript figure (all column)** | [`../figures/Ch3_ppm_by_position_perf_z_all_20261209.png`](../figures/Ch3_ppm_by_position_perf_z_all_20261209.png) |
| Composite (raw PPM, output only) | `…/CH3_20261209_ppm_by_position_raw_ppm_composite_3x3.png` |

---

## Decision (closed 9 Dec 2026)

Charles requested the supplemental figure(s). **`perf_z` 3×3 composite** is the recommended Word insert; single-column **all** panel kept as optional.