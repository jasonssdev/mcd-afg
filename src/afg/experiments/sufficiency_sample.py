"""Human sample of the judge over the answers the relaxed check unlocked (ADR 0027, decision 6).

The pool is the relaxed answers whose paired strict run (same question, condition and run index)
abstained: the answers that exist only because the sufficiency check was relaxed, and on which the
judge's ``evidence_supported`` matters most. The sample takes ``fraction`` of those answers,
stratified by stratum, with all of E4 when it fits in that size. As in the judge check of the
formal run (:mod:`afg.evaluation.judge_human_check`), each question and condition counts once: one
eligible run is drawn per pair, and the blind sheet and the key are built by the same code, so
the person labels without seeing the condition, the run or the judge verdict. Nothing here calls
a model.
"""

from __future__ import annotations

import math
import random
from collections.abc import Iterable, Mapping

from afg.evaluation.judge_human_check import (
    ContextFor,
    HumanSample,
    Record,
    build_sample_rows,
)

__all__ = ["select_relaxed_sample"]

E4 = "E4"


def _stratum(record: Record) -> str:
    return str(record["stratum"]).split("_", 1)[0]


def _key(record: Record) -> tuple[str, str, int]:
    return str(record["condition"]), str(record["question_id"]), int(record["run"])


def _abstained(record: Record) -> bool:
    return bool((record.get("answer") or {}).get("abstained"))


def _is_judged(record: Record) -> bool:
    return (
        record.get("error") is None
        and record.get("judge_failure") is None
        and bool(record.get("verdict"))
    )


def _allocate(budget: int, weights: Mapping[str, int], caps: Mapping[str, int]) -> dict[str, int]:
    """Split ``budget`` in proportion to ``weights`` (largest remainder), never above ``caps``."""
    given = dict.fromkeys(weights, 0)
    remaining = budget
    while remaining > 0:
        active = [k for k in sorted(weights) if given[k] < caps[k] and weights[k] > 0]
        if not active:
            break
        total = sum(weights[k] for k in active)
        quotas = {k: remaining * weights[k] / total for k in active}
        floors = {k: min(int(quotas[k]), caps[k] - given[k]) for k in active}
        if sum(floors.values()) == 0:
            best = max(active, key=lambda k: quotas[k])
            floors[best] = 1
        for k, n in floors.items():
            given[k] += n
        remaining -= sum(floors.values())
    return given


def select_relaxed_sample(
    relaxed: Iterable[Record],
    strict: Iterable[Record],
    *,
    fraction: float,
    seed: int,
    reference_answers: Mapping[str, str] | None = None,
    context_for: ContextFor | None = None,
    superseded_answers: Mapping[str, str] | None = None,
    question_texts: Mapping[str, str] | None = None,
) -> HumanSample:
    """The seeded sample of relaxed answers whose strict pair abstained, by stratum.

    ``relaxed`` and ``strict`` hold the latest records of the relaxed and strict runs (C2 and C3
    together). The size is ``ceil(fraction * eligible answers)`` questions-and-conditions; E4
    enters whole when it fits in that size and the rest is split over the other strata in
    proportion to their eligible answers (largest remainder). Otherwise every stratum, E4
    included, is split in proportion.

    Raises:
        ValueError: ``fraction`` outside (0, 1], a relaxed record without its strict pair (the
            strict run is incomplete), or no eligible answer.
    """
    if not 0.0 < fraction <= 1.0:
        raise ValueError("fraction must be in (0, 1].")
    strict_by_key = {_key(r): r for r in strict}
    relaxed_records = list(relaxed)
    unpaired = sum(1 for r in relaxed_records if _key(r) not in strict_by_key)
    if unpaired:
        raise ValueError(
            f"{unpaired} relaxed record(s) have no strict pair: the strict run is incomplete."
        )
    eligible = sorted(
        (
            r
            for r in relaxed_records
            if _is_judged(r) and not _abstained(r) and _abstained(strict_by_key[_key(r)])
        ),
        key=_key,
    )
    if not eligible:
        raise ValueError(
            "There are no eligible answers: no relaxed answer follows a strict abstention."
        )

    runs_of: dict[str, dict[tuple[str, str], list[Record]]] = {}
    answers_per_stratum: dict[str, int] = {}
    for record in eligible:
        stratum = _stratum(record)
        pair = (str(record["condition"]), str(record["question_id"]))
        runs_of.setdefault(stratum, {}).setdefault(pair, []).append(record)
        answers_per_stratum[stratum] = answers_per_stratum.get(stratum, 0) + 1
    pairs_per_stratum = {s: len(pairs) for s, pairs in runs_of.items()}

    total = min(math.ceil(fraction * len(eligible)), sum(pairs_per_stratum.values()))
    take: dict[str, int] = {}
    if E4 in pairs_per_stratum and pairs_per_stratum[E4] <= total:
        take[E4] = pairs_per_stratum[E4]
        others = {s: n for s, n in answers_per_stratum.items() if s != E4}
        take.update(
            _allocate(
                total - take[E4],
                others,
                {s: pairs_per_stratum[s] for s in others},
            )
        )
    else:
        take.update(_allocate(total, answers_per_stratum, pairs_per_stratum))

    rng = random.Random(seed)
    chosen: list[Record] = []
    for stratum in sorted(runs_of):
        pairs = sorted(runs_of[stratum])
        for pair in rng.sample(pairs, take.get(stratum, 0)):
            chosen.append(rng.choice(runs_of[stratum][pair]))
    rng.shuffle(chosen)

    per_cell: dict[tuple[str, str], tuple[int, int]] = {}
    pairs_per_cell: dict[tuple[str, str], int] = {}
    for stratum, by_pair in runs_of.items():
        for condition in sorted({c for c, _ in by_pair}):
            cell = (condition, stratum)
            members = [(p, rs) for p, rs in by_pair.items() if p[0] == condition]
            picked = sum(1 for r in chosen if (str(r["condition"]), _stratum(r)) == cell)
            per_cell[cell] = (sum(len(rs) for _, rs in members), picked)
            pairs_per_cell[cell] = len(members)

    sheet_rows, key_rows = build_sample_rows(
        chosen,
        reference_answers=reference_answers,
        context_for=context_for,
        superseded_answers=superseded_answers,
        question_texts=question_texts,
    )
    return HumanSample(
        sheet_rows=sheet_rows,
        key_rows=key_rows,
        per_cell=per_cell,
        pairs_per_cell=pairs_per_cell,
    )
