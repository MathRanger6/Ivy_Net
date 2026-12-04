"""
Plot raw instantaneous vs cumulative peer LOO (B2) for officers with the longest paths.

From 520 workspace root:
    python cum_peer_loo_path_plot.py
    python cum_peer_loo_path_plot.py --n-officers 10 --out cum_vs_inst_loo_top10.png
"""

from __future__ import annotations

import argparse
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from functionsG import load_feather

INST_COL = "pool_loo_snr_fwd"
CUM_COL = "cum_pool_loo_snr_fwd"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--n-officers", type=int, default=10)
    parser.add_argument("--feather", default="df_pipeline_05_pool_means")
    parser.add_argument("--out", default="cum_vs_inst_loo_top10_paths.png")
    args = parser.parse_args()

    df = load_feather(args.feather)
    df["snpsht_dt"] = pd.to_datetime(df["snpsht_dt"], errors="coerce")

    # Longest paths among officers with at least 3 finite LOO rows
    has_loo = df.groupby("pid_pde")[INST_COL].apply(
        lambda s: pd.to_numeric(s, errors="coerce").notna().sum()
    )
    eligible = has_loo[has_loo >= 3].sort_values(ascending=False)
    if eligible.empty:
        raise SystemExit("No officers with >=3 finite pool_loo rows in feather.")

    top_pids = eligible.head(args.n_officers).index.tolist()
    sub = df[df["pid_pde"].isin(top_pids)].copy()

    ncols = 2
    nrows = (len(top_pids) + ncols - 1) // ncols
    fig, axes = plt.subplots(nrows, ncols, figsize=(12, 3.2 * nrows), sharex=False)
    axes_flat = axes.ravel() if hasattr(axes, "ravel") else [axes]

    for ax, pid in zip(axes_flat, top_pids):
        g = sub[sub["pid_pde"] == pid].sort_values("snpsht_dt")
        inst = pd.to_numeric(g[INST_COL], errors="coerce")
        cum = pd.to_numeric(g[CUM_COL], errors="coerce")
        ax.plot(g["snpsht_dt"], inst, "o-", label="instant LOO (B2)", ms=4, lw=1.2)
        ax.plot(g["snpsht_dt"], cum, "s-", label="cum LOO (path B2)", ms=4, lw=1.2)
        ax.set_title(f"{pid}  (rows={len(g)}, LOO rows={int(has_loo[pid])})", fontsize=9)
        ax.legend(fontsize=7)
        ax.grid(alpha=0.35)

    for ax in axes_flat[len(top_pids) :]:
        ax.set_visible(False)

    fig.suptitle(
        "Raw peer LOO: last-snapshot vs eval-weighted cumulative (Cell 5 feather)",
        fontsize=11,
        y=1.01,
    )
    fig.autofmt_xdate()
    fig.tight_layout()
    out = Path(args.out)
    fig.savefig(out, dpi=150, bbox_inches="tight")
    print(f"Wrote {out.resolve()}")
    plt.close(fig)


if __name__ == "__main__":
    main()