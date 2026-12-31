"""Video-legible figures for the AFG2 progress video (notebook ``11``).

The analysis lives elsewhere in :mod:`afg.eda`; this module only draws already-computed
tables with large fonts and exports them as PNG with a fixed resolution, so that a script can
embed the files. Every ``plot_*`` function returns a :class:`~matplotlib.figure.Figure` and
never shows or saves it. Call them inside ``with video_style():``.
"""

from __future__ import annotations

from collections.abc import Collection, Iterator, Mapping, Sequence
from contextlib import contextmanager
from pathlib import Path
from typing import Any, cast

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.patches import Patch
from matplotlib.ticker import FuncFormatter, MultipleLocator, NullFormatter

from afg.eda.tables import format_thousands as _es

FIGURE_DPI = 150
_COLORS = ["#0173B2", "#DE8F05", "#029E73", "#D55E00"]  # colour-blind-safe (seaborn "colorblind")
_GREY = "#B4BAC0"  # de-emphasised bars next to a highlighted one

# Fixed colour of each experimental condition in every report figure. These four colours mean
# a condition and nothing else: series that are not conditions use the neutral greys below.
CONDITION_COLORS: dict[str, str] = {
    "C0": "#7F7F7F",  # grey: no supporting text
    "C1": "#0173B2",  # blue: conventional RAG over the text (the baseline)
    "C2": "#DE8F05",  # orange: automatic knowledge base
    "C3": "#029E73",  # green: base built from human decisions
}
NEUTRAL_DARK = "#2B2B2B"
NEUTRAL_MID = "#6E6E6E"
NEUTRAL_LIGHT = "#C8C8C8"


def apply_style() -> None:
    """Set the matplotlib defaults of the exploration notebooks (screen-sized, light grid)."""
    plt.rcParams.update(
        {
            "figure.figsize": (9, 4),
            "figure.dpi": 110,
            "axes.grid": True,
            "grid.alpha": 0.3,
            "axes.spines.top": False,
            "axes.spines.right": False,
        }
    )


@contextmanager
def video_style() -> Iterator[None]:
    """Matplotlib settings with large fonts and clean axes for a screen recording."""
    params: dict[str, Any] = {
        "font.size": 18,
        "axes.titlesize": 22,
        "axes.labelsize": 18,
        "xtick.labelsize": 16,
        "ytick.labelsize": 16,
        "legend.fontsize": 16,
        "figure.figsize": (12, 6.75),
        "axes.grid": True,
        "grid.alpha": 0.3,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
    }
    with plt.rc_context(cast("Any", params)):
        yield


@contextmanager
def report_style(*, compact: bool = False) -> Iterator[None]:
    """Matplotlib settings for a figure printed at page width in a written report.

    With ``compact`` the figure is drawn at the width it will be printed (about 16 cm) with
    9 to 10 pt text and 300 dpi, so that nothing is rescaled in the document.
    """
    params: dict[str, Any] = {
        "font.size": 12,
        "axes.titlesize": 14,
        "axes.labelsize": 12,
        "xtick.labelsize": 12,
        "ytick.labelsize": 12,
        "legend.fontsize": 11,
        "figure.figsize": (10, 4.6),
        "axes.grid": True,
        "grid.alpha": 0.3,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.axisbelow": True,
    }
    if compact:
        params.update(
            {
                "font.size": 9,
                "axes.titlesize": 10,
                "axes.labelsize": 9,
                "xtick.labelsize": 9,
                "ytick.labelsize": 9,
                "legend.fontsize": 8.5,
                "figure.figsize": (6.4, 3.6),
                "savefig.dpi": 300,
            }
        )
    with plt.rc_context(cast("Any", params)):
        yield


def save_figure(fig: Figure, path: Path, *, dpi: int = FIGURE_DPI) -> Path:
    """Save ``fig`` as a deterministic PNG (no software/time metadata); create the folder."""
    path = Path(path)
    if path.suffix.lower() != ".png":
        raise ValueError(f"figures are exported as png, got {path.suffix!r}")
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=dpi, format="png", bbox_inches="tight", metadata={"Software": None})
    return path


def save_untitled(fig: Figure, path: Path, *, dpi: int = FIGURE_DPI) -> Path:
    """Save ``fig`` as a PNG without its main title (for slides that already carry it).

    Only the title of each axes is hidden while saving; any subtitle (a text, not a title) is
    kept and the figure is left exactly as it was.
    """
    # The left-aligned title artist is hidden (not blanked) so its padding survives the save.
    titles = [ax._left_title for ax in fig.axes]  # type: ignore[attr-defined]
    for title in titles:
        title.set_visible(False)
    try:
        return save_figure(fig, path, dpi=dpi)
    finally:
        for title in titles:
            title.set_visible(True)


def plot_level_sizes(sizes: Mapping[str, int], *, title: str = "") -> Figure:
    """Horizontal bars with the number of rows of each analysis level, on a log axis."""
    fig, ax = plt.subplots()
    labels = list(sizes)
    values = list(sizes.values())
    ax.barh(labels, values, color=_COLORS[0])
    ax.set_xscale("log")
    ax.invert_yaxis()
    ax.set_xlabel("Número de registros (escala logarítmica)")
    ax.grid(axis="y", visible=False)
    for y, value in enumerate(values):
        ax.text(value * 1.1, y, _es(value), va="center")
    ax.set_xlim(right=max(values) * 4)
    if title:
        ax.set_title(title, loc="left")
    return fig


def plot_rate_by_bin(rates: pd.DataFrame, *, xlabel: str, ylabel: str, title: str = "") -> Figure:
    """Bars of ``rate`` (as a percentage) per ``bin``; the table comes from ``rate_by_bin``."""
    fig, ax = plt.subplots()
    percent = rates["rate"] * 100
    ax.bar(rates["bin"].astype(str), percent, color=_COLORS[3])
    for x, value in enumerate(percent):
        ax.text(x, value, f"{_es(value, 1)} %", ha="center", va="bottom")
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.set_ylim(0, percent.max() * 1.2 if percent.max() > 0 else 1)
    if title:
        ax.set_title(title, loc="left")
    return fig


def plot_rate_lines(
    table: pd.DataFrame,
    series: Mapping[str, str],
    *,
    xlabel: str,
    ylabel: str,
    title: str = "",
    x: str = "bin",
) -> Figure:
    """One line per entry of ``series`` (legend label -> rate column), in percent."""
    fig, ax = plt.subplots()
    for color, (label, column) in zip(_COLORS[3::-1], series.items(), strict=False):
        ax.plot(
            table[x].astype(str), table[column] * 100, marker="o", lw=3, color=color, label=label
        )
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.18), frameon=False)
    if title:
        ax.set_title(title, loc="left")
    return fig


def plot_funnel(
    stages: Mapping[str, int],
    *,
    hours: Sequence[float],
    control_survives: Sequence[bool | None],
    control_label: str,
    title: str = "",
) -> Figure:
    """Horizontal funnel: one bar per filtering stage, from the whole universe to the final set.

    Each bar is annotated with its count, its share of the first stage and the annotation
    ``hours`` it implies. ``control_survives`` holds, per stage, whether the control case
    (``control_label``) is still present (``True``/``False``) or ``None`` when the stage
    has no verdict (the unfiltered universe).
    """
    labels = list(stages)
    counts = list(stages.values())
    if len(hours) != len(labels) or len(control_survives) != len(labels):
        raise ValueError("hours and control_survives need one value per stage")
    fig, ax = plt.subplots()
    ax.barh(labels, counts, color=_COLORS[0], height=0.55)
    ax.invert_yaxis()
    ax.grid(visible=False)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    total = counts[0]
    pad = total * 0.015
    for y, (count, hrs, survives) in enumerate(zip(counts, hours, control_survives, strict=True)):
        ax.text(
            count + pad,
            y - 0.08,
            f"{_es(count)} pares ({_es(count / total * 100, 1)} %) · {_es(hrs, 1)} h",
            va="center",
            fontweight="bold",
        )
        if survives is not None:
            ax.text(
                count + pad,
                y + 0.24,
                f"{control_label}: {'se conserva' if survives else 'se pierde'}",
                va="center",
                fontsize=15,
                color=_COLORS[2] if survives else _COLORS[3],
            )
    ax.set_xlim(right=total * 1.9)
    if title:
        ax.set_title(title, loc="left")
    return fig


def plot_position_boxes(
    df: pd.DataFrame, value: str, *, ylabel: str, position: str = "position", title: str = ""
) -> Figure:
    """Box plot of ``value`` for each meeting position a-d, with the median written above."""
    order = ["a", "b", "c", "d"]
    fig, ax = plt.subplots()
    groups = [df.loc[df[position] == p, value].dropna() for p in order]
    ax.boxplot(
        groups,
        tick_labels=order,
        widths=0.5,
        patch_artist=True,
        boxprops={"facecolor": "#9CC5E0"},
        medianprops={"color": "black", "lw": 2.5},
    )
    top = max(g.max() for g in groups)
    for i, g in enumerate(groups, start=1):
        ax.text(i, g.max() + top * 0.03, _es(g.median(), 1), ha="center", va="bottom")
    ax.set_xlabel("Posición de la reunión en la serie")
    ax.set_ylabel(ylabel)
    ax.set_ylim(top=top * 1.15)
    if title:
        ax.set_title(title, loc="left")
    return fig


def _comma_axis(axis: Any) -> None:
    """Write the tick labels of a linear axis with a Spanish decimal comma."""
    axis.set_major_formatter(
        FuncFormatter(lambda v, _: _es(v) if float(v).is_integer() else _es(v, 1))
    )


def _format_value(value: float) -> str:
    """Spanish number: no decimals for a whole value, one decimal otherwise."""
    return _es(value) if float(value).is_integer() else _es(value, 1)


def plot_grouped_bars(
    categories: Sequence[str],
    groups: Mapping[str, Sequence[float]],
    *,
    ylabel: str,
    title: str = "",
    ylim: tuple[float, float] | None = None,
    decimals: int | None = None,
) -> Figure:
    """Bars of several groups side by side for each category, each bar labelled with its value.

    ``groups`` maps a group name to one value per category (NaN leaves a gap without a label).
    Labels show a whole value with no decimals and any other with one, unless ``decimals``
    fixes the precision of every label (for values such as an F1 of 0,289).

    Raises:
        ValueError: if a group does not have one value per category.
    """
    for name, values in groups.items():
        if len(values) != len(categories):
            raise ValueError(f"group {name!r} needs one value per category ({len(categories)}).")
    fig, ax = plt.subplots()
    width = 0.8 / max(len(groups), 1)
    for i, (name, values) in enumerate(groups.items()):
        offset = (i - (len(groups) - 1) / 2) * width
        xs = [x + offset for x in range(len(categories))]
        ax.bar(xs, values, width=width * 0.92, label=name, color=_COLORS[i % len(_COLORS)])
        for x, value in zip(xs, values, strict=True):
            if not pd.isna(value):
                label = _format_value(value) if decimals is None else _es(value, decimals)
                ax.text(x, value, label, ha="center", va="bottom", fontsize=14)
    ax.set_xticks(range(len(categories)), list(categories))
    ax.set_ylabel(ylabel)
    if ylim is not None:
        ax.set_ylim(*ylim)
    _comma_axis(ax.yaxis)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=len(groups), frameon=False)
    if title:
        ax.set_title(title, loc="left")
    return fig


def plot_labeled_scatter(
    points: Sequence[tuple[str, float, float]],
    *,
    xlabel: str,
    ylabel: str,
    title: str = "",
    log_x: bool = False,
) -> Figure:
    """Scatter of ``(label, x, y)`` points, each written next to its marker."""
    fig, ax = plt.subplots()
    xs = [p[1] for p in points]
    ys = [p[2] for p in points]
    ax.scatter(xs, ys, s=160, color=_COLORS[0], zorder=3)
    # Labels of the upper half of the points go above their marker and the rest below, so
    # neighbours that are close in x (but not in y) never overlap.
    median_y = sorted(ys)[len(ys) // 2]
    for label, x, y in points:
        offset = (10, 10) if y >= median_y else (10, -26)
        ax.annotate(label, (x, y), xytext=offset, textcoords="offset points", fontsize=16)
    if log_x:
        ax.set_xscale("log")
        _plain_log_axis(ax.xaxis, min(xs), max(xs))
    ax.yaxis.set_major_locator(MultipleLocator(0.05))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 2)))
    ax.margins(y=0.15)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    if title:
        ax.set_title(title, loc="left")
    return fig


def plot_hbars(
    values: Mapping[str, float],
    *,
    annotations: Sequence[str],
    xlabel: str,
    title: str = "",
    log_x: bool = False,
    highlight: Collection[str] | None = None,
    subtitle: str = "",
    color: str | None = None,
) -> Figure:
    """Horizontal bars in the given order, each followed by its annotation text.

    ``color`` replaces the accent colour (for figures whose bars are not a condition).

    With ``highlight`` the named bars keep the accent colour and the others turn grey, so the
    eye lands on the key value; ``subtitle`` adds a second line under the title.

    Raises:
        ValueError: if ``annotations`` does not have one text per bar or ``highlight`` names a
            bar that does not exist.
    """
    if len(annotations) != len(values):
        raise ValueError("annotations needs one text per bar.")
    if highlight is not None and not set(highlight) <= set(values):
        raise ValueError(f"highlight names unknown bars: {sorted(set(highlight) - set(values))}.")
    fig, ax = plt.subplots()
    labels = list(values)
    widths = list(values.values())
    accent = _COLORS[0] if color is None else color
    colors = [accent if highlight is None or k in highlight else _GREY for k in labels]
    ax.barh(labels, widths, color=colors, height=0.6)
    ax.invert_yaxis()
    if log_x:
        ax.set_xscale("log")
        _plain_log_axis(ax.xaxis, min(widths), max(widths))
    else:
        _comma_axis(ax.xaxis)
    ax.grid(axis="y", visible=False)
    gap = max(widths) * 0.015
    for y, (width, text) in enumerate(zip(widths, annotations, strict=True)):
        ax.text(width * 1.08 if log_x else width + gap, y, text, va="center")
    ax.set_xlim(right=max(widths) * (6 if log_x else 1.35))
    ax.set_xlabel(xlabel)
    if title:
        ax.set_title(title, loc="left", pad=40 if subtitle else 6)
    if subtitle:
        ax.text(0, 1.03, subtitle, transform=ax.transAxes, va="bottom", color="#444444")
    return fig


# Landis and Koch (1977) reading of Cohen's kappa: (lower, upper, Spanish name).
KAPPA_BANDS = (
    (0.0, 0.4, "Leve o aceptable"),
    (0.4, 0.6, "Moderado"),
    (0.6, 0.8, "Sustancial"),
    (0.8, 1.0, "Casi perfecto"),
)


def plot_kappa_bands(
    kappas: Mapping[str, float], *, highlight: Collection[str] | None = None, title: str = ""
) -> Figure:
    """Bars of Cohen's kappa from zero, over the Landis and Koch agreement bands.

    Each bar carries its value; with ``highlight`` the other bars turn grey.

    Raises:
        ValueError: if a kappa is undefined (NaN): it must not be drawn as a bar.
    """
    if any(pd.isna(k) for k in kappas.values()):
        raise ValueError("an undefined kappa (NaN) cannot be drawn as a bar.")
    fig, ax = plt.subplots()
    n = len(kappas)
    for i, (low, high, name) in enumerate(KAPPA_BANDS):
        ax.axhspan(low, high, color="#EEF1F4" if i % 2 == 0 else "#E2E7EC", zorder=0)
        ax.text(n + 0.45, (low + high) / 2, name, ha="right", va="center", color="#555555")
    colors = [_COLORS[0] if highlight is None or k in highlight else _GREY for k in kappas]
    ax.bar(list(kappas), list(kappas.values()), width=0.5, color=colors, zorder=3)
    for x, value in enumerate(kappas.values()):
        ax.text(x, value + 0.015, _es(value, 3), ha="center", va="bottom", fontweight="bold")
    ax.set_xlim(-0.6, n + 0.5)
    ax.set_ylim(0, 1)
    ax.set_ylabel("Kappa de Cohen")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 1)))
    ax.grid(visible=False)
    if title:
        ax.set_title(title, loc="left")
    return fig


def _pct(value: float) -> str:
    """Spanish percentage with one decimal, e.g. ``47,0 %``."""
    return f"{_es(value * 100, 1)} %"


def plot_role_authorship(roles: pd.DataFrame, *, title: str = "") -> Figure:
    """Two panels: share of decision acts by role (all series) and the PM share per site.

    ``roles`` is the table of :func:`afg.audit.role_authorship` (columns ``role``, ``site``,
    ``share``; the ``ALL`` site is the cross-site aggregate). The left panel orders roles by
    descending share; the right one shows the PM share of each recording site.

    Raises:
        ValueError: if a required column is missing.
    """
    missing = {"role", "site", "share"} - set(roles.columns)
    if missing:
        raise ValueError(
            f"roles needs the columns role, site and share (missing {sorted(missing)})."
        )
    overall = roles[roles["site"] == "ALL"].sort_values("share", ascending=False)
    pm_sites = roles[(roles["role"] == "PM") & (roles["site"] != "ALL")].sort_values("site")
    fig, (left, right) = plt.subplots(1, 2, gridspec_kw={"width_ratios": [3, 2]})
    shares = overall["share"].to_numpy(dtype=float)
    colors = [_COLORS[0] if r == "PM" else "#9DB4C7" for r in overall["role"]]
    left.barh(list(overall["role"]), shares * 100, color=colors, height=0.62)
    left.invert_yaxis()
    for y, value in enumerate(shares):
        left.text(
            value * 100 + 1,
            y,
            _pct(value),
            va="center",
            zorder=4,
            bbox={"facecolor": "white", "edgecolor": "none", "pad": 1.5},
        )
    left.axvline(25, color="#555555", linestyle="--", linewidth=1)
    left.text(25.8, 2.5, "reparto uniforme (25 %)", fontsize=10, color="#555555", va="center")
    left.set_xlim(0, max(shares) * 100 * 1.25)
    left.grid(axis="y", visible=False)
    left.set_xlabel("% de los actos de diálogo que respaldan decisiones")
    left.set_title("Todas las series", loc="left", fontsize=12)
    pm = pm_sites["share"].to_numpy(dtype=float)
    right.bar(list(pm_sites["site"]), pm * 100, color=_COLORS[0], width=0.55)
    for x, value in enumerate(pm):
        right.text(x, value * 100 + 1, _pct(value), ha="center", va="bottom")
    right.axhline(25, color="#555555", linestyle="--", linewidth=1)
    right.set_ylim(0, max(max(pm) * 100 * 1.2, 30))
    right.grid(axis="x", visible=False)
    right.set_xlabel("Sitio de grabación")
    right.set_ylabel("% de los actos atribuidos al PM")
    right.set_title("PM por sitio (línea: reparto uniforme)", loc="left", fontsize=12)
    if title:
        fig.suptitle(title, x=0.01, ha="left", fontsize=14, fontweight="bold")
    fig.tight_layout()
    return fig


def plot_agreement_by_axis(
    rows: Sequence[tuple[str, int, float, float]],
    *,
    title: str = "",
    colors: tuple[str, str] | None = None,
    title_size: float = 14,
    panel_size: float = 12,
) -> Figure:
    """Two panels with Cohen's kappa and simple agreement for each annotated axis.

    ``rows`` holds ``(axis label, number of items, kappa, simple agreement in [0, 1])``. A NaN
    kappa (no variation in the labels) is drawn as an empty bar with the word ``indefinido``,
    never as zero. ``colors`` (kappa, agreement) replaces the default blue and orange, and the
    agreement bars are then hatched so that the panels also differ in grayscale; the sizes of
    the figure title and of the panel titles are parameters for print.
    """
    labels = [f"{name}\n({n} pares)" for name, n, _, _ in rows]
    kappas = [k for _, _, k, _ in rows]
    agree = [a for _, _, _, a in rows]
    fig, (kax, aax) = plt.subplots(1, 2, sharey=True)
    ys = list(range(len(rows)))
    kappa_color, agree_color = colors if colors is not None else (_COLORS[0], _COLORS[1])
    kax.barh(ys, [0.0 if pd.isna(k) else k for k in kappas], color=kappa_color, height=0.55)
    for y, k in zip(ys, kappas, strict=True):
        if pd.isna(k):
            kax.text(0.02, y, "indefinido", va="center", style="italic", color="#555555")
        else:
            kax.text(k + 0.02, y, _es(k, 3), va="center")
    kax.set_xlim(0, 1.15)
    kax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 1)))
    kax.set_xlabel("Kappa de Cohen")
    kax.set_title("Kappa", loc="left", fontsize=panel_size)
    aax.barh(
        ys,
        [a * 100 for a in agree],
        color=agree_color,
        height=0.55,
        hatch="///" if colors is not None else None,
        edgecolor="white" if colors is not None else None,
    )
    for y, a in zip(ys, agree, strict=True):
        aax.text(a * 100 + 1, y, _pct(a), va="center")
    aax.set_xlim(0, 118)
    aax.set_xlabel("% de pares con la misma etiqueta")
    aax.set_title("Acuerdo simple", loc="left", fontsize=panel_size)
    kax.set_yticks(ys, labels)
    kax.invert_yaxis()
    for ax in (kax, aax):
        ax.grid(axis="y", visible=False)
    if title:
        fig.suptitle(title, x=0.01, ha="left", fontsize=title_size, fontweight="bold")
    fig.tight_layout()
    return fig


def plot_semantic_channel(
    rows: Sequence[tuple[float, float, float, float | None, int]], *, title: str = ""
) -> Figure:
    """Rates (left) and annotation cost (right) of a semantic channel by cosine threshold.

    ``rows`` holds ``(threshold, share of false negatives caught, share of kept relations
    caught, false-alarm rate or None, new pairs)``, the shares in ``[0, 1]``. A missing
    false-alarm rate (no sampled ``no_relacionada`` pair) leaves a gap, never a zero.
    """
    thresholds = [r[0] for r in rows]
    fig, (rax, cax) = plt.subplots(1, 2, gridspec_kw={"width_ratios": [3, 2]})
    series = (
        ("Falsos negativos recuperados", [r[1] for r in rows], _COLORS[0]),
        ("Relaciones conservadas que también detecta", [r[2] for r in rows], _COLORS[2]),
        (
            "Falsas alarmas (pares no_relacionada)",
            [float("nan") if r[3] is None else r[3] for r in rows],
            _COLORS[3],
        ),
    )
    for label, values, color in series:
        rax.plot(thresholds, [v * 100 for v in values], marker="o", color=color, label=label)
    rax.set_ylim(-3, 103)
    rax.set_ylabel("% de los pares de cada grupo")
    rax.set_xlabel("Umbral de similitud coseno")
    rax.set_title("Qué atrapa y qué falla", loc="left", fontsize=12)
    rax.legend(loc="upper right", fontsize=9)
    width = (thresholds[1] - thresholds[0]) * 0.7 if len(thresholds) > 1 else 0.03
    cax.bar(thresholds, [r[4] for r in rows], width=width, color=_COLORS[1])
    for x, r in zip(thresholds, rows, strict=True):
        cax.text(x, r[4], _es(r[4], 0), ha="center", va="bottom", fontsize=9)
    cax.set_xlabel("Umbral de similitud coseno")
    cax.set_ylabel("Pares nuevos por anotar")
    cax.set_title("Costo de anotación", loc="left", fontsize=12)
    cax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 0)))
    for ax in (rax, cax):
        ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 2)))
    if title:
        fig.suptitle(title, x=0.01, ha="left", fontsize=14, fontweight="bold")
    fig.tight_layout()
    return fig


def _plain_log_axis(axis: Any, low: float, high: float, decimals: int = 0) -> None:
    """Log axis with 1-2-5 ticks written as plain Spanish numbers instead of powers of ten."""
    ticks = [
        m * 10**e for e in range(-2, 6) for m in (1, 2, 5) if low / 1.5 <= m * 10**e <= high * 1.5
    ]
    axis.set_ticks(ticks)
    axis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, decimals)))
    axis.set_minor_formatter(NullFormatter())


def plot_needed_recall(
    needed: tuple[float, float, float],
    formal_recall: float,
    model_recalls: Mapping[str, float],
    *,
    title: str = "",
) -> Figure:
    """Video figure: the recall C2 would need to match C1 next to what each extractor reaches.

    ``needed`` is ``(point, lower, upper)`` (95 % interval); ``formal_recall`` is the recall of
    the formal run (grey) and ``model_recalls`` maps each paid model (orange) to its recall.
    The first bar is the needed recall in blue, with a dashed line and a shaded interval; the
    other bars follow by decreasing recall. Call inside ``with video_style():``.
    """
    point, low, high = needed
    blue, orange = _COLORS[0], _COLORS[1]
    others = [("Corrida formal", formal_recall, _GREY)]
    others += [
        (name, value, orange) for name, value in sorted(model_recalls.items(), key=lambda i: i[1])
    ]
    rows = [("Necesario para alcanzar a C1", point, blue), *sorted(others, key=lambda r: -r[1])]
    fig, ax = plt.subplots()
    ys = list(range(len(rows)))
    ax.barh(ys, [r[1] for r in rows], color=[r[2] for r in rows], height=0.6, zorder=2)
    ax.axvspan(low, high, color=blue, alpha=0.12, zorder=0, lw=0)
    ax.axvline(point, color=blue, linestyle="--", linewidth=2, zorder=3)
    for y, (_name, value, _) in zip(ys, rows, strict=True):
        if y == 0:
            ax.text(
                low - 0.015,
                y,
                _es(value, 2),
                va="center",
                ha="right",
                color="white",
                fontweight="bold",
            )
        else:
            ax.text(value + 0.012, y, _es(value, 2), va="center")
    ax.set_yticks(ys, [r[0] for r in rows])
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel("Recall de la extracción (τ = 0,70)")
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 1)))
    ax.grid(axis="y", visible=False)
    label = f"Intervalo de 95 % del necesario ({_es(low, 2)} a {_es(high, 2)})"
    handles = [Patch(color=blue, alpha=0.3, label=label)]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.17), frameon=False)
    if title:
        ax.set_title(title, loc="left")
    return fig
