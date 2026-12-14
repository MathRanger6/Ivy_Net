# Exploratory memo — position × draft-status distribution matrix

**Written:** 10 December 2026  
**Status:** Exploratory / archive — systematic permutation of **scope** × **metric** for Ch.3 position read; not a replacement for manuscript season-$z$ panels unless promoted later.

**Pooled PPM in this bundle:** **raw only** ($\sum\text{pts}/\sum\text{mins}$). No within-season performance $z$ composites here. (Manuscript script still emits $z$ and raw in [`outputs/20261209_ch3_ppm_by_position/`](outputs/20261209_ch3_ppm_by_position/).)

**Driver:** [`sports/scripts/ch3_position_distribution_matrix.py`](../../../sports/scripts/ch3_position_distribution_matrix.py)  
**Artifacts:** [`outputs/20261210_EXPLOR_position_distribution_matrix/`](outputs/20261210_EXPLOR_position_distribution_matrix/) — eight labeled 3×3 composites (G/F/C × all / drafted / no draft match), four group-summary CSVs, manifest JSON.

**Reproduce:**

```bash
python sports/scripts/ch3_position_distribution_matrix.py --run
```

---

## Definitions (locked for this exploration)

| Term | Meaning |
|------|---------|
| **Cohort** | Canonical **last-ps** spine: seasons **2009–2021**, team-season **mg10**, season minutes **min20**, ever draft indicator `Y_draft`; **22,795** athletes (verified vs membership file). |
| **Pooled PPM** | One value per player: **sum points ÷ sum minutes** over the relevant game set. **Not** the mean of per-game PPMs. **Raw scale only** in A1 and B4. |
| **Per-game rows** | ESPN box games with **`minutes > 0`**; one row per played game. Per-game PPM = points ÷ minutes that game. |
| **Final season (block A)** | **Last college season** on the panel row; per-game metrics use only games in that `(athlete_id, season)`. |
| **Career window (block B)** | All **played** games in 2009–2021 for cohort athletes. |
| **Position — pooled panels** | ESPN label on last-ps `(season, athlete_id, team_id)`; hybrids / unavailable excluded from G/F/C histograms. |
| **Position — per-game panels** | ESPN label on each game’s `(season, athlete_id, team_id)`. |
| **3×3 layout** | Rows: guard, forward, center. Columns: all athletes in row position; drafted (`Y_draft=1`); undrafted with **no** draft-match flag (same as manuscript comparison scripts). |

**Counts (manifest):** ~1.41M career-window game rows; ~544k final-season game rows.

---

## Block A — final college season

Natural progression: **one season, player-level pool** → **same season, game-level** variation.

### A1 — pooled raw season PPM (player-level)

![A1 final season pooled raw PPM](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_A1_final_season_pooled_raw_ppm_composite_3x3.png)

Single number per athlete: total points over total minutes in the **final** season. Same object as manuscript season PPM on the last-ps row, **raw** scale.

### A2 — per-game PPM (final season only)

![A2 final season per-game PPM](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_per_game_ppm_A_final_season_per_game_composite_3x3.png)

Heavy right tail vs A1; single-night spikes and low-minute games visible. Position varies game-to-game when ESPN label does.

### A3 — per-game points

![A3 final season per-game points](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_per_game_points_A_final_season_per_game_composite_3x3.png)

### A4 — per-game minutes

![A4 final season per-game minutes](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_per_game_minutes_A_final_season_per_game_composite_3x3.png)

**Short read (A):** A1 is the season summary Pass A and peer memos emphasize; A2–A4 show **dispersion within** that season. Drafted vs undrafted separation, if any, is easiest to read on A1 and A3; A2 mixes efficiency noise with usage.

---

## Block B — career window (2009–2021 played games)

Progression: **game-level career tape** → **career pool** analogue of A1.

### B1 — per-game PPM (career window)

![B1 career per-game PPM](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_per_game_ppm_B_career_window_per_game_composite_3x3.png)

### B2 — per-game points

![B2 career per-game points](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_per_game_points_B_career_window_per_game_composite_3x3.png)

### B3 — per-game minutes

![B3 career per-game minutes](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_per_game_minutes_B_career_window_per_game_composite_3x3.png)

### B4 — pooled raw career PPM (player-level)

![B4 career pooled raw PPM](outputs/20261210_EXPLOR_position_distribution_matrix/EXPLOR_20261210_position_distribution_matrix_B4_career_window_pooled_raw_ppm_composite_3x3.png)

**Short read (B):** B4 matches “career box PPM” used in game LOO pair picking; B1–B3 are the underlying game draws. Compare **A1 vs B4** for “final season rate” vs “whole career rate”; compare **A2 vs B1** for within-season vs pooled-over-careers game-level shapes.

---

## File index (labeled panels)

| ID | File suffix | Scope | Metric |
|----|-------------|-------|--------|
| A1 | `_A1_final_season_pooled_raw_ppm_` | Final season | Pooled raw PPM |
| A2 | `_per_game_ppm_A_final_season_per_game_` | Final season games | Per-game PPM |
| A3 | `_per_game_points_A_final_season_per_game_` | Final season games | Points |
| A4 | `_per_game_minutes_A_final_season_per_game_` | Final season games | Minutes |
| B1 | `_per_game_ppm_B_career_window_per_game_` | Career window games | Per-game PPM |
| B2 | `_per_game_points_B_career_window_per_game_` | Career window games | Points |
| B3 | `_per_game_minutes_B_career_window_per_game_` | Career window games | Minutes |
| B4 | `_B4_career_window_pooled_raw_ppm_` | Career window | Pooled raw PPM |

Supporting tables: `*_A_final_season_per_game_*_summary.csv`, `*_B_career_window_per_game_*_summary.csv` (and pairwise distance CSVs per scope).

---

## Older folders (partial overlap)

| Folder | What it covered |
|--------|-----------------|
| [`outputs/20261209_ch3_ppm_by_position/`](outputs/20261209_ch3_ppm_by_position/) | Season-level **$z$ and raw** PPM composites (manuscript-oriented). |
| [`outputs/20261210_ch3_game_stats_by_position/`](outputs/20261210_ch3_game_stats_by_position/) | Career + final-season **points/minutes** only (no unified A1–B4 labels). |

This matrix run is the **canonical labeled bundle** for scope × metric exploration with **raw-only pooled PPM**.

---

## Explicitly not in scope

- Within-season **$z$** histograms for pooled PPM in this bundle (user: **raw only**).
- **0-minute** games / DNP overlays for PPM denominators.
- Game-level LOO teammate scatter (see [`20261209_Ch3_EXPLOR_game_ppm_vs_same_game_LOO_teammate_ppm.md`](20261209_Ch3_EXPLOR_game_ppm_vs_same_game_LOO_teammate_ppm.md)).