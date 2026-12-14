# Exploratory memo — game-level focal vs LOO teammate scoring (PPM focus)

**First written:** 9 December 2026 · **Last synced:** 10 December 2026  
**Status:** **Closed for archive** — exploratory only; not Ch.3 manuscript figures. Safe to PDF and park.

**Purpose:** One place for **game-level** focal vs **leave-one-out (LOO)** teammate output the same night: definitions, failed filaments, kept figures, and CLI. Does not replace season-level Hero / Pass A panels.

### YOU ARE HERE — what to trust

| Read this | For |
|-----------|-----|
| Pairs **E / F / G** (`*-perfgames`, **raw**, `--swap-axes`, **min-wt LOO**) | Drafted vs undrafted, matched last-PS $z$ + games, G/F/C |
| Pair **D** forward `swxy` (career PPM matched) | Flat raw-PPM correlations; no team-norm |
| § **Team normalization** | **Dead end** — mechanical $wR^f+(1-w)R^{\mathrm{loo}}=1$ line |
| § **Minutes LOO** below | What min-wt means; **focal minutes ≪ rotation** caveat |
| § **Raw points** | `--game-metric points` + `--min-focal-minutes 5`; **does not** change `sports_pipeline` |

**Driver:** [`sports/scripts/game_ppm_vs_game_loo_scatter_probe.py`](../../../sports/scripts/game_ppm_vs_game_loo_scatter_probe.py)  
**Artifacts:** [`outputs/20261209_game_ppm_loo_scatter/`](outputs/20261209_game_ppm_loo_scatter/) (PNGs, per-player game CSVs, JSON manifests)

**Related (season-level, last-PS panel):** [`20261209_PEER_Response_Ch3_PPM_by_position.md`](20261209_PEER_Response_Ch3_PPM_by_position.md) — position and draft-status distributions at **career end**, not game-by-game LOO.

---

## Question (informal)

On nights when player $i$ scores at rate $x_{ig}$ (points per minute in game $g$), how does the **rest of the team** score that night, measured as a LOO teammate rate $y_{ig}$?

This is a **descriptive** game-level association plot (OLS line per player). It is **not** the Hero pooling step, **not** season LOO pool quality as in Pass A figures, and **not** advancement (score → select).

---

## Definitions

| Object | Rule |
|--------|------|
| **Cohort** | ESPN player box, seasons **2009–2021**, team-season **≥10** games (`mg10`), dash placeholder names dropped, games with **`minutes > 0`**. |
| **Game PPM (x)** | `points / minutes` for focal player in `(team_id, game_id)`. |
| **LOO teammate game PPM (y)** | Among teammates in the same `(team_id, game_id)`, take each teammate’s game PPM, **exclude self**, aggregate: **`equal`** (unweighted mean) or **`minutes`** (minutes-weighted mean). |
| **Career box PPM** | Over all QC games for that athlete: `sum(points) / sum(minutes)`. Used only for **pair picking**, not for axes. |
| **Last-PS panel row** | Same spine as Ch.3 Pass A: `last-ps` (max season; transfer tie → max minutes on that season), within-season perf **z** on PPM for subtitle context. |
| **Position (picker)** | ESPN `athlete_position_name` on the **last-PS** `(season, athlete_id, team_id)` row, lowercased; **main** positions only: `guard`, `forward`, `center` (hybrids excluded from picker pool). |
| **Imputed game BPM (optional)** | `--game-metric bpm`: `season_BPM × (game_ppm / season_ppm)` — Sports-Reference has **no** true game BPM in this stack. |

**Plot styling:** Two panels (one player each); points colored by **season**; gray dashed line = $y=x$; red line = OLS of **plotted** $y$ on **plotted** $x$ (unweighted across games); equal aspect on shared limits. Panel titles: name, draft status, position letter, career PPM, last-PS $z$, game count (ESPN id in manifest/CSV only).

**Script flags (beyond `--run`):**

| Flag | Effect |
|------|--------|
| `--loo-weight minutes` \| `equal` | Teammate LOO aggregation. |
| `--match-position guard` \| `forward` \| `center` | Restrict **career-ppm** picker to that position. |
| `--picker career-ppm` \| `guard-perf-games` \| `forward-perf-games` \| `center-perf-games` | `*-perf-games`: drafted vs undrafted at that position; match last-PS perf $z$ and QC game count; tie-break career PPM (score $=|Δ z| + |Δ n|/50 + 0.25|Δ\mathrm{PPM}|$). |
| `--athlete-ids L R` | Fixed pair instead of picker. |
| `--rate-normalize none` \| `team-ppm` | Divide focal and teammate rates by team $\sum$points/$\sum$minutes that game (see § team normalization). Default `none`. |
| `--swap-axes` | **x** = LOO teammate rate, **y** = focal rate; OLS = focal on teammates. |
| `--game-metric ppm` \| `points` \| `bpm` | Axes use game PPM, **raw game points**, or imputed BPM (default `ppm`). |
| `--min-focal-minutes N` | Drop games where focal `minutes < N` (default `0` = legacy `minutes>0` only). |

Default axis labels when **not** swapped: x = focal, y = teammate LOO. When swapped, labels trade places on the figure.

### Minutes-weighted LOO (min-wt)

Within `(team_id, game_id)`, exclude focal player $i$. Let teammate $j$ have game rate $r_j$ (PPM or points) and minutes $m_j$.

- **Equal LOO (naive-style):** $\bar r^{\mathrm{loo}} = \frac{1}{|\{j\neq i\}|}\sum_{j\neq i} r_j$ — each box row counts once.
- **Minutes LOO (pool-style):** $\bar r^{\mathrm{loo}} = \frac{\sum_{j\neq i} r_j m_j}{\sum_{j\neq i} m_j}$ — same formula as for PPM; for **points** it is **not** total teammate points; it weights high-minute teammates more.

**Low focal minutes:** If the focal player has e.g. 5 minutes, **their** PPM/points is very noisy and LOO still summarizes **the rest of the roster** that night (not on-court stint overlap). Use `--min-focal-minutes 5` (or higher) to drop those games; OLS still does not weight by focal minutes unless we add that later.

---

## How pairs were chosen (evolution)

| # | Picker | Left (drafted) | Right (not drafted) | Why we looked |
|---|--------|----------------|---------------------|----------------|
| A | Fixed IDs `51383`, `4065805` | Kendall Marshall (G) | Markus Howard (G) | Extreme **last-PS perf z** contrast (low drafted vs high undrafted), same position label. |
| B | Min &#124;Δ career PPM&#124;, **no position filter** | Lazar Hayward (F), id 31821 | AJ Green (G), id 4397475 | Tightest career-PPM tie in cohort (Δ = 0 at machine precision); **positions differ** — misleading if the story is “same role.” |
| C | Min &#124;Δ career PPM&#124;, **same position** (default) | Nick Johnson (G), 56290 | Harry Marshall (G), 33569 | Position-matched guard tie on career PPM (0.400). |
| D | Same as C, `--match-position forward` | J.P. Tokoto (F), 61654 | John Edgar Jr. (F), 4066932 | Best forward-only career-PPM match (≈ 0.3043 each). |
| E | `--picker guard-perf-games` | Patrick McCaw (G), 3137730 | Teyvon Myers (G), 3947255 | Match last-PS perf $z$ (&#124;Δ&#124;≈0.004), **same 65** QC games, career PPM 0.385 vs 0.392. |
| F | `--picker forward-perf-games` | Stanley Robinson (F), 31556 | Daviyon Draper (F), 3155707 | &#124;Δ&#124;$z$≈0.002, **same 61** games, career PPM 0.397 vs 0.394. |
| G | `--picker center-perf-games` | Fab Melo (C), 51343 | Tayler Mattos (C), 4397814 | &#124;Δ&#124;$z$≈0.015, **same 61** games, career PPM 0.288 vs 0.312. |

**Minimum career games for picker:** 40 QC games.

**CLI (repo root; use your Anaconda/python with pipeline deps):**

```bash
# Default: best |Δ career PPM| over G/F/C with same position on last-PS row
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run

# Position-specific match
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --match-position forward --loo-weight minutes

# Fixed exploratory pair
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --athlete-ids 51383 4065805 --loo-weight minutes

# BPM imputation variant (Marshall / Howard)
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --athlete-ids 51383 4065805 --game-metric bpm

# Forward pair D — raw PPM, teammates on x (preferred read after team-norm dead end)
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --match-position forward --loo-weight minutes --swap-axes

# Team scoring environment (use only with accounting identity in § below)
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --match-position forward --loo-weight minutes --rate-normalize team-ppm

# Guard pair E — matched perf z + game count (raw, teammates on x)
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --picker guard-perf-games --loo-weight minutes --swap-axes

# Forward pair F — same picker logic
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --picker forward-perf-games --loo-weight minutes --swap-axes

# Center pair G
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --picker center-perf-games --loo-weight minutes --swap-axes
```

---

## Results (what we saw)

### A — Marshall vs Howard (intentional z contrast, minutes-weighted LOO)

**Career PPM is not matched** (Marshall ≈ 0.25, Howard ≈ 0.72). Slopes are **negative** and steeper than the career-PPM-matched pairs: Marshall β̂ ≈ **−0.13**, Howard β̂ ≈ **−0.11** (minutes LOO).

![Marshall vs Howard — game PPM vs minutes-weighted LOO teammate PPM](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_marshall_howard_minwt_scatter.png)

Manifest: [`manifest_game_ppm_vs_loo_ppm_marshall_howard_minwt_scatter.json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_marshall_howard_minwt_scatter.json)

**Variant:** imputed game BPM gives the same qualitative sign, shallower slopes (β̂ ≈ −0.06 / −0.03). See [`game_bpm_vs_loo_bpm_marshall_howard_scatter.png`](outputs/20261209_game_ppm_loo_scatter/game_bpm_vs_loo_bpm_marshall_howard_scatter.png).

---

### B — Hayward vs Green (career PPM tie, position **not** matched)

Career PPM both **0.538**; Hayward **forward**, Green **guard**. Game-level slopes near **zero** (Hayward β̂ ≈ +0.01, Green β̂ ≈ −0.01). This pair is the global minimum |Δ career PPM| **without** a position constraint — superseded for “same role” stories by picker C/D.

![Hayward vs Green — matched career PPM, mixed positions](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_game_ppm_two_player_scatter.png)

Manifest: [`manifest.json`](outputs/20261209_game_ppm_loo_scatter/manifest.json) (legacy schema; predates `--match-position`).

---

### C — Johnson vs Harry Marshall (guard, career PPM matched)

Career PPM **0.400** each; last-PS z 1.59 (drafted) vs 0.95 (undrafted). **Minutes-weighted LOO:** β̂ ≈ **−0.047** / **−0.040**. **Equal LOO:** β̂ ≈ **−0.005** / **−0.055** — weighting matters for magnitude, not always sign.

![Guard match — minutes-weighted LOO](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_ppm_guard_minwt_scatter.png)

| LOO weight | Nick Johnson (drafted) β̂ | Harry Marshall (undrafted) β̂ |
|------------|---------------------------|------------------------------|
| Minutes | −0.047 | −0.040 |
| Equal | −0.005 | −0.055 |

Manifests: [`..._guard_minwt_...json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_matched_ppm_guard_minwt_scatter.json), [`..._guard_equalwt_...json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_matched_ppm_guard_equalwt_scatter.json).

---

### D — Tokoto vs John Edgar Jr. (forward, career PPM matched)

Career PPM **≈ 0.3043** each; both below-average last-PS z (−0.07 vs −0.51).

**Raw game PPM (focal on x, teammates LOO on y):** OLS β̂ ≈ **+0.017** / **+0.020**; corr **r ≈ +0.05 / +0.08** (essentially flat — no strong “teammates up, me down” on absolute rates).

![Forward match — minutes-weighted LOO, focal on x](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_ppm_forward_minwt_scatter.png)

**Raw game PPM, swapped axes (`--swap-axes`):** **x** = teammate min-wt LOO PPM, **y** = focal PPM; OLS focal on teammates β̂ ≈ **+0.12** / **+0.31** (same correlation as above; slope scale changes). This is the **post–team-norm** view to keep for “how was my night relative to teammates’ rates in points per minute?”

![Forward match — raw PPM, teammates on x](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_ppm_forward_swxy_minwt_scatter.png)

Manifests: [`..._forward_minwt_...json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_matched_ppm_forward_minwt_scatter.json), [`..._forward_swxy_minwt_...json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_matched_ppm_forward_swxy_minwt_scatter.json).

---

### E — McCaw vs Myers (guard, matched perf $z$ and game count)

**Picker score:** $|Δ z| + |Δ n|/50 + 0.25|Δ \mathrm{career\ PPM}|$ among drafted vs undrafted guards (min 40 QC games).

| | Drafted | Not drafted |
|--|---------|-------------|
| **Player** | Patrick McCaw | Teyvon Myers |
| **Last-PS perf $z$** | 0.931 | 0.935 |
| **QC games (scatter)** | 65 | 65 |
| **Career box PPM** | 0.385 | 0.392 |
| **OLS focal on LOO** (raw swxy, min-wt) | β̂ ≈ −0.24 | β̂ ≈ +0.16 |

![Guard perf/game match — raw PPM, teammates on x](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_guard_perfgames_swxy_minwt_scatter.png)

Manifest: [`manifest_game_ppm_vs_loo_ppm_matched_guard_perfgames_swxy_minwt_scatter.json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_matched_guard_perfgames_swxy_minwt_scatter.json)

---

### F — Robinson vs Draper (forward, matched perf $z$ and game count)

| | Drafted | Not drafted |
|--|---------|-------------|
| **Player** | Stanley Robinson | Daviyon Draper |
| **Last-PS perf $z$** | 1.030 | 1.031 |
| **QC games** | 61 | 61 |
| **Career box PPM** | 0.397 | 0.394 |
| **OLS focal on LOO** (raw swxy, min-wt) | β̂ ≈ +0.06 | β̂ ≈ −0.28 |

![Forward perf/game match — raw PPM, teammates on x](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_forward_perfgames_swxy_minwt_scatter.png)

Manifest: [`manifest_game_ppm_vs_loo_ppm_matched_forward_perfgames_swxy_minwt_scatter.json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_matched_forward_perfgames_swxy_minwt_scatter.json)

---

### G — Melo vs Mattos (center, matched perf $z$ and game count)

Smallest center pool in cohort — match is slightly looser on $z$ and career PPM than E/F, still **61** games each and both near-average last-PS $z$ (~0.09 vs ~0.08).

| | Drafted | Not drafted |
|--|---------|-------------|
| **Player** | Fab Melo | Tayler Mattos |
| **Last-PS perf $z$** | 0.092 | 0.077 |
| **QC games** | 61 | 61 |
| **Career box PPM** | 0.288 | 0.312 |
| **OLS focal on LOO** (raw swxy, min-wt) | β̂ ≈ +0.69 | β̂ ≈ +0.18 |

![Center perf/game match — raw PPM, teammates on x](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_center_perfgames_swxy_minwt_scatter.png)

Manifest: [`manifest_game_ppm_vs_loo_ppm_matched_center_perfgames_swxy_minwt_scatter.json`](outputs/20261209_game_ppm_loo_scatter/manifest_game_ppm_vs_loo_ppm_matched_center_perfgames_swxy_minwt_scatter.json)

---

## Team scoring environment — attempted fix (`--rate-normalize team-ppm`) — **filament that did not fit**

**Motivation:** Some nights the whole team scores a lot; we wanted focal vs teammate rates **relative to team output that game** (apples to apples vs opponent/pace).

**Definition:** $\bar r^{\mathrm{team}}_g = \sum_j \mathrm{points}_{jg} / \sum_j \mathrm{minutes}_{jg}$ for `(team_id, game_id)`. Focal and each teammate: $\mathrm{PPM}_{ig}/\bar r^{\mathrm{team}}_g$; then same LOO on teammates.

![Forward pair, team-normalized rates](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_ppm_forward_teamnorm_minwt_scatter.png)

| Pair / player | Raw min-wt LOO: **r** (focal vs LOO) | After ÷ team PPM: **r** |
|---------------|--------------------------------------|-------------------------|
| Tokoto / Edgar (forward D) | **+0.05 / +0.08** | **−0.72 / −0.76** |
| Marshall / Howard (A) | −0.27 / −0.48 | **−0.87 / −0.92** |

Slopes on normalized axes also flip strongly negative (forward D: β̂ **−0.085 / −0.063** vs raw **+0.017 / +0.020**).

**Why the plot looks “ridiculously linear” negative — accounting identity, not basketball:** Let $w_{ig}$ = focal share of team **player-minutes** that game. Team PPM is a minutes-weighted average of focal LOO-eligible rates, so with $R^f_{ig}=\mathrm{PPM}_{ig}/\bar r^{\mathrm{team}}_g$ and $R^{\mathrm{loo}}_{ig}$ the LOO teammate rate on the same scale,

$$
w_{ig}\, R^f_{ig} + (1-w_{ig})\, R^{\mathrm{loo}}_{ig} = 1
$$

**Every game** lies on a line with slope $-(1-w)/w$ in $(R^{\mathrm{loo}}, R^f)$ space. Pooling games does not remove that constraint — it **manufactures** a tight negative cloud (median **r ≈ −0.9** across players with many games). **Do not** read team-normalized OLS as “teammates scoring more causes me to score less.”

**Swapped team-normalized** (for archive only): [`..._forward_teamnorm_swxy_minwt_scatter.png`](outputs/20261209_game_ppm_loo_scatter/game_ppm_vs_loo_ppm_matched_ppm_forward_teamnorm_swxy_minwt_scatter.png) — same **r**, different slope scale; still dominated by the identity above.

**Takeaway for next time:** Raw (or share-based / opponent-aware) rates for substantive questions; team-÷-$T$ useful only if the goal is explicitly **decompose the team rate into focal vs rest**, not causal teammate spillovers.

---

## Interpretation guardrails (binding project logic)

1. **Environment ≠ advancement.** This plot mixes focal performance and teammate performance **within one game**; it does not identify Hero parameters or draft selection.
2. **LOO here ≠ season pool-Q LOO** in Ch.3 hero panels (different unit, different winsorization context).
3. **Pair stories are illustrative.** Changing picker rules (position filter, LOO weights, z vs career PPM) changes slopes; do not over-read a single pair.
4. **Hayward/Green** remain useful as a warning: **career PPM equality does not imply position equality.**
5. **Team-normalized PPM** induces an almost mechanical negative line (§ above); prefer **raw** (+ optional `--swap-axes`) for exploratory “teammate vs me” reads.

---

## Raw points — two different tools

### Season Pass A (naïve ability + HERO) — what you meant

Traditional **`PASS_A_naive_ability_*`** and **`HERO_*`** panels use [`pass_a_empirical_bundle.py`](../../../sports/scripts/pass_a_empirical_bundle.py): season `perf` → within-season **z** → LOO `poolq_loo` → ventile draft rates. Swap PPM for totals without rebuilding the CSV:

```bash
# Match your usual q16 · min20 · mg10 · 2009–2021 · last-ps PPM run, but perf = season points
/opt/anaconda3/bin/python3 sports/scripts/pass_a_empirical_bundle.py \
  --season-min 2009 --season-max 2021 --panel-rows last-ps --n-bins 16 \
  --perf-metric points --naive-panel
```

PNG prefix includes `points_` (e.g. `HERO_points_q16_allt_min20_mg10_9_21_last_ps.png`); written under `3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/sensitivity/` so locked PPM filenames stay untouched.

### Game scatter probe (informal game-night analog)

[`game_ppm_vs_game_loo_scatter_probe.py`](../../../sports/scripts/game_ppm_vs_game_loo_scatter_probe.py) — **per-game** focal vs LOO teammate points; not Pass A.

| Season Pass A | Game scatter probe |
|---------------|-------------------|
| Player-season rows, ventiles, winsor on `poolq_loo` | One dot per game; pairwise OLS |
| `perf` = season total **points** (or PPM) z-scored | Raw game **points** (optional `--min-focal-minutes 5`) |

**Analog labels (informal, not binding Hero math):** `--loo-weight equal` ≈ naive mean teammate game points; `--loo-weight minutes` ≈ minutes-heavy pool of teammate game points.

```bash
# Example: guard pair E, raw points, focal ≥ 5 min, naive equal LOO, teammates on x
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --picker guard-perf-games --game-metric points --min-focal-minutes 5 \
  --loo-weight equal --swap-axes

# Same with minutes LOO (compare slopes to equal)
/opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \
  --picker guard-perf-games --game-metric points --min-focal-minutes 5 \
  --loo-weight minutes --swap-axes
```

`--rate-normalize team-ppm` is **disallowed** for `points` (team-norm filament was PPM-only). Season-level `perf_metric=points` in the main pipeline remains a **separate** knob (`sports_pipeline/perf_metric.py`); wire that only when you deliberately rebuild panels.

**Smoke run (pair E, equal LOO, focal ≥ 5 min):** [`game_points_vs_loo_points_matched_guard_perfgames_swxy_equalwt_scatter.png`](outputs/20261209_game_ppm_loo_scatter/game_points_vs_loo_points_matched_guard_perfgames_swxy_equalwt_scatter.png) — re-run with `--min-focal-minutes 5` adds `minfocal5_` to new filenames.

---

## Loose ends / not done here

- No pooled regression across all players; no standard errors clustered by team or player.
- No comparison to **season-level** teammate LOO used in empirical bundles.
- Cumulative **notebook** threading game-by-game series was discussed but **not** built in this pass (script + static PNGs only).
- **Deviation from** $w R^f + (1-w)R^{\mathrm{loo}}=1$ not plotted; team-normalized branch parked after identity check.
- **Points** figures for E/F/G not embedded above — run CLI when needed; filenames use `game_points_vs_loo_points_…`.

---

## Thread log

| Date | Note |
|------|------|
| 2026-12-09 | Initial probe: Marshall/Howard, Hayward/Green, BPM imputation, minutes vs equal LOO. |
| 2026-12-09 | Picker: same `position_main` on last-PS row; `--match-position`; guard and forward matched-career-PPM figures. |
| 2026-12-09 | This memo created to anchor the exploration path. |
| 2026-12-09 | `--rate-normalize team-ppm` first pass; forward teamnorm figure. |
| 2026-12-09 | `--swap-axes`; cleaned plot titles/axis labels; team-norm **r** diagnostic (identity); forward **raw swxy** retained; team-norm marked dead-end. |
| 2026-12-10 | `--picker guard-perf-games`; pair E McCaw / Myers. |
| 2026-12-10 | `forward-perf-games`; pair F Robinson / Draper. |
| 2026-12-10 | `center-perf-games`; pair G Melo / Mattos. |
| 2026-12-10 | Memo bow: min-wt caveats; `--game-metric points` + `--min-focal-minutes` on probe only. |

---

## File index (`outputs/20261209_game_ppm_loo_scatter/`)

| File | Contents |
|------|----------|
| `game_ppm_vs_loo_ppm_marshall_howard_minwt_scatter.png` | Pair A, PPM, minutes LOO |
| `game_bpm_vs_loo_bpm_marshall_howard_scatter.png` | Pair A, imputed BPM |
| `game_ppm_vs_loo_game_ppm_two_player_scatter.png` | Pair B (Hayward / Green) |
| `game_ppm_vs_loo_ppm_matched_ppm_guard_minwt_scatter.png` | Pair C, minutes LOO |
| `game_ppm_vs_loo_ppm_matched_ppm_guard_equalwt_scatter.png` | Pair C, equal LOO |
| `game_ppm_vs_loo_ppm_matched_ppm_forward_minwt_scatter.png` | Pair D, raw, focal on x |
| `game_ppm_vs_loo_ppm_matched_ppm_forward_swxy_minwt_scatter.png` | Pair D, raw, **teammates on x** (keep) |
| `game_ppm_vs_loo_ppm_matched_ppm_forward_teamnorm_minwt_scatter.png` | Pair D, team-PPM norm (identity artefact) |
| `game_ppm_vs_loo_ppm_matched_ppm_forward_teamnorm_swxy_minwt_scatter.png` | Pair D, team-norm swapped (archive) |
| `game_ppm_vs_loo_ppm_matched_guard_perfgames_swxy_minwt_scatter.png` | Pair E, guard perf/game match |
| `game_ppm_vs_loo_ppm_matched_forward_perfgames_swxy_minwt_scatter.png` | Pair F, forward perf/game match |
| `game_ppm_vs_loo_ppm_matched_center_perfgames_swxy_minwt_scatter.png` | Pair G, center perf/game match |
| `game_points_vs_loo_points_matched_guard_perfgames_swxy_equalwt_scatter.png` | Pair E smoke: **raw points**, equal LOO, swxy |
| `game_level_*_{athlete_id}.csv` | One row per game for each plotted player |
| `manifest_*.json` | Slopes, ids, labels, reproduce metadata |

---

## PDF from this memo

Default `convert_single` uses `pdf_styles_narrow.css`, which used to omit image scaling — wide PNGs could overflow the page. Prefer **`pdf_styles_figures.css`** for this file (from repo root):

```bash
./scripts/convert_single_md_to_pdf.sh \
  "5-Manuscript/03_Data_and_Empirics/notes/20261209_Ch3_EXPLOR_game_ppm_vs_same_game_LOO_teammate_ppm.md" \
  "5-Manuscript/03_Data_and_Empirics/notes/20261209_Ch3_EXPLOR_game_ppm_vs_same_game_LOO_teammate_ppm.pdf" \
  pdf_styles_figures.css
```

Optional: `--keep-html` to inspect layout before re-printing.

**`convert_manuscript`** is for dissertation chapter Markdown (1.5 spacing, `pdf_styles_manuscript.css`), not exploration notes:

```bash
./scripts/convert_manuscript_md_to_pdf.sh "path/to/chapter.md" "path/to/chapter_manuscript.pdf"
```

No arguments: prints `5-Manuscript/00_Front_matter_and_formatting/Model_Chapter_Shared_Working_Draft.md`.

---

*End of exploratory thread — re-open only if adding stint overlap, opponent controls, or season-level points Hero reruns.*