"""
pipeline_config_b13_plots.py
-----------------------------
B1–B3 **plot campaign** profile: same Cox / div_name run as ``pipeline_config_div_name``,
plus settings so **Cell 11** exports every HERO z-column (not only model TV cols).

**In 520 Cell 0:**

    pip_config_file = 'pipeline_config_b13_plots'

**After a good feather chain (05→10.5), plot-only rerun:**

| Goal | Cells to run |
|------|----------------|
| Refresh CR plots + widen ``11`` for HERO | **0** (reload) → **11** with ``del df_cox`` first |
| Re-z + interactions | **0** → **10.5** → **11** |
| Full HERO histogram grid (outside notebook) | ``bash talent/re_entry/run_army_b13_plot_campaign.sh`` |

**Partial flags (uncomment only when feathers through 10.5 already exist):**

    # CELL1 = CELL2 = CELL3 = CELL4 = False
    # CELL5_POOL_MEANS = CELL6_POOL_RANKS = False
    # CELL7 = CELL8 = CELL9 = CELL10 = CELL10_5S = False
    # CELL10_5 = False   # skip if df_pipeline_10_5_cox_zscored is current
    # CELL11 = True
    # CELL12 = CELL12_1 = ... = CELL12_8 = False
"""

from pipeline_config_div_name import *  # noqa: F403, F401

# Cell 11: export all STANDARDIZE_CONFIG z_ columns (B1/B2/B3 + model), not just model_time_varying_cols
PLOT_CONFIG["include_z_cols"] = True

# Tag for HERO filenames when using the campaign shell script
HERO_TAG = "b13_run1"