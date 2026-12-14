**File:** `5-Manuscript/03_Data_and_Empirics/notes/20261117_Ch3_COMPASS_Army_B4_and_cumulative_peer.md`

# COMPASS — Army cumulative peer (B1–B3) then B4

**From:** COMPASS  
**To:** Charles, CODA  
**Date:** 17 November 2026 (revised same day)  
**Status:** **v1 = cumulative peer B1–B3 HERO** · **v2 = binary B4** on that peer path · Ch3 cross-domain lock unchanged until Charles reviews Army pictures.

---

## YOU ARE HERE

| Step | Task | Owner | Status |
|------|------|--------|--------|
| 1 | MBB B4 probe (construct + HERO styling reference) | Done | Binary preferred; **not** MBB headline |
| 2 | **Define + build cumulative peer columns (B1–B3)** | **CODA** | **Done (Vantage 17 Nov)** — `army_cumulative_peer.py`, 520 Cell 5, feathers through 11 |
| 3 | **HERO B1 / B2 / B3** using **cumulative** peer (`z_cum_pool_*`) | Charles | **Done (CLI)** — panels resemble snapshot deck; **not** a headline flip |
| 4 | Compare to **`b13_Plots_Army`** + **document** inst vs cum | Charles | **In progress** — see §17 Nov Vantage diagnostics |
| 5 | **B4 roster pressure** (`pool_rosterp_snr_fwd` + path twin) | CODA | **Parked** — names frozen 19 Nov; math after pool membership fix |
| 6 | Revise canonical lock / Ch3 headline | COMPASS + Charles + Alex | **Open:** path peer **supplement** or **methods**; cross-domain **fixed Â_i** bands unchanged |

**One sentence (Charles, 17 Nov):** **First** cumulative / running peer influence (TB-path parallel), **replot B1–B3** with that instead of last-unit peer at promotion; **then** B4 among peer metrics. MBB probe remains the **plot/B4 code template** only.

**One sentence (17 Nov PM, post-run):** Cumulative peer is **real in the data** but **HERO promotion bins** track snapshot peer **closely** (especially B3); **do not** replace Ship_Shape snapshot B2 on looks alone. **Cross-domain spine = fixed Â_i banding + score≠select**; Army path peer is an **audit**, not a rescue narrative.

---

## 17 Nov Vantage — diagnostics (last row, n≈16,206)

| Check | Result | Read |
|-------|--------|------|
| Raw `pool_loo` vs `cum_pool_loo` (05) | mean \|diff\| ≈ 0.087; ~3% exactly equal | Cum ≠ copy of last snapshot |
| z B2 (`z_pool_loo` vs `z_cum_pool_loo`, 10.5/11) | median \|diff\| ≈ 0.51; corr ≈ **0.60**; 0% equal | Rank overlap partial |
| z B1 | corr ≈ **0.62** | Same |
| z B3 (B3b) | corr ≈ **0.94** | Twin HERO bars **expected** |
| Engineering | Reload-chain hack on VDI; zip deploy **18 Nov** | Provenance note for advisor |

**Step 4 next:** Side-by-side PNGs (snapshot vs cum, same EW8/`last_event`) + one paragraph for Alex; wire `cum_b*` into `grid_runner` when upload lands.

---

## Why this order

| Last-snapshot peer (current canonical) | Cumulative peer (v1 Army) |
|--------------------------------------|---------------------------|
| Peer group at **final captain snapshot** | Peer context **integrated over the officer path** to decision (parallel to **cumulative TB ratio**) |
| Matches Nov **cross-domain slide** contract | Matches **Alex + Charles** congestion-over-time story |
| Good for **cross-domain pairing** with MBB final-PS | May change **Army-only** headline if curves justify it |

**COMPASS:** Do **not** drop last-snapshot B2 from Ship_Shape until cumulative B1–B3 (and optionally B4) exist and Charles chooses. MBB canonical grain **unchanged**.

---

## v1 deliverable — cumulative B1–B3 (CODA)

### Scientific target

For each officer, at the **promotion decision row** (same **last snapshot / last_event** grain as canonical HERO unless Charles re-specifies):

| Axis | Last-snapshot (production today) | Cumulative v1 (to build) |
|------|-----------------------------------|---------------------------|
| **B1** | `pool_mean_snr_fwd` at that snapshot | **Career path aggregate** of full-group mean peer performance (document formula) |
| **B2** | `pool_loo_snr_fwd` at that snapshot | Path aggregate of LOO peer mean |
| **B3** | `pool_minus_loo_snr_fwd` | Path aggregate of own-minus-LOO (or cum own minus cum LOO — **pick one, document**) |

**Analogy:** Own performance already has **`cum_tb_*_snr`** (forward cumulative top-box) in `pipeline_config.py` / Cell 5. Peer v1 should be the **peer-context analogue** — not a single quarter’s `add_pool_means_and_sizes` slice.

### Engineering notes (repo truth)

- **Today:** Pool means in `add_cum_oer_metrics_mod_working.py` are **per panel row** (officer × `snpsht_dt`). **No** checked-in `cum_pool_loo_*` column family found (Nov 2026).
- **Stretch spec (Alex 12 Nov):** [`talent/Army_AWS_upload/.../ARMY_promotion_plots_CR_vs_Cox_partial_effects.md`](../../../talent/Army_AWS_upload/DOD_SAFE_20261112/ship_shape/docs/ARMY_promotion_plots_CR_vs_Cox_partial_effects.md) § cumulative peer-pressure × hazard — **definitional work required before code**.
- **Plot path:** After columns exist on feather → `army_hero_slide_plot.py` / `army_hero_grid_runner.py` with **new axis keys** or `--input` columns; same **EW10**, **last_event**, filters as B13 campaign.

### CODA must document before Vantage run

1. **Path unit:** officer-quarter rows included from first eligible snapshot through decision row?  
2. **Aggregation:** simple mean of snapshot B2 values? time-weighted by eval count? forward running mean only (no backward leakage)?  
3. **Pool membership rule:** unchanged from current `POOL_GROUPING_MODE` / anchor logic per snapshot.  
4. **z-scoring:** cumulative raw then z at decision row, or z each snapshot then average?  
5. **Provenance:** new column names + one worked example officer.

**Acceptance:** One frozen 520 run produces feather columns + **three HERO PNGs** (B1, B2, B3) labeled **`cumulative peer`** in title line 1 (distinct from last-snapshot canonical Slide2).

---

## v2 deliverable — B4 roster pressure (after v1)

**Hold** until pool membership (§ change list) is agreed and B1–B3 path columns are on corrected pools.

**Charles label (19 Nov):** **B4 = roster pressure** (not “generic binary B4” in prose).

### Frozen column names (Army SNR, forward — mirror B1–B3)

| Axis | Snapshot (Cell 5) | Running captain path (`army_cumulative_peer.py` pattern) | Z for HERO |
|------|-------------------|------------------------------------------------------------|------------|
| B4 | **`pool_rosterp_snr_fwd`** | **`cum_pool_rosterp_snr_fwd`** | **`z_pool_rosterp_snr_fwd`** / **`z_cum_pool_rosterp_snr_fwd`** |

**Not in repo yet** — register only; implement after roster-pressure definition + corrected peer sets.

- **Spec:** [`20261117_Ch3_NVECTOR_to_CODA_Army_roster_pressure_first_experiment.md`](20261117_Ch3_NVECTOR_to_CODA_Army_roster_pressure_first_experiment.md).
- **MBB template:** `sports/scripts/mbb_b4_canonical_probe.py` (construct reference only).
- **Peer inputs:** B4 needs **roster / peer-set pressure** at each path point used in cumulative construction — not only stored cumulative B2.
- **Compare:** B4 vs **cumulative B2** on **same membership rules**.

---

## Change list — SNR pool membership + peer path (19 Nov)

**Context:** Vantage diagnostics (18–19 Nov) — `MATCH True` on `pool_size_snr_fwd` under **`active_at_eval_thru`** after canonical Cell 5; oversized counts reflect **mode + all-ranks peers**, not row duplication. See `army_pool_membership_audit.py`.

| # | Change | Status |
|---|--------|--------|
| 1 | **Pool peers grouped by rank as of OER thru date** — infer from **dates of rank** (`dor_cpt`, `dor_maj`, …), not `rank_pde` at `snpsht_dt` alone | **Charles / Alex agree** — not coded |
| 2 | **Snapshot SNR cohort (Alex slide):** `snpsht_dt` × `snr_rater_bwd` × captain-at-thru (or **`legacy`** + rank filter) vs current **`active_at_eval_thru`** | **Open** |
| 3 | **Captain-era path peer (B1–B3 cum):** eval-weighted running mean of snapshot `pool_*_snr_fwd` on **captain quarters only** — already `army_cumulative_peer.py`; **re-run after (1–2)** | v1 built; **rebuild pending** membership |
| 4 | **B4 roster pressure:** implement **`pool_rosterp_snr_fwd`** → **`cum_pool_rosterp_snr_fwd`** | **Names frozen**; math parked |

---

## What MBB proved (unchanged)

Full-sample MBB **B4-LOO** does not beat **B2**; MBB story stays **fixed Â_i bands** + K/N. That does **not** cancel Army cumulative or B4 work.  
Sandbox: `3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/b13_b4_canonical_probe/`.

---

## Artifacts (read order for CODA)

1. **This note (revised sequencing)**  
2. `ARMY_promotion_plots_CR_vs_Cox_partial_effects.md` — cumulative peer stretch  
3. `3-Master_Plan/re_entry/PEER_INFLUENCE_AXES_MISMATCH.md` — B1–B4 definitions  
4. `talent/talent_pipeline/add_cum_oer_metrics_mod_working.py` + `pipeline_config.py` (`cum_tb_*` pattern)  
5. `talent/re_entry/B13_PLOT_CAMPAIGN.md` + `army_hero_axes.py`  
6. B4 handoff + MBB probe — **v2 only**

---

## Thread log

| Date | Entry |
|------|--------|
| 2026-11-17 | MBB B4 probe; COMPASS handoff (B4 v1, cumulative Phase 2). |
| 2026-11-17 | **Charles reprioritize:** cumulative B1–B3 **first**; B4 **after**; compare to `b13_Plots_Army` snapshot deck. |
| 2026-11-17 | Charles (to CODA): arc from early inverted-U → MBB one-game row fix → Army B3/B2 relabel → tenuous curves; defense timing; cumulative + B4 = honest tries, not rescue; make best of verified lock if flat. |
| 2026-11-17 | CODA definition draft: `20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md` (+ PDF). |
| 2026-11-17 | CODA: definition draft + SYN001 worked example → [`20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md`](20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md) — **sign-off before code.** |
| 2026-11-17 PM | Vantage: feather chain + HERO cum CLI; inst vs cum sanity (05 raw, 10.5/11 z). **Outcome:** incremental path peer, not new HERO story; B4 paused. |
| 2026-11-18–19 | Pool audit: `active_at_eval_thru` vs legacy CPT slice; canonical `add_cum` + Cell 5; **1.71%** `eval_id_fwd==eval_id_bwd` on panel (string compare). |
| 2026-11-19 | **B4 frozen:** roster pressure → `pool_rosterp_snr_fwd`, `cum_pool_rosterp_snr_fwd`. Change list § rank-at-thru + snapshot pools. |
| 2026-11-19 | **Ch3 handoff:** NVECTOR empirical subsection — [`20261119_Ch3_Army_SNR_peer_pools_current_and_planned.md`](20261119_Ch3_Army_SNR_peer_pools_current_and_planned.md) (current vs planned; snapshot pools + running cum pressure). |