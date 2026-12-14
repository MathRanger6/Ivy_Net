**File:** `talent/re_entry/CUMULATIVE_PEER_VANTAGE_UPLOAD.md`

# Cumulative peer v1 — PDE upload (17 Nov 2026)

**Zip (18 Nov — use this):** `talent/Army_AWS_upload/VANTAGE_CUM_PEER_20261118.zip` + `talent/Army_AWS_upload/VANTAGE_IMPORT_20261118.md`.  
**Older:** `VANTAGE_CUM_PEER_RELOAD_20261117.zip` (subset; superseded).

**Tonight on Vantage (minimal):** reload config → re-run **Cell 5** → **10.5** → **11** → spot-check feathers.

## Cell 0

```python
pip_config_file = 'pipeline_config_b13_cum_peer'
```

**CELL booleans:** edit `pipeline_config.py` (section 1), save, then `reload_pipeline_config()` or re-run Cell 0.  
Profiles (`b13_cum_peer`) only override campaign keys; reload walks the full import chain (`pipeline_config` → `div_name` → `b13_plots` → profile) via `reload_pipeline_config_profile()`.

Or keep `pipeline_config_b13_plots` and set `CUMULATIVE_PEER_CONFIG['enabled'] = True` after reload.

## Feather chain (if 04a exists)

| Cell | Output | Notes |
|------|--------|--------|
| **5** | `df_pipeline_05_pool_means` | Adds `cum_pool_*` + `cum_peer_n_eval_wt` |
| **6** | ranks/z on snapshots (unchanged) | |
| **7–10** | as needed | Skip if feathers current |
| **10.5** | `df_pipeline_10_5_cox_zscored` | `z_cum_pool_mean_snr_fwd`, `z_cum_pool_loo_snr_fwd`, `z_cum_pool_minus_loo_snr_fwd`, … |
| **11** | Cox + filtered export | `include_z_cols=True` in b13 profiles |

## Copy to Vantage (from canonical `talent/talent_pipeline/` only)

Charles mirror-codes from repo; no separate upload tree. Basenames match flat VDI workspace root.

| File | Notes |
|------|--------|
| `army_cumulative_peer.py` | new module |
| `pipeline_config.py` | cumulative constants |
| `pipeline_config_b13_cum_peer.py` | campaign profile |
| `520_pipeline_cox_working.ipynb` | Cell 5 cum hook; Cell 0 `IPython.display` import |
| `pipeline_config_b13_plots.py` | as needed |

Optional later (not required for columns tonight): `talent/re_entry/army_hero_axes.py` cumulative axis keys.

## Sanity check (notebook)

After Cell 5:

```python
df = load_feather('df_pipeline_05_pool_means')
assert 'cum_pool_loo_snr_fwd' in df.columns
df[df['pid_pde'].notna()].groupby('pid_pde')['cum_peer_n_eval_wt'].last().describe()
```

## Self-test (local or Vantage)

```bash
python army_cumulative_peer.py
# → SYN001 cumulative peer self-test OK
```

HERO runners default to ``/home/user/data/active_pipeline/df_pipeline_11_cox_analysis.feather`` via ``army_gallery_paths.py``.

## Definition

`5-Manuscript/03_Data_and_Empirics/notes/20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md`