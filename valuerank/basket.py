"""The SDLC cost basket (owner decision O15): component costs, completeness, admission and the workload.

C_W, the scored API cost, is the sum of AA's published costs for the admitted
basket components of an exact configuration: the six SDLC evaluations of the
AA Intelligence Index v5 (owner decision O137: AA-Briefcase, AutomationBench-AA,
GDP.pdf, FrontierCode 2.0, Terminal-Bench 4.1 and Terminal-Bench-Science), the
Coding Agent Index total (O50) and, once admitted, the chart-captured ITBench-AA
total. HLE-Diamond, AA-Omniscience and FrontierPhysics are excluded from C_W; together
with the six they reconcile to AA's published total Index cost, which stays a
diagnostic.

A component is admitted to the workload when exact-configuration cost exists for
at least two-thirds of the ranked rows (the reference panel). A row missing an
admitted component is scored on the subset it has (owner decision O17); a row is
eligible for the interval outputs only when no admitted component is marked
incomplete by AA (FullCost, owner decision O27).
"""

from __future__ import annotations

import copy
import hashlib
import itertools
import json
import math
from fractions import Fraction

# Fixed task counts of the AA Intelligence Index v5.1.1 evaluations (AA total = sum of cost per task x count; AA's
# Intelligence Benchmarking methodology, read 2026-10-30, updated for v5.1.1 on the 2026-12-26 pages). O137: v5 no longer prices GDPval-AA, SciCode or AA-LCR.
# E368: AutomationBench-AA v1.5 runs 100 private tasks three times each (was 657 once); AA's evaluation page states the
# score (mean across tasks) and the per-task cost both cover those 100 (research/2026-12-27-refresh/aa/automationbench-v1.5.md).
INDEX_SDLC_TASKS = {
    "aa-briefcase": 91,
    "gdp-pdf": 100,
    "automationbench-aa": 100,
    "terminalbench-4-1": 66,
    "frontiercode-2-0": 132,
    "terminal-bench-science": 70,
}
# E367: FrontierPhysics (54 tasks) succeeds CritPt v2 hard subset (40) in the residual at the same 0.10 Index weight;
# CritPt v2 remains on AA pages as raw, unscored data and is not priced here.
INDEX_RESIDUAL_TASKS = {"hle-diamond": 1000, "frontierphysics": 54, "omniscience": 3000}
# AA's Intelligence Index v5.1.1 evaluation weights (fractions of the Index; AA's Intelligence Benchmarking methodology). Since Index v5.0.2
# (read 2026-11-26) a model page no longer lists each evaluation's cost per task: it lists `weightedCostPerTask`, the evaluation's cost per
# task times its Index weight, and the weighted values sum to the Index's cost per task. Dividing by the weight recovers the cost per task.
# On the 2026-12-26 pages (36 current configurations) every published total reproduces within O175's 1e-3 band: 24 of 36
# exactly (relative error at source precision) and the 12 Claude pages (Opus 5.6 x5, Sonnet 5.6 x4, Fable 5.2 x3) within
# 8.75e-4 of the published total; no sign is claimed for those residuals.
INDEX_EVALUATION_WEIGHTS = {
    "aa-briefcase": 0.15, "automationbench-aa": 0.05, "gdp-pdf": 0.05, "frontiercode-2-0": 0.15, "terminalbench-4-1": 0.10,
    "terminal-bench-science": 0.15, "hle-diamond": 0.10, "frontierphysics": 0.10, "omniscience": 0.15,
}


def evaluations_from_weighted(model: dict) -> list[dict]:
    """The model page's per-evaluation cost per task, derived from AA's weighted values (empty when the page has none).

    An evaluation with no registered Index weight (AA added or renamed one) is kept with its weighted value only and no cost per
    task, so the reconciliation fails visibly instead of guessing a weight.
    """

    listed = ((model.get("intelligenceIndexCostPerTask") or {}).get("evaluations")) or []
    rows = []
    for item in listed:
        weight = INDEX_EVALUATION_WEIGHTS.get(item.get("slug"))
        weighted = item.get("weightedCostPerTask")
        row = {"slug": item.get("slug"), "weightedCostPerTask": weighted, "indexWeight": weight,
               "derivedFrom": "intelligenceIndexCostPerTask.evaluations[].weightedCostPerTask / Index weight"}
        if weight and isinstance(weighted, (int, float)):
            row["costPerTask"] = weighted / weight
        rows.append(row)
    return rows

# Cost fields of a derived evaluation row; every other stored key (score, outputTokensPerTask, ...)
# is carried over by slug when the derivation is refreshed at read time.
_DERIVED_COST_FIELDS = frozenset({"weightedCostPerTask", "indexWeight", "derivedFrom", "costPerTask"})

def page_evaluations(model: dict) -> list[dict]:
    """The page's per-evaluation rows as readers should see them: derived at read time, never mutating the page.

    ``intelligenceIndexEvaluations`` is a capture-time cache of ``evaluations_from_weighted`` under whatever
    weight table existed then, so it can go stale when a slug is registered afterwards (the pinned
    2026-12-26 snapshot's stored ``frontierphysics`` rows predate its 0.10 weight and lack ``costPerTask``).
    When the page carries a non-empty raw ``intelligenceIndexCostPerTask.evaluations`` list, the rows are
    ``evaluations_from_weighted(model)`` with any other stored keys carried over by slug; a stored
    ``costPerTask`` with no ``derivedFrom`` marker is an AA-published value (pre-v5.0.2 page) and is kept,
    not overwritten, and stored rows whose slug is absent from the raw list are kept as-is at the end.
    An unregistered raw slug stays without ``costPerTask``. Without a raw list the stored rows are
    returned unchanged (a copy). The pinned snapshot file is never rewritten by this derivation.
    """

    model = model or {}
    stored = model.get("intelligenceIndexEvaluations") or []
    raw = ((model.get("intelligenceIndexCostPerTask") or {}).get("evaluations")) or []
    if not raw:
        return copy.deepcopy(list(stored))
    stored_by_slug = {}
    for row in stored:
        if isinstance(row, dict):
            stored_by_slug[row.get("slug")] = row
    rows = []
    for derived_row in evaluations_from_weighted(model):
        slug = derived_row.get("slug")
        merged = copy.deepcopy(derived_row)
        stored_row = stored_by_slug.get(slug)
        if stored_row is not None:
            for key, value in stored_row.items():
                if key not in _DERIVED_COST_FIELDS:
                    merged[key] = copy.deepcopy(value)
            if "costPerTask" in stored_row and "derivedFrom" not in stored_row:
                merged["costPerTask"] = copy.deepcopy(stored_row["costPerTask"])
        rows.append(merged)
    derived_slugs = {row.get("slug") for row in rows}
    for row in stored:
        slug = row.get("slug") if isinstance(row, dict) else None
        if slug not in derived_slugs:
            rows.append(copy.deepcopy(row))
    return rows
# Owner decision O50 (2026-10-23): AA's Coding Agent Index v2.0 replaced DeepSWE v1.1 with FrontierCode v1.1 Main. On 2026-11-26 the
# index is v2.1 (FrontierCode 2.0's 132 tasks, SWE-Atlas QnA's 124 and Terminal-Bench v4's 66: 322 required tasks, three attempts each).
CODING_AGENT_TASKS = {"frontiercode-v2.0": 132, "swe-atlas-qna": 124, "terminal-bench-v4": 66}
CODING_AGENT_REPETITIONS = 3
CODING_AGENT_INDEX = "coding-agent-index"
# O137: FrontierCode 2.0 is priced inside the v5 Index, so FrontierCode's chart stand-in (O116) retired.
CHART_COMPONENTS = ("itbench-aa",)
TARGET_COMPONENTS = (CODING_AGENT_INDEX, *CHART_COMPONENTS, *INDEX_SDLC_TASKS)
COMPONENT_LABELS = {
    CODING_AGENT_INDEX: "Coding Agent Index",
    "itbench-aa": "ITBench-AA",
    "aa-briefcase": "AA-Briefcase",
    "gdp-pdf": "GDP.pdf",
    "automationbench-aa": "AutomationBench-AA",
    "terminalbench-4-1": "Terminal-Bench 4.1 (AA Index run)",
    "frontiercode-2-0": "FrontierCode 2.0",
    "terminal-bench-science": "Terminal-Bench-Science",
}
ADMISSION_SHARE = Fraction(2, 3)
CHART_HALF_WIDTH_USD = 0.5  # chart labels are rounded to USD 1

COMPLETE = "confirmed-complete"
UNRESOLVED = "unresolved"
INCOMPLETE = "confirmed-incomplete"


def component_cost(cost_usd, *, half_width=0.0, completeness=COMPLETE, source, configuration=None, detail=None) -> dict:
    return {
        "costUsd": cost_usd,
        "halfWidthUsd": half_width,
        "completeness": completeness,
        "source": source,
        "configuration": configuration,
        "detail": detail or {},
    }


EXACT_TOLERANCE = 1e-6  # source precision (E209)
MATERIALITY_TOLERANCE = 1e-3  # O175: 0.1% of AA's published Index total


def index_components(evaluations: list[dict], published_total: float | None) -> tuple[dict, dict]:
    """The six SDLC component costs and the Index reconciliation for one AA model page.

    Each evaluation's cost is its published cost per task times its fixed task
    count. When the nine evaluations reproduce AA's published total at source
    precision, the components are confirmed complete; otherwise unresolved.
    """

    by_slug = {item.get("slug"): item.get("costPerTask") for item in evaluations}
    all_tasks = {**INDEX_SDLC_TASKS, **INDEX_RESIDUAL_TASKS}
    costs = {slug: by_slug[slug] * tasks for slug, tasks in all_tasks.items() if isinstance(by_slug.get(slug), (int, float))}
    complete_set = len(costs) == len(all_tasks)
    sdlc = sum(costs[slug] for slug in INDEX_SDLC_TASKS if slug in costs)
    residual = sum(costs[slug] for slug in INDEX_RESIDUAL_TASKS if slug in costs)
    reconstructed = sdlc + residual
    relative_error = (
        abs(reconstructed - published_total) / published_total
        if complete_set and isinstance(published_total, (int, float)) and published_total > 0
        else None
    )
    # O175 (2026-11-03, on reviewer 96, amending O141/E209): a residual within 0.1% of AA's published total is immaterial
    # next to the cost noise the scenario layer carries, so the row stays complete with its residual published; a larger
    # residual leaves the components unresolved. The exact (1e-6) reproduction is still reported.
    reconciled = relative_error is not None and relative_error <= MATERIALITY_TOLERANCE
    status = COMPLETE if reconciled else UNRESOLVED
    components = {
        slug: component_cost(
            costs[slug],
            completeness=status,
            source="AA Intelligence Index evaluation cost (cost per task x task count)",
            detail={"tasks": INDEX_SDLC_TASKS[slug], "costPerTaskUsd": by_slug[slug]},
        )
        for slug in INDEX_SDLC_TASKS
        if slug in costs
    }
    reconciliation = {
        "sdlcUsd": sdlc,
        "residualUsd": residual,
        "reconstructedTotalUsd": reconstructed,
        "publishedTotalUsd": published_total,
        "relativeError": relative_error,
        "reconciled": reconciled,
        "exact": relative_error is not None and relative_error <= EXACT_TOLERANCE,
        "residualDisclosed": reconciled and relative_error > EXACT_TOLERANCE,
    }
    return components, reconciliation


def coding_agent_component(record: dict | None) -> dict | None:
    """The Coding Agent Index cost record for one exact configuration (owner decision O27).

    The record is AA's documented cost-to-run metric (average API cost per task,
    a pooled per-task-attempt average that excludes missing telemetry) times the
    required tasks (322 in v2.1; 290 in v2.0, O50). AA's undocumented ``sums.costUsd`` is kept only as a
    reconciliation diagnostic; attempt coverage is a precision diagnostic (E53).
    """

    if record is None or not record.get("meanCostPerTaskUsd"):
        return None
    required_tasks = sum(CODING_AGENT_TASKS.values())
    mean = record["meanCostPerTaskUsd"]
    total = record.get("totalCostUsd")
    attempts = sum(component.get("attempts") or 0 for component in record.get("components") or [])
    return component_cost(
        mean * required_tasks,
        completeness=COMPLETE,
        source=f"AA Coding Agent Index v2.1 cost to run (mean API cost per task) x {required_tasks} tasks",
        configuration=record["label"],
        detail={
            "agent": record.get("agent"),  # O123: the vendor agent is part of the costed configuration
            "meanCostPerTaskUsd": mean,
            "requiredTasks": required_tasks,
            "publishedSumUsd": total,
            "sumTaskEquivalent": total / mean if total is not None else None,
            "attempts": attempts,
            "requiredAttempts": required_tasks * CODING_AGENT_REPETITIONS,
        },
    )


def chart_component(row: dict | None, *, source: str) -> dict | None:
    """A chart-captured total (rounded to USD 1); AA's '*' marks declined tasks, i.e. an incomplete run."""

    if row is None or row.get("totalUsd") is None:
        return None
    return component_cost(
        float(row["totalUsd"]),
        half_width=CHART_HALF_WIDTH_USD,
        completeness=INCOMPLETE if row.get("declinedTasks") else COMPLETE,
        source=source,
        configuration=row["model"],
        detail={"label": row.get("totalUsdLabel")},
    )


def admission_panel(costs_by_row: dict, ranked_ids: list[str]) -> dict:
    """E26/E101/E140: the admitted basket and its reference panel, chosen by exhaustive enumeration.

    A_ie = exact compatible cost available; K_ie = CompleteCostEvidence(i, e) (exact
    cost without AA's missing- or declined-task marker). Every subset S of the target
    components whose complete-evidence panel P(S) holds at least two-thirds of the
    ranked rows is feasible; the selected subset maximises, lexicographically, the
    number of components, then |P(S)|, then the earliest components in target
    order. P(S) is the reference panel, frozen at admission; P_A, the exact-cost
    panel on the same components, is published beside it.
    """

    # E148: the admission units are the named targets of O15 (since O50, as O137 sets them for v5), whatever their accounting
    # representation; an accounting child (e.g. one Coding Agent Index sub-benchmark) never counts as a unit of its own.
    unknown = sorted({component for costs in costs_by_row.values() for component in (costs or {})} - set(TARGET_COMPONENTS))
    if unknown:
        raise ValueError("admission units are the named basket targets (O15); not a unit: " + ", ".join(unknown))

    def available(row_id: str, component: str) -> bool:
        return (costs_by_row.get(row_id) or {}).get(component) is not None

    def complete(row_id: str, component: str) -> bool:
        return available(row_id, component) and costs_by_row[row_id][component]["completeness"] == COMPLETE

    required = math.ceil(ADMISSION_SHARE * len(ranked_ids))
    complete_rows = {component: {row_id for row_id in ranked_ids if complete(row_id, component)} for component in TARGET_COMPONENTS}

    best, feasible = None, 0
    for size in range(len(TARGET_COMPONENTS), 0, -1):
        # combinations() yields subsets in target order, so the first best key is the earliest one.
        for subset in itertools.combinations(TARGET_COMPONENTS, size):
            panel = set(ranked_ids).intersection(*(complete_rows[component] for component in subset))
            if ranked_ids and len(panel) >= required:
                feasible += 1
                if best is None or (size, len(panel)) > best[0]:
                    best = ((size, len(panel)), subset, panel)
    admitted = [component for component in TARGET_COMPONENTS if best and component in best[1]]
    panel = [row_id for row_id in ranked_ids if best and row_id in best[2]]
    return {
        "components": {
            component: {
                "admitted": component in admitted,
                "covered": len(complete_rows[component]),
                "available": sum(1 for row_id in ranked_ids if available(row_id, component)),
                "ranked": len(ranked_ids),
            }
            for component in TARGET_COMPONENTS
        },
        "selectionRule": "maximise components, then panel size, then target order, over subsets with a complete-evidence panel of at least two-thirds",
        "objective": list(best[0]) if best else None,
        "feasibleAlternatives": feasible,
        "admitted": admitted,
        "referencePanel": panel,
        "exactCostPanel": [row_id for row_id in ranked_ids if admitted and all(available(row_id, component) for component in admitted)],
        "matrices": {
            "exactCostAvailable": {row_id: {component: available(row_id, component) for component in TARGET_COMPONENTS} for row_id in ranked_ids},
            "completeCostEvidence": {row_id: {component: complete(row_id, component) for component in TARGET_COMPONENTS} for row_id in ranked_ids},
        },
        "jointCovered": len(panel),
        "ranked": len(ranked_ids),
        "requiredPanelSize": required,
    }


def admitted_components(costs_by_row: dict, ranked_ids: list[str]) -> dict:
    """Per-component admission under the E101/E140 rule."""

    return admission_panel(costs_by_row, ranked_ids)["components"]


def workload_hash(components: list[str]) -> str:
    """A stable identity for a workload: its components in canonical order."""

    canonical = json.dumps(sorted(components), separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()[:16]


def row_cost(costs: dict, admitted: list[str]) -> dict:
    """C_W for one row: the displayed sum, its precision interval, and the eligibility predicates.

    A row missing an admitted component is a subset row (O17): its cost is the sum
    over the components it has, on that subset's own workload identity.
    """

    present = [component for component in admitted if costs.get(component) is not None]
    missing = [component for component in admitted if costs.get(component) is None]
    total = sum(costs[component]["costUsd"] for component in present) if present else None
    half_width = sum(costs[component]["halfWidthUsd"] for component in present)
    incomplete = [component for component in present if costs[component]["completeness"] != COMPLETE]
    return {
        "costUsd": total,
        "lowUsd": None if total is None else total - half_width,
        "highUsd": None if total is None else total + half_width,
        "workload": workload_hash(present) if present else None,
        "components": present,
        "missingComponents": missing,
        "subset": bool(missing),
        "partialComponents": incomplete,
        "fullCost": not missing and not incomplete and bool(present),
    }


def expenditure_shares(costs: dict, components: list[str]) -> tuple[dict, float | None]:
    """Per-component expenditure shares s_e and their concentration HHI (E22)."""

    present = [component for component in components if costs.get(component) is not None]
    total = sum(costs[component]["costUsd"] for component in present)
    if not present or total <= 0:
        return {}, None
    shares = {component: costs[component]["costUsd"] / total for component in present}
    return shares, sum(share * share for share in shares.values())
