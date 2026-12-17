"""Plan pricing for Bug Hunt board rows at site-build time (Advisor points 1-5).

The release context mirrors ``value_v3.assemble`` (release day = the report
window's end, E213; the window and accounting-fault days from the route
registry's evidence policy; AA families from the cohort configurations), and
selection is ``plan_routes.favorable_selection`` (O219) over
``plan_routes.route_candidates`` -- never ``plan_costs.select_best_route``.
Each row gains ``plan`` (or null) and ``planFrontier``; the document gains the
Plan frontier ids and counts. Board rank is unchanged on both bases.
"""

from __future__ import annotations

import re
from datetime import date

from valuerank import plan_routes
from valuerank.bug_hunt_names import BUG_HUNT_NAMES, EFFORTS
from valuerank.value_v3 import configuration_family

_SUFFIX = re.compile(r"-(low|medium|high|xhigh|max)$")


def release_context(routes_doc: dict) -> tuple[date, dict | None, list]:
    """(release day, reporting window, accounting-fault days) as value_v3 reads them."""

    policy = routes_doc.get("evidencePolicy") or {}
    window = policy.get("reportingWindow")
    faults = ((policy.get("reportEligibilityProfile") or {}).get("accountingFaultDays") or [])
    stamp = (window or {}).get("end") or routes_doc.get("asOf")
    return date.fromisoformat(stamp), window, faults


def _slug(name: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return _SUFFIX.sub("", slug)


def _routed_stems(routes: list[dict]) -> set[str]:
    stems = set()
    for route in routes:
        for model_id in route.get("modelIds") or []:
            stems.add(_SUFFIX.sub("", model_id))
    return stems


def _resembles(name: str, stems: set[str]) -> bool:
    """An unmapped board name resembling a routed family: its slug shares the
    routed stem's head (first two dash tokens) or is a prefix of it."""

    slug = _slug(name)
    head = "-".join(slug.split("-")[:2])
    return any(stem == slug or stem.startswith(f"{slug}-") or slug.startswith(f"{stem}-")
               or "-".join(stem.split("-")[:2]) == head for stem in stems)


def _pricing_id(row: dict, base_id: str, cohort_by_family: dict, routed_ids: set[str]) -> tuple[str, str | None, bool]:
    """(pricing model id, configuration effort, exact-effort): the cohort exact
    config when one matches family + effort, else an effort-suffixed route id
    where one exists, else the base id at the board effort (model-level pricing,
    O87/O89; not exact-effort, so the row is flagged effort-invariant)."""

    family, base = BUG_HUNT_NAMES[row["model"]]
    effort = (row.get("effort") or "").casefold() or None
    for config in cohort_by_family.get(family, []):
        if (config.get("effort") or "").casefold() == effort:
            return config["id"], config.get("effort"), True
    if effort in EFFORTS and f"{base}-{effort}" in routed_ids:
        return f"{base}-{effort}", effort, True
    return base, effort, False


def _flags(selected: dict, pricing_id: str, release_day: date, exact: bool = False) -> list[str]:
    route = selected["route"]
    flags = []
    if route.get("ownerMeasurementReportPair"):
        flags.append("owner measurement counted as a concordant report pair (O234)")
    if route.get("scaledFromRouteId"):
        flags.append("scaled at Meta's Muse Code tier ratio (O232)")
    if not exact or pricing_id not in (route.get("modelIds") or []):
        flags.append("effort-invariant allowance (O87/O88)")
    if selected["grade"] == "assumption":
        kind = plan_routes.assumption_kind(route)
        label = plan_routes.OWNER_ASSUMPTIONS[kind][0]
        flags.append(f"owner assumption: {label}")
    if selected["grade"] == "reports" and not route.get("ownerMeasurementReportPair"):
        flags.append("concordant end-user reports")
    if selected["grade"] == "controlled":
        flags.append("controlled measurement")
    if selected.get("expiry") not in (None, "fresh"):
        flags.append(selected["expiry"])
    if selected.get("faultWindow"):
        flags.append("measured inside an acknowledged accounting-fault window (O91, O92)")
    capacity = selected.get("measurementCapacityStatus")
    if capacity and capacity != plan_routes.CAPACITY_ESTABLISHED:
        flags.append(capacity)
    evidence_day = selected.get("evidenceDate")
    if evidence_day and date.fromisoformat(evidence_day) > release_day:
        flags.append(f"dated after the {release_day.isoformat()} cutoff")
    if route.get("sameModelAcrossEfforts"):
        flags.append(plan_routes.CROSS_EFFORT_FLAG)
    return flags


def price_rows(rows: list[dict], routes_doc: dict, configurations: list[dict]) -> list[dict]:
    """Every board row copied with ``plan`` (or null) and ``planFrontier`` attached."""

    release_day, window, faults = release_context(routes_doc)
    routes = routes_doc["routes"]
    routed_ids = {model_id for route in routes for model_id in route.get("modelIds") or []}
    families = {config["id"]: configuration_family(config) for config in configurations}
    cohort_by_family: dict[str, list[dict]] = {}
    for config in configurations:
        cohort_by_family.setdefault(configuration_family(config), []).append(config)
    # Non-cohort pricing ids pool report routes over their family (O87) like cohort configs do.
    for name, (family, base_id) in BUG_HUNT_NAMES.items():
        families.setdefault(base_id, family)
        for effort in EFFORTS:
            families.setdefault(f"{base_id}-{effort}", family)
    stems = _routed_stems(routes)
    cache: dict[tuple[str, str | None], dict | None] = {}
    priced = []
    for row in rows:
        entry = BUG_HUNT_NAMES.get(row["model"])
        if entry is None:
            if _resembles(row["model"], stems):
                raise ValueError(
                    f"{row['model']}: Bug Hunt board name has no entry in the committed name map "
                    f"but resembles a routed family; add it to valuerank/bug_hunt_names.py (Advisor point 4)")
            priced.append({**row, "plan": None, "planFrontier": False})
            continue
        pricing_id, effort, exact = _pricing_id(row, entry[1], cohort_by_family, routed_ids)
        key = (pricing_id, effort)
        if key not in cache:
            selected = plan_routes.favorable_selection(
                plan_routes.route_candidates(pricing_id, effort, routes, release_day, window=window, faults=faults, families=families)
            )["selected"]
            if selected is None:
                cache[key] = None
            else:
                route = selected["route"]
                multiple = plan_routes.comparison_multiple(route)
                cache[key] = {
                    "modelId": pricing_id,
                    "valueMultiple": multiple,
                    "routeId": route.get("routeId", route["id"]).split("#")[0],
                    "planLabel": route.get("planLabel"),
                    "grade": selected["grade"],
                    "flags": _flags(selected, pricing_id, release_day, exact),
                }
        template = cache[key]
        cost = row.get("costUsd")
        if template is None or not cost:
            priced.append({**row, "plan": None, "planFrontier": False})
        else:
            priced.append({**row, "plan": {**template, "costUsd": cost / template["valueMultiple"]}, "planFrontier": False})
    # The Plan frontier: the same dominance rule as the board's cost frontier, on plan cost.
    plan_priced = [row for row in priced if row["plan"] is not None]
    frontier = {
        row["id"] for row in plan_priced
        if not any(other is not row and other["plan"]["costUsd"] <= row["plan"]["costUsd"] and other["total"] >= row["total"]
                   and (other["plan"]["costUsd"] < row["plan"]["costUsd"] or other["total"] > row["total"]) for other in plan_priced)
    }
    for row in priced:
        row["planFrontier"] = row["id"] in frontier
    return priced
