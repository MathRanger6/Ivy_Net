#!/usr/bin/env python3
"""Ch.3 position × draft-status distribution matrix (3×3 composites).

Systematic exploration outputs (raw PPM for pooled metrics only):

**Final college season (last-ps athletes)**
  - Pooled raw season PPM (one row per player; sum pts / sum mins that season)
  - Per-game PPM, points, minutes (minutes > 0; games in that final season only)

**All played games in 2009–2021 window (same athletes)**
  - Career-pooled raw PPM (one row per player; sum pts / sum mins over played games)
  - Per-game PPM, points, minutes (minutes > 0)

Per-game rows use ESPN position on that (season, athlete_id, team_id).
Player-level pooled rows use position on the last-ps panel row.

  python sports/scripts/ch3_position_distribution_matrix.py --run
"""

from __future__ import annotations

import argparse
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

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = Path(__file__).resolve().parent
SPORTS = REPO / "sports"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SPORTS))

from ch3_game_stats_by_position_comparison import (  # noqa: E402
    SEASON_MAX,
    SEASON_MIN,
    _attach_positions_games,
    _filter_final_season_games,
    _load_played_games,
    _plot_composite_3x3_games,
    _write_scope_outputs,
)
from ch3_ppm_by_position_comparison import (  # noqa: E402
    BOX_REL,
    CANONICAL_MEMBERSHIP_REL,
    _attach_positions,
    _plot_composite_3x3,
    _verify_membership,
    build_canonical_panel,
    sha256_file,
)

STEM = "EXPLOR_20261210_position_distribution_matrix"
OUT_DIR = (
    REPO
    / "5-Manuscript/03_Data_and_Empirics/notes/outputs/20261210_EXPLOR_position_distribution_matrix"
)

GAME_METRICS = (
    (
        "per_game_ppm",
        "game_ppm",
        "Per-game PPM (played games)",
        "Game points per minute (minutes > 0)",
        0.05,
    ),
    (
        "per_game_points",
        "game_points",
        "Per-game points (played games)",
        "Game points (minutes > 0)",
        1.0,
    ),
    (
        "per_game_minutes",
        "game_minutes",
        "Per-game minutes (played games)",
        "Game minutes (minutes > 0)",
        2.0,
    ),
)


def _add_game_ppm(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["game_ppm"] = pd.to_numeric(out["game_points"], errors="coerce") / pd.to_numeric(
        out["game_minutes"], errors="coerce"
    )
    return out.loc[np.isfinite(out["game_ppm"]) & (out["game_ppm"] >= 0)]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    args = parser.parse_args()
    if not args.run:
        parser.error("pass --run")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    box_path = REPO / BOX_REL
    spec, cfg, panel = build_canonical_panel()
    panel = panel.copy()
    panel["ppm_raw"] = pd.to_numeric(panel["ppm"], errors="coerce")

    athlete_ids = set(pd.to_numeric(panel["athlete_id"], errors="coerce").dropna().astype(int))
    y_map = (
        panel.groupby("athlete_id", observed=True)["Y_draft"]
        .max()
        .pipe(lambda s: pd.to_numeric(s, errors="coerce").fillna(0).astype(int))
    )

    games = _load_played_games(cfg, athlete_ids)
    games["Y_draft"] = games["athlete_id"].map(y_map).fillna(0).astype(int)
    games = _add_game_ppm(games)

    work_all = _add_game_ppm(_attach_positions_games(games, box_path)[0])
    work_final = _add_game_ppm(
        _attach_positions_games(_filter_final_season_games(games, panel), box_path)[0]
    )

    players_fs, pos_audit_fs = _attach_positions(panel, box_path)
    players_fs = players_fs.copy()
    players_fs["ppm_raw"] = pd.to_numeric(players_fs["ppm"], errors="coerce")

    agg = (
        games.groupby("athlete_id", observed=True)
        .agg(game_points=("game_points", "sum"), game_minutes=("game_minutes", "sum"))
        .reset_index()
    )
    agg["career_ppm_pooled"] = agg["game_points"] / agg["game_minutes"]
    players_career = players_fs.merge(agg[["athlete_id", "career_ppm_pooled"]], on="athlete_id")

    membership_audit = _verify_membership(panel, REPO / CANONICAL_MEMBERSHIP_REL)
    # --- A1 Final season pooled raw PPM (player-level) ---
    png = OUT_DIR / f"{STEM}_A1_final_season_pooled_raw_ppm_composite_3x3.png"
    non_main = int(players_fs["position_non_main"].notna().sum())
    _plot_composite_3x3(
        players_fs,
        value_col="ppm_raw",
        scale_title="Final season · pooled raw PPM (sum pts ÷ sum mins)",
        x_label="Season points per minute (raw)",
        bin_width=0.025,
        out_path=png,
        footer_line=(
            f"One row per athlete (last-ps) · final college season · mg10 · min20 · "
            f"{non_main:,} hybrid/unavailable excluded"
        ),
    )
    # --- B4 Career-window pooled raw PPM (player-level) ---
    png = OUT_DIR / f"{STEM}_B4_career_window_pooled_raw_ppm_composite_3x3.png"
    non_main_c = int(players_career["position_non_main"].notna().sum())
    _plot_composite_3x3(
        players_career,
        value_col="career_ppm_pooled",
        scale_title="Career window · pooled raw PPM (played games 2009–2021)",
        x_label="Points per minute (sum pts ÷ sum mins over played games)",
        bin_width=0.025,
        out_path=png,
        footer_line=(
            f"One row per athlete · all played games in window · position from last-ps row · "
            f"{non_main_c:,} hybrid/unavailable excluded"
        ),
    )
    # --- Per-game scopes (reuse writer with custom OUT_DIR via monkeypatch) ---
    import ch3_game_stats_by_position_comparison as gmod

    old_out = gmod.OUT_DIR
    old_stem = gmod.STEM
    gmod.OUT_DIR = OUT_DIR
    gmod.STEM = STEM

    nm_all = int(work_all["position_non_main"].notna().sum())
    nm_fin = int(work_final["position_non_main"].notna().sum())

    # Final season per-game: A2 A3 A4
    _write_scope_outputs(
        work_final,
        scope_key="final_season_per_game",
        file_tag="A_final_season_per_game",
        footer_line=(
            f"A2–A4 · Final season played games only · ESPN position per game · "
            f"min>0 · {nm_fin:,} hybrid/unavailable excluded"
        ),
        metrics=GAME_METRICS,
    )
    # Career per-game: B1 B2 B3
    _write_scope_outputs(
        work_all,
        scope_key="career_window_per_game",
        file_tag="B_career_window_per_game",
        footer_line=(
            f"B1–B3 · All played games 2009–2021 · ESPN position per game · "
            f"min>0 · {nm_all:,} hybrid/unavailable excluded"
        ),
        metrics=GAME_METRICS,
    )

    gmod.OUT_DIR = old_out
    gmod.STEM = old_stem

    # Rename files to clearer A/B labels
    renames = [
        ("A_final_season_per_game_per_game_ppm", "A2_final_season_per_game_ppm"),
        ("A_final_season_per_game_per_game_points", "A3_final_season_per_game_points"),
        ("A_final_season_per_game_per_game_minutes", "A4_final_season_per_game_minutes"),
        ("B_career_window_per_game_per_game_ppm", "B1_career_window_per_game_ppm"),
        ("B_career_window_per_game_per_game_points", "B2_career_window_per_game_points"),
        ("B_career_window_per_game_per_game_minutes", "B3_career_window_per_game_minutes"),
    ]
    for old_mid, new_mid in renames:
        for f in OUT_DIR.glob(f"*{old_mid}*"):
            f.rename(OUT_DIR / f.name.replace(old_mid, new_mid))

    manifest_outputs = [
        {"path": str(p.relative_to(REPO)), "sha256": sha256_file(p)}
        for p in sorted(OUT_DIR.glob(f"{STEM}_*.png"))
    ]

    manifest = {
        "stem": STEM,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "reproduce_command": "python sports/scripts/ch3_position_distribution_matrix.py --run",
        "pooled_ppm_scale": "raw only (no within-season z in this bundle)",
        "cohort": {
            "season_min": SEASON_MIN,
            "season_max": SEASON_MAX,
            "n_athletes_last_ps": len(athlete_ids),
            "n_game_rows_career": int(len(work_all)),
            "n_game_rows_final_season": int(len(work_final)),
        },
        "cohort_verification": membership_audit,
        "position_rules": {
            "player_level_pooled": "last-ps (season, team_id) ESPN label",
            "per_game": "ESPN label on each game row",
        },
        "panel_map": {
            "A1": "final_season_pooled_raw_ppm",
            "A2": "final_season_per_game_ppm",
            "A3": "final_season_per_game_points",
            "A4": "final_season_per_game_minutes",
            "B1": "career_window_per_game_ppm",
            "B2": "career_window_per_game_points",
            "B3": "career_window_per_game_minutes",
            "B4": "career_window_pooled_raw_ppm",
        },
        "software": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "matplotlib": matplotlib.__version__,
            "scipy": scipy.__version__,
        },
        "outputs": manifest_outputs,
    }
    (OUT_DIR / f"{STEM}_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(f"Wrote {OUT_DIR} ({len(manifest_outputs)} PNGs, manifest)")


if __name__ == "__main__":
    main()