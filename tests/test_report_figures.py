"""Tests for ``afg.eda.report_figures`` (print figures of the final report)."""

from __future__ import annotations

from itertools import pairwise
from typing import ClassVar

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import pytest
from matplotlib.colors import to_hex

from afg.eda.figures import CONDITION_COLORS


@pytest.fixture(autouse=True)
def _close_figures() -> None:
    yield
    plt.close("all")


def _cells() -> pd.DataFrame:
    values = {
        "C0": [0.17, 0.04, 0.01, 0.40],
        "C1": [0.72, 0.64, 0.54, 0.96],
        "C2": [0.43, 0.35, 0.17, 1.00],
        "C3": [0.72, 0.76, 0.71, 1.00],
    }
    rows = []
    for condition, ys in values.items():
        for stratum, y, n in zip(["E1", "E2", "E3", "E4"], ys, [25, 25, 24, 25], strict=True):
            rows.append(
                {
                    "run": "r1",
                    "condition": condition,
                    "stratum": stratum,
                    "questions": n,
                    "correct": y,
                    "correct_lower": max(0.0, y - 0.15),
                    "correct_upper": min(1.0, y + 0.15),
                }
            )
    rows.append(  # a later run of the same cell must not be drawn
        {**rows[0], "run": "r2", "correct": 0.99, "correct_lower": 0.9, "correct_upper": 1.0}
    )
    rows.append({**rows[0], "stratum": "ALL", "questions": 99})  # the total is not a stratum
    return pd.DataFrame(rows)


class TestPlotCorrectnessByStratum:
    def test_one_bar_per_condition_and_stratum_in_percent(self) -> None:
        from afg.eda.report_figures import plot_correctness_by_stratum

        fig = plot_correctness_by_stratum(_cells(), title="t")
        ax = fig.axes[0]
        heights = [round(p.get_height(), 1) for p in ax.patches]
        assert len(heights) == 16
        assert heights[:4] == [17.0, 4.0, 1.0, 40.0]  # C0 in E1..E4, first run only
        assert ax.get_ylabel() == "Respuestas correctas (%)"

    def test_condition_colours_are_the_fixed_palette(self) -> None:
        from afg.eda.report_figures import plot_correctness_by_stratum

        ax = plot_correctness_by_stratum(_cells()).axes[0]
        colours = [to_hex(p.get_facecolor()) for p in ax.patches[::4]]
        assert colours == [CONDITION_COLORS[c].lower() for c in ("C0", "C1", "C2", "C3")]

    def test_interval_whiskers_span_the_stored_limits(self) -> None:
        from afg.eda.report_figures import plot_correctness_by_stratum

        ax = plot_correctness_by_stratum(_cells()).axes[0]
        bars = [c for c in ax.containers if hasattr(c, "has_yerr")]
        assert len(bars) == 4
        segments = bars[1].lines[2][0].get_segments()  # C1, E1: 0.72 +- 0.15
        assert segments[0][0][1] == pytest.approx(57.0)
        assert segments[0][1][1] == pytest.approx(87.0)

    def test_stratum_labels_carry_n_and_baseline_is_marked(self) -> None:
        from afg.eda.report_figures import plot_correctness_by_stratum

        fig = plot_correctness_by_stratum(_cells())
        ax = fig.axes[0]
        labels = [t.get_text() for t in ax.get_xticklabels()]
        assert labels[0].endswith("n = 25") and labels[2].endswith("n = 24")
        legend = [t.get_text() for t in ax.get_legend().get_texts()]
        assert any("C1" in t and "línea base" in t for t in legend)
        baseline_edge = ax.patches[4].get_linewidth()
        assert baseline_edge > ax.patches[0].get_linewidth()

    def test_conditions_differ_by_hatch_to_survive_grayscale(self) -> None:
        from afg.eda.report_figures import plot_correctness_by_stratum

        ax = plot_correctness_by_stratum(_cells()).axes[0]
        assert len({p.get_hatch() for p in ax.patches[::4]}) == 4

    def test_missing_columns_raise(self) -> None:
        from afg.eda.report_figures import plot_correctness_by_stratum

        with pytest.raises(ValueError, match="correct_lower"):
            plot_correctness_by_stratum(_cells().drop(columns="correct_lower"))


def _contrast(sign: float, primary_stratum: str | None) -> pd.DataFrame:
    rows = []
    for stratum, n in (("E1", 25), ("E3", 24), ("ALL", 99)):
        d = sign * 0.3
        rows.append(
            {
                "stratum": stratum,
                "n_pairs": n,
                "difference": d,
                "lower": d - 0.2,
                "upper": d + 0.2,
                "primary": stratum == primary_stratum,
            }
        )
    return pd.DataFrame(rows)


class TestPlotPairedDifferences:
    def _fig(self):
        from afg.eda.report_figures import plot_paired_differences

        return plot_paired_differences(
            {"C2 \u2212 C1": _contrast(-1, "E3"), "C3 \u2212 C2": _contrast(1, None)}, title="t"
        )

    def test_one_interval_per_stratum_and_contrast_with_a_zero_line(self) -> None:
        ax = self._fig().axes[0]
        containers = [c for c in ax.containers if hasattr(c, "has_xerr")]
        assert len(containers) == 6
        assert [x for x in (ln.get_xdata() for ln in ax.lines) if list(x) == [0, 0]]
        assert "Diferencia" in ax.get_xlabel()
        assert len(ax.get_xlabel()) < 45  # a long label would squeeze the axes

    def test_ticks_are_regular_and_match_their_labels(self) -> None:
        ax = self._fig().axes[0]
        low, high = ax.get_xlim()
        ticks = [round(t, 2) for t in ax.get_xticks() if low - 1e-9 <= t <= high + 1e-9]
        steps = {round(b - a, 2) for a, b in pairwise(ticks)}
        assert steps == {0.2}

    def test_rows_are_named_with_stratum_and_n(self) -> None:
        ax = self._fig().axes[0]
        labels = [t.get_text() for t in ax.get_yticklabels() if t.get_text()]
        assert labels[0] == "E1 · Hecho puntual, n = 25"
        assert any(label.startswith("Total") and label.endswith("n = 99") for label in labels)
        texts = [t.get_text() for t in ax.texts]
        assert "C2 \u2212 C1" in texts and "C3 \u2212 C2" in texts  # group headings

    def test_primary_contrast_is_highlighted_and_explained(self) -> None:
        ax = self._fig().axes[0]
        containers = [c for c in ax.containers if hasattr(c, "has_xerr")]
        markers = [c.lines[0].get_marker() for c in containers]
        assert markers.count("D") == 1  # only the pre-registered contrast
        legend = [t.get_text() for t in ax.figure.legends[0].get_texts()]
        assert any("primario" in t for t in legend)

    def test_values_are_written_with_a_decimal_comma(self) -> None:
        ax = self._fig().axes[0]
        assert any("\u22120,300 [\u22120,500; \u22120,100]" in t.get_text() for t in ax.texts)

    def test_empty_input_raises(self) -> None:
        from afg.eda.report_figures import plot_paired_differences

        with pytest.raises(ValueError, match="contrast"):
            plot_paired_differences({})


class TestPlotFailureCauses:
    def test_bars_follow_the_stage_order_with_count_and_share(self) -> None:
        from afg.eda.report_figures import plot_failure_causes

        fig = plot_failure_causes(
            {"extraccion": 21, "recuperacion": 11, "sintesis": 11}, 43, title="t"
        )
        ax = fig.axes[0]
        assert [t.get_text() for t in ax.get_yticklabels()] == [
            "Extracción",
            "Recuperación",
            "Síntesis",
        ]
        assert [p.get_width() for p in ax.patches] == [21, 11, 11]
        assert [t.get_text() for t in ax.texts][:3] == [
            "21 (48,8 %)",
            "11 (25,6 %)",
            "11 (25,6 %)",
        ]

    def test_neutral_colour_and_unit_and_n_in_the_figure(self) -> None:
        from afg.eda.figures import NEUTRAL_DARK
        from afg.eda.report_figures import plot_failure_causes

        fig = plot_failure_causes({"extraccion": 2, "sintesis": 1}, 3, title="t")
        ax = fig.axes[0]
        assert {to_hex(p.get_facecolor()) for p in ax.patches} == {NEUTRAL_DARK.lower()}
        assert "respuestas incorrectas" in ax.get_xlabel().lower()
        assert any("n = 3" in t.get_text() for t in ax.texts)

    def test_title_is_bold_like_the_other_report_figures(self) -> None:
        from afg.eda.report_figures import plot_failure_causes

        ax = plot_failure_causes({"extraccion": 2, "sintesis": 1}, 3, title="t").axes[0]
        title = ax._left_title  # type: ignore[attr-defined]
        assert title.get_fontweight() == "bold"

    def test_counts_that_do_not_add_up_to_the_total_raise(self) -> None:
        from afg.eda.report_figures import plot_failure_causes

        with pytest.raises(ValueError, match="43"):
            plot_failure_causes({"extraccion": 21}, 43)


class TestPlotRecallNeeded:
    NEEDED = (0.787, 0.52, 0.96)
    FORMAL = (0.308, 0.247, 0.373)
    MODELS: ClassVar[dict[str, float]] = {"modelo-a": 0.49, "modelo-b": 0.705}

    def _ax(self):
        from afg.eda.report_figures import plot_recall_needed

        return plot_recall_needed(self.NEEDED, self.FORMAL, self.MODELS, title="t").axes[0]

    def test_rows_are_needed_then_formal_then_models_by_recall(self) -> None:
        labels = [t.get_text() for t in self._ax().get_yticklabels()]
        assert labels[0].startswith("Necesario")
        assert "formal" in labels[1].lower()
        assert labels[2:] == ["modelo-b", "modelo-a"]

    def test_ticks_are_regular_and_match_their_labels(self) -> None:
        ax = self._ax()
        low, high = ax.get_xlim()
        ticks = [round(t, 2) for t in ax.get_xticks() if low - 1e-9 <= t <= high + 1e-9]
        assert ticks == [0.0, 0.2, 0.4, 0.6, 0.8, 1.0]

    def test_needed_value_is_a_reference_line_with_its_interval_band(self) -> None:
        ax = self._ax()
        verticals = [ln for ln in ax.lines if list(ln.get_xdata()) == [0.787, 0.787]]
        assert len(verticals) == 1
        band = [p for p in ax.patches if p.get_width() == pytest.approx(0.96 - 0.52)]
        assert len(band) == 1

    def test_only_needed_and_formal_have_intervals(self) -> None:
        ax = self._ax()
        with_interval = [c for c in ax.containers if hasattr(c, "has_xerr") and c.has_xerr]
        assert len(with_interval) == 2

    def test_formal_baseline_and_models_use_distinct_neutral_markers(self) -> None:
        ax = self._ax()
        markers = [c.lines[0].get_marker() for c in ax.containers if hasattr(c, "has_xerr")]
        assert len(set(markers)) >= 3  # needed, formal, models
        condition_colours = {v.lower() for v in CONDITION_COLORS.values()}
        used = {to_hex(c.lines[0].get_color()) for c in ax.containers if hasattr(c, "has_xerr")}
        assert not used & condition_colours

    def test_axis_and_legend_state_unit_and_missing_intervals(self) -> None:
        ax = self._ax()
        assert "Recall" in ax.get_xlabel() and "0,70" in ax.get_xlabel()
        legend = " ".join(t.get_text() for t in ax.figure.legends[0].get_texts())
        assert "sin intervalo" in legend.lower()
        assert len(ax.get_xlabel()) < 45  # a long label would squeeze the axes


class TestPlotRoleBias:
    POINTS: ClassVar[list[tuple[str, float, float, float, int]]] = [
        ("Jefe de proyecto (PM)", 1.16, 1.02, 1.30, 120),
        ("Experto en marketing (ME)", 0.91, 0.66, 1.16, 70),
        ("Diseñador de interfaz (UI)", 0.43, 0.23, 0.66, 40),
    ]

    def _ax(self):
        from afg.eda.report_figures import plot_role_bias

        return plot_role_bias(self.POINTS, title="t").axes[0]

    def test_one_interval_per_role_and_a_reference_line_at_one(self) -> None:
        ax = self._ax()
        containers = [c for c in ax.containers if hasattr(c, "has_xerr")]
        assert len(containers) == 3
        assert any(list(ln.get_xdata()) == [1, 1] for ln in ax.lines)
        assert "amplificación" in ax.get_xlabel()
        assert len(ax.get_xlabel()) < 45  # a long label would squeeze the axes
        low, high = ax.get_xlim()
        ticks = [round(t, 1) for t in ax.get_xticks() if low - 1e-9 <= t <= high + 1e-9]
        assert ticks[:3] == [0.0, 0.2, 0.4]

    def test_rows_carry_the_number_of_reference_decisions(self) -> None:
        labels = [t.get_text() for t in self._ax().get_yticklabels()]
        assert labels[0] == "Jefe de proyecto (PM)\nn = 120"

    def test_marker_tells_whether_the_interval_excludes_one(self) -> None:
        ax = self._ax()
        containers = [c for c in ax.containers if hasattr(c, "has_xerr")]
        faces = [c.lines[0].get_markerfacecolor() for c in containers]
        assert faces[0] != "white" and faces[2] != "white"  # PM and UI exclude 1
        assert faces[1] == "white"  # ME includes 1
        legend = " ".join(t.get_text() for t in ax.figure.legends[0].get_texts())
        assert "excluye" in legend and "incluye" in legend

    def test_labels_do_not_read_an_interval_with_one_as_equality(self) -> None:
        ax = self._ax()
        legend = [t.get_text() for t in ax.figure.legends[0].get_texts()]
        assert "El intervalo de 95 % incluye el 1 (no se detecta diferencia)" in legend
        assert "1 = peso del rol en la referencia" in legend
        assert ax.get_xlabel() == "Índice de amplificación (1 = referencia)"
        assert not any("hereda" in t for t in [*legend, ax.get_xlabel()])

    def test_values_are_written_with_a_decimal_comma_and_no_condition_colour(self) -> None:
        ax = self._ax()
        assert any("1,16 [1,02; 1,30]" in t.get_text() for t in ax.texts)
        condition_colours = {v.lower() for v in CONDITION_COLORS.values()}
        used = {to_hex(c.lines[0].get_color()) for c in ax.containers if hasattr(c, "has_xerr")}
        assert not used & condition_colours

    def test_empty_input_raises(self) -> None:
        from afg.eda.report_figures import plot_role_bias

        with pytest.raises(ValueError, match="role"):
            plot_role_bias([])


class TestPlotLifecycle:
    def _fig(self):
        from afg.eda.report_figures import plot_lifecycle

        return plot_lifecycle(
            n_series=14,
            n_meetings=56,
            n_decisions=343,
            development=("ES2015", "IS1004", "TS3009"),
            n_development_decisions=77,
            n_evaluation=11,
            n_evaluation_decisions=266,
            n_control=4,
            n_questions=99,
            judge_kappa=0.807,
            title="t",
        )

    def test_every_stage_of_the_cycle_is_a_labelled_node(self) -> None:
        text = "\n".join(t.get_text() for t in self._fig().axes[0].texts)
        for stage in (
            "Corpus AMI",
            "Desarrollo",
            "Evaluación",
            "Referencia humana",
            "Extracción automática",
            "OpenKOS",
            "Generador y juez",
            "Métricas y regla de decisión",
            "Resultados",
        ):
            assert stage in text, stage

    def test_counts_come_from_the_arguments(self) -> None:
        text = "\n".join(t.get_text() for t in self._fig().axes[0].texts)
        assert "14 series" in text and "56 reuniones" in text and "343 decisiones" in text
        assert "3 series" in text and "77 decisiones" in text
        assert "11 series de evaluación" in text and "266 decisiones" in text
        assert "99 preguntas" in text and "0,807" in text

    def test_four_conditions_use_the_fixed_colours_and_c1_is_the_baseline(self) -> None:
        from matplotlib.patches import FancyBboxPatch

        ax = self._fig().axes[0]
        boxes = [p for p in ax.patches if isinstance(p, FancyBboxPatch)]
        edges = {to_hex(p.get_edgecolor()) for p in boxes}
        assert {c.lower() for c in CONDITION_COLORS.values()} <= edges
        text = "\n".join(t.get_text() for t in ax.texts)
        assert "C1 · línea base" in text
        for c in ("C0", "C2", "C3"):
            assert f"{c}\n" in text

    def test_arrows_connect_the_stages(self) -> None:
        from matplotlib.patches import FancyArrowPatch

        arrows = [p for p in self._fig().axes[0].patches if isinstance(p, FancyArrowPatch)]
        assert len(arrows) == 12

    def test_axes_are_hidden_and_the_title_is_set(self) -> None:
        ax = self._fig().axes[0]
        assert not ax.axison
        assert ax.get_title(loc="left") == "t"


class TestSignedNumbers:
    def test_a_value_that_rounds_to_zero_has_no_minus_sign(self) -> None:
        from afg.eda.report_figures import _signed

        assert _signed(-0.0) == "0,000"
        assert _signed(-0.0004) == "0,000"
        assert _signed(-0.375) == "\u22120,375"
        assert _signed(0.04, 2) == "0,04"
