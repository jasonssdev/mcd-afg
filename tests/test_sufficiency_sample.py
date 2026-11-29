"""Tests for the human judge sample of ADR 0027, decision 6 (synthetic records only)."""

from __future__ import annotations

from typing import Any

import pytest

from afg.experiments.sufficiency_sample import select_relaxed_sample

STRATA = {"E1": "E1_decision", "E2": "E2_conflict", "E3": "E3_evolution", "E4": "E4_absent"}


def _record(
    qid: str, condition: str, run: int, stratum: str, *, abstained: bool, judged: bool = True
) -> dict[str, Any]:
    return {
        "question_id": qid,
        "condition": condition,
        "run": run,
        "stratum": STRATA[stratum],
        "error": None,
        "judge_failure": None,
        "answer": {"abstained": abstained, "text": f"a-{qid}-{run}"},
        "verdict": {"correct": True, "evidence_supported": True} if judged else None,
        "trace": {"question": f"text {qid}"},
    }


def _runs(
    n_per_stratum: dict[str, int], *, strict_abstains: bool = True, runs: int = 3
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    relaxed: list[dict[str, Any]] = []
    strict: list[dict[str, Any]] = []
    for stratum, n in n_per_stratum.items():
        for q in range(n):
            for run in range(runs):
                qid = f"S.{stratum}{q:02d}"
                relaxed.append(_record(qid, "C2", run, stratum, abstained=False))
                strict.append(_record(qid, "C2", run, stratum, abstained=strict_abstains))
    return relaxed, strict


def _sample(relaxed: list[dict[str, Any]], strict: list[dict[str, Any]], **kw: Any) -> Any:
    return select_relaxed_sample(relaxed, strict, fraction=0.2, seed=42, **kw)


def test_only_answers_whose_strict_pair_abstained_are_eligible() -> None:
    relaxed, strict = _runs({"E1": 10})
    for record in strict:
        if record["question_id"].endswith(("00", "01", "02", "03", "04")):
            record["answer"]["abstained"] = False
    sample = _sample(relaxed, strict)
    chosen = {row["question_id"] for row in sample.key_rows}
    assert chosen
    assert not any(q.endswith(("00", "01", "02", "03", "04")) for q in chosen)


def test_pairing_is_by_run_index() -> None:
    relaxed, strict = _runs({"E1": 4}, strict_abstains=False)
    for record in strict:
        if record["run"] == 1:
            record["answer"]["abstained"] = True
    sample = _sample(relaxed, strict)
    assert {row["run"] for row in sample.key_rows} == {"1"}


def test_relaxed_abstentions_and_unjudged_answers_are_not_eligible() -> None:
    relaxed, strict = _runs({"E1": 4})
    for record in relaxed:
        record["answer"]["abstained"] = True
    with pytest.raises(ValueError, match="no eligible"):
        _sample(relaxed, strict)
    relaxed, strict = _runs({"E1": 4})
    for record in relaxed:
        record["verdict"] = None
    with pytest.raises(ValueError, match="no eligible"):
        _sample(relaxed, strict)


def test_missing_strict_pair_is_refused() -> None:
    relaxed, strict = _runs({"E1": 4})
    with pytest.raises(ValueError, match="strict"):
        _sample(relaxed, strict[:-1])


def test_size_is_a_fraction_of_the_eligible_answers_split_by_stratum() -> None:
    relaxed, strict = _runs({"E1": 20, "E2": 10, "E3": 10})
    sample = _sample(relaxed, strict)
    # 40 questions x 3 runs = 120 eligible answers; 20 % = 24 questions, in proportion.
    assert len(sample.key_rows) == 24
    by_stratum = {s: sum(r["stratum"] == s for r in sample.key_rows) for s in ("E1", "E2", "E3")}
    assert by_stratum == {"E1": 12, "E2": 6, "E3": 6}
    assert len({r["question_id"] for r in sample.key_rows}) == 24


def test_e4_is_fully_included_when_it_fits_in_the_fraction() -> None:
    relaxed, strict = _runs({"E1": 20, "E2": 10, "E3": 10, "E4": 4})
    sample = _sample(relaxed, strict)
    # 44 x 3 = 132 answers; 20 % = 27 questions; E4's 4 go in whole, 23 split over E1-E3.
    assert len(sample.key_rows) == 27
    assert sum(r["stratum"] == "E4" for r in sample.key_rows) == 4
    assert sum(r["stratum"] != "E4" for r in sample.key_rows) == 23


def test_e4_is_sampled_in_proportion_when_it_does_not_fit() -> None:
    relaxed, strict = _runs({"E1": 5, "E4": 20})
    sample = _sample(relaxed, strict)
    # 25 questions x 3 runs = 75 answers; 20 % = 15 questions; E4 (20) does not fit in 15.
    assert len(sample.key_rows) == 15
    assert sum(r["stratum"] == "E4" for r in sample.key_rows) == 12
    assert sum(r["stratum"] == "E1" for r in sample.key_rows) == 3


def test_one_run_per_question_and_condition_and_blind_sheet() -> None:
    relaxed, strict = _runs({"E1": 10, "E3": 10})
    sample = _sample(relaxed, strict, question_texts={"S.E100": "question text"})
    pairs = [(r["condition"], r["question_id"]) for r in sample.key_rows]
    assert len(pairs) == len(set(pairs))
    assert all(set(row) >= {"id", "stratum", "answer_text"} for row in sample.sheet_rows)
    assert all("condition" not in row and "judge_correct" not in row for row in sample.sheet_rows)
    assert {r["condition"] for r in sample.key_rows} == {"C2"}
    assert [r["id"] for r in sample.key_rows] == [r["id"] for r in sample.sheet_rows]


def test_both_conditions_count_and_are_deterministic() -> None:
    c2_relaxed, c2_strict = _runs({"E1": 10})
    c3_relaxed, c3_strict = _runs({"E1": 10})
    for record in (*c3_relaxed, *c3_strict):
        record["condition"] = "C3"
    relaxed, strict = [*c2_relaxed, *c3_relaxed], [*c2_strict, *c3_strict]
    first, second = _sample(relaxed, strict), _sample(relaxed, strict)
    assert first.key_rows == second.key_rows
    assert {r["condition"] for r in first.key_rows} == {"C2", "C3"}
    assert first.per_cell[("C2", "E1")][0] == 30
