"""
Filesystem layout for the college MBB pipeline.

- **`datasets/mbb/`** — working / regenerable CSVs (panel exports, draft diagnostics, …);
  lives at the **workspace root** (same tree as ``530_sports_pipeline.ipynb`` conductor output).
- **`datasets/mbb/DO_NOT_ERASE/`** — long-lived inputs: aliases, SR scrape/match, draft register
  copies, etc. (see `datasets/mbb/DO_NOT_ERASE/README.txt`).

Package file layout: ``<workspace>/sports/sports_pipeline/paths.py``. Workspace root is
``parents[2]`` (parent of ``sports/``), not ``sports/`` itself.
"""

from __future__ import annotations

import os
from pathlib import Path

# sports/sports_pipeline/paths.py → parents[1]=sports, parents[2]=workspace (Ivy_Net) root.
_WORKSPACE_ROOT = Path(__file__).resolve().parents[2]

# In-process override for a parallel lookup (never the default frozen file).
_DRAFT_LOOKUP_OVERRIDE: Path | None = None


def project_root() -> Path:
    """Workspace root: directory that contains ``datasets/mbb/`` and ``sports/sports_pipeline/``."""
    return _WORKSPACE_ROOT


def mbb_dir() -> Path:
    """`datasets/mbb` — default location for panel + working artifacts."""
    return project_root() / "datasets" / "mbb"


def durable_mbb_dir() -> Path:
    """`datasets/mbb/DO_NOT_ERASE` — do not bulk-delete; SR + alias equity lives here."""
    return mbb_dir() / "DO_NOT_ERASE"


def player_box_csv() -> Path:
    return mbb_dir() / "mbb_df_player_box.csv"


def team_box_csv() -> Path:
    return mbb_dir() / "mbb_df_team_box.csv"


def frozen_draft_lookup_csv() -> Path:
    """Canonical linked lookup (draft years through 2021). Do not overwrite."""
    return mbb_dir() / "athlete_id_draft_lookup.csv"


def draft_lookup_through_2025_csv() -> Path:
    """Proposed 2005–2025 lookup (frozen 789 + 2022–2025 addendum). Side file only."""
    return mbb_dir() / "draft_extension_2022_2025" / "athlete_id_draft_lookup_proposed_through_2025.csv"


def resolve_draft_lookup_arg(value: str | Path) -> Path:
    """Map CLI/env tokens to a lookup path. ``frozen`` = 2021 file; ``through-2025`` = addendum merge."""
    raw = str(value).strip()
    key = raw.lower().replace("_", "-")
    aliases = {
        "frozen": frozen_draft_lookup_csv(),
        "through-2025": draft_lookup_through_2025_csv(),
        "2025": draft_lookup_through_2025_csv(),
    }
    if key in aliases:
        return aliases[key]
    p = Path(raw).expanduser()
    if not p.is_absolute():
        p = project_root() / p
    return p.resolve()


def set_draft_lookup_csv(path: Path | str | None) -> None:
    """Point ``draft_lookup_csv()`` at a parallel file for this process. ``None`` restores default."""
    global _DRAFT_LOOKUP_OVERRIDE
    if path is None:
        _DRAFT_LOOKUP_OVERRIDE = None
        return
    _DRAFT_LOOKUP_OVERRIDE = resolve_draft_lookup_arg(path)


def draft_lookup_csv() -> Path:
    """Ever-draft ESPN ``athlete_id`` table used by panel rebuild.

    Default is the frozen through-2021 file. Override with ``MBB_DRAFT_LOOKUP``
    (path or ``through-2025`` / ``frozen``) or :func:`set_draft_lookup_csv`.
    """
    if _DRAFT_LOOKUP_OVERRIDE is not None:
        return _DRAFT_LOOKUP_OVERRIDE
    env = os.environ.get("MBB_DRAFT_LOOKUP", "").strip()
    if env:
        return resolve_draft_lookup_arg(env)
    return frozen_draft_lookup_csv()


def panel_530_csv() -> Path:
    return mbb_dir() / "player_season_panel_530.csv"


def bpm_matched_csv() -> Path:
    return durable_mbb_dir() / "bpm_player_season_matched.csv"


def bpm_raw_csv() -> Path:
    return durable_mbb_dir() / "bpm_player_season_raw.csv"


def bpm_scrape_jobs_csv() -> Path:
    """Slug×season backlog from merge notebook (`bpm_merge_to_530`)."""
    return mbb_dir() / "bpm_scrape_jobs.csv"


def bpm_scrape_skip_pairs_csv() -> Path:
    """Persistent (school_slug, sr_year) pairs that returned HTTP 403 — skipped on later runs."""
    return mbb_dir() / "bpm_scrape_skip_pairs.csv"


def bpm_panel_rows_unmatched_csv() -> Path:
    """Panel rows with no SR BPM match (QA: names, slugs)."""
    return mbb_dir() / "bpm_panel_rows_unmatched.csv"


def sr_school_slug_aliases_csv() -> Path:
    """Panel slug → SR URL slug; 404 slugs append here for manual `sr_slug` fill-in."""
    return durable_mbb_dir() / "sr_school_slug_aliases.csv"


def sr_crosswalk_csv() -> Path:
    return durable_mbb_dir() / "sr_school_slug_crosswalk.csv"


def college_aliases_csv() -> Path:
    return durable_mbb_dir() / "college_aliases.csv"


def draft_athlete_match_csv() -> Path:
    return mbb_dir() / "draft_athlete_match.csv"


def nbaplayersdraft_csv() -> Path:
    return durable_mbb_dir() / "nbaplayersdraft.csv"


def draft_match_diagnostic_summary_csv() -> Path:
    return mbb_dir() / "draft_match_diagnostic_summary.csv"


def draft_unmapped_colleges_csv() -> Path:
    """Colleges from the draft register that did not map to ESPN (QA from draft-match stage)."""
    return mbb_dir() / "draft_unmapped_colleges.csv"


def draft_combine_stats_csv() -> Path:
    """NBA ``DraftCombineStats`` extract (``DO_NOT_ERASE/basketball/csv``)."""
    return durable_mbb_dir() / "basketball" / "csv" / "draft_combine_stats.csv"


def draft_history_csv() -> Path:
    """NBA draft history (includes ``person_id`` for combine bridge)."""
    return durable_mbb_dir() / "basketball" / "csv" / "draft_history.csv"


def nba_player_csv() -> Path:
    """NBA common player index (``id`` aligns with combine ``player_id`` / ``person_id``)."""
    return durable_mbb_dir() / "basketball" / "csv" / "player.csv"


def combine_player_id_bridge_csv() -> Path:
    """One row per combine participant: NBA ``player_id`` + optional ESPN ``athlete_id``."""
    return mbb_dir() / "combine_player_id_bridge.csv"


def athlete_id_combine_lookup_csv() -> Path:
    """One row per ESPN ``athlete_id`` linked to combine (ever)."""
    return mbb_dir() / "athlete_id_combine_lookup.csv"


def combine_bridge_diagnostic_csv() -> Path:
    return mbb_dir() / "combine_bridge_diagnostic_summary.csv"
