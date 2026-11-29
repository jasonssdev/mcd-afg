"""Tests for the tables of notebook 40 (ADR 0027): they read stored files and call no model."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

from afg.experiments.sufficiency_notebook import (
    PENDING,
    abstention_support_frame,
    descriptive_frame,
    judge_sample_status,
    principal_frame,
    read_comparison,
    run_state_frame,
    secondary_frame,
)
from afg.experiments.sufficiency_sensitivity import build_sensitivity
from tests.test_sufficiency_sensitivity import SPEC, _inputs, relaxed_better


def _payload() -> dict[str, Any]:
    return build_sensitivity(_inputs(relaxed_better), SPEC)


def test_comparison_is_none_while_the_file_is_missing(tmp_path: Path) -> None:
    assert read_comparison(tmp_path / "comparacion.json") is None
    (tmp_path / "comparacion.json").write_text(json.dumps(_payload()), encoding="utf-8")
    assert read_comparison(tmp_path / "comparacion.json") is not None


def test_principal_frame_reads_the_four_way_verdict_from_the_payload() -> None:
    frame = principal_frame(_payload())
    assert list(frame["Condición"]) == ["C2", "C3"]
    assert set(frame["Veredicto"]) == {"mejora"}
    assert "[" in frame["Δ corrección"].iloc[0] and "," in frame["Δ corrección"].iloc[0]


def test_every_table_reads_pendiente_without_the_comparison() -> None:
    assert set(principal_frame(None)["Veredicto"]) == {PENDING}
    assert set(descriptive_frame(None, "c2_relaxed")["Corrección"]) == {PENDING}
    assert set(secondary_frame(None)["Diferencia de corrección"]) == {PENDING}


def test_descriptive_frame_has_one_row_per_stratum_with_e4_apart() -> None:
    frame = descriptive_frame(_payload(), "c2_relaxed")
    assert list(frame["Estrato"]) == ["E1", "E2", "E3", "E4", "E1-E3"]
    assert {"Abstención", "Con respaldo (todas)", "Con respaldo (respondidas)"} <= set(frame)
    assert "Segundos por respuesta" in frame


def test_secondary_frame_lists_the_five_comparisons() -> None:
    frame = secondary_frame(_payload())
    assert set(frame["Comparación"]) == {
        "C2 relajado - C1",
        "C3 relajado - C1",
        "C2 estricto - C2 formal",
        "C3 estricto - C3 formal",
        "C3 relajado - C2 relajado",
    }
    assert set(frame["Estrato"]) >= {"E1-E3", "E4"}


def _write_records(folder: Path, condition: str, n_questions: int, runs: int) -> None:
    folder.mkdir(parents=True)
    lines = [
        json.dumps(
            {
                "question_id": f"S.q{q}",
                "condition": condition,
                "run": r,
                "stratum": "E1_decision",
                "error": None,
            }
        )
        for q in range(n_questions)
        for r in range(1, runs + 1)
    ]
    (folder / "respuestas.jsonl").write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_run_states_distinguish_missing_partial_and_complete(tmp_path: Path) -> None:
    expected = {"S.q0": 3, "S.q1": 3}
    _write_records(tmp_path / "parcial", "C2", 2, 2)
    _write_records(tmp_path / "completa", "C2", 2, 3)
    frame = run_state_frame(
        {
            "C2 relajado": ("sin-carpeta", "C2"),
            "C2 estricto": ("parcial", "C2"),
            "C3 relajado": ("completa", "C2"),
        },
        runs_root=tmp_path,
        expected=expected,
    )
    states = dict(zip(frame["Corrida"], frame["Estado"], strict=True))
    assert states == {
        "C2 relajado": "sin corrida",
        "C2 estricto": "parcial (4 de 6 respuestas)",
        "C3 relajado": "completa",
    }


def test_abstention_support_frame_totals_outside_e4() -> None:
    def record(condition: str, stratum: str, supported: bool) -> dict[str, Any]:
        return {
            "question_id": "q",
            "condition": condition,
            "stratum": stratum,
            "answer": {"abstained": True},
            "verdict": {"evidence_supported": supported},
        }

    records = [
        record("C2", "E1_decision", True),
        record("C2", "E1_decision", False),
        record("C3", "E3_evolution", True),
        record("C2", "E4_absent", True),
    ]
    frame, total = abstention_support_frame(records)
    assert total == (3, 2)
    assert set(frame["Condición"]) == {"C2", "C3"}
    assert frame.loc[frame["Estrato"] == "E4", "Con respaldo"].iloc[0] == 1


def test_judge_sample_status(tmp_path: Path) -> None:
    assert judge_sample_status(tmp_path)["state"] == PENDING
    with (tmp_path / "muestra-juez.csv").open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["id", "correct", "evidence_supported"])
        writer.writeheader()
        writer.writerow({"id": "h001", "correct": "si", "evidence_supported": "si"})
        writer.writerow({"id": "h002", "correct": "", "evidence_supported": ""})
    status = judge_sample_status(tmp_path)
    assert (status["rows"], status["labelled"], status["state"]) == (2, 1, "en etiquetado")
    (tmp_path / "juez-humano.json").write_text("{}", encoding="utf-8")
    assert judge_sample_status(tmp_path)["state"] == "con acuerdo calculado"
