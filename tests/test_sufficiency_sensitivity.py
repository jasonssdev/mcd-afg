"""Tests for the sufficiency sensitivity analysis (ADR 0027, decisions 3 to 5).

Synthetic records only (ADR 0005): strata labels and verdict flags are the sole content.
"""

from __future__ import annotations

import csv
import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest

from afg.evaluation.scoring import DevelopmentResultError, IntervalSettings
from afg.experiments import analysis
from afg.experiments.analysis import EXTRACTORS, analyze_runs, report_to_dict
from afg.experiments.sufficiency_sensitivity import (
    EMPEORA,
    MEJORA,
    PRINCIPAL_LEVEL,
    SIN_DIFERENCIA,
    SUSTITUYE,
    SensitivityPairingError,
    SensitivityRun,
    SensitivitySpec,
    build_sensitivity,
    sensitivity_rows,
    sufficiency_verdict,
    unsupported_answer_rate,
    write_sensitivity,
)

STRATA = {
    **{f"q{i}": "E1_decision" for i in range(1, 5)},
    **{f"q{i}": "E2_conflict" for i in range(5, 9)},
    **{f"q{i}": "E3_evolution" for i in range(9, 13)},
    **{f"q{i}": "E4_absent" for i in range(13, 15)},
}
SPEC = SensitivitySpec(
    interval=IntervalSettings(n_resamples=300, confidence_level=0.95, seed=1),
)

Behaviour = Callable[[str, int], tuple[bool, bool, bool]]
"""``(question, run) -> (correct, abstained, evidence_supported)``."""


def _record(
    qid: str, condition: str, run: int, behaviour: Behaviour, *, seconds: float = 2.0
) -> dict[str, Any]:
    correct, abstained, supported = behaviour(qid, run)
    return {
        "question_id": qid,
        "condition": condition,
        "run": run,
        "stratum": STRATA[qid],
        "partition": "evaluation",
        "schema_version": 2,
        "error": None,
        "judge_failure": None,
        "verdict": {"correct": correct, "evidence_supported": supported, "outdated": False},
        "answer": {"abstained": abstained},
        "citation_correct": correct and not abstained,
        "answer_seconds": seconds,
    }


def _run(
    name: str,
    condition: str,
    behaviour: Behaviour,
    *,
    sufficiency_check: bool | None = True,
    extra: dict[str, Any] | None = None,
    questions: list[str] | None = None,
) -> SensitivityRun:
    manifest: dict[str, Any] = {"ollama_version": "0.40.16", **(extra or {})}
    if sufficiency_check is not None:
        manifest["sufficiency_check"] = sufficiency_check
    records = [
        _record(q, condition, r, behaviour) for q in questions or list(STRATA) for r in (1, 2, 3)
    ]
    return SensitivityRun(name=name, records=records, manifest=manifest)


def strict(q: str, r: int) -> tuple[bool, bool, bool]:
    # Strict check abstains on half of the questions (abstention is "supported" by the judge).
    return (
        (False, True, True)
        if int(q[1:]) % 2 == 0 and not q.startswith("q1")
        else (True, False, True)
    )


def relaxed_better(q: str, r: int) -> tuple[bool, bool, bool]:
    return (True, False, True)


def relaxed_unsupported(q: str, r: int) -> tuple[bool, bool, bool]:
    return (True, False, False)


def all_wrong(q: str, r: int) -> tuple[bool, bool, bool]:
    return (False, False, True)


def _inputs(relaxed: Behaviour, **overrides: SensitivityRun) -> dict[str, SensitivityRun]:
    runs = {
        "c2_relaxed": _run("c2r", "C2", relaxed, sufficiency_check=False),
        "c2_strict": _run("c2s", "C2", strict),
        "c3_relaxed": _run("c3r", "C3", relaxed, sufficiency_check=False),
        "c3_strict": _run("c3s", "C3", strict),
        "c1": _run("c1", "C1", strict, sufficiency_check=None),
        "c2_formal": _run(
            "c2f", "C2", strict, sufficiency_check=None, extra={"ollama_version": "0.32.9"}
        ),
        "c3_formal": _run(
            "c3f", "C3", strict, sufficiency_check=None, extra={"ollama_version": "0.32.9"}
        ),
    }
    runs.update(overrides)
    return runs


# --- the unsupported answer rate ----------------------------------------------------------------


def test_unsupported_answer_flags_only_answers_the_judge_does_not_support() -> None:
    answered_unsupported = _record("q1", "C2", 1, relaxed_unsupported)
    answered_supported = _record("q1", "C2", 1, relaxed_better)
    abstained = _record("q1", "C2", 1, lambda q, r: (False, True, False))
    assert unsupported_answer_rate(answered_unsupported) == 1.0
    assert unsupported_answer_rate(answered_supported) == 0.0
    assert unsupported_answer_rate(abstained) == 0.0


def test_unsupported_answer_leaves_unjudged_records_out() -> None:
    errored = {**_record("q1", "C2", 1, relaxed_better), "error": "boom"}
    failed = {**_record("q1", "C2", 1, relaxed_better), "judge_failure": "timeout"}
    no_flag = _record("q1", "C2", 1, relaxed_better)
    no_flag["verdict"] = {"correct": True, "evidence_supported": None}
    assert unsupported_answer_rate(errored) is None
    assert unsupported_answer_rate(failed) is None
    assert unsupported_answer_rate(no_flag) is None


def test_the_extractor_is_not_registered_so_formal_tables_do_not_change() -> None:
    assert set(EXTRACTORS) == {
        "correct",
        "evidence_supported",
        "citation_correct",
        "citation_precision",
        "abstention_correct",
        "outdated_among_answered",
        "wrong_among_answered",
    }
    records = [_record(q, c, r, strict) for q in STRATA for c in ("C1", "C2") for r in (1, 2, 3)]
    report = analyze_runs(
        records,
        settings=IntervalSettings(n_resamples=50, confidence_level=0.95, seed=1),
        min_questions=1,
    )
    assert "unsupported" not in json.dumps(report_to_dict(report))
    assert analysis.EXTRACTORS is EXTRACTORS


# --- the verdict --------------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("correct_lower", "correct_upper", "unsupported_lower", "expected"),
    [
        (0.01, 0.2, 0.0, MEJORA),  # unsupported lower == 0: increase not shown
        (0.01, 0.2, -0.05, MEJORA),
        (0.01, 0.2, 0.001, SUSTITUYE),
        (0.0, 0.2, -0.1, SIN_DIFERENCIA),  # correctness lower == 0 is not above 0
        (-0.1, 0.0, 0.0, SIN_DIFERENCIA),  # upper == 0 is not below 0
        (-0.2, -0.001, 0.5, EMPEORA),
        (-0.1, 0.1, 0.0, SIN_DIFERENCIA),
    ],
)
def test_verdict_boundaries(
    correct_lower: float, correct_upper: float, unsupported_lower: float, expected: str
) -> None:
    assert sufficiency_verdict(correct_lower, correct_upper, unsupported_lower) == expected


@pytest.mark.parametrize(
    ("correct_lower", "correct_upper", "unsupported_lower", "expected"),
    [
        # A bound that is exactly zero but carries floating-point noise from summing thirds.
        (0.0135, 0.126, 7.5e-19, MEJORA),
        (0.0135, 0.126, -7.5e-19, MEJORA),
        (7.5e-19, 0.126, 0.05, SIN_DIFERENCIA),
        (-0.2, -7.5e-19, 0.05, SIN_DIFERENCIA),
    ],
)
def test_verdict_reads_floating_point_noise_around_zero_as_zero(
    correct_lower: float, correct_upper: float, unsupported_lower: float, expected: str
) -> None:
    assert sufficiency_verdict(correct_lower, correct_upper, unsupported_lower) == expected


def test_verdict_labels_are_the_adr_wording() -> None:
    assert MEJORA == "mejora"
    assert SUSTITUYE == "cambia abstenciones por respuestas sin respaldo"
    assert EMPEORA == "empeora"
    assert SIN_DIFERENCIA == "sin diferencia demostrada"


def test_principal_level_is_bonferroni_over_two_conditions() -> None:
    assert pytest.approx(0.975) == PRINCIPAL_LEVEL


# --- the comparison -----------------------------------------------------------------------------


def test_relaxed_that_answers_more_with_support_improves() -> None:
    payload = build_sensitivity(_inputs(relaxed_better), SPEC)
    for condition in ("C2", "C3"):
        principal = payload["principal"]["conditions"][condition]
        assert principal["correct"]["difference"] > 0
        assert principal["correct"]["lower"] > 0
        assert principal["unsupported_answer_rate"]["difference"] == 0
        assert principal["verdict"] == MEJORA
    assert payload["principal"]["level"] == pytest.approx(0.975)
    assert payload["bootstrap"]["seed"] == 1 and payload["bootstrap"]["n_resamples"] == 300


def test_relaxed_that_answers_without_support_substitutes() -> None:
    payload = build_sensitivity(_inputs(relaxed_unsupported), SPEC)
    principal = payload["principal"]["conditions"]["C2"]
    assert principal["unsupported_answer_rate"]["lower"] > 0
    assert principal["verdict"] == SUSTITUYE


def test_relaxed_that_is_worse_reads_as_empeora() -> None:
    inputs = _inputs(all_wrong)
    inputs["c2_strict"] = _run("c2s", "C2", relaxed_better)
    payload = build_sensitivity(inputs, SPEC)
    assert payload["principal"]["conditions"]["C2"]["verdict"] == EMPEORA


def test_principal_pools_e1_to_e3_and_leaves_e4_out() -> None:
    payload = build_sensitivity(_inputs(relaxed_better), SPEC)
    assert payload["principal"]["conditions"]["C2"]["n_questions"] == 12
    assert payload["principal"]["strata"] == ["E1", "E2", "E3"]


def test_descriptive_covers_each_run_stratum_and_pool() -> None:
    payload = build_sensitivity(_inputs(relaxed_better), SPEC)
    cell = payload["descriptive"]["c2_relaxed"]
    assert list(cell) == ["E1", "E2", "E3", "E4", "E1-E3"]
    pooled = cell["E1-E3"]
    assert pooled["correct"]["point"] == pytest.approx(1.0)
    assert pooled["abstention_rate"] == 0.0
    assert pooled["evidence_supported"]["point"] == pytest.approx(1.0)
    assert pooled["evidence_supported_among_answered"]["point"] == pytest.approx(1.0)
    assert pooled["answer_seconds"] == pytest.approx(2.0)
    assert payload["descriptive"]["c2_strict"]["E1-E3"]["abstention_rate"] > 0


def test_secondary_pairs_are_present_with_95_percent_level() -> None:
    payload = build_sensitivity(_inputs(relaxed_better), SPEC)
    names = {s["comparison"] for s in payload["secondary"]}
    assert names == {
        "C2 relajado - C1",
        "C3 relajado - C1",
        "C2 estricto - C2 formal",
        "C3 estricto - C3 formal",
        "C3 relajado - C2 relajado",
    }
    assert {s["level"] for s in payload["secondary"]} == {0.95}
    assert {s["stratum"] for s in payload["secondary"]} == {"E1", "E2", "E3", "E4", "E1-E3"}


def test_build_is_deterministic() -> None:
    first = build_sensitivity(_inputs(relaxed_better), SPEC)
    second = build_sensitivity(_inputs(relaxed_better), SPEC)
    assert json.dumps(first, sort_keys=True) == json.dumps(second, sort_keys=True)


# --- refusals -----------------------------------------------------------------------------------


def test_refuses_a_run_whose_manifest_contradicts_its_role() -> None:
    inputs = _inputs(relaxed_better)
    inputs["c2_relaxed"] = _run("c2r", "C2", relaxed_better, sufficiency_check=True)
    with pytest.raises(SensitivityPairingError, match="c2_relaxed"):
        build_sensitivity(inputs, SPEC)
    inputs = _inputs(relaxed_better)
    inputs["c3_strict"] = _run("c3s", "C3", strict, sufficiency_check=False)
    with pytest.raises(SensitivityPairingError, match="c3_strict"):
        build_sensitivity(inputs, SPEC)


def test_a_relaxed_run_without_the_key_is_refused() -> None:
    inputs = _inputs(relaxed_better)
    inputs["c3_relaxed"] = _run("c3r", "C3", relaxed_better, sufficiency_check=None)
    with pytest.raises(SensitivityPairingError, match="c3_relaxed"):
        build_sensitivity(inputs, SPEC)


def test_refuses_different_question_sets() -> None:
    inputs = _inputs(relaxed_better)
    inputs["c2_relaxed"] = _run(
        "c2r", "C2", relaxed_better, sufficiency_check=False, questions=list(STRATA)[:-1]
    )
    with pytest.raises(SensitivityPairingError, match="preguntas"):
        build_sensitivity(inputs, SPEC)


def test_refuses_mixed_environments() -> None:
    inputs = _inputs(relaxed_better)
    inputs["c1"] = _run("c1", "C1", strict, sufficiency_check=None, extra={"environment": "hosted"})
    with pytest.raises(SensitivityPairingError, match="entorno"):
        build_sensitivity(inputs, SPEC)
    inputs = _inputs(relaxed_better)
    inputs["c3_strict"] = _run("c3s", "C3", strict, extra={"ollama_version": "0.32.9"})
    with pytest.raises(SensitivityPairingError, match="entorno"):
        build_sensitivity(inputs, SPEC)


def test_refuses_a_run_without_records_of_its_condition() -> None:
    inputs = _inputs(relaxed_better)
    inputs["c2_strict"] = _run("c2s", "C3", strict)
    with pytest.raises(SensitivityPairingError, match="c2_strict"):
        build_sensitivity(inputs, SPEC)


def test_refuses_a_missing_manifest() -> None:
    inputs = _inputs(relaxed_better)
    inputs["c2_formal"] = SensitivityRun(
        name="c2f", records=inputs["c2_formal"].records, manifest=None
    )
    with pytest.raises(SensitivityPairingError, match="c2_formal"):
        build_sensitivity(inputs, SPEC)


def test_refuses_development_records() -> None:
    inputs = _inputs(relaxed_better)
    run = inputs["c1"]
    inputs["c1"] = SensitivityRun(
        name="c1",
        records=[{**r, "partition": "development"} for r in run.records],
        manifest=run.manifest,
    )
    with pytest.raises(DevelopmentResultError):
        build_sensitivity(inputs, SPEC)


# --- output -------------------------------------------------------------------------------------


def test_rows_and_files_are_deterministic(tmp_path: Path) -> None:
    payload = build_sensitivity(_inputs(relaxed_better), SPEC)
    rows = sensitivity_rows(payload)
    assert {r["kind"] for r in rows} == {"principal", "secondary", "descriptive"}
    principal = [r for r in rows if r["kind"] == "principal"]
    assert {r["metric"] for r in principal} == {"correct", "unsupported_answer_rate"}
    assert {r["verdict"] for r in principal} == {MEJORA}
    json_path, csv_path = write_sensitivity(payload, tmp_path / "out")
    assert json_path.name == "comparacion.json" and csv_path.name == "comparacion.csv"
    first = csv_path.read_bytes()
    write_sensitivity(payload, tmp_path / "out")
    assert csv_path.read_bytes() == first
    with csv_path.open(encoding="utf-8", newline="") as handle:
        assert len(list(csv.DictReader(handle))) == len(rows)
    assert json.loads(json_path.read_text(encoding="utf-8"))["adr"] == "0027"
