# NVECTOR — using the 2009–2025 draft extension for exploratory queries

**Date:** 10 December 2026  
**From:** SCOUT  
**To:** NVECTOR  
**Status:** Ready for exploration. Frozen 2009–2021 Chapter 3 files are **not** the default for this work.

**One-sentence line:** New last-ps scores and `Y_draft` through June 2025 live in a parallel `_9_25` epoch; the live lookup and the 22,795-player membership stay frozen.

Matcher audit (how 181 ESPN ids were linked): [`20261210_Ch3_SCOUT_draft_link_2022_2025.md`](20261210_Ch3_SCOUT_draft_link_2022_2025.md).

---

## Do not overwrite

| Leave byte-identical | Why |
|----------------------|-----|
| `datasets/mbb/athlete_id_draft_lookup.csv` | Frozen 789 ids, draft years 2005–2021 |
| `datasets/mbb/DO_NOT_ERASE/nbaplayersdraft.csv` | Register through 2021 |
| `3-Master_Plan/VECTOR_work/new_VECTOR_work/jazz_night/04_canonical_naive/canonical_player_membership.csv.gz` | 22,795 / 615 |
| `3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/HERO_*_9_21_*` | Locked Pass A |
| Manuscript Chapter 3 figures | Not this epoch |

Write new files under `pass_a/epoch_9_25/`, `notes/outputs/`, or `datasets/mbb/draft_extension_2022_2025/`. Put `_9_25` in every new slug.

---

## Two products — pick one per query

Do not mix them in the same table or plot.

### Product A — same 22,795 people, later Y only

Use when the question is: *among the locked cohort, how many 2022–2025 draftees did we miss?*

- People, `perf`, `poolq_loo`, bins: frozen membership (22,795 / **615**).
- Alternate label: 615 plus the 73 ids in `datasets/mbb/draft_extension_2022_2025/cohort_2009_2021_new_positives_through_2025_slim.csv` → **688**.
- Do **not** rebuild PPM or peers.

### Product B — new last-ps epoch 2009–2025 (default for new exploration)

Use when the question needs college seasons 2022–2025 or draft labels through June 2025 on the **new** cross-section.

| | Value |
|--|--|
| Membership | `3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/epoch_9_25/PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz` (copy also in `datasets/mbb/draft_extension_2022_2025/`) |
| n | **28,355** last-ps rows (min20, mg10, all colleges) |
| `Y_draft=1` | **795** (lookup through 2025) |
| `draft_followup_censored=1` | **6,056** (`season` ≥ 2024 and `Y_draft=0`) |
| Lookup (side file) | `datasets/mbb/draft_extension_2022_2025/athlete_id_draft_lookup_proposed_through_2025.csv` (970 ids, 2005–2025) |
| Box | `datasets/mbb/mbb_df_player_box.csv` (seasons 2003–2025; analysis window 2009–2025) |

Membership columns: `athlete_id`, `season` (last-ps in window), `team_id`, `athlete_display_name`, `team_short_display_name`, `minutes`, `points`, `ppm`, `perf` (within-season PPM z), `poolq_loo`, `Y_draft`, `draft_followup_censored`.

`perf` and `poolq_loo` were rebuilt on 2009–2025. They are **not** comparable row-for-row to the frozen 22,795 file (different last-ps, different within-season z populations).

---

## Right-censoring (must appear in every Product B readout)

`Y_draft` means **recorded NBA selection through the 2025 draft**, not lifetime nonselection.

| Last-ps season | n | `Y=1` | Censored `Y=0` |
|----------------|---|-------|----------------|
| 2009–2023 | — | — | 0 (treated as observed through 2025) |
| 2024 | 1,638 | 43 | 1,595 |
| 2025 | 4,507 | 46 | 4,461 |

Last-ps **2021 is thin (1,056)** because players who continued after 2021 now have a later last-ps. Last-ps **2025 piles up** at the ESPN box endpoint.

When a query is about “undrafted,” either:

1. drop `draft_followup_censored==1`, or
2. report three groups: drafted / observed nonselection / still eligible.

Do not treat the small Pass A LPM concavity (`β₂ ≈ −0.0012` on this epoch) as replacing the 2009–2021 POST-QC hero.

---

## Load the new membership (pandas)

```python
from pathlib import Path
import pandas as pd

REPO = Path(".")  # repo root
mem = pd.read_csv(
    REPO / "3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/epoch_9_25"
        / "PASS_A_membership_q16_allt_min20_mg10_9_25_last_ps.csv.gz"
)
assert len(mem) == 28355
assert int(mem["Y_draft"].sum()) == 795

# observed-through-2025 subsample (drops still-eligible 2024–25 zeros)
observed = mem.loc[mem["draft_followup_censored"].eq(0)].copy()
```

Censoring table: `PASS_A_censoring_by_last_season_q16_allt_min20_mg10_9_25_last_ps.csv` in the same folder.

---

## Re-run Pass A / campaign scripts on Product B

From **repo root**. Default lookup is still the frozen 2021 file — you must pass the flag (or env) **every** process.

```bash
python sports/scripts/pass_a_empirical_bundle.py \
  --season-min 2009 --season-max 2025 \
  --panel-rows last-ps \
  --min-team-season-games 10 --min-minutes 20 \
  --draft-lookup through-2025 \
  --write-membership \
  --output-root 3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/epoch_9_25
```

| Flag / env | Effect |
|------------|--------|
| `--season-min 2009 --season-max 2025` | College window |
| `--panel-rows last-ps` | One row per athlete at max season in window |
| `--draft-lookup through-2025` | Sets `MBB_DRAFT_LOOKUP`; `paths.draft_lookup_csv()` → 970-row side file |
| `--output-root …/epoch_9_25` | Keeps `_9_21` Pass A untouched |
| `MBB_DRAFT_LOOKUP=through-2025` | Same lookup override without the CLI flag |

Works on scripts that call `activate_from_args` **and** then `paths.draft_lookup_csv()` (Pass A, F-HERO overlay, many PD20–22 campaign scripts). Always add `--season-min 2009 --season-max 2025 --draft-lookup through-2025` and a **new** output path.

Do not export over `datasets/mbb/player_season_panel_530.csv`.

---

## Scripts that will silently use 2009–2021 unless you edit them

These **hard-code** `season_max=2021` and/or `datasets/mbb/athlete_id_draft_lookup.csv`. Running them as-is is **not** Product B.

- `sports/scripts/ch3_ppm_by_position_comparison.py`
- `sports/scripts/ch3_position_distribution_matrix.py`
- `sports/scripts/ch3_game_stats_by_position_comparison.py`
- `sports/scripts/ch3_manuscript_figures_x1_x2.py`
- `sports/scripts/game_ppm_vs_game_loo_scatter_probe.py`
- several `pass_a_*_probe.py` and `reigning_hero_*.py` with `SEASON_MAX = 2021`

For those, either:

1. load the epoch membership gzip and compute in a notebook / one-off, or
2. temporarily point `LOOKUP_REL` / `SEASON_MAX` / `CANONICAL_MEMBERSHIP_REL` at the `_9_25` files and write to a **new** `notes/outputs/…_9_25/` folder — do not reuse the 20261209 Ch.3 output stems.

Env `MBB_DRAFT_LOOKUP=through-2025` does **nothing** if the script never calls `paths.draft_lookup_csv()`.

---

## Suggested first exploratory cuts

1. **Draft rate by last-ps year** on the membership file (use the saved censoring CSV). Check that 2025 rate is not read as “almost nobody is drafted.”
2. **Observed-only HERO** — same Pass A spec on `draft_followup_censored==0` (~22,299 rows, 795 draftees). New output tag, e.g. `--output-tag observed_y`.
3. **Product A vs Product B draftee counts** — 615 / 688 / 795 are three different denominators; name which one in the figure title.
4. **Position / PPM probes** — join box games to epoch `athlete_id`s; do not use `canonical_player_membership.csv.gz`.

---

## Reproduce / provenance

- Epoch README: [`3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/epoch_9_25/README.md`](../../../3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/epoch_9_25/README.md)
- Pass A provenance JSON in that folder (`draft_lookup_path`, `n_draft_followup_censored`)
- Frozen SHA-256 pre/post: `FROZEN_SHA256_pre_run.json` (match confirmed)

If a query would change `Y` semantics or the 2009–2021 lock, stop and ask Charles. Exploratory plots are fine; canonical replacements are not.
