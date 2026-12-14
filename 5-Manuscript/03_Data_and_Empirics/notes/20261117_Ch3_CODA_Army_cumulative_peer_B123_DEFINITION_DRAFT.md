**File:** `5-Manuscript/03_Data_and_Empirics/notes/20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md`

# Army cumulative peer (B1–B3) — v1 definition draft for sign-off

**From:** CODA  
**To:** Charles (sign-off before Vantage grid)  
**Date:** 17 November 2026  
**Status:** **DRAFT — no code, no Vantage run**  
**Sequencing:** COMPASS v1 ([`20261117_Ch3_COMPASS_Army_B4_and_cumulative_peer.md`](20261117_Ch3_COMPASS_Army_B4_and_cumulative_peer.md)). **B4 on hold** until after cumulative HERO review. **Ch3 / MBB canonical B2 unchanged.**

---

## What problem this solves

Today’s **canonical Army HERO** (Ship_Shape Slide2) bins on **`z_pool_loo_snr_fwd` at the last captain snapshot** — terminal peer context only. Alex + Charles want a **path** peer summary **parallel to forward cumulative own TB ratio** (`cum_tb_fwd_snr` / `tb_ratio_fwd_snr`), so a late transfer to an “easy” pond does not dominate the peer story.

**v1 deliverable:** New feather columns + **three HERO PNGs** (B1, B2, B3) whose **title line 1 includes `cumulative peer`**, same **EW10**, **`last_event`**, and B13 filters as the existing deck. Charles compares to `5-Manuscript/Ship_Shape/b13_Plots_Army/` (last-snapshot).

---

## Analogy to existing own-performance path (repo)

In `add_cum_oer_metrics_mod_working.py`, **own** forward SNR performance at each snapshot row is:

- Count senior-rater-checked evals completed by that date → `cum_evals_fwd_snr`
- Count top blocks → `cum_tb_fwd_snr`
- **`tb_ratio_fwd_snr = cum_tb_fwd_snr / cum_evals_fwd_snr`** (ratio at the career clock on that row)

Pool columns today (`pool_mean_snr_fwd`, `pool_loo_snr_fwd`, `pool_minus_loo_snr_fwd`) are **instantaneous** — built by `add_pool_means_and_sizes` on **that row** with `POOL_GROUPING_MODE` (default `active_at_eval_thru`). **No** `cum_pool_*` family exists in git as of 17 Nov 2026.

**v1 peer path rule:** aggregate **instantaneous B1/B2/B3** over the officer’s **eligible captain-path rows** using the **same eval increment clock** as `cum_evals_fwd_snr`, then expose the **path-end value** on the **last snapshot** for HERO.

---

## 1. Path rows included

| Rule | Detail |
|------|--------|
| **Officer** | One `pid_pde` |
| **Panel** | Rows in the **Cox-ready time-varying frame** after Cell 10 windowing (same rows partial-effect / TV Cox see): captain-and-above study window, `snpsht_dt >= dor_cpt`, commissioned ranks as in 520. |
| **Sort** | `snpsht_dt` ascending within `pid_pde` (quarter-end snapshots). |
| **Eligible row for peer accumulation** | Row has **finite** `pool_loo_snr_fwd` (and matching `pool_mean_snr_fwd`, `pool_minus_loo_snr_fwd` if present) after Cell 5 rules — **same pool membership engine as production**, no new component filter. |
| **Excluded rows** | Missing pool metrics; rows before first finite pool; optional: same `POOL_EXCLUDE_PEER_TB_ZERO` semantics as Cell 5 (document in run record). |
| **HERO plotting grain** | **Unchanged:** collapse to **last row** by `stop_time` / Cell 11 rule; cumulative columns on that row carry **full-path** aggregates computed through that date. |

**Not included:** Last-snapshot-only pool (that stays on existing columns). **Not included:** Future snapshots after the decision row (forward-only).

---

## 2. Aggregation rule (primary proposal — eval-weighted path mean)

Let \(t = 1,\ldots,T\) index **eligible** path rows in time order for officer \(i\).

**Weight** on row \(t\) (SNR forward clock, already on panel):

\[
w_{it} = \max\bigl(\Delta \texttt{cum\_evals\_fwd\_snr}_{it},\, 0\bigr)
\]

where \(\Delta\) is the increase in `cum_evals_fwd_snr` from the prior eligible row (first eligible row: use full `cum_evals_fwd_snr` or first-positive increment — implementation will match the worked example below).

**Instantaneous peer columns** (existing names, row \(t\)):

| Axis | Column |
|------|--------|
| B1 | `pool_mean_snr_fwd` |
| B2 | `pool_loo_snr_fwd` |
| B3 inst. | `pool_minus_loo_snr_fwd` |

**Cumulative path value** at row \(t\) (running, no backward leakage):

\[
\texttt{cum\_pool\_loo\_snr\_fwd}_{it}
= \frac{\sum_{s \le t} w_{is}\,\texttt{pool\_loo\_snr\_fwd}_{is}}{\sum_{s \le t} w_{is}}
\]

Define **`cum_pool_mean_snr_fwd`** and **`cum_pool_minus_inst_snr_fwd`** the same way on B1 and instantaneous B3.

**B3 path construct (Charles must pick — default recommendation: B3b):**

| Option | Column | Formula at last row |
|--------|--------|---------------------|
| **B3a** | `cum_pool_minus_inst_snr_fwd` | Eval-weighted mean of **instantaneous** `pool_minus_loo_snr_fwd` |
| **B3b (recommended)** | `cum_pool_minus_loo_snr_fwd` | **`tb_ratio_fwd_snr` − `cum_pool_loo_snr_fwd`** on the same row |

**Rationale for B3b:** B3 is “own minus LOO peer mean”; B3b applies that to **cumulative-equivalent** own ratio and **path LOO peer mean**, not the average of quarterly differences (which can diverge when own and peer move together).

**HERO x-axis at last row:** use **`cum_*`** columns (raw or z-scored per §4), **not** snapshot `pool_loo_snr_fwd`.

---

## 3. Pool membership per snapshot

**Unchanged from frozen 520 run:**

- `POOL_GROUPING_MODE` (e.g. `active_at_eval_thru`)
- Anchor / eval window columns (`eval_thru_dt_bwd`, etc.)
- `pool_size_snr_fwd`, `min_pool` at **plot** time (B13: ≥3)

Cumulative logic **does not** redefine \(G_j\); it only **integrates** the B1/B2/B3 values Cell 5 already attached to each row.

---

## 4. Z-scoring order

**Recommended (match Cell 10.5 spirit):**

1. Compute **raw** `cum_pool_*` on **every path row** (running series; useful later for December stretch plots).
2. On the **last snapshot per officer**, take the **terminal** `cum_pool_*` value.
3. **Cross-sectionally z-score** among officers in the HERO cohort (same filtered set as B13: min_pool, zero-OER rule, etc.).

**New column names (forward SNR):**

| Axis | Raw (path terminal on last row) | Z for HERO |
|------|----------------------------------|------------|
| B1 | `cum_pool_mean_snr_fwd` | `z_cum_pool_mean_snr_fwd` |
| B2 | `cum_pool_loo_snr_fwd` | `z_cum_pool_loo_snr_fwd` |
| B3 (B3b) | `cum_pool_minus_loo_snr_fwd` | `z_cum_pool_minus_loo_snr_fwd` |
| B3 (B3a alt.) | `cum_pool_minus_inst_snr_fwd` | `z_cum_pool_minus_inst_snr_fwd` |

**Existing** `z_pool_loo_snr_fwd` etc. **unchanged** (last-snapshot canonical Slide2).

**Diagnostics (optional on feather):** `cum_peer_n_eval_wt` = \(\sum_s w_{is}\) at last row (effective eval-weight mass in path mean).

---

## 5. Plot contract (after columns exist)

| Field | Value |
|-------|--------|
| Script | Extend `army_hero_axes.py` + `army_hero_slide_plot.py` (new axis keys `cum_b1` / `cum_b2` / `cum_b3` or `--x-col` override) |
| Bins | **EW10** |
| Outcome | **`last_event`** |
| Band | **`full`** |
| Filters | B13 campaign: min_pool=3, min_group=3, zero-OER |
| Title line 1 | e.g. `ARMY HERO · cumulative peer · B2 · full sample · z-scored cum_pool_loo_snr_fwd` |
| Filename stem | e.g. `ARMY_HERO_cumb2_fwd_z_ew10_full_run1` (exact stem in implementation PR) |
| Provenance | JSON beside PNG (feather path, run date, n filtered, B3a vs B3b flag) |

**No change** to MBB canonical or `5-Manuscript/Ship_Shape/b13_Plots_Canonical/Slide3.png`.

---

## 6. Worked example — one synthetic officer

**Officer:** `pid_pde = SYN001` (illustration only).  
**Eligible path rows:** 3 quarter snapshots (captain spell).  
**Pool membership:** Assumed valid Cell 5 pools on each row.

| Row | `snpsht_dt` | `cum_evals_fwd_snr` | Δeval \(w\) | `pool_loo_snr_fwd` (B2) | `pool_mean_snr_fwd` (B1) | `tb_ratio_fwd_snr` | `pool_minus_loo` (inst. B3) |
|-----|-------------|---------------------|------------|--------------------------|---------------------------|--------------------|-----------------------------|
| 1 | Q1 | 2 | 2 | 0.40 | 0.42 | 0.50 | 0.10 |
| 2 | Q2 | 5 | 3 | 0.55 | 0.52 | 0.60 | 0.05 |
| 3 | Q3 (last) | 8 | 3 | **0.30** | 0.32 | 0.625 | 0.325 |

**Eval-weighted cumulative B2 at Q3 (path end):**

\[
\texttt{cum\_pool\_loo} = \frac{0.40\times2 + 0.55\times3 + 0.30\times3}{2+3+3}
= \frac{0.8 + 1.65 + 0.9}{8} = \mathbf{0.41875}
\]

**Last-snapshot-only B2** on Q3 = **0.30** (terminal “easy pond”).

**Cumulative B1 at Q3:** \((0.42\times2 + 0.52\times3 + 0.32\times3)/8 = 0.4375\).

**B3b at Q3:** `0.625 − 0.41875 =` **0.20625**.

**B3a at Q3:** \((0.10\times2 + 0.05\times3 + 0.325\times3)/8 = 0.19375\).

**Interpretation for HERO:** If this officer is **`event=1` on Q3**, a **last-snapshot** B2 plot bins them with peers near **0.30** peer LOO; a **cumulative peer** plot bins them near **0.42** — reflecting **harder pools in Q1–Q2** despite the soft terminal quarter. **Weak or flat cumulative curves are valid.**

---

## 7. Implementation sketch (after sign-off — not started)

| Step | Where |
|------|--------|
| Add `add_cumulative_pool_metrics(...)` | New function in `add_cum_oer_metrics_mod_working.py` or `army_cumulative_peer.py` called from **Cell 5** or **Cell 6** after pool means |
| Persist on feathers | Through `10_5` / `11` on frozen run |
| HERO | `army_hero_slide_plot.py` + grid runner tags `cum_*` |
| v2 B4 | Reuse path rows + per-peer \(A_h\) at each \(t\); template from `mbb_b4_canonical_probe.py` |

---

## 8. Decisions needed from Charles (reply in chat)

1. **B3:** **B3b** (recommended) vs **B3a** vs **both columns** for first grid?  
2. **Δeval on row 1:** use full `cum_evals_fwd_snr` as \(w_1\) (as in table) or require \(\Delta\) from 0?  
3. **Path start:** first row with finite pool after `dor_cpt`, or include pre-pool rows with \(w=0\) skip?  
4. **Sign-off:** “Approved to code + Vantage” or edits to this doc.

---

## Thread log

| Date | Entry |
|------|--------|
| 2026-11-17 | Charles: COMPASS v1 first; B4 after; skim MBB only. CODA draft definition + SYN001 example. |