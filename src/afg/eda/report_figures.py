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
from matplotlib.ticker import FuncFormatter

from afg.eda.figures import CONDITION_COLORS
from afg.eda.tables import format_thousands as _es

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
