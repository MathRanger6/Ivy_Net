**File:** `5-Manuscript/03_Data_and_Empirics/notes/20261119_Ch3_Army_SNR_peer_pools_current_and_planned.md`

# Army senior-rater peer pools — how we calculate them today, what we are changing, and the target design

**For:** NVECTOR (Ch. 3 data & empirics drafting), Charles, Alex, CODA  
**Date:** 19 November 2026 (morning thread: straddle behavior, pool membership, cumulative pressure)  
**Status:** **Living spec** — production code matches §2–§5; §7–§9 describe **agreed direction**, not yet fully implemented  
**Related:** [`20261117_Ch3_COMPASS_Army_B4_and_cumulative_peer.md`](20261117_Ch3_COMPASS_Army_B4_and_cumulative_peer.md) · [`20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md`](20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md) · `talent/talent_pipeline/add_cum_oer_metrics_mod_working.py` · `talent/talent_pipeline/army_cumulative_peer.py`

---

## 0. Charles’s eventual goal (lead with this in the chapter)

**Scientific intent.** Officer advancement should reflect **talent pressure experienced over the career path**, not only the peer context in the **last unit** the officer happens to occupy when the promotion decision is observed. The dissertation already tracks **own** senior-rater performance as a **forward cumulative top-box ratio** (`cum_tb_fwd_snr` → `tb_ratio_fwd_snr` at each quarterly snapshot). The parallel construct for **peers** is:

1. **Every quarterly snapshot:** define who is in the officer’s **senior-rater rating pool** at that snapshot (membership rule fixed and documented).
2. **Every quarterly snapshot:** compute **instantaneous** pool statistics (mean, leave-one-out mean, own-minus-LOO, pool size) from peers’ **cumulative** senior-rater top-box ratios (`tb_ratio_fwd_snr`), using that membership.
3. **Every quarterly snapshot:** update a **running cumulative peer-pressure** series along the captain path by aggregating those instantaneous pool rows with the **same eval increment clock** as own performance (`cum_evals_fwd_snr`).
4. **At promotion decision:** compare models and HERO displays that sort on **path-integrated peer pressure** versus **last-snapshot peer context only** (current Ship_Shape canonical).

This note separates **what the pipeline does now** (some steps use a membership rule that does **not** match the snapshot-pool story) from **what we plan to implement** so the cumulative columns truly mean “pressure integrated over time in the pools the officer actually occupied each quarter.”

---

## 1. Data grain and pipeline stage

| Object | Definition |
|--------|------------|
| **Panel unit** | One row per officer (`pid_pde`) × **quarter-end snapshot date** (`snpsht_dt`). |
| **OER events** | Officer Evaluation Reports with `eval_strt_dt`, `eval_thru_dt`, senior rater (`snr_rater`), boxes, etc. Regulation timing: next period starts the day after the prior `eval_thru_dt`. |
| **Cell 4** | `assign_oer_to_snapshots_fast()` — attaches OER context to each snapshot; builds forward cumulative own TB counts and ratios. |
| **Cell 5** | `add_pool_means_and_sizes()` — pool means, LOO means, sizes, own-minus-LOO; controlled by `POOL_GROUPING_MODE` in `pipeline_config.py`. |
| **Cell 5+ (v1)** | `add_cumulative_peer_metrics()` in `army_cumulative_peer.py` — eval-weighted running means of snapshot `pool_*_snr_fwd` on each officer’s path. |
| **HERO / Cox** | Often collapse to **last eligible captain snapshot** for promotion plots; cumulative columns on that row carry **path totals through that date**. |

Quarterly snapshots can fall **inside** an open OER period (“straddle” between a **completed** report and the **in-window** report). There is **no special straddle branch** in code; behavior follows forward vs backward merge rules (§3).

---

## 2. Own performance at each snapshot (unchanged backbone)

For each officer at each `snpsht_dt`, **forward** assignment picks the **most recent completed** OER (`eval_thru_dt ≤ snpsht_dt`). Cumulative senior-rater eval counts and top blocks are carried to the snapshot row; **`tb_ratio_fwd_snr`** is cumulative top blocks divided by cumulative completed senior-rater evals through that date.

This is the **peer performance input** scored for each officer when they enter someone else’s pool: pool machinery uses **`tb_ratio_fwd_snr`** (forward cumulative), not the backward-in-window ratio alone.

---

## 3. Two OER attachments per snapshot (forward vs backward)

Each snapshot row carries **two** OER attachments. Pool **membership keys** use **backward** fields; many **own** and **peer value** fields use **forward** fields.

### 3.1 Forward (`*_fwd`)

- **Rule:** `merge_asof` backward on `eval_thru_dt` — last **completed** OER as of `snpsht_dt`.
- **Columns:** `eval_id_fwd`, `snr_rater_fwd`, `eval_strt_dt_fwd`, `eval_thru_dt_fwd`, `tb_ratio_fwd_snr`, `cum_evals_fwd_snr`, etc.

### 3.2 Backward (`*_bwd`) — “in-window” or “painted” OER

- **Rule:** `merge_asof` forward on `eval_thru_dt`, then **clear** if `snpsht_dt < eval_strt_dt` (snapshot before the period starts).
- **Interpretation:** If `eval_strt_dt_bwd ≤ snpsht_dt ≤ eval_thru_dt_bwd`, the snapshot sits in that rating period; senior rater and dates describe **who is rating the officer now**.
- **Columns:** `eval_id_bwd`, `snr_rater_bwd`, `eval_strt_dt_bwd`, `eval_thru_dt_bwd`, etc.

### 3.3 `bwd_fill` across quarters within one rating period

For a fixed officer and fixed `eval_thru_dt_bwd`, `snr_rater_bwd` and bwd dates are **filled** across all snapshot rows in that period (`groupby([pid_pde, eval_thru_dt_bwd]).transform('first')`). So peer **rater identity** is stable quarter-to-quarter until the OER period ends.

### 3.4 Straddle (mid–open-OER snapshot)

Typical case while OER **B** is open:

| Field | Usually points to |
|--------|-------------------|
| **Backward** | OER **B** (window contains `snpsht_dt`) |
| **Forward** | OER **A** (last **completed** report) until B’s `eval_thru_dt` passes |

Empirical panel (Nov 2026 audit): when both IDs exist, **forward and backward differ on ~98%** of rows; only **~1.7%** share the same `eval_id_fwd` and `eval_id_bwd` (compare as strings, not numeric coercion).

**Manuscript point:** A straddle is **not** resolved by blending two pools. The row stores **both** temporal attachments; pool logic below chooses **which fields** define membership.

---

## 4. How pool membership is calculated **today** (Cell 5)

Configuration: `POOL_GROUPING_MODE = 'active_at_eval_thru'` (default in `pipeline_config.py`). Modes implemented in `resolve_pool_group_cols()` / `_add_pool_mean_size_active_at_anchor()`.

### 4.1 Mode summary

| Mode | Membership / group logic | Anchor for peer set |
|------|---------------------------|---------------------|
| **`legacy`** | Group panel rows by **`snpsht_dt` × `snr_rater_bwd`** | The snapshot date itself (same quarter, same senior rater on row) |
| **`rating_window`** | **`snpsht_dt` × `snr_rater_bwd` × eval window** | Same quarter + explicit bwd start/thru on row |
| **`active_at_snapshot`** | Same senior rater; peers whose bwd OER window **covers `snpsht_dt`** | **Snapshot date** |
| **`active_at_eval_thru`** *(production)* | Same **`snr_rater_bwd`**; peers whose **`[eval_strt_dt_bwd, eval_thru_dt_bwd]`** contains focal **`eval_thru_dt_bwd`** | **End of current backward OER** (`eval_thru_dt_bwd`), **not** `snpsht_dt` |

### 4.2 Algorithm for `active_at_eval_thru` (current default)

For each focal row with finite `snr_rater_bwd`, `eval_thru_dt_bwd`, and own `tb_ratio_fwd_snr`:

1. Take **anchor** \(a =\) `eval_thru_dt_bwd` (future close of the **open** rating period while the officer is inside it).
2. Consider **all panel rows** (all ranks, all snapshot dates) with the same `snr_rater_bwd` and finite `tb_ratio_fwd_snr`.
3. Deduplicate peer-OER rows per `(pid_pde, snr_rater_bwd, eval_strt_dt_bwd, eval_thru_dt_bwd)`.
4. **Peer** officer \(j\) counts if \(a \in [\texttt{eval\_strt\_dt\_bwd}_j, \texttt{eval\_thru\_dt\_bwd}_j]\).
5. **Pool mean** = mean of peers’ `tb_ratio_fwd_snr`; **LOO** = mean excluding self; **`pool_size_snr_fwd`** = LOO count (subject to `POOL_MIN_SIZE`, default 3).

**What we do *not* do in this mode:**

- No filter to **captain** (or any rank) at anchor or snapshot — majors, lieutenants, etc. in overlapping windows enter the peer set.
- No “rating pool as of roster on `snpsht_dt`” — anchor is **OER thru**, so **every quarterly row in the same open OER** can share the **same** large peer set keyed to **B’s thru date** even as `snpsht_dt` advances.
- No dedicated “straddle” pool — straddle only affects which `snr_rater_bwd` and dates sit on the row.

### 4.3 Instantaneous peer axes (B1–B3 at one snapshot)

| Axis | Column (SNR forward) | Definition |
|------|----------------------|------------|
| **B1** | `pool_mean_snr_fwd` | Mean peer `tb_ratio_fwd_snr` in pool |
| **B2** | `pool_loo_snr_fwd` | Leave-one-out mean |
| **B3** | `pool_minus_loo_snr_fwd` | Own `tb_ratio_fwd_snr` minus LOO mean |
| | `pool_size_snr_fwd` | LOO peer count |

Ranks and z-scores (`z_pool_loo_snr_fwd`, etc.) are derived later in the pipeline for HERO and Cox.

### 4.4 Legacy “Alex slide” cohort size (diagnostic, not production default)

For exposition: restrict to **`snpsht_dt` × `snr_rater_bwd`** and captains (`rank_pde` CPT / O03). Typical sizes are **small (order 1–2 dozen)**. Under **`active_at_eval_thru`**, audited **`pool_size_snr_fwd`** on the same focal rows is **much larger (~280+)** with only a handful of captains in the deduped peer set — reflecting **mode + all-ranks peers + thru anchor**, not a Cell 5 duplication bug (Vantage Nov 2026: manual rebuild **MATCH** after canonical `add_cum`).

---

## 5. Running cumulative peer pressure **today** (`army_cumulative_peer.py`)

**Implemented (v1).** After instantaneous pools exist on each path row:

- Sort officer rows by `snpsht_dt`.
- Row weight \(w_t = \max(\Delta \texttt{cum\_evals\_fwd\_snr}, 0)\) (first eligible row: full `cum_evals_fwd_snr` per CODA draft).
- Running weighted averages of `pool_mean_snr_fwd`, `pool_loo_snr_fwd`, etc. → **`cum_pool_mean_snr_fwd`**, **`cum_pool_loo_snr_fwd`**, **`cum_pool_minus_loo_snr_fwd`** (B3b: cum own TB minus cum LOO peer mean at each row).

**Critical limitation for the chapter:** Cumulative peer is only as meaningful as **per-snapshot pool membership**. Today’s default membership is **not** “recompute the captain SNR pool every quarter at `snpsht_dt`.” The running series **integrates instantaneous B1–B3 that were built with `active_at_eval_thru`**. That is why HERO panels (Nov 2026) show **high correlation** between snapshot and cumulative B3 (~0.94) even though raw `pool_loo` differs — the **path** story is incremental, not a wholesale replacement of the terminal-pool narrative until membership is fixed.

**HERO comparison design (Charles):** Keep **last-snapshot** `z_pool_loo_snr_fwd` as cross-domain canonical; add **path** `z_cum_pool_loo_snr_fwd` as Army-specific audit — “sort on integrated pressure vs last unit.”

---

## 6. Vantage diagnostics (18–19 Nov 2026) — what we learned

| Finding | Implication |
|---------|-------------|
| Feather `pool_size_snr_fwd` vs manual rebuild under `active_at_eval_thru` | **MATCH** after canonical Cell 5 / `add_cum_oer_metrics_mod_working.py` |
| Oversized pools | **Expected** under current mode (all ranks, thru anchor), not row duplication |
| `eval_id_fwd == eval_id_bwd` | **~1.7%** of panel (string IDs) |
| Straddle | **bwd** = in-window OER; pools under default mode **do not** use `snpsht_dt` as anchor |
| Cumulative vs snapshot z (HERO) | B2 corr ~0.6; B3 ~0.94 — path peer is real but **not** a drop-in headline swap |

Tooling: `talent/talent_pipeline/army_pool_membership_audit.py`; upload bundle `talent/Army_AWS_upload/VANTAGE_POOL_AUDIT_20261119.zip` (if deployed).

---

## 7. Planned changes (agreed direction, not fully coded)

From COMPASS change list (19 Nov) and this morning’s discussion.

### 7.1 Rank at OER thru (not snapshot rank alone)

**Pool peers should be grouped by grade as of the rating period’s thru date**, inferred from **dates of rank** (`dor_cpt`, `dor_maj`, …), not from `rank_pde` at `snpsht_dt` alone. Captains rated together should not inherit a peer set that is mostly senior grades sharing an overlapping OER calendar window.

**Status:** Charles / Alex alignment — **implementation open**.

### 7.2 Snapshot-anchored SNR cohort (target membership for Charles’s goal)

**Target behavior (scientific):** At each `snpsht_dt`, peers are officers who share the focal **`snr_rater_bwd`** and satisfy **rank + roster rules** for an **Alex-style snapshot pool** — conceptually `snpsht_dt` × senior rater × **captain-at-that-time** (exact rank rule tied to §7.1).

**Engineering options on the table:**

| Option | Code knob | Notes |
|--------|-----------|--------|
| A | **`legacy`** + rank filter at snapshot | Peers only on **same quarter** and same `snr_rater_bwd`; add DOR-based rank filter |
| B | **`active_at_snapshot`** + rank filter | Peers whose bwd window **covers `snpsht_dt`** (true panel-time anchor) |
| C | Keep **`active_at_eval_thru`** | **Does not** match “pool every snapshot” story — retain only if Alex wants OER-close cohorts |

**Status:** **Open** — Charles must lock A vs B (and rank rule) before re-run.

### 7.3 Rebuild cumulative B1–B3 after membership fix

`army_cumulative_peer.py` **does not** need a new aggregation formula for v1; it needs **corrected inputs** `pool_*_snr_fwd` on every captain-quarter row. Full Cell 5 rerun → re-apply cumulative peer → refresh feathers and HERO.

### 7.4 B4 roster pressure (after pools)

**Parked** until §7.1–7.2 settle. Names frozen: snapshot `pool_rosterp_snr_fwd`, path `cum_pool_rosterp_snr_fwd`. Spec: [`20261117_Ch3_NVECTOR_to_CODA_Army_roster_pressure_first_experiment.md`](20261117_Ch3_NVECTOR_to_CODA_Army_roster_pressure_first_experiment.md). B4 measures **concentration of competitively relevant peers** in the pool, not mean peer TB.

### 7.5 Monthly snapshots (deferred)

Finer time grain could align pools with personnel moves between quarter ends. **Consensus:** fix **quarterly** pool definition first; monthly generation is a **later fidelity** option, not blocking the membership decision.

---

## 8. Target end state (align code with §0)

```mermaid
flowchart TD
  subgraph each_quarter [Each quarterly snapshot t]
    M[Membership: snpsht_dt + snr_rater_bwd + rank rule]
    P[Instantaneous B1/B2/B3 from peer tb_ratio_fwd_snr]
    M --> P
  end
  subgraph path [Captain path per officer]
    W[Weight delta cum_evals_fwd_snr]
    C[Running cum_pool_loo_snr_fwd and twins]
    P --> W --> C
  end
  subgraph decision [Promotion decision row]
    H1[HERO: z_cum_pool_loo_snr_fwd path pressure]
    H2[HERO: z_pool_loo_snr_fwd last snapshot]
    C --> H1
    P --> H2
  end
```

**In prose for the subsection:**

1. **Membership** is recomputed **each snapshot** from senior rater on the backward-in-window OER, **dates of rank**, and (documented) roster eligibility — **not** from a single thru-date anchor shared across all quarters in an open OER.
2. **Peer performance** in the pool remains each peer’s **forward cumulative** senior-rater top-box ratio at **that** snapshot (fair comparison of talent stock).
3. **Cumulative peer pressure** is the eval-weighted running average of snapshot LOO peer means along the captain path — parallel to cumulative own TB.
4. **Empirical contrast:** promotion models and partial-effect displays compare **path-integrated** peer pressure to **terminal-snapshot** peer context to assess whether late assignment to a lenient pool masks career-long pressure.

---

## 9. Open decisions (table for Alex / defense)

| # | Question | Blocks |
|---|----------|--------|
| 1 | Rank rule: captain at `snpsht_dt`, at `eval_thru_dt_bwd`, or DOR-only? | Pool code + prose |
| 2 | Anchor: `legacy` / `active_at_snapshot` vs keep `active_at_eval_thru` for any robustness figure? | Default Ch3 spec |
| 3 | `POOL_EXCLUDE_PEER_TB_ZERO` — keep false for main text? | Sensitivity appendix |
| 4 | B3 path: B3b (cum own − cum LOO) vs B3a (avg of instantaneous minus) — **default B3b** in code | One paragraph in methods |
| 5 | B4 theta / bands after pool fix | v2 extension |

---

## 10. Suggested subsection outline (for NVECTOR)

1. **Quarterly personnel–OER panel** (grain, filters, captain window).  
2. **Own performance path** (`tb_ratio_fwd_snr`, eval weights).  
3. **Senior-rater pools — definition** (narrate **target** §8; footnote **current** `active_at_eval_thru` if pre-change results shown).  
4. **Forward vs backward OER on straddle quarters** (§3) — one short paragraph, no jargon wall.  
5. **Instantaneous peer metrics B1–B3** (§4.3).  
6. **Cumulative peer pressure** (§5 + §8) — explicit analogy to own cumulative TB.  
7. **Contrast with last-snapshot canonical** (HERO / Cox observation rule).  
8. **Planned sensitivity:** rank-stratified pools; optional monthly grain; B4 roster pressure (future).

---

## 11. Code and config references (repo)

| Piece | Location |
|-------|----------|
| OER assign fwd/bwd | `assign_oer_to_snapshots_fast()` — `add_cum_oer_metrics_mod_working.py` |
| Pool modes | `POOL_GROUPING_MODE`, `POOL_ANCHOR_COL` — `pipeline_config.py` |
| Pool math | `_add_pool_mean_size_active_at_anchor()` — same module |
| Cumulative peer | `add_cumulative_peer_metrics()` — `army_cumulative_peer.py` |
| Audit | `army_pool_membership_audit.py` |
| Definition draft | `20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md` |

---

## 12. Thread log

| Date | Entry |
|------|--------|
| 2026-11-19 AM | Document created for NVECTOR Ch3; consolidates straddle behavior, `active_at_eval_thru` vs snapshot pools, cumulative peer limitation, Charles target “pool every quarter → running pressure → sort vs last unit.” |
| 2026-11-19 PM | **Coded:** `POOL_PEER_RANK_MODE=same_snapshot_rank` — peers must match focal `rank_pde` in `add_cum_oer_metrics_mod_working.py` + `pipeline_config.py`. Re-run Cell 5 on Vantage. DOR-at-thru = later. |