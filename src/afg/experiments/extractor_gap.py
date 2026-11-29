"""Extractor gap (#340): how much recall would C2 need to match C1? Descriptive, NOT pre-registered.

The method was fixed AFTER the formal results of Experiment B were known, so nothing here is a
test of a hypothesis. It reads stored answer records and stored extraction reports only; no model
runs and nothing is written (ADR 0005: aggregates and identifiers only).

Two anchors on a line of accuracy against extraction recall:

* C2 as run: recall ``r2`` of its extraction (at tau 0.70), accuracy ``acc_C2``.
* C3: the adjudicated decisions of the reference, i.e. perfect extraction (recall 1), ``acc_C3``.

Linear interpolation between them gives the recall ``r*`` at which the accuracy reaches ``acc_C1``::

    r* = r2 + (acc_C1 - acc_C2) / (acc_C3 - acc_C2) * (1 - r2)

* ``acc_C2 >= acc_C1``: already reached, ``r*`` is not needed.
* ``acc_C3 <= acc_C1``: unattainable even with a perfect extraction.

Accuracy is, per question, the mean of ``correct`` over its runs; the stratum average is taken over
questions (D16). The uncertainty is a paired percentile bootstrap over questions (the same
resampled questions for C1, C2 and C3), recomputing ``r*`` at every resample. The recall ``r2`` is
treated as FIXED. The interval summarises the resamples where ``r*`` is defined; the share of the
resamples where it is unattainable (or already reached) is reported next to it.

Declared limit: C3 also has perfect precision and the links of the reference, so ``r*`` is
optimistic: a lower bound of what an extractor needs.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import numpy as np

from afg.experiments.analysis import EXTRACTORS, Record, question_scores
from afg.experiments.runner import RECORDS_FILE, load_records

__all__ = [
    "ALREADY_REACHED",
    "ATTAINABLE",
    "POOLED",
    "UNATTAINABLE",
    "GapEstimate",
    "GapSettings",
    "RequiredRecall",
    "answer_comparison_rows",
    "answer_run_records",
    "candidate_recalls",
    "estimate_gap",
    "expected_runs",
    "model_placement",
    "per_series_gap",
    "predicted_accuracy",
    "question_means",
    "recall_by_series",
    "required_recall",
    "settings_from_config",
]

ATTAINABLE = "alcanzable"
UNATTAINABLE = "inalcanzable incluso con extracción perfecta"
ALREADY_REACHED = "ya alcanzado"

BELOW = "por debajo"
WITHIN = "dentro"
ABOVE = "por encima"
NO_THRESHOLD = "sin umbral alcanzable"

E3 = ("E3",)
POOLED = ("E1", "E2", "E3")

Interval = tuple[float, float]


@dataclass(frozen=True, slots=True)
class GapSettings:
    """Resamples, seed and level of the bootstrap."""

    resamples: int
    seed: int
    confidence_level: float


def settings_from_config() -> GapSettings:
    """The evaluation settings of ``config/experiments.toml`` (resamples, level, seed 42)."""
    from afg.evaluation.scoring import interval_settings_from_config

    base = interval_settings_from_config()
    return GapSettings(base.n_resamples, base.seed, base.confidence_level)


@dataclass(frozen=True, slots=True)
class RequiredRecall:
    """``r*`` and why it is, or is not, defined."""

    state: str
    value: float | None


@dataclass(frozen=True, slots=True)
class GapEstimate:
    """Accuracies, ``r*`` and its bootstrap summary for one stratum selection."""

    strata: tuple[str, ...]
    n_questions: int
    recall_c2: float
    acc_c1: float
    acc_c2: float
    acc_c3: float
    point: RequiredRecall
    interval: Interval | None
    share_defined: float
    share_unattainable: float
    share_reached: float
    resamples: int
    seed: int
    confidence_level: float


def required_recall(
    acc_c1: float, acc_c2: float, acc_c3: float, recall_c2: float
) -> RequiredRecall:
    """``r*`` by linear interpolation between ``(recall_c2, acc_c2)`` and ``(1, acc_c3)``."""
    if acc_c2 >= acc_c1:
        return RequiredRecall(ALREADY_REACHED, None)
    if acc_c3 <= acc_c1:
        return RequiredRecall(UNATTAINABLE, None)
    share = (acc_c1 - acc_c2) / (acc_c3 - acc_c2)
    return RequiredRecall(ATTAINABLE, recall_c2 + share * (1.0 - recall_c2))


def predicted_accuracy(recall: float, *, acc_c2: float, acc_c3: float, recall_c2: float) -> float:
    """Accuracy the same line predicts for an extraction with ``recall``."""
    return acc_c2 + (recall - recall_c2) / (1.0 - recall_c2) * (acc_c3 - acc_c2)


def _label(record: Record) -> str:
    return str(record["stratum"]).split("_", 1)[0]


def question_means(
    records: Sequence[Record], condition: str, strata: Sequence[str]
) -> dict[str, float]:
    """Per question, the mean of ``correct`` over its runs, for one condition and the strata."""
    kept = [r for r in records if r["condition"] == condition and _label(r) in strata]
    return {q: mean for q, (mean, _) in question_scores(kept, EXTRACTORS["correct"]).items()}


def _series_of(records: Sequence[Record]) -> dict[str, str]:
    return {str(r["question_id"]): str(r["series_id"]) for r in records}


def _paired(
    c1: Mapping[str, float], c2: Mapping[str, float], c3: Mapping[str, float]
) -> tuple[list[str], np.ndarray]:
    common = sorted(set(c1) & set(c2) & set(c3))
    if not common:
        raise ValueError("There is no question scored in C1, C2 and C3 at once.")
    return common, np.array([[c1[q], c2[q], c3[q]] for q in common], dtype=float)


def _required_vector(
    means: np.ndarray, recall_c2: float
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """``r*`` per row of ``means`` plus the masks of already reached and unattainable rows."""
    a1, a2, a3 = means[:, 0], means[:, 1], means[:, 2]
    reached = a2 >= a1
    unattainable = ~reached & (a3 <= a1)
    defined = ~reached & ~unattainable
    values = np.full(len(means), np.nan)
    values[defined] = recall_c2 + (a1[defined] - a2[defined]) / (a3[defined] - a2[defined]) * (
        1.0 - recall_c2
    )
    return values, reached, unattainable


def estimate_gap(
    records_c1: Sequence[Record],
    records_c2: Sequence[Record],
    records_c3: Sequence[Record],
    *,
    strata: Sequence[str],
    recall_c2: float,
    settings: GapSettings,
) -> GapEstimate:
    """``r*`` over the questions of ``strata`` with its paired bootstrap (``recall_c2`` fixed)."""
    questions, scores = _paired(
        question_means(records_c1, "C1", strata),
        question_means(records_c2, "C2", strata),
        question_means(records_c3, "C3", strata),
    )
    means = scores.mean(axis=0)
    point = required_recall(float(means[0]), float(means[1]), float(means[2]), recall_c2)
    rng = np.random.default_rng(settings.seed)
    index = rng.integers(0, len(questions), size=(settings.resamples, len(questions)))
    resampled = scores[index].mean(axis=1)
    values, reached, unattainable = _required_vector(resampled, recall_c2)
    defined = values[~np.isnan(values)]
    interval: Interval | None = None
    if defined.size:
        tail = (1.0 - settings.confidence_level) / 2.0 * 100.0
        low, high = np.percentile(defined, [tail, 100.0 - tail])
        interval = (float(low), float(high))
    total = float(settings.resamples)
    return GapEstimate(
        strata=tuple(strata),
        n_questions=len(questions),
        recall_c2=recall_c2,
        acc_c1=float(means[0]),
        acc_c2=float(means[1]),
        acc_c3=float(means[2]),
        point=point,
        interval=interval,
        share_defined=defined.size / total,
        share_unattainable=float(unattainable.sum()) / total,
        share_reached=float(reached.sum()) / total,
        resamples=settings.resamples,
        seed=settings.seed,
        confidence_level=settings.confidence_level,
    )


def per_series_gap(
    records_c1: Sequence[Record],
    records_c2: Sequence[Record],
    records_c3: Sequence[Record],
    *,
    strata: Sequence[str],
    recall_by_series: Mapping[str, float],
) -> list[dict[str, Any]]:
    """Descriptive ``r*`` per series (point only), with the recall of that series as ``r2``.

    Series without a stored recall are left out. A series where ``r*`` is undefined stays in the
    table with its state and ``required_recall`` ``None``.
    """
    c1 = question_means(records_c1, "C1", strata)
    c2 = question_means(records_c2, "C2", strata)
    c3 = question_means(records_c3, "C3", strata)
    common = sorted(set(c1) & set(c2) & set(c3))
    series_of = _series_of([*records_c1, *records_c2, *records_c3])
    rows: list[dict[str, Any]] = []
    for series in sorted({series_of[q] for q in common} & set(recall_by_series)):
        members = [q for q in common if series_of[q] == series]
        acc1, acc2, acc3 = (float(np.mean([c[q] for q in members])) for c in (c1, c2, c3))
        result = required_recall(acc1, acc2, acc3, recall_by_series[series])
        rows.append(
            {
                "series": series,
                "n_questions": len(members),
                "recall_c2": recall_by_series[series],
                "acc_c1": acc1,
                "acc_c2": acc2,
                "acc_c3": acc3,
                "state": result.state,
                "required_recall": result.value,
            }
        )
    return rows


def model_placement(recalls: Mapping[str, float], gap: GapEstimate) -> list[dict[str, Any]]:
    """Where each recall falls against the interval of ``r*`` (below, within, above)."""
    rows: list[dict[str, Any]] = []
    for model, recall in recalls.items():
        if gap.interval is None or gap.point.value is None:
            position = NO_THRESHOLD if gap.point.state == UNATTAINABLE else gap.point.state
        elif recall < gap.interval[0]:
            position = BELOW
        elif recall > gap.interval[1]:
            position = ABOVE
        else:
            position = WITHIN
        rows.append({"model": model, "recall": recall, "position": position})
    return rows


def recall_by_series(informe: Mapping[str, Any], tau: float) -> tuple[float, dict[str, float]]:
    """Pooled and per-series recall at ``tau`` from a stored Experiment A ``informe.json``."""
    for entry in informe["curve"]:
        if abs(float(entry["tau"]) - tau) < 1e-9:
            meetings = entry["origin_meetings"]
            return float(meetings["pooled"]["recall"]), {
                series: float(item["recall"]) for series, item in meetings["by_series"].items()
            }
    raise ValueError(f"The report has no curve entry for tau {tau}.")


def answer_run_records(
    folder: Path, condition: str, expected: Mapping[str, int]
) -> list[Record] | None:
    """Error-free records of ``condition`` when the run covers ``expected``, else ``None``.

    ``expected`` maps each question to the number of runs it must have. A missing folder, a
    missing question, or fewer error-free runs than expected counts as an unfinished run.
    """
    records: list[Record] = [
        r
        for r in load_records(folder / RECORDS_FILE, latest_only=True)
        if r["condition"] == condition and r.get("error") is None
    ]
    runs: dict[str, int] = {}
    for record in records:
        runs[str(record["question_id"])] = runs.get(str(record["question_id"]), 0) + 1
    if not records or any(runs.get(q, 0) < n for q, n in expected.items()):
        return None
    return records


def candidate_recalls(comparison: Mapping[str, Any], tau: float) -> dict[str, float]:
    """Pooled recall at ``tau`` of each paid model and of the 0.7.3 baseline, from the comparison.

    Reads the stored ``comparacion.json`` of the hosted extension; a model whose comparison is not
    ``ok`` is left out.
    """
    key = f"{tau:.2f}"
    recalls: dict[str, float] = {}
    for candidate in comparison.get("candidates", []):
        block = candidate.get("vs_formal") or {}
        if candidate.get("status") == "ok" and block.get("status") == "ok":
            recalls[str(candidate["label"])] = float(block["taus"][key]["candidate"]["recall"])
    baseline = comparison.get("version_effect")
    if baseline and baseline.get("status") == "ok":
        recalls[str(baseline["label"])] = float(baseline["taus"][key]["candidate"]["recall"])
    return recalls


def expected_runs(
    records: Sequence[Record], condition: str, strata: Sequence[str]
) -> dict[str, int]:
    """Per question of ``strata``, the runs of ``condition`` in ``records`` (completeness bar)."""
    counts: dict[str, int] = {}
    for record in records:
        if record["condition"] == condition and _label(record) in strata:
            counts[str(record["question_id"])] = counts.get(str(record["question_id"]), 0) + 1
    return counts


def answer_comparison_rows(
    recalls: Mapping[str, float],
    gap: GapEstimate,
    runs: Mapping[str, Sequence[Record] | None],
    *,
    reference_accuracy: float,
    strata: Sequence[str],
) -> list[dict[str, Any]]:
    """Predicted against observed C2 accuracy per extractor, and observed against C1.

    ``predicted`` follows the line of ``gap``; ``observed`` is the C2 accuracy of the stored run
    (``None`` while the run is unfinished). ``reference_accuracy`` is the C1 of the SAME
    infrastructure as the runs (ADR 0026, amendment 4); ``versus_reference`` is observed minus it.
    """
    rows: list[dict[str, Any]] = []
    for model, recall in recalls.items():
        predicted = predicted_accuracy(
            recall, acc_c2=gap.acc_c2, acc_c3=gap.acc_c3, recall_c2=gap.recall_c2
        )
        run = runs.get(model)
        observed: float | None = None
        if run is not None:
            means = question_means(run, "C2", strata)
            observed = float(np.mean(list(means.values()))) if means else None
        rows.append(
            {
                "model": model,
                "recall": recall,
                "predicted": predicted,
                "observed": observed,
                "difference": None if observed is None else observed - predicted,
                "versus_reference": None if observed is None else observed - reference_accuracy,
            }
        )
    return rows
