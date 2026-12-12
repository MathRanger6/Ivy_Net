"""Shared bar-chart layout for HERO / CCT / elite-pond figures."""

from __future__ import annotations

import textwrap
from typing import Iterable

import matplotlib.pyplot as plt
import numpy as np

PLOT_DPI = 300
DEFAULT_BAR_FIGSIZE = (10.5, 5.8)
MANUSCRIPT_TALL_FIGSIZE = (10.5, 12.5)
# Display floor for zero draft-rate bins on log-y (0.01%).
LOG_Y_RATE_FLOOR = 1e-4
# Wrap only when line would exceed typical axes width (~10.5 in figure).
TITLE_WRAP_CHARS = 78
FOOTER_WRAP_CHARS = 96


def configure_linear_draft_rate_yaxis(
    ax,
    y: np.ndarray,
    *,
    display_max: float | None = None,
    headroom: float = 1.12,
    tick_step: float | None = None,
) -> float:
    """Linear draft-rate axis (not log). ``display_max`` caps ymax to recover mid-bin geometry."""
    from matplotlib.ticker import FuncFormatter, MultipleLocator

    y = np.asarray(y, dtype=float)
    data_max = float(np.nanmax(y)) if y.size else 0.0
    if display_max is not None and display_max > 0:
        ymax = float(display_max)
    else:
        ymax = max(0.05, data_max * headroom)
    ax.set_ylim(0.0, ymax)
    if tick_step is not None and tick_step > 0:
        ax.yaxis.set_major_locator(MultipleLocator(tick_step))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _p: f"{v:.0%}"))
    return ymax


def configure_log_draft_rate_yaxis(
    ax,
    y: np.ndarray,
    *,
    floor: float = LOG_Y_RATE_FLOOR,
    ceiling: float | None = None,
    headroom: float = 1.35,
) -> tuple[float, float]:
    """Log10 draft-rate axis; zeros plot at ``floor``."""
    from matplotlib.ticker import FuncFormatter, LogLocator

    y = np.asarray(y, dtype=float)
    data_max = float(np.nanmax(y)) if y.size else floor
    y_floor = float(floor)
    if y_floor <= 0:
        y_floor = LOG_Y_RATE_FLOOR
    ymax = float(ceiling) if ceiling is not None and ceiling > y_floor else max(y_floor * 10, data_max * headroom)
    ax.set_yscale("log")
    ax.set_ylim(y_floor, ymax)
    ax.yaxis.set_major_locator(LogLocator(base=10, numticks=12))
    ax.yaxis.set_minor_locator(LogLocator(base=10, subs=np.arange(2, 10) * 0.1, numticks=12))

    def _pct_log_tick(v: float, _pos) -> str:
        if not np.isfinite(v) or v <= 0:
            return ""
        if v >= 0.01:
            return f"{v:.0%}"
        return f"{v:.2%}"

    ax.yaxis.set_major_formatter(FuncFormatter(_pct_log_tick))
    return y_floor, ymax


def _bar_heights_for_log_y(y: np.ndarray, *, floor: float) -> np.ndarray:
    y = np.asarray(y, dtype=float)
    floor_f = float(floor)
    return np.where(y > 0, y, floor_f)


def label_rates_above_y_cap(
    ax,
    x: np.ndarray,
    y: np.ndarray,
    *,
    y_cap: float,
    min_excess: float = 1e-6,
) -> None:
    """When bars clip at ``y_cap``, stamp the true rate just below the axis top."""
    for xi, yi in zip(x, y):
        yi_f = float(yi)
        if yi_f > float(y_cap) + min_excess:
            ax.text(
                xi,
                y_cap * 0.98,
                f"{yi_f:.1%}",
                ha="center",
                va="top",
                fontsize=7.5,
                color="0.12",
                fontweight="bold",
                clip_on=True,
            )


def plot_rate_bars_hero(
    ax,
    x: np.ndarray,
    y: np.ndarray,
    counts: np.ndarray,
    bar_colors: list,
    *,
    y_scale: str = "linear",
    y_display_max: float | None = None,
    tick_step: float | None = None,
    log_y_ceiling: float | None = None,
    width: float = 0.85,
) -> float:
    """Bars + draft-rate y-axis + n labels (linear or log)."""
    scale = str(y_scale).strip().lower()
    if scale == "log":
        y_floor, y_top = configure_log_draft_rate_yaxis(
            ax,
            y,
            ceiling=log_y_ceiling,
        )
        y_plot = _bar_heights_for_log_y(y, floor=y_floor)
        ax.bar(x, y_plot, color=bar_colors, edgecolor="white", alpha=0.92, width=width)
        for xi, yi, yp in zip(x, y, y_plot):
            yi_f = float(yi)
            if yi_f <= 0:
                ax.text(
                    xi,
                    yp * 1.45,
                    "0%",
                    ha="center",
                    va="bottom",
                    fontsize=7,
                    color="0.35",
                    clip_on=True,
                )
            elif yi_f >= 0.02:
                ax.text(
                    xi,
                    min(yi_f * 1.12, y_top * 0.92),
                    f"{yi_f:.1%}",
                    ha="center",
                    va="bottom",
                    fontsize=6.5,
                    color="0.2",
                    clip_on=True,
                )
        annotate_bar_n(ax, x, y_plot, counts, bar_colors, log_y=True)
        return y_top
    y_cap = configure_linear_draft_rate_yaxis(
        ax,
        y,
        display_max=y_display_max,
        tick_step=tick_step,
    )
    ax.bar(x, y, color=bar_colors, edgecolor="white", alpha=0.92, width=width)
    if y_display_max is not None:
        label_rates_above_y_cap(ax, x, y, y_cap=y_cap)
    annotate_bar_n(ax, x, y, counts, bar_colors)
    return y_cap


def wrap_lines(text: str, width: int) -> list[str]:
    t = str(text).strip()
    if not t:
        return []
    return textwrap.wrap(t, width=width)


def set_wrapped_ax_title(
    ax,
    lines: Iterable[str],
    *,
    fontsize: float = 10,
    pad: float = 8,
    fontweight: str | None = None,
) -> None:
    parts: list[str] = []
    for line in lines:
        parts.extend(wrap_lines(line, TITLE_WRAP_CHARS) or [""])
    title_kw: dict = {"fontsize": fontsize, "pad": pad}
    if fontweight is not None:
        title_kw["fontweight"] = fontweight
    ax.set_title("\n".join(parts), **title_kw)


def stamp_wrapped_footer(
    fig,
    lines: Iterable[str],
    *,
    margin_floor: float = 0.003,
    fontsize: float = 7.5,
    line_spacing: float = 0.016,
    text_height: float = 0.014,
) -> float:
    """Stamp footer lines at figure bottom; return top of footer block (figure coords)."""
    wrapped: list[str] = []
    for line in lines:
        wrapped.extend(wrap_lines(line, FOOTER_WRAP_CHARS) or [""])
    wrapped = [w for w in wrapped if w.strip()]
    for i, line in enumerate(wrapped):
        fig.text(
            0.5,
            margin_floor + i * line_spacing,
            line,
            ha="center",
            va="bottom",
            fontsize=fontsize,
            color="0.35",
        )
    if not wrapped:
        return margin_floor
    return margin_floor + (len(wrapped) - 1) * line_spacing + text_height


def layout_bar_figure(
    fig,
    *,
    top: float = 0.90,
    bottom: float = 0.11,
    left: float = 0.10,
    right: float = 0.96,
    footer_lines: int = 0,
    rotated_x: bool = False,
) -> None:
    """Legacy helper — prefer ``finalize_bar_figure`` for footer + margin together."""
    if rotated_x:
        bottom = 0.19 if footer_lines >= 2 else 0.17
    elif footer_lines >= 3:
        bottom = 0.13
    fig.subplots_adjust(top=top, bottom=bottom, left=left, right=right)


def finalize_bar_figure(
    fig,
    footer_lines: Iterable[str],
    *,
    rotated_x: bool = False,
    top: float = 0.90,
    left: float = 0.10,
    right: float = 0.96,
) -> None:
    """Footer pinned to figure bottom; axes bottom margin fits x-label (+ rotated ticks)."""
    wrapped: list[str] = []
    for line in footer_lines:
        wrapped.extend(wrap_lines(line, FOOTER_WRAP_CHARS) or [""])
    wrapped = [w for w in wrapped if w.strip()]
    n = len(wrapped)
    if rotated_x:
        bottom = 0.22 if n >= 3 else (0.20 if n >= 2 else 0.18)
    elif n >= 3:
        bottom = 0.18
    elif n >= 2:
        bottom = 0.20
    else:
        bottom = 0.13
    fig.subplots_adjust(top=top, bottom=bottom, left=left, right=right)
    if wrapped:
        stamp_wrapped_footer(fig, wrapped)


def format_poolq_tick(val: float) -> str:
    v = float(val)
    if not np.isfinite(v):
        return ""
    if abs(v) < 1.5:
        return f"{v:.2f}"
    return f"{v:.2g}"


def count_weighted_bar_colors(counts: np.ndarray, *, cmap_name: str = "Blues") -> list:
    n = np.asarray(counts, dtype=float)
    if n.size == 0:
        return []
    lo, hi = float(n.min()), float(n.max())
    cmap = plt.get_cmap(cmap_name)
    if hi <= lo:
        return [cmap(0.65) for _ in n]
    norm = plt.Normalize(vmin=lo, vmax=hi)
    levels = 0.28 + 0.67 * norm(n)
    return [cmap(float(v)) for v in levels]


def label_color_for_bar(facecolor) -> str:
    from matplotlib.colors import to_rgba

    rgba = to_rgba(facecolor)
    lum = 0.299 * float(rgba[0]) + 0.587 * float(rgba[1]) + 0.114 * float(rgba[2])
    return "0.15" if lum > 0.62 else "white"


def annotate_bar_n(
    ax,
    x: np.ndarray,
    y: np.ndarray,
    counts: np.ndarray,
    bar_colors: list,
    *,
    log_y: bool = False,
) -> None:
    ymin, ymax = ax.get_ylim()
    if log_y and ymin > 0 and ymax > ymin:
        log_lo, log_hi = np.log10(ymin), np.log10(ymax)
        span = log_hi - log_lo
        for i, (xi, yi, n) in enumerate(zip(x, y, counts)):
            ni = int(n)
            if ni <= 0:
                continue
            yi_f = max(float(yi), ymin)
            bar_log = np.log10(yi_f) - log_lo
            if bar_log < span * 0.35:
                y_pos = yi_f * 1.25
                rotation = 0
                fontsize = 7
                va = "bottom"
                color = "0.25"
            else:
                y_pos = 10 ** (log_lo + bar_log * 0.35)
                rotation = 90
                fontsize = 7.5
                va = "bottom"
                color = label_color_for_bar(bar_colors[i])
            ax.text(
                xi,
                y_pos,
                f"{ni:,}",
                ha="center",
                va=va,
                fontsize=fontsize,
                rotation=rotation,
                color=color,
                fontweight="bold",
                clip_on=True,
            )
        return
    span = ymax - ymin if ymax > ymin else 1.0
    for i, (xi, yi, n) in enumerate(zip(x, y, counts)):
        ni = int(n)
        if ni <= 0:
            continue
        yi_f = float(yi)
        inside_y = ymin + span * 0.22
        if yi_f < span * 0.12 or inside_y > yi_f * 0.85:
            y_pos = yi_f + span * 0.015
            rotation = 0
            fontsize = 7
            va = "bottom"
            color = "0.25"
        else:
            y_pos = inside_y
            rotation = 90
            fontsize = 7.5
            va = "bottom"
            color = label_color_for_bar(bar_colors[i])
        ax.text(
            xi,
            y_pos,
            f"{ni:,}",
            ha="center",
            va=va,
            fontsize=fontsize,
            rotation=rotation,
            color=color,
            fontweight="bold",
            clip_on=True,
        )
