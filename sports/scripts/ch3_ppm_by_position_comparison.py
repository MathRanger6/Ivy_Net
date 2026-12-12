#!/usr/bin/env python3
"""Chapter 3 — PPM / within-season perf-z distributions by recorded position.

Canonical sample: college seasons 2009–2021, mg10, min20 season total minutes,
ever Y_draft from frozen lookup, one row per athlete via last-ps (max season;
transfer tie → max minutes on that season).

Does not modify historical ASSORT 2015 outputs. Writes under notes/outputs/… only.

Run from repo root:
  python sports/scripts/ch3_ppm_by_position_comparison.py --run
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

from pd20_22_campaign_window import CampaignWindow, set_current_window

STEM = "CH3_20261209_ppm_by_position"
OUT_DIR = (
    REPO
    / "5-Manuscript/03_Data_and_Empirics/notes/outputs/20261209_ch3_ppm_by_position"
)
BOX_REL = "datasets/mbb/mbb_df_player_box.csv"
LOOKUP_REL = "datasets/mbb/athlete_id_draft_lookup.csv"
CANONICAL_MEMBERSHIP_REL = (
    "3-Master_Plan/re_entry/jazz_night/04_canonical_naive/canonical_player_membership.csv.gz"
)
MAIN_POSITIONS = ("guard", "forward", "center")
STATUS_GROUPS = (
    ("all", "All retained players"),
    ("drafted", "Recorded draft match (Y_draft=1)"),
    ("no_draft_match", "No recorded draft match (Y_draft=0)"),
)
PAIR_LABELS = (
    ("guard", "forward", "guard_vs_forward"),
    ("guard", "center", "guard_vs_center"),
    ("forward", "center", "forward_vs_center"),
)
PALETTE = {"guard": "#285A83", "forward": "#23796F", "center": "#A65437"}


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _group_mask(frame: pd.DataFrame, key: str) -> pd.Series:
    y = pd.to_numeric(frame["Y_draft"], errors="coerce").fillna(0).astype(int)
    if key == "all":
        return pd.Series(True, index=frame.index)
    if key == "drafted":
        return y.eq(1)
    if key == "no_draft_match":
        return y.eq(0)
    raise ValueError(key)


def _summarize(values: pd.Series) -> dict:
    a = pd.to_numeric(values, errors="coerce").dropna().to_numpy(dtype=float)
    if len(a) == 0:
        return {
            "n": 0,
            "median": float("nan"),
            "q25": float("nan"),
            "q75": float("nan"),
            "mean": float("nan"),
        }
    return {
        "n": int(len(a)),
        "median": float(np.median(a)),
        "q25": float(np.percentile(a, 25)),
        "q75": float(np.percentile(a, 75)),
        "mean": float(np.mean(a)),
    }


def _pairwise_table(
    frame: pd.DataFrame,
    *,
    value_col: str,
    scale_label: str,
    status_key: str,
    status_label: str,
) -> list[dict]:
    rows: list[dict] = []
    sub = frame.loc[_group_mask(frame, status_key)]
    for left, right, pair_id in PAIR_LABELS:
        lv = pd.to_numeric(
            sub.loc[sub["position_main"].eq(left), value_col], errors="coerce"
        ).dropna()
        rv = pd.to_numeric(
            sub.loc[sub["position_main"].eq(right), value_col], errors="coerce"
        ).dropna()
        if len(lv) == 0 or len(rv) == 0:
            wass = float("nan")
            ks_d = float("nan")
            ks_p = float("nan")
        else:
            wass = float(stats.wasserstein_distance(lv.to_numpy(), rv.to_numpy()))
            ks = stats.ks_2samp(lv, rv, method="auto")
            ks_d = float(ks.statistic)
            ks_p = float(ks.pvalue)
        rows.append(
            {
                "scale": scale_label,
                "status_group": status_key,
                "status_label": status_label,
                "pair": pair_id,
                "position_a": left,
                "position_b": right,
                "n_a": int(len(lv)),
                "n_b": int(len(rv)),
                "median_a": float(lv.median()) if len(lv) else float("nan"),
                "median_b": float(rv.median()) if len(rv) else float("nan"),
                "median_diff_a_minus_b": float(lv.median() - rv.median())
                if len(lv) and len(rv)
                else float("nan"),
                "wasserstein_distance": wass,
                "ks_D": ks_d,
                "ks_pvalue_two_sided": ks_p,
            }
        )
    return rows


def _attach_positions(panel: pd.DataFrame, box_path: Path) -> tuple[pd.DataFrame, dict]:
    """Join ESPN position labels at each row's (season, athlete_id, team_id)."""
    keys = panel[["season", "athlete_id", "team_id"]].drop_duplicates()
    keys["season"] = pd.to_numeric(keys["season"], errors="coerce").astype(int)
    seasons = sorted(keys["season"].unique().tolist())
    key_set = set(
        zip(
            keys["season"].tolist(),
            keys["athlete_id"].astype(int).tolist(),
            keys["team_id"].astype(int).tolist(),
        )
    )

    parts: list[pd.DataFrame] = []
    usecols = ["season", "athlete_id", "team_id", "athlete_position_name"]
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
    inconsistent = n_unique[n_unique > 1]
    pos_one = (
        box.drop_duplicates(["season", "athlete_id", "team_id"])[
            ["season", "athlete_id", "team_id", "source_position"]
        ]
        if not box.empty
        else pd.DataFrame(
            columns=["season", "athlete_id", "team_id", "source_position"]
        )
    )
    work = panel.merge(
        pos_one,
        on=["season", "athlete_id", "team_id"],
        how="left",
        validate="one_to_one",
    )
    audit = {
        "position_source": "athlete_position_name in datasets/mbb/mbb_df_player_box.csv",
        "label_rule": "one consistent source label per (season, athlete_id, team_id); no hybrid reassignment to G/F/C",
        "n_panel_rows": int(len(panel)),
        "n_with_position_label": int(work["source_position"].notna().sum()),
        "n_inconsistent_ps_keys": int(len(inconsistent)),
        "all_source_position_counts_on_panel": {
            str(k): int(v)
            for k, v in work["source_position"].value_counts(dropna=False).items()
        },
    }
    main_set = set(MAIN_POSITIONS)
    work["position_main"] = np.where(
        work["source_position"].isin(main_set), work["source_position"], pd.NA
    )
    work["position_non_main"] = np.where(
        work["source_position"].notna() & ~work["source_position"].isin(main_set),
        work["source_position"],
        pd.NA,
    )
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
    hi = float(np.percentile(v_finite, 99.9))
    lo = float(max(0.0, np.min(v_finite))) if value_col == "ppm_raw" else float(np.min(v_finite))
    if value_col == "perf_z":
        lo = min(lo, float(np.percentile(v_finite, 0.1)) - 0.5)
        hi = max(hi, float(np.percentile(v_finite, 99.9)) + 0.5)
    return np.arange(lo, hi + 2 * bin_width, bin_width)


def _plot_composite_3x3(
    frame: pd.DataFrame,
    *,
    value_col: str,
    scale_title: str,
    x_label: str,
    bin_width: float,
    out_path: Path,
    footer_line: str | None = None,
) -> None:
    """Rows = guard, forward, center; columns = all / drafted / no draft match."""
    bins = _histogram_bin_edges(frame, value_col, bin_width)
    col_titles = {
        "all": "All players",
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
                    f"{position.title()}\n% in position\nper {bin_width:g} bin",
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
        f"Ch.3 canonical cohort · {scale_title}\n"
        "Rows: position · Columns: draft-record status",
        fontsize=14,
        y=0.98,
    )
    default_footer = (
        f"2009–2021 · last-ps · mg10 · min20 · shared bins · "
        f"{non_main:,} hybrid/unavailable labels excluded from panels"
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


def _plot_triple_panels(
    frame: pd.DataFrame,
    *,
    value_col: str,
    scale_title: str,
    x_label: str,
    status_key: str,
    status_title: str,
    bin_width: float,
    out_path: Path,
) -> None:
    sub = frame.loc[_group_mask(frame, status_key)].copy()
    bins = _histogram_bin_edges(sub, value_col, bin_width)

    fig, axes = plt.subplots(3, 1, figsize=(9.2, 9.1), sharex=True, sharey=True)
    for ax, position in zip(axes, MAIN_POSITIONS):
        group = pd.to_numeric(
            sub.loc[sub["position_main"].eq(position), value_col], errors="coerce"
        ).dropna()
        if len(group) == 0:
            ax.text(0.5, 0.5, "n = 0", ha="center", va="center", transform=ax.transAxes)
            continue
        weights = np.full(len(group), 100.0 / len(group))
        ax.hist(
            group,
            bins=bins,
            weights=weights,
            color=PALETTE[position],
            edgecolor="white",
            linewidth=0.25,
        )
        med = float(group.median())
        q25, q75 = float(np.percentile(group, 25)), float(np.percentile(group, 75))
        ax.axvline(med, color="#292929", linestyle="--", linewidth=1.4)
        ax.text(
            0.98,
            0.88,
            f"{position.title()} · n={len(group):,}\nmedian={med:.3f} · IQR [{q25:.3f}, {q75:.3f}]",
            transform=ax.transAxes,
            ha="right",
            va="top",
            fontsize=10,
            bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.85},
        )
        ax.grid(axis="y", alpha=0.2)
        ax.set_axisbelow(True)
    axes[1].set_ylabel(f"% of players in position per {bin_width:g} bin")
    axes[-1].set_xlabel(x_label)
    axes[-1].set_xlim(bins[0], bins[-1])
    fig.suptitle(
        f"Ch.3 canonical cohort · {scale_title}\n{status_title}",
        fontsize=14,
    )
    non_main = int(sub["position_non_main"].notna().sum())
    fig.text(
        0.5,
        0.01,
        f"2009–2021 · last-ps · mg10 · min20 · {non_main:,} rows with hybrid/unavailable labels excluded from G/F/C panels",
        ha="center",
        fontsize=9,
        color="#555555",
    )
    fig.tight_layout(rect=(0, 0.035, 1, 0.94))
    fig.savefig(out_path, dpi=200, facecolor="white")
    plt.close(fig)


def _verify_membership(panel: pd.DataFrame, membership_path: Path) -> dict:
    if not membership_path.is_file():
        return {"error": f"missing membership file: {membership_path}"}
    canon = pd.read_csv(membership_path)
    if "athlete_id" not in canon.columns:
        return {"error": "canonical membership missing athlete_id"}
    canon_ids = set(pd.to_numeric(canon["athlete_id"], errors="coerce").dropna().astype(int))
    panel_ids = set(pd.to_numeric(panel["athlete_id"], errors="coerce").dropna().astype(int))
    only_canon = sorted(canon_ids - panel_ids)
    only_panel = sorted(panel_ids - canon_ids)
    y_panel = (
        panel.groupby("athlete_id", observed=True)["Y_draft"]
        .max()
        .pipe(lambda s: pd.to_numeric(s, errors="coerce").fillna(0).astype(int))
    )
    n_draft_panel = int((y_panel == 1).sum())
    n_draft_canon = None
    if "Y_draft" in canon.columns:
        yc = pd.to_numeric(canon["Y_draft"], errors="coerce").fillna(0).astype(int)
        n_draft_canon = int((yc == 1).sum())
    return {
        "canonical_membership_path": str(membership_path.relative_to(REPO)),
        "n_canonical_athletes": len(canon_ids),
        "n_panel_athletes": len(panel_ids),
        "symmetric_difference": len(only_canon) + len(only_panel),
        "only_in_canonical_count": len(only_canon),
        "only_in_panel_count": len(only_panel),
        "only_in_canonical_sample": only_canon[:15],
        "only_in_panel_sample": only_panel[:15],
        "n_draftees_canonical_file": n_draft_canon,
        "n_draftees_panel": n_draft_panel,
    }


def build_canonical_panel():
    from pass_a_empirical_bundle import PassAHeroSpec, _prepare_hero_panel, activate_hero_spec

    set_current_window(CampaignWindow(season_min=2009, season_max=2021, auto_suffix="_9_21"))
    spec = PassAHeroSpec(
        n_bins=16,
        poolq_binning="quantile",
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
    activate_hero_spec(spec)
    cfg, panel = _prepare_hero_panel()
    return spec, cfg, panel


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", action="store_true", help="execute analysis and write outputs")
    args = parser.parse_args()
    if not args.run:
        parser.error("pass --run to execute")

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    spec, cfg, panel = build_canonical_panel()
    panel = panel.copy()
    panel["ppm_raw"] = pd.to_numeric(panel["ppm"], errors="coerce")
    panel["perf_z"] = pd.to_numeric(panel["perf"], errors="coerce")

    box_path = REPO / BOX_REL
    work, position_audit = _attach_positions(panel, box_path)
    membership_audit = _verify_membership(work, REPO / CANONICAL_MEMBERSHIP_REL)

    group_rows: list[dict] = []
    for status_key, status_label in STATUS_GROUPS:
        sub = work.loc[_group_mask(work, status_key)]
        for position in MAIN_POSITIONS:
            chunk = sub.loc[sub["position_main"].eq(position)]
            for scale, col in (("season_standardized_ppm_z", "perf_z"), ("raw_ppm", "ppm_raw")):
                stats_row = _summarize(chunk[col])
                group_rows.append(
                    {
                        "status_group": status_key,
                        "status_label": status_label,
                        "position": position,
                        "scale": scale,
                        **stats_row,
                    }
                )
        non_main = sub.loc[sub["position_non_main"].notna()]
        for scale, col in (("season_standardized_ppm_z", "perf_z"), ("raw_ppm", "ppm_raw")):
            stats_row = _summarize(non_main[col])
            group_rows.append(
                {
                    "status_group": status_key,
                    "status_label": status_label,
                    "position": "hybrid_or_unavailable",
                    "scale": scale,
                    **stats_row,
                }
            )

    pair_rows: list[dict] = []
    for status_key, status_label in STATUS_GROUPS:
        for scale_label, col in (
            ("season_standardized_ppm_z", "perf_z"),
            ("raw_ppm", "ppm_raw"),
        ):
            pair_rows.extend(
                _pairwise_table(
                    work,
                    value_col=col,
                    scale_label=scale_label,
                    status_key=status_key,
                    status_label=status_label,
                )
            )

    player_out = work[
        [
            "athlete_id",
            "season",
            "team_id",
            "minutes",
            "Y_draft",
            "ppm_raw",
            "perf_z",
            "source_position",
            "position_main",
        ]
    ].copy()
    player_out["draft_status"] = np.where(
        pd.to_numeric(player_out["Y_draft"], errors="coerce").fillna(0).astype(int).eq(1),
        "recorded_draft_match",
        "no_recorded_draft_match",
    )

    group_csv = OUT_DIR / f"{STEM}_group_summary.csv"
    pair_csv = OUT_DIR / f"{STEM}_pairwise_distances.csv"
    player_csv = OUT_DIR / f"{STEM}_player_values.csv"
    pd.DataFrame(group_rows).to_csv(group_csv, index=False)
    pd.DataFrame(pair_rows).to_csv(pair_csv, index=False)
    player_out.to_csv(player_csv, index=False)

    z_bin = 0.15
    ppm_bin = 0.025
    plot_manifest: list[dict] = []
    for status_key, status_label in STATUS_GROUPS:
        for scale_slug, col, scale_title, x_label, bw in (
            (
                "perf_z",
                "perf_z",
                "Within-season standardized PPM (principal)",
                "Season-standardized points per minute (z)",
                z_bin,
            ),
            (
                "raw_ppm",
                "ppm_raw",
                "Raw season points per minute",
                "Season points per minute (raw)",
                ppm_bin,
            ),
        ):
            png = OUT_DIR / f"{STEM}_{scale_slug}_{status_key}.png"
            _plot_triple_panels(
                work,
                value_col=col,
                scale_title=scale_title,
                x_label=x_label,
                status_key=status_key,
                status_title=status_label,
                bin_width=bw,
                out_path=png,
            )
            plot_manifest.append({"path": str(png.relative_to(REPO)), "sha256": sha256_file(png)})

    non_main = int(work["position_non_main"].notna().sum())
    for scale_slug, col, scale_title, x_label, bw in (
        (
            "perf_z",
            "perf_z",
            "Within-season standardized PPM (principal)",
            "Season-standardized points per minute (z)",
            z_bin,
        ),
        (
            "raw_ppm",
            "ppm_raw",
            "Raw season points per minute",
            "Season points per minute (raw)",
            ppm_bin,
        ),
    ):
        composite = OUT_DIR / f"{STEM}_{scale_slug}_composite_3x3.png"
        _plot_composite_3x3(
            work,
            value_col=col,
            scale_title=scale_title,
            x_label=x_label,
            bin_width=bw,
            out_path=composite,
        )
        plot_manifest.append(
            {"path": str(composite.relative_to(REPO)), "sha256": sha256_file(composite)}
        )
        composite_fs = OUT_DIR / f"{STEM}_{scale_slug}_final_season_composite_3x3.png"
        _plot_composite_3x3(
            work,
            value_col=col,
            scale_title=scale_title,
            x_label=x_label,
            bin_width=bw,
            out_path=composite_fs,
            footer_line=(
                f"Final college season only · one player-season per athlete (last-ps) · "
                f"mg10 · min20 · {non_main:,} hybrid/unavailable labels excluded"
            ),
        )
        plot_manifest.append(
            {
                "path": str(composite_fs.relative_to(REPO)),
                "sha256": sha256_file(composite_fs),
                "note": "same cohort as default composite; filename tags final-season scope",
            }
        )

    manifest = {
        "stem": STEM,
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "reproduce_command": "python sports/scripts/ch3_ppm_by_position_comparison.py --run",
        "script_sha256": sha256_file(Path(__file__)),
        "pass_a_hero_spec": {
            "season_min": 2009,
            "season_max": 2021,
            "panel_rows": spec.panel_rows,
            "y_draft_mode": spec.y_draft_mode,
            "min_minutes": spec.min_minutes,
            "min_team_season_games": spec.min_team_season_games,
            "perf_metric": spec.perf_metric,
            "perf_zscore_within_season": True,
            "poolq_winsor_quantiles": (spec.winsor_lo, spec.winsor_hi),
            "dft": spec.dft,
            "last_ps_tie_break": "max(season) per athlete; transfer tie → max minutes on that season",
        },
        "inputs": [
            {"path": BOX_REL, "sha256": sha256_file(box_path)},
            {"path": LOOKUP_REL, "sha256": sha256_file(REPO / LOOKUP_REL)},
            {"path": CANONICAL_MEMBERSHIP_REL, "sha256": sha256_file(REPO / CANONICAL_MEMBERSHIP_REL)},
        ],
        "cohort_verification": membership_audit,
        "position_attachment": position_audit,
        "n_rows_output": int(len(work)),
        "n_draftees": int(
            pd.to_numeric(work["Y_draft"], errors="coerce").fillna(0).astype(int).eq(1).sum()
        ),
        "software": {
            "python": platform.python_version(),
            "pandas": pd.__version__,
            "numpy": np.__version__,
            "matplotlib": matplotlib.__version__,
            "scipy": scipy.__version__,
        },
        "outputs": [
            {"path": str(group_csv.relative_to(REPO)), "sha256": sha256_file(group_csv)},
            {"path": str(pair_csv.relative_to(REPO)), "sha256": sha256_file(pair_csv)},
            {"path": str(player_csv.relative_to(REPO)), "sha256": sha256_file(player_csv)},
            *plot_manifest,
        ],
        "historical_assort_2015_preserved": True,
        "interpretation_limits": [
            "Descriptive distributional comparison only; not equivalence testing.",
            "Y_draft=0 is absence of lookup match, not verified never-drafted.",
            "Position labels are ESPN game-box roles on the final observed season row.",
        ],
    }
    manifest_path = OUT_DIR / f"{STEM}_manifest.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    main()