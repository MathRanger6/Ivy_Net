"""
Army Cell 5 senior-rater pool membership audit (read-only).

Run from 520 workspace root (same cwd as 520_pipeline_cox_working.ipynb):

    python army_pool_membership_audit.py

Optional:
    python army_pool_membership_audit.py --feather df_pipeline_05_pool_means --top-n 15

Writes a timestamped report next to the feather cwd (./army_pool_membership_audit_YYYYMMDD_HHMMSS.txt)
and prints the same to stdout. No pipeline stages are modified.

Context (Nov 2026): pool_size_snr_fwd under POOL_GROUPING_MODE=active_at_eval_thru is LOO peer
count at eval_thru_dt_bwd (all ranks with overlapping OER windows), not legacy snpsht_dt × srater
CPT snapshot cohorts.
"""

from __future__ import annotations

import argparse
import sys
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

CAPTAIN_RANKS = ("CPT", "O03")
DATE_COLS = ("eval_strt_dt_bwd", "eval_thru_dt_bwd", "snpsht_dt")
POOL_SIZE_COL = "pool_size_snr_fwd"
TB_COL = "tb_ratio_fwd_snr"
SR_COL = "snr_rater_bwd"
PID_COL = "pid_pde"
RANK_COL = "rank_pde"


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
        from functionsG import load_feather  # noqa: WPS433 — Vantage 520 root
    except ImportError as exc:
        raise SystemExit(
            "functionsG.load_feather not found. Run from 520 workspace root on Vantage."
        ) from exc
    return load_feather(name)


def _check_add_cum_module(rep: _Reporter) -> None:
    rep.line("=== add_cum_oer_metrics_mod_working.py ===")
    try:
        import add_cum_oer_metrics_mod_working as m  # noqa: WPS433

        p = Path(m.__file__)
        text = p.read_text(encoding="utf-8")
        rep.line(f"path: {p}")
        rep.line(f"line_count: {text.count(chr(10)) + 1}")
        rep.line(f"canonical_loo_denom: {'loo_denom = cnt - 1' in text}")
        rep.line(f"legacy_scrub_cnt_ok: {'size_arr[ix_ok] = cnt_ok' in text}")
    except ImportError:
        rep.line("ERROR: add_cum_oer_metrics_mod_working not importable")


def _check_pipeline_config(rep: _Reporter) -> None:
    rep.line("")
    rep.line("=== pipeline_config ===")
    try:
        from pipeline_config import (  # noqa: WPS433
            POOL_ANCHOR_COL,
            POOL_GROUPING_MODE,
            POOL_EXCLUDE_PEER_TB_ZERO,
            POOL_EVAL_STRT_COL,
            POOL_EVAL_THRU_COL,
            POOL_PEER_RANK_MODE,
        )

        rep.line(f"POOL_GROUPING_MODE: {POOL_GROUPING_MODE}")
        rep.line(f"POOL_PEER_RANK_MODE: {POOL_PEER_RANK_MODE}")
        rep.line(f"POOL_ANCHOR_COL: {POOL_ANCHOR_COL}")
        rep.line(f"POOL_EVAL_STRT_COL: {POOL_EVAL_STRT_COL}")
        rep.line(f"POOL_EVAL_THRU_COL: {POOL_EVAL_THRU_COL}")
        rep.line(f"POOL_EXCLUDE_PEER_TB_ZERO: {POOL_EXCLUDE_PEER_TB_ZERO}")
    except ImportError as exc:
        rep.line(f"WARN: pipeline_config not loaded ({exc})")


def _coerce_dates(df: pd.DataFrame) -> None:
    for col in DATE_COLS:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], errors="coerce")


def _section_feather(rep: _Reporter, feather: str) -> pd.DataFrame:
    rep.line("")
    rep.line(f"=== feather: {feather} ===")
    path = Path(feather)
    if path.is_file():
        rep.line(f"file mtime: {datetime.fromtimestamp(path.stat().st_mtime)}")
    df = _load_feather(feather)
    rep.line(f"rows: {len(df):,}  columns: {len(df.columns)}")
    _coerce_dates(df)
    return df


def _section_data_quality(rep: _Reporter, df: pd.DataFrame) -> None:
    rep.line("")
    rep.line("=== data quality ===")
    has_pool = df[POOL_SIZE_COL].notna() if POOL_SIZE_COL in df.columns else pd.Series(False, index=df.index)
    bad = has_pool & (
        df[SR_COL].isna()
        | df.get("eval_thru_dt_bwd", pd.Series(dtype="datetime64[ns]")).isna()
        | df.get("snpsht_dt", pd.Series(dtype="datetime64[ns]")).isna()
    )
    rep.line(f"rows with {POOL_SIZE_COL} but missing srater/snpsht/eval_thru: {int(bad.sum()):,}")
    if POOL_SIZE_COL in df.columns:
        ps = pd.to_numeric(df[POOL_SIZE_COL], errors="coerce")
        mask = df[RANK_COL].isin(CAPTAIN_RANKS) & df[SR_COL].notna()
        rep.line(
            f"{POOL_SIZE_COL} among CPT/O03 with non-null srater (p50/p90/p99/max): "
            f"{_pct_summary(ps[mask])}"
        )


def _pct_summary(s: pd.Series) -> str:
    s = s.dropna()
    if s.empty:
        return "n/a"
    return (
        f"{s.median():.0f} / {s.quantile(0.9):.0f} / {s.quantile(0.99):.0f} / {s.max():.0f} (n={len(s)})"
    )


def _section_cpt_groups(rep: _Reporter, df: pd.DataFrame, top_n: int) -> None:
    rep.line("")
    rep.line(f"=== CPT/O03 groups: snpsht_dt × {SR_COL} (top {top_n}) ===")
    cpt = df[df[RANK_COL].isin(CAPTAIN_RANKS)].copy()
    if POOL_SIZE_COL not in cpt.columns:
        rep.line(f"ERROR: missing column {POOL_SIZE_COL}")
        return
    g = (
        cpt.groupby(["snpsht_dt", SR_COL], dropna=False)
        .agg(
            n_rows=(PID_COL, "size"),
            n_officers=(PID_COL, "nunique"),
            max_pool=(POOL_SIZE_COL, "max"),
        )
        .reset_index()
    )
    g["rows_per_officer"] = g["n_rows"] / g["n_officers"]
    rep.line("-- top by n_rows --")
    for _, row in g.sort_values("n_rows", ascending=False).head(top_n).iterrows():
        sr = row[SR_COL]
        sr_lbl = "NaN" if pd.isna(sr) else "(set)"
        rep.line(
            f"  snpsht={row['snpsht_dt']} srater={sr_lbl} "
            f"n_rows={int(row['n_rows'])} n_officers={int(row['n_officers'])} "
            f"max_pool={row['max_pool']} rpo={row['rows_per_officer']:.2f}"
        )
    rep.line("-- top by max_pool --")
    for _, row in g.sort_values("max_pool", ascending=False).head(top_n).iterrows():
        rep.line(
            f"  snpsht={row['snpsht_dt']} n_rows={int(row['n_rows'])} "
            f"n_officers={int(row['n_officers'])} max_pool={row['max_pool']}"
        )


def _rebuild_active_at_eval_thru(
    df: pd.DataFrame,
    sr: str,
    anchor: pd.Timestamp,
    *,
    focal_rank: object | None = None,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    peer_all = df.dropna(subset=[SR_COL, "eval_strt_dt_bwd", "eval_thru_dt_bwd", TB_COL])
    dedup = peer_all.drop_duplicates(
        subset=[PID_COL, SR_COL, "eval_strt_dt_bwd", "eval_thru_dt_bwd"],
        keep="last",
    )
    pool_sr = dedup[dedup[SR_COL] == sr]
    hit = pool_sr[
        (anchor >= pool_sr["eval_strt_dt_bwd"]) & (anchor <= pool_sr["eval_thru_dt_bwd"])
    ]
    if focal_rank is not None and pd.notna(focal_rank) and RANK_COL in hit.columns:
        hit = hit.loc[hit[RANK_COL] == focal_rank]
    hit_raw = peer_all[
        (peer_all[SR_COL] == sr)
        & (anchor >= peer_all["eval_strt_dt_bwd"])
        & (anchor <= peer_all["eval_thru_dt_bwd"])
    ]
    return hit, hit_raw


def _section_focal(rep: _Reporter, df: pd.DataFrame) -> None:
    rep.line("")
    rep.line("=== focal row (max pool among date-complete rows) ===")
    if POOL_SIZE_COL not in df.columns:
        rep.line(f"ERROR: missing {POOL_SIZE_COL}")
        return
    eligible = df[
        df[POOL_SIZE_COL].notna()
        & df[SR_COL].notna()
        & df["eval_thru_dt_bwd"].notna()
        & df["snpsht_dt"].notna()
        & df["eval_strt_dt_bwd"].notna()
    ]
    if eligible.empty:
        rep.line("ERROR: no eligible rows")
        return
    focal = eligible.sort_values(POOL_SIZE_COL, ascending=False).iloc[0]
    sr = focal[SR_COL]
    anchor = focal["eval_thru_dt_bwd"]
    sn = focal["snpsht_dt"]
    stored = float(focal[POOL_SIZE_COL])
    legacy_cpt = df[
        (df["snpsht_dt"] == sn) & (df[SR_COL] == sr) & df[RANK_COL].isin(CAPTAIN_RANKS)
    ]
    try:
        from pipeline_config import POOL_PEER_RANK_MODE  # noqa: WPS433

        prm = (POOL_PEER_RANK_MODE or "none").strip().lower()
    except ImportError:
        prm = "none"
    focal_rank = focal[RANK_COL] if prm == "same_snapshot_rank" else None
    hit, hit_raw = _rebuild_active_at_eval_thru(df, sr, anchor, focal_rank=focal_rank)
    loo_minus_1 = len(hit) - 1
    match = abs(loo_minus_1 - stored) < 0.5
    rep.line(f"stored {POOL_SIZE_COL}: {stored}")
    rep.line(f"focal {RANK_COL}: {focal[RANK_COL]}  snpsht_dt: {sn.date()}  anchor: {anchor.date()}")
    rep.line(f"LEGACY snpsht×srater CPT/O03: rows={len(legacy_cpt)} distinct {PID_COL}={legacy_cpt[PID_COL].nunique()}")
    rep.line(
        f"active_at_eval_thru deduped: rows={len(hit)} distinct {PID_COL}={hit[PID_COL].nunique()} "
        f"LOO_minus_1={loo_minus_1}"
    )
    rep.line(
        f"active_at_eval_thru raw panel rows in window: rows={len(hit_raw)} "
        f"distinct {PID_COL}={hit_raw[PID_COL].nunique()}"
    )
    cpt_in_hit = hit.loc[hit[RANK_COL].isin(CAPTAIN_RANKS), PID_COL].nunique()
    rep.line(f"CPT/O03 distinct in deduped peer set: {cpt_in_hit}")
    if not hit.empty:
        rep.line("rank_pde counts (deduped peers):")
        for rank, cnt in hit[RANK_COL].value_counts().head(8).items():
            rep.line(f"  {rank}: {int(cnt)}")
    rep.line(f"MATCH stored vs LOO_minus_1: {match}")
    if not match:
        rep.line("FAIL: feather pool_size does not match manual active_at_eval_thru rebuild.")


def _section_interpretation(rep: _Reporter) -> None:
    rep.line("")
    rep.line("=== interpretation (for Ch3 / advisor) ===")
    rep.line(
        "- active_at_eval_thru: pool_size_snr_fwd = LOO peer count at eval_thru_dt_bwd "
        "(OER windows covering anchor); POOL_PEER_RANK_MODE may restrict to same rank_pde."
    )
    rep.line(
        "- legacy snapshot CPT slice on focal row is the 'Alex slide' cohort size; "
        "compare to LEGACY line above."
    )
    rep.line(
        "- MATCH False with canonical add_cum on disk → re-run Cell 5 or fix module path."
    )
    rep.line(
        "- rows_per_officer > 1.0 in CPT groups → duplicate panel grain, not oversized peer math."
    )
    rep.line(
        f"- NaN {SR_COL} mega-groups in 'top by n_rows' → join/senior-rater id gaps, separate from pool mode."
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Army pool membership read-only audit")
    parser.add_argument(
        "--feather",
        default="df_pipeline_05_pool_means",
        help="Feather path relative to 520 cwd (default: after Cell 5)",
    )
    parser.add_argument("--top-n", type=int, default=10, help="Top N groups to list")
    args = parser.parse_args(argv)

    stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = Path(f"army_pool_membership_audit_{stamp}.txt")
    rep = _Reporter(report_path)
    rep.line(f"Army pool membership audit — {datetime.now().isoformat(timespec='seconds')}")
    rep.line(f"cwd: {Path.cwd()}")
    rep.line(f"report: {report_path.resolve()}")

    _check_add_cum_module(rep)
    _check_pipeline_config(rep)

    try:
        df = _section_feather(rep, args.feather)
    except FileNotFoundError:
        rep.line(f"ERROR: {args.feather} not found. Run Cell 5 first.")
        rep.close()
        return 1

    _section_data_quality(rep, df)
    _section_cpt_groups(rep, df, args.top_n)
    _section_focal(rep, df)
    _section_interpretation(rep)

    rep.line("")
    rep.line("=== done ===")
    rep.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())