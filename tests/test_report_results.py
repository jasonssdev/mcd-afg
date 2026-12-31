"""Tests for ``afg.experiments.report_results`` (values behind the final-report figures)."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any, ClassVar

import pandas as pd
import pytest

from afg.experiments.report_results import paired_contrast, pooled_recall_interval, role_points


def _paired() -> pd.DataFrame:
    rows = [
        # (a, b, stratum, metric, n, diff, low, high, primary)
        ("C2", "C1", "E3", "correct", 24, -0.375, -0.611, -0.139, True),
        ("C2", "C1", "E1", "correct", 25, -0.293, -0.493, -0.08, False),
        ("C2", "C1", "ALL", "correct", 99, -0.229, -0.330, -0.128, False),
        ("C2", "C1", "E1", "evidence_supported", 25, 0.147, -0.08, 0.373, False),
        ("C2", "C3", "E1", "correct", 25, -0.293, -0.507, -0.067, False),
        ("C2", "C3", "ALL", "correct", 99, -0.31, -0.404, -0.215, False),
    ]
    return pd.DataFrame(
        [
            {
                "condition_a": a,
                "condition_b": b,
                "stratum": s,
                "metric": m,
                "n_pairs": n,
                "difference": d,
                "difference_lower": lo,
                "difference_upper": hi,
                "primary": p,
            }
            for a, b, s, m, n, d, lo, hi, p in rows
        ]
    )


class TestPairedContrast:
    def test_selects_the_metric_and_orders_strata_with_total_last(self) -> None:
        out = paired_contrast(_paired(), "C2", "C1")
        assert list(out["stratum"]) == ["E1", "E3", "ALL"]
        assert list(out["n_pairs"]) == [25, 24, 99]
        assert out["difference"].tolist() == [-0.293, -0.375, -0.229]

    def test_marks_the_preregistered_primary_contrast(self) -> None:
        out = paired_contrast(_paired(), "C2", "C1")
        assert out.set_index("stratum")["primary"].to_dict() == {
            "E1": False,
            "E3": True,
            "ALL": False,
        }

    def test_reverses_a_stored_contrast_by_swapping_and_negating_the_interval(self) -> None:
        out = paired_contrast(_paired(), "C3", "C2").set_index("stratum")
        assert out.loc["E1", "difference"] == pytest.approx(0.293)
        assert out.loc["E1", "lower"] == pytest.approx(0.067)
        assert out.loc["E1", "upper"] == pytest.approx(0.507)
        assert not out["primary"].any()

    def test_a_reversed_zero_difference_is_plain_zero_not_negative_zero(self) -> None:
        table = _paired()
        table.loc[table["stratum"] == "ALL", ["difference", "difference_lower"]] = 0.0
        out = paired_contrast(table, "C3", "C2").set_index("stratum")
        assert str(out.loc["ALL", "difference"]) == "0.0"
        assert str(out.loc["ALL", "upper"]) == "0.0"

    def test_missing_contrast_is_an_error_not_an_empty_table(self) -> None:
        with pytest.raises(ValueError, match=r"C3 and C1"):
            paired_contrast(_paired(), "C3", "C1")


class TestPooledRecallInterval:
    INFORME: ClassVar[dict[str, Any]] = {
        "curve": [
            {
                "tau": 0.7,
                "origin_meetings": {
                    "pooled": {"recall": 0.308, "intervals": {"recall": [0.247, 0.373]}}
                },
            }
        ]
    }

    def test_reads_point_and_interval_at_the_threshold(self) -> None:
        assert pooled_recall_interval(self.INFORME, 0.7) == (0.308, 0.247, 0.373)

    def test_unknown_threshold_raises(self) -> None:
        with pytest.raises(ValueError, match=r"tau 0\.8"):
            pooled_recall_interval(self.INFORME, 0.8)


class TestRolePoints:
    def test_keeps_the_order_and_the_pre_registered_interval(self) -> None:
        rows = [
            SimpleNamespace(role="PM", ratio=1.16, ci_95=(1.02, 1.30), n_reference=120),
            SimpleNamespace(role="UI", ratio=0.43, ci_95=(0.23, 0.66), n_reference=40),
        ]
        report = SimpleNamespace(rows=tuple(rows))
        points = role_points(report, {"PM": "Jefe de proyecto (PM)", "UI": "Interfaz (UI)"})
        assert points == [
            ("Jefe de proyecto (PM)", 1.16, 1.02, 1.30, 120),
            ("Interfaz (UI)", 0.43, 0.23, 0.66, 40),
        ]
