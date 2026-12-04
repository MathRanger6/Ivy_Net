#!/usr/bin/env python3
"""
One-off vignette: officer promoted *during* the backward (in-window) OER period.

Run from 520 workspace root (needs Cell 10+ feathers and OER table on disk):

  python army_prom_mid_oer_vignette.py
  python army_prom_mid_oer_vignette.py --pid <pid_pde>
  python army_prom_mid_oer_vignette.py --feather df_pipeline_11_cox_analysis

Identifies promoters where dor_maj strictly falls between eval_strt_dt_bwd and
eval_thru_dt_bwd on the **last retained** snapshot (snpsht_dt <= dor_maj), then
prints fields for manuscript / CODA.
"""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

from functionsG import load_feather

# Stem for ``functionsG.load_feather`` → ``/home/user/data/active_pipeline``.
DEFAULT_FEATHER = "df_pipeline_11_cox_analysis"
OER_CANDIDATES = (
    "running_vars/df_oers.feather",
    "/home/user/data/active_pipeline/df_oers.feather",
    "running_vars/df_oer_clean.feather",
)


def _load_oers() -> pd.DataFrame | None:
    for path in OER_CANDIDATES:
        p = Path(path)
        if p.is_file():
            return pd.read_feather(p)
    return None


def _last_snapshot_row(df: pd.DataFrame, pid: str) -> pd.Series:
    g = df[df["pid_pde"] == pid].copy()
    g["snpsht_dt"] = pd.to_datetime(g["snpsht_dt"], errors="coerce")
    if "stop_time" in g.columns:
        g = g.sort_values(["stop_time", "snpsht_dt"])
        return g.iloc[-1]
    g = g.sort_values("snpsht_dt")
    return g.iloc[-1]


def _hero_would_include(row: pd.Series, *, min_pool: int = 3) -> tuple[bool, list[str]]:
    reasons: list[str] = []
    if int(row.get("event", 0) or 0) != 1:
        reasons.append(f"event={row.get('event')} (not promoted on this row)")
    ps_col = "pool_size_snr_fwd"
    if ps_col in row.index:
        ps = pd.to_numeric(row[ps_col], errors="coerce")
        if not (pd.notna(ps) and ps >= min_pool):
            reasons.append(f"{ps_col}={ps} < {min_pool}")
    for c in ("z_pool_loo_snr_fwd", "tb_ratio_fwd_snr", "pool_loo_snr_fwd"):
        if c in row.index and pd.isna(pd.to_numeric(row[c], errors="coerce")):
            reasons.append(f"NaN {c}")
    return (len(reasons) == 0, reasons)


def _rated_rank_lookup(oers: pd.DataFrame | None, eval_id) -> str | None:
    if oers is None or eval_id is None or pd.isna(eval_id):
        return None
    if "eval_id" not in oers.columns or "rated_rank" not in oers.columns:
        return None
    hit = oers.loc[oers["eval_id"].astype(str) == str(eval_id), "rated_rank"]
    if hit.empty:
        return None
    return str(hit.iloc[0])


def find_mid_oer_promoted(df: pd.DataFrame) -> pd.DataFrame:
    """Last row per promoter; flag dor_maj inside [eval_strt_bwd, eval_thru_bwd]."""
    work = df.copy()
    work["snpsht_dt"] = pd.to_datetime(work["snpsht_dt"], errors="coerce")
    work["dor_maj"] = pd.to_datetime(work["dor_maj"], errors="coerce")
    work["eval_strt_dt_bwd"] = pd.to_datetime(work.get("eval_strt_dt_bwd"), errors="coerce")
    work["eval_thru_dt_bwd"] = pd.to_datetime(work.get("eval_thru_dt_bwd"), errors="coerce")
    work["eval_thru_dt_fwd"] = pd.to_datetime(work.get("eval_thru_dt_fwd"), errors="coerce")
    work["eval_strt_dt_fwd"] = pd.to_datetime(work.get("eval_strt_dt_fwd"), errors="coerce")

    promoters = work[work["dor_maj"].notna()].copy()
    if promoters.empty:
        return promoters

    # Cox grain: last interval per officer
    if "stop_time" in promoters.columns:
        promoters = promoters.sort_values(["pid_pde", "stop_time", "snpsht_dt"])
    else:
        promoters = promoters.sort_values(["pid_pde", "snpsht_dt"])
    last = promoters.groupby("pid_pde", as_index=False).tail(1).copy()

    last = last[last["snpsht_dt"] <= last["dor_maj"]].copy()
    mid = (
        last["eval_strt_dt_bwd"].notna()
        & last["eval_thru_dt_bwd"].notna()
        & (last["dor_maj"] > last["eval_strt_dt_bwd"])
        & (last["dor_maj"] < last["eval_thru_dt_bwd"])
    )
    return last[mid].copy()


def print_vignette(row: pd.Series, oers: pd.DataFrame | None) -> None:
    pid = row["pid_pde"]
    hero_ok, hero_reasons = _hero_would_include(row)
    rated_bwd = _rated_rank_lookup(oers, row.get("eval_id_bwd"))
    rated_fwd = _rated_rank_lookup(oers, row.get("eval_id_fwd"))

    anchor = row.get("eval_thru_dt_bwd")
    print("=" * 72)
    print(f"CODA vignette — promoted during in-window OER  |  pid_pde = {pid}")
    print("=" * 72)
    print(f"  Last retained snapshot (snpsht_dt):     {row.get('snpsht_dt')}")
    print(f"  rank_pde on that row:                   {row.get('rank_pde')}")
    print(f"  Promotion date (dor_maj):               {row.get('dor_maj')}")
    print(f"  Cox stop_time (days from dor_cpt):      {row.get('stop_time')}")
    print(f"  Cox event (1=promoted):                 {row.get('event')}")
    print()
    print("  Backward (in-window) OER on last row:")
    print(f"    eval_id_bwd:                          {row.get('eval_id_bwd')}")
    print(f"    eval_strt_dt_bwd:                     {row.get('eval_strt_dt_bwd')}")
    print(f"    eval_thru_dt_bwd (pool anchor):       {anchor}")
    print(f"    rated_rank (OER table, bwd eval):     {rated_bwd}")
    print(f"    snr_rater_bwd:                        {row.get('snr_rater_bwd')}")
    print()
    print("  Forward (last *completed* OER as of snapshot):")
    print(f"    eval_id_fwd:                          {row.get('eval_id_fwd')}")
    print(f"    eval_strt_dt_fwd:                     {row.get('eval_strt_dt_fwd')}")
    print(f"    eval_thru_dt_fwd:                     {row.get('eval_thru_dt_fwd')}")
    print(f"    rated_rank (OER table, fwd eval):     {rated_fwd}")
    print(f"    tb_ratio_fwd_snr:                     {row.get('tb_ratio_fwd_snr')}")
    print(f"    cum_evals_fwd_snr:                    {row.get('cum_evals_fwd_snr')}")
    print()
    straddle = row.get("eval_id_fwd") != row.get("eval_id_bwd")
    print(f"  Straddle (fwd eval_id != bwd eval_id):  {straddle}")
    print()
    print("  Peer exposure (snapshot, fwd SNR):")
    print(f"    pool_size_snr_fwd:                    {row.get('pool_size_snr_fwd')}")
    print(f"    pool_loo_snr_fwd:                     {row.get('pool_loo_snr_fwd')}")
    print(f"    z_pool_loo_snr_fwd:                   {row.get('z_pool_loo_snr_fwd')}")
    if "cum_pool_loo_snr_fwd" in row.index:
        print(f"    cum_pool_loo_snr_fwd:                 {row.get('cum_pool_loo_snr_fwd')}")
    print()
    print(f"  HERO last_event cohort (heuristic):     {'INCLUDED' if hero_ok else 'EXCLUDED'}")
    if not hero_ok:
        print(f"    reasons: {', '.join(hero_reasons)}")
    print("=" * 72)


def main() -> None:
    parser = argparse.ArgumentParser(description="One promoter mid-OER vignette")
    parser.add_argument("--feather", default=DEFAULT_FEATHER)
    parser.add_argument("--pid", default=None, help="Force this pid_pde")
    args = parser.parse_args()

    df = load_feather(args.feather)
    oers = _load_oers()
    if oers is None:
        print("Note: OER feather not found — rated_rank on bwd/fwd evals will be blank.")

    if args.pid:
        row = _last_snapshot_row(df, args.pid)
        print_vignette(row, oers)
        return

    hits = find_mid_oer_promoted(df)
    print(f"Promoted during in-window OER (last row): n = {len(hits):,}")
    if hits.empty:
        print("No matching officers in this feather.")
        return

    # Prefer CPT on last row, finite pool, promoted event on last row
    hits = hits.copy()
    hits["_pool"] = pd.to_numeric(hits.get("pool_size_snr_fwd"), errors="coerce")
    prefer = hits[
        (hits.get("rank_pde") == "CPT") | (hits.get("rank_pde") == "O03")
    ]
    pick = prefer if len(prefer) else hits
    pick = pick.sort_values("_pool", ascending=False, na_position="last")
    row = pick.iloc[0]
    print_vignette(row, oers)


if __name__ == "__main__":
    main()