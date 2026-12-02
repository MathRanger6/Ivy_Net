#!/usr/bin/env python3
"""Naïve Army HERO — promotion rate vs own A_i (canonical display contract, peer axis swapped).

Same cohort filters as canonical **B2** (Ship_Shape lock): EW10 · full · z · last_event ·
min_pool=3 · min_group=3 · forward SNR.

X-axis: ``z_tb_ratio_fwd_snr`` (own cumulative senior-rater top-box ratio), not B2 LOO.

Vantage (520 root)::

    python talent/re_entry/run_army_hero_naive_ai.py

Edit USER SETTINGS below; ``RUN_PLOTS = False`` prints one copy-paste CLI only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import army_gallery_paths  # noqa: F401
from army_gallery_paths import default_cell11_feather

_SLIDE = Path(__file__).resolve().parent / "army_hero_slide_plot.py"

# =============================================================================
# USER SETTINGS — mirror CANONICAL_HERO_LOCK.md (B2), except axis = ai
# =============================================================================

INPUT_FEATHER = str(default_cell11_feather())
TAG = "run1_naive_ai"

AXIS = "ai"  # own A_i; do not change unless you know the axis map in army_hero_axes.py
DIRECTION = "fwd"
SCALE = "z"
BAND = "full"
BIN_METHOD = "equal_width"
N_BINS = 10
MIN_POOL_SIZE = 3
MIN_GROUP_SIZE = 3
OUTCOME = "last_event"
FILTER_ZERO_OER = True
FILTER_NAN_X = True
RUN_PLOTS = False

# =============================================================================


def main() -> None:
    cmd = [
        sys.executable,
        str(_SLIDE),
        "--input",
        INPUT_FEATHER,
        "--axis",
        AXIS,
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
    if not FILTER_ZERO_OER:
        cmd.append("--no-filter-zero-oer")
    if not FILTER_NAN_X:
        cmd.append("--no-filter-nan-x")

    print("Naïve HERO (A_i) — same contract as canonical B2, x = z_tb_ratio_fwd_snr")
    print(
        " \\\n  ".join(
            [
                "python talent/re_entry/army_hero_slide_plot.py",
                *cmd[3:],
            ]
        )
    )

    if not RUN_PLOTS:
        print("\n(RUN_PLOTS=False — set True or paste CLI above)")
        return

    subprocess.run(cmd, check=True)
    print(f"\nDone. Stem: ARMY_HERO_ai_fwd_z_ew10_full_{TAG}.png")


if __name__ == "__main__":
    main()