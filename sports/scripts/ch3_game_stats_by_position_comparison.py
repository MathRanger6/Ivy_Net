#!/usr/bin/env python3
"""Game-level points and minutes distributions by position (3×3 matrix).

Same layout as ``ch3_ppm_by_position_comparison.py`` composite:
  rows = guard / forward / center
  columns = all / recorded draft match / no draft match

Unit of observation: **player-game** rows with **minutes > 0** (played games only).
Cohort: athletes in the Ch.3 canonical **last-ps** spine (2009–2021, mg10, min20 season
minutes, ever Y_draft). Team-seasons must pass ESPN box QC (mg10) like Pass A.

Does not edit existing memos. Outputs under notes/outputs/20261210_ch3_game_stats_by_position/.

  python sports/scripts/ch3_game_stats_by_position_comparison.py --run
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy
from scipy import stats

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = Path(__file__).resolve().parent
SPORTS = REPO / "sports"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SPORTS))

from ch3_ppm_by_position_comparison import (  # noqa: E402
    BOX_REL,
    CANONICAL_MEMBERSHIP_REL,
    MAIN_POSITIONS,
    PALETTE,
    STATUS_GROUPS,
    _group_mask,
    _pairwise_table,
    _summarize,
    _verify_membership,
    build_canonical_panel,
    sha256_file,
)

STEM = "CH3_20261210_game_stats_by_position"
OUT_DIR = (
    REPO
    / "5-Manuscript/03_Data_and_Empirics/notes/outputs/20261210_ch3_game_stats_by_position"
)

SEASON_MIN = 2009
SEASON_MAX = 2021


def _load_played_games(cfg, athlete_ids: set[int]) -> pd.DataFrame:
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
    parts: list[pd.DataFrame] = []
    for chunk in pd.read_csv(box_path, usecols=usecols, chunksize=400_000, low_memory=False):
        chunk["athlete_id"] = pd.to_numeric(chunk["athlete_id"], errors="coerce")
        chunk = chunk.loc[chunk["athlete_id"].isin(athlete_ids)]
        if chunk.empty:
            continue
        parts.append(chunk)
    if not parts:
        return pd.DataFrame(columns=usecols)
    df = pd.concat(parts, ignore_index=True)
    for c in ["season", "team_id", "minutes", "points"]:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    df = df.dropna(subset=["athlete_id", "season", "team_id", "game_id"])
    df["athlete_id"] = df["athlete_id"].astype(int)
    df["season"] = df["season"].astype(int)
    df = df.loc[(df["season"] >= SEASON_MIN) & (df["season"] <= SEASON_MAX)]
    df, _qc = panel_rebuild._apply_box_qc(df, cfg)
    df = df.loc[pd.to_numeric(df["minutes"], errors="coerce").fillna(0) > 0].copy()
    df["game_minutes"] = pd.to_numeric(df["minutes"], errors="coerce")
    df["game_points"] = pd.to_numeric(df["points"], errors="coerce")
    return df.loc[np.isfinite(df["game_minutes"]) & np.isfinite(df["game_points"])]


def _attach_positions_games(games: pd.DataFrame, box_path: Path) -> tuple[pd.DataFrame, dict]:
    """Map ESPN position labels onto each game row (many-to-one on team-season keys)."""
    keys = games[["season", "athlete_id", "team_id"]].drop_duplicates()
    keys["season"] = pd.to_numeric(keys["season"], errors="coerce").astype(int)
    seasons = sorted(keys["season"].unique().tolist())
    key_set = set(
        zip(
            keys["season"].tolist(),
            keys["athlete_id"].astype(int).tolist(),
            keys["team_id"].astype(int).tolist(),
        )
    )
    usecols = ["season", "athlete_id", "team_id", "athlete_position_name"]
    parts: list[pd.DataFrame] = []
    for chunk in pd.read_csv(box_path, usecols=usecols, chunksize=250_000, low_memory=False):
        chunk["season"] = pd.to_numeric(chunk["season"], errors="coerce")
        chunk = chunk.loc[chunk["season"].isin(seasons)]
        if chunk.empty:
            continue
        chunk = chunk.dropna(subset=["athlete_id", "team_id", "season"])
        chunk["athlete_id"] = chunk["athlete_id"].astype(int)
        chunk["team_id"] = chunk["team_id"].astype(int)
        chunk["season"] = chunk["season"].astype(int)
        mask = [
            (int(s), int(a), int(t)) in key_set
            for s, a, t in zip(chunk["season"], chunk["athlete_id"], chunk["team_id"])
        ]
        filt = chunk.loc[mask, usecols].copy()
        if not filt.empty:
            parts.append(filt)
    box = pd.concat(parts, ignore_index=True) if parts else pd.DataFrame(columns=usecols)
    box["source_position"] = (
        box["athlete_position_name"].astype("string").str.strip().str.lower()
    )
    n_unique = box.groupby(["season", "athlete_id", "team_id"])["source_position"].nunique(
        dropna=True
    )
    pos_one = box.drop_duplicates(["season", "athlete_id", "team_id"])[
        ["season", "athlete_id", "team_id", "source_position"]
    ]
    work = games.merge(
        pos_one,
        on=["season", "athlete_id", "team_id"],
        how="left",
        validate="many_to_one",
    )
    main_set = set(MAIN_POSITIONS)
    work["position_main"] = np.where(
        work["source_position"].isin(main_set), work["source_position"], pd.NA
    )
    work["position_non_main"] = np.where(
        work["source_position"].notna() & ~work["source_position"].isin(main_set),
        work["source_position"],
        pd.NA,
    )
    audit = {
        "position_source": "athlete_position_name per (season, athlete_id, team_id)",
        "n_game_rows": int(len(games)),
        "n_with_position_label": int(work["source_position"].notna().sum()),
        "n_inconsistent_ps_keys": int((n_unique > 1).sum()),
    }
    return work, audit


def _histogram_bin_edges(
    frame: pd.DataFrame,
    value_col: str,
    bin_width: float,
) -> np.ndarray:
    values = pd.to_numeric(frame[value_col], errors="coerce")
    v_finite = values[np.isfinite(values)]
    if len(v_finite) == 0:
        raise ValueError(f"No finite values for {value_col}")
    lo = float(max(0.0, np.min(v_finite)))
    hi = float(np.percentile(v_finite, 99.9))
    if value_col == "game_minutes":
        hi = max(hi, 40.0)
    return np.arange(lo, hi + 2 * bin_width, bin_width)


def _filter_final_season_games(games: pd.DataFrame, panel: pd.DataFrame) -> pd.DataFrame:
    last = (
        panel[["athlete_id", "season"]]
        .drop_duplicates()
        .rename(columns={"season": "final_season"})
    )
    merged = games.merge(last, on="athlete_id", how="inner")
    return merged.loc[merged["season"] == merged["final_season"]].drop(columns=["final_season"])


def _plot_composite_3x3_games(
    frame: pd.DataFrame,
    *,
    value_col: str,
    scale_title: str,
    x_label: str,
    bin_width: float,
    out_path: Path,
    footer_line: str | None = None,
) -> None:
    """Rows = position; columns = draft-status groups; unit = game appearances."""
    bins = _histogram_bin_edges(frame, value_col, bin_width)
    col_titles = {
        "all": "All played games",
        "drafted": "Recorded draft match",
        "no_draft_match": "No recorded draft match",
    }
    fig, axes = plt.subplots(3, 3, figsize=(14.2, 10.8), sharex=True, sharey=True)
    for col_idx, (status_key, _status_label) in enumerate(STATUS_GROUPS):
        sub = frame.loc[_group_mask(frame, status_key)]
        for row_idx, position in enumerate(MAIN_POSITIONS):
            ax = axes[row_idx, col_idx]
            group = pd.to_numeric(
                sub.loc[sub["position_main"].eq(position), value_col], errors="coerce"
            ).dropna()
            if len(group) == 0:
                ax.text(0.5, 0.5, "n = 0", ha="center", va="center", transform=ax.transAxes)
            else:
                weights = np.full(len(group), 100.0 / len(group))
                ax.hist(
                    group,
                    bins=bins,
                    weights=weights,
                    color=PALETTE[position],
                    edgecolor="white",
                    linewidth=0.2,
                )
                med = float(group.median())
                ax.axvline(med, color="#292929", linestyle="--", linewidth=1.1)
                ax.text(
                    0.97,
                    0.90,
                    f"n={len(group):,}\nmed={med:.2f}",
                    transform=ax.transAxes,
                    ha="right",
                    va="top",
                    fontsize=8,
                    bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85},
                )
            if row_idx == 0:
                ax.set_title(col_titles[status_key], fontsize=11, pad=8)
            if col_idx == 0:
                ax.set_ylabel(
                    f"{position.title()}\n% of games\nper {bin_width:g} bin",
                    fontsize=9,
                )
            ax.grid(axis="y", alpha=0.2)
            ax.set_axisbelow(True)
    for ax in axes[-1, :]:
        ax.set_xlabel(x_label)
    for ax in axes[:, :].flat:
        ax.set_xlim(bins[0], bins[-1])
    non_main = int(frame["position_non_main"].notna().sum())
    fig.suptitle(
        f"Ch.3 canonical athletes · {scale_title}\n"
        "Rows: position · Columns: draft-record status · one row per played game",
        fontsize=14,
        y=0.98,
    )
    default_footer = (
        f"2009–2021 · canonical athletes · all played games in window · mg10 · "
        f"min20 (season) · minutes>0 · {non_main:,} hybrid/unavailable game-rows excluded"
    )
    fig.text(
        0.5,
        0.01,
        footer_line or default_footer,
        ha="center",
        fontsize=9,
        color="#555555",
    )
    fig.tight_layout(rect=(0, 0.03, 1, 0.94))
    fig.savefig(out_path, dpi=200, facecolor="white")
    plt.close(fig)


def _write_scope_outputs(
    work: pd.DataFrame,
    *,
    scope_key: str,
    file_tag: str,
    footer_line: str,
    metrics: tuple,
) -> list[dict]:
    group_rows: list[dict] = []
    for status_key, status_label in STATUS_GROUPS:
        sub = work.loc[_group_mask(work, status_key)]
        for position in MAIN_POSITIONS:
            chunk = sub.loc[sub["position_main"].eq(position)]
            for scale_slug, col, _title, _xl, _bw in metrics:
                stats_row = _summarize(chunk[col])
                group_rows.append(
                    {
                        "scope": scope_key,
                        "status_group": status_key,
                        "status_label": status_label,
                        "position": position,
                        "scale": scale_slug,
                        **stats_row,
                    }
                )

    pair_rows: list[dict] = []
    for status_key, status_label in STATUS_GROUPS:
        for scale_slug, col, _title, _xl, _bw in metrics:
            pair_rows.extend(
                _pairwise_table(
                    work,
                    value_col=col,
                    scale_label=f"{scope_key}_{scale_slug}",
                    status_key=status_key,
                    status_label=status_label,
                )
            )

    group_csv = OUT_DIR / f"{STEM}_{file_tag}_group_summary.csv"
    pair_csv = OUT_DIR / f"{STEM}_{file_tag}_pairwise_distances.csv"
    pd.DataFrame(group_rows).to_csv(group_csv, index=False)
    pd.DataFrame(pair_rows).to_csv(pair_csv, index=False)

    plot_manifest: list[dict] = []
    for scale_slug, col, scale_title, x_label, bw in metrics:
        composite = OUT_DIR / f"{STEM}_{scale_slug}_{file_tag}_composite_3x3.png"
        _plot_composite_3x3_games(
            work,
            value_col=col,
            scale_title=scale_title,
            x_label=x_label,
            bin_width=bw,
            out_path=composite,
            footer_line=footer_line,
        )
        plot_manifest.append(
            {"path": str(composite.relative_to(REPO)), "sha256": sha256_file(composite)}
        )
    plot_manifest.append(
        {
            "path": str(group_csv.relative_to(REPO)),
            "sha256": sha256_file(group_csv),
        }
    )
    plot_manifest.append(
        {
            "path": str(pair_csv.relative_to(REPO)),
            "sha256": sha256_file(pair_csv),
        }
    )
    return plot_manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if not args.run:
        parser.error("pass --run")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    spec, cfg, panel = build_canonical_panel()
    athlete_ids = set(pd.to_numeric(panel["athlete_id"], errors="coerce").dropna().astype(int))
    y_map = (
        panel.groupby("athlete_id", observed=True)["Y_draft"]
        .max()
        .pipe(lambda s: pd.to_numeric(s, errors="coerce").fillna(0).astype(int))
    )

    games = _load_played_games(cfg, athlete_ids)
    games["Y_draft"] = games["athlete_id"].map(y_map).fillna(0).astype(int)

    box_path = REPO / BOX_REL
    work_all, position_audit = _attach_positions_games(games, box_path)
    work_final, _ = _attach_positions_games(_filter_final_season_games(games, panel), box_path)
    membership_audit = _verify_membership(panel, REPO / CANONICAL_MEMBERSHIP_REL)

    metrics = (
        (
            "game_points",
            "game_points",
            "Points per played game",
            "Game points (minutes > 0)",
            1.0,
        ),
        (
            "game_minutes",
            "game_minutes",
            "Minutes per played game",
            "Game minutes (minutes > 0)",
            2.0,
        ),
    )

    non_main_all = int(work_all["position_non_main"].notna().sum())
    non_main_final = int(work_final["position_non_main"].notna().sum())

    plot_manifest: list[dict] = []
    plot_manifest.extend(
        _write_scope_outputs(
            work_all,
            scope_key="career_games_in_window",
            file_tag="career_games",
            footer_line=(
                f"2009–2021 · canonical athletes · all played games in window · mg10 · "
                f"min20 (season) · minutes>0 · {non_main_all:,} hybrid/unavailable excluded"
            ),
            metrics=metrics,
        )
    )
    plot_manifest.extend(
        _write_scope_outputs(
            work_final,
            scope_key="final_season_games_only",
            file_tag="final_season",
            footer_line=(
                f"Final college season only · played games in athlete's last-ps season · "
                f"mg10 · min20 (season) · minutes>0 · {non_main_final:,} hybrid/unavailable excluded"
            ),
            metrics=metrics,
        )
    )

    # Legacy filenames (career scope) for backward compatibility
    for scale_slug, _col, _scale_title, _x_label, _bw in metrics:
        legacy = OUT_DIR / f"{STEM}_{scale_slug}_composite_3x3.png"
        target = OUT_DIR / f"{STEM}_{scale_slug}_career_games_composite_3x3.png"
        if target.is_file():
            legacy.write_bytes(target.read_bytes())

    manifest = {
        "stem": STEM,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "reproduce_command": (
            "python sports/scripts/ch3_game_stats_by_position_comparison.py --run"
        ),
        "unit_of_observation": "player-game row with minutes > 0",
        "scopes": {
            "career_games_in_window": {
                "n_game_rows": int(len(work_all)),
                "n_main_position_rows": int(work_all["position_main"].notna().sum()),
            },
            "final_season_games_only": {
                "n_game_rows": int(len(work_final)),
                "n_main_position_rows": int(work_final["position_main"].notna().sum()),
            },
        },
        "n_canonical_athletes": len(athlete_ids),
        "pass_a_hero_spec": {
            "season_min": SEASON_MIN,
            "season_max": SEASON_MAX,
            "panel_rows": spec.panel_rows,
            "y_draft_mode": spec.y_draft_mode,
            "min_minutes": spec.min_minutes,
            "min_team_season_games": spec.min_team_season_games,
        },
        "cohort_verification": membership_audit,
        "position_attachment": position_audit,
        "software": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "matplotlib": matplotlib.__version__,
            "scipy": scipy.__version__,
        },
        "outputs": plot_manifest,
    }
    manifest_path = OUT_DIR / f"{STEM}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Wrote {OUT_DIR}")
    print(
        f"Game rows · career: {len(work_all):,} · final season: {len(work_final):,} · "
        f"athletes: {len(athlete_ids):,}"
    )


if __name__ == "__main__":
    main()