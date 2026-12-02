#!/usr/bin/env python3
"""Phase 1A — MBB B4 roster pressure on the canonical HERO contract.

Loads full team-season rosters, applies sigmoid roster pressure (shared + LOO),
restricts to final-season cross-section (panel 9 / last-ps), ever-drafted Y,
EW10 bins — parallel to CANONICAL_HERO_LOCK B2 settings.

Reuses aggregation from VECTOR ``roster_pressure_analysis.py``; does not modify
pass_a or Army code.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

REPO = Path(__file__).resolve().parents[2]
SCRIPTS = Path(__file__).resolve().parent
VECTOR_RP = (
    REPO
    / "3-Master_Plan/VECTOR_work/new_VECTOR_work/manuscript_figures/section_4_5/roster_pressure_comparison"
)
DEFAULT_OUT = (
    REPO / "3-Master_Plan/re_entry/HEROs_and_PASSes/sports_sandbox/b13_b4_canonical_probe"
)

for p in (SCRIPTS, REPO / "sports", VECTOR_RP):
    if str(p) not in sys.path:
        sys.path.insert(0, str(p))

from hero_plot_style import (  # noqa: E402
    PLOT_DPI,
    annotate_bar_n,
    count_weighted_bar_colors,
    finalize_bar_figure,
    set_wrapped_ax_title,
)
from plot_provenance import panel_rows_label  # noqa: E402
from roster_pressure_analysis import (  # noqa: E402
    add_roster_pressure,
    bin_table,
    fixed_edges,
    load_sources,
    make_cohorts,
)

AXIS_SPECS: dict[str, tuple[str, str, str]] = {
    "rp_shared": (
        "B4-shared",
        "roster pressure (shared, incl. self)",
        r"$\mathrm{RP}_{\mathrm{shared}}$",
    ),
    "rp_loo": (
        "B4-LOO",
        "roster pressure (LOO, self excluded)",
        r"$\mathrm{RP}_{\mathrm{LOO}}$",
    ),
    "loo_performance": (
        "B2",
        "z-scored poolq_loo (LOO mean perf)",
        r"$\mathrm{poolq\_loo}$",
    ),
}

TRIAL_THETA_QUANTILES = (0.80, 0.90, 0.93)


B4_AXES = frozenset({"rp_shared", "rp_loo"})

SENSITIVITY_GRID: tuple[dict, ...] = (
    {"theta_q": 0.85, "b2_bin": "equal_width", "b4_bin": "equal_width", "tag": "t85_ew10"},
    {"theta_q": 0.90, "b2_bin": "equal_width", "b4_bin": "equal_width", "tag": "t90_ew10"},
    {"theta_q": 0.93, "b2_bin": "equal_width", "b4_bin": "equal_width", "tag": "t93_ew10"},
    {"theta_q": 0.90, "b2_bin": "equal_width", "b4_bin": "quantile", "tag": "t90_b2ew_b4q10"},
    {"theta_q": 0.93, "b2_bin": "equal_width", "b4_bin": "quantile", "tag": "t93_b2ew_b4q10"},
)

BINARY_GRID: tuple[dict, ...] = (
    {"theta_q": 0.85, "b2_bin": "equal_width", "b4_bin": "quantile", "tag": "bin_t85_b2ew_b4q10"},
    {"theta_q": 0.90, "b2_bin": "equal_width", "b4_bin": "quantile", "tag": "bin_t90_b2ew_b4q10"},
    {"theta_q": 0.93, "b2_bin": "equal_width", "b4_bin": "quantile", "tag": "bin_t93_b2ew_b4q10"},
    {"theta_q": 0.90, "b2_bin": "equal_width", "b4_bin": "equal_width", "tag": "bin_t90_b2ew_b4ew10"},
)

PANEL_KEYS = ("athlete_id", "team_id", "season")
ROSTER_GROUPS = ("team_id", "season")


@dataclass
class ProbeMeta:
    theta_quantile: float
    gamma: float
    theta_ppm_z: float
    n_bins: int
    n_rows: int
    n_drafts: int
    panel: str
    y_mode: str
    seasons: str
    bin_method_b2: str = "equal_width"
    bin_method_b4: str = "equal_width"
    relevance_mode: str = "sigmoid"


def add_roster_pressure_binary(roster: pd.DataFrame, theta: float) -> pd.DataFrame:
    """Fraction of roster with A_h > theta (strict). Shared and LOO aggregates."""
    if not np.isfinite(theta):
        raise ValueError("theta must be finite.")
    frame = roster.copy()
    perf = pd.to_numeric(frame["perf"], errors="coerce")
    if frame.duplicated(PANEL_KEYS).any():
        raise ValueError("Roster needs unique athlete-team-season rows.")
    above = perf.gt(theta)
    frame["competitive_relevance"] = above.astype(float)
    frame.loc[~perf.notna(), "competitive_relevance"] = np.nan
    group = frame.groupby(list(ROSTER_GROUPS), sort=False)
    frame["roster_n"] = group.perf.transform("size")
    denominator = (frame.roster_n - 1).replace(0, np.nan)
    frame["loo_performance"] = (group.perf.transform("sum") - perf) / denominator
    frame["rp_shared"] = group.competitive_relevance.transform("mean")
    frame["rp_loo"] = (
        group.competitive_relevance.transform("sum") - frame.competitive_relevance
    ) / denominator
    return frame


def make_last_ps_cohort(
    sources: dict,
    theta_quantile: float,
    *,
    relevance_mode: str,
    gamma: float,
) -> tuple[pd.DataFrame, dict]:
    roster = sources["all"]
    theta = float(roster["perf"].quantile(theta_quantile))
    if relevance_mode == "binary":
        full = add_roster_pressure_binary(roster, theta)
    elif relevance_mode == "sigmoid":
        full = add_roster_pressure(roster, theta, gamma)
    else:
        raise ValueError(f"relevance_mode must be binary or sigmoid, got {relevance_mode!r}")
    wanted = pd.MultiIndex.from_frame(sources["last"][list(PANEL_KEYS)])
    last = full.set_index(list(PANEL_KEYS)).loc[wanted].reset_index()
    last["team_season_key"] = last["team_id"].astype(str) + ":" + last["season"].astype(str)
    meta = {
        "thresholds": {"all": theta},
        "theta_quantile": theta_quantile,
        "gamma": None if relevance_mode == "binary" else gamma,
        "relevance_mode": relevance_mode,
    }
    return last, meta


def _relevance_footer(meta: ProbeMeta) -> str:
    if meta.relevance_mode == "binary":
        return (
            f"θ=Q{meta.theta_quantile:g}(full-roster perf z)={meta.theta_ppm_z:.4f} · "
            "binary relevance 1{{A_h > θ}} · strict inequality · gamma not used"
        )
    return (
        f"θ=Q{meta.theta_quantile:g}(full-roster perf z)={meta.theta_ppm_z:.4f} · "
        f"gamma={meta.gamma:g} · sigmoid competitive relevance"
    )


def _bin_badge(bin_method: str, n_bins: int) -> str:
    prefix = "Q" if bin_method == "quantile" else "EW"
    return f"{prefix}{n_bins}"


def _weighted_bin_trend(tbl: pd.DataFrame) -> dict:
    x = tbl["bin"].to_numpy(dtype=float)
    y = tbl["draft_rate"].to_numpy(dtype=float)
    w = tbl["n"].to_numpy(dtype=float)
    if w.sum() == 0:
        return dict(rate_min=np.nan, rate_max=np.nan, rate_spread=np.nan, wcorr=np.nan, thin_bins=0)
    cov = np.average((x - x.mean()) * (y - y.mean()), weights=w)
    sx = np.sqrt(np.average((x - x.mean()) ** 2, weights=w))
    sy = np.sqrt(np.average((y - y.mean()) ** 2, weights=w))
    wcorr = cov / (sx * sy) if sx > 0 and sy > 0 else np.nan
    thin = int((tbl["n"] < 30).sum())
    return dict(
        rate_min=float(y.min()),
        rate_max=float(y.max()),
        rate_spread=float(y.max() - y.min()),
        wcorr=float(wcorr),
        thin_bins=thin,
    )


def _trial_theta_table(frame: pd.DataFrame, perf_col: str = "perf") -> pd.DataFrame:
    """Eligible vs drafted PPM-z support for named trial thetas."""
    perf = pd.to_numeric(frame[perf_col], errors="coerce")
    base = frame.loc[perf.notna()].copy()
    rows = []
    for q in TRIAL_THETA_QUANTILES:
        theta = float(base[perf_col].quantile(q))
        above = base[perf_col].gt(theta)
        prom = base.loc[base.Y_draft.eq(1)]
        rows.append(
            dict(
                theta_quantile=q,
                theta_ppm_z=theta,
                n_eligible=len(base),
                n_drafted=int(base.Y_draft.sum()),
                frac_above_eligible=float(above.mean()),
                n_drafted_above=int(prom.loc[prom[perf_col].gt(theta)].shape[0]),
                frac_above_drafted=(
                    float(prom[perf_col].gt(theta).mean()) if len(prom) else np.nan
                ),
            )
        )
    return pd.DataFrame(rows)


def _plot_theta_probe(frame: pd.DataFrame, meta: ProbeMeta, out_dir: Path) -> Path:
    perf = pd.to_numeric(frame["perf"], errors="coerce")
    work = frame.loc[perf.notna()].copy()
    drafted = work.loc[work.Y_draft.eq(1), "perf"]
    all_perf = work["perf"]
    lo, hi = float(all_perf.quantile(0.01)), float(all_perf.quantile(0.99))
    bins = np.linspace(lo, hi, 40)
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(
        all_perf,
        bins=bins,
        density=True,
        alpha=0.45,
        color="steelblue",
        label=f"All final-PS players (n={len(all_perf):,})",
    )
    ax.hist(
        drafted,
        bins=bins,
        density=True,
        alpha=0.55,
        color="darkorange",
        label=f"Ever drafted (n={len(drafted):,})",
    )
    for q in TRIAL_THETA_QUANTILES:
        t = float(all_perf.quantile(q))
        ax.axvline(t, color="gray", ls="--", lw=1, alpha=0.8)
        ax.text(
            t,
            ax.get_ylim()[1] * 0.92,
            f"Q{int(q * 100)}",
            ha="center",
            fontsize=8,
            rotation=90,
            va="top",
        )
    ax.axvline(meta.theta_ppm_z, color="crimson", ls="-", lw=2, label=f"Run θ (Q{meta.theta_quantile:.2f})")
    set_wrapped_ax_title(
        ax,
        [
            "MBB B4 probe · own performance (PPM z within season)",
            f"final-season PS only · ever-draft Y · {meta.seasons}",
        ],
        fontsize=10,
        pad=10,
        fontweight="bold",
    )
    ax.set_xlabel("Own performance (PPM, z-scored within season)")
    ax.set_ylabel("Density")
    ax.legend(loc="upper left", fontsize=8)
    ax.grid(axis="y", alpha=0.25)
    probe_note = (
        "θ probe · binary threshold context · not a HERO panel"
        if meta.relevance_mode == "binary"
        else f"θ probe · gamma={meta.gamma:g} · not a HERO panel"
    )
    finalize_bar_figure(fig, [probe_note], rotated_x=False, top=0.88)
    path = out_dir / "B4_theta_probe_perf_ppm_z.png"
    fig.savefig(path, dpi=PLOT_DPI, facecolor="white")
    plt.close(fig)
    return path


def _hero_table(frame: pd.DataFrame, axis: str, n_bins: int, bin_method: str) -> pd.DataFrame:
    use = frame.loc[frame[axis].notna() & frame.Y_draft.notna()].copy()
    method = "quantile" if bin_method == "quantile" else "EW"
    edges = (
        fixed_edges(use[axis].to_numpy(), n_bins) if method == "EW" else None
    )
    table, _, _ = bin_table(use, axis, method=method, n_bins=n_bins, edges=edges)
    table = table.rename(columns={"rate": "draft_rate", "x": "x_center"})
    table["vent"] = table["bin"] - 1
    return table


def _plot_b4_hero(
    roster_tbl: pd.DataFrame,
    *,
    axis: str,
    meta: ProbeMeta,
    out_dir: Path,
    output_tag: str,
) -> tuple[Path, Path]:
    b_tag, band_label, xtex = AXIS_SPECS[axis]
    fig, ax = plt.subplots(figsize=(10.5, 5.8))
    x = roster_tbl["vent"].to_numpy(dtype=float) + 1
    y = roster_tbl["draft_rate"].to_numpy(dtype=float)
    counts = roster_tbl["n"].to_numpy(dtype=int)
    bar_colors = count_weighted_bar_colors(counts, cmap_name="Blues")
    ax.bar(x, y, color=bar_colors, edgecolor="white", alpha=0.92, width=0.85)
    annotate_bar_n(ax, x, y, counts, bar_colors)
    ax.set_xticks(x)
    bin_method = meta.bin_method_b4 if axis in B4_AXES else meta.bin_method_b2
    bin_badge = _bin_badge(bin_method, meta.n_bins)
    tick_fmt = [f"{v:.3f}" for v in roster_tbl["x_center"]]
    if bin_method == "quantile":
        tick_fmt = [str(int(b)) for b in roster_tbl["bin"]]
    ax.set_xticklabels(tick_fmt, fontsize=7, rotation=45, ha="right")
    ax.set_xlabel(rf"{xtex} bin midpoint · {bin_badge}", labelpad=2)
    ax.set_ylabel(r"Mean $Y_{\mathrm{draft}}$")
    set_wrapped_ax_title(
        ax,
        [
            f"MBB HERO · {b_tag} · full sample · {band_label}",
            (
                f"{panel_rows_label('last-ps')} · {bin_badge} · "
                f"min20 mg10 · winsor 0.01–0.99 · POST-QC panel · Y=ever"
            ),
        ],
        fontsize=10,
        pad=10,
        fontweight="bold",
    )
    ax.grid(axis="y", alpha=0.25, linewidth=0.5)
    finalize_bar_figure(
        fig,
        [
            (
                f"MBB HERO · {b_tag} · {meta.seasons} · {bin_badge} · "
                f"n={meta.n_rows:,} · drafts={meta.n_drafts:,}"
            ),
            _relevance_footer(meta),
        ],
        rotated_x=True,
        top=0.86,
    )
    slug = "q" if bin_method == "quantile" else "ew"
    stem = f"HERO_{axis}_{slug}{meta.n_bins}_last_ps_ever_{output_tag}"
    png = out_dir / f"{stem}.png"
    fig.savefig(png, dpi=PLOT_DPI, facecolor="white")
    plt.close(fig)
    prov = {
        "phase": "1A_mbb_b4_canonical_probe",
        "axis": axis,
        "b_axis_tag": b_tag,
        **asdict(meta),
        "bins": roster_tbl.to_dict(orient="records"),
    }
    json_path = out_dir / f"{stem}_provenance.json"
    json_path.write_text(json.dumps(prov, indent=2))
    return png, json_path


def _load_panel_sources(*, n_bins: int, refresh_sources: bool, skip_verify: bool) -> dict:
    if skip_verify:
        from pass_a_congestion_conditional import CctSpec, _prepare_panel
        from create_section_4_5_4_figure import load_verified_cohort

        base = dict(
            season_min=2009,
            season_max=2021,
            min_minutes=20,
            min_team_season_games=10,
            winsor_lo=0.01,
            winsor_hi=0.99,
            n_bins=n_bins,
            ai_lo=None,
            ai_hi=None,
        )
        sources = {
            "all": _prepare_panel(CctSpec(**base, dft=False)),
            "dft": _prepare_panel(CctSpec(**base, dft=True)),
        }
        last, _ = load_verified_cohort()
        sources["last"] = last
        return sources
    sources, _ = load_sources(refresh=refresh_sources)
    return sources


def run_probe(
    *,
    out_dir: Path,
    theta_quantile: float,
    gamma: float,
    n_bins: int,
    output_tag: str,
    refresh_sources: bool,
    skip_verify: bool,
    bin_method_b2: str = "equal_width",
    bin_method_b4: str = "equal_width",
    relevance_mode: str = "sigmoid",
    sources: dict | None = None,
) -> dict:
    if sources is None:
        sources = _load_panel_sources(
            n_bins=n_bins, refresh_sources=refresh_sources, skip_verify=skip_verify
        )

    if relevance_mode == "sigmoid":
        cohorts, meta = make_cohorts(sources, theta_quantile, gamma)
        frame = cohorts[9].copy()
    else:
        frame, meta = make_last_ps_cohort(
            sources, theta_quantile, relevance_mode=relevance_mode, gamma=gamma
        )
    theta = float(meta["thresholds"]["all"])
    probe_meta = ProbeMeta(
        theta_quantile=theta_quantile,
        gamma=gamma,
        theta_ppm_z=theta,
        n_bins=n_bins,
        n_rows=len(frame),
        n_drafts=int(frame.Y_draft.sum()),
        panel="last-ps",
        y_mode="ever",
        seasons="2009–2021",
        bin_method_b2=bin_method_b2,
        bin_method_b4=bin_method_b4,
        relevance_mode=relevance_mode,
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    theta_tbl = _trial_theta_table(frame)
    theta_tbl.to_csv(out_dir / "trial_theta_quantiles.csv", index=0)
    theta_png = _plot_theta_probe(frame, probe_meta, out_dir)

    outputs: dict[str, str] = {"theta_probe_png": str(theta_png)}
    trend_rows: list[dict] = []
    for axis in ("rp_shared", "rp_loo", "loo_performance"):
        bm = bin_method_b4 if axis in B4_AXES else bin_method_b2
        tbl = _hero_table(frame, axis, n_bins, bm)
        png, prov = _plot_b4_hero(tbl, axis=axis, meta=probe_meta, out_dir=out_dir, output_tag=output_tag)
        outputs[f"{axis}_png"] = str(png)
        outputs[f"{axis}_provenance"] = str(prov)
        trend_rows.append(
            dict(
                output_tag=output_tag,
                theta_quantile=theta_quantile,
                axis=axis,
                b_axis_tag=AXIS_SPECS[axis][0],
                bin_method=bm,
                **_weighted_bin_trend(tbl),
            )
        )
    pd.DataFrame(trend_rows).to_csv(out_dir / "axis_trend_summary.csv", index=False)

    summary = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "theta_selected_quantile": theta_quantile,
        "gamma": gamma,
        "n_bins": n_bins,
        "bin_method_b2": bin_method_b2,
        "bin_method_b4": bin_method_b4,
        "relevance_mode": relevance_mode,
        "thresholds": meta.get("thresholds"),
        "outputs": outputs,
        "trial_theta_csv": str(out_dir / "trial_theta_quantiles.csv"),
        "axis_trend_csv": str(out_dir / "axis_trend_summary.csv"),
    }
    (out_dir / "run_summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    return summary


def run_sensitivity_grid(
    *,
    output_root: Path,
    gamma: float,
    n_bins: int,
    refresh_sources: bool,
    skip_verify: bool,
    grid: tuple[dict, ...],
    relevance_mode: str,
) -> Path:
    sources = _load_panel_sources(n_bins=n_bins, refresh_sources=refresh_sources, skip_verify=skip_verify)
    all_trends: list[pd.DataFrame] = []
    for spec in grid:
        tag = spec["tag"]
        print(f"\n=== sensitivity run: {tag} ===", flush=True)
        summary = run_probe(
            out_dir=output_root / tag,
            theta_quantile=float(spec["theta_q"]),
            gamma=gamma,
            n_bins=n_bins,
            output_tag=tag,
            refresh_sources=refresh_sources,
            skip_verify=skip_verify,
            bin_method_b2=spec["b2_bin"],
            bin_method_b4=spec["b4_bin"],
            relevance_mode=relevance_mode,
            sources=sources,
        )
        trend_path = Path(summary["axis_trend_csv"])
        if trend_path.is_file():
            all_trends.append(pd.read_csv(trend_path))
    master = pd.concat(all_trends, ignore_index=True) if all_trends else pd.DataFrame()
    master_path = output_root / "sensitivity_summary.csv"
    master.to_csv(master_path, index=False)
    print(f"\nWrote {master_path}", flush=True)
    return master_path


def main() -> None:
    parser = argparse.ArgumentParser(description="MBB B4 canonical probe (Phase 1A)")
    parser.add_argument("--output-root", type=Path, default=DEFAULT_OUT)
    parser.add_argument("--output-tag", default="b4_canonical_probe")
    parser.add_argument("--theta-quantile", type=float, default=0.93)
    parser.add_argument("--gamma", type=float, default=2.0)
    parser.add_argument("--n-bins", type=int, default=10)
    parser.add_argument("--b2-binning", choices=("equal_width", "quantile"), default="equal_width")
    parser.add_argument("--b4-binning", choices=("equal_width", "quantile"), default="equal_width")
    parser.add_argument(
        "--relevance",
        choices=("sigmoid", "binary"),
        default="sigmoid",
        help="Sigmoid (gamma) vs binary 1{{A_h > theta}} roster pressure.",
    )
    parser.add_argument("--sensitivity-grid", action="store_true", help="Run predefined sigmoid θ × binning grid.")
    parser.add_argument(
        "--binary-grid",
        action="store_true",
        help="Run predefined binary-relevance grid (no gamma).",
    )
    parser.add_argument("--refresh-sources", action="store_true")
    parser.add_argument(
        "--skip-verify",
        action="store_true",
        help="Skip VECTOR fingerprint verification; rebuild panel from pass_a_congestion.",
    )
    args = parser.parse_args()
    if args.binary_grid:
        grid_root = args.output_root / "binary_grid"
        run_sensitivity_grid(
            output_root=grid_root,
            gamma=args.gamma,
            n_bins=args.n_bins,
            refresh_sources=args.refresh_sources,
            skip_verify=args.skip_verify,
            grid=BINARY_GRID,
            relevance_mode="binary",
        )
        return
    if args.sensitivity_grid:
        grid_root = args.output_root / "sensitivity_grid"
        run_sensitivity_grid(
            output_root=grid_root,
            gamma=args.gamma,
            n_bins=args.n_bins,
            refresh_sources=args.refresh_sources,
            skip_verify=args.skip_verify,
            grid=SENSITIVITY_GRID,
            relevance_mode="sigmoid",
        )
        return
    run_dir = args.output_root / args.output_tag
    run_probe(
        out_dir=run_dir,
        theta_quantile=args.theta_quantile,
        gamma=args.gamma,
        n_bins=args.n_bins,
        output_tag=args.output_tag,
        refresh_sources=args.refresh_sources,
        skip_verify=args.skip_verify,
        bin_method_b2=args.b2_binning,
        bin_method_b4=args.b4_binning,
        relevance_mode=args.relevance,
    )


if __name__ == "__main__":
    main()