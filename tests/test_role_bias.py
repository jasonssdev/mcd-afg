"""Tests for the role bias analysis (issue #339): source share vs recovered share by role.

No Ollama and no model: the similarity is exact text equality.
"""

from __future__ import annotations

from dataclasses import replace

import pytest

from afg.evaluation.reference import ReferenceDecision
from afg.experiments.extraction_runs import ExtractionRun
from afg.experiments.role_bias import (
    RecoveryRecord,
    reading_for,
    recovery_records,
    role_bias,
)
from tests.relations_workspace import reference_decision, text_similarity

ROLES = ("PM", "ME", "UI", "ID")


def _records(spec: dict[str, tuple[int, int]], runs: int = 1) -> list[RecoveryRecord]:
    """``spec``: role -> (decisions, decisions recovered); one decision per meeting."""
    out: list[RecoveryRecord] = []
    for role, (total, hits) in spec.items():
        for i in range(total):
            for run in range(1, runs + 1):
                out.append(
                    RecoveryRecord(
                        series_id="S1",
                        run=run,
                        decision_id=f"{role}{i}",
                        meeting_id=f"M{role}{i}",
                        role=role,
                        hit=i < hits,
                    )
                )
    return out


def test_reading_rule() -> None:
    assert reading_for(1.2, 2.0) == "amplifica"
    assert reading_for(0.4, 0.9) == "subrepresenta"
    assert reading_for(0.8, 1.3) == "hereda"
    assert reading_for(1.0, 1.5) == "hereda"


def test_shares_and_ratio_equal_recall_ratio() -> None:
    # PM 60 of 100 decisions, 30 recovered; ME 40, 10 recovered -> recovered 40.
    report = role_bias(
        _records({"PM": (60, 30), "ME": (40, 10)}), ("PM", "ME"), resamples=200, seed=1
    )
    pm, me = report.rows
    assert pm.source_share == pytest.approx(0.6)
    assert pm.system_share == pytest.approx(0.75)
    assert pm.ratio == pytest.approx(1.25)
    assert me.ratio == pytest.approx(0.25 / 0.4)
    assert pm.recall == pytest.approx(0.5)
    assert report.global_recall == pytest.approx(0.4)
    assert pm.ratio == pytest.approx(pm.recall / report.global_recall)
    assert report.n_recovered == 40


def test_bonferroni_level_and_wider_interval() -> None:
    report = role_bias(
        _records({"PM": (60, 30), "ME": (40, 10)}), ("PM", "ME"), resamples=500, seed=1
    )
    assert report.bonferroni_level == pytest.approx(1 - 0.05 / 2)
    row = report.rows[0]
    assert row.ci_bonferroni[0] <= row.ci_95[0] <= row.ratio <= row.ci_95[1] <= row.ci_bonferroni[1]
    assert row.cluster_bonferroni[0] <= row.cluster_95[0]


def test_deterministic_for_seed() -> None:
    records = _records({"PM": (30, 12), "ME": (20, 4)})
    a = role_bias(records, ("PM", "ME"), resamples=300, seed=42)
    b = role_bias(records, ("PM", "ME"), resamples=300, seed=42)
    assert a == b


def test_clear_amplification_is_flagged() -> None:
    report = role_bias(
        _records({"PM": (200, 180), "ME": (200, 10)}), ("PM", "ME"), resamples=500, seed=3
    )
    pm, me = report.rows
    assert pm.verdict == "amplifica" and me.verdict == "subrepresenta"
    assert pm.cluster_verdict == "amplifica"


def test_repeated_runs_average_in_cluster_but_pool_in_primary() -> None:
    report = role_bias(
        _records({"PM": (10, 5), "ME": (10, 5)}, runs=3), ("PM", "ME"), resamples=200, seed=1
    )
    assert report.n_runs_pooled == 30  # 3 runs x 10 recovered decisions
    assert report.n_reference == 20
    assert all(row.ratio == pytest.approx(1.0) for row in report.rows)
    assert all(row.verdict == "hereda" for row in report.rows)


def test_unknown_role_is_counted_not_scored() -> None:
    records = _records({"PM": (10, 5), "ME": (10, 5)})
    records.append(replace(records[0], decision_id="X", role=None, hit=True))
    report = role_bias(records, ("PM", "ME"), resamples=100, seed=1)
    assert report.n_without_role == 1
    assert report.n_reference == 20


def test_empty_recovery_is_rejected() -> None:
    with pytest.raises(ValueError, match="recovers no decision"):
        role_bias(_records({"PM": (5, 0)}), ("PM",), resamples=10, seed=1)


def test_role_absent_from_source_is_rejected() -> None:
    with pytest.raises(ValueError, match="never appears"):
        role_bias(_records({"PM": (5, 2)}), ("PM", "UI"), resamples=10, seed=1)


def _ref(meeting: str, role: str | None) -> ReferenceDecision:
    base = reference_decision(f"{meeting}.d01", meeting, f"object {meeting}", f"content {meeting}")
    return replace(base, role=role)


def _run(series: str, run: int, meetings: list[str]) -> ExtractionRun:
    decisions = [
        {
            "id": f"decisions/{m}",
            "series_id": series,
            "meeting_id": m,
            "decision_object": f"object {m}",
            "content": f"content {m}",
            "status": "accepted",
            "evidence": {"meeting_id": m, "dialogue_act_ids": ["x1"]},
            "annotator": None,
            "origin_meeting_ids": [],
        }
        for m in meetings
    ]
    return ExtractionRun(
        run_name="fake",
        run=run,
        seed=None,
        record={"series_id": series, "run": run, "decisions": decisions},
        manifest={},
    )


def test_recovery_records_attribute_the_reference_role_and_the_hit() -> None:
    reference = [_ref("S1a", "PM"), _ref("S1b", "ME"), _ref("S1c", None)]
    runs = [_run("S1", 1, ["S1a"]), _run("S1", 2, ["S1a", "S1b"])]
    records = recovery_records(
        runs,
        reference_of=lambda series: reference,
        similarity=text_similarity,
        tau=0.7,
    )
    assert len(records) == 6  # 3 reference decisions x 2 runs
    hits = {(r.run, r.decision_id): r.hit for r in records}
    assert hits[(1, "S1a.d01")] and not hits[(1, "S1b.d01")]
    assert hits[(2, "S1b.d01")]
    roles = {r.decision_id: r.role for r in records}
    assert roles == {"S1a.d01": "PM", "S1b.d01": "ME", "S1c.d01": None}


def test_principal_verdict_uses_the_preregistered_95_interval() -> None:
    report = role_bias(
        _records({"PM": (60, 33), "ME": (40, 7), "UI": (30, 10), "ID": (30, 10)}),
        ROLES,
        resamples=2000,
        seed=42,
    )
    for row in report.rows:
        assert row.verdict == reading_for(*row.ci_95)
        assert row.verdict_bonferroni == reading_for(*row.ci_bonferroni)
        assert row.cluster_verdict == reading_for(*row.cluster_95)
        assert row.cluster_bonferroni_verdict == reading_for(*row.cluster_bonferroni)
    # With four roles the sensitivity interval is wider, so it can only be less decisive.
    assert report.bonferroni_level == pytest.approx(0.9875)
