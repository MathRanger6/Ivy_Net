# Canonical HERO — peer environment pair (B2)

**Status:** Locked for presentation / cross-domain slides (Nov 2026).  
**Source decks:** `5-Manuscript/Ship_Shape/b13_Plots_Canonical/` (Slide1 title · Slide2 Army · Slide3 MBB · `Slide4_tenure.png`).

---

## One sentence (Alex)

**Peer pressure is summarized the same way in both domains:** leave-one-out mean of peer performance (B2), z-scored, binned into **10 equal-width** ventiles on a **single exit row** per person; outcome is **success at that exit window** (Army: promotion event on last snapshot; MBB: ever-drafted on final college player-season).

---

## Lock table

| Layer | Army | MBB |
|-------|------|-----|
| **Plot family** | HERO | HERO |
| **Peer axis** | **B2** — `z_pool_loo_snr_fwd` (LOO pool mean, forward SNR, z-scored) | **B2** — z-scored `poolq_loo` (LOO teammate mean PPM z) |
| **Bins** | **10**, **equal width** (EW) | **10**, **equal width** (EW) |
| **Row grain** | Last snapshot per officer (Cell 11) | `last-ps` — one row per athlete at `max(season)` |
| **Outcome Y** | `outcome=last_event` — `event==1` on that snapshot | `Y=ever` — ever-drafted on that row |
| **Sample / band** | `full` (not BoE) | ALLT panel post QC; not +DFT unless noted |
| **Army filters** | `min_pool=3`, `min_group=3`, zero-OER drop as in grid | — |
| **MBB filters** | — | `min20`, `mg10`, seasons **2009–2021**, winsor **0.01–0.99** on roster x |
| **Display** | Bold title line 1: `ARMY HERO · B2 · full sample · z-scored …` · grain line 2 · **n in bars** | Same pattern: `MBB HERO · B2 · full sample · z-scored poolq_loo` · MBB spec line 2 · **n in bars** |

### Tenure (third canonical panel — 17 Nov 2026)

| Layer | Tenure |
|-------|--------|
| **Plot family** | HERO (tenure slide panel) |
| **Peer axis** | **B2** — department leave-one-out mean career publication rate (`decision_loo`, `loo_mean`) |
| **Bins** | **10**, **equal width** (EW) — see small-*n* note below |
| **Row grain** | **Decision year** — one row per resolved assistant exit (389); censored and transfers out |
| **Outcome Y** | **Tenure** in department (1) vs **attrition** (0) on that row |
| **x-scale** | **Raw career rate** (pubs/career year), not z-scored (unlike Army/MBB canonical) |
| **Filters** | High/medium OpenAlex match; resolved only; whole department at decision year for LOO |
| **Figure** | `tenure_sandbox/hero/HERO_tenure_ew10_decision_dept_loo_infHM_canonical_slide.png` |
| **Sensitivity** | `HERO_tenure_q10_decision_dept_loo_infHM` (10 **quantile** bins, ~39/bin) for stable bin counts when discussing the jagged curve |

**Small-n:** With *n* = 389, EW10 puts only **2** people in the lowest bin; read tail bins with caution. Q10 remains the appendix reference for equal-sized groups until/unless tenure *x* is z-scored or *n* grows.

Purple slug: **B2 · 10 BINS · EW · DECISION COHORT · TENURE Y**

Purple slide slug (deck annotation):

- Army: **B2, 10 BINS, EW, LAST EVENT**
- MBB: **B2, 10 BINS, EW, FINAL SEASON PS, DRAFT EVER Y=1**

---

## What this pair is *not*

- **Not B1** (full-pool mean with self) or **B3** (own minus LOO) for the canonical peer-environment slide — keep those in appendix decks (`b13_Plots_Army`, sensitivity tabs).
- **Not MBB `all-ps`** or **`season` Y** for the headline pair — see `b13_Plots_MBB` for row/outcome sweeps.
- **Not forcing** the same *shape* (Army monotone promotion gradient vs MBB mild top-bin softening); the contract is **matched construction**, not matched curvature.

---

## Outcome alignment (crosswalk)

| | Army `last_event` | MBB `ever` on `last-ps` |
|---|-------------------|-------------------------|
| **Rows in plot** | 1 per officer, last snapshot | 1 per athlete, last college PS |
| **Y = 1** | Promotion **on that snapshot** | **Ever** drafted (draft lookup) |
| **Sensitivity** | `--outcome ever_promoted` on same grain | `--y-draft-mode season` on same grain |

Document the one-line difference on the slide; do not imply identical estimands.

---

## References in repo

| Artifact | Path |
|----------|------|
| Canonical PNGs (exported) | `5-Manuscript/Ship_Shape/b13_Plots_Canonical/Slide{2,3}.png` |
| Army binning deck | `5-Manuscript/Ship_Shape/b13_Plots_Army/` |
| MBB player-season deck | `5-Manuscript/Ship_Shape/b13_Plots_MBB/` |
| MBB CLI | `sports/scripts/pass_a_empirical_bundle.py` |
| MBB row/Y knobs doc | `sports/sports_pipeline/y_draft_mode.py` (module docstring table) |
| Army HERO plotter | `talent/re_entry/army_hero_slide_plot.py` (`--outcome`, `--n-bins`, `--bin-method`) |
| MBB notebook driver | `talent/talent_pipeline/b13_sports_heroes.ipynb` |

---

## MBB reproduction (no Army edits required)

From repo root, equivalent to canonical slide 3:

```bash
python sports/scripts/pass_a_empirical_bundle.py \
  --season-min 2009 --season-max 2021 \
  --panel-rows last-ps --y-draft-mode ever \
  --roster-x poolq_loo \
  --n-bins 10 --poolq-binning equal_width \
  --output-tag b13_canonical_ew10_loo \
  --output-root 3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/b13_sports_heroes
```

Notebook: set `N_BINS_LIST = [10]`, `PANEL_LIST = ("last-ps",)`, `Y_MODE_LIST = ("ever",)`, `ROSTER_X_LIST = ("poolq_loo",)`, `BINNING = "equal_width"`.

---

## Tenure reproduction

```bash
python tenure/scripts/tenure_pass_a_decision_hero.py \
  --n-bins 10 --bin-method equal_width \
  --x-metric decision_loo \
  --output-tag ew10_decision_dept_loo_infHM_canonical
```

Quantile sensitivity: same command with `--bin-method quantile --output-tag q10_decision_dept_loo_infHM`.

---

## Army reproduction (when ready — reference only tonight)

```bash
python talent/re_entry/army_hero_slide_plot.py \
  --axis b2 --direction fwd --scale z --band full \
  --n-bins 10 --bin-method equal_width \
  --outcome last_event \
  --input big_dfs/df_pipeline_10_5_cox_zscored.feather
```

(Grid runner may still default to EW8 until explicitly updated — single-panel command above is the lock.)

---

## Thread log

| Date | Note |
|------|------|
| 2026-11-17 | Lock recorded from `b13_Plots_Canonical`; Army code unchanged this session. |
| 2026-11-17 | Tenure EW10 B2 decision cohort added; `Slide4_tenure.png` in Ship_Shape. |