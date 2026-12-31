"""Values behind the figures of the final report, read from frozen tables and stored reports.

Nothing here runs a model or resamples: each function selects (or, for a reversed contrast,
re-signs) a number already stored in ``reports/tables/final-*`` or in a stored report, so the
notebook that draws the figures never types a figure by hand.
"""

from __future__ import annotations

from collections.abc import Mapping
from pathlib import Path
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


ROLE_TABLE_COLUMNS = (
    "role",
    "ratio",
    "ci_95_lower",
    "ci_95_upper",
    "n_reference",
    "seed",
    "resamples",
)


def role_bias_table(report: RoleBiasReport) -> pd.DataFrame:
    """One row per role: index, 95 % interval, reference decisions, seed and resamples."""
    return pd.DataFrame(
        [
            {
                "role": row.role,
                "ratio": row.ratio,
                "ci_95_lower": row.ci_95[0],
                "ci_95_upper": row.ci_95[1],
                "n_reference": row.n_reference,
                "seed": report.seed,
                "resamples": report.resamples,
            }
            for row in report.rows
        ],
        columns=list(ROLE_TABLE_COLUMNS),
    )


def write_role_bias_table(report: RoleBiasReport, path: Path) -> Path:
    """Write :func:`role_bias_table` as a CSV (creating the folder) and return the path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    role_bias_table(report).to_csv(path, index=False)
    return path


def read_role_bias_table(path: Path) -> pd.DataFrame:
    """Read a table written by :func:`write_role_bias_table`.

    Raises:
        ValueError: if a column is missing.
    """
    table = pd.read_csv(path)
    missing = [c for c in ROLE_TABLE_COLUMNS if c not in table.columns]
    if missing:
        raise ValueError(f"the table needs the columns {', '.join(missing)}.")
    return table[list(ROLE_TABLE_COLUMNS)]


def role_points(
    table: pd.DataFrame, names: Mapping[str, str]
) -> list[tuple[str, float, float, float, int]]:
    """``(label, ratio, lower, upper, reference decisions)`` per role, in the order of ``names``.

    Reads the table of :func:`role_bias_table`; the interval is the pre-registered 95 % one.

    Raises:
        ValueError: if a role of ``names`` is not in the table.
    """
    by_role = table.set_index("role")
    points = []
    for role, label in names.items():
        if role not in by_role.index:
            raise ValueError(f"role {role!r} is not in the table.")
        row = by_role.loc[role]
        points.append(
            (
                label,
                float(row["ratio"]),
                float(row["ci_95_lower"]),
                float(row["ci_95_upper"]),
                int(row["n_reference"]),
            )
        )
    return points
