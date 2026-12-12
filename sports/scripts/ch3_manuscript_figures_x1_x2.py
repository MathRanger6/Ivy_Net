#!/usr/bin/env python3
"""Ch.3 manuscript Figures X.1 (own performance EW10) and X.2 (poolq LOO EW10).

Both use 10 equal-width bins and :func:`build_hero_single_panel` styling (Blues bars,
rotated midpoints, footer band). X.1 bins season-standardized PPM; X.2 bins poolq_loo.

Does not overwrite jazz_night locked PNGs or canonical pass_a filenames unless
``--output-root`` points there.

Run (repo root):
  /opt/anaconda3/bin/python3 sports/scripts/ch3_manuscript_figures_x1_x2.py --run
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = Path(__file__).resolve().parent
SPORTS = REPO / "sports"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(SPORTS))

from pd20_22_campaign_window import CampaignWindow, set_current_window

ABILITY_BINS = 10
ABILITY_BINNING = "equal_width"
ROSTER_BINS = 10
ROSTER_BINNING = "equal_width"
# Tall linear panels: more vertical axes inches + capped ymax (not log) for mid-bin geometry.
MANUSCRIPT_FIGSIZE = (10.5, 12.5)
X1_Y_DISPLAY_MAX = 0.22
X1_Y_TICK_STEP = 0.025
X2_Y_DISPLAY_MAX = 0.055
X2_Y_TICK_STEP = 0.005
DEFAULT_OUT = (
    REPO / "5-Manuscript/03_Data_and_Empirics/figures/ch3_manuscript_figure_build"
)


def _canonical_spec(*, n_bins: int, poolq_binning: str) -> object:
    from pass_a_empirical_bundle import PassAHeroSpec

    return PassAHeroSpec(
        n_bins=int(n_bins),
        poolq_binning=str(poolq_binning),
        min_minutes=20.0,
        winsor_lo=0.01,
        winsor_hi=0.99,
        output_tag=None,
        perf_metric="ppm",
        y_draft_mode="ever",
        min_team_season_games=10,
        dft=False,
        panel_rows="last-ps",
        roster_x="poolq_loo",
    )


def build_pair(
    out_dir: Path,
    *,
    ability_bins: int = ABILITY_BINS,
    x1_only: bool = False,
    figsize: tuple[float, float] = MANUSCRIPT_FIGSIZE,
    y_scale: str = "linear",
    x1_y_max: float | None = X1_Y_DISPLAY_MAX,
    x2_y_max: float | None = X2_Y_DISPLAY_MAX,
    log_y_ceiling: float | None = None,
) -> dict:
    import pandas as pd

    from pass_a_empirical_bundle import (
        _attach_roster_pressure_x,
        _hero_provenance,
        ability_ventile_table,
        activate_hero_spec,
        build_hero_single_panel,
        build_manuscript_style_ability_panel,
        roster_ventile_table,
        run_layer_a_lpm,
        _prepare_hero_panel,
    )

    set_current_window(CampaignWindow(season_min=2009, season_max=2021, auto_suffix="_9_21"))
    out_dir.mkdir(parents=True, exist_ok=True)

    spec = _canonical_spec(n_bins=ROSTER_BINS, poolq_binning=ROSTER_BINNING)
    activate_hero_spec(spec)
    _cfg, use = _prepare_hero_panel()
    use = _attach_roster_pressure_x(use, spec)
    n_rows = int(len(use))
    n_drafts = int(pd.to_numeric(use["Y_draft"], errors="coerce").fillna(0).sum())

    n_ab = int(ability_bins)
    ability = ability_ventile_table(use, n_ab, binning=ABILITY_BINNING)
    ability.to_csv(
        out_dir / f"Ch3_Figure_X1_binned_draft_rate_ability_ew{n_ab}.csv",
        index=False,
    )

    coef = run_layer_a_lpm(out_dir, use)
    prov = _hero_provenance(n_rows=n_rows, n_drafts=n_drafts)

    scale = str(y_scale).strip().lower()
    suffix = "_logy" if scale == "log" else ""
    x1_png = f"Ch3_Figure_X1_own_performance_ew{n_ab}{suffix}_hero_style.png"

    x1 = build_manuscript_style_ability_panel(
        out_dir,
        ability,
        prov=prov,
        n_bins=n_ab,
        poolq_binning=ABILITY_BINNING,
        png_name=x1_png,
        figsize=figsize,
        y_scale=scale,
        y_display_max=x1_y_max if scale != "log" else None,
        y_tick_step=X1_Y_TICK_STEP if x1_y_max is not None and scale != "log" else None,
        log_y_ceiling=log_y_ceiling,
    )
    x2 = None
    if not x1_only:
        roster = roster_ventile_table(use, spec)
        roster.to_csv(out_dir / "Ch3_Figure_X2_binned_draft_rate_poolq_ew10.csv", index=False)
        x2_png = f"Ch3_Figure_X2_poolq_loo_ew10{suffix}_hero_style.png"
        x2_cap_note = None
        if scale == "log":
            x2_cap_note = "log y-axis; zero-rate bins at 0.01% floor"
        elif x2_y_max is not None:
            x2_cap_note = f"y cap {x2_y_max:.1%} (linear)"
        build_hero_single_panel(
            out_dir,
            roster,
            coef,
            prov=prov,
            figsize=figsize,
            y_scale=scale,
            y_display_max=x2_y_max if scale != "log" else None,
            y_tick_step=X2_Y_TICK_STEP if x2_y_max is not None and scale != "log" else None,
            log_y_ceiling=log_y_ceiling,
            footer_extra=x2_cap_note,
            png_name=x2_png,
        )
        x2 = out_dir / x2_png

    manifest = {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "reproduce_command": "python sports/scripts/ch3_manuscript_figures_x1_x2.py --run",
        "cohort": "2009-2021 last-ps ever-Y mg10 min20 ALLT",
        "x1": {
            "bins": n_ab,
            "binning": ABILITY_BINNING,
            "png": str(x1.relative_to(REPO)),
        },
        "x2": (
            None
            if x2 is None
            else {
                "bins": ROSTER_BINS,
                "binning": "equal_width",
                "axis": "poolq_loo",
                "png": str(x2.relative_to(REPO)),
            }
        ),
        "n_rows": n_rows,
        "n_drafts": n_drafts,
        "layout": {
            "figsize_inches": list(figsize),
            "x1_y_display_max": x1_y_max if scale != "log" else None,
            "x2_y_display_max": x2_y_max if scale != "log" else None,
            "log_y_ceiling": log_y_ceiling,
            "y_scale": scale,
        },
        "note": "linear: tall + optional y caps; log: zero bins at 0.01% floor.",
    }
    manifest_name = f"Ch3_Figure_X1_ew{n_ab}_manifest.json"
    if scale == "log":
        manifest_name = f"Ch3_Figure_X1_ew{n_ab}_manifest_logy.json"
    if not x1_only:
        manifest_name = "Ch3_Figure_X1_X2_manifest.json"
        if scale == "log":
            manifest_name = "Ch3_Figure_X1_X2_manifest_logy.json"
    (out_dir / manifest_name).write_text(json.dumps(manifest, indent=2) + "\n")
    return manifest


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUT)
    parser.add_argument(
        "--fig-height",
        type=float,
        default=MANUSCRIPT_FIGSIZE[1],
        help="Figure height in inches (width fixed at 10.5).",
    )
    parser.add_argument(
        "--x1-y-max",
        type=float,
        default=X1_Y_DISPLAY_MAX,
        help="Linear y-axis cap for X.1 (own PPM); omit cap with a negative value.",
    )
    parser.add_argument(
        "--x2-y-max",
        type=float,
        default=X2_Y_DISPLAY_MAX,
        help="Linear y-axis cap for X.2 (poolq); omit cap with a negative value.",
    )
    parser.add_argument(
        "--y-scale",
        choices=("linear", "log"),
        default="linear",
        help="Draft-rate axis (log uses 0.01%% floor for zero bins).",
    )
    parser.add_argument(
        "--log-y-ceiling",
        type=float,
        default=-1.0,
        help="Optional max draft rate on log y; negative = auto from data.",
    )
    parser.add_argument(
        "--also-log-y",
        action="store_true",
        help="After linear build, also write *_logy_hero_style.png pair.",
    )
    parser.add_argument(
        "--x1-bins",
        type=int,
        default=ABILITY_BINS,
        help="Equal-width bins on own performance (default 10).",
    )
    parser.add_argument(
        "--x1-only",
        action="store_true",
        help="Build X.1 only (skip poolq_loo X.2).",
    )
    args = parser.parse_args()
    if not args.run:
        parser.error("pass --run")
    out = args.output_root if args.output_root.is_absolute() else REPO / args.output_root
    figsize = (MANUSCRIPT_FIGSIZE[0], float(args.fig_height))
    x1_y = None if args.x1_y_max < 0 else float(args.x1_y_max)
    x2_y = None if args.x2_y_max < 0 else float(args.x2_y_max)
    log_ceil = None if args.log_y_ceiling < 0 else float(args.log_y_ceiling)
    import json as json_mod

    pair_kw = dict(
        ability_bins=int(args.x1_bins),
        x1_only=bool(args.x1_only),
        figsize=figsize,
        x1_y_max=x1_y,
        x2_y_max=x2_y,
    )
    if args.also_log_y and args.y_scale == "linear":
        print(json_mod.dumps(build_pair(out, **pair_kw), indent=2))
        print(
            json_mod.dumps(
                build_pair(
                    out,
                    **pair_kw,
                    y_scale="log",
                    log_y_ceiling=log_ceil,
                ),
                indent=2,
            )
        )
    else:
        print(
            json_mod.dumps(
                build_pair(
                    out,
                    **pair_kw,
                    y_scale=args.y_scale,
                    log_y_ceiling=log_ceil,
                ),
                indent=2,
            )
        )


if __name__ == "__main__":
    main()