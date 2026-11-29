"""Sensitivity of Experiment B to the sufficiency check (ADR 0027, decisions 3 to 5).

Compares C2 and C3 with the check relaxed (``sufficiency_check: false``) against the check active
over the same extraction and the same infrastructure, reading only the stored records of the runs.

* **Principal** (decisions 3 and 4): "relaxed - strict", per condition, over E1 to E3 pooled (E4
  is reported apart). Each question's score is the mean over its runs, the paired difference is
  bootstrapped over questions (the D16 machinery of :mod:`afg.experiments.analysis`) at the level
  ``1 - 0.05 / 2`` (Bonferroni over the two conditions). Two differences are measured, the
  correctness and the unsupported answer rate, and :func:`sufficiency_verdict` reads them with the
  four-way rule fixed before any relaxed answer existed.
* **Descriptive** (decision 5): per run, stratum and the E1-E3 pool, at the nominal 95 %: the same
  secondary metrics as the hosted comparison, plus paired differences against C1, against the
  formal strict counterpart (infrastructure effect) and C3 relaxed against C2 relaxed.

Pairing refuses inputs that cannot be compared (a manifest whose ``sufficiency_check`` contradicts
the role of the run, different question sets, runs of different environments). Nothing here calls
a model, and the payload carries figures only (ADR 0005).
"""

from __future__ import annotations

import csv
import json
from collections.abc import Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any

from afg.evaluation.scoring import DevelopmentResultError, IntervalSettings
from afg.experiments.analysis import (
    EXTRACTORS,
    Record,
    bootstrap_mean_interval,
    question_scores,
    unsupported_answer_rate,
)

__all__ = [
    "EMPEORA",
    "MEJORA",
    "PRINCIPAL_LEVEL",
    "SIN_DIFERENCIA",
    "SUSTITUYE",
    "SensitivityPairingError",
    "SensitivityRun",
    "SensitivitySpec",
    "build_sensitivity",
    "sensitivity_rows",
    "sufficiency_verdict",
    "unsupported_answer_rate",
    "write_sensitivity",
]

FAMILY_ALPHA = 0.05
N_CONDITIONS = 2
PRINCIPAL_LEVEL = 1 - FAMILY_ALPHA / N_CONDITIONS
"""97.5 %: the 95 % of D16 with Bonferroni over C2 and C3 (ADR 0027, decision 3)."""
DESCRIPTIVE_LEVEL = 0.95

MEJORA = "mejora"
SUSTITUYE = "cambia abstenciones por respuestas sin respaldo"
EMPEORA = "empeora"
SIN_DIFERENCIA = "sin diferencia demostrada"

POOL = "E1-E3"
POOLED_STRATA = ("E1", "E2", "E3")
ALL_STRATA = (*POOLED_STRATA, "E4", POOL)
CORRECT, UNSUPPORTED = "correct", "unsupported_answer_rate"
PAIRED_METRICS = (CORRECT, UNSUPPORTED)

ROLE_CONDITION = {
    "c2_relaxed": "C2",
    "c2_strict": "C2",
    "c3_relaxed": "C3",
    "c3_strict": "C3",
    "c1": "C1",
    "c2_formal": "C2",
    "c3_formal": "C3",
}
ROLE_SUFFICIENCY = {
    "c2_relaxed": False,
    "c3_relaxed": False,
    "c2_strict": True,
    "c3_strict": True,
    "c2_formal": True,
    "c3_formal": True,
}
"""Value of ``sufficiency_check`` each role requires; C1 has no such step. An absent key reads as
``True``, the value of the formal setup (the runner's own default)."""
SAME_ENVIRONMENT = ("c1", "c2_relaxed", "c2_strict", "c3_relaxed", "c3_strict")
"""Roles that must share environment and Ollama version; the formal runs differ on purpose."""
SECONDARY_PAIRS: tuple[tuple[str, str, str], ...] = (
    ("C2 relajado - C1", "c2_relaxed", "c1"),
    ("C3 relajado - C1", "c3_relaxed", "c1"),
    ("C2 estricto - C2 formal", "c2_strict", "c2_formal"),
    ("C3 estricto - C3 formal", "c3_strict", "c3_formal"),
    ("C3 relajado - C2 relajado", "c3_relaxed", "c2_relaxed"),
)
CSV_COLUMNS = (
    "kind",
    "comparison",
    "stratum",
    "metric",
    "n",
    "estimate",
    "lower",
    "upper",
    "level",
    "verdict",
)


class SensitivityPairingError(ValueError):
    """The runs given cannot be paired as the ADR 0027 comparison requires."""


@dataclass(frozen=True, slots=True)
class SensitivityRun:
    """One run folder: its name, latest records and manifest (``None`` when it has none)."""

    name: str
    records: Sequence[Record]
    manifest: Mapping[str, Any] | None


@dataclass(frozen=True, slots=True)
class SensitivitySpec:
    """Resamples and seed of the bootstrap; the confidence level is set per comparison."""

    interval: IntervalSettings


ZERO_TOLERANCE = 1e-12
"""Bounds within this distance of zero are zero. Per-question scores are means over three runs, so
a bound that is exactly zero can come out of the float sums as ``7.5e-19``; the four-way rule is
about the sign of the bound, not about that noise. Any real difference is at least
``1 / (3 * n_questions)``, many orders of magnitude above it."""


def _positive(bound: float) -> bool:
    return bound > ZERO_TOLERANCE


def _negative(bound: float) -> bool:
    return bound < -ZERO_TOLERANCE


def sufficiency_verdict(
    correct_lower: float, correct_upper: float, unsupported_lower: float
) -> str:
    """The four-way rule of ADR 0027, decision 4, over the intervals of the two differences."""
    if _positive(correct_lower):
        return SUSTITUYE if _positive(unsupported_lower) else MEJORA
    if _negative(correct_upper):
        return EMPEORA
    return SIN_DIFERENCIA


# --- helpers ------------------------------------------------------------------------------------


def _label(record: Record) -> str:
    return str(record["stratum"]).split("_", 1)[0]


def _in(stratum: str, record: Record) -> bool:
    return _label(record) in POOLED_STRATA if stratum == POOL else _label(record) == stratum


def _latest(records: Sequence[Record], condition: str) -> list[Record]:
    latest: dict[tuple[str, int], Record] = {}
    for record in records:
        if str(record["condition"]) == condition:
            latest[(str(record["question_id"]), int(record["run"]))] = record
    return list(latest.values())


def _validate(runs: Mapping[str, SensitivityRun]) -> None:
    missing = [role for role in ROLE_CONDITION if role not in runs]
    if missing:
        raise SensitivityPairingError(f"Faltan corridas: {', '.join(missing)}.")
    for role, run in runs.items():
        if run.manifest is None:
            raise SensitivityPairingError(f"{role} ({run.name}): la corrida no tiene manifiesto.")
        expected = ROLE_SUFFICIENCY.get(role)
        found = run.manifest.get("sufficiency_check", True)
        if expected is not None and found is not expected:
            raise SensitivityPairingError(
                f"{role} ({run.name}): el manifiesto dice sufficiency_check={found} pero el rol "
                f"exige {expected}."
            )
        if expected is False and "sufficiency_check" not in run.manifest:
            raise SensitivityPairingError(
                f"{role} ({run.name}): el manifiesto no registra sufficiency_check."
            )
        if not _latest(run.records, ROLE_CONDITION[role]):
            raise SensitivityPairingError(
                f"{role} ({run.name}): no tiene registros de {ROLE_CONDITION[role]}."
            )
        if any(r.get("partition") != "evaluation" for r in run.records):
            raise DevelopmentResultError(
                f"{role} ({run.name}): hay registros fuera de la partición de evaluación "
                "(ADR 0005)."
            )
    environments = {
        role: (manifest.get("environment", "formal"), manifest.get("ollama_version"))
        for role in SAME_ENVIRONMENT
        if (manifest := runs[role].manifest) is not None
    }
    if len(set(environments.values())) > 1:
        detail = ", ".join(f"{r}={e[0]}/{e[1]}" for r, e in environments.items())
        raise SensitivityPairingError(
            f"Las corridas mezclan entorno o versión de Ollama ({detail})."
        )
    reference = {str(r["question_id"]) for r in runs["c1"].records if str(r["condition"]) == "C1"}
    for role, run in runs.items():
        found = {
            str(r["question_id"])
            for r in run.records
            if str(r["condition"]) == ROLE_CONDITION[role]
        }
        if found != reference:
            raise SensitivityPairingError(
                f"{role} ({run.name}): el conjunto de preguntas difiere del de c1 "
                f"({len(found)} frente a {len(reference)} preguntas)."
            )


def _scores(records: Sequence[Record], stratum: str, metric: str) -> dict[str, tuple[float, int]]:
    extract = EXTRACTORS[CORRECT] if metric == CORRECT else unsupported_answer_rate
    return question_scores([r for r in records if _in(stratum, r)], extract)


def _difference(
    a: Sequence[Record],
    b: Sequence[Record],
    stratum: str,
    metric: str,
    settings: IntervalSettings,
) -> dict[str, Any] | None:
    """``a - b`` paired by question, or ``None`` when no question is scored in both."""
    scores_a, scores_b = _scores(a, stratum, metric), _scores(b, stratum, metric)
    common = sorted(set(scores_a) & set(scores_b))
    if not common:
        return None
    ci = bootstrap_mean_interval([scores_a[q][0] - scores_b[q][0] for q in common], settings)
    return {
        "stratum": stratum,
        "metric": metric,
        "n_pairs": len(common),
        "difference": ci.point_estimate,
        "lower": ci.lower,
        "upper": ci.upper,
        "level": settings.confidence_level,
    }


def _rate(
    records: Sequence[Record], stratum: str, extract: Any, settings: IntervalSettings
) -> dict[str, Any] | None:
    scores = question_scores([r for r in records if _in(stratum, r)], extract)
    if not scores:
        return None
    ci = bootstrap_mean_interval([s for s, _ in scores.values()], settings)
    return {
        "point": ci.point_estimate,
        "lower": ci.lower,
        "upper": ci.upper,
        "n_questions": len(scores),
    }


def _among_answered_supported(record: Record) -> float | None:
    if bool((record.get("answer") or {}).get("abstained")):
        return None
    return EXTRACTORS["evidence_supported"](record)


def _describe(records: Sequence[Record], settings: IntervalSettings) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for stratum in ALL_STRATA:
        kept = [r for r in records if r.get("error") is None and _in(stratum, r)]
        abstained = [bool((r.get("answer") or {}).get("abstained")) for r in kept]
        seconds = [float(r["answer_seconds"]) for r in kept if r.get("answer_seconds") is not None]
        out[stratum] = {
            "records": len(kept),
            "correct": _rate(records, stratum, EXTRACTORS[CORRECT], settings),
            "abstention_rate": sum(abstained) / len(abstained) if abstained else None,
            "evidence_supported": _rate(
                records, stratum, EXTRACTORS["evidence_supported"], settings
            ),
            "evidence_supported_among_answered": _rate(
                records, stratum, _among_answered_supported, settings
            ),
            "citation_correct": _rate(records, stratum, EXTRACTORS["citation_correct"], settings),
            "outdated_among_answered": _rate(
                records, stratum, EXTRACTORS["outdated_among_answered"], settings
            ),
            "unsupported_answer_rate": _rate(records, stratum, unsupported_answer_rate, settings),
            "answer_seconds": sum(seconds) / len(seconds) if seconds else None,
        }
    return out


# --- comparison ---------------------------------------------------------------------------------


def build_sensitivity(runs: Mapping[str, SensitivityRun], spec: SensitivitySpec) -> dict[str, Any]:
    """The comparison payload (JSON-ready) from the stored runs, keyed by role.

    Roles: ``c2_relaxed``, ``c2_strict``, ``c3_relaxed``, ``c3_strict``, ``c1``, ``c2_formal`` and
    ``c3_formal``.

    Raises:
        SensitivityPairingError: the runs cannot be paired (see the module docstring).
        DevelopmentResultError: a run holds development-series records.
    """
    _validate(runs)
    records = {role: _latest(run.records, ROLE_CONDITION[role]) for role, run in runs.items()}
    principal_settings = replace(spec.interval, confidence_level=PRINCIPAL_LEVEL)
    nominal = replace(spec.interval, confidence_level=DESCRIPTIVE_LEVEL)

    conditions: dict[str, Any] = {}
    for condition in ("C2", "C3"):
        key = condition.lower()
        found: dict[str, dict[str, Any]] = {}
        for metric in PAIRED_METRICS:
            difference = _difference(
                records[f"{key}_relaxed"],
                records[f"{key}_strict"],
                POOL,
                metric,
                principal_settings,
            )
            if difference is None:
                raise SensitivityPairingError(
                    f"{condition}: ninguna pregunta de E1-E3 tiene {metric} en las dos corridas."
                )
            found[metric] = difference
        conditions[condition] = {
            "n_questions": found[CORRECT]["n_pairs"],
            CORRECT: found[CORRECT],
            UNSUPPORTED: found[UNSUPPORTED],
            "verdict": sufficiency_verdict(
                found[CORRECT]["lower"], found[CORRECT]["upper"], found[UNSUPPORTED]["lower"]
            ),
        }

    secondary = []
    for name, role_a, role_b in SECONDARY_PAIRS:
        for stratum in ALL_STRATA:
            for metric in PAIRED_METRICS:
                difference = _difference(records[role_a], records[role_b], stratum, metric, nominal)
                if difference is not None:
                    secondary.append({"comparison": name, **difference})

    return {
        "adr": "0027",
        "post_hoc": True,
        "bootstrap": {
            "n_resamples": spec.interval.n_resamples,
            "seed": spec.interval.seed,
        },
        "runs": {role: run.name for role, run in runs.items()},
        "principal": {
            "level": PRINCIPAL_LEVEL,
            "strata": list(POOLED_STRATA),
            "conditions": conditions,
        },
        "descriptive": {role: _describe(records[role], nominal) for role in ROLE_CONDITION},
        "descriptive_level": DESCRIPTIVE_LEVEL,
        "secondary": secondary,
    }


def sensitivity_rows(payload: Mapping[str, Any]) -> list[dict[str, Any]]:
    """Flat rows: the principal differences, the secondary ones and the descriptive rates."""
    rows: list[dict[str, Any]] = []
    principal = payload["principal"]
    for condition, entry in principal["conditions"].items():
        for metric in PAIRED_METRICS:
            d = entry[metric]
            rows.append(
                {
                    "kind": "principal",
                    "comparison": f"{condition} relajado - {condition} estricto",
                    "stratum": POOL,
                    "metric": metric,
                    "n": d["n_pairs"],
                    "estimate": d["difference"],
                    "lower": d["lower"],
                    "upper": d["upper"],
                    "level": d["level"],
                    "verdict": entry["verdict"],
                }
            )
    for d in payload["secondary"]:
        rows.append(
            {
                "kind": "secondary",
                "comparison": d["comparison"],
                "stratum": d["stratum"],
                "metric": d["metric"],
                "n": d["n_pairs"],
                "estimate": d["difference"],
                "lower": d["lower"],
                "upper": d["upper"],
                "level": d["level"],
            }
        )
    for role, strata in payload["descriptive"].items():
        for stratum, cell in strata.items():
            for metric, value in cell.items():
                if metric == "records":
                    continue
                row: dict[str, Any] = {
                    "kind": "descriptive",
                    "comparison": role,
                    "stratum": stratum,
                    "metric": metric,
                    "level": payload["descriptive_level"],
                }
                if isinstance(value, dict):
                    row.update(
                        n=value["n_questions"],
                        estimate=value["point"],
                        lower=value["lower"],
                        upper=value["upper"],
                    )
                elif value is not None:
                    row.update(n=cell["records"], estimate=value)
                else:
                    continue
                rows.append(row)
    return rows


def write_sensitivity(payload: Mapping[str, Any], out_dir: Path) -> tuple[Path, Path]:
    """Write ``comparacion.json`` and ``comparacion.csv`` into ``out_dir`` (deterministic)."""
    out_dir.mkdir(parents=True, exist_ok=True)
    json_path = out_dir / "comparacion.json"
    csv_path = out_dir / "comparacion.csv"
    json_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=CSV_COLUMNS, restval="")
        writer.writeheader()
        writer.writerows(sensitivity_rows(payload))
    return json_path, csv_path
