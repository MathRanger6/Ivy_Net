"""
Eval-weighted cumulative peer influence (B1–B3) on captain-path snapshots.

Definition: 5-Manuscript/03_Data_and_Empirics/notes/20261117_Ch3_CODA_Army_cumulative_peer_B123_DEFINITION_DRAFT.md
Default: B3b (cum own TB ratio minus cum LOO peer mean); B3a inst. mean optional.
"""

from __future__ import annotations

from typing import Any, Literal

import numpy as np
import pandas as pd

B3Mode = Literal["b3b", "b3a", "both"]

OUT_COLS = (
    "cum_pool_mean_snr_fwd",
    "cum_pool_loo_snr_fwd",
    "cum_pool_minus_loo_snr_fwd",
    "cum_pool_minus_inst_snr_fwd",
    "cum_peer_n_eval_wt",
)


def _row_delta_weight(
    cum_eval: float,
    prev_cum: float | None,
    *,
    first_row_weight: str,
) -> float:
    if not np.isfinite(cum_eval):
        return 0.0
    ce = float(cum_eval)
    if prev_cum is None or not np.isfinite(prev_cum):
        if first_row_weight == "full_cum_eval":
            return max(ce, 0.0)
        return max(ce, 0.0)
    dw = ce - float(prev_cum)
    return max(dw, 0.0)


def _accumulate_officer_path(
    g: pd.DataFrame,
    *,
    cum_eval_col: str,
    col_mean: str,
    col_loo: str,
    col_minus_inst: str,
    col_own: str,
    b3_mode: B3Mode,
    first_row_weight: str,
) -> pd.DataFrame:
    g = g.sort_values("_sort_dt", kind="mergesort")
    n = len(g)
    out = {c: np.full(n, np.nan, dtype=float) for c in OUT_COLS}

    prev_cum: float | None = None
    w_sum = 0.0
    sum_mean = 0.0
    sum_loo = 0.0
    sum_minus = 0.0

    cum_evals = g[cum_eval_col].to_numpy(dtype=float, copy=False)
    mean_v = g[col_mean].to_numpy(dtype=float, copy=False)
    loo_v = g[col_loo].to_numpy(dtype=float, copy=False)
    minus_inst_v = g[col_minus_inst].to_numpy(dtype=float, copy=False)
    own_v = g[col_own].to_numpy(dtype=float, copy=False)

    for i in range(n):
        w = _row_delta_weight(cum_evals[i], prev_cum, first_row_weight=first_row_weight)
        if np.isfinite(cum_evals[i]):
            prev_cum = float(cum_evals[i])

        eligible = np.isfinite(loo_v[i]) and w > 0
        if eligible:
            w_sum += w
            if np.isfinite(mean_v[i]):
                sum_mean += w * float(mean_v[i])
            if np.isfinite(loo_v[i]):
                sum_loo += w * float(loo_v[i])
            if np.isfinite(minus_inst_v[i]):
                sum_minus += w * float(minus_inst_v[i])

        if w_sum > 0:
            out["cum_pool_mean_snr_fwd"][i] = sum_mean / w_sum
            out["cum_pool_loo_snr_fwd"][i] = sum_loo / w_sum
            out["cum_peer_n_eval_wt"][i] = w_sum
            if b3_mode in ("b3a", "both"):
                out["cum_pool_minus_inst_snr_fwd"][i] = sum_minus / w_sum
            if b3_mode in ("b3b", "both"):
                if np.isfinite(own_v[i]) and np.isfinite(out["cum_pool_loo_snr_fwd"][i]):
                    out["cum_pool_minus_loo_snr_fwd"][i] = float(own_v[i]) - out["cum_pool_loo_snr_fwd"][i]

    idx = g.index.to_numpy()
    return pd.DataFrame(out, index=idx)


def add_cumulative_peer_metrics(
    df_in: pd.DataFrame,
    *,
    pid_col: str = "pid_pde",
    date_col: str = "snpsht_dt",
    cum_eval_col: str = "cum_evals_fwd_snr",
    col_mean: str = "pool_mean_snr_fwd",
    col_loo: str = "pool_loo_snr_fwd",
    col_minus_inst: str = "pool_minus_loo_snr_fwd",
    col_own: str = "tb_ratio_fwd_snr",
    b3_mode: B3Mode = "both",
    first_row_weight: str = "full_cum_eval",
) -> pd.DataFrame:
    """Attach running eval-weighted cumulative peer columns (forward SNR only, v1)."""
    df = df_in.copy()
    missing = [
        c
        for c in (pid_col, date_col, cum_eval_col, col_mean, col_loo, col_minus_inst, col_own)
        if c not in df.columns
    ]
    if missing:
        raise KeyError(f"add_cumulative_peer_metrics missing columns: {missing}")

    for c in OUT_COLS:
        if c not in df.columns:
            df[c] = np.nan

    df["_sort_dt"] = pd.to_datetime(df[date_col], errors="coerce")
    parts: list[pd.DataFrame] = []
    for _, g in df.groupby(pid_col, sort=False):
        parts.append(
            _accumulate_officer_path(
                g,
                cum_eval_col=cum_eval_col,
                col_mean=col_mean,
                col_loo=col_loo,
                col_minus_inst=col_minus_inst,
                col_own=col_own,
                b3_mode=b3_mode,
                first_row_weight=first_row_weight,
            )
        )
    acc = pd.concat(parts, axis=0)
    df.loc[acc.index, list(OUT_COLS)] = acc[list(OUT_COLS)].to_numpy()
    df.drop(columns=["_sort_dt"], inplace=True, errors="ignore")
    return df


def _syn001_self_test() -> None:
    """Worked example from CODA definition draft (tolerance 1e-5)."""
    rows = [
        dict(
            snpsht_dt="2020-03-31",
            cum_evals_fwd_snr=2,
            pool_loo_snr_fwd=0.40,
            pool_mean_snr_fwd=0.42,
            tb_ratio_fwd_snr=0.50,
            pool_minus_loo_snr_fwd=0.10,
        ),
        dict(
            snpsht_dt="2020-06-30",
            cum_evals_fwd_snr=5,
            pool_loo_snr_fwd=0.55,
            pool_mean_snr_fwd=0.52,
            tb_ratio_fwd_snr=0.60,
            pool_minus_loo_snr_fwd=0.05,
        ),
        dict(
            snpsht_dt="2020-09-30",
            cum_evals_fwd_snr=8,
            pool_loo_snr_fwd=0.30,
            pool_mean_snr_fwd=0.32,
            tb_ratio_fwd_snr=0.625,
            pool_minus_loo_snr_fwd=0.325,
        ),
    ]
    df = pd.DataFrame(rows)
    df["pid_pde"] = "SYN001"
    out = add_cumulative_peer_metrics(df, b3_mode="both")
    last = out.iloc[-1]
    assert abs(last["cum_pool_loo_snr_fwd"] - 0.41875) < 1e-5
    assert abs(last["cum_pool_mean_snr_fwd"] - 0.42) < 1e-5
    assert abs(last["cum_pool_minus_loo_snr_fwd"] - 0.20625) < 1e-5
    assert abs(last["cum_pool_minus_inst_snr_fwd"] - 0.165625) < 1e-5
    assert abs(last["cum_peer_n_eval_wt"] - 8.0) < 1e-5


if __name__ == "__main__":
    _syn001_self_test()
    print("SYN001 cumulative peer self-test OK")