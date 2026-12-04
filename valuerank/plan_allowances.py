"""Independent allowance measurements shown beside the plan routes.

``data/plan_allowance_measurements.json`` holds, per subscription plan, the
measurements other parties have published of what the plan's allowance is worth
at API list rates (research Tables 3 and 3b), shown for comparison: the
SemiAnalysis rows are the figures ValueRank's routes in ``data/plan_cost_routes.json``
use; the others never enter a route. A measurement marked ``supersededBy`` was taken
under an allocation that has since changed: it is listed but left out of the range. This module loads the snapshot, derives
the dated range per plan and matches each plan to the routes priced on it.
"""

from __future__ import annotations

import json
from pathlib import Path

from valuerank.paths import DATA

DEFAULT_PATH = DATA / "plan_allowance_measurements.json"

CLASS_LABELS = {
    "controlled_account_measurement": "Controlled account measurement",
    "single_seat_measurement": "Single-seat measurement",
    "unverified_report": "Unverified report (method not given)",
}

_REQUIRED = ("measurer", "evidenceClass", "reportDate", "weeklyEquivalentUsd", "impliedMonthlyMultiple")


def _is_range(value) -> bool:
    return (
        isinstance(value, dict)
        and isinstance(value.get("low"), (int, float))
        and isinstance(value.get("high"), (int, float))
        and value["low"] <= value["high"]
    )


def load_allowance_measurements(path: str | Path = DEFAULT_PATH) -> dict:
    """Load and validate the snapshot; every plan needs a name and fee, every measurement its ranges and date."""

    document = json.loads(Path(path).read_text())
    if not isinstance(document.get("plans"), list):
        raise ValueError("allowance measurement document must contain a plans list")
    for plan in document["plans"]:
        if not plan.get("plan") or not isinstance(plan.get("planFeeUsd"), (int, float)) or not isinstance(plan.get("measurements"), list):
            raise ValueError(f"invalid allowance plan: {plan.get('plan', '<missing plan>')}")
        for measurement in plan["measurements"]:
            if (
                any(measurement.get(key) is None for key in _REQUIRED)
                or not _is_range(measurement["weeklyEquivalentUsd"])
                or not _is_range(measurement["impliedMonthlyMultiple"])
            ):
                raise ValueError(f"invalid allowance measurement: {plan['plan']} / {measurement.get('measurer', '<missing measurer>')}")
    return document


def class_label(evidence_class: str | None) -> str:
    if evidence_class is None:
        return "Unclassified"
    return CLASS_LABELS.get(evidence_class, evidence_class.replace("_", " "))


def current_measurements(plan: dict) -> list[dict]:
    """The plan's measurements under its current allocation (none marked ``supersededBy``); all of them if every one is."""

    current = [m for m in plan["measurements"] if not m.get("supersededBy")]
    return current or plan["measurements"]


def allowance_range(plan: dict) -> dict:
    """The span of the plan's current measurements: weekly USD, implied monthly multiple, measurer count and dates,
    with the number of superseded measurements left out of it."""

    measurements = current_measurements(plan)
    return {
        "weeklyUsd": {
            "low": min(m["weeklyEquivalentUsd"]["low"] for m in measurements),
            "high": max(m["weeklyEquivalentUsd"]["high"] for m in measurements),
        },
        "monthlyMultiple": {
            "low": min(m["impliedMonthlyMultiple"]["low"] for m in measurements),
            "high": max(m["impliedMonthlyMultiple"]["high"] for m in measurements),
        },
        "measurerCount": len(measurements),
        "earliest": min(m["reportDate"] for m in measurements),
        "latest": max(m["reportDate"] for m in measurements),
        "supersededCount": len(plan["measurements"]) - len(measurements),
        "supersededBy": next((m["supersededBy"] for m in plan["measurements"] if m.get("supersededBy")), None),
    }


def route_ids_for_plan(plan: dict, route_document: dict) -> list[str]:
    """Ids of the routes priced on this plan (matched on the route's ``plan`` name)."""

    return [route["id"] for route in route_document["routes"] if route.get("plan") == plan["plan"]]


def ranked_route_ids(scores: dict) -> set[str]:
    """The selected route of every ranked Plan row, across the ValueRank ranking and the other rankings in scores.json."""

    rankings = [scores.get("v3") or {}, *(scores.get("v3Tracks") or {}).values()]
    return {(row.get("plan") or {}).get("routeId") for ranking in rankings for row in ranking.get("rows", [])} - {None}


def ranked_rows_sentence(plan: dict, route_document: dict, ranked: set[str]) -> str:
    """How many ranked Plan rows are priced on this plan; with none, the range bounds no ranked route."""

    count = len(set(route_ids_for_plan(plan, route_document)) & ranked)
    if count == 0:
        return "No ranked Plan row is priced on this plan, so the range shows how far measurements differ, not a range for a ranked route."
    return f"{count} ranked Plan row{'' if count == 1 else 's'} {'is' if count == 1 else 'are'} priced on this plan."


def _span(low, high, fmt) -> str:
    return fmt(low) if low == high else f"{fmt(low)} to {fmt(high)}"


def format_span(value_range: dict, money: bool = False) -> str:
    """``$1,000 to $1,700`` for a money range, ``20.0× to 34.0×`` for a multiple (one decimal, as on the site); a single value when the bounds agree."""

    fmt = (lambda value: f"${value:,.0f}") if money else (lambda value: f"{value:.1f}×")
    return _span(value_range["low"], value_range["high"], fmt)


def range_sentence(plan: dict) -> str:
    """One sentence stating the plan's measured allowance range, its measurers and their dates."""

    span = allowance_range(plan)
    weekly = format_span(span["weeklyUsd"], money=True)
    multiple = format_span(span["monthlyMultiple"])
    count = span["measurerCount"]
    measurers = f"across {count} measurers" if count != 1 else "from 1 measurer"
    dates = _span(span["earliest"], span["latest"], str)
    earlier = ""
    if span["supersededCount"]:
        count = span["supersededCount"]
        earlier = f"; {count} further figure{'' if count == 1 else 's'} {'is' if count == 1 else 'are'} listed but not in the range ({span['supersededBy']})"
    change = f". {plan['changeNote']}" if plan.get("changeNote") else ""
    return f"{plan['plan']}: {weekly} per week ({multiple} the ${plan['planFeeUsd']:,.0f} fee) {measurers}, {dates}{earlier}{change}"
