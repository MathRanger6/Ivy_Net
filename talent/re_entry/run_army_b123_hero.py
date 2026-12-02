#!/usr/bin/env python3
"""Print (and optionally run) three HERO CLI commands: B1, B2, B3.

Vantage: edit **USER SETTINGS** below, then from 520 root::

    python talent/re_entry/run_army_b123_hero.py

Set ``RUN_PLOTS = False`` to **only print** the three lines — copy, tweak, paste in terminal.

Glossary (``army_hero_slide_plot.py`` flags):
  INPUT_FEATHER   — Cell 11 export (last-snapshot rows + z_pool_*).
  TAG             — PNG suffix, e.g. ``b13_same_rank`` vs old ``run1``.
  DIRECTION       — ``fwd`` or ``bwd`` (SNR pool / own TB direction).
  SCALE           — ``z`` (default) or ``raw``.
  BAND            — ``full`` or ``boe`` (drop own TB=0).
  BIN_METHOD      — ``equal_width`` (EW) or ``quantile`` (Q).
  N_BINS          — bar count on x-axis.
  MIN_POOL_SIZE   — drop officers with pool smaller than this.
  MIN_GROUP_SIZE  — drop bins with fewer officers than this.
  OUTCOME         — ``last_event`` (event==1 on last row) or ``ever_promoted``.
  FILTER_ZERO_OER — drop if no OER check column finite (default keep=True).
  FILTER_NAN_X    — drop if x-axis NaN (default keep=True).
  PLOT_VAR        — if set, same column for all three (skips b1/b2/b3 names).
                    Use for cumulative, e.g. ``z_cum_pool_loo_snr_fwd``.

USE_CUMULATIVE_X_AXIS (below):
  True  — path-integrated peer pressure on last row (needs cum columns on feather).
  False — snapshot pool at last quarter only.

Snapshot (USE_CUMULATIVE_X_AXIS=False, SCALE=z, fwd):
  B1 → z_pool_mean_snr_fwd   B2 → z_pool_loo_snr_fwd   B3 → z_pool_minus_loo_snr_fwd

Cumulative (USE_CUMULATIVE_X_AXIS=True, SCALE=z, fwd):
  B1 → z_cum_pool_mean_snr_fwd   B2 → z_cum_pool_loo_snr_fwd
  B3 → z_cum_pool_minus_loo_snr_fwd  (B3b alt: z_cum_pool_minus_inst_snr_fwd)
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import army_gallery_paths  # noqa: F401
from army_gallery_paths import HERO_DIR, REPO, default_cell11_feather, ensure_army_output_dirs

_SLIDE = Path(__file__).resolve().parent / "army_hero_slide_plot.py"

# =============================================================================
# USER SETTINGS — edit these; they apply to all three plots (only --axis differs)
# =============================================================================

INPUT_FEATHER = str(default_cell11_feather())
TAG = "b13_cum_peer_hero"

# True = x-axis uses eval-weighted cumulative peer columns (Cell 5 + 10.5).
# False = x-axis uses one-quarter snapshot pool columns.
USE_CUMULATIVE_X_AXIS = True

DIRECTION = "fwd"  # fwd | bwd
SCALE = "z"  # z | raw
BAND = "full"  # full | boe
BIN_METHOD = "equal_width"  # equal_width | quantile
N_BINS = 10

MIN_POOL_SIZE = 3
MIN_GROUP_SIZE = 3
OUTCOME = "last_event"  # last_event | ever_promoted

# True = default HERO filters; False = pass --no-filter-* to slide plot
FILTER_ZERO_OER = True
FILTER_NAN_X = True

# Advanced: force one column for all three plots (overrides USE_CUMULATIVE_X_AXIS).
PLOT_VAR = None

# False = print three CLI blocks only (default — paste/edit in terminal).
# True  = also execute those three commands.
RUN_PLOTS = False

# =============================================================================
# (you usually do not edit below this line)
# =============================================================================

AXES = ("b1", "b2", "b3")

# Cumulative x columns (v1 forward SNR only in pipeline today)
_CUM_Z_FWD = {
    "b1": "z_cum_pool_mean_snr_fwd",
    "b2": "z_cum_pool_loo_snr_fwd",
    "b3": "z_cum_pool_minus_loo_snr_fwd",
}
_CUM_RAW_FWD = {
    "b1": "cum_pool_mean_snr_fwd",
    "b2": "cum_pool_loo_snr_fwd",
    "b3": "cum_pool_minus_loo_snr_fwd",
}


def _x_column_for_axis(axis: str) -> str | None:
    if PLOT_VAR:
        return PLOT_VAR
    if not USE_CUMULATIVE_X_AXIS:
        return None
    if DIRECTION != "fwd":
        print(
            "WARNING: cumulative peer columns are fwd-only in v1; "
            "set USE_CUMULATIVE_X_AXIS=False or DIRECTION='fwd'."
        )
    table = _CUM_RAW_FWD if SCALE == "raw" else _CUM_Z_FWD
    return table[axis]


def _argv_for_axis(axis: str) -> list[str]:
    feather = Path(INPUT_FEATHER)
    cmd = [
        sys.executable,
        str(_SLIDE),
        "--input",
        str(feather),
        "--axis",
        axis,
        "--direction",
        DIRECTION,
        "--scale",
        SCALE,
        "--band",
        BAND,
        "--bin-method",
        BIN_METHOD,
        "--n-bins",
        str(N_BINS),
        "--min-pool-size",
        str(MIN_POOL_SIZE),
        "--min-group-size",
        str(MIN_GROUP_SIZE),
        "--outcome",
        OUTCOME,
        "--tag",
        TAG,
    ]
    x_col = _x_column_for_axis(axis)
    if x_col:
        cmd += ["--plot-var", x_col]
    if not FILTER_ZERO_OER:
        cmd.append("--no-filter-zero-oer")
    if not FILTER_NAN_X:
        cmd.append("--no-filter-nan-x")
    return cmd


def _pretty_cli(argv: list[str]) -> str:
    """One copy-paste line per plot (python path may differ on Vantage)."""
    # Replace absolute slide path with short path for human copy-paste
    display = []
    for i, tok in enumerate(argv):
        if i == 0:
            display.append("python")
            continue
        if tok == str(_SLIDE):
            display.append("talent/re_entry/army_hero_slide_plot.py")
            continue
        display.append(tok)
    # Fold into backslash continuation after executable + script
    head = " ".join(display[:3])
    rest = display[3:]
    lines = [head]
    chunk = []
    for tok in rest:
        chunk.append(tok)
        if tok.startswith("--") and len(chunk) > 1:
            lines.append("  " + " ".join(chunk[:-1]))
            chunk = [tok]
    if chunk:
        lines.append("  " + " ".join(chunk))
    return " \\\n".join(lines)


def main() -> None:
    print("Shared settings (edit top of run_army_b123_hero.py):")
    print(f"  input={INPUT_FEATHER!r}  tag={TAG!r}  {DIRECTION=}  {SCALE=}  {BAND=}")
    print(f"  {BIN_METHOD=}  n_bins={N_BINS}  min_pool={MIN_POOL_SIZE}  min_group={MIN_GROUP_SIZE}")
    print(
        f"  outcome={OUTCOME}  cumulative_x={USE_CUMULATIVE_X_AXIS}  "
        f"plot_var_override={PLOT_VAR!r}"
    )
    print(f"  output_dir ≈ {HERO_DIR.relative_to(REPO)}/")
    print()

    commands: list[tuple[str, list[str]]] = []
    for axis in AXES:
        argv = _argv_for_axis(axis)
        commands.append((axis, argv))
        print(f"=== {axis.upper()} ===")
        print(_pretty_cli(argv))
        print()

    if not RUN_PLOTS:
        print("(RUN_PLOTS is False — nothing executed. Edit lines above or paste CLI.)")
        return

    feather_path = Path(INPUT_FEATHER)
    if not feather_path.is_file():
        print(f"ERROR: feather not found: {feather_path.resolve()}")
        sys.exit(1)

    ensure_army_output_dirs()
    ok = 0
    for axis, argv in commands:
        print(f"--- Running {axis.upper()} ---", flush=True)
        try:
            subprocess.run(argv, check=True)
            ok += 1
        except subprocess.CalledProcessError as exc:
            print(f"FAIL {axis}: exit {exc.returncode}")

    print(f"\nDone: {ok}/3 PNGs under {HERO_DIR}")


if __name__ == "__main__":
    main()