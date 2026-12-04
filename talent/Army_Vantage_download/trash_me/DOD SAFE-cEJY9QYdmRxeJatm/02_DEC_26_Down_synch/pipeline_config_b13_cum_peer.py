"""
pipeline_config_b13_cum_peer.py
--------------------------------
B13 plot campaign + **cumulative peer** columns (eval-weighted path B1–B3).

In 520 Cell 0::

    pip_config_file = 'pipeline_config_b13_cum_peer'

Requires re-run **CELL 5** (pool means + cumulative peer) then **7→10.5→11**
if feathers predate cumulative columns. Partial rerun::

    CELL5_POOL_MEANS = True
    CELL6 through CELL10 = False
    CELL10_5 = True
    CELL11 = True
"""

from pipeline_config_b13_plots import *  # noqa: F403, F401

# Campaign-only overrides (CELL* flags: edit pipeline_config.py + reload chain)
CELL5_POOL_MEANS = True
CUMULATIVE_PEER_CONFIG["enabled"] = True

# Cell 10.5 z_ for cumulative HERO axes (in addition to snapshot B1–B3)
_cum_std = [
    CUM_POOL_MEAN_FWD_SNR_COL,
    CUM_POOL_LOO_FWD_SNR_COL,
    CUM_POOL_MINUS_LOO_FWD_SNR_COL,
    CUM_POOL_MINUS_INST_FWD_SNR_COL,
]
RUN_PROFILE["extra_standardize_cols"] = list(
    dict.fromkeys(
        list(RUN_PROFILE.get("extra_standardize_cols", [])) + _cum_std
    )
)
globals().update(expand_run_profile(RUN_SCALE, RUN_PROFILE))

# Cell 11: cumulative-peer B1–B3 (path z_; B3b = minus-loo). Replaces div_name TB/pool-mean CR set.
PLOT_CONFIG["plots"] = [
    {
        **RUN_CR_PLOT_DEFAULTS,
        "variable": Z_CUM_POOL_MEAN_FWD_SNR_COL,
        "name": "cum_b1_cr_" + Z_CUM_POOL_MEAN_FWD_SNR_COL,
    },
    {
        **RUN_CR_PLOT_DEFAULTS,
        "variable": Z_CUM_POOL_LOO_FWD_SNR_COL,
        "name": "cum_b2_cr_" + Z_CUM_POOL_LOO_FWD_SNR_COL,
    },
    {
        **RUN_CR_PLOT_DEFAULTS,
        "variable": Z_CUM_POOL_MINUS_LOO_FWD_SNR_COL,
        "name": "cum_b3_cr_" + Z_CUM_POOL_MINUS_LOO_FWD_SNR_COL,
    },
]

HERO_TAG = "b13_cum_peer"