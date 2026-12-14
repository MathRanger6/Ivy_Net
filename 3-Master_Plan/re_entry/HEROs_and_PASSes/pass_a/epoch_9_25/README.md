# Epoch B — 2009–2025 last-ps (parallel; not a replacement)

**NVECTOR how-to:** [`5-Manuscript/03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md`](../../../../../5-Manuscript/03_Data_and_Empirics/notes/20261210_Ch3_NVECTOR_epoch_9_25_exploratory.md)

**Does not overwrite** frozen `athlete_id_draft_lookup.csv` (789, through 2021),
`nbaplayersdraft.csv`, the 22,795-player 2009–2021 membership, or
`pass_a/HERO_*_9_21_last_ps.*`.

## Reproduce

From repo root:

```bash
python sports/scripts/pass_a_empirical_bundle.py \
  --season-min 2009 --season-max 2025 \
  --panel-rows last-ps \
  --min-team-season-games 10 --min-minutes 20 \
  --draft-lookup through-2025 \
  --write-membership \
  --side-by-side --naive-panel \
  --output-root 3-Master_Plan/re_entry/HEROs_and_PASSes/pass_a/epoch_9_25
```

`--draft-lookup through-2025` (or `MBB_DRAFT_LOOKUP=through-2025`) points
`paths.draft_lookup_csv()` at the proposed 970-row side file. Default remains the
frozen 2021 lookup.

Same flags work on any campaign script that calls `activate_from_args` and then
`paths.draft_lookup_csv()`. Scripts that hard-code
`datasets/mbb/athlete_id_draft_lookup.csv` still need that path changed.

## This run (10 Dec 2026)

| | 2009–2021 frozen | 2009–2025 epoch B |
|--|--|--|
| Last-ps athletes (min20, mg10, ALLT) | 22,795 | **28,355** |
| Recorded `Y_draft=1` through register end | 615 (through 2021) | **795** (through 2025) |
| Right-censored (`last season ≥ 2024` and `Y=0`) | n/a (window ended with register) | **6,056** |

Lookup used: `datasets/mbb/draft_extension_2022_2025/athlete_id_draft_lookup_proposed_through_2025.csv` (970 ids, 2005–2025).

A `Y=0` on last-ps 2024 or 2025 is **not** “never drafted.” Last-ps 2025 piles up (4,507 people) because that is the box endpoint.

Last-ps **2021** is thin here (1,056) compared with ~1,500 in other years: people whose college career continued after 2021 now have a later last-ps. That is the new epoch, not a hole in 2021 box coverage.

## Outputs

- `HERO_q16_allt_min20_mg10_9_25_last_ps.png`
- `PASS_A_naive_ability_q16_allt_min20_mg10_9_25_last_ps.png`
- `PASS_A_side_by_side_q16_allt_min20_mg10_9_25_last_ps.png`
- membership / censoring / provenance (copies also under `datasets/mbb/draft_extension_2022_2025/`)
