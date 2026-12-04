"""
Decompose oversized senior-rater pools (read-only).

Compares LOO peer counts under several membership rules on the same focal rows,
so you can see how much inflation comes from:
  - anchor at eval_thru vs snapshot (active_at_eval_thru vs active_at_snapshot)
  - all ranks vs captains only
  - legacy snpsht_dt × srater CPT slice vs window-overlap rules
  - (optional) peers in same division as focal at snapshot

Run from 520 workspace root after Cell 5:

    python army_pool_inflation_diagnostics.py
    python army_pool_inflation_diagnostics.py --n-sample 20000 --feather-07 df_pipeline_07_time_varying

Writes army_pool_inflation_diagnostics_YYYYMMDD_HHMMSS.txt and prints to stdout.
Does not modify the pipeline.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

CAPTAIN_RANKS = frozenset({"CPT", "O03"})
DATE_COLS = ("eval_strt_dt_bwd", "eval_thru_dt_bwd", "snpsht_dt")
POOL_SIZE_COL = "pool_size_snr_fwd"
TB_COL = "tb_ratio_fwd_snr"
SR_COL = "snr_rater_bwd"
PID_COL = "pid_pde"
RANK_COL = "rank_pde"
DIV_COL = "div_name"


class _Reporter:
    def __init__(self, out_path: Path) -> None:
        self._path = out_path
        self._f = out_path.open("w", encoding="utf-8")

    def line(self, msg: str = "") -> None:
        print(msg)
        self._f.write(msg + "\n")
        self._f.flush()

    def close(self) -> None:
        self._f.close()


def _load_feather(name: str) -> pd.DataFrame:
    try:
        from functionsG import load_feather  # noqa: WPS433
    except ImportError as exc:
        raise SystemExit(
            "functionsG.load_feather not found. Run from 520 workspace root on Vantage."
        ) from exc
    return load_feather(name)


def _coerce_dates(df: pd.DataFrame) -> None:
    for col in DATE_COLS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")


def _peer_universe(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Deduped OER episodes + raw panel rows for overlap joins."""
    peer_all = df.dropna(subset=[SR_COL, "eval_strt_dt_bwd", "eval_thru_dt_bwd", TB_COL])
    dedup = peer_all.drop_duplicates(
        subset=[PID_COL, SR_COL, "eval_strt_dt_bwd", "eval_thru_dt_bwd"],
        keep="last",
    )
    return dedup, peer_all


class _PeerIndex:
    """Peers grouped by senior-rater id (avoids full-panel scans per focal row)."""

    def __init__(self, dedup: pd.DataFrame) -> None:
        self._by_sr: dict[object, pd.DataFrame] = {
            sr: g for sr, g in dedup.groupby(SR_COL, sort=False)
        }

    def count_overlap(
        self,
        sr: object,
        anchor: pd.Timestamp,
        *,
        ranks: frozenset[str] | None,
        div: object | None = None,
    ) -> int:
        pool = self._by_sr.get(sr)
        if pool is None or pool.empty or pd.isna(anchor):
            return 0
        if ranks is not None:
            pool = pool.loc[pool[RANK_COL].isin(ranks)]
        if pool.empty:
            return 0
        hit = pool[
            (anchor >= pool["eval_strt_dt_bwd"]) & (anchor <= pool["eval_thru_dt_bwd"])
        ]
        if div is not None and DIV_COL in hit.columns and pd.notna(div):
            hit = hit.loc[hit[DIV_COL] == div]
        return int(hit[PID_COL].nunique())


def _build_legacy_cpt_lookup(df: pd.DataFrame) -> dict[tuple[pd.Timestamp, object], int]:
    cpt = df.loc[
        df[RANK_COL].isin(CAPTAIN_RANKS) & df[TB_COL].notna() & df[SR_COL].notna()
    ]
    if cpt.empty:
        return {}
    g = cpt.groupby(["snpsht_dt", SR_COL], sort=False)[PID_COL].nunique()
    return {key: int(val) for key, val in g.items()}


def _pct_summary(s: pd.Series) -> str:
    s = pd.to_numeric(s, errors="coerce").dropna()
    if s.empty:
        return "n/a"
    return (
        f"p50={s.median():.0f} p90={s.quantile(0.9):.0f} "
        f"p99={s.quantile(0.99):.0f} max={s.max():.0f} n={len(s)}"
    )


def _srater_fanout(
    idx: _PeerIndex,
    dedup: pd.DataFrame,
    rep: _Reporter,
    *,
    top_n: int,
    max_keys: int,
    seed: int,
) -> None:
    """Unique (srater, eval_thru) pairs from CPT episodes — not every panel row."""
    rep.line("")
    rep.line(
        f"=== srater × eval_thru anchor fan-out (unique CPT thru keys, top {top_n}) ==="
    )
    cpt = dedup.loc[
        dedup[RANK_COL].isin(CAPTAIN_RANKS) & dedup[SR_COL].notna() & dedup["eval_thru_dt_bwd"].notna()
    ]
    if cpt.empty:
        rep.line("(no CPT rows in dedup universe)")
        return
    keys = cpt[[SR_COL, "eval_thru_dt_bwd"]].drop_duplicates()
    rep.line(f"unique (srater, eval_thru) CPT keys: {len(keys):,}")
    if len(keys) > max_keys:
        keys = keys.sample(n=max_keys, random_state=seed)
        rep.line(f"sampled keys for fan-out: {max_keys:,} (seed={seed})")
    rows = []
    for i, (_, row) in enumerate(keys.iterrows(), start=1):
        sr = row[SR_COL]
        anchor = row["eval_thru_dt_bwd"]
        n_all = idx.count_overlap(sr, anchor, ranks=None)
        n_cpt = idx.count_overlap(sr, anchor, ranks=CAPTAIN_RANKS)
        rows.append(
            {
                "srater": sr,
                "anchor": anchor,
                "n_all": n_all,
                "n_cpt": n_cpt,
                "n_non_cpt": n_all - n_cpt,
            }
        )
        if i % 2000 == 0:
            rep.line(f"  fan-out progress: {i:,} / {len(keys):,} keys")
    if not rows:
        rep.line("(no eligible CPT episodes)")
        return
    fan = pd.DataFrame(rows)
    fan = fan.sort_values("n_all", ascending=False).head(top_n)
    rep.line(
        f"Among worst CPT thru-anchors: n_all {_pct_summary(fan['n_all'])}; "
        f"n_cpt {_pct_summary(fan['n_cpt'])}; "
        f"non-CPT share of pool (median): "
        f"{((fan['n_non_cpt'] / fan['n_all'].replace(0, np.nan)).median()):.2%}"
    )
    for _, row in fan.head(min(5, len(fan))).iterrows():
        rep.line(
            f"  anchor={row['anchor'].date()} n_all={int(row['n_all'])} "
            f"n_cpt={int(row['n_cpt'])} srater=(set)"
        )
    by_sr = (
        fan.groupby("srater", dropna=False)["n_all"]
        .agg(["max", "median", "count"])
        .sort_values("max", ascending=False)
        .head(10)
    )
    rep.line("-- srater IDs with largest max n_all at any CPT thru (in top slice) --")
    for sr, row in by_sr.iterrows():
        lbl = "NaN" if pd.isna(sr) else "(set)"
        rep.line(f"  srater={lbl} max_n={int(row['max'])} med_n={row['median']:.0f} episodes={int(row['count'])}")


def _sample_decomposition(
    df: pd.DataFrame,
    idx: _PeerIndex,
    legacy_lut: dict[tuple[pd.Timestamp, object], int],
    rep: _Reporter,
    *,
    n_sample: int,
    seed: int,
) -> pd.DataFrame:
    rep.line("")
    rep.line(f"=== row-level decomposition (n_sample={n_sample}, seed={seed}) ===")
    eligible = df.loc[
        df[POOL_SIZE_COL].notna()
        & df[SR_COL].notna()
        & df["eval_thru_dt_bwd"].notna()
        & df["snpsht_dt"].notna()
        & df["eval_strt_dt_bwd"].notna()
        & df[TB_COL].notna()
    ].copy()
    cpt = eligible.loc[eligible[RANK_COL].isin(CAPTAIN_RANKS)]
    rep.line(f"eligible rows (all ranks): {len(eligible):,}")
    rep.line(f"eligible CPT/O03 rows: {len(cpt):,}")
    if cpt.empty:
        rep.line("ERROR: no CPT eligible rows")
        return pd.DataFrame()

    n = min(n_sample, len(cpt))
    samp = cpt.sample(n=n, random_state=seed)
    out_rows = []
    for i, (_, r) in enumerate(samp.iterrows(), start=1):
        sr = r[SR_COL]
        sn = r["snpsht_dt"]
        thru = r["eval_thru_dt_bwd"]
        stored = float(r[POOL_SIZE_COL])
        div = r.get(DIV_COL, np.nan)
        n_thru_all = idx.count_overlap(sr, thru, ranks=None)
        n_thru_cpt = idx.count_overlap(sr, thru, ranks=CAPTAIN_RANKS)
        n_snap_all = idx.count_overlap(sr, sn, ranks=None)
        n_snap_cpt = idx.count_overlap(sr, sn, ranks=CAPTAIN_RANKS)
        n_leg_cpt = legacy_lut.get((sn, sr), 0)
        n_thru_cpt_same_div = (
            idx.count_overlap(sr, thru, ranks=CAPTAIN_RANKS, div=div)
            if DIV_COL in df.columns
            else np.nan
        )
        if i % 3000 == 0:
            rep.line(f"  sample progress: {i:,} / {n:,}")
        out_rows.append(
            {
                "stored_loo": stored,
                "thru_all_loo": max(n_thru_all - 1, 0),
                "thru_cpt_loo": max(n_thru_cpt - 1, 0),
                "snap_all_loo": max(n_snap_all - 1, 0),
                "snap_cpt_loo": max(n_snap_cpt - 1, 0),
                "legacy_cpt_n": n_leg_cpt,
                "thru_cpt_same_div_loo": (
                    max(n_thru_cpt_same_div - 1, 0)
                    if np.isfinite(n_thru_cpt_same_div)
                    else np.nan
                ),
            }
        )
    out = pd.DataFrame(out_rows)
    out["delta_rank"] = out["thru_all_loo"] - out["thru_cpt_loo"]
    out["delta_anchor_cpt"] = out["thru_cpt_loo"] - out["snap_cpt_loo"]
    out["delta_snap_vs_legacy"] = out["snap_cpt_loo"] - out["legacy_cpt_n"]
    out["ratio_thru_to_legacy_cpt"] = out["thru_cpt_loo"] / out["legacy_cpt_n"].replace(0, np.nan)

    rep.line("-- LOO counts (production stored vs recomputed) --")
    rep.line(f"stored_loo: {_pct_summary(out['stored_loo'])}")
    rep.line(f"thru_all_loo (rebuilt): {_pct_summary(out['thru_all_loo'])}")
    rep.line(f"stored vs thru_all_loo |diff|<=0.5: {(out['stored_loo'].sub(out['thru_all_loo']).abs() <= 0.5).mean():.2%}")

    rep.line("")
    rep.line("-- Decomposition medians (LOO counts) --")
    rep.line(f"thru_cpt_loo: {_pct_summary(out['thru_cpt_loo'])}")
    rep.line(f"snap_cpt_loo: {_pct_summary(out['snap_cpt_loo'])}")
    rep.line(f"legacy_cpt_n (not LOO): {_pct_summary(out['legacy_cpt_n'])}")
    rep.line(f"median delta_rank (thru all − thru CPT): {out['delta_rank'].median():.0f}")
    rep.line(f"median delta_anchor_cpt (thru CPT − snap CPT): {out['delta_anchor_cpt'].median():.0f}")
    rep.line(f"median delta_snap_vs_legacy (snap CPT LOO − legacy CPT n): {out['delta_snap_vs_legacy'].median():.0f}")

    if out["thru_cpt_same_div_loo"].notna().any():
        rep.line(f"thru_cpt_same_div_loo: {_pct_summary(out['thru_cpt_same_div_loo'])}")
        rep.line(
            "median share same-div among thru CPT LOO (approx): "
            f"{(out['thru_cpt_same_div_loo'] / out['thru_cpt_loo'].replace(0, np.nan)).median():.2%}"
        )

    big = out["ratio_thru_to_legacy_cpt"] >= 3
    rep.line("")
    rep.line(
        f"share CPT rows with thru_cpt_loo >= 3× legacy_cpt_n: {big.mean():.2%} "
        f"(n={int(big.sum())})"
    )
    rep.line(
        f"share with thru_cpt_loo >= 10× legacy: "
        f"{(out['ratio_thru_to_legacy_cpt'] >= 10).mean():.2%}"
    )
    rep.line(
        "Read: large delta_rank → all-ranks rule; large delta_anchor_cpt → eval_thru anchor; "
        "large delta_snap_vs_legacy → overlap windows vs same-quarter slice; "
        "low same-div share → srater-ID pooling across units (Davis vignette)."
    )
    return out


def _merge_div_from_07(
    df: pd.DataFrame,
    dedup: pd.DataFrame,
    feather_07: str | None,
    rep: _Reporter,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    if not feather_07:
        return df, dedup
    if DIV_COL in df.columns and df[DIV_COL].notna().mean() > 0.05:
        rep.line(f"{DIV_COL} already on feather ({df[DIV_COL].notna().mean():.2%} non-null)")
        return df, dedup
    rep.line("")
    rep.line(f"=== merge {DIV_COL} from {feather_07} ===")
    try:
        df7 = _load_feather(feather_07)
    except FileNotFoundError:
        rep.line(f"WARN: {feather_07} not found; skipping div decomposition")
        return df, dedup
    if DIV_COL not in df7.columns or "snpsht_dt" not in df7.columns:
        rep.line("WARN: feather-07 missing div_name or snpsht_dt")
        return df, dedup
    _coerce_dates(df7)
    slim = df7[[PID_COL, "snpsht_dt", DIV_COL]].drop_duplicates(
        subset=[PID_COL, "snpsht_dt"], keep="last"
    )
    merged = df.merge(slim, on=[PID_COL, "snpsht_dt"], how="left", suffixes=("", "_07"))
    if f"{DIV_COL}_07" in merged.columns:
        merged[DIV_COL] = merged[DIV_COL].fillna(merged[f"{DIV_COL}_07"])
        merged.drop(columns=[f"{DIV_COL}_07"], inplace=True)
    rep.line(f"{DIV_COL} non-null after merge: {merged[DIV_COL].notna().mean():.2%}")
    dedup_peer = merged.dropna(subset=[SR_COL, "eval_strt_dt_bwd", "eval_thru_dt_bwd", TB_COL])
    dedup_peer = dedup_peer.drop_duplicates(
        subset=[PID_COL, SR_COL, "eval_strt_dt_bwd", "eval_thru_dt_bwd"],
        keep="last",
    )
    return merged, dedup_peer


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Army pool inflation decomposition (read-only)")
    parser.add_argument("--feather", default="df_pipeline_05_pool_means")
    parser.add_argument(
        "--feather-07",
        default=None,
        help="Optional Cell 7 feather for div_name merge (e.g. df_pipeline_07_time_varying)",
    )
    parser.add_argument("--n-sample", type=int, default=8000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--fanout-top", type=int, default=500)
    parser.add_argument(
        "--fanout-max-keys",
        type=int,
        default=8000,
        help="Max unique (srater, eval_thru) pairs for fan-out (sampled if more)",
    )
    parser.add_argument(
        "--skip-fanout",
        action="store_true",
        help="Skip fan-out section (decomposition only; fastest)",
    )
    args = parser.parse_args(argv)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = Path(f"army_pool_inflation_diagnostics_{stamp}.txt")
    rep = _Reporter(report_path)
    rep.line(f"Army pool inflation diagnostics — {datetime.now().isoformat(timespec='seconds')}")
    rep.line(f"cwd: {Path.cwd()}")
    rep.line(f"report: {report_path.resolve()}")

    try:
        from pipeline_config import POOL_GROUPING_MODE, POOL_ANCHOR_COL  # noqa: WPS433

        rep.line(f"POOL_GROUPING_MODE: {POOL_GROUPING_MODE}")
        rep.line(f"POOL_ANCHOR_COL: {POOL_ANCHOR_COL}")
    except ImportError:
        rep.line("WARN: pipeline_config not loaded")

    try:
        df = _load_feather(args.feather)
    except FileNotFoundError:
        rep.line(f"ERROR: {args.feather} not found. Run Cell 5 first.")
        rep.close()
        return 1

    rep.line(f"feather rows: {len(df):,}")
    _coerce_dates(df)
    dedup, _ = _peer_universe(df)

    df, dedup = _merge_div_from_07(df, dedup, args.feather_07, rep)

    rep.line("")
    rep.line("=== building peer index (one-time) ===")
    idx = _PeerIndex(dedup)
    rep.line(f"distinct senior raters in dedup: {len(idx._by_sr):,}")
    legacy_lut = _build_legacy_cpt_lookup(df)
    rep.line(f"legacy snpsht×srater CPT groups: {len(legacy_lut):,}")

    _sample_decomposition(
        df, idx, legacy_lut, rep, n_sample=args.n_sample, seed=args.seed
    )
    if not args.skip_fanout:
        _srater_fanout(
            idx,
            dedup,
            rep,
            top_n=args.fanout_top,
            max_keys=args.fanout_max_keys,
            seed=args.seed,
        )

    rep.line("")
    rep.line("=== done ===")
    rep.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())