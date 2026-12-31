"""Values behind the figures of the final report, read from frozen tables and stored reports.

Nothing here runs a model or resamples: each function selects (or, for a reversed contrast,
re-signs) a number already stored in ``reports/tables/final-*`` or in a stored report, so the
notebook that draws the figures never types a figure by hand.
"""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import pandas as pd

from afg.experiments.role_bias import RoleBiasReport

_STRATUM_ORDER = ("E1", "E2", "E3", "E4", "ALL")


def paired_contrast(
    paired: pd.DataFrame, minuend: str, subtrahend: str, *, metric: str = "correct"
) -> pd.DataFrame:
    """Paired difference ``minuend - subtrahend`` of ``metric`` per stratum, strata E1..E4 then ALL.

    The result has the columns ``stratum``, ``n_pairs``, ``difference``, ``lower``, ``upper`` and
    ``primary`` (the pre-registered contrast). The table stores each contrast in one direction
    only; asking for the opposite one swaps the sign and the interval limits.

    Raises:
        ValueError: if the table holds the contrast in neither direction.
    """
    rows = paired[paired["metric"] == metric]
    direct = rows[(rows["condition_a"] == minuend) & (rows["condition_b"] == subtrahend)]
    reverse = rows[(rows["condition_a"] == subtrahend) & (rows["condition_b"] == minuend)]
    if not direct.empty:
        out = direct.rename(
            columns={"difference_lower": "lower", "difference_upper": "upper"}
        ).copy()
    elif not reverse.empty:
        out = reverse.copy()
        # ``0.0 -`` instead of unary minus so that a zero difference stays +0.0.
        out["difference"] = 0.0 - reverse["difference"]
        out["lower"] = 0.0 - reverse["difference_upper"]
        out["upper"] = 0.0 - reverse["difference_lower"]
        out["primary"] = False
    else:
        raise ValueError(f"the table has no paired contrast between {minuend} and {subtrahend}.")
    out["stratum"] = pd.Categorical(out["stratum"], categories=_STRATUM_ORDER, ordered=True)
    out = out.sort_values("stratum")
    out["stratum"] = out["stratum"].astype(str)
    columns = ["stratum", "n_pairs", "difference", "lower", "upper", "primary"]
    return out[columns].reset_index(drop=True)


def pooled_recall_interval(informe: Mapping[str, Any], tau: float) -> tuple[float, float, float]:
    """Pooled recall at ``tau`` with its 95 % interval, from a stored Experiment A report."""
    for entry in informe["curve"]:
        if abs(float(entry["tau"]) - tau) < 1e-9:
            pooled = entry["origin_meetings"]["pooled"]
            low, high = pooled["intervals"]["recall"]
            return float(pooled["recall"]), float(low), float(high)
    raise ValueError(f"The report has no curve entry for tau {tau}.")


def role_points(
    report: RoleBiasReport, names: Mapping[str, str]
) -> list[tuple[str, float, float, float, int]]:
    """``(label, ratio, lower, upper, reference decisions)`` per role, in the order of ``names``.

    The interval is the pre-registered 95 % one (``ci_95``).
    """
    by_role = {row.role: row for row in report.rows}
    points = []
    for role, label in names.items():
        row = by_role[role]
        points.append((label, row.ratio, row.ci_95[0], row.ci_95[1], row.n_reference))
    return points
