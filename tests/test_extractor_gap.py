"""Tests for the extractor gap analysis (issue #340): recall C2 would need to match C1.

No model and no stored run: records are synthetic.
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from afg.experiments.extractor_gap import (
    ALREADY_REACHED,
    ATTAINABLE,
    UNATTAINABLE,
    GapSettings,
    answer_comparison_rows,
    answer_run_records,
    candidate_recalls,
    estimate_gap,
    expected_runs,
    model_placement,
    per_series_gap,
    predicted_accuracy,
    question_means,
    recall_by_series,
    required_recall,
)

SETTINGS = GapSettings(resamples=2000, seed=42, confidence_level=0.95)


def _record(question: str, condition: str, run: int, correct: bool, *, series: str = "S1") -> dict:
    return {
        "question_id": question,
        "condition": condition,
        "run": run,
        "series_id": series,
        "stratum": "E3_evolution",
        "partition": "evaluation",
        "error": None,
        "judge_failure": None,
        "verdict": {"correct": correct},
    }


def _records(condition: str, flags: dict[str, list[bool]], *, series: dict | None = None) -> list:
    return [
        _record(q, condition, run, ok, series=(series or {}).get(q, "S1"))
        for q, runs in flags.items()
        for run, ok in enumerate(runs)
    ]


def test_required_recall_interpolates_linearly() -> None:
    # C2 0.2 at recall 0.3, C3 0.8 at recall 1, C1 0.5: halfway in accuracy.
    result = required_recall(acc_c1=0.5, acc_c2=0.2, acc_c3=0.8, recall_c2=0.3)
    assert result.state == ATTAINABLE
    assert result.value == pytest.approx(0.3 + 0.5 * 0.7)


def test_required_recall_flags_unattainable_even_with_perfect_extraction() -> None:
    result = required_recall(acc_c1=0.8, acc_c2=0.2, acc_c3=0.8, recall_c2=0.3)
    assert result.state == UNATTAINABLE
    assert result.value is None


def test_required_recall_flags_already_reached() -> None:
    result = required_recall(acc_c1=0.4, acc_c2=0.4, acc_c3=0.8, recall_c2=0.3)
    assert result.state == ALREADY_REACHED
    assert result.value is None


def test_already_reached_wins_when_c2_is_above_c3() -> None:
    result = required_recall(acc_c1=0.4, acc_c2=0.9, acc_c3=0.3, recall_c2=0.3)
    assert result.state == ALREADY_REACHED


def test_predicted_accuracy_follows_the_same_line() -> None:
    assert predicted_accuracy(0.3, acc_c2=0.2, acc_c3=0.8, recall_c2=0.3) == pytest.approx(0.2)
    assert predicted_accuracy(1.0, acc_c2=0.2, acc_c3=0.8, recall_c2=0.3) == pytest.approx(0.8)
    assert predicted_accuracy(0.65, acc_c2=0.2, acc_c3=0.8, recall_c2=0.3) == pytest.approx(0.5)


def test_question_means_average_the_runs_and_filter_the_stratum() -> None:
    records = _records("C1", {"q1": [True, False, True], "q2": [False, False, False]})
    records.append({**_record("q3", "C1", 0, True), "stratum": "E1_point_fact"})
    records.append(_record("q1", "C2", 0, True))
    means = question_means(records, "C1", ("E3",))
    assert means == {"q1": pytest.approx(2 / 3), "q2": 0.0}
    pooled = question_means(records, "C1", ("E1", "E2", "E3"))
    assert set(pooled) == {"q1", "q2", "q3"}


def _gap_records() -> tuple[list, list, list]:
    qs = [f"q{i}" for i in range(20)]
    c1 = _records("C1", {q: [i < 10] * 3 for i, q in enumerate(qs)})  # 0.5
    c2 = _records("C2", {q: [i < 4] * 3 for i, q in enumerate(qs)})  # 0.2
    c3 = _records("C3", {q: [i < 16] * 3 for i, q in enumerate(qs)})  # 0.8
    return c1, c2, c3


def test_estimate_gap_point_interval_and_shares() -> None:
    c1, c2, c3 = _gap_records()
    gap = estimate_gap(c1, c2, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)
    assert (gap.acc_c1, gap.acc_c2, gap.acc_c3) == (
        pytest.approx(0.5),
        pytest.approx(0.2),
        pytest.approx(0.8),
    )
    assert gap.n_questions == 20
    assert gap.point.value == pytest.approx(0.65)
    assert gap.interval is not None
    low, high = gap.interval
    assert 0.3 < low < 0.65 < high <= 1.0
    assert 0.0 <= gap.share_unattainable <= 1.0
    assert gap.share_defined + gap.share_unattainable + gap.share_reached == pytest.approx(1.0)


def test_estimate_gap_is_deterministic_for_a_seed() -> None:
    c1, c2, c3 = _gap_records()
    first = estimate_gap(c1, c2, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)
    second = estimate_gap(c1, c2, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)
    assert first == second


def test_estimate_gap_reports_unattainable_share_and_no_interval() -> None:
    qs = [f"q{i}" for i in range(10)]
    c1 = _records("C1", {q: [True] * 3 for q in qs})
    c2 = _records("C2", {q: [False] * 3 for q in qs})
    c3 = _records("C3", {q: [i < 5] * 3 for i, q in enumerate(qs)})
    gap = estimate_gap(c1, c2, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)
    assert gap.point.state == UNATTAINABLE
    assert gap.share_unattainable == 1.0
    assert gap.interval is None


def test_estimate_gap_pairs_questions_and_refuses_empty_overlap() -> None:
    c1, c2, c3 = _gap_records()
    c2_other = [{**r, "question_id": "x" + r["question_id"]} for r in c2]
    with pytest.raises(ValueError, match="no question"):
        estimate_gap(c1, c2_other, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)


def test_per_series_gap_skips_undefined_series_and_keeps_the_reason() -> None:
    flags_c1 = {"a1": [True] * 3, "a2": [False] * 3, "b1": [True] * 3, "b2": [True] * 3}
    flags_c2 = {"a1": [False] * 3, "a2": [False] * 3, "b1": [False] * 3, "b2": [False] * 3}
    flags_c3 = {"a1": [True] * 3, "a2": [True] * 3, "b1": [True] * 3, "b2": [True] * 3}
    flags_c1["c1"] = flags_c2["c1"] = flags_c3["c1"] = [True] * 3
    series = {"a1": "A", "a2": "A", "b1": "B", "b2": "B", "c1": "C"}
    c1 = _records("C1", flags_c1, series=series)
    c2 = _records("C2", flags_c2, series=series)
    c3 = _records("C3", flags_c3, series=series)
    rows = per_series_gap(c1, c2, c3, strata=("E3",), recall_by_series={"A": 0.4, "B": 0.2})
    by = {r["series"]: r for r in rows}
    assert by["A"]["state"] == ATTAINABLE
    assert by["A"]["required_recall"] == pytest.approx(0.4 + 0.5 * 0.6)
    assert by["B"]["state"] == UNATTAINABLE  # C3 equals C1 there
    assert by["B"]["required_recall"] is None
    assert "C" not in by  # no stored recall for that series


def test_model_placement_against_the_interval() -> None:
    c1, c2, c3 = _gap_records()
    gap = estimate_gap(c1, c2, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)
    assert gap.interval is not None
    low, high = gap.interval
    rows = model_placement({"low": low - 0.05, "mid": (low + high) / 2, "high": high + 0.01}, gap)
    positions = {r["model"]: r["position"] for r in rows}
    assert positions == {"low": "por debajo", "mid": "dentro", "high": "por encima"}


def test_model_placement_without_a_threshold_says_so() -> None:
    qs = [f"q{i}" for i in range(6)]
    c1 = _records("C1", {q: [True] * 3 for q in qs})
    c2 = _records("C2", {q: [False] * 3 for q in qs})
    c3 = _records("C3", {q: [False] * 3 for q in qs})
    gap = estimate_gap(c1, c2, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)
    rows = model_placement({"m": 0.9}, gap)
    assert rows[0]["position"] == "sin umbral alcanzable"


def test_recall_by_series_reads_the_stored_report() -> None:
    informe = {
        "curve": [
            {
                "tau": 0.7,
                "origin_meetings": {
                    "pooled": {"recall": 0.3},
                    "by_series": {"A": {"recall": 0.4}, "B": {"recall": 0.2}},
                },
            }
        ]
    }
    pooled, by_series = recall_by_series(informe, 0.7)
    assert pooled == 0.3
    assert by_series == {"A": 0.4, "B": 0.2}
    with pytest.raises(ValueError, match="tau"):
        recall_by_series(informe, 0.8)


def _write_run(folder: Path, records: list[dict]) -> None:
    folder.mkdir(parents=True)
    (folder / "respuestas.jsonl").write_text(
        "\n".join(json.dumps(r) for r in records) + "\n", encoding="utf-8"
    )


def test_answer_run_records_is_none_when_missing_or_incomplete(tmp_path: Path) -> None:
    expected = {"q1": 3, "q2": 3}
    assert answer_run_records(tmp_path / "nope", "C2", expected) is None
    partial = _records("C2", {"q1": [True] * 3})
    _write_run(tmp_path / "partial", partial)
    assert answer_run_records(tmp_path / "partial", "C2", expected) is None
    full = _records("C2", {"q1": [True] * 3, "q2": [False] * 3})
    _write_run(tmp_path / "full", full)
    loaded = answer_run_records(tmp_path / "full", "C2", expected)
    assert loaded is not None and len(loaded) == 6


def test_answer_run_records_ignores_failed_records(tmp_path: Path) -> None:
    full = _records("C2", {"q1": [True] * 3})
    full[0] = {**full[0], "error": "boom"}
    _write_run(tmp_path / "run", full)
    assert answer_run_records(tmp_path / "run", "C2", {"q1": 3}) is None


def test_candidate_recalls_reads_models_and_the_local_baseline() -> None:
    def entry(recall: float) -> dict:
        return {"status": "ok", "taus": {"0.70": {"candidate": {"recall": recall}}}}

    comparison = {
        "candidates": [
            {"label": "m-small", "status": "ok", "vs_formal": entry(0.5)},
            {"label": "m-large", "status": "ok", "vs_formal": entry(0.7)},
            {"label": "m-missing", "status": "pendiente", "vs_formal": {"status": "pendiente"}},
        ],
        "version_effect": {"label": "qwen3:8b@0.7.3", **entry(0.31)},
    }
    assert candidate_recalls(comparison, 0.7) == {
        "m-small": 0.5,
        "m-large": 0.7,
        "qwen3:8b@0.7.3": 0.31,
    }
    assert candidate_recalls({"candidates": []}, 0.7) == {}


def test_expected_runs_counts_the_runs_of_each_question() -> None:
    records = _records("C1", {"q1": [True] * 3, "q2": [False] * 2})
    assert expected_runs(records, "C1", ("E3",)) == {"q1": 3, "q2": 2}


def test_answer_comparison_rows_predicted_observed_and_reference() -> None:
    c1, c2, c3 = _gap_records()
    gap = estimate_gap(c1, c2, c3, strata=("E3",), recall_c2=0.3, settings=SETTINGS)
    run = _records("C2", {f"q{i}": [i < 10] * 3 for i in range(20)})  # observed 0.5
    rows = answer_comparison_rows(
        {"done": 0.65, "todo": 0.4},
        gap,
        {"done": run, "todo": None},
        reference_accuracy=0.6,
        strata=("E3",),
    )
    by = {r["model"]: r for r in rows}
    assert by["done"]["predicted"] == pytest.approx(0.5)
    assert by["done"]["observed"] == pytest.approx(0.5)
    assert by["done"]["difference"] == pytest.approx(0.0)
    assert by["done"]["versus_reference"] == pytest.approx(-0.1)
    assert by["todo"]["observed"] is None
    assert by["todo"]["difference"] is None
    assert by["todo"]["versus_reference"] is None
