"""Canonical paths for Army BDP / HERO / data-story outputs."""

from __future__ import annotations

import sys
from pathlib import Path

_RE_ENTRY = Path(__file__).resolve().parent
_MOSAIC_REL = Path("sports/scripts/build_data_story_mosaic.py")


def resolve_repo() -> Path:
    """520 root: first ancestor of this file or cwd that contains ``sports/scripts/``."""
    tried: list[Path] = []
    for start in (_RE_ENTRY, Path.cwd().resolve()):
        p = start.resolve()
        while True:
            if p not in tried:
                tried.append(p)
            marker = p / _MOSAIC_REL
            if marker.is_file():
                return p
            if p.parent == p:
                break
            p = p.parent
    msg = "Cannot find sports/scripts/build_data_story_mosaic.py. Climb from:\n"
    msg += f"  re_entry = {_RE_ENTRY}\n  cwd      = {Path.cwd().resolve()}\n"
    msg += "Tried:\n  " + "\n  ".join(str(t) for t in tried[:12])
    if len(tried) > 12:
        msg += f"\n  ... ({len(tried)} dirs)"
    msg += "\nExpected layout: Network_1P_shell/{sports,talent}/..."
    raise FileNotFoundError(msg)


REPO = resolve_repo()
SPORTS_SCRIPTS = REPO / "sports" / "scripts"
MOSAIC_SCRIPT = SPORTS_SCRIPTS / "build_data_story_mosaic.py"

# Local working outputs (AWS default write target)
ARMY_RE_ENTRY = _RE_ENTRY
OUTPUT_ROOT = ARMY_RE_ENTRY / "output"
BASIC_DATA_PLOTS = OUTPUT_ROOT / "basic_data_plots"
HERO_DIR = OUTPUT_ROOT / "hero"
ACT2_DIR = OUTPUT_ROOT / "act2"
DATA_STORY_DIR = OUTPUT_ROOT / "data_story"

# Repo canonical home (sync PNGs here after AWS for flipbook / git)
HEROS_AND_PASSES = REPO / "3-Master_Plan" / "re_entry" / "HEROs_and_PASSes"
ARMY_SANDBOX = HEROS_AND_PASSES / "army_sandbox"
ARMY_SANDBOX_BDP = ARMY_SANDBOX / "basic_data_plots"
ARMY_SANDBOX_HERO = ARMY_SANDBOX / "hero"
ARMY_SANDBOX_ACT2 = ARMY_SANDBOX / "act2"
ARMY_SANDBOX_DATA_STORY = ARMY_SANDBOX / "data_story"

MANIFEST_RUN1 = ARMY_RE_ENTRY / "manifests" / "army_run1_3x3_manifest.json"

PREFIX = "ARMY"
TAG_RUN1 = "run1"

# Mirror ``functionsG.ACTIVE_PIPELINE_SCRATCH`` (Vantage persistent scratch).
ACTIVE_PIPELINE_SCRATCH = "/home/user/data/active_pipeline"
CELL11_FEATHER_STEM = "df_pipeline_11_cox_analysis"
CELL105_FEATHER_STEM = "df_pipeline_10_5_cox_zscored"


def pipeline_scratch_feather(stem: str) -> Path:
    """Absolute ``.feather`` path under active pipeline scratch."""
    name = stem[:-8] if stem.endswith(".feather") else stem
    return Path(ACTIVE_PIPELINE_SCRATCH) / f"{name}.feather"


def default_cell11_feather() -> Path:
    return pipeline_scratch_feather(CELL11_FEATHER_STEM)


def bootstrap_sys_path() -> Path:
    """Ensure ``talent/re_entry`` and ``sports/scripts`` import without PYTHONPATH."""
    repo = resolve_repo()
    for p in (str(_RE_ENTRY), str(repo / "sports" / "scripts")):
        if p not in sys.path:
            sys.path.insert(0, p)
    return repo


def ensure_army_output_dirs() -> None:
    for d in (
        BASIC_DATA_PLOTS,
        HERO_DIR,
        ACT2_DIR,
        DATA_STORY_DIR,
        ARMY_SANDBOX_BDP,
        ARMY_SANDBOX_HERO,
        ARMY_SANDBOX_ACT2,
        ARMY_SANDBOX_DATA_STORY,
    ):
        d.mkdir(parents=True, exist_ok=True)


def default_feather_candidates() -> list[Path]:
    """Search order: Cell 11 export, then Cell 10.5 z-scored fallback."""
    return [
        default_cell11_feather(),
        pipeline_scratch_feather(CELL105_FEATHER_STEM),
    ]


def resolve_feather(explicit: Path | None = None) -> Path:
    if explicit is not None:
        p = explicit.expanduser().resolve()
        if not p.is_file():
            raise FileNotFoundError(p)
        return p
    for cand in default_feather_candidates():
        if cand.is_file():
            return cand.resolve()
    tried = "\n  ".join(str(c) for c in default_feather_candidates())
    raise FileNotFoundError(
        f"No {CELL11_FEATHER_STEM}.feather in active pipeline scratch. "
        "Run 520 through Cell 11 first.\n"
        f"Tried:\n  {tried}"
    )


# Auto-bootstrap on import so scripts run without PYTHONPATH=
bootstrap_sys_path()
