"""
Inst vs cumulative peer — quick sanity check (HERO grain = last row per officer).

Run from 520 workspace root:
    python cum_peer_sanity_check.py

Mirror this file on Vantage next to army_cumulative_peer.py (no notebook paste).
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from functionsG import load_feather
from army_cumulative_peer import add_cumulative_peer_metrics

PAIRS = (
    ("pool_loo_snr_fwd", "cum_pool_loo_snr_fwd"),
    ("pool_mean_snr_fwd", "cum_pool_mean_snr_fwd"),
    ("pool_minus_loo_snr_fwd", "cum_pool_minus_loo_snr_fwd"),
)
ZPAIRS = (
    ("z_pool_loo_snr_fwd", "z_cum_pool_loo_snr_fwd"),
    ("z_pool_mean_snr_fwd", "z_cum_pool_mean_snr_fwd"),
    ("z_pool_minus_loo_snr_fwd", "z_cum_pool_minus_loo_snr_fwd"),
)


def _last_per_officer(df: pd.DataFrame) -> pd.DataFrame:
    d = df.copy()
    d["snpsht_dt"] = pd.to_datetime(d["snpsht_dt"], errors="coerce")
    return d.sort_values(["pid_pde", "snpsht_dt"]).groupby("pid_pde", as_index=False).tail(1)


def _report(last: pd.DataFrame, a: str, b: str) -> None:
    x = pd.to_numeric(last[a], errors="coerce")
    y = pd.to_numeric(last[b], errors="coerce")
    m = x.notna() & y.notna()
    n = int(m.sum())
    if n == 0:
        print(f"  {a} vs {b}: no overlap")
        return
    eq = np.isclose(x[m], y[m], rtol=0, atol=1e-9)
    mad = (x[m] - y[m]).abs()
    print(
        f"  {a} vs {b}: n={n} "
        f"identical%={100*eq.mean():.1f} "
        f"mean|diff|={mad.mean():.4f} "
        f"corr={x[m].corr(y[m]):.4f} "
        f"pct|diff|>0.02={100*(mad>0.02).mean():.1f}"
    )


def main() -> None:
    print("=== df_pipeline_05_pool_means (raw) ===")
    df = load_feather("df_pipeline_05_pool_means")
    last = _last_per_officer(df)

    print("-- last-row inst vs cum --")
    for a, b in PAIRS:
        _report(last, a, b)

    loo_ok = df.groupby("pid_pde")["pool_loo_snr_fwd"].apply(
        lambda s: pd.to_numeric(s, errors="coerce").notna().sum()
    )
    print(f"-- officers with 1 eligible LOO row: {int((loo_ok == 1).sum())} / {len(loo_ok)}")
    wt = pd.to_numeric(last["cum_peer_n_eval_wt"], errors="coerce")
    print(f"-- cum_peer_n_eval_wt last-row median: {wt.median():.2f}")

    multi = loo_ok[loo_ok >= 3].index[:500]
    diffs = []
    for pid in multi:
        g = df[df["pid_pde"] == pid].sort_values("snpsht_dt")
        inst = float(pd.to_numeric(g.iloc[-1]["pool_loo_snr_fwd"], errors="coerce"))
        cum = float(pd.to_numeric(g.iloc[-1]["cum_pool_loo_snr_fwd"], errors="coerce"))
        if np.isfinite(inst) and np.isfinite(cum):
            diffs.append(cum - inst)
    if diffs:
        d = pd.Series(diffs)
        print(
            f"-- multi-row (>=3 LOO, 500 pids): "
            f"mean(cum-inst)={d.mean():.4f} "
            f"pct|diff|>0.02={100*(d.abs()>0.02).mean():.1f}"
        )

    sample = loo_ok[loo_ok >= 3].index[:30].tolist()
    s = df[df["pid_pde"].isin(sample)].copy()
    re = add_cumulative_peer_metrics(s)
    mx = 0.0
    for c in ("cum_pool_loo_snr_fwd", "cum_pool_mean_snr_fwd"):
        a = pd.to_numeric(re[c], errors="coerce")
        b = pd.to_numeric(s[c], errors="coerce")
        mx = max(mx, float((a - b).abs().max(skipna=True)))
    print(f"-- recompute vs feather max|delta| (30 officers): {mx:.6g}")
    if mx > 1e-4:
        print("  WARNING: stored cum columns do not match army_cumulative_peer")

    print("\n=== df_pipeline_10_5_cox_zscored (z) ===")
    zdf = load_feather("df_pipeline_10_5_cox_zscored")
    zlast = _last_per_officer(zdf)
    for a, b in ZPAIRS:
        _report(zlast, a, b)

    own = pd.to_numeric(last["tb_ratio_fwd_snr"], errors="coerce")
    cum_loo = pd.to_numeric(last["cum_pool_loo_snr_fwd"], errors="coerce")
    inst_b3 = pd.to_numeric(last["pool_minus_loo_snr_fwd"], errors="coerce")
    b3b = own - cum_loo
    m = b3b.notna() & inst_b3.notna()
    if m.any():
        print(
            f"\n-- B3b (own-cum_loo) vs inst pool_minus_loo: "
            f"corr={b3b[m].corr(inst_b3[m]):.4f} "
            f"mean|diff|={(b3b[m]-inst_b3[m]).abs().mean():.4f}"
        )

    print("\nDone. identical% ~100 => broken or single-row paths; corr~1 + small diff can still look like twin HERO plots.")


if __name__ == "__main__":
    main()