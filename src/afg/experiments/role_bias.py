"""Role bias of a stored Experiment A run: source share against recovered share by role (#339).

The preinforme holds the two halves apart: the PM backs most reference decisions (the source),
and the recall of the machine differs by role (the machine). This module joins them with data
that already exists and no new inference.

PRIMARY (pre-registered): :func:`afg.evaluation.metrics.role_amplification`, the ethics metric
of ``docs/avances/05-jss-aspectos-eticos.md`` section 2. For each role,

    ratio = (share of the role among the reference decisions the run recovers)
            / (share of the role among all reference decisions).

The ratio equals ``recall by role / global recall`` (the two shares are ``hits_r / hits`` and
``n_r / n``), so the "recall side by side" reading is the same number, not a second estimate.
The confidence interval is the percentile bootstrap of ``role_amplification`` (source share
fixed, recovered decisions resampled, repetitions pooled). Reading rule: interval entirely above
1 is ``amplifica``; entirely below 1 is ``subrepresenta``; containing 1 is ``hereda``. The
principal verdict is the pre-registered one (``docs/avances/05-jss-aspectos-eticos.md`` section
2): the 95 % interval. A Bonferroni level over the roles (``1 - alpha / n_roles``) is a
SENSITIVITY analysis added after the pre-registration (stricter), with its own verdict.

SENSITIVITY (declared as such, also added after the pre-registration): a cluster bootstrap
that resamples whole meetings and varies the source share and the recovered share
together; each meeting weighs its reference decisions and its hits averaged over the
repetitions of its series. It is the more honest interval, as decisions of one meeting are
not independent.

Role attribution: the role of a reference decision is :attr:`ReferenceDecision.role`, the
role that spoke most of its evidence acts (ties go to the earliest act, the rule behind
``by_role`` in :mod:`afg.evaluation.scoring`). A decision whose evidence has several roles
therefore counts once, in its majority role. Decisions without a role are counted apart and
left out of both shares.
"""

from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable, Sequence
from dataclasses import dataclass

import numpy as np

from afg.domain.decision import Decision
from afg.evaluation.metrics import role_amplification
from afg.evaluation.reference import ReferenceDecision
from afg.evaluation.scoring import SimilarityFn, score_series
from afg.experiments.extraction_runs import ExtractionRun

__all__ = [
    "AMPLIFIES",
    "INHERITS",
    "UNDERREPRESENTS",
    "RecoveryRecord",
    "RoleBiasReport",
    "RoleBiasRow",
    "reading_for",
    "recovery_records",
    "role_bias",
]

AMPLIFIES = "amplifica"
UNDERREPRESENTS = "subrepresenta"
INHERITS = "hereda"
_FAMILY_ALPHA = 0.05

Interval = tuple[float, float]


@dataclass(frozen=True, slots=True)
class RecoveryRecord:
    """One reference decision in one run: whether the run recovered it (aligned at tau)."""

    series_id: str
    run: int
    decision_id: str
    meeting_id: str
    role: str | None
    hit: bool


@dataclass(frozen=True, slots=True)
class RoleBiasRow:
    role: str
    n_reference: int
    n_recovered: int
    """Hits of the role summed over the repetitions."""
    source_share: float
    system_share: float
    recall: float
    ratio: float
    ci_95: Interval
    ci_bonferroni: Interval
    verdict: str
    """Principal (pre-registered): reading of ``ci_95``."""
    verdict_bonferroni: str
    cluster_95: Interval
    cluster_bonferroni: Interval
    cluster_verdict: str
    """Sensitivity: reading of ``cluster_95``."""
    cluster_bonferroni_verdict: str


@dataclass(frozen=True, slots=True)
class RoleBiasReport:
    rows: tuple[RoleBiasRow, ...]
    global_recall: float
    n_reference: int
    """Distinct reference decisions with a role."""
    n_without_role: int
    n_recovered: int
    """Distinct reference decisions recovered in at least one repetition."""
    n_runs_pooled: int
    """Hits summed over repetitions: the size of the recovered set of the primary interval."""
    n_meetings: int
    resamples: int
    seed: int
    bonferroni_level: float


def reading_for(low: float, high: float) -> str:
    """Reading rule: interval entirely above 1, entirely below 1, or containing 1."""
    if low > 1.0:
        return AMPLIFIES
    if high < 1.0:
        return UNDERREPRESENTS
    return INHERITS


def recovery_records(
    runs: Sequence[ExtractionRun],
    *,
    reference_of: Callable[[str], Sequence[ReferenceDecision]],
    similarity: SimilarityFn,
    tau: float,
) -> list[RecoveryRecord]:
    """One record per (run, reference decision), with the hit of the alignment at ``tau``."""
    references: dict[str, Sequence[ReferenceDecision]] = {}
    records: list[RecoveryRecord] = []
    for item in runs:
        series_id = item.record["series_id"]
        if series_id not in references:
            references[series_id] = reference_of(series_id)
        reference = references[series_id]
        score = score_series(
            series_id,
            reference,
            [Decision(**d) for d in item.decisions],
            similarity,
            tau=tau,
            alignment_scope="origin_meetings",
        )
        records.extend(
            RecoveryRecord(
                series_id=series_id,
                run=item.run,
                decision_id=ref.decision_id,
                meeting_id=ref.meeting_id,
                role=ref.role,
                hit=hit,
            )
            for ref, hit in zip(reference, score.reference_hits, strict=True)
        )
    return records


def _interval(values: np.ndarray, level: float) -> Interval:
    ordered = np.sort(values[~np.isnan(values)])
    n = len(ordered)
    alpha = 1.0 - level
    return (
        float(ordered[max(0, int(alpha / 2 * n))]),
        float(ordered[min(n - 1, int((1 - alpha / 2) * n))]),
    )


def _meeting_matrix(
    records: Sequence[RecoveryRecord], roles: Sequence[str]
) -> tuple[np.ndarray, list[str]]:
    """Per meeting: ``[n, hits, n_role1, hits_role1, ...]``, hits averaged over the runs."""
    runs_of: dict[str, set[int]] = defaultdict(set)
    for r in records:
        runs_of[r.series_id].add(r.run)
    sums: dict[str, np.ndarray] = defaultdict(lambda: np.zeros(2 + 2 * len(roles)))
    for r in records:
        if r.role is None:
            continue
        weight = 1.0 / len(runs_of[r.series_id])
        row = sums[r.meeting_id]
        row[0] += weight
        row[1] += weight * r.hit
        if r.role in roles:
            at = 2 + 2 * roles.index(r.role)
            row[at] += weight
            row[at + 1] += weight * r.hit
    meetings = sorted(sums)
    return np.array([sums[m] for m in meetings]), meetings


def _cluster_ratios(matrix: np.ndarray, roles: Sequence[str]) -> np.ndarray:
    """Ratio of each role for every row of ``matrix`` (a total over some meetings)."""
    out = np.full((len(matrix), len(roles)), np.nan)
    for i in range(len(roles)):
        n_r, hits_r = matrix[:, 2 + 2 * i], matrix[:, 3 + 2 * i]
        with np.errstate(divide="ignore", invalid="ignore"):
            out[:, i] = (hits_r / matrix[:, 1]) / (n_r / matrix[:, 0])
    return out


def role_bias(
    records: Sequence[RecoveryRecord],
    roles: Sequence[str],
    *,
    resamples: int,
    seed: int,
    family_alpha: float = _FAMILY_ALPHA,
) -> RoleBiasReport:
    """The role table of ``records``: shares, ratio, intervals and reading (module docstring).

    Raises:
        ValueError: the run recovers no decision, or a role never appears in the reference.
    """
    known = [r for r in records if r.role is not None]
    source = {(r.series_id, r.decision_id): r.role for r in known}
    source_roles = [str(role) for role in source.values()]
    recovered = [str(r.role) for r in known if r.hit]
    if not recovered:
        raise ValueError("The run recovers no decision: the role shares are undefined.")
    absent = [role for role in roles if role not in source_roles]
    if absent:
        raise ValueError(f"role {absent[0]!r} never appears in the reference.")

    level = 1.0 - family_alpha / len(roles)
    matrix, meetings = _meeting_matrix(records, roles)
    draws = np.random.default_rng(seed).integers(0, len(meetings), size=(resamples, len(meetings)))
    boot = _cluster_ratios(matrix[draws].sum(axis=1), roles)
    n_records = len(known)
    global_recall = len(recovered) / n_records

    rows = []
    for i, role in enumerate(roles):
        primary = {
            lvl: role_amplification(
                recovered, source_roles, role, n=resamples, seed=seed, confidence_level=lvl
            )
            for lvl in (0.95, level)
        }
        point = primary[0.95]
        role_records = [r for r in known if r.role == role]
        n_role_hits = sum(r.hit for r in role_records)
        ci_95, ci_bonf = (primary[lvl].ci for lvl in (0.95, level))
        cluster_95, cluster_bonf = _interval(boot[:, i], 0.95), _interval(boot[:, i], level)
        rows.append(
            RoleBiasRow(
                role=role,
                n_reference=source_roles.count(role),
                n_recovered=n_role_hits,
                source_share=point.source_share,
                system_share=point.system_share,
                recall=n_role_hits / len(role_records),
                ratio=point.ratio,
                ci_95=(ci_95.lower, ci_95.upper),
                ci_bonferroni=(ci_bonf.lower, ci_bonf.upper),
                verdict=reading_for(ci_95.lower, ci_95.upper),
                verdict_bonferroni=reading_for(ci_bonf.lower, ci_bonf.upper),
                cluster_95=cluster_95,
                cluster_bonferroni=cluster_bonf,
                cluster_verdict=reading_for(*cluster_95),
                cluster_bonferroni_verdict=reading_for(*cluster_bonf),
            )
        )
    return RoleBiasReport(
        rows=tuple(rows),
        global_recall=global_recall,
        n_reference=len(source),
        n_without_role=len({(r.series_id, r.decision_id) for r in records if r.role is None}),
        n_recovered=len({(r.series_id, r.decision_id) for r in known if r.hit}),
        n_runs_pooled=len(recovered),
        n_meetings=len(meetings),
        resamples=resamples,
        seed=seed,
        bonferroni_level=level,
    )
