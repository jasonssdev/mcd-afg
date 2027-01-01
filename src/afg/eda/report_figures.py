"""Print figures of the final report (notebook ``42``): academic style, drawn at page width.

Every ``plot_*`` function returns a :class:`~matplotlib.figure.Figure` and never shows or saves
it; call them inside ``with report_style(compact=True):``. The four condition colours come from
:data:`afg.eda.figures.CONDITION_COLORS` and mean a condition and nothing else; anything that is
not a condition (extractors, roles, causes) is drawn in neutral greys and told apart by markers
or hatching, so that the figures also read in grayscale.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence

import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from matplotlib.ticker import FuncFormatter, MultipleLocator

from afg.eda.figures import CONDITION_COLORS, NEUTRAL_DARK, NEUTRAL_LIGHT, NEUTRAL_MID, plot_hbars
from afg.eda.tables import format_thousands as _es
from afg.experiments.video_results import STAGE_LABELS

STRATUM_NAMES = {
    "E1": "Hecho puntual",
    "E2": "Estado vigente",
    "E3": "Evolución",
    "E4": "Sin respuesta",
}
_HATCHES = {"C0": "", "C1": "//", "C2": "..", "C3": "xx"}
_BASELINE = "C1"


def _require(frame: pd.DataFrame, columns: Sequence[str]) -> None:
    missing = [c for c in columns if c not in frame.columns]
    if missing:
        raise ValueError(f"the table needs the columns {', '.join(missing)}.")


def plot_correctness_by_stratum(
    cells: pd.DataFrame,
    *,
    strata: Sequence[str] = ("E1", "E2", "E3", "E4"),
    conditions: Sequence[str] = ("C0", "C1", "C2", "C3"),
    title: str = "",
) -> Figure:
    """Grouped bars of the share of correct answers per stratum and condition, with 95 % intervals.

    ``cells`` is the table ``final-b-cells`` (one row per condition and stratum; only the first
    row of each cell is drawn, and the ``ALL`` total is not a stratum). Heights are percentages.
    C1, the baseline, has a heavy outline and says so in the legend; each condition has its own
    hatching so the bars also differ in grayscale. The number of questions of each stratum
    is written under its name.

    Raises:
        ValueError: if a required column is missing.
    """
    _require(
        cells, ["condition", "stratum", "questions", "correct", "correct_lower", "correct_upper"]
    )
    data = cells.drop_duplicates(["condition", "stratum"]).set_index(["condition", "stratum"])
    fig, ax = plt.subplots()
    width = 0.8 / len(conditions)
    for i, condition in enumerate(conditions):
        offset = (i - (len(conditions) - 1) / 2) * width
        xs = [x + offset for x in range(len(strata))]
        y = [float(data.loc[(condition, s), "correct"]) * 100 for s in strata]
        low = [float(data.loc[(condition, s), "correct_lower"]) * 100 for s in strata]
        high = [float(data.loc[(condition, s), "correct_upper"]) * 100 for s in strata]
        is_baseline = condition == _BASELINE
        label = f"{condition} (línea base)" if is_baseline else condition
        ax.bar(
            xs,
            y,
            width=width * 0.92,
            color=CONDITION_COLORS[condition],
            edgecolor="black" if is_baseline else "white",
            linewidth=1.6 if is_baseline else 0.4,
            hatch=_HATCHES[condition],
            label=label,
            zorder=3,
        )
        ax.errorbar(
            xs,
            y,
            yerr=[
                [a - b for a, b in zip(y, low, strict=True)],
                [b - a for a, b in zip(y, high, strict=True)],
            ],
            fmt="none",
            ecolor="black",
            elinewidth=0.8,
            capsize=2,
            zorder=4,
        )
    n_of = {s: int(data.loc[(conditions[0], s), "questions"]) for s in strata}
    ax.set_xticks(
        range(len(strata)),
        [f"{s} · {STRATUM_NAMES.get(s, s)}\nn = {n_of[s]}" for s in strata],
    )
    ax.set_ylim(0, 105)
    ax.set_ylabel("Respuestas correctas (%)")
    ax.set_xlabel("Estrato de pregunta (n = preguntas; barras: intervalo de 95 %)")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v)))
    ax.grid(axis="x", visible=False)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.3), ncol=len(conditions), frameon=False)
    if title:
        ax.set_title(title, loc="left", fontweight="bold")
    fig.tight_layout()
    return fig


_PRIMARY_COLOR = "#B2182B"  # dark red: not one of the four condition colours


def _bottom_legend(fig: Figure, handles: Sequence[Line2D], *, ncol: int) -> float:
    """Legend centred under the figure (outside the axes) and the bottom fraction it needs.

    A legend attached to the axes widens the layout box, so a long one squeezes the plot;
    a figure legend does not. The returned fraction is the ``rect`` bottom for ``tight_layout``.
    """
    fig.legend(handles=handles, loc="lower center", ncol=ncol, frameon=False)
    rows = -(-len(handles) // ncol)
    return (0.05 + 0.2 * rows) / fig.get_size_inches()[1]


def _signed(value: float, decimals: int = 3) -> str:
    """Spanish number with a decimal comma and a true minus sign (never ``-0,000``)."""
    if round(value, decimals) == 0:
        value = 0.0
    return _es(value, decimals).replace("-", "\u2212")


def plot_paired_differences(
    contrasts: Mapping[str, pd.DataFrame], *, title: str = "", xlabel: str = ""
) -> Figure:
    """Forest plot of paired differences with 95 % intervals against a zero line.

    ``contrasts`` maps a heading such as ``"C2 - C1"`` to the table of
    :func:`afg.experiments.report_results.paired_contrast` (columns ``stratum``, ``n_pairs``,
    ``difference``, ``lower``, ``upper``, ``primary``). Each stratum is a row, the ``ALL`` total
    is drawn as a square, and the pre-registered contrast is a larger dark-red diamond that the
    legend names; the numbers are written at the right of each interval.

    Raises:
        ValueError: if there is no contrast to draw.
    """
    if not contrasts:
        raise ValueError("at least one contrast is needed.")
    rows: list[tuple[float, str, pd.Series]] = []
    headings: list[tuple[float, str]] = []
    y = 0.0
    for heading, table in contrasts.items():
        headings.append((y, heading))
        y += 1
        for _, row in table.iterrows():
            stratum = str(row["stratum"])
            name = (
                "Total"
                if stratum == "ALL"
                else f"{stratum} · {STRATUM_NAMES.get(stratum, stratum)}"
            )
            rows.append((y, f"{name}, n = {int(row['n_pairs'])}", row))
            y += 1
        y += 0.6
    fig, ax = plt.subplots()
    ax.axvline(0, color="black", linewidth=1.0, zorder=2)
    for ypos, _, row in rows:
        primary = bool(row["primary"])
        total = str(row["stratum"]) == "ALL"
        marker = "D" if primary else ("s" if total else "o")
        color = _PRIMARY_COLOR if primary else NEUTRAL_DARK
        ax.errorbar(
            row["difference"],
            ypos,
            xerr=[[row["difference"] - row["lower"]], [row["upper"] - row["difference"]]],
            fmt=marker,
            color=color,
            markersize=7 if primary else 5,
            elinewidth=2.0 if primary else 1.2,
            capsize=3,
            zorder=3,
        )
        ax.text(
            1.03,
            ypos,
            f"{_signed(row['difference'])} [{_signed(row['lower'])}; {_signed(row['upper'])}]",
            transform=ax.get_yaxis_transform(),
            va="center",
            ha="left",
            fontsize=8,
            fontweight="bold" if primary else "normal",
            color=color,
        )
    ax.set_yticks([r[0] for r in rows], [r[1] for r in rows])
    ax.set_ylim(y - 0.4, -0.7)
    for ypos, heading in headings:
        ax.text(
            -0.03,
            ypos,
            heading,
            transform=ax.get_yaxis_transform(),
            ha="right",
            va="center",
            fontweight="bold",
        )
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _signed(v, 1)))
    ax.set_xlabel(xlabel or "Diferencia de proporción correcta")
    ax.grid(axis="y", visible=False)
    handles = [
        Line2D(
            [],
            [],
            marker="D",
            color=_PRIMARY_COLOR,
            linestyle="",
            markersize=6,
            label="Contraste primario preregistrado",
        ),
        Line2D(
            [], [], marker="o", color=NEUTRAL_DARK, linestyle="", markersize=5, label="Otro estrato"
        ),
        Line2D(
            [],
            [],
            marker="s",
            color=NEUTRAL_DARK,
            linestyle="",
            markersize=5,
            label="Total de preguntas",
        ),
    ]
    bottom = _bottom_legend(fig, handles, ncol=3)
    if title:
        ax.set_title(title, loc="left", fontweight="bold")
    fig.tight_layout(rect=(0, bottom, 1, 1))
    return fig


def plot_failure_causes(
    causes: Mapping[str, int], total: int, *, title: str = "", subtitle: str = ""
) -> Figure:
    """Horizontal bars with the pipeline stage that explains each wrong answer.

    ``causes`` maps a stage (``extraccion``, ``recuperacion``, ``sintesis``) to its number of
    failures, as returned by :func:`afg.experiments.video_results.failure_causes`, and ``total``
    is the number of wrong answers analysed. Each bar is followed by its count and share. The
    bars are neutral grey: a stage is not an experimental condition.

    Raises:
        ValueError: if the counts do not add up to ``total``.
    """
    if sum(causes.values()) != total:
        raise ValueError(f"the causes add up to {sum(causes.values())}, not to {total}.")
    values = {STAGE_LABELS.get(stage, stage): float(n) for stage, n in causes.items()}
    notes = [f"{n} ({_es(n / total * 100, 1)} %)" for n in causes.values()]
    fig = plot_hbars(
        values,
        annotations=notes,
        xlabel="Respuestas incorrectas (número)",
        title=title,
        subtitle=subtitle or f"n = {total} respuestas incorrectas",
        color=NEUTRAL_DARK,
    )
    if title:  # same bold title as the other report figures, close to the subtitle
        fig.axes[0].set_title(title, loc="left", fontweight="bold", pad=18)
    return fig


def plot_recall_needed(
    needed: tuple[float, float, float],
    formal: tuple[float, float, float],
    models: Mapping[str, float],
    *,
    tau: float = 0.70,
    title: str = "",
) -> Figure:
    """Recall of each extractor against the recall C2 would need to match C1 (stratum E3).

    ``needed`` and ``formal`` are ``(point, lower, upper)`` with a 95 % interval; ``models`` maps
    each paid model to its pooled recall (the stored comparison carries no interval of its own,
    so none is drawn). The needed recall is a diamond with a dashed reference line and a shaded
    band; the formal run, the baseline, is a filled square; the models are hollow circles ordered
    by recall. Nothing uses a condition colour: an extractor is not a condition.
    """
    ordered = sorted(models.items(), key=lambda item: -item[1])
    labels = ["Necesario para igualar a C1 (E3)", "Corrida formal (línea base)"]
    labels += [name for name, _ in ordered]
    fig, ax = plt.subplots()
    low, high = needed[1], needed[2]
    ax.axvspan(low, high, color=NEUTRAL_LIGHT, alpha=0.5, zorder=0, lw=0)
    ax.axvline(needed[0], color=NEUTRAL_DARK, linestyle="--", linewidth=1.0, zorder=2)
    spec = [
        (needed, "D", NEUTRAL_DARK, NEUTRAL_DARK),
        (formal, "s", "black", "black"),
    ]
    for y, ((point, lo, hi), marker, color, face) in enumerate(spec):
        ax.errorbar(
            point,
            y,
            xerr=[[point - lo], [hi - point]],
            fmt=marker,
            color=color,
            mfc=face,
            markersize=6,
            elinewidth=1.4,
            capsize=3,
            zorder=3,
        )
        ax.text(
            1.03,
            y,
            f"{_es(point, 2)} [{_es(lo, 2)}; {_es(hi, 2)}]",
            transform=ax.get_yaxis_transform(),
            va="center",
            ha="left",
        )
    for k, (_, value) in enumerate(ordered, start=2):
        ax.errorbar(value, k, fmt="o", color=NEUTRAL_MID, mfc="white", markersize=6, zorder=3)
        ax.text(
            1.03,
            k,
            _es(value, 2),
            transform=ax.get_yaxis_transform(),
            va="center",
            ha="left",
        )
    ax.set_yticks(range(len(labels)), labels)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel(f"Recall de la extracción (τ = {_es(tau, 2)})")
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 1)))
    ax.grid(axis="y", visible=False)
    handles = [
        Line2D(
            [],
            [],
            marker="D",
            color=NEUTRAL_DARK,
            linestyle="--",
            markersize=5,
            label="Recall necesario: línea = estimación, banda = intervalo de 95 %",
        ),
        Line2D(
            [],
            [],
            marker="s",
            color="black",
            linestyle="",
            markersize=5,
            label="Corrida formal (línea base), intervalo de 95 %",
        ),
        Line2D(
            [],
            [],
            marker="o",
            color=NEUTRAL_MID,
            mfc="white",
            linestyle="",
            markersize=5,
            label="Modelos de pago (sin intervalo propio)",
        ),
    ]
    bottom = _bottom_legend(fig, handles, ncol=1)
    if title:
        ax.set_title(title, loc="left", fontweight="bold")
    fig.tight_layout(rect=(0, bottom, 1, 1))
    return fig


def plot_role_bias(
    points: Sequence[tuple[str, float, float, float, int]], *, title: str = ""
) -> Figure:
    """Forest plot of the amplification index of each role with its 95 % interval.

    ``points`` holds ``(label, index, lower, upper, reference decisions)`` per role, as built by
    :func:`afg.experiments.report_results.role_points`. A line at 1 marks "the weight the
    role has in the reference"; an interval that includes 1 means no difference is detected,
    not that the weights are equal. Roles whose interval excludes 1 are filled squares;
    those whose interval includes it are hollow circles. Everything is neutral grey: a role is
    not a condition.

    Raises:
        ValueError: if there is no role to draw.
    """
    if not points:
        raise ValueError("at least one role is needed.")
    fig, ax = plt.subplots()
    ax.axvline(1, color="black", linewidth=1.0, zorder=2)
    for y, (_, ratio, low, high, _n) in enumerate(points):
        excludes_one = low > 1 or high < 1
        ax.errorbar(
            ratio,
            y,
            xerr=[[ratio - low], [high - ratio]],
            fmt="s" if excludes_one else "o",
            color=NEUTRAL_DARK,
            mfc=NEUTRAL_DARK if excludes_one else "white",
            markersize=6,
            elinewidth=1.4,
            capsize=3,
            zorder=3,
        )
        ax.text(
            1.03,
            y,
            f"{_es(ratio, 2)} [{_es(low, 2)}; {_es(high, 2)}]",
            transform=ax.get_yaxis_transform(),
            va="center",
            ha="left",
            fontweight="bold" if excludes_one else "normal",
        )
    ax.set_yticks(range(len(points)), [f"{p[0]}\nn = {p[4]}" for p in points])
    ax.invert_yaxis()
    ax.set_ylim(len(points) - 0.5, -0.6)
    ax.set_xlim(0, max(1.6, max(p[3] for p in points) + 0.1))
    ax.set_xlabel("Índice de amplificación (1 = referencia)")
    ax.xaxis.set_major_locator(MultipleLocator(0.2))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda v, _: _es(v, 1)))
    ax.grid(axis="y", visible=False)
    handles = [
        Line2D(
            [],
            [],
            marker="s",
            color=NEUTRAL_DARK,
            linestyle="",
            markersize=5,
            label="El intervalo de 95 % excluye el 1 (amplifica o pierde)",
        ),
        Line2D(
            [],
            [],
            marker="o",
            color=NEUTRAL_DARK,
            mfc="white",
            linestyle="",
            markersize=5,
            label="El intervalo de 95 % incluye el 1 (no se detecta diferencia)",
        ),
        Line2D(
            [],
            [],
            color="black",
            linewidth=1.0,
            label="1 = peso del rol en la referencia",
        ),
    ]
    bottom = _bottom_legend(fig, handles, ncol=1)
    if title:
        ax.set_title(title, loc="left", fontweight="bold")
    fig.tight_layout(rect=(0, bottom, 1, 1))
    return fig


def plot_lifecycle(
    *,
    n_series: int,
    n_meetings: int,
    n_decisions: int,
    development: Sequence[str],
    n_development_decisions: int,
    n_evaluation: int,
    n_evaluation_decisions: int,
    n_control: int,
    n_questions: int,
    judge_kappa: float,
    title: str = "",
) -> Figure:
    """Diagram of the study cycle, from the corpus to the results, drawn with matplotlib.

    The counts are arguments (the notebook reads them from the configuration and the stored
    reports), so no figure is typed here. The four conditions use the fixed condition colours
    and C1 is marked as the baseline; every other node is neutral grey.
    """
    fig, ax = plt.subplots(figsize=(6.4, 7.6))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 122)
    ax.axis("off")

    def node(
        x: float,
        y: float,
        w: float,
        h: float,
        text: str,
        *,
        edge: str = NEUTRAL_DARK,
        face: str = "#F2F2F2",
        linewidth: float = 1.0,
        linestyle: str = "-",
    ) -> None:
        ax.add_patch(
            FancyBboxPatch(
                (x, y),
                w,
                h,
                boxstyle="round,pad=0.3,rounding_size=1.2",
                facecolor=face,
                edgecolor=edge,
                linewidth=linewidth,
                linestyle=linestyle,
                zorder=2,
            )
        )
        ax.text(
            x + w / 2,
            y + h / 2,
            text,
            ha="center",
            va="center",
            fontsize=8,
            zorder=3,
            linespacing=1.3,
        )

    def arrow(start: tuple[float, float], end: tuple[float, float]) -> None:
        ax.add_patch(
            FancyArrowPatch(
                start,
                end,
                arrowstyle="-|>",
                mutation_scale=9,
                linewidth=1.0,
                color=NEUTRAL_DARK,
                shrinkA=0,
                shrinkB=0,
                zorder=1,
            )
        )

    # Rows, top to bottom: (bottom edge, height).
    corpus, split, source, cond, judge, metric, result = (
        (110, 9),
        (90, 13),
        (70, 12),
        (51, 12),
        (33, 11),
        (17, 11),
        (2, 8),
    )
    top = lambda row: row[0] + row[1] + 0.3  # noqa: E731 - tiny geometry helpers
    bottom = lambda row: row[0] - 0.3  # noqa: E731
    node(
        14,
        corpus[0],
        72,
        corpus[1],
        f"Corpus AMI\n{n_series} series · {n_meetings} reuniones · {n_decisions} decisiones",
    )
    node(
        2,
        split[0],
        44,
        split[1],
        f"Desarrollo\n{len(development)} series · {n_development_decisions} decisiones\n"
        f"({', '.join(development)})\nse ajusta y se congela",
        face="#FFFFFF",
        linestyle="--",
    )
    node(
        54,
        split[0],
        44,
        split[1],
        f"Evaluación\n{n_evaluation} series de evaluación\n{n_evaluation_decisions} decisiones\n"
        "aquí se reportan los resultados",
    )
    node(
        2,
        source[0],
        46,
        source[1],
        "Extracción automática\nOpenKOS (instrumento)\ncompila la base de decisiones",
    )
    node(
        54,
        source[0],
        44,
        source[1],
        f"Referencia humana\nanotación doble en {n_control} series\nde control (kappa de Cohen)",
    )
    conditions = {
        "C0": ("C0\nSin texto\nde apoyo", 1.5),
        "C1": ("C1 · línea base\nBúsqueda en\nel texto (RAG)", 26),
        "C2": ("C2\nBase automática\nde OpenKOS", 50.5),
        "C3": ("C3\nBase con decisiones\nhumanas", 75),
    }
    for key, (text, x) in conditions.items():
        color = CONDITION_COLORS[key]
        node(
            x,
            cond[0],
            23,
            cond[1],
            text,
            edge=color,
            face=_tint(color),
            linewidth=3.2 if key == _BASELINE else 1.4,
        )
    node(
        8,
        judge[0],
        84,
        judge[1],
        f"Generador y juez automático\nel mismo generador responde las {n_questions} preguntas\n"
        f"el juez se verificó contra personas (kappa = {_es(judge_kappa, 3)})",
    )
    node(
        8,
        metric[0],
        84,
        metric[1],
        "Métricas y regla de decisión preregistrada\ncorrección por estrato con intervalo de 95 %\n"
        "y criterio fijado antes de ver los resultados",
    )
    node(
        20,
        result[0],
        60,
        result[1],
        "Resultados\ncorrección, causas del error, recall necesario y sesgo",
        face="#FFFFFF",
        linewidth=1.8,
    )
    arrow((30, bottom(corpus)), (24, top(split)))
    arrow((70, bottom(corpus)), (76, top(split)))
    arrow((70, bottom(split)), (28, top(source)))
    arrow((82, bottom(split)), (82, top(source)))
    arrow((38, bottom(source)), (58, top(cond)))
    arrow((88, bottom(source)), (87, top(cond)))
    for x_from, x_to in ((13, 16), (37.5, 38), (62, 62), (86.5, 84)):
        arrow((x_from, bottom(cond)), (x_to, top(judge)))
    arrow((50, bottom(judge)), (50, top(metric)))
    arrow((50, bottom(metric)), (50, top(result)))
    if title:
        ax.set_title(title, loc="left", fontweight="bold")
    fig.tight_layout()
    return fig


def _tint(color: str, strength: float = 0.22) -> str:
    """Light version of ``color`` (a fill that keeps the text readable)."""
    rgb = [int(color[i : i + 2], 16) for i in (1, 3, 5)]
    mixed = [round(255 - (255 - c) * strength * 2) for c in rgb]
    return "#" + "".join(f"{c:02X}" for c in mixed)
