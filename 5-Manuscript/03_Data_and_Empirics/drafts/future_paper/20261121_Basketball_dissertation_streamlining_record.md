# Basketball dissertation streamlining record

21 November 2026. This is the research and future-paper record, not dissertation prose.

## Decision and scope

Charles requested the same dissertation-focused treatment as the Army section: retain the explanations of the work, use the existing results, and move detailed unresolved questions here. No data pipeline was rerun and no scientific finding was strengthened. The Army naive-plot placeholder was left unchanged.

The working Word draft remains `../20261113_Ch3_basketball_section_DRAFT.docx` (updated internally to 21 November). The adjacent `20261121_Ch3_basketball_section_DRAFT_PAPER.docx` preserves the complete pre-edit Word draft, including its footnotes, tables, and revisions. The Markdown draft remains a historical snapshot, not the newly edited working copy.

## What the dissertation retains

- Why this setting fits: individual scoring records, identifiable teams, and selection across teams into a scarce opportunity.
- The ESPN collection, draft linkage, school-name reconciliation, and manual review.
- The work needed to exclude incomplete schedules, reconstruct seasons, standardize PPM, and compute the leave-one-out peer mean before selecting final observed seasons.
- More than ten recorded team games and at least twenty total minutes per player-team-season; no claim that these are twenty minutes per game.
- The recorded sample of 22,795 players and 615 draft matches.
- Native mathematical definitions, subject to removal of internal evidence notes.
- The existing own-performance and B2 plots, with accurate captions and distinct binning acknowledged.
- Important limits: incomplete performance measure, nonrandom teams, equal peer weights, name-based matching, final season within the window, and draft outcomes observed only through 2021.

## Work deferred to the future paper

1. Recover the original draft-register download source and date; reconcile competing raw record counts. Do not describe 615/780 as a match rate.
2. Tabulate linkage coverage, false matches, unmatched college draftees, and manual-review decisions.
3. Recover intermediate sample-flow counts from the pipeline; the dissertation retains the verified final count without invented intermediate numbers.
4. Quantify right-edge coverage: players continuing after 2021 and draft selections after 2021. Consider an outcome-aligned follow-up window before publication. This limitation remains explicit in the dissertation.
5. Reconcile the source note's filter-order statement with the code for ever-draft versus season-specific labeling. Retain the actual order used in the saved run.
6. Evaluate the low twenty-minute total-season floor, equal weighting of reserves and starters, and alternative performance measures.
7. Assess sorting, conditional own-performance bands, peer measures, binning sensitivity, and uncertainty before making a causal or robust inverted-U claim.
8. Harmonize figure presentation. The own-performance figure has a legacy 'ventile' label despite sixteen bins and a reused HERO/LOO footer; the actual plotted axis is own performance. The caption states the correct axis and bin count. The B2 plot uses ten equal-width bins. Existing image files were retained unchanged, rather than rerun or relabeled as a new result.

## Editorial changes

Added an opening synopsis. Replaced numbered pipeline instructions with connected methods paragraphs. Removed the incomplete flow table, redundant code-variable table, internal paths, audit footnotes, flags, and executive-summary change log from the dissertation reading text. These are preserved below and in the complete paper copy. Omitted unsupported broad statements about weak sorting and about the Army curve. The results now proceed from own performance to teammate performance and distinguish an upper-bin decline from evidence of a pronounced inverted U.

## Figure provenance

- `3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/PASS_A_naive_ability_q16_allt_min20_mg10_9_21_last_ps.png`
  SHA-256: `839f4f43cc294c3256e4cc660cda97489c320876e6d20d4ff8c9ec68ec094d35`
- `3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/b13_sports_heroes/HERO_ew10_allt_min20_mg10_9_21_last_ps_b13_parity_ew10_loo_lastps_ever.png`
  SHA-256: `72e491d21a76125ed677c8c35f9e681eb3135a89db2de400b30d91604b9c5776`

## Original unresolved flags and change log — historical, not current conclusions

Flags for Charles

1. SCOUT's note has the filter order backward for this run. SCOUT wrote that the 20-minute and 10-game floors are applied after peer quality is computed. In the run of record they are applied before (panel_rebuild.build_from_box, called through pass_a_empirical_bundle._prepare_hero_panel with y_draft_mode = ever). The "floors after peer quality" order exists only in the other labeling mode (season), which this figure does not use. The prose follows the code. Worth asking SCOUT to correct A5 and B6.

2. "min20" is 20 minutes in the whole season, not per game. That is a very low floor. Your settled list said "minute floor ≥ 20"; the prose says "in the whole season" so no reader takes it as per game.

3. Canonical basketball (B2 · EW10 · last-ps · ever) is flat / not concave, not an inverted U. The paired Army canonical shows a strong monotone promotion gradient on B2 — same *construction*, different *shape*. The executive summary must not say "the same shape in all four systems." Headline Ch3 = canonical pair only unless Charles adds BoE in an appendix sentence.

4. The 2021 edge. Players still in college after 2021 have 2021 treated as their final season, and anyone drafted in 2022 or later counts as undrafted. The box-score file runs through 2025, so the number affected can be counted from data already on disk. That is a small new count, not a rerun, but I did not do it. Your call whether to count, restrict the window, or state it as a limitation (as drafted).

5. 615 is not a match rate. 615 drafted players in the sample against 780 picks mixes three things: non-college draftees, college draftees who failed to match, and drafted players who fall outside the sample (for example under the minutes floor). The prose does not divide one by the other.

6. Criterion 2 is weak here. Basketball teams are not formed at random, but measured sorting by scoring rate is near zero. The prose claims only that rosters are institutionally formed and that peer quality varies across teams. It points to the assignment chapter for the rest.

7. Criterion 5 and the executive summary. The summary's criteria paragraph says the peers a person is compared with are the people competing for the same places. In basketball the competitors include players we never observe. The prose treats this as the main way basketball fits the closed-system criterion only partly.

8. Peer quality is an equal-weight average. A reserve with 25 minutes counts as much as a starter. This is stated as a limitation, not fixed.

Executive summary changes made

In 20261109_Ch3_executive_summary_DRAFT.md, the basketball paragraph now says the seasons are 2009 through 2021 (verified in the run record; bracket removed). It says the draft's sixty places are shared with players from outside college basketball, and it adds the open field to what this system cannot give us. Open item 4 is marked resolved. No other paragraph was changed.

## Original evidence footnotes — preserved verbatim

### Original note 1

 Verified. Season totals are built from game rows in sports/sports_pipeline/panel_rebuild.py (build_from_box).

### Original note 2

 Recalled. Institutional description; SCOUT A1.

### Original note 3

 Verified. 780 rows with draft year 2009–2021 in datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv (SCOUT B1, read 13 November). Sixty per year is the two-round format.

### Original note 4

 Verified for transfers (one row per player, team and season; build_from_box groups by athlete, season and team). Recalled for the share of non-college draftees; not counted.

### Original note 5

 Verified. 3-Master_Plan/re_entry/HEROs_and_PASSes/MBB_empirical_roster_select_replay.md: about 6 percent of variation in ability is between teams; estimated homophily near zero.

### Original note 6

 Recalled. SCOUT A2.

### Original note 7

 Verified that the loaders are named in sports/sports_pipeline/ingest_box.py and data_integrity.py (SCOUT register, row 1). TK: the download command and date of the last full refresh.

### Original note 8

 Verified. sports/documents/SPORTS_DATA_GAMEPLAN.md (the 530_sports_pipeline.ipynb conductor and sports_pipeline modules replacing the separate notebooks).

### Original note 9

 Verified file and counts. Recalled origin: advisor memos cite Basketball-Reference; an older note suggests a hoopR or GitHub table. Not proven from the file.

### Original note 10

 Verified. SPORTS_DATA_GAMEPLAN.md, Stage 2a–2c; datasets/mbb/DO_NOT_ERASE/college_aliases.csv; draft_match_manual_feedback_template.csv.

### Original note 11

 Verified. SPORTS_DATA_GAMEPLAN.md, working agreement, point 2.

### Original note 12

 Verified that the figure uses points per minute only (perf_metric: ppm in the provenance file). Recalled for the dropped Sports-Reference spine (SCOUT A2).

### Original note 13

 Verified. Canonical: b13_sports_heroes/HERO_ew10_*_last_ps_*_lastps_ever_provenance.json and 5-Manuscript/Ship_Shape/CANONICAL_HERO_LOCK.md (17 November 2026). Prior lock: pass_a/HERO_q16_allt_min20_mg10_9_21_last_ps_provenance.json (sensitivity only).

### Original note 14

 Verified. Columns read in build_from_box: game, athlete, season, team, names, minutes, points.

### Original note 15

 Verified. SCOUT register row 1, checked 13 November.

### Original note 16

 Verified. SCOUT B1 and register row 3. SCOUT gives both 1,921 and 1,922 rows in different places; confirm which before print.

### Original note 17

 TK. Register, gap 1.

### Original note 18

 Verified. SPORTS_DATA_GAMEPLAN.md, Stage 2.

### Original note 19

 TK. The lookup file is recalled at 789 drafted players with draft years 2005–2021 (register row 5); not recounted.

### Original note 20

 Verified from code, not from SCOUT's note. Steps 1–6: panel_rebuild.build_from_box and _apply_box_qc. Steps 7–8: panel_build.apply_perf_metric_for_analysis and recompute_teammate_loo_pool_quality. Step 9: y_draft_mode.restrict_to_last_season_rows. Called in that order by sports/scripts/pass_a_empirical_bundle.py, _prepare_hero_panel, for y_draft_mode = ever. SCOUT's A5 and B6 say the floors come after peer quality; that is true only for the season labeling mode, which this figure does not use.

### Original note 21

 Verified. minutes is the sum over the season's games; the floor is minutes >= 20.

### Original note 22

 Verified. Provenance file: n_rows 22,795, n_drafts 615.

### Original note 23

 Verified that box_qc_provenance_lines prints these counts; TK values.

### Original note 24

 Verified. panel_build.standardize_perf_zscore_by_season, applied before the final-season restriction, so the reference is all player-seasons in the sample that season.

### Original note 25

 Verified. Grouping key is team and season in recompute_teammate_loo_pool_quality.

### Original note 26

 Verified. Labels from 3-Master_Plan/re_entry/PEER_INFLUENCE_AXES_MISMATCH.md. The provenance file names the axis "LOO teammate mean perf z; self excluded."

### Original note 27

 Verified. The formula is (team sum minus own value) divided by (count minus one), with no minutes weight.

### Original note 28

 Verified. poolq_winsor_quantiles = (0.01, 0.99), applied to peer quality over all player-seasons before the final-season restriction.

### Original note 29

 Verified. Y_draft is membership in athlete_id_draft_lookup.csv, set in build_from_box; provenance y_draft_mode: ever, panel_rows: last-ps.

### Original note 30

 Verified from code that the window is applied before the final-season restriction, and that the register ends with 2021. Not counted how many players are affected. See flag 4.

### Original note 31

 Verified (canonical EW10). b13_sports_heroes/PASS_A_binned_draft_rate_poolq_loo_ew10_allt_min20_mg10_9_21_last_ps_b13_parity_ew10_loo_lastps_ever.csv: bin 0 draft rate 1.31 percent (n=763), bin 8 peak 4.05 percent (n=988), bin 9 2.93 percent (n=682). LPM annotation on PNG: β₂ = +0.00172, flat / not concave. Sensitivity (Q16): pass_a/..._q16_...csv lowest 1.90 percent, highest 3.51 percent.

### Original note 32

 Verified. pass_a/PASS_A_binned_draft_rate_ability_q16_allt_min20_mg10_9_21_last_ps.csv: 0 percent in bins 1–5, 16.0 percent in bin 16.

### Original note 33

 Recalled. SCOUT A12 lists a Band of Excellence figure that fixes own performance in a band and varies peer quality (basic_data_plots/CCT_draft_rate_ai_band_poolq_loo_min20_ppm_z2_3_dft.png). The dft tag in its filename indicates a different sample (teams with at least one drafted player). Not reviewed for this draft.

## Source snapshot: 20261113_MBB_DATA_SOURCES_register.md

# MBB data sources register — Chapter 3 (SCOUT)

**Charles / FOUNDY** | 13 November 2026 | **Living doc** — extend as provenance is confirmed; no new scraping in this pass.

**Purpose:** One table of **where files come from**, what the pipeline uses them for, and what is **verified on disk today** vs **needs Charles’s memory or a one-line file header**.

**Canonical wiring:** `sports/sports_pipeline/paths.py`, `sports/documents/SPORTS_DATA_GAMEPLAN.md`, `datasets/mbb/DO_NOT_ERASE/README.txt`.

---

## Pipeline layers (read order)

```text
[1] ESPN college box (game-level)     → mbb_df_player_box.csv (+ team box, schedule)
[2] NBA draft register                → DO_NOT_ERASE/nbaplayersdraft.csv
[3] Draft ↔ ESPN match                → draft_athlete_match.csv → athlete_id_draft_lookup.csv
[4] Optional SR advanced scrape       → DO_NOT_ERASE/bpm_player_season_raw.csv → matched
[5] Panel + LOO + filters             → player_season_panel_530.csv
[6] Pass A HERO (Ch.3 figure)         → pass_a/HERO_q16_allt_min20_mg10_9_21_last_ps.*
```

**Chapter 3 locked window:** collegiate seasons **2009–2021** on the panel/HERO run (`HERO_q16_allt_min20_mg10_9_21_last_ps_provenance.json`). **Not** the full span on disk for box (see below).

---

## Source register

| # | File (repo path) | One row represents | External source (as documented) | How obtained | Season / years on disk today | Used in Ch.3 lock? | Status |
|---|------------------|--------------------|---------------------------------|----------------|------------------------------|--------------------|--------|
| 1 | `datasets/mbb/mbb_df_player_box.csv` | One **game** appearance (player in a game) | **ESPN** men's college basketball box scores via **sportsdataverse** / **hoopR** ecosystem (`ingest_box.py`, `data_integrity.py`) | Historical: legacy **sdv_first** notebook ingest; frozen CSV on disk. **`ingest_box.py` is a stub** (skip if file exists). | **2003–2025** game rows (**verified** 13 Nov 2026) | **Yes** — aggregated to 2009–2021 for HERO | **Verified** coverage; **TK** exact download command/date |
| 2 | `datasets/mbb/mbb_df_team_box.csv` | Team-game box | Same ESPN / SDV spine | Same lineage as (1) | Present (not re-counted today) | Supporting spine | **Verified** file; **TK** ingest date |
| 3 | `datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv` | Drafted player **career summary** row in register (not one row per pick only) | Advisor memos: **Basketball-Reference** NBA draft; gameplan: static register. **SpecStory (Aug 2026):** may be GitHub/hoopR-style table — **not proven from file metadata** | One-time CSV into `DO_NOT_ERASE/` | **`year` 1989–2021**, 1,922 rows (**verified**) | **Yes** — Y_draft link for college athletes in window | **Verified** counts; **TK** original URL/repo |
| 4 | `datasets/mbb/draft_athlete_match.csv` | Draft row + match diagnostics | **Derived** — matcher output (legacy `sdv_second` / future `draft_match.py`) | Pipeline stage 2 | All matcher attempts | Link stage | **Verified** role; **TK** match-rate table in methods |
| 5 | `datasets/mbb/athlete_id_draft_lookup.csv` | Drafted athlete → `athlete_id` | **Derived** from (3)+(1) + `college_aliases.csv` | Pipeline / notebook | **789** rows, draft years **2005–2021** max (**documented** SCOUT Q&A Aug 2026) | **Yes** — defines `Y_draft` in panel | **Recalled** counts; re-verify before print |
| 6 | `datasets/mbb/DO_NOT_ERASE/college_aliases.csv` | Draft college string → ESPN school display | **Hand-curated** crosswalk | Human QA loops (gameplan Stage 2a) | Living file | **Yes** — match quality | **Verified** role |
| 7 | `datasets/mbb/DO_NOT_ERASE/sr_school_slug_crosswalk.csv` | ESPN `team_id` → SR school slug | **Hand-curated** + heuristics | SR scrape prep | Living | **No** for PPM-only HERO | **Verified** role |
| 8 | `datasets/mbb/DO_NOT_ERASE/bpm_player_season_raw.csv` | Player-season on SR advanced page | **Sports-Reference.com** /cbb (scrape) | Custom scraper (`scrape_bpm.py` lineage) | Multi-season; expensive to refresh | **No** for canonical HERO (PPM) | **Verified** role |
| 9 | `datasets/mbb/DO_NOT_ERASE/bpm_player_season_matched.csv` | SR row on `(athlete_id, season, team_id)` | **Derived** merge | Merge notebook / `bpm_merge` | Living | Sensitivity / `PERF_METRIC` switches | **Verified** role |
| 10 | `datasets/mbb/player_season_panel_530.csv` | Player-season-team analysis row | **Derived** — `panel_rebuild.build_from_box` + draft + optional BPM | `530_sports_pipeline.ipynb` / `panel_rebuild.py` | Depends on rebuild config | Intermediate | **Verified** file exists |
| 11 | `datasets/mbb/DO_NOT_ERASE/basketball/csv/*.csv` | NBA league tables (draft history, combine, etc.) | **NBA**-style exports (`draft_history.csv`, `draft_combine_stats.csv`, …) | Bundled reference / combine bridge | Not fully inventoried today | **No** Ch.3 main text (combine bridge optional) | **Verified** folder; **TK** Charles: which package (nba_api?) |
| 12 | `datasets/mbb/DO_NOT_ERASE/all_seasons.csv` | **NBA** player-season (pro), not college | Likely NBA stats export (columns: `team_abbreviation`, `season` 1996-97, …) | Bundled in `DO_NOT_ERASE` | Pro seasons | **Not** college Ch.3 spine | **Verified** peek; **out of scope** for MBB HERO |

---

## What Chapter 3 prose should cite

| Concept | Cite in print (suggested) |
|---------|---------------------------|
| College performance | ESPN-college box scores accessed via **sportsdataverse** / **hoopR** (add package citations Charles uses). |
| Draft outcome | NBA draft register (`nbaplayersdraft.csv`); methods: match to ESPN athletes by name + college + **hand-audited** aliases. |
| Optional advanced stats | Sports-Reference scrape; **not** the primary Ch.3 performance measure. |

Early advisor memos (`sports/documents/sports_mechanisms/college_basketball_empirical_design.md`) list **Sports-Reference (college)** and **Basketball-Reference (draft)** URLs — align Ch.3 with **actual** pipeline: **ESPN box spine + SR scrape for BPM**, **draft register** for Y.

---

## Gaps to close (Charles / SCOUT, no scraping required)

1. **`nbaplayersdraft.csv`** — one sentence: downloaded from **[URL or R script name]** on **[date]**; confirm Basketball-Reference vs hoopR export.
2. **`mbb_df_player_box.csv`** — last full refresh: **command** (R `load_mbb_player_box()` or Python SDV) and **date**; note file already contains **through 2025** while Ch.3 uses **2009–2021**.
3. **`athlete_id_draft_lookup.csv`** — publish **match rate** and **manual review count** in flow table (A5).
4. **`all_seasons.csv` / `basketball.zip`** — label as **NBA sidecar** or archive; remove from “college sources” unless repurposed.

---

## Related repo docs (not duplicates of this register)

| Doc | Role |
|-----|------|
| `sports/documents/SPORTS_DATA_GAMEPLAN.md` | Forward pipeline contract |
| `talent/documents/Scout_background_CBB_pool_quality_draft_rate.md` | Short source list (pre-Ch.3) |
| `3-Master_Plan/re_entry/SCOUT_and_COMPASS/SCOUT_and_COMPASS_Q_and_A.md` | Draft register years, box 2022–25 |
| `5-Manuscript/03_Data_and_Empirics/notes/20261113_SCOUT_Response_Ch3_basketball.md` | Full A+B answers (A2/A3 cross-link this register) |
| `5-Manuscript/03_Data_and_Empirics/notes/20261113_Ch3_Questions_for_SCOUT_and_PEER.md` | FOUNDY questionnaire (SCOUT doc list includes register) |

---

## Thread log

- **2026-11-13** — SCOUT created register; box seasons **2003–2025** verified; Ch.3 HERO lock **2009–2021**.


## Source snapshot: 20261113_SCOUT_Response_Ch3_basketball.md

# Response to FOUNDY — Chapter 3, college basketball / NBA draft (SCOUT)

**SCOUT → Charles / FOUNDY** | 13 November 2026 | **DRAFT** (no new analysis; verified from repo paths read today unless tagged **recalled**)

Answers follow `20261113_Ch3_Questions_for_SCOUT_and_PEER.md` (Parts A + B).

---

## Part A — Shared outline

### A1. Why this system fits the five criteria

| Criterion | How MBB + draft fits | Where it fits only partly |
|-----------|----------------------|---------------------------|
| **1. Observed performance** | Season box-score points and minutes are observed before draft; **points per minute (PPM)** is built from those totals. **verified** — `sports_pipeline/panel_build.py` (`assign_perf_from_metric`, `perf` column). | PPM is one box-score scalar; draft decisions use unobserved scouting. **recalled** — Alex named PPM as the Ch.3 measure in PD52 / executive summary. |
| **2. Non-random groups** | **Team-season** is the group; rosters are institutionally formed, not a random draw. **verified** — group key `(team_id, season)` for LOO in `recompute_teammate_loo_pool_quality`. | No formal test of homophily in Ch.3; empirical ρ ≈ 0 on MBB. **verified** — `MBB_empirical_roster_select_replay.md`. |
| **3. Global selection** | NBA draft fills **league-wide** slots from the college-eligible pool, not a separate contest inside each team. **recalled** — institutional fact + Alex criteria. | Many picks never played college in this panel (international, HS, G League); the college panel is not the full draft universe. **verified** — draft table 780 picks in 2009–2021 vs 615 ever-drafted college rows in HERO (`_provenance.json`). |
| **4. Limited places** | **60 picks per year** (two rounds) cap advancement. **recalled** | Not all 60 map to rows in the college box-score panel; chapter must state college-linked share explicitly (see B9). |
| **5. Mostly closed** | College career is mostly entry → one or more seasons → draft or exit; mid-season NBA entrants from college are rare in design. | **Transfers** and **multi-team seasons** break a pure closed roster; handled as multiple team-season rows. **verified** — one row per player-season-team in spine docs. |

### A2. Search story (narrative)

**recalled** narrative grounded in **verified** file contracts:

We started from a simple observational target: link **who got drafted** to **how good their teammates looked** on the same court, using only public sports data. The first durable choice was to anchor everything on **ESPN-style men's college box scores** accessed through **sportsdataverse / hoopR-style loaders**, because they give repeatable player–team–season identities (`athlete_id`, `team_id`, `season`) suitable for a panel. That spine replaced an older pattern of hopping across several notebooks (`sdv_first`, `sdv_second`, scrape notebooks) without a single conductor.

**NBA draft outcomes** came from a consolidated **`nbaplayersdraft.csv`** register (see B1). Matching draft names and colleges to ESPN athletes was never fully automatic: we built **`athlete_id_draft_lookup.csv`**, **`DO_NOT_ERASE/college_aliases.csv`**, and human feedback templates for misses. That loop cost real time but is what makes Y_draft auditable.

**Sports-Reference (SR) advanced stats** were added as a **second pass** on the same ESPN keys—BPM/OBPM/DBPM and scrape crosswalks—not as a second universe of players. The forward contract is in `sports/documents/SPORTS_DATA_GAMEPLAN.md`: durable inputs live under `datasets/mbb/DO_NOT_ERASE/`; disposable rebuild cache under `datasets/mbb/`.

**Performance measure:** explorations used BPM and alternatives, but the **Chapter 3 / Pass A lock** is **PPM**, z-scored within season for pooling and LOO. **verified** — `HERO_q16_allt_min20_mg10_9_21_last_ps_provenance.json` (`perf_metric`: `ppm`).

**When the design settled:** the **530 conductor + `sports_pipeline` modules** (2025–2026) and the **Pass A HERO lock** (2009–2021, min20, mg10, last-ps, ever-Y, q16 on `poolq_loo`) are the run FOUNDY should cite. **verified** — provenance JSON + `pass_a_empirical_bundle.py` header.

**Where datasets came from (recorded):** consolidated register **`5-Manuscript/03_Data_and_Empirics/notes/20261113_MBB_DATA_SOURCES_register.md`** (file-by-file). On disk today the ESPN spine `mbb_df_player_box.csv` spans **2003–2025** game rows (**verified** 13 Nov 2026); Ch.3 HERO still **restricts analysis to 2009–2021**. Draft register in `DO_NOT_ERASE/nbaplayersdraft.csv` spans draft **`year` 1989–2021** (1,922 rows). Exact **download URLs and scrape dates** for the frozen CSVs are **not** in git metadata — register lists **TK** items for Charles (one line each in methods).

**Dead ends (one line each):** treating SR as its own spine without ESPN match (**dropped**); relying on `dedupe` for draft matching (**parked** per gameplan); using full-panel all-seasons HERO without deciding `last-ps` vs `all-ps` estimand (**resolved** in `y_draft_mode.py`).

### A3. Raw sources

| Source | Publisher / host | Row grain | Person ID | Years in file / used | Obtained | Terms |
|--------|------------------|-----------|-----------|----------------------|----------|-------|
| ESPN MBB player box (sportsdataverse) | ESPN via **sportsdataverse** / **hoopR** (`ingest_box.py`, `data_integrity.py`) | Player-game → aggregated to player-season | `athlete_id` | File **2003–2025** on disk; **Ch.3 uses 2009–2021** | Legacy **sdv_first** ingest → frozen `datasets/mbb/mbb_df_player_box.csv`; Stage-1 refresh stub | **Verified** seasons/range; **TK** download date/command — see **MBB_DATA_SOURCES_register** #1 |
| NBA draft register | **`datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv`** | Draft register row (career stats block) | register `id` | **`year` 1989–2021**, 1,922 rows | Static CSV in DO_NOT_ERASE; advisor memos cite **Basketball-Reference**; hoopR/GitHub origin **plausible, not verified** (SCOUT Q&A Aug 2026) | **Verified** counts; **TK** original URL — register #3 |
| Draft ↔ ESPN match | `athlete_id_draft_lookup.csv` | Matched draft row + ESPN athlete | `athlete_id` when matched | Matches through 2021 | Pipeline Stage 2 / `530` | — |
| SR advanced BPM | `DO_NOT_ERASE/bpm_player_season_raw.csv` (when present) | Player-season on SR slug | matched to `athlete_id` post crosswalk | Scrape window per scrape job | Web scrape + slug crosswalk | **recalled** — SR terms of use; rate limits noted in gameplan |

### A4. Linking records

**Draft → ESPN spine**

- **Match keys:** parsed draft name, college string, year; then fuzzy name + **`college_aliases.csv`** school equity. **verified** — `SPORTS_DATA_GAMEPLAN.md` Stage 2a–2c; lookup columns in specstory-exported schema (`match_score`, `match_last_name_score`).
- **Match rate:** **not recorded** in a single canonical markdown table today — **Open item** for Charles. Prior agent notes: **789** rows in lookup file, max draft year 2021 (**recalled** from prior session grep, not re-counted today).
- **Unmatched:** remain in QA exports / feedback templates for human review. **verified** — gameplan pause points.

**ESPN → SR**

- `sr_school_slug_crosswalk.csv`, `sr_school_slug_aliases.csv`, `bpm_player_season_matched.csv`. **verified** — gameplan durable file table.
- Human curation: **yes** for slug aliases and college aliases.

### A5. Cleaning and final sample — flow table

**Order note (verified from code):** build full player-season panel → assign `perf` (PPM) → optional z-score within season → **`recompute_teammate_loo_pool_quality`** (peer measure on **all** rows in that frame) → **`restrict_to_last_season_rows`** when `panel-rows last-ps` → then analysis filters (`dropna` on `poolq_loo`, `Y_draft`, `min_minutes`, `min_team_season_games`, optional team-has-draf tee filter). **verified** — `sports_pipeline/panel_build.py`, `y_draft_mode.py` docstring (apply Y and LOO **before** minute/game floors where noted).

| Step | What it does | Why | Count after |
|------|----------------|-----|-------------|
| Raw box aggregate | Player-season-team rows from ESPN box | Spine | **not recorded** in one saved run log (Charles: pull from last `530` rebuild report if needed) |
| Join draft outcome | `Y_draft` from lookup | Advancement | **not recorded** |
| Assign PPM + z within season | `perf` for LOO | Performance + commensurate peers | **not recorded** |
| LOO teammate mean `poolq_loo` | B2 peer context | HERO x-axis | **not recorded** |
| Last season only (`last-ps`) | One row per athlete at max season | Ch.3 estimand | **not recorded** |
| `dropna(poolq_loo, Y_draft)` | Analysis-ready | **not recorded** |
| `min_minutes >= 20` | Playing-time floor | Stabilize PPM | **not recorded** |
| `min_team_season_games > 10` | Drop thin team-seasons | Exclude fragmentary schedules | **not recorded** |
| Final HERO sample | q16 binning + plot | **verified** | **n = 22,795**, **615** drafted — `HERO_q16_allt_min20_mg10_9_21_last_ps_provenance.json` |

### A6. Four concepts

**Performance**

- **Definition:** points per minute for the player-season, then **z-scored within season** before LOO when winsor/z path is active for Pass A lock. **verified** — provenance footer “PPM z”; `apply_perf_metric_for_analysis(..., zscore_perf_within_season)`.
- **Column:** `perf` (underlying), ability ventiles use same `perf` for naïve panel. **verified** — `pass_a_empirical_bundle.py`.

**Group**

- **Definition:** teammates sharing **`team_id`** in **`season`** (team-season roster). **verified** — `recompute_teammate_loo_pool_quality`.
- **Timing:** same season as the focal player-season row (before `last-ps` collapse).

**Peer quality (B1–B4)**

| Code | In MBB code? | Ch.3 canonical figure? |
|------|----------------|----------------------|
| **B1** full-group mean incl. self | Team mean talent constructs exist for diagnostics (`tier1` congestion_quality) | **No** on locked HERO |
| **B2** LOO peer mean | **`poolq_loo`** | **Yes** — HERO x-axis |
| **B3** own minus LOO mean | Can be derived from `perf` and `poolq_loo` | **No** on locked HERO (used elsewhere / CCT) |
| **B4** roster pressure (sigmoid) | **`tier1_mechanism_vars`** weighted crowding experiments | **No** on locked HERO |

- **Groups of one:** LOO undefined when only one valid teammate; row drops at `dropna(poolq_loo)`. **verified** — denominator `(n_teammates - 1)` in `panel_build.py`.

**Advancement**

- **Event:** **`Y_draft = 1`** if athlete ever drafted (lookup), evaluated on **last college player-season row** when `panel-rows last-ps` + `y-draft-mode ever`. **verified** — provenance `y_draft_mode`: `ever`, `panel_rows`: `last-ps`.
- **Not advanced:** `Y_draft = 0` on that final-season row.
- **Unresolved:** players without draft match still have defined `Y_draft` (0/1 from rule); undrafted college players remain in denominator.

### A7. Run of record

| Item | Value | Tag |
|------|--------|-----|
| Script | `sports/scripts/pass_a_empirical_bundle.py` | **verified** |
| Config lock | 2009–2021, q16, min20, mg10, ppm, allt population, last-ps, ever-Y, winsor 0.01–0.99 on LOO | **verified** — `_provenance.json` |
| Figure PNG | `3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/HERO_q16_allt_min20_mg10_9_21_last_ps.png` | **verified** (file exists in repo) |
| Provenance | `…/HERO_q16_allt_min20_mg10_9_21_last_ps_provenance.json` | **verified** |
| Side binned CSV | `PASS_A_binned_draft_rate_poolq_loo_q16_allt_min20_mg10_9_21_last_ps.csv` | **verified** — provenance `output_files` |
| Panel build entry | `sports/530_sports_pipeline.ipynb` + `sports_pipeline.panel_build` / `panel_rebuild` for refreshed CSV | **verified** — gameplan |

**Why this run:** named in `PEER_INFLUENCE_AXES_MISMATCH.md`, flipbook Act II–III, `MBB_DATA_STORY_plot_highlights.md` “reigning HERO lock.”

### A8. Authoritative vs superseded

| Authoritative | Superseded / exploratory |
|-------------|-------------------------|
| `530_sports_pipeline.ipynb`, `sports_pipeline/*`, `pass_a_empirical_bundle.py` | Retired multi-notebook hop (`obsolete_documents/sports_gameplan_old/`) |
| `datasets/mbb/DO_NOT_ERASE/*` durable inputs | Disposable `datasets/mbb/` cache |
| `pass_a/HERO_q16_allt_min20_mg10_9_21_last_ps.*` | Untagged PNGs in `population_sandbox/hero/` with same basename stem (parallel campaign copies) — cite **`pass_a/`** unless Charles picks another |
| `sports/archive/535_sports_tier_1.ipynb` (EDA) | Root `sports/535_sports_tier_1.ipynb` if present as symlink/stub |

### A9. Known quirks

- **PPM vs BPM / OBPM:** canonical HERO does **not** use BPM; sensitivity plots exist under `basic_data_plots/` and hero sandboxes. **verified** — MBB data story.
- **Inverted-U visibility** depends on binning, band, and axis; monotone naïve ability plot coexists (`PASS_A_naive_ability_q16_…_last_ps.png`). **verified** — flipbook `scripts/build_flipbook_figure_deck.py`.
- **Draft register ends 2021** while box ingest may extend further — extending either requires re-match. **verified** — CSV `year` max 2021.
- **Peer axis label vs executive summary:** Ch.3 summary prose matches **B2 LOO**; ensure text does not say “own minus peer” for this figure. **verified** — aligns with `20261109_Ch3_executive_summary_DRAFT.md` basketball paragraph.

### A10. What can be said in print

- No basketball **IRB/subject** row applies to public stats. **recalled**
- Attribute ESPN / sportsdataverse and draft/SR sources in methods; do not republish full player-level tables in print without checking site terms. **recalled** — Charles / IRB not re-checked today.

### A11. Reproducibility

- **Code:** this repo (Dropbox workspace); **`pip install -e .`** at root for `sports_pipeline`. **verified**
- **HPC:** Rivanna copies may exist for Army, not required for MBB lock. **recalled**
- **Expensive to recreate:** `DO_NOT_ERASE/bpm_player_season_raw.csv`, SR scrape merges, hand **`college_aliases.csv`**. **verified** — gameplan
- **Re-build panel from raw:** possible in principle via `530` stages if ESPN extract + draft CSV present; full counts not re-run for this memo.

### A12. Figures (placeholders)

| Role | Path | Axis / notes |
|------|------|----------------|
| **Ch.3 HERO (canonical)** | `3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/HERO_q16_allt_min20_mg10_9_21_last_ps.png` | **B2** `poolq_loo` (16 Q bins) |
| Naïve own-ability | `…/pass_a/PASS_A_naive_ability_q16_allt_min20_mg10_9_21_last_ps.png` | Own `perf` ventiles |
| Side-by-side talent vs LOO | `…/pass_a/PASS_A_side_by_side_q16_allt_min20_mg10_9_21_last_ps.png` | Left ability / right LOO |
| MBB data story deck | `…/sports_sandbox/data_story/MBB_DATA_STORY_reigning_3x3.png` | Multiple panels (see `MBB_DATA_STORY_plot_highlights.md`) |
| Band-of-excellence / CCT | `…/basic_data_plots/CCT_draft_rate_ai_band_poolq_loo_min20_ppm_z2_3_dft.png` | LOO with **Â band** fixed (sensitivity, not Ch.3 sole figure) |

---

## Part B — Basketball / draft specifics

### B1. Draft list

- **Path:** `datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv`. **verified**
- **Coverage:** years **1989–2021**, **1921** data rows; **780** picks with `year` in **2009–2021**. **verified** (read CSV today)
- **Rounds:** columns include `overall_pick`; **both rounds assumed** for NBA 60-pick era — **recalled** (not verified column-by-column today)
- **Non-college draftees:** remain in draft file but **fail college box match** → excluded from college panel / lower match rate. **recalled**
- **Share in analysis:** **615** ever-drafted players on **22,795** last-ps rows (**2.7%**) — **verified** — provenance; not the same as 615/780 picks (college-linked subset).

### B2. Box scores

- **Divisions / seasons:** D-I MBB box via sportsdataverse ingest; **season window 2009–2021** for canonical HERO. **verified** — provenance
- **Non–D-I opponents:** season totals typically include all scheduled games in box aggregation — **recalled** — exact opponent filter flag not re-read in `panel_rebuild.py` today (**Open item**).

### B3. Draft matching

- See A4. **Match rate not recorded** in provenance JSON.

### B4. Sports-Reference

- **Canonical HERO:** **ESPN PPM only** for `perf` and LOO. **verified** — provenance
- **SR adds:** BPM family for **sensitivity** and tier-1 exploration (`538`, archived `535`), not the locked Pass A figure. **verified** — gameplan Stage 3

### B5. Performance measure

- **Why PPM:** Alex / Ch.3 executive summary example. **recalled** — `20261109_Ch3_executive_summary_DRAFT.md`
- **Alternatives in code:** `PERF_METRIC` switches (`ppm`, `bpm`, `obpm`, `dbpm`, minutes, etc.) — **verified** — `panel_build.py`, `530` config.

### B6. Minutes and games thresholds

- **min20:** `min_minutes >= 20` on player-season row. **verified** — `_provenance.json`, `filter_panel`
- **mg10:** `min_team_season_games = 10` — drop team-season if **distinct `game_id` count ≤ 10**. **verified** — `panel_rebuild.py` docstring / report
- **Order:** LOO recomputed on panel **before** `filter_panel` minutes filter when pipeline order follows `pass_a_empirical_bundle` / y_draft docs; minutes filter **after** LOO. **verified** — `y_draft_mode.py` lines 23–25

### B7. Final season only

- **`last-ps`:** `restrict_to_last_season_rows` keeps `max(season)` per athlete. **verified** — `y_draft_mode.py`
- **Ever-draft:** `Y_draft` from lookup flags whether athlete was **ever** drafted; attached to that final row. **verified** — provenance

### B8. Group / transfers

- **Grain:** player-season-**team**; transfer → **two rows** in different team-seasons; LOO within each. **verified** — gameplan spine grain
- **Two teams same season:** **recalled** — rare; not re-documented in Ch.3 memo today (**Open**).

### B9. Limited places

- State **60 NBA picks/year** league-wide; college panel analyzes **college players** with **615** ever-drafted over window, not “60 × years”. **verified** counts from provenance vs draft CSV totals.

### B10. Who enters late

- **One-and-done / early exit:** appear as **`last-ps`** with single season row. **recalled**
- **Redshirt:** invisible if not in box minutes threshold. **recalled**
- **Draft after final season:** `ever` Y captures draft without requiring draft in same calendar year as final box row — **recalled** — exact year alignment rule in lookup not re-read today.

### B11. What this system cannot give us

- Rich performance (single PPM scalar).
- Full draft universe (international / non-college paths).
- Clean “closed league” rosters (transfers).
- Causal peer effects or model-based selection (Ch.4+).
- Strong inverted-U **by default** on full pond; shape is estimand- and band-dependent. **verified** — MBB empirical replay + COMPASS campaign notes.

---

## Closing boxes

### Open items (Charles / Alex)

- Official **draft match rate** and human-audit counts for methods.
- Whether **non–D-I games** enter season PPM totals (code flag).
- Wording for **limited places** vs international picks.
- Whether Ch.3 shows **naïve ability** figure alongside HERO (flipbook has both).

### Conflicts

- Older docs reference `sports/535_sports_tier_1.ipynb` at repo root; **archive path** is authoritative (`tier_1_roadmap.md` updated 9 Nov).
- Duplicate HERO PNG stems under `population_sandbox/hero/` vs `pass_a/` — cite **pass_a** provenance JSON.

### For other chapters

- **ASSIGN / homophily / ρ** on MBB: parked (`MBB_empirical_roster_select_replay.md`).
- **MLE λ, γ, t** and sim HERO: `sports_sandbox/reigning_hero/`, Ch.4.
- **Band of Excellence / CCT**: env curve near cutoff — not sole Ch.3 headline without Charles pick.

---

*End SCOUT Ch.3 draft. FOUNDY may lift prose into manuscript §; Charles approves before external send.*


## Completion and verification

The dissertation copy was edited through Microsoft Word under the existing author profile, with Track Changes retained. Its internal date is 21 November 2026. Both saved figures were embedded beside their captions; native equations remain editable. The paper copy and backup retain the complete earlier Word document. No pipeline, plot image, Army document, or historical Markdown draft was changed.

The companion bin-count CSVs were checked: both plots total 22,795 players and 615 draft matches. The own-performance sequence is nondecreasing, with 16.01% in its highest group. The B2 plot has 763 players in its lowest group, 988 in the next-to-highest, and 682 in the highest; their draft shares are 1.31%, 4.05%, and 2.93%. These are descriptions of saved results, not new estimates or tests.

Native Word PDF export was reviewed for prose, figure placement, equations, empty-table artifacts, and remaining internal audit markers. Detailed audit footnotes were removed from the dissertation reading text only after archival preservation.
