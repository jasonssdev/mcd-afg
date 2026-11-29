"""``afg experiment b-sufficiency-sample``: draws the blind human sample, calls no model."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

import pytest
from typer.testing import CliRunner

import afg.cli as afg_cli
from tests.test_cli_experiment_b_analysis import _bank
from tests.test_sufficiency_sample import _record

OUT = "sensibilidad-suficiencia"


@pytest.fixture
def root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(afg_cli, "EXPERIMENT_B_DIR", tmp_path)
    monkeypatch.setattr(afg_cli, "load_experiment_questions", lambda path: _bank())
    monkeypatch.setattr("afg.experiments.runner.default_excerpt_for", lambda q: f"P-{q.id}")
    monkeypatch.setattr(
        "afg.evaluation.passage.transcript_files_text", lambda spans: "t/ES2015a.md"
    )
    return tmp_path


def _write(root: Path, name: str, condition: str, *, abstained: bool, n: int = 10) -> None:
    folder = root / name
    folder.mkdir()
    records: list[dict[str, Any]] = []
    for q in range(n):
        for run in (1, 2, 3):
            record = _record(f"ES2015.q{q:03d}", condition, run, "E3", abstained=abstained)
            record["stratum"] = "E3_evolution"
            records.append(record)
    (folder / "respuestas.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in records), encoding="utf-8"
    )


def _invoke(*extra: str) -> Any:
    args = [
        "experiment",
        "b-sufficiency-sample",
        "--c2-relaxed",
        "c2-r",
        "--c2-strict",
        "c2-s",
        "--c3-relaxed",
        "c3-r",
        "--c3-strict",
        "c3-s",
        "--questions",
        "q.csv",
        *extra,
    ]
    return CliRunner().invoke(afg_cli.app, args)


def _all(root: Path, *, strict_abstained: bool = True, n: int = 10) -> None:
    _write(root, "c2-r", "C2", abstained=False, n=n)
    _write(root, "c3-r", "C3", abstained=False, n=n)
    _write(root, "c2-s", "C2", abstained=strict_abstained, n=n)
    _write(root, "c3-s", "C3", abstained=strict_abstained, n=n)


def test_writes_blind_sheet_and_key_in_the_sensitivity_folder(root: Path) -> None:
    _all(root)
    result = _invoke()
    assert result.exit_code == 0, result.output
    sheet = list(csv.DictReader((root / OUT / "muestra-juez.csv").open(encoding="utf-8")))
    key = list(csv.DictReader((root / OUT / "muestra-juez.clave.csv").open(encoding="utf-8")))
    # 20 questions x 3 runs = 60 eligible answers; 20 % = 12 questions-and-conditions.
    assert len(sheet) == len(key) == 12
    assert "condition" not in sheet[0]
    assert {row["condition"] for row in key} == {"C2", "C3"}
    assert sheet[0]["question"].startswith("t")


def test_nothing_is_written_when_the_strict_runs_never_abstained(root: Path) -> None:
    _all(root, strict_abstained=False)
    result = _invoke()
    assert result.exit_code == 1
    assert not (root / OUT).exists()


def test_refuses_a_missing_run_and_keeps_labelled_sheets(root: Path) -> None:
    _all(root)
    (root / "c3-s" / "respuestas.jsonl").unlink()
    assert _invoke().exit_code == 1
    _all_dir = root / OUT
    assert not _all_dir.exists()


def test_refuses_to_overwrite_a_labelled_sheet_without_force(root: Path) -> None:
    _all(root)
    assert _invoke().exit_code == 0
    sheet_path = root / OUT / "muestra-juez.csv"
    rows = list(csv.DictReader(sheet_path.open(encoding="utf-8")))
    rows[0]["correct"] = "si"
    with sheet_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    assert _invoke().exit_code == 1
    assert _invoke("--force").exit_code == 0
