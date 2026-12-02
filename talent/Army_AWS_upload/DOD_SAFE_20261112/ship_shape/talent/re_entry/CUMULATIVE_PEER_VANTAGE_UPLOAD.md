**File:** `talent/re_entry/CUMULATIVE_PEER_VANTAGE_UPLOAD.md`

# Cumulative peer v1 — PDE upload (17 Nov 2026)

**Tonight on Vantage (minimal):** reload config → re-run **Cell 5** → **10.5** → **11** → spot-check feathers.

## Cell 0

```python
pip_config_file = 'pipeline_config_b13_cum_peer'
```

Or keep `pipeline_config_b13_plots` and set `CUMULATIVE_PEER_CONFIG['enabled'] = True` after reload.

## Feather chain (if 04a exists)

| Cell | Output | Notes |
|------|--------|--------|
| **5** | `df_pipeline_05_pool_means` | Adds `cum_pool_*` + `cum_peer_n_eval_wt` |
| **6** | ranks/z on snapshots (unchanged) | |
| **7–10** | as needed | Skip if feathers current |
| **10.5** | `df_pipeline_10_5_cox_zscored` | `z_cum_pool_mean_snr_fwd`, `z_cum_pool_loo_snr_fwd`, `z_cum_pool_minus_loo_snr_fwd`, … |
| **11** | Cox + filtered export | `include_z_cols=True` in b13 profiles |

## Copy to PDE workspace root (flat `ship_shape/`)

| File | Action |
|------|--------|
| `army_cumulative_peer.py` | **NEW** |
| `pipeline_config.py` | updated constants |
| `pipeline_config_b13_cum_peer.py` | **NEW** |
| `520_pipeline_cox_working.ipynb` | Cell 5 hook (after pool means) |
| `pipeline_config_b13_plots.py` | unchanged unless you use cum profile only |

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

## Definition

`5-Manuscript/03_Data_and_Empirics/notes/20261117_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md`