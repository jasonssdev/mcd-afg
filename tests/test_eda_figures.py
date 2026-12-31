"""Tests for ``afg.eda.figures`` (video-legible figures and PNG export)."""

from __future__ import annotations

from pathlib import Path
from typing import ClassVar

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd
import pytest
from matplotlib.figure import Figure

from afg.eda.figures import (
    FIGURE_DPI,
    apply_style,
    plot_agreement_by_axis,
    plot_funnel,
    plot_grouped_bars,
    plot_hbars,
    plot_kappa_bands,
    plot_labeled_scatter,
    plot_level_sizes,
    plot_position_boxes,
    plot_rate_by_bin,
    plot_rate_lines,
    plot_role_authorship,
    plot_semantic_channel,
    report_style,
    save_figure,
    save_untitled,
    video_style,
)

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


@pytest.fixture(autouse=True)
def _close_figures() -> None:
    yield
    plt.close("all")


class TestVideoStyle:
    def test_enlarges_fonts_inside_the_context_only(self) -> None:
        before = plt.rcParams["font.size"]
        with video_style():
            inside = plt.rcParams["font.size"]
        assert inside >= 16
        assert inside > before
        assert plt.rcParams["font.size"] == before


class TestSaveFigure:
    def test_writes_a_png_and_creates_missing_folders(self, tmp_path: Path) -> None:
        fig, ax = plt.subplots()
        ax.plot([0, 1], [0, 1])
        target = tmp_path / "nested" / "dir" / "figura.png"
        out = save_figure(fig, target)
        assert out == target
        assert target.read_bytes().startswith(PNG_SIGNATURE)

    def test_same_figure_saved_twice_is_byte_identical(self, tmp_path: Path) -> None:
        fig, ax = plt.subplots()
        ax.bar(["a", "b"], [1, 2])
        first = save_figure(fig, tmp_path / "uno.png")
        second = save_figure(fig, tmp_path / "dos.png")
        assert first.read_bytes() == second.read_bytes()

    def test_default_dpi_is_150(self) -> None:
        assert FIGURE_DPI == 150

    def test_rejects_a_non_png_target(self, tmp_path: Path) -> None:
        fig, _ = plt.subplots()
        with pytest.raises(ValueError, match="png"):
            save_figure(fig, tmp_path / "figura.jpg")


class TestSaveUntitled:
    def test_saves_a_png_without_the_title_and_keeps_the_figure_titled(
        self, tmp_path: Path
    ) -> None:
        fig = plot_hbars(
            {"a": 1.0, "b": 2.0}, annotations=["1", "2"], xlabel="x", title="Conclusión"
        )
        titled = save_figure(fig, tmp_path / "con.png")
        untitled = save_untitled(fig, tmp_path / "sin.png")
        assert untitled.read_bytes().startswith(PNG_SIGNATURE)
        assert untitled.stat().st_size != titled.stat().st_size
        assert fig.axes[0].get_title(loc="left") == "Conclusión"
        assert fig.axes[0]._left_title.get_visible()

    def test_keeps_the_subtitle(self, tmp_path: Path) -> None:
        fig = plot_hbars(
            {"a": 1.0}, annotations=["1"], xlabel="x", title="T", subtitle="Precisión 0,5"
        )
        save_untitled(fig, tmp_path / "sin.png")
        assert "Precisión 0,5" in [t.get_text() for t in fig.axes[0].texts]

    def test_rejects_a_non_png_target(self, tmp_path: Path) -> None:
        fig, _ = plt.subplots()
        with pytest.raises(ValueError, match="png"):
            save_untitled(fig, tmp_path / "figura.jpg")


class TestPlotLevelSizes:
    def test_one_bar_per_level_in_the_given_order(self) -> None:
        sizes = {"Serie": 14, "Reunión": 56, "Decisión": 343}
        fig = plot_level_sizes(sizes)
        assert isinstance(fig, Figure)
        ax = fig.axes[0]
        labels = [t.get_text() for t in ax.get_yticklabels()]
        assert labels == ["Serie", "Reunión", "Decisión"]
        assert [p.get_width() for p in ax.patches] == [14, 56, 343]

    def test_counts_are_written_next_to_the_bars_in_spanish_format(self) -> None:
        fig = plot_level_sizes({"Par": 3071, "Serie": 14})
        texts = {t.get_text() for t in fig.axes[0].texts}
        assert "3.071" in texts
        assert "14" in texts


class TestPlotRateByBin:
    def test_bars_are_percentages_with_labels(self) -> None:
        rates = pd.DataFrame(
            {"bin": ["a", "b"], "n": [50, 100], "n_true": [0, 5], "rate": [0.0, 0.05]}
        )
        fig = plot_rate_by_bin(rates, xlabel="x", ylabel="y")
        ax = fig.axes[0]
        assert [p.get_height() for p in ax.patches] == [0.0, 5.0]
        texts = {t.get_text() for t in ax.texts}
        assert "5,0 %" in texts
        assert "0,0 %" in texts


class TestPlotFunnel:
    STAGES: ClassVar[dict[str, int]] = {
        "Todos los pares": 1000,
        "Primer filtro": 200,
        "Filtro completo": 20,
    }

    def test_one_bar_per_stage_with_count_percentage_and_hours(self) -> None:
        fig = plot_funnel(
            self.STAGES,
            hours=[25.0, 5.0, 0.5],
            control_survives=[None, True, True],
            control_label="Control",
        )
        ax = fig.axes[0]
        assert [p.get_width() for p in ax.patches] == [1000, 200, 20]
        texts = " | ".join(t.get_text() for t in ax.texts)
        assert "1.000" in texts and "20,0 %" in texts and "2,0 %" in texts
        assert "25,0 h" in texts and "0,5 h" in texts

    def test_control_is_marked_only_on_stages_that_have_a_verdict(self) -> None:
        fig = plot_funnel(
            self.STAGES,
            hours=[25.0, 5.0, 0.5],
            control_survives=[None, True, False],
            control_label="Control",
        )
        texts = [t.get_text() for t in fig.axes[0].texts]
        assert sum("Control: se conserva" in t for t in texts) == 1
        assert sum("Control: se pierde" in t for t in texts) == 1

    def test_rejects_mismatched_lengths(self) -> None:
        with pytest.raises(ValueError, match="one value per stage"):
            plot_funnel(
                self.STAGES, hours=[1.0], control_survives=[None, True, True], control_label="C"
            )


class TestPlotPositionBoxes:
    def test_one_box_per_position_with_median_labels(self) -> None:
        df = pd.DataFrame(
            {
                "position": list("aabbccdd"),
                "n_decisions": [3, 4, 7, 9, 6, 7, 6, 8],
            }
        )
        fig = plot_position_boxes(df, "n_decisions", ylabel="Decisiones")
        ax = fig.axes[0]
        assert [t.get_text() for t in ax.get_xticklabels()] == ["a", "b", "c", "d"]
        assert {t.get_text() for t in ax.texts} == {"3,5", "8,0", "6,5", "7,0"}


class TestPlotRateLines:
    def test_one_line_per_series_in_percent(self) -> None:
        table = pd.DataFrame(
            {"bin": ["1", "2", "3"], "solo": [0.4, 0.2, 0.1], "filtro": [0.02, 0.01, 0.0]}
        )
        fig = plot_rate_lines(
            table,
            {"Solo el coeficiente": "solo", "Filtro completo": "filtro"},
            xlabel="Tokens",
            ylabel="% que pasan",
        )
        ax = fig.axes[0]
        assert len(ax.lines) == 2
        assert list(ax.lines[0].get_ydata()) == pytest.approx([40.0, 20.0, 10.0])
        assert [t.get_text() for t in ax.get_legend().get_texts()] == [
            "Solo el coeficiente",
            "Filtro completo",
        ]


class TestApplyStyle:
    def test_sets_the_exploration_defaults_the_notebooks_share(self) -> None:
        with plt.rc_context():
            apply_style()
            assert tuple(plt.rcParams["figure.figsize"]) == (9, 4)
            assert plt.rcParams["figure.dpi"] == 110
            assert plt.rcParams["axes.grid"] is True
            assert plt.rcParams["grid.alpha"] == 0.3
            assert plt.rcParams["axes.spines.top"] is False
            assert plt.rcParams["axes.spines.right"] is False

    def test_is_idempotent(self) -> None:
        with plt.rc_context():
            apply_style()
            first = dict(plt.rcParams)
            apply_style()
            assert dict(plt.rcParams) == first


class TestPlotGroupedBars:
    def test_one_bar_per_group_and_category_with_values_written(self) -> None:
        fig = plot_grouped_bars(
            ["E1", "E2"],
            {"C0": [20.0, 0.0], "C1": [71.4, 100.0]},
            ylabel="% correctas",
        )
        ax = fig.axes[0]
        assert [p.get_height() for p in ax.patches] == [20.0, 0.0, 71.4, 100.0]
        texts = {t.get_text() for t in ax.texts}
        assert {"20", "0", "71,4", "100"} <= texts
        assert [t.get_text() for t in ax.get_xticklabels()] == ["E1", "E2"]
        assert {t.get_text() for t in ax.get_legend().get_texts()} == {"C0", "C1"}

    def test_decimals_fix_the_precision_of_every_bar_label(self) -> None:
        fig = plot_grouped_bars(["S1"], {"A": [0.289], "B": [0.5]}, ylabel="F1", decimals=3)
        assert {t.get_text() for t in fig.axes[0].texts} == {"0,289", "0,500"}

    def test_a_group_with_the_wrong_number_of_values_is_rejected(self) -> None:
        with pytest.raises(ValueError, match="C1"):
            plot_grouped_bars(["E1", "E2"], {"C1": [1.0]}, ylabel="y")

    def test_missing_values_are_left_without_a_bar_label(self) -> None:
        fig = plot_grouped_bars(["E1", "E2"], {"C1": [50.0, float("nan")]}, ylabel="y")
        assert {t.get_text() for t in fig.axes[0].texts} == {"50"}


class TestPlotLabeledScatter:
    POINTS: ClassVar[list[tuple[str, float, float]]] = [
        ("qwen3:8b", 165.7, 0.289),
        ("qwen3.6:27b", 597.6, 0.470),
    ]

    def test_one_point_per_entry_with_its_label(self) -> None:
        fig = plot_labeled_scatter(self.POINTS, xlabel="s", ylabel="F1")
        ax = fig.axes[0]
        assert {t.get_text() for t in ax.texts} == {"qwen3:8b", "qwen3.6:27b"}
        assert len(ax.collections[0].get_offsets()) == 2

    def test_log_axis_is_optional(self) -> None:
        fig = plot_labeled_scatter(self.POINTS, xlabel="s", ylabel="F1", log_x=True)
        assert fig.axes[0].get_xscale() == "log"


class TestPlotHbars:
    def test_bars_in_the_given_order_with_annotations(self) -> None:
        fig = plot_hbars(
            {"respuesta": 10.0, "extracción": 600.0},
            annotations=["10 s", "600 s"],
            xlabel="s",
            log_x=True,
        )
        ax = fig.axes[0]
        assert [t.get_text() for t in ax.get_yticklabels()] == ["respuesta", "extracción"]
        assert [p.get_width() for p in ax.patches] == [10.0, 600.0]
        assert {"10 s", "600 s"} <= {t.get_text() for t in ax.texts}

    def test_annotations_must_match_the_bars(self) -> None:
        with pytest.raises(ValueError, match="annotations"):
            plot_hbars({"a": 1.0}, annotations=[], xlabel="x")


class TestPlotHbarsHighlight:
    def test_highlighted_bars_keep_the_accent_and_the_rest_is_grey(self) -> None:
        fig = plot_hbars(
            {"a": 0.2, "b": 0.8, "c": 0.5},
            annotations=["x", "y", "z"],
            xlabel="v",
            highlight={"b"},
        )
        colors = [p.get_facecolor() for p in fig.axes[0].patches]
        assert colors[0] == colors[2]
        assert colors[1] != colors[0]

    def test_unknown_highlight_label_is_rejected(self) -> None:
        with pytest.raises(ValueError, match="highlight"):
            plot_hbars({"a": 1.0}, annotations=["x"], xlabel="v", highlight={"zzz"})

    def test_subtitle_is_written_under_the_title(self) -> None:
        fig = plot_hbars(
            {"a": 1.0}, annotations=["x"], xlabel="v", title="T", subtitle="detalle de la cifra"
        )
        assert "detalle de la cifra" in {t.get_text() for t in fig.axes[0].texts}


class TestSpanishTicks:
    def test_value_axes_use_a_decimal_comma(self) -> None:
        fig = plot_hbars({"a": 0.4, "b": 0.9}, annotations=["x", "y"], xlabel="v")
        fig.canvas.draw()
        ticks = [t.get_text() for t in fig.axes[0].get_xticklabels()]
        assert "0,2" in ticks and not any("." in t for t in ticks)
        fig = plot_grouped_bars(["u"], {"g": [0.4]}, ylabel="v", ylim=(0, 1))
        fig.canvas.draw()
        assert "0,2" in [t.get_text() for t in fig.axes[0].get_yticklabels()]


class TestPlotKappaBands:
    def test_bars_start_at_zero_with_the_kappa_values_and_band_names(self) -> None:
        fig = plot_kappa_bands(
            {"Existencia": 0.783, "Tipo": 0.554}, highlight={"Existencia"}, title="T"
        )
        ax = fig.axes[0]
        assert list(ax.containers[0].datavalues) == [0.783, 0.554]
        assert ax.get_ylim()[0] == 0.0
        texts = {t.get_text() for t in ax.texts}
        assert {"0,783", "0,554", "Sustancial", "Moderado"} <= texts

    def test_an_undefined_kappa_is_rejected(self) -> None:
        with pytest.raises(ValueError, match="kappa"):
            plot_kappa_bands({"Dirección": float("nan")})


def _roles_frame() -> pd.DataFrame:
    rows = []
    shares = {
        "ALL": {"PM": 0.47, "ID": 0.23, "ME": 0.15, "UI": 0.15},
        "ES": {"PM": 0.50, "ID": 0.20, "ME": 0.15, "UI": 0.15},
        "IS": {"PM": 0.44, "ID": 0.25, "ME": 0.12, "UI": 0.19},
        "TS": {"PM": 0.46, "ID": 0.23, "ME": 0.19, "UI": 0.12},
    }
    for site, by_role in shares.items():
        for role, share in by_role.items():
            rows.append({"role": role, "site": site, "count": int(share * 100), "share": share})
    return pd.DataFrame(rows)


class TestReportStyle:
    def test_sets_report_fonts_inside_the_context_only(self) -> None:
        before = plt.rcParams["font.size"]
        with report_style():
            inside = plt.rcParams["font.size"]
        assert inside >= 11
        assert plt.rcParams["font.size"] == before


class TestPlotRoleAuthorship:
    def test_two_panels_with_overall_roles_in_descending_order(self) -> None:
        fig = plot_role_authorship(_roles_frame(), title="t")
        assert isinstance(fig, Figure)
        left, right = fig.axes
        assert [t.get_text() for t in left.get_yticklabels()] == ["PM", "ID", "ME", "UI"]
        assert [t.get_text() for t in right.get_xticklabels()] == ["ES", "IS", "TS"]

    def test_labels_use_decimal_comma(self) -> None:
        fig = plot_role_authorship(_roles_frame())
        texts = [t.get_text() for ax in fig.axes for t in ax.texts]
        assert "47,0 %" in texts
        assert "50,0 %" in texts

    def test_rejects_missing_columns(self) -> None:
        with pytest.raises(ValueError, match="columns"):
            plot_role_authorship(pd.DataFrame({"role": ["PM"]}))


class TestPlotAgreementByAxis:
    ROWS: ClassVar[list[tuple[str, int, float, float]]] = [
        ("Existencia", 37, 0.783, 0.892),
        ("Tipo", 18, 0.554, 0.722),
        ("Dirección", 37, float("nan"), 1.0),
    ]

    def test_undefined_kappa_is_written_not_plotted_as_zero(self) -> None:
        fig = plot_agreement_by_axis(self.ROWS, title="t")
        kappa_ax, agree_ax = fig.axes
        texts = [t.get_text() for t in kappa_ax.texts]
        assert "indefinido" in texts
        assert "0,783" in texts
        assert [p.get_width() for p in kappa_ax.patches][2] == 0
        assert "89,2 %" in [t.get_text() for t in agree_ax.texts]

    def test_axis_labels_include_the_number_of_pairs(self) -> None:
        fig = plot_agreement_by_axis(self.ROWS)
        labels = [t.get_text() for t in fig.axes[0].get_yticklabels()]
        assert labels[0] == "Existencia\n(37 pares)"


class TestPlotSemanticChannel:
    ROWS: ClassVar[list[tuple[float, float, float, float | None, int]]] = [
        (0.5, 1.0, 1.0, 0.7, 2000),
        (0.7, 0.33, 0.7, 0.13, 400),
        (0.9, 0.0, 0.17, 0.0, 0),
    ]

    def test_two_panels_share_the_threshold_axis(self) -> None:
        fig = plot_semantic_channel(self.ROWS, title="t")
        rates_ax, cost_ax = fig.axes
        assert rates_ax.get_xlabel() == cost_ax.get_xlabel() == "Umbral de similitud coseno"
        assert len(rates_ax.lines) == 3
        assert [p.get_height() for p in cost_ax.patches] == [2000, 400, 0]

    def test_missing_false_alarm_rate_is_not_plotted_as_zero(self) -> None:
        rows = [(0.5, 1.0, 1.0, None, 10), (0.6, 0.5, 0.9, None, 5)]
        fig = plot_semantic_channel(rows)
        alarm_line = fig.axes[0].lines[2]
        assert all(y != y for y in alarm_line.get_ydata())  # NaN, never 0


class TestConditionPalette:
    def test_fixed_colour_per_condition_and_no_clash(self) -> None:
        from afg.eda.figures import CONDITION_COLORS

        assert list(CONDITION_COLORS) == ["C0", "C1", "C2", "C3"]
        assert len(set(CONDITION_COLORS.values())) == 4
        assert CONDITION_COLORS["C2"] == "#DE8F05"  # orange, as in the video figures


class TestCompactReportStyle:
    def test_compact_report_is_page_width_with_print_fonts(self) -> None:
        with report_style(compact=True):
            width, _ = plt.rcParams["figure.figsize"]
            assert 6.2 <= width <= 6.6
            assert 9 <= plt.rcParams["font.size"] <= 11
            assert plt.rcParams["savefig.dpi"] == 300

    def test_default_report_style_is_unchanged(self) -> None:
        with report_style():
            assert plt.rcParams["font.size"] == 12
            assert plt.rcParams["figure.figsize"] == [10, 4.6]


class TestHbarsNeutralColour:
    def test_single_colour_overrides_the_accent(self) -> None:
        fig = plot_hbars({"a": 3, "b": 1}, annotations=["3", "1"], xlabel="x", color="#333333")
        from matplotlib.colors import to_hex

        assert {to_hex(p.get_facecolor()) for p in fig.axes[0].patches} == {"#333333"}


class TestAgreementByAxisPrintOptions:
    ROWS: ClassVar[list[tuple[str, int, float, float]]] = [("Existencia", 37, 0.78, 0.92)]

    def test_colours_and_title_size_are_parametrised(self) -> None:
        from matplotlib.colors import to_hex

        fig = plot_agreement_by_axis(
            self.ROWS, title="t", colors=("#4D4D4D", "#BDBDBD"), title_size=10, panel_size=9
        )
        kappa_ax, agree_ax = fig.axes
        assert to_hex(kappa_ax.patches[0].get_facecolor()) == "#4d4d4d"
        assert to_hex(agree_ax.patches[0].get_facecolor()) == "#bdbdbd"
        assert agree_ax.patches[0].get_hatch()  # survives grayscale
        assert fig._suptitle.get_fontsize() == 10  # type: ignore[union-attr]
        assert kappa_ax.get_title(loc="left") == "Kappa"
        assert kappa_ax.title.get_fontsize() == 9 or kappa_ax._left_title.get_fontsize() == 9


class TestPlotNeededRecall:
    def _fig(self) -> Figure:
        from afg.eda.figures import plot_needed_recall

        with video_style():
            return plot_needed_recall(
                (0.787, 0.52, 0.96), 0.308, {"modelo-a": 0.49, "modelo-b": 0.705}, title="t"
            )

    def test_bars_run_from_the_needed_recall_down_by_recall(self) -> None:
        ax = self._fig().axes[0]
        labels = [t.get_text() for t in ax.get_yticklabels()]
        assert labels == [
            "Necesario para alcanzar a C1",
            "modelo-b",
            "modelo-a",
            "Corrida formal",
        ]
        assert [round(p.get_width(), 3) for p in ax.patches[:4]] == [0.787, 0.705, 0.49, 0.308]

    def test_interval_band_and_reference_line_mark_the_needed_value(self) -> None:
        ax = self._fig().axes[0]
        assert any(list(ln.get_xdata()) == [0.787, 0.787] for ln in ax.lines)
        legend = [t.get_text() for t in ax.get_legend().get_texts()]
        assert legend == ["Intervalo de 95 % del necesario (0,52 a 0,96)"]
        assert ax.get_xlabel() == "Recall de la extracción (τ = 0,70)"
