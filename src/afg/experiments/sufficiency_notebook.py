"""Tables of notebook 40, the sensitivity to the sufficiency check (ADR 0027).

Every figure the notebook shows comes from here (or from
:mod:`afg.experiments.sufficiency_sensitivity`) and is tested; the notebook only calls these
functions and displays the result. Nothing here calls a model: the functions read the stored
``comparacion.json``, the run folders and the judge sample files. While a file or a run is
missing the tables read ``pendiente`` (as :mod:`afg.experiments.hosted_notebook` does), so the
notebook executes before the runs finish.

Text meant for a reader is Spanish, with a decimal comma.
"""

from __future__ import annotations

import json
from collections.abc import Iterable, Mapping
from pathlib import Path
from typing import Any

import pandas as pd

from afg.experiments.analysis import Record
from afg.experiments.extractor_gap import answer_run_records
from afg.experiments.hosted_notebook import PENDING, format_es, format_interval
from afg.experiments.runner import RECORDS_FILE, load_records
from afg.experiments.sufficiency_sensitivity import (
    ALL_STRATA,
    CORRECT,
    SECONDARY_PAIRS,
    UNSUPPORTED,
)
from afg.experiments.summary import abstention_support, abstention_support_total
from afg.shared.csvio import read_rows

__all__ = [
    "PENDING",
    "abstention_support_frame",
    "descriptive_frame",
    "judge_sample_status",
    "principal_frame",
    "read_comparison",
    "run_state_frame",
    "secondary_frame",
]

SAMPLE_FILE = "muestra-juez.csv"
CHECK_FILE = "juez-humano.json"
LABEL_COLUMNS = ("correct", "evidence_supported")
ABSTENTION_CONDITIONS = ("C2", "C3")


def read_comparison(path: Path) -> dict[str, Any] | None:
    """The stored ``comparacion.json``, or ``None`` while it does not exist."""
    if not path.is_file():
        return None
    payload: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return payload


def _difference_cell(entry: Mapping[str, Any]) -> str:
    return format_interval(
        entry["difference"], (entry["lower"], entry["upper"]), digits=3, signed=True
    )


def _rate_cell(entry: Mapping[str, Any] | None) -> str:
    if not entry:
        return "-"
    return format_interval(entry["point"], (entry["lower"], entry["upper"]), digits=3)


def _share_cell(value: float | None) -> str:
    return "-" if value is None else format_es(value, 3)


def _pending_rows(columns: list[str], **keyed: list[str]) -> pd.DataFrame:
    """One ``pendiente`` row per combination of the keyed columns (a single key here)."""
    ((key, values),) = keyed.items()
    return pd.DataFrame([{**dict.fromkeys(columns, PENDING), key: v} for v in values])


def principal_frame(payload: Mapping[str, Any] | None) -> pd.DataFrame:
    """The principal comparison (ADR 0027, decisions 3 and 4): relaxed - strict, E1-E3 pooled."""
    columns = ["Condición", "Preguntas", "Δ corrección", "Δ sin respaldo", "Veredicto"]
    if payload is None:
        return _pending_rows(columns, Condición=["C2", "C3"])
    return pd.DataFrame(
        [
            {
                "Condición": condition,
                "Preguntas": str(entry["n_questions"]),
                "Δ corrección": _difference_cell(entry[CORRECT]),
                "Δ sin respaldo": _difference_cell(entry[UNSUPPORTED]),
                "Veredicto": entry["verdict"],
            }
            for condition, entry in payload["principal"]["conditions"].items()
        ]
    )


def descriptive_frame(payload: Mapping[str, Any] | None, role: str) -> pd.DataFrame:
    """Descriptive figures of one run (``role``) per stratum, E4 apart and E1-E3 pooled."""
    columns = [
        "Estrato",
        "Registros",
        "Corrección",
        "Abstención",
        "Con respaldo (todas)",
        "Con respaldo (respondidas)",
        "Sin respaldo",
        "Citas correctas",
        "Desactualizada (respondidas)",
        "Segundos por respuesta",
    ]
    if payload is None:
        return _pending_rows(columns, Estrato=list(ALL_STRATA))
    strata = payload["descriptive"][role]
    rows = []
    for stratum in ALL_STRATA:
        cell = strata[stratum]
        seconds = cell["answer_seconds"]
        rows.append(
            {
                "Estrato": stratum,
                "Registros": str(cell["records"]),
                "Corrección": _rate_cell(cell["correct"]),
                "Abstención": _share_cell(cell["abstention_rate"]),
                "Con respaldo (todas)": _rate_cell(cell["evidence_supported"]),
                "Con respaldo (respondidas)": _rate_cell(cell["evidence_supported_among_answered"]),
                "Sin respaldo": _rate_cell(cell[UNSUPPORTED]),
                "Citas correctas": _rate_cell(cell["citation_correct"]),
                "Desactualizada (respondidas)": _rate_cell(cell["outdated_among_answered"]),
                "Segundos por respuesta": "-" if seconds is None else format_es(seconds, 1),
            }
        )
    return pd.DataFrame(rows)


def secondary_frame(payload: Mapping[str, Any] | None) -> pd.DataFrame:
    """The secondary paired differences (ADR 0027, decision 5) per comparison and stratum."""
    columns = [
        "Comparación",
        "Estrato",
        "Preguntas",
        "Diferencia de corrección",
        "Diferencia sin respaldo",
    ]
    if payload is None:
        return pd.DataFrame(
            [
                {**dict.fromkeys(columns, PENDING), "Comparación": name, "Estrato": stratum}
                for name, _, _ in SECONDARY_PAIRS
                for stratum in ALL_STRATA
            ]
        )
    cells: dict[tuple[str, str], dict[str, Any]] = {}
    for entry in payload["secondary"]:
        cell = cells.setdefault((entry["comparison"], entry["stratum"]), {"n": entry["n_pairs"]})
        cell[entry["metric"]] = _difference_cell(entry)
    rows = []
    for name, _, _ in SECONDARY_PAIRS:
        for stratum in ALL_STRATA:
            found = cells.get((name, stratum))
            if found is None:
                continue
            rows.append(
                {
                    "Comparación": name,
                    "Estrato": stratum,
                    "Preguntas": str(found["n"]),
                    "Diferencia de corrección": found.get(CORRECT, "-"),
                    "Diferencia sin respaldo": found.get(UNSUPPORTED, "-"),
                }
            )
    return pd.DataFrame(rows, columns=columns)


def run_state_frame(
    runs: Mapping[str, tuple[str, str]], *, runs_root: Path, expected: Mapping[str, int]
) -> pd.DataFrame:
    """Per run: ``sin corrida``, ``parcial (n de N respuestas)`` or ``completa``.

    ``runs`` maps a label to ``(folder, condition)``; ``expected`` maps each question to the runs
    it needs (the completeness bar of :func:`afg.experiments.extractor_gap.answer_run_records`).
    """
    total = sum(expected.values())
    rows = []
    for label, (folder, condition) in runs.items():
        path = runs_root / folder
        if answer_run_records(path, condition, expected) is not None:
            state = "completa"
        else:
            done = sum(
                1
                for r in load_records(path / RECORDS_FILE, latest_only=True)
                if r["condition"] == condition and r.get("error") is None
            )
            state = f"parcial ({done} de {total} respuestas)" if done else "sin corrida"
        rows.append({"Corrida": label, "Carpeta": folder, "Estado": state})
    return pd.DataFrame(rows)


def abstention_support_frame(
    records: Iterable[Record],
) -> tuple[pd.DataFrame, tuple[int, int]]:
    """Abstentions of C2 and C3 per stratum, how many the judge marks supported, and the total.

    The total excludes E4 (where the abstention is the right behaviour) and is
    ``(abstentions, judged supported)``: 149 and 102 in the formal run.
    """
    cells = abstention_support(r for r in records if r["condition"] in ABSTENTION_CONDITIONS)
    frame = pd.DataFrame(
        [
            {
                "Condición": condition,
                "Estrato": stratum,
                "Abstenciones": cell.n_abstained,
                "Con respaldo": cell.n_supported,
            }
            for (condition, stratum), cell in sorted(cells.items())
        ],
        columns=["Condición", "Estrato", "Abstenciones", "Con respaldo"],
    )
    total = abstention_support_total(
        cells, conditions=ABSTENTION_CONDITIONS, exclude_strata=("E4",)
    )
    return frame, (total.n_abstained, total.n_supported)


def judge_sample_status(folder: Path) -> dict[str, Any]:
    """State of the human judge sample, with its rows and how many carry a label.

    The state is ``pendiente``, ``sin etiquetar``, ``en etiquetado`` or ``con acuerdo
    calculado``.
    """
    sheet = folder / SAMPLE_FILE
    if not sheet.is_file():
        return {"state": PENDING, "rows": 0, "labelled": 0}
    rows = read_rows(sheet)
    labelled = sum(1 for row in rows if any(row.get(c, "").strip() for c in LABEL_COLUMNS))
    if (folder / CHECK_FILE).is_file():
        state = "con acuerdo calculado"
    elif labelled == 0:
        state = "sin etiquetar"
    else:
        state = "en etiquetado"
    return {"state": state, "rows": len(rows), "labelled": labelled}
