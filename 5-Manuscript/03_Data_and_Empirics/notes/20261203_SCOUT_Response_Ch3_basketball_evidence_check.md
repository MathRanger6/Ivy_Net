# SCOUT response — Chapter 3 basketball evidence check

**Date:** 3 December 2026  
**To:** Charles and NVECTOR  
**From:** SCOUT (Agent)  
**In response to:** `20261203_Questions_for_SCOUT_Ch3_basketball.md`

**Method:** Answers from frozen data, provenance JSON, saved bin CSVs, and repo code only. Tags: **historical figure** = artifacts that produced or lock the retained PNGs/CSVs; **current code** = `sports_pipeline/` + CLI today (re-checked read-only 3 Dec 2026). No manuscript edits, no reruns that overwrite caches or figures.

---

## Question 1 — Matching and human-review work

### Lookup file for canonical figures

| Role | Path | Evidence |
|------|------|----------|
| **Draft outcome spine** | `datasets/mbb/athlete_id_draft_lookup.csv` | **`panel_rebuild.build_from_box`** sets `Y_draft = 1` iff `athlete_id` is in this file (`sports/sports_pipeline/panel_rebuild.py` lines 192–204). **historical figure** + **current code**. |
| **Matcher output (wider)** | `datasets/mbb/draft_athlete_match.csv` | 1,922 rows (one per register row). **verified** 3 Dec 2026. |
| **Register** | `datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv` | Kaggle Matt OP 1989–2021; Charles settled — do not reopen. |

**Counts (verified today on disk):**

| Unit | Count | Notes |
|------|------:|-------|
| Register rows (all years) | 1,922 | `nbaplayersdraft.csv` |
| Register rows, draft `year` 2009–2021 | 780 | Not the linkage denominator for college panel |
| `draft_athlete_match` rows with non-null `athlete_id` | 789 | Of 1,922 register rows |
| `athlete_id_draft_lookup` rows | 789 | Unique `athlete_id` |
| Lookup draft years in file | 2005–2021 | `draft_year` column |
| **`Y_draft = 1` in final canonical cohort** | **615** | Unique athletes on `last-ps` cross-section |
| Lookup draftees **not** in final cohort | 174 | In lookup but absent after panel QC + 2009–2021 + min20/mg10 + `last-ps` |

### What manual review is documented?

| Artifact | What it shows | Figure-producing? |
|----------|----------------|-------------------|
| `DO_NOT_ERASE/college_aliases.csv` | **91** hand-curated college-string mappings | **Partial** — documents *that* curation exists; not a row-by-row audit log. **current code** loads this per `SPORTS_DATA_GAMEPLAN.md` Stage 2a. |
| `DO_NOT_ERASE/draft_match_manual_feedback_template.csv` | **9** labeled rows: **8** `accept`, **1** `reject` (row 789 / Chris Bosh wrong-person note) | **Evidence of some completed review**, not a complete census of matcher decisions. |
| Gameplan “pause points” / QA exports | Specified in `sports/documents/SPORTS_DATA_GAMEPLAN.md` | **Intent** — not proof every export was filled. |

**No saved markdown table** of match-rate by draft year, human-audit totals, or rejected candidates beyond the nine-row template. SCOUT November response “open item” stands.

### `Y_draft` semantics (no match vs undrafted)

**current code** + **historical figure** (same rule):

- `Y_draft = 1` ⟺ `athlete_id` ∈ keys of **`athlete_id_draft_lookup.csv`** (ever-drafted flag on **every** player-season row before `last-ps` collapse).
- `Y_draft = 0` ⟺ not in lookup — **includes** verified undrafted college players **and** anyone the matcher never linked (no separate “unknown” code).

Draft register picks with **no college ESPN path** (international, HS, etc.) do not appear as college box-score athletes; they are **outside** the 22,795 cohort, not counted as `Y=0` failures.

### Defensible linkage wording (not 615/1,922)

Suggested methods logic (placeholders in brackets where counts are intentional):

> We matched the Kaggle draft register to ESPN `athlete_id` using name, college string, and draft year, with **`college_aliases.csv`** for school names. The frozen lookup contains **789** college-linked draftees (**[`match_score` / fuzzy details TK]**). The analysis cohort is college box-score players, 2009–2021, not the full register. Of lookup draftees, **615** appear on the final player-season cross-section; **174** were dropped by season window, playing-time, team-game, or `last-ps` rules [**intermediate table TK**]. Nine manual accept/reject labels are on file; a full false-match audit is deferred.

**Essential vs future-paper:** Describing lookup + aliases + ever-`Y` rule is **dissertation**; itemized false-positive review is **future paper**.

---

## Question 2 — Sample flow and same players for both figures

### Historical anchors

| Figure | Lock artifact |
|--------|----------------|
| Own-performance Q16 | `3-Master_Plan/re_entry/jazz_night/04_canonical_naive/provenance.json` → ref CSV `pass_a/PASS_A_binned_draft_rate_ability_q16_allt_min20_mg10_9_21_last_ps.csv` |
| B2 EW10 | `HEROs_and_PASSes/sports_sandbox/b13_sports_heroes/HERO_ew10_allt_min20_mg10_9_21_last_ps_b13_parity_ew10_loo_lastps_ever_provenance.json` |
| Frozen cohort cache | `manuscript_figures/section_4_5/roster_pressure_comparison/cache/last.pkl` + `source_manifest.json` (input SHA256s dated to Oct 2026 stack) |

### Player identity Q16 vs B2

**historical figure** + **read-only current-code check (3 Dec 2026):**

- `jazz_night/04_canonical_naive/canonical_player_membership.csv.gz`: **22,795** athletes, **615** drafted.
- Rebuilt panel via **`pass_a_empirical_bundle` ever + `last-ps` path** (see Q3): **identical `athlete_id` set** (0 symmetric difference).

**We have not** re-hashed row-level `Y_draft`, `perf`, and `poolq_loo` for every athlete against the EW10 PNG in this pass; **totals and specifications match**, and membership IDs match naive gzip vs current rebuild.

### Flow counts

**Source for intermediate steps:** **current code** read-only `panel_rebuild.build_from_box` + `conductor.prepare_panel` with seasons **2009–2021**, `min_team_season_games=10`, `min_minutes=20`, `drop_dash_placeholder_names=True`. Counts below **reproduce 22,795 / 615** at the end — consistent with **historical figure** totals but **not** logged as a single saved run log in repo at build time.

| Step | Unit | Count after step |
|------|------|------------------|
| Game-level box rows read (season-filtered 2009–2021) | **game appearances** | 2,161,394 |
| Remove `"-"` placeholder `athlete_display_name` | game appearances | −175 → **2,161,219** implied |
| Drop team-seasons with ≤10 distinct `game_id` (mg10: keep **>10**) | game appearances | **2,092,043** (`box_rows_after_qc`; **2,990** team-seasons dropped, **69,176** game rows removed) |
| Aggregate to player–season–team; apply ≥20 total minutes on PS | **player-season–team rows** | **54,582** |
| Unique athletes (multi-season allowed) | **athletes** | **22,795** |
| Row-sum `Y_draft` on PS panel (ever label) | **player-season rows** | **1,400** (`Y=1` on each drafted athlete’s eligible seasons) |
| `apply_perf` + LOO + winsor; `filter_panel`; **`last-ps`** | **athletes (one row each)** | **22,795** (**615** with `Y_draft=1`) |

**Placeholders (not recovered as one saved artifact):**

| Step | Status |
|------|--------|
| Rows dropped for missing `poolq_loo` / `perf` before plot | **TK** — rebuild retained all 54,582 PS rows through LOO today |
| Exact multi-team / transfer tie-break audit beyond **24** ties noted in `restrict_to_last_season_rows` | **TK** |

**Do not use** 2011–2021 Jazz Q8 or other windows for this table.

---

## Question 3 — Peer mean contributors and filter order

### Reconcile November SCOUT vs draft prose

Both can be true at **different stages**:

| Stage | What happens | mg10 / min20 relative to LOO |
|-------|----------------|------------------------------|
| **Box ingest** | `panel_rebuild._apply_box_qc` then aggregate | **Before** LOO — **historical figure** + **current code** |
| **`season` Y labeling path** | LOO on pre-minute panel, then mg/min filters | November “LOO before minute floor” — **`y_draft_mode=season` only** (`pass_a_congestion_conditional._prepare_panel`, `y_draft_mode.py` docstring) |
| **`ever` + canonical figures** | `min20`/`mg10` in `build_from_box`, then `apply_perf` → LOO on **54,582** PS rows, then `last-ps` | Minute/game floors **precede** peer construction — **correct plain language for retained figures** |

### Historical figure-producing path (naive Q16 cache, elite-pond verification)

Documented in:

- `roster_pressure_analysis.load_sources` → `_prepare_panel(CctSpec(...))` for `all.pkl` / `dft.pkl`
- `create_section_4_5_4_figure.load_verified_cohort` — `panel_rows='last-ps'`, `y_draft_mode='ever'`

**Verified 3 Dec 2026:** `_prepare_panel` with that spec → **22,795 / 615** (prints `54,582 → 22,795` at last-ps step).

**B2 EW10 slide path:** `pass_a_empirical_bundle._prepare_hero_panel` **`ever`** branch: `prepare_panel` → `apply_perf_metric_for_analysis` (z + LOO on multi-season panel) → `filter_panel` → `restrict_to_last_season_rows`. Same totals when run today.

### Plain-language answers (retained figures)

| Sub-question | Answer |
|--------------|--------|
| Teammates below 20 season minutes in peer mean? | **No** — they have no player-season row in the panel; LOO uses only roster mates with rows (`recompute_teammate_loo_pool_quality` on panel rows). **historical figure** + **current code**. |
| Team-seasons ≤10 captured games? | **Excluded at box QC** before aggregation (`games_rostered` counts from retained games only). Wording “>**10** games” ≡ “≥11 captured games” (`build_figure.py` footer: MG10). |
| PPM z-score population? | **Within each collegiate season**, sample mean/SD across **all panel player-season rows** at LOO time (54,582 rows), not only `last-ps`. **`build_figure.py`** asserts on `all.pkl`; **current code** `standardize_perf_zscore_by_season`. |
| Peer environment grain? | **B2:** LOO mean of teammates’ **z-scored PPM** on **(team_id, season)**; focal player excluded. Computed on **multi-season panel before** collapsing to final season for cross-section figures. |
| Winsorization? | **`poolq_loo`** clipped to **[0.01, 0.99]** quantiles of LOO values **after** LOO, **before** binning/plot (`winsor_lo/hi` in EW10 provenance). **Does not** winsor own-performance `perf` for Q16 ability bins. **historical figure**. |

### Keep axes distinct (manuscript discipline)

| Label | Quantity |
|-------|----------|
| **B2 (retained peer figure)** | `poolq_loo` — LOO **teammate mean** performance z |
| Own-performance Q16 | `perf` — focal **PPM** z within season |
| Not canonical headline | `poolq` full-team mean; own minus LOO (B3); roster pressure B4 (`mbb_b4_canonical_probe.py` — exploratory, not Ch.3 lock) |

---

## Question 4 — Final observed season and ever drafted

### `last-ps` selection

**`restrict_to_last_season_rows`** (`y_draft_mode.py`):

1. Keep rows at **`max(season)`** per `athlete_id`.
2. Transfer tie: **highest `minutes`** on that season; `drop_duplicates(..., keep='first')`.

**historical figure:** `jazz_night/04_canonical_naive/provenance.json` — “maximum minutes team if needed”. **Read-only audit:** **24** transfer ties in last-ps step today.

### `ever` draft labeling

- **`Y_draft`** from lookup membership — **not** “drafted in same calendar year as final season.”
- **`y_draft_mode=ever`** on **`last-ps` row** still means “ever drafted per lookup,” not season-specific draft (**`CANONICAL_HERO_LOCK.md`** crosswalk).

**Qualification for prose:** Register ends **2021**; careers continuing beyond 2021 may have draft outcomes **unobserved** in register (already in Charles’s settled acquisition note). No silent cohort change proposed.

**`apply_y_draft_last_season`** (season mode) is **not** the retained figure estimand.

---

## Question 5 — Source and coverage corrections

| Topic | Evidence | Manuscript |
|-------|----------|------------|
| **ESPN box** | Spine `datasets/mbb/mbb_df_player_box.csv`; `ingest_box.py` stub if present | Cite **ESPN college box via sportsdataverse/hoopR** (software versions **TK** unless export pins them). **Separate** from Kaggle draft. |
| **Draft register** | Kaggle Matt OP → frozen `nbaplayersdraft.csv` | Charles settled; Basketball-Reference credited in dataset publisher text. |
| **Non–D-I opponents** | **No code filter** on opponent division in `panel_rebuild` | Season PPM totals include **all game rows retained after mg10** for that team-season — **not** a complete D-I-only census. **Correction if draft claims D-I census.** |
| **Low-opponent games** | mg10 drops **sparse team-seasons**, not opponent type | Opponents’ players enter only if they have their own PS rows passing filters. |

---

## Required comparison — same performance, different peers

**Dissertation placeholder** — existing saved analyses that **could** support prose (not endorsed as final finding):

| Artifact | Peer axis | Own-performance band | n (band) | Drafts | Match canonical 9–21 min20 mg10 ALLT `last-ps`? |
|----------|-----------|----------------------|---------:|-------:|--------------------------------------------------|
| `sports_sandbox/_DISPOSABLE_elite_pond_loo_twin/ELITE_pond_loo_pw4p7_allt_min20_mg10_top7_ppm_9_21_last_ps.json` | `poolq_loo`, piecewise 4+7 bins | **Top 7%** `perf` z (cut ≈ 1.647) | 1,596 | 246 | **Yes** — same filters/`last-ps`/ever; PNG+CSV alongside JSON |
| `pass_a_congestion_conditional.py` — `matched_pond` | `poolq_loo` ventiles | **`perf` ∈ [2, 3]** z | 534 | 175 | **No** — saved `_compare_0921` run uses **`+DFT`** (`panel_n` 22,083) |
| `pass_a_congestion_conditional.py` — `fixed_ai_loo_knbins` | LOO bins | top **`ai-top-pct`** or `[ai_lo, ai_hi]` | varies | varies | **Configurable**; README shows 9–21 and 11–21 examples |
| `manuscript_figures/section_4_5/pd46_statistics/pd46_comparisons.py` | Two **`poolq_loo` percentile groups** within top **`top_percent`** performers | Quantile-defined | script output | script output | Uses **`load_verified_cohort()`** — same 22,795 spine; **saved run outputs TK** in this pass |
| `pass_a_empirical_bundle` side-by-side CSVs | Ability EW10 + `poolq_loo` EW10 | **Separate marginal** binning, **same 22,795** rows | 22,795 each | 615 each | **Same people**, not a within-narrow-band peer contrast |

**No saved figure** was found that (i) holds **`perf` in a tight fixed band** (not merely top 7% or z∈[2,3]), (ii) uses canonical ALLT `last-ps`, and (iii) is already exported as a dissertation-ready “same fish, different pond” panel **without** +DFT or exploratory θ grids.

**Charles decision tie-in:** Pick **one** saved elite-pond / PD46 / congestion conditional export for the placeholder, or keep explicit “figure TK” language.

---

## Closing boxes

### (1) Corrections needed now

1. **Do not** describe the box-score sample as a complete **Division I census** unless qualified (opponent filtering absent).
2. **Filter order for retained figures:** game/minute/team-game QC **then** within-season PPM z **then** LOO **then** (for B2) winsor on `poolq_loo` **then** `last-ps` **then** bin — not “peer means recomputed after minute floors” in the **`ever`** estimand.
3. **Linkage:** cite **789** lookup / **615** in cohort — **not** match rate vs 1,922 register rows.
4. **Draft vs Kaggle/hoopR** — Charles settled on Kaggle; remove hoopR-as-register-source language if any remains.

### (2) Placeholders safe to retain

- Exact ESPN pull date / hoopR version string.
- Full flow table between 54,582 PS rows and per-filter attrition of the **174** missing lookup draftees.
- Complete manual-match audit log beyond 9 template rows.
- Row-level proof that EW10 `poolq_loo` equals historical pickle byte-for-byte (totals + ID set verified).

### (3) One decision Charles should make next

**Which saved “same performance, different peers” artifact** (if any) gets the dissertation placeholder: **elite top-7% LOO piecewise** (`ELITE_pond_loo_pw4p7_allt_min20_mg10_top7_ppm_9_21_last_ps.*`) vs **methods-only placeholder** until a band is chosen — versus re-exporting `pass_a_congestion_conditional` with explicit narrow `ai_lo`/`ai_hi` on the locked cohort (that re-export would be **new work**, outside this evidence-only pass).

---

*End SCOUT evidence check. No Word draft or historical caches modified.*