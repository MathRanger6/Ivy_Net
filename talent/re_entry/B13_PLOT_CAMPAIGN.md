# B1–B3 plot campaign (520 + re_entry)

One config name wires **Cell 11** (competing risks + full z export) and **shell HERO grid** (histogram campaign).

## 1. Config (`pipeline_config_b13_plots.py`)

In **520 Cell 0**:

```python
pip_config_file = 'pipeline_config_b13_plots'
```

Same as `pipeline_config_div_name` for Cox / pool z-score list, plus:

- `PLOT_CONFIG['include_z_cols'] = True` → `df_pipeline_11_cox_analysis` includes **all** `z_pool_*` HERO columns (not only `z_pool_minus_loo_*` in the model formula).

Upload **`pipeline_config_b13_plots.py`** next to `pipeline_config_div_name.py` on Vantage.

## 2. What runs where

| Output | Where |
|--------|--------|
| Competing-risks CIF (div_name, TB, pool, interaction) | **520 Cell 11** → `./cox/cox_plots/` |
| B1/B2/B3 HERO histogram grid (8/12/16 × EW/Q × fwd/bwd × full/boe) | **`run_army_b13_plot_campaign.sh`** → `talent/re_entry/output/hero/` |
| BDP panels + Act II + 3×3 mosaic | Same shell script (optional `--hero-only`) |

Cell 11 does **not** run the HERO grid; the shell script does.

## 3. Feathers (run of record)

| Stage | Feather |
|-------|---------|
| Pool columns | `df_pipeline_05_pool_means` |
| Z + interactions | `df_pipeline_10_5_cox_zscored` |
| CR + HERO default input (after b13 + Cell 11) | `df_pipeline_11_cox_analysis` |

**Trap:** With `include_z_cols=False`, `11` lacks `z_pool_mean_*` / `z_pool_loo_*` — use `--input` on `10_5` or re-run Cell **11** under **b13** config.

**Trap:** `del df_base` before Cell **7** loads stale `06` when `CELL6=False` — prime `df_base` from `05` or skip that delete.

## 4. Execution recipes

### A. Full rebuild (new pool math)

1. `pipeline_config.py`: `CELL5_POOL_MEANS = True`
2. Cell 0 → **5 → 6 (bypass) → 7 → 8 → 9 → 10 → 10.5 → 11**
3. Shell: `bash talent/re_entry/run_army_b13_plot_campaign.sh --quick` then full grid

### B. Plot-only (frozen 05→10.5)

1. Cell 0 → `pip_config_file = 'pipeline_config_b13_plots'`
2. `del df_cox` → Cell **11** only
3. `bash talent/re_entry/run_army_b13_plot_campaign.sh`

### C. HERO only tonight

```bash
bash talent/re_entry/run_army_b13_plot_campaign.sh --hero-only --input big_dfs/df_pipeline_10_5_cox_zscored.feather
```

Full grid (72 jobs with defaults): omit `--quick`.

Dry-run: `python talent/re_entry/army_hero_grid_runner.py --dry-run --tag b13_run1`

## 5. Audit before a long grid

```python
need = ["z_pool_mean_snr_fwd", "z_pool_loo_snr_fwd", "z_pool_minus_loo_snr_fwd"]
df = load_feather("df_pipeline_11_cox_analysis")
print([c for c in need if c not in df.columns] or "11 OK for HERO z")
```

If not OK, re-run Cell **11** with b13 config or pass `--input` `10_5`.