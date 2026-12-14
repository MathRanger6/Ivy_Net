# SCOUT memo — extending the NBA draft register through 2025

**Date:** 10 December 2026  
**For:** Charles / **NVECTOR** (SCOUT investigation; COMPASS only if campaign-order veto is needed)  
**Status:** Investigation only — **no** changes to `nbaplayersdraft.csv`, `athlete_id_draft_lookup.csv`, canonical HERO, or manuscript.

---

## Executive summary

- **ESPN college box already runs through season label 2025** (`mbb_df_player_box.csv`). **Draft labels stop at draft year 2021** (`DO_NOT_ERASE/nbaplayersdraft.csv`, 1,922 rows; lookup **789** athletes, 2005–2021).
- **Reliable 2022–2025 pick lists** exist on **Basketball-Reference** (primary QA) and **NBA.com**; the repo’s **`nba_api`-style `draft_history.csv` (Jul 2023)** reaches **2023 only** (58 picks/year in 2022–23) and does **not** include 2024–2025.
- **Original Kaggle “publisher” datasets are stale** for this job: Ben Wieland’s “20 Years” (~2022) and David Hovsepian’s “1947–Present” do not replace a schema-matched append to `nbaplayersdraft.csv` without manual QA.
- **Preserve canonicals:** append via **new side files** → validate → only then optional `*_v2025` lookup; keep frozen **2009–2021** HERO exports immutable.
- **Right-censoring:** extending college seasons to 2025 while capping draft at 2025 still leaves **~9,800 athletes whose last ESPN season is 2025** with **unobserved future draft eligibility** (2026+). Do not code them as `Y_draft = 0` for ever-draft hero without an explicit estimand.

---

## Verified on disk today

| Artifact | Rows / range | Role |
|----------|----------------|------|
| `datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv` | **1,922**; `year` **1989–2021**; **60 picks/year** in 2017–2021 | Stage-2 register (+ NBA career stat columns) |
| `datasets/mbb/draft_athlete_match.csv` | **1,922**; same years | Full matcher audit trail |
| `datasets/mbb/athlete_id_draft_lookup.csv` | **789** linked picks; `draft_year` **2005–2021** | `Y_draft` on panel (`panel_rebuild.py`) |
| `datasets/mbb/draft_match_diagnostic_summary.csv` | 789 / 1922 athlete matches globally | 680 failures: draft year outside ESPN spine window; **337** `no_college`; 69 pre-2005 guard |
| `datasets/mbb/mbb_df_player_box.csv` | Seasons **2003–2025** | Game-level spine |

**Recent register — NCAA vs non-NCAA (blank `college` = intl / G League / prep / unknown in BBR convention):**

| Draft year | Picks | Listed college | Blank college |
|------------|-------|----------------|---------------|
| 2017–2021 (each) | 60 | 49–52 | 8–11 |
| 2021 example | 60 | 51 | 9 (e.g. Jalen Green, Giddey, Kuminga, Şengün) |

**Matcher yield (lookup / register), 2017–2021:** ~**80–87%** of picks per year (~48–52 linked `athlete_id`s).

---

## Year-by-year targets for extension (2022–2025)

**Official reference:** [Basketball-Reference NBA draft index](https://www.basketball-reference.com/draft/) (`NBA_2022.html` … `NBA_2025.html`). **Cross-check:** [NBA.com draft archives](https://www.nba.com/news/2022-nba-draft-order) (wording and traded picks).

| Draft year | Expected selections | Notes |
|------------|---------------------|--------|
| **2022** | **58** | League-reduced round (forfeited picks); not 60 — verify against BBR/NBA.com before row-count QA |
| **2023** | **58** | Same |
| **2024** | **58** (US reporting) or **60** (BBR header — reconcile at ingest) | Forfeiture/lockout quirks; **do not assume 60** without per-year count |
| **2025** | **60** | BBR lists **60 selections** (Jun 2025); one slot may show vacant after trade/forfeit |

**Total new register rows (planning):** about **234–240** picks (not 240 if all years were 60).

**Bundled `DO_NOT_ERASE/basketball/csv/draft_history.csv` (nba_api export, 2023-07-06):**

| `season` | Rows | `organization_type` (NCAA = `College/University`) |
|----------|------|--------------------------------------------------|
| 2022 | 58 | 44 NCAA, 14 Other Team/Club |
| 2023 | 58 | 46 NCAA, 12 Other Team/Club |
| 2024–2025 | **0** | Not in file — must refresh API or use BBR |

---

## Source review (including Kaggle)

| Source | Coverage | Fit for `nbaplayersdraft.csv` | Link to ESPN |
|--------|----------|-------------------------------|--------------|
| **Basketball-Reference draft pages** | 1947–present | **Best QA anchor**; map to existing columns (`year`, `overall_pick`, `player`, `college`, `team`, career stats if needed) | Indirect: name + college + year window |
| **NBA.com / `nba_api` `draft_history`** | Repo copy → **2023**; refresh can add 2024–25 | Columns differ (`season`, `overall_pick`, `organization`, `organization_type`, `person_id`) — needs **column map**, not a raw concatenation | `person_id` is **NBA**, not ESPN; `organization_type` separates NCAA vs club |
| **Kaggle — [benwieland/nba-draft-data](https://www.kaggle.com/datasets/benwieland/nba-draft-data)** | ~20 years; **last updated ~Feb 2022** | Same *idea* as register; **stops ~2021** | `playerurl` = SR college page only for NCAA rows |
| **Kaggle — [davidhovsepian/nba-draft-picks-1947-present](https://www.kaggle.com/datasets/davidhovsepian/nba-draft-picks-1947-present)** | Claims 1947–present; **single version, no documented refresh cadence** | Different file (`NBA_Draft_ve.csv`); overseas in college field per description | No ESPN id |
| **Kaggle — [deocheng/nba-data-1946-2026](https://www.kaggle.com/datasets/deocheng/nba-data-1946-2026)** | `dim_draft_history` **8,446** rows, snapshot **2026-08-18** | Strong for **verification** and `player_id` (BR slug); still **no ESPN** | BR slug only |
| **SportsDataverse / hoopR** | Recommended in Aug 2026 Q&A | Not installed in current Anaconda env on Charles’s Mac (Dec 2026 probe) | Same matcher as today |

**Conclusion:** There is **no** evidence the **original** table Charles stored was auto-updated on Kaggle through 2025. Treat **BBR + optional fresh `nba_api` scrape** as the integration source; use Kaggle 2026 dumps only as a **secondary checksum**.

---

## Fields available for linking to ESPN `athlete_id`

**On the register / matcher spine today:**

- `player`, `college`, `year` (draft), `overall_pick`, `team`
- Parsed names in lookup: `draft_name_first`, `draft_name_last`, `matched_display_name`
- Match quality: `match_score`, `match_tier`, school map flags (`school_map_exact`, `school_map_alias`, …)

**On ESPN box (link target):**

- `athlete_id`, `athlete_display_name`, `season`, `team_id`, `team_short_display_name`

**Not available on draft side:**

- ESPN `athlete_id`, ESPN team_id, or stable crosswalk from NBA `person_id` / BR `player_id` to NCAA ESPN ids in repo.

**Matcher logic (unchanged conceptually):** college string → `college_aliases.csv` → school → name gate on box spine → last-season vs draft-year windows (`draft_athlete_match.csv` diagnostics). **`draft_match.py` is still a stub**; production matcher remains **legacy notebook lineage** (`sdv_second` / `obsolete_files/sports_gameplan_old/`).

**NCAA vs non-NCAA entrants:**

| Class | Register signal | NBA API signal | Expected ESPN match |
|-------|-----------------|----------------|---------------------|
| **NCAA** | Non-blank `college` | `organization_type == College/University` | **Target ~80–85%** of listed-college picks (historical) |
| **International / G League / prep** | Blank `college` or club name in text fields | `Other Team/Club`, non-college org | **No** automatic match; exclude from college-hero draft pool or manual review |
| **High school** | Rare; blank or HS in text | `High School` in API file | No college box path |

---

## Recommended integration plan (preserve canonical figures)

### Phase 0 — Freeze (no overwrite)

1. Copy `DO_NOT_ERASE/nbaplayersdraft.csv` → `nbaplayersdraft_1989_2021_frozen.csv` (same for current `athlete_id_draft_lookup.csv`).
2. Document checksums in a small `draft_extension_provenance.json`.

### Phase 1 — Build extension extract

1. Pull **2022–2025** picks from **BBR** (or refresh `nba_api` `draft_history` for 2024–25 + backfill 2022–23 for `organization_type`).
2. Normalize to **existing register column names**; assign new sequential `id` values continuing from 1922.
3. QA gate per year: **row count = official**; spot-check top 5 picks vs NBA.com; flag traded/franchise pick display strings.

### Phase 2 — Re-run matcher (parallel outputs)

1. Run legacy matcher → `draft_athlete_match_2022_25.csv` (or full refresh `draft_athlete_match.csv` in a **branch folder**).
2. Emit **`athlete_id_draft_lookup_2022_25_addendum.csv`** first; after human QA, optional merged `athlete_id_draft_lookup_through_2025.csv`.
3. **Do not** replace canonical lookup until Charles signs match-rate tables (by year, tier, NCAA-only).

### Phase 3 — Panel / hero (new epoch only)

1. New panel rebuild config (e.g. `season_max=2025`, `draft_register_through=2025`) → **new** provenance slug (e.g. `pass_a_*_9_25_*`), not overwriting `HERO_q16_allt_min20_mg10_9_21_last_ps.*`.
2. Keep **2009–2021 POST-QC** Alex / JN / TOP7 artifacts **unchanged**.

### Phase 4 — Reporting

- Publish year table: register picks, NCAA-listed, linked ESPN, manual review queue.
- Update `20261113_MBB_DATA_SOURCES_register.md` (provenance URL + date) — **not** Ch.3 manuscript prose unless Charles promotes epoch.

---

## Right-censoring and players still in college at the endpoint

**If college window extends to ESPN season 2025 but draft outcomes are coded only through the **2025 NBA draft**:\*\*

1. **New positives:** College players drafted in **2022–2025** gain valid `Y_draft = 1` once matched (e.g. 2025 lottery picks from 2024–25 NCAA season).
2. **False negatives if mis-coded:** Athletes with **last box season 2025** (~**9,795** distinct `athlete_id`s, Dec 2026 count) include **returners** and **underclassmen** whose NBA outcome is **not yet observed** (2026 draft onward). Coding them **`Y_draft = 0` (ever)** is **censored**, not “not drafted.”
3. **Same structural issue as 2021 cap:** Seniors in **2020–21** who later entered the **2022** draft were **undraft-labeled** under a 2021 register in any panel that treated missing lookup as 0. Extending the register fixes **past** censoring for years ≤2025 but **moves** the censoring boundary to **post-2025** draft classes.
4. **Estimand choices (for methods, not implemented here):**
   - **A.** Hero window **2009–2021** only (locked) — unchanged.
   - **B.** Extend seasons to **2025** but **truncate draft label** to players whose **last college season ≤ draft year − 1** and **no return** in box (complicated).
   - **C.** Report **two** outcome flags: `Y_draft_through_2025` vs `Y_draft_ever_observed` with explicit **censoring indicator** for last-season ≥ 2024.

**Verified censoring scale (current lookup still 2021):** athletes with **last season 2023 / 2024 / 2025** have **0%** in today’s lookup — all would appear undrafted until extension + censoring rules.

---

## Suggested manuscript wording (optional — do not paste without Charles)

> NBA draft selections through June 2025 were merged from [source, e.g. Basketball-Reference] into our historical register and linked to ESPN college athletes using name and school keys with hand-audited college aliases. International and non-NCAA entrants without U.S. college box appearances are outside the college performance spine. Players observed in college through 2024–25 may remain draft-eligible after our draft-outcome cutoff; our primary analysis window [2009–2021] avoids that right edge.

---

## On disk — `datasets/mbb/DO_NOT_ERASE/new_kaggle/` (10 Dec 2026)

Charles dropped three Kaggle packages here. **Use `NBA_Data_1946-2026/csv/public.dim_draft_history.csv` for 2022–2025.** Layout **re-checked 16:46** after Charles cleaned the Wieland folder.

| Folder | What it actually is | Draft years | Action |
|--------|---------------------|-------------|--------|
| `NBA Draft Basketball Player Data 1989-2021/nbaplayersdraft.csv` | **Byte-identical** to frozen `DO_NOT_ERASE/nbaplayersdraft.csv` (SHA-256 prefix `9cedeccc384220f3`, 212,404 bytes; zip dated May 2022) | 1989–2021 | **Provenance found** — this *is* the original register. Do not replace. |
| `20 Years of NBA Draft Data/` | Wieland **`draft-data-20-years.csv`** now extracted (1,868 rows; DraftYear **1990–2021**). Duplicate `csv/` dump **removed**. | Through 2021 | Reference / checksum only — does not extend Y. |
| `NBA_Data_1946-2026/` | deocheng snapshot **2026-08-18**; `_manifest.txt`; `csv/` 92 tables | `dim_draft_history`: **1947–2026** | **Extension source** |

**`public.dim_draft_history.csv` (8,446 rows) — 2022–2025 for NVECTOR:**

| Year | Rows | College listed (NCAA-like) | Blank college | Vacant `player_name` | Notes |
|------|------|----------------------------|---------------|----------------------|--------|
| 2022 | 58 | 44 | 14 | 0 | Matches nba_api `draft_history.csv` |
| 2023 | 58 | 46 | 12 | 0 | Same |
| 2024 | 60 | 43 | 17 | **2** (PHI 59, PHO 60 empty) | **58 named picks** — matches press “58 selections” |
| 2025 | 60 | 46 | 14 | **1** (NYK 60 empty) | 59 named picks |
| 2026 | 60 | — | — | 0 | Present in dump (post-June 2026); **out of requested window** |

**2022–2025 total:** 236 table rows; **~179** with a college string (link candidates); **57** blank-college (intl / G League / etc.). 2021 names: **60/60** overlap frozen register vs this table.

Link fields: `player_name`, `college`, `season`, `pick_overall`, `team_abbr`, BR `player_id`. Still **no ESPN `athlete_id`**.

---

## Thread log

- **2026-12-10** — SCOUT verified counts on local CSVs; BBR/NBA/Kaggle/deocheng/nba_api sources reviewed; censoring counts from full box scan.
- **2026-12-10 (later)** — Charles placed downloads in `DO_NOT_ERASE/new_kaggle/`. Confirmed frozen register = Kaggle 1989–2021 file; deocheng `dim_draft_history` covers 2022–2025; Wieland zip unused; `20 Years/csv/` is a duplicate 6.3 GB extract.
- **2026-12-10 ~16:46** — Charles fixed layout: Wieland CSV extracted; stray 6.3 GB `20 Years/csv/` gone. Re-verified.
- **2026-12-10 evening** — SCOUT linked 2022–2025 (`sports/scripts/link_draft_extension_2022_2025.py`); side files under `datasets/mbb/draft_extension_2022_2025/`; NVECTOR handoff `5-Manuscript/03_Data_and_Empirics/notes/20261210_Ch3_SCOUT_draft_link_2022_2025.md`. Frozen lookup untouched. Cohort 615 → **688** if through-2025 label is used.
- **2026-12-10 ~17:17** — Charles asked whether datasets can be updated to run 2009–2025 scripts. Answer: **do not overwrite** frozen lookup/register/membership. Box already through 2025; live `Y` still 2021. A 9–25 last-ps run is a **new epoch** (`_9_25`) that must read the proposed 970-row lookup and keep right-censoring explicit. Outcome-only 615→688 on the frozen 22,795 is the ready comparison.
- **2026-12-10 ~17:25** — Charles chose **B**. Wired `--draft-lookup through-2025` / `MBB_DRAFT_LOOKUP` (frozen 789-row CSV not replaced). Ran Pass A last-ps 2009–2025 → `pass_a/epoch_9_25/`: **28,355** athletes, **795** `Y=1`, **6,056** right-censored. Frozen SHAs unchanged.
- **2026-12-10 ~17:30** — NVECTOR exploratory instructions: `5-Manuscript/03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md`.