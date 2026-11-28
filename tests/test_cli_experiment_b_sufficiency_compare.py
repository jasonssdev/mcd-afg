"""``afg experiment b-sufficiency-compare``: reads stored runs, calls no model (ADR 0027)."""

from __future__ import annotations

import json
from collections.abc import Callable
from pathlib import Path
from typing import Any

import pytest
from typer.testing import CliRunner

import afg.cli as afg_cli
from tests.test_sufficiency_sensitivity import (
    STRATA,
    _record,
    relaxed_better,
    relaxed_unsupported,
    strict,
)

ROLE_OPTIONS = {
    "c2_relaxed": "--c2-relaxed",
    "c2_strict": "--c2-strict",
    "c3_relaxed": "--c3-relaxed",
    "c3_strict": "--c3-strict",
}
FORMAL = "experimento-b-formal"
C1_NOW = "experimento-b-c1-ollama-0-40-16"


def _write_run(
    root: Path,
    name: str,
    condition: str,
    behaviour: Callable[[str, int], tuple[bool, bool, bool]],
    manifest: dict[str, Any],
) -> None:
    folder = root / name
    folder.mkdir(parents=True)
    records = [_record(q, condition, r, behaviour) for q in STRATA for r in (1, 2, 3)]
    (folder / "respuestas.jsonl").write_text(
        "".join(json.dumps(r) + "\n" for r in records), encoding="utf-8"
    )
    if manifest is not None:
        (folder / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")


def _write_all(root: Path, relaxed: Callable[[str, int], tuple[bool, bool, bool]]) -> None:
    now = {"ollama_version": "0.40.16"}
    _write_run(root, "c2-r", "C2", relaxed, {**now, "sufficiency_check": False})
    _write_run(root, "c2-s", "C2", strict, {**now, "sufficiency_check": True})
    _write_run(root, "c3-r", "C3", relaxed, {**now, "sufficiency_check": False})
    _write_run(root, "c3-s", "C3", strict, {**now, "sufficiency_check": True})
    _write_run(root, C1_NOW, "C1", strict, now)
    formal = {"ollama_version": "0.32.9"}
    _write_run(root, FORMAL, "C2", strict, formal)
    # The formal folder holds every condition, as in the real one.
    extra = [_record(q, "C3", r, strict) for q in STRATA for r in (1, 2, 3)]
    with (root / FORMAL / "respuestas.jsonl").open("a", encoding="utf-8") as handle:
        handle.write("".join(json.dumps(r) + "\n" for r in extra))


@pytest.fixture
def root(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    monkeypatch.setattr(afg_cli, "EXPERIMENT_B_DIR", tmp_path)
    return tmp_path


ARGS = (
    "--c2-relaxed",
    "c2-r",
    "--c2-strict",
    "c2-s",
    "--c3-relaxed",
    "c3-r",
    "--c3-strict",
    "c3-s",
)


def _invoke(*args: str) -> Any:
    return CliRunner().invoke(afg_cli.app, ["experiment", "b-sufficiency-compare", *args])


def test_writes_json_and_csv_and_prints_the_verdicts(root: Path) -> None:
    _write_all(root, relaxed_better)
    result = _invoke(*ARGS)
    assert result.exit_code == 0, result.output
    out = " ".join(result.output.split())
    assert "mejora" in out
    folder = root / "sensibilidad-suficiencia"
    payload = json.loads((folder / "comparacion.json").read_text(encoding="utf-8"))
    assert payload["principal"]["conditions"]["C2"]["verdict"] == "mejora"
    assert payload["runs"]["c1"] == C1_NOW and payload["runs"]["c2_formal"] == FORMAL
    assert (folder / "comparacion.csv").is_file()


def test_output_is_deterministic(root: Path) -> None:
    _write_all(root, relaxed_unsupported)
    assert _invoke(*ARGS).exit_code == 0
    csv_path = root / "sensibilidad-suficiencia" / "comparacion.csv"
    first = csv_path.read_bytes()
    assert _invoke(*ARGS).exit_code == 0
    assert csv_path.read_bytes() == first
    assert "cambia abstenciones por respuestas sin respaldo" in (
        root / "sensibilidad-suficiencia" / "comparacion.json"
    ).read_text(encoding="utf-8")


def test_a_manifest_that_contradicts_its_role_is_refused(root: Path) -> None:
    _write_all(root, relaxed_better)
    swapped = json.loads((root / "c2-r" / "manifest.json").read_text(encoding="utf-8"))
    swapped["sufficiency_check"] = True
    (root / "c2-r" / "manifest.json").write_text(json.dumps(swapped), encoding="utf-8")
    result = _invoke(*ARGS)
    assert result.exit_code == 1
    assert "c2_relaxed" in " ".join(result.output.split())
    assert not (root / "sensibilidad-suficiencia").exists()


def test_a_missing_run_is_refused_without_writing(root: Path) -> None:
    _write_all(root, relaxed_better)
    result = _invoke(*ARGS, "--c1", "no-existe")
    assert result.exit_code == 1
    assert "no-existe" in " ".join(result.output.split())
    assert not (root / "sensibilidad-suficiencia").exists()


def test_accepts_other_formal_and_c1_folders(root: Path) -> None:
    _write_all(root, relaxed_better)
    (root / FORMAL).rename(root / "otra-formal")
    result = _invoke(*ARGS, "--c2-formal", "otra-formal", "--c3-formal", "otra-formal")
    assert result.exit_code == 0, result.output
