#!/usr/bin/env python3
"""Per-game scatter: focal game rate (x) vs LOO teammate game rate (y).

``--game-metric ppm``: raw game points/minute.
``--game-metric bpm``: imputed game BPM = season SR BPM × (game PPM / season PPM);
  SR has no true game-level BPM in this stack — see manifest ``bpm_imputation``.

Default (no ``--athlete-ids``): drafted vs undrafted with min |Δ career PPM| and
same ESPN main position (guard/forward/center) on the last-PS row.

Run (repo root):
  /opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run
  /opt/anaconda3/bin/python3 sports/scripts/game_ppm_vs_game_loo_scatter_probe.py --run \\
    --athlete-ids 51383 4065805 --game-metric bpm
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = Path(__file__).resolve().parent
SPORTS = REPO / "sports"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SPORTS))

OUT_DIR = (
    REPO
    / "5-Manuscript/03_Data_and_Empirics/notes/outputs/20261209_game_ppm_loo_scatter"
)
SEASON_MIN = 2009
SEASON_MAX = 2021
MIN_SEASON_MINUTES = 20.0
MIN_TEAM_SEASON_GAMES = 10
MIN_CAREER_GAMES_PLAYED = 40
MAIN_POSITIONS = frozenset({"guard", "forward", "center"})
POSITION_ABBR = {"guard": "G", "forward": "F", "center": "C"}
# Original exploratory pair: Kendall Marshall (drafted), Markus Howard (undrafted).
MARSHALL_HOWARD_IDS = (51383, 4065805)


def _pipeline_cfg() -> object:
    from sports_pipeline.config import PipelineConfig

    return PipelineConfig(
        perf_metric=["ppm"],
        perf_zscore_within_season=True,
        ventiles=10,
        poolq_binning="equal_width",
        poolq_winsor_quantiles=(0.01, 0.99),
        min_minutes=float(MIN_SEASON_MINUTES),
        min_team_season_games=int(MIN_TEAM_SEASON_GAMES),
        drop_dash_placeholder_names=True,
        restrict_teams_by_draftees=False,
        use_prebuilt_panel_csv=False,
        panel_season_min=int(SEASON_MIN),
        panel_season_max=int(SEASON_MAX),
        analysis_season_min=int(SEASON_MIN),
        analysis_season_max=int(SEASON_MAX),
    )


def _filtered_panel(*, last_ps_only: bool) -> pd.DataFrame:
    from sports_pipeline import conductor, panel_build
    from sports_pipeline.y_draft_mode import restrict_to_last_season_rows

    cfg = _pipeline_cfg()
    panel = conductor.prepare_panel(cfg)
    panel = panel_build.apply_perf_metric_for_analysis(
        panel,
        "ppm",
        poolq_winsor_quantiles=(0.01, 0.99),
        zscore_perf_within_season=True,
    )
    use = panel_build.filter_panel(panel, cfg)
    if last_ps_only:
        use, _audit = restrict_to_last_season_rows(use)
    return use


def _load_game_base(cfg) -> pd.DataFrame:
    from sports_pipeline import panel_rebuild, paths

    box_path = paths.player_box_csv()
    usecols = [
        "game_id",
        "athlete_id",
        "season",
        "team_id",
        "athlete_display_name",
        "minutes",
        "points",
    ]
    df = pd.read_csv(box_path, usecols=usecols, low_memory=False)
    for c in ["athlete_id", "season", "team_id", "minutes", "points"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["athlete_id", "season", "team_id", "game_id"])
    df["season"] = df["season"].astype(int)
    df = df.loc[(df["season"] >= SEASON_MIN) & (df["season"] <= SEASON_MAX)]
    df, _qc = panel_rebuild._apply_box_qc(df, cfg)
    df = df.loc[pd.to_numeric(df["minutes"], errors="coerce").fillna(0) > 0].copy()
    df["game_ppm"] = pd.to_numeric(df["points"], errors="coerce") / pd.to_numeric(
        df["minutes"], errors="coerce"
    )
    return df.loc[np.isfinite(df["game_ppm"]) & (df["game_ppm"] >= 0)]


def _attach_team_game_ppm(game: pd.DataFrame) -> pd.DataFrame:
    """Minutes-pooled team scoring rate per (team_id, game_id): sum(points)/sum(minutes)."""
    work = game.copy()
    g = work.groupby(["team_id", "game_id"], observed=True)
    work["team_game_ppm"] = g["points"].transform("sum") / g["minutes"].transform("sum")
    work["team_game_ppm"] = pd.to_numeric(work["team_game_ppm"], errors="coerce")
    return work.loc[np.isfinite(work["team_game_ppm"]) & (work["team_game_ppm"] > 0)]


def _add_loo(
    game: pd.DataFrame,
    value_col: str,
    out_col: str,
    *,
    loo_weight: str = "equal",
) -> pd.DataFrame:
    """Same-game LOO teammate mean of ``value_col`` (exclude focal row)."""
    work = game.copy()
    g = work.groupby(["team_id", "game_id"], observed=True)
    v = pd.to_numeric(work[value_col], errors="coerce")
    mode = str(loo_weight).strip().lower()
    if mode == "minutes":
        mins = pd.to_numeric(work["minutes"], errors="coerce")
        work["_wx"] = v * mins
        work["_team_wx"] = g["_wx"].transform("sum")
        work["_team_w"] = g["minutes"].transform("sum")
        work["_team_n"] = g[value_col].transform("count")
        denom_w = work["_team_w"] - mins
        work[out_col] = (work["_team_wx"] - work["_wx"]) / denom_w.replace(0, np.nan)
        work.loc[(work["_team_n"] < 2) | (denom_w <= 0), out_col] = np.nan
        return work.dropna(subset=[out_col]).drop(columns=["_wx", "_team_wx", "_team_w", "_team_n"])
    if mode != "equal":
        raise ValueError(f"loo_weight must be 'equal' or 'minutes', got {loo_weight!r}")
    work["_team_sum"] = g[value_col].transform("sum")
    work["_team_n"] = g[value_col].transform("count")
    denom = work["_team_n"] - 1
    work[out_col] = (work["_team_sum"] - v) / denom.replace(0, np.nan)
    work.loc[work["_team_n"] < 2, out_col] = np.nan
    return work.dropna(subset=[out_col]).drop(columns=["_team_sum", "_team_n"])


def _prepare_game_axes(
    game_base: pd.DataFrame,
    panel: pd.DataFrame,
    *,
    game_metric: str,
    loo_weight: str = "equal",
    rate_normalize: str = "none",
    min_focal_minutes: float = 0.0,
) -> tuple[pd.DataFrame, dict]:
    """Return game table with ``game_x`` and ``loo_game_y`` columns."""
    metric = str(game_metric).strip().lower()
    norm = str(rate_normalize).strip().lower()
    if norm not in {"none", "team-ppm"}:
        raise ValueError(f"rate_normalize must be none or team-ppm, got {rate_normalize!r}")
    season_keys = panel[
        ["athlete_id", "season", "team_id", "ppm", "BPM", "Y_draft", "perf"]
    ].drop_duplicates(subset=["athlete_id", "season", "team_id"])
    work = game_base.merge(
        season_keys,
        on=["athlete_id", "season", "team_id"],
        how="inner",
    )
    work = _attach_team_game_ppm(work)
    min_fm = float(min_focal_minutes)
    if min_fm > 0:
        work = work.loc[pd.to_numeric(work["minutes"], errors="coerce").fillna(0) >= min_fm]
    lw = str(loo_weight).strip().lower()
    loo_tag = "min-wt LOO" if lw == "minutes" else "equal LOO"
    meta: dict = {
        "game_metric": metric,
        "loo_weight": lw,
        "rate_normalize": norm,
        "min_focal_minutes": min_fm,
    }
    if metric == "points":
        if norm != "none":
            raise ValueError("--rate-normalize team-ppm applies only to --game-metric ppm")
        pts = pd.to_numeric(work["points"], errors="coerce")
        work["_rate_for_loo"] = pts
        meta["x_label"] = "Focal game points"
        meta["y_label"] = f"Teammate {loo_tag} points"
        meta["team_rate_normalize"] = None
        meta["bpm_imputation"] = None
        meta["points_loo_note"] = (
            "equal LOO = unweighted mean of teammate game points; "
            "minutes LOO = sum(teammate points×minutes)/sum(teammate minutes) "
            "(weights who played more, still in points units)."
        )
    elif metric == "ppm":
        raw_ppm = pd.to_numeric(work["game_ppm"], errors="coerce")
        if norm == "team-ppm":
            work["_rate_for_loo"] = raw_ppm / work["team_game_ppm"]
            meta["x_label"] = r"Focal PPM / team PPM ($1 \approx$ team avg)"
            meta["y_label"] = rf"Teammate {loo_tag} / team PPM"
            meta["team_rate_normalize"] = (
                "team_game_ppm = sum(player points) / sum(player minutes) in box for "
                "(team_id, game_id). Focal x and teammate LOO y use player_ppm / team_game_ppm "
                "for that game (same divisor)."
            )
        else:
            work["_rate_for_loo"] = raw_ppm
            meta["x_label"] = "Focal game PPM"
            meta["y_label"] = f"Teammate {loo_tag} PPM"
            meta["team_rate_normalize"] = None
        work["game_x"] = work["_rate_for_loo"]
        meta["bpm_imputation"] = None
    elif metric == "bpm":
        if norm != "none":
            raise ValueError("--rate-normalize team-ppm is only implemented for --game-metric ppm")
        season_ppm = pd.to_numeric(work["ppm"], errors="coerce")
        season_bpm = pd.to_numeric(work["BPM"], errors="coerce")
        ratio = pd.to_numeric(work["game_ppm"], errors="coerce") / season_ppm.replace(0, np.nan)
        work["game_x"] = season_bpm * ratio
        work["_rate_for_loo"] = work["game_x"]
        meta["team_rate_normalize"] = None
        meta["x_label"] = r"Focal imputed game BPM"
        meta["y_label"] = f"Teammate {loo_tag} imputed BPM"
        meta["bpm_imputation"] = (
            "Sports-Reference BPM is player-season only. Each game uses "
            "season_bpm * (game_ppm / season_ppm) for focal player and teammates; "
            "then same-game LOO on that imputed value."
        )
        work = work.loc[np.isfinite(work["game_x"])]
    else:
        raise ValueError(f"game_metric must be ppm, points, or bpm, got {game_metric!r}")
    work = _add_loo(work, "_rate_for_loo", "loo_game_y", loo_weight=lw)
    if metric in ("ppm", "points"):
        work["game_x"] = work["_rate_for_loo"]
    work = work.drop(columns=["_rate_for_loo"], errors="ignore")
    return work, meta


def _career_box_ppm(game: pd.DataFrame) -> pd.DataFrame:
    return (
        game.groupby("athlete_id", observed=True)
        .agg(
            career_points=("points", "sum"),
            career_minutes=("minutes", "sum"),
            n_games_played=("game_id", "count"),
        )
        .reset_index()
        .assign(
            career_ppm=lambda d: pd.to_numeric(d["career_points"], errors="coerce")
            / pd.to_numeric(d["career_minutes"], errors="coerce")
        )
    )


def _position_on_last_ps(last_ps: pd.DataFrame) -> pd.DataFrame:
    """ESPN ``athlete_position_name`` on each last-PS (season, athlete, team) row."""
    from sports_pipeline import paths

    keys = last_ps[["season", "athlete_id", "team_id"]].drop_duplicates()
    keys["season"] = pd.to_numeric(keys["season"], errors="coerce").astype(int)
    key_set = set(
        zip(
            keys["season"].tolist(),
            keys["athlete_id"].astype(int).tolist(),
            keys["team_id"].astype(int).tolist(),
        )
    )
    usecols = ["season", "athlete_id", "team_id", "athlete_position_name"]
    parts: list[pd.DataFrame] = []
    for chunk in pd.read_csv(
        paths.player_box_csv(), usecols=usecols, chunksize=250_000, low_memory=False
    ):
        chunk["season"] = pd.to_numeric(chunk["season"], errors="coerce")
        chunk = chunk.loc[chunk["season"].between(SEASON_MIN, SEASON_MAX)]
        chunk = chunk.dropna(subset=["athlete_id", "team_id", "season"])
        if chunk.empty:
            continue
        chunk["athlete_id"] = chunk["athlete_id"].astype(int)
        chunk["team_id"] = chunk["team_id"].astype(int)
        chunk["season"] = chunk["season"].astype(int)
        mask = [
            (int(s), int(a), int(t)) in key_set
            for s, a, t in zip(chunk["season"], chunk["athlete_id"], chunk["team_id"])
        ]
        filt = chunk.loc[mask, usecols]
        if not filt.empty:
            parts.append(filt)
    box = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=usecols)
    pos = (
        box.drop_duplicates(["season", "athlete_id", "team_id"])
        .assign(
            position_main=lambda d: d["athlete_position_name"]
            .astype(str)
            .str.strip()
            .str.lower()
        )
        [["season", "athlete_id", "team_id", "position_main"]]
    )
    out = last_ps.merge(pos, on=["season", "athlete_id", "team_id"], how="left")
    out["position_main"] = out["position_main"].where(
        out["position_main"].isin(MAIN_POSITIONS), pd.NA
    )
    return out


def _pick_matched_career_ppm(
    last_ps: pd.DataFrame,
    game_base: pd.DataFrame,
    *,
    same_position: bool = True,
    position_filter: str | None = None,
) -> tuple[pd.Series, pd.Series, float, str | None]:
    if position_filter is not None:
        position_filter = position_filter.strip().lower()
        if position_filter not in MAIN_POSITIONS:
            raise ValueError(
                f"match-position must be one of {sorted(MAIN_POSITIONS)}, got {position_filter!r}"
            )
    career = _career_box_ppm(game_base)
    merged = _position_on_last_ps(last_ps)
    merged = merged.merge(career, on="athlete_id", how="inner")
    merged = merged.loc[merged["n_games_played"] >= MIN_CAREER_GAMES_PLAYED]
    merged = merged.loc[np.isfinite(merged["career_ppm"].astype(float))]
    if same_position:
        merged = merged.loc[merged["position_main"].notna()]
    if position_filter is not None:
        merged = merged.loc[merged["position_main"] == position_filter]
    drafted = merged.loc[pd.to_numeric(merged["Y_draft"], errors="coerce").fillna(0) == 1]
    undrafted = merged.loc[pd.to_numeric(merged["Y_draft"], errors="coerce").fillna(0) == 0]
    if drafted.empty or undrafted.empty:
        raise RuntimeError("Could not find drafted / undrafted candidates with enough games")

    best_gap = float("inf")
    best_d: pd.Series | None = None
    best_u: pd.Series | None = None
    best_pos: str | None = position_filter
    for _, dr in drafted.iterrows():
        pool = undrafted
        if same_position and position_filter is None:
            pos = str(dr["position_main"])
            pool = undrafted.loc[undrafted["position_main"] == pos]
            if pool.empty:
                continue
        u_ppm = pool["career_ppm"].to_numpy(dtype=float)
        gaps = np.abs(u_ppm - float(dr["career_ppm"]))
        j = int(np.argmin(gaps))
        gap = float(gaps[j])
        if gap < best_gap:
            best_gap = gap
            best_d = dr
            best_u = pool.iloc[j]
            if position_filter is None and same_position:
                best_pos = str(dr["position_main"])
    if best_d is None or best_u is None:
        raise RuntimeError("No drafted/undrafted pair with same main position and enough games")
    return best_d, best_u, best_gap, best_pos


PERF_GAMES_PICKERS = {
    "guard-perf-games": "guard",
    "forward-perf-games": "forward",
    "center-perf-games": "center",
}


def _pick_matched_perf_games(
    last_ps: pd.DataFrame, game_base: pd.DataFrame, *, position: str
) -> tuple[pd.Series, pd.Series, dict]:
    """Drafted vs undrafted at ``position``: match last-PS perf z and QC games; tie-break career PPM."""
    position = position.strip().lower()
    if position not in MAIN_POSITIONS:
        raise ValueError(f"position must be one of {sorted(MAIN_POSITIONS)}, got {position!r}")
    career = _career_box_ppm(game_base)
    merged = _position_on_last_ps(last_ps)
    merged = merged.merge(career, on="athlete_id", how="inner")
    merged = merged.loc[merged["n_games_played"] >= MIN_CAREER_GAMES_PLAYED]
    merged = merged.loc[merged["position_main"] == position]
    merged["perf_z"] = pd.to_numeric(merged["perf"], errors="coerce")
    merged["career_ppm"] = pd.to_numeric(merged["career_ppm"], errors="coerce")
    merged = merged.loc[np.isfinite(merged["perf_z"]) & np.isfinite(merged["career_ppm"])]
    drafted = merged.loc[pd.to_numeric(merged["Y_draft"], errors="coerce").fillna(0) == 1]
    undrafted = merged.loc[pd.to_numeric(merged["Y_draft"], errors="coerce").fillna(0) == 0]
    if drafted.empty or undrafted.empty:
        raise RuntimeError(
            f"No drafted/undrafted {position} pair with enough games"
        )

    best_score = float("inf")
    best_d: pd.Series | None = None
    best_u: pd.Series | None = None
    best_audit: dict | None = None
    for _, dr in drafted.iterrows():
        dz = np.abs(undrafted["perf_z"].to_numpy(dtype=float) - float(dr["perf_z"]))
        dn = np.abs(
            undrafted["n_games_played"].to_numpy(dtype=int) - int(dr["n_games_played"])
        )
        dppm = np.abs(undrafted["career_ppm"].to_numpy(dtype=float) - float(dr["career_ppm"]))
        score = dz + dn / 50.0 + 0.25 * dppm
        j = int(np.argmin(score))
        s = float(score[j])
        if s < best_score:
            best_score = s
            best_d = dr
            best_u = undrafted.iloc[j]
            best_audit = {
                "match_score": s,
                "perf_z_gap": float(dz[j]),
                "n_games_gap": int(dn[j]),
                "career_ppm_gap": float(dppm[j]),
            }
    assert best_d is not None and best_u is not None and best_audit is not None
    return best_d, best_u, best_audit


def _rows_for_athletes(last_ps: pd.DataFrame, athlete_ids: list[int]) -> list[pd.Series]:
    cfg = _pipeline_cfg()
    career = _career_box_ppm(_load_game_base(cfg))
    positioned = _position_on_last_ps(last_ps)
    out: list[pd.Series] = []
    for aid in athlete_ids:
        sub = positioned.loc[positioned["athlete_id"] == int(aid)]
        if sub.empty:
            raise RuntimeError(f"athlete_id {aid} not in last-PS panel")
        row = sub.iloc[0].copy()
        c = career.loc[career["athlete_id"] == int(aid)]
        if not c.empty:
            row["career_ppm"] = float(c.iloc[0]["career_ppm"])
            row["n_games_played"] = int(c.iloc[0]["n_games_played"])
        out.append(row)
    return out


def _player_games(game: pd.DataFrame, athlete_id: int) -> pd.DataFrame:
    sub = game.loc[game["athlete_id"] == int(athlete_id)].copy()
    return sub.sort_values(["season", "game_id"])


def _panel_title(name: str, row: pd.Series, role: str, n_games: int) -> str:
    pos = row.get("position_main")
    pos_s = POSITION_ABBR.get(str(pos).lower(), "") if pd.notna(pos) else ""
    c_ppm = float(row.get("career_ppm", np.nan))
    z = float(row["perf"])
    bits: list[str] = []
    if pos_s:
        bits.append(pos_s)
    if np.isfinite(c_ppm):
        bits.append(f"career PPM {c_ppm:.3f}")
    bits.append(f"last-PS $z$={z:+.2f}")
    bits.append(f"{n_games} games")
    return f"{name} — {role}\n" + " · ".join(bits)


def _figure_suptitle(
    *,
    headline: str,
    game_metric: str,
    loo_weight: str,
    rate_normalize: str,
    swap_axes: bool,
) -> str:
    loo_tag = "min-wt LOO" if loo_weight == "minutes" else "equal LOO"
    parts = [headline, game_metric.upper(), loo_tag]
    if rate_normalize == "team-ppm":
        parts.append("÷ team game PPM")
    if swap_axes:
        parts.append("focal on $y$")
    parts.append("color = season")
    return " · ".join(parts)


def _ols_y_on_x(x: np.ndarray, y: np.ndarray) -> tuple[float, float]:
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    mask = np.isfinite(x) & np.isfinite(y)
    if mask.sum() < 2:
        return float("nan"), float("nan")
    slope, intercept = np.polyfit(x[mask], y[mask], 1)
    return float(slope), float(intercept)


def _plot_pair(
    out_dir: Path,
    game: pd.DataFrame,
    left_row: pd.Series,
    right_row: pd.Series,
    *,
    axis_meta: dict,
    png_name: str,
    suptitle: str,
    left_tag: str,
    right_tag: str,
    left_subtitle: str,
    right_subtitle: str,
    swap_axes: bool = False,
) -> dict:
    from gallery_mathtext import configure_matplotlib_mathtext

    configure_matplotlib_mathtext()
    fig, axes = plt.subplots(1, 2, figsize=(11.5, 5.2), sharey=True)
    panels = [
        (left_row, left_tag, left_subtitle),
        (right_row, right_tag, right_subtitle),
    ]
    fit_stats: dict[str, dict[str, float]] = {}
    for ax, (row, tag, subtitle) in zip(axes, panels):
        aid = int(row["athlete_id"])
        pg = _player_games(game, aid)
        name = str(pg["athlete_display_name"].iloc[-1])
        focal = pg["game_x"].to_numpy(dtype=float)
        loo = pg["loo_game_y"].to_numpy(dtype=float)
        if swap_axes:
            xs, ys = loo, focal
        else:
            xs, ys = focal, loo
        slope, intercept = _ols_y_on_x(xs, ys)
        fit_stats[tag] = {
            "ols_slope": slope,
            "ols_intercept": intercept,
            "n_games": int(len(pg)),
        }
        ax.scatter(xs, ys, s=14, alpha=0.55, edgecolors="none", c=pg["season"], cmap="viridis", zorder=2)
        lim_lo = min(xs.min(), ys.min()) * 0.95
        lim_hi = max(xs.max(), ys.max()) * 1.05
        if lim_lo == lim_hi:
            lim_lo, lim_hi = lim_lo - 0.05, lim_hi + 0.05
        ax.plot([lim_lo, lim_hi], [lim_lo, lim_hi], ls="--", color="0.55", lw=0.9, zorder=0)
        if np.isfinite(slope) and np.isfinite(intercept):
            x_line = np.array([lim_lo, lim_hi], dtype=float)
            ax.plot(x_line, intercept + slope * x_line, color="#c62828", lw=2.0, zorder=3)
            ax.text(
                0.04,
                0.96,
                rf"OLS $\hat\beta$ = {slope:.3f}"
                + (
                    f"\nintercept = {intercept:.3f}"
                    if np.isfinite(intercept) and abs(intercept) <= 2.0 and abs(intercept) > 0.02
                    else ""
                ),
                transform=ax.transAxes,
                va="top",
                ha="left",
                fontsize=9,
                color="#b71c1c",
                bbox=dict(boxstyle="round,pad=0.25", facecolor="white", alpha=0.85, edgecolor="0.8"),
            )
        ax.set_xlim(lim_lo, lim_hi)
        ax.set_ylim(lim_lo, lim_hi)
        xlab = axis_meta["x_label"] if not swap_axes else axis_meta["y_label"]
        ax.set_xlabel(xlab)
        ax.set_aspect("equal", adjustable="box")
        ax.grid(alpha=0.25, lw=0.5)
        ax.set_title(
            _panel_title(name, row, subtitle, len(pg)),
            fontsize=9.5,
            loc="left",
        )
    ylab = axis_meta["y_label"] if not swap_axes else axis_meta["x_label"]
    axes[0].set_ylabel(ylab)
    fig.suptitle(suptitle, fontsize=10, y=1.02, ha="center")
    fig.tight_layout()
    png = out_dir / png_name
    fig.savefig(png, dpi=200, bbox_inches="tight", facecolor="white")
    plt.close(fig)

    for row, tag in [(left_row, left_tag), (right_row, right_tag)]:
        aid = int(row["athlete_id"])
        _player_games(game, aid).to_csv(out_dir / f"game_level_{tag}_{aid}.csv", index=False)

    def _player_meta(row: pd.Series, tag: str) -> dict:
        aid = int(row["athlete_id"])
        meta = {
            "athlete_id": aid,
            "last_ps_perf_z": float(row["perf"]),
            "Y_draft": int(row["Y_draft"]),
            "n_games_in_scatter": int(len(_player_games(game, aid))),
            "season": int(row["season"]),
            **fit_stats.get(tag, {}),
        }
        if "career_ppm" in row.index and pd.notna(row["career_ppm"]):
            meta["career_ppm"] = float(row["career_ppm"])
        if "position_main" in row.index and pd.notna(row.get("position_main")):
            meta["position_main"] = str(row["position_main"])
        return meta

    if swap_axes:
        ols_spec = (
            "game_x = intercept + slope * loo_game_y (OLS unweighted on games; axes swapped)"
        )
    else:
        ols_spec = "loo_game_y = intercept + slope * game_x (OLS unweighted on games)"
    return {
        "left": _player_meta(left_row, left_tag),
        "right": _player_meta(right_row, right_tag),
        "ols_spec": ols_spec,
        "swap_axes": swap_axes,
        "png": str(png.relative_to(REPO)),
        **axis_meta,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument(
        "--game-metric",
        choices=("ppm", "points", "bpm"),
        default="ppm",
        help="Game-level x/y: ppm, raw points, or imputed bpm.",
    )
    parser.add_argument(
        "--min-focal-minutes",
        type=float,
        default=0.0,
        help="Drop focal rows with game minutes below this (0 = only minutes>0 cohort).",
    )
    parser.add_argument(
        "--athlete-ids",
        type=int,
        nargs=2,
        metavar=("LEFT", "RIGHT"),
        help="Fixed pair (e.g. 51383 4065805 for Marshall / Howard).",
    )
    parser.add_argument(
        "--loo-weight",
        choices=("equal", "minutes"),
        default="equal",
        help="Teammate LOO aggregation: equal count vs minutes-weighted.",
    )
    parser.add_argument(
        "--match-position",
        choices=tuple(sorted(MAIN_POSITIONS)),
        default=None,
        help="With career-ppm picker: restrict position (else best |Δ career PPM| over G/F/C).",
    )
    parser.add_argument(
        "--picker",
        choices=("career-ppm", "guard-perf-games", "forward-perf-games", "center-perf-games"),
        default="career-ppm",
        help="*-perf-games: drafted vs undrafted at position; match perf z + game count (+ career PPM).",
    )
    parser.add_argument(
        "--rate-normalize",
        choices=("none", "team-ppm"),
        default="none",
        help="Divide game (and LOO teammate) rates by team sum(points)/sum(minutes) that game.",
    )
    parser.add_argument(
        "--swap-axes",
        action="store_true",
        help="Plot LOO teammate rate on x and focal rate on y (OLS: focal on LOO).",
    )
    args = parser.parse_args()
    if not args.run:
        parser.error("pass --run")

    cfg = _pipeline_cfg()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    last_ps = _filtered_panel(last_ps_only=True)
    panel_all = _filtered_panel(last_ps_only=False)
    game_base = _load_game_base(cfg)
    game, axis_meta = _prepare_game_axes(
        game_base,
        panel_all,
        game_metric=args.game_metric,
        loo_weight=args.loo_weight,
        rate_normalize=args.rate_normalize,
        min_focal_minutes=args.min_focal_minutes,
    )
    loo_slug = "minwt" if args.loo_weight == "minutes" else "equalwt"
    norm_slug = "teamnorm" if args.rate_normalize == "team-ppm" else ""
    swap_slug = "swxy" if args.swap_axes else ""
    min_fm_slug = (
        f"minfocal{int(args.min_focal_minutes)}"
        if float(args.min_focal_minutes) > 0
        else ""
    )

    if args.athlete_ids:
        rows = _rows_for_athletes(last_ps, list(args.athlete_ids))
        left_row, right_row = rows[0], rows[1]
        meta_extra = {"picker": f"fixed athlete_ids {list(args.athlete_ids)}"}
        left_sub, right_sub = "Panel left", "Panel right"
        if args.athlete_ids == list(MARSHALL_HOWARD_IDS):
            left_sub, right_sub = "Drafted", "Not drafted"
        base = (
            "marshall_howard"
            if args.athlete_ids == list(MARSHALL_HOWARD_IDS)
            else "pair"
        )
        mid = "".join(
            p + "_"
            for p in (norm_slug, swap_slug, min_fm_slug, loo_slug)
            if p
        )
        png_name = f"game_{args.game_metric}_vs_loo_{args.game_metric}_{base}_{mid}_scatter.png"
        suptitle = _figure_suptitle(
            headline="Marshall vs Howard",
            game_metric=args.game_metric,
            loo_weight=args.loo_weight,
            rate_normalize=args.rate_normalize,
            swap_axes=args.swap_axes,
        )
        left_tag, right_tag = "player_left", "player_right"
        if args.athlete_ids == list(MARSHALL_HOWARD_IDS):
            left_tag, right_tag = "marshall_drafted", "howard_undrafted"
        career_gap = None
    else:
        if args.picker in PERF_GAMES_PICKERS:
            pos = PERF_GAMES_PICKERS[args.picker]
            if args.match_position is not None and args.match_position != pos:
                parser.error(f"{args.picker} requires --match-position {pos} or omit it")
            left_row, right_row, pick_audit = _pick_matched_perf_games(
                last_ps, game_base, position=pos
            )
            meta_extra = {
                "picker": f"{pos} perf-z + game count (+ career PPM) drafted vs undrafted",
                "position_main": pos,
                **pick_audit,
            }
            pos_slug = f"{pos}_perfgames"
            headline = (
                f"{pos.title()} · matched perf $z$ (|Δ|={pick_audit['perf_z_gap']:.4f}) "
                f"· |Δ games|={pick_audit['n_games_gap']}"
            )
        else:
            left_row, right_row, career_gap, match_pos = _pick_matched_career_ppm(
                last_ps,
                game_base,
                same_position=True,
                position_filter=args.match_position,
            )
            meta_extra = {
                "picker": "min |Δ career PPM| among drafted/undrafted with same position_main",
                "career_ppm_gap": career_gap,
                "position_main": match_pos,
                "match_position_arg": args.match_position,
            }
            pos_slug = match_pos or "pos"
            headline = (
                f"{str(match_pos).title()} · matched career PPM "
                f"(|Δ|={career_gap:.4f})"
            )
        left_sub, right_sub = "Drafted", "Not drafted"
        mid = "".join(
            p + "_"
            for p in (norm_slug, swap_slug, min_fm_slug, loo_slug)
            if p
        )
        stem = "matched_ppm" if args.picker == "career-ppm" else "matched"
        png_name = (
            f"game_{args.game_metric}_vs_loo_{args.game_metric}_{stem}_{pos_slug}_{mid}_scatter.png"
        )
        suptitle = _figure_suptitle(
            headline=headline,
            game_metric=args.game_metric,
            loo_weight=args.loo_weight,
            rate_normalize=args.rate_normalize,
            swap_axes=args.swap_axes,
        )
        left_tag, right_tag = "drafted_match", "undrafted_match"

    plot_meta = _plot_pair(
        OUT_DIR,
        game,
        left_row,
        right_row,
        axis_meta=axis_meta,
        png_name=png_name,
        suptitle=suptitle,
        left_tag=left_tag,
        right_tag=right_tag,
        left_subtitle=left_sub,
        right_subtitle=right_sub,
        swap_axes=args.swap_axes,
    )
    manifest = {
        **meta_extra,
        **plot_meta,
        "cohort": f"{SEASON_MIN}-{SEASON_MAX} box QC mg{MIN_TEAM_SEASON_GAMES}",
        "min_focal_minutes": float(args.min_focal_minutes),
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
    }
    manifest_path = OUT_DIR / f"manifest_{png_name.replace('.png', '')}.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()