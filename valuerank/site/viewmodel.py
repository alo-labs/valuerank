"""Server-side view models for the multi-page site (docs/site-data-contract.md), methodology v3.

Entry point: ``build_bundle(data: Path = DATA) -> Bundle`` computes every public JSON document once:

* ``bundle.rankings``   -> ``site/data/rankings.json``
* ``bundle.models``     -> ``site/data/models/<slug>.json`` (dict slug -> document)
* ``bundle.plans``      -> ``site/data/plans.json``
* ``bundle.benchmarks`` -> ``site/data/benchmarks.json``
* ``bundle.tb4``        -> ``site/data/benchmarks/terminal-bench-4.json``
* ``bundle.changelog``  -> ``site/data/changelog.json``
* ``bundle.livebench``  -> ``site/data/livebench.json``

Page view-model helpers take the bundle and return the ``page`` mapping for one template:
``index_page``, ``rankings_page``, ``model_page(bundle, slug)``, ``plans_page``, ``benchmarks_page``,
``tb4_page``, ``methodology_page``, ``changelog_page``, ``data_page`` and ``models_page`` (the ``/models/`` index).

Scoring rules (methodology v3; every number comes from the ``v3`` section of ``data/scores.json``)
--------------------------------------------------------------------------------------------------
* ``slug`` is the model id with dots replaced by hyphens (``gpt-6.1-sol`` -> ``gpt-6-1-sol``).
* Value on a basis = ``COST_WEIGHT_PCT``% of the cost score + the rest of the quality score. The cost
  score is log-scaled against frozen anchors; cost is the SDLC basket (AA's published cost to run the
  Intelligence Index SDLC evaluations and, where the ranking admits it, the Coding Agent Index once, USD per basket run), divided on
  the Plan basis by a subscription route's Value Multiple (one row per configuration and plan). Quality is the weighted mean of
  the ranking's benchmark leaves on fixed 0-100 anchors over the leaves observed for the exact configuration; three rankings
  (``quality.TRACKS``, O53, O226) each rank the configurations with their complete leaf set.
* A configuration without a cost score has no value score; ranks are competition ranks (ties share the
  better rank). The site's JavaScript recomputes the same rule when the cost weight moves.
* Historic ranks predate the plan basis; see ``valuerank.site.changelog``.
"""

from __future__ import annotations

import datetime as dt
import json
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from valuerank import basket
from valuerank import plan_routes
from valuerank import positioning
from valuerank import quality as q
from valuerank import value_v3
from valuerank.paths import DATA
from valuerank.plan_allowances import allowance_range, class_label, load_allowance_measurements, ranked_route_ids, ranked_rows_sentence, route_ids_for_plan
from valuerank.plan_costs import COST_WEIGHT_PCT
from valuerank.publication import AA_METHODOLOGY_URL, BENCHMARK_URLS, model_inclusion, plan_evidence_label
from valuerank.release import DATE, VERSION
from valuerank import exact_match
from valuerank import leaf_names
from valuerank.bug_hunt_names import TERMINAL_BENCH_NAMES
from valuerank.site import evidence
from valuerank.site import planpricing
from valuerank.site.changelog import build_changelog, model_history
from valuerank.value_v3 import configurations_from_scores
from valuerank.site.picks import build_picks

BASES = {
    "api": {
        "label": "API ranking",
        "costLabel": "API cost",
        "costUnit": "USD per basket run",
        "description": "AA's published cost to run the SDLC basket once at API rates: seven Intelligence Index SDLC evaluations, plus the Coding Agent Index where the ranking admits it.",
        "pickLabel": "Best at API rates",
        "pickPhrase": "at API rates",
    },
    "plan": {
        "label": "Plan ranking",
        "costLabel": "Plan cost",
        "costUnit": "USD per basket run",
        "description": "The basket's API cost divided by a subscription route's Value Multiple at full utilisation, one row per configuration, on its most favorable plan (O48, O219); a configuration with no eligible route is not ranked on this basis (O224).",
        "pickLabel": "Best on a subscription",
        "pickPhrase": "on a subscription",
    },
}
# Quality groups (valuerank.quality) shown under the site's category keys, which the chart palette uses.
GROUP_CATEGORY = {"swe": "code", "professional": "prod", "reliability": "rely", "knowledge": "intel"}
CATEGORIES = {
    "cost": "Cost",
    "code": "Software engineering",
    "prod": "Professional work",
    "rely": "Reliability",
    "intel": "Knowledge and science",
}
COST_KEY = "costComposite"
TIERS = ((15, "Budget"), (22, "Near-Budget"), (35, "Mid-Range"), (55, "Premium"))
LEAF_INFO = {
    "deepswe": {"unit": "% pass@1", "url": BENCHMARK_URLS["DeepSWE pass@1"]},
    "bugHunt": {"unit": "bugs fixed (planted plus unplanted; scored as % of the board's best planted plus best unplanted, O163, O170)", "url": BENCHMARK_URLS["Bug Hunt Bench"]},
    "frontierCode": {"unit": "AA score (0-1)", "url": BENCHMARK_URLS["FrontierCode 2.0"]},
    "terminalBench": {"unit": "% resolved", "url": BENCHMARK_URLS["Terminal-Bench 4.1"]},
    "gdpval": {"unit": "Elo", "url": BENCHMARK_URLS["GDPval-AA v2.1"]},
    "gdpPdf": {"unit": "share of tasks fully passed (0-1)", "url": BENCHMARK_URLS["GDP.pdf"]},
    "automationBench": {"unit": "AA score (0-1)", "url": BENCHMARK_URLS["AutomationBench-AA"]},
    "omniscience": {"unit": "AA Omniscience Index (-100 to 100)", "url": BENCHMARK_URLS["AA-Omniscience Accuracy"]},
    "lcr": {"unit": "accuracy (0-1)", "url": BENCHMARK_URLS["AA-LCR v1.1"]},
    # O136: the AA Intelligence Index v5 successors. E367: FrontierPhysics succeeds CritPt v2 (hard).
    "hle": {"unit": "accuracy (0-1)", "url": BENCHMARK_URLS["HLE-Diamond"]},
    "tbScience": {"unit": "% resolved (0-1)", "url": BENCHMARK_URLS["Terminal-Bench-Science"]},
    "frontierPhysics": {"unit": "score (0-1)", "url": BENCHMARK_URLS["FrontierPhysics"]},
    # O53-O55: the leaves the two rankings add.
    "vibeCode": {"unit": "% of test workflows passed", "url": "https://www.vals.ai/benchmarks/vibe-code"},
    "codeMigration": {"unit": "% of hidden tests passed", "url": "https://www.vals.ai/benchmarks/code-migration-v1-1"},
    "livebench2Overall": {"unit": "LiveBench's weighted Overall of seven category scores (0-100)", "url": "https://livebench.ai/new"},
    "aiCodingDaily": {"unit": "points of 80", "url": "https://aicodingdaily.com/leaderboard"},  # O236
    # O230, O231 (2026-12-08).
    "vulcanBench": {"unit": "combined score (0-100)", "url": "https://vulcanbench.com/leaderboard.html"},
    "argoBench": {"unit": "mean task score (0-100)", "url": "https://argo-bench.com/#leaderboard"},
}
# Public source names (the engine's provenance strings are internal and stay in scores.json).
AA_SOURCE = "Artificial Analysis model page (Intelligence Index v5.1.1)"
SOURCE_NAMES = {
    "deepswe": "AA Coding Agent Index (DeepSWE v1.1)",
    "bugHunt": "Bug Hunt Bench published runs",
    "terminalBench": "Artificial Analysis Terminal-Bench 4.1 run (mini-SWE-agent)",
}
TB_GAP_SOURCE = "tbench.ai Terminal-Bench 4.1 leaderboard (gap fill, O37)"
LEAF_NOTES = {
    "gdpval": "Scored with AA's integration transform, (Elo - 500) / 2000, on the Elo AA's model page displays at the capture (O70).",
    "omniscience": "Scored as AA's Omniscience Index I (correct minus incorrect over all questions), z = (I + 100) / 2 (owner decision O28).",
    "bugHunt": "Mean bugs fixed over the owner's published runs for the exact model, effort and harness.",
    "terminalBench": "AA's own run on one harness (mini-SWE-agent) since O37; tbench.ai rows fill a gap and are compared with it as a diagnostic.",
    "vibeCode": "Vals AI's run on one harness (OpenHands) at each vendor's top effort; Vals' published standard error is the sampling noise.",
    "codeMigration": "Vals AI's run on one harness (Pi) at each vendor's top effort; Vals' published standard error is the sampling noise.",
    "livebench2Overall": "LiveBench 2.0's own run at each model's top effort (release 2026-11-06, O211); Overall is LiveBench's weighted mean of its seven categories (Long Agentic 2, Coding 1.5, Design 1.5, the others 1), as LiveBench computes it.",
    "aiCodingDaily": "Laravel, React-TS and Python quality, edge-case testing and Improve-Speed (80 points, O236); the board's sixth project column and the consistency penalty are excluded (O236). The harness is chosen per model by AI Coding Daily.",
    "vulcanBench": "VulcanBench Frontier v4's combined score over 23 coding tasks (50% functional correctness by hidden tests, 33% code quality judged by a model panel, 8.5% lint and complexity, 8.5% security), each cohort model in its vendor's own agent CLI; the v4 board was archived on 2026-12-05 with every column as published (O230). The score is the board's headline, over the tasks a row was judged on. Its published standard error is the sampling noise.",
    "argoBench": "Argo-Bench v1.4.3's mean task score out of 100 over 210 enterprise data-science and analytics tasks, graded against a simulation's hidden state, with every model at low to extra-high effort; it measures business decisions from data, not code, and counts as general professional work (O231).",
}
# v3 Plan evidence grades shown with the site's grade vocabulary (controlled measurements are measured).
ROUTE_GRADES = {"controlled": "measured", "reports": "estimate", "assumption": "assumption", "diagnostic": "assumption"}
SCENARIO_STRATUM = "S1"  # the full-composite stream that authorises scenario labels (E100)


@dataclass
class Bundle:
    """Every public document, computed once from one ``data`` directory."""

    data: Path
    rankings: dict
    models: dict[str, dict]
    plans: dict
    benchmarks: dict
    tb4: dict
    changelog: dict
    livebench: dict
    extras: dict = field(default_factory=dict)


# --- helpers ---------------------------------------------------------------------------------


def slugify(model_id: str) -> str:
    return model_id.replace(".", "-")


def competition_ranks(values: dict) -> dict:
    """1 = highest; equal values share the better rank; entries without a value are skipped."""

    scored = {key: value for key, value in values.items() if value is not None}
    return {key: 1 + sum(1 for other in scored.values() if other > value) for key, value in scored.items()}


def _tier(cost_score: float | None) -> str | None:
    if cost_score is None:
        return None
    penalty = 100 - cost_score
    return next((name for limit, name in TIERS if penalty <= limit), "Expensive")


def _load(data: Path) -> dict[str, Any]:
    def read(name: str):
        return json.loads((data / name).read_text())

    return {
        "scores": read("scores.json"),
        "history": read("ranking_history_v1.5.json"),
        "report": read("aa_reconciliation_report.json"),
        "tb4": read("tb4.json"),
        "livebench": read("livebench.json"),
        "deepswe": read("aa_deepswe.json"),
        "bugHunt": read("bug_hunt.json"),
        "routes": read("plan_cost_routes.json"),
        "allowances": load_allowance_measurements(data / "plan_allowance_measurements.json"),
        "sweTracks": read("swe_tracks.json"),
        # O41: the AA page metrics build_scores reads, for a listed model's leaves (frontierCode
        # in particular is absent from scores.json models[]).
        "aaMetrics": read("aa_metrics.json"),
        "leafEvidence": read("leaf_evidence.json"),
    }


def dimensions() -> list[dict]:
    """The value's dimensions: the cost score (fixed share) and the ten quality leaves."""

    quality_share = (100.0 - COST_WEIGHT_PCT) / 100.0
    rows = [{
        "key": COST_KEY, "label": "Cost", "fullLabel": "Cost (selected basis)", "category": "cost",
        "weightPct": COST_WEIGHT_PCT, "priority": None, "higherBetter": True, "sourceUrl": None,
    }]
    for leaf in q.LEAVES:
        rows.append({
            "key": leaf.key, "label": leaf.label, "fullLabel": leaf.label, "category": GROUP_CATEGORY[leaf.group],
            "weightPct": round(quality_share * leaf.weight, 4), "priority": leaf.weight, "higherBetter": True,
            "sourceUrl": LEAF_INFO[leaf.key]["url"],
        })
    return rows


def _range_fields(route: dict) -> dict:
    """The recorded E74 range of a route, present only when one is recorded, so a listed central multiple can be labelled."""

    return {key: route[key] for key in ("valueMultipleLower", "valueMultipleUpper") if key in route}


def _route_view(route: dict | None, grade: str | None = None, scored_multiple: float | None = None) -> dict | None:
    """``scored_multiple`` is the multiple the row's Plan cost was divided by (the plan row's own ``multiple``): it differs
    from the registry route's comparison multiple when the selected candidate is a pooled report group (``#m1``)."""

    if route is None:
        return None
    return {
        "id": route["id"],
        "planLabel": route.get("planLabel"),
        "planFeeUsd": route.get("planPriceUsd"),
        "valueMultiple": route["valueMultiple"],
        # E74: the multiple the Plan cost is scored at (the lower bound when a range is recorded), and that range.
        "comparisonMultiple": scored_multiple if scored_multiple is not None else plan_routes.comparison_multiple(route),
        "valueMultipleLower": route.get("valueMultipleLower"),
        "valueMultipleUpper": route.get("valueMultipleUpper"),
        # O97: a same-model route following its donor's replacing report pair is graded as that pair.
        "grade": ROUTE_GRADES[grade] if grade else evidence.route_grade("user_reported_projection" if route.get("followsReportPair") else route.get("evidenceClass"),
                                                                       bool(route.get("sameModelAcrossEfforts"))),
        # I71: which owner assumption an assumption-graded route is, named from the one registry.
        "assumptionKind": plan_routes.assumption_kind(route) if grade == "assumption" else None,
        "evidenceLabel": plan_evidence_label(route),
        "sourceModel": route.get("sourceModel"),
        "sourceUrl": route.get("sourceUrl"),
        "sourceDate": route.get("sourcePublicationDate"),
    }


# O227, E361: a leaf read from a benchmark owner's published note, not a board row, says so on the model page.
SITE_NOTE_TEXT = "A site note, not a board row: the benchmark's owner published this value in a note, with no category scores (O227, E361)."


def _row_flags(row: dict) -> list[str]:
    """Plain-language flags for one v3 row, in a fixed order."""

    flags = []
    if row["api"]["costUsd"] is None:
        flags.append("No cost: AA publishes no cost for this configuration, so it has no value score and no rank")
    elif row["cost"]["subset"]:
        flags.append("Subset cost: scored on its own workload; cross-workload ordering not identified")
    claimed = [q.LEAF_BY_KEY[key].label for key, leaf in row["quality"].get("leaves", {}).items() if leaf.get("sourceType") == "model_provider_claim"]
    if claimed:
        flags.append("Provider-claimed leaf: " + ", ".join(claimed) + " is the model provider's own result; competes but earns no interval label")
    noted = [q.LEAF_BY_KEY[key].label for key, leaf in row["quality"].get("leaves", {}).items() if leaf.get("recordType") == "siteNote"]
    if noted:
        flags.append("Site-note leaf: " + ", ".join(noted) + " is a value the benchmark's owner published in a note, with no board row or category scores (O227, E361)")
    if row["quality"]["provisional"]:
        flags.append("Provisional quality: " + "; ".join(row["quality"]["provisionalReasons"]))
    if row["cost"]["partialComponents"]:
        flags.append("Partial cost component: AA marks tasks missing or declined")
    if row.get("aaCostCaveat"):
        flags.append("AA cost caveat: " + row["aaCostCaveat"])
    return flags


def pareto_set(rows: list[dict], workload: str, basis: str) -> set:
    """Point-estimate Pareto set on one basis: main-workload rows no other row beats on both cost and quality.

    Subset-cost rows sit on another workload, so their ordering against these rows is not identified (O17).
    """

    key = "api" if basis == "api" else "planScore"
    points = {
        row["id"]: (row[key]["costUsd"], row["quality"]["displayed"])
        for row in rows
        if row["cost"]["workload"] == workload and row[key]["costUsd"] is not None and row["quality"]["displayed"] is not None
    }
    return {
        row_id for row_id, (cost, quality) in points.items()
        if not any(c <= cost and qv >= quality and (c < cost or qv > quality) for other, (c, qv) in points.items() if other != row_id)
    }


def _scenario_view(v3: dict) -> dict:
    """S1 core shares per basis and row (rank 1, top 3, frontier), when the scenario outputs are current."""

    scenarios = v3.get("scenarios") or {}
    result = {"api": {}, "plan": {}}
    if scenarios.get("status") != "current":
        return result
    for basis in result:
        for run in scenarios["results"][basis]:
            if run["stratum"] == SCENARIO_STRATUM and not run["alternative"]:
                result[basis] = {row_id: {key: shares[key]["share"] for key in ("top1", "top3", "frontier")} for row_id, shares in run["rows"].items()}
    return result


# --- bundle ----------------------------------------------------------------------------------


FRONTIER_TIER_KEYS = ("aaFrontierTier", "aaFrontierConfiguration", "aaFrontierIntelligenceGap", "aaFrontierFootnote")


def leaf_label(key: str) -> str:
    """The display label of a leaf key, in the active ranking's leaves first, then any ranking's (one mapping for the tables and the model page)."""

    return q.LEAF_BY_KEY[key].label if key in q.LEAF_BY_KEY else q.ALL_LEAVES[key].label


def listed_coverage(listed_entry: dict) -> dict:
    """O41: the coverage object of a listed-but-not-ranked model, from its ranking's ``listedIndicative`` entry."""

    return {
        "pct": round(100.0 * listed_entry["coverage"], 2),
        "costAvailable": listed_entry["api"].get("costUsd") is not None,
        "missing": [leaf_label(key) for key in listed_entry.get("missing") or []],
        "provisional": None,
        "provisionalReasons": [],
    }


def _entry(source: dict, row: dict | None, quality_ranks: dict, frontier: dict, shares: dict, routes: dict, pareto: dict) -> dict:
    """One ``rankings.json`` model entry (v3 values for ranked rows; nulls for unranked roster rows)."""

    model_id = source["id"]
    base = {
        "slug": slugify(model_id),
        "name": source["name"],
        "shortName": source["shortName"],
        "developer": source["developer"],
        "aaUrl": source["aaUrl"],
        "aaVariant": source.get("aaVariant"),
        "rankingEligible": row is not None,
        "exclusionReasons": list(source.get("rankingExclusionReasons") or []),
        "intelligenceIndex": {"value": source.get("intelligenceIndex"), "status": source.get("intelligenceIndexStatus")},
        "speed": source.get("speed"),
        **{key: source.get(key) for key in FRONTIER_TIER_KEYS},
    }
    if row is None:
        return {
            **base,
            "rank": {"api": None, "plan": None},
            "overall": {"api": None, "plan": None},
            "quality": None,
            "qualityRank": None,
            "dims": {COST_KEY: None, **{leaf.key: None for leaf in q.LEAVES}},
            "costDims": {"api": None, "plan": None},
            "raw": {leaf.key: None for leaf in q.LEAVES},
            "coverage": {"pct": 0.0, "costAvailable": False, "missing": [leaf.label for leaf in q.LEAVES], "provisional": None, "provisionalReasons": []},
            "cost": {"apiUsd": None, "planUsd": None, "notRanked": None, "route": None, "subset": None, "partialComponents": [], "workload": None, "planFlags": []},
            "grade": "missing",
            "pareto": {"api": False, "plan": False},
            "frontierStatus": {"api": None, "plan": None},
            "scenario": {"api": None, "plan": None},
            "flags": [],
            "tier": None,
        }
    leaves = row["quality"]["leaves"]
    audit = {item["leaf"]: item for item in row["quality"]["clipAudit"]}
    plan = row["plan"]
    route = routes.get((plan.get("routeId") or "").split("#")[0])
    cost_available = row["api"]["costScore"] is not None
    api_frontier = frontier.get(model_id)
    return {
        **base,
        "rank": {"api": row["api"]["rank"], "plan": row["planScore"]["rank"]},
        # O184: a subset-workload row has no cross-workload rank; its within-workload rank and note travel with it.
        "rankWithinWorkload": {"api": row["api"].get("rankWithinWorkload"), "plan": row["planScore"].get("rankWithinWorkload")},
        "rankNote": row["api"].get("rankNote"),
        "overall": {"api": row["api"]["value"], "plan": row["planScore"]["value"]},
        "quality": row["quality"]["displayed"],
        "qualityRank": quality_ranks.get(model_id),
        "dims": {COST_KEY: None, **{leaf.key: (leaves[leaf.key]["z"] if leaf.key in leaves else None) for leaf in q.LEAVES}},
        "costDims": {"api": row["api"]["costScore"], "plan": row["planScore"]["costScore"]},
        "raw": {leaf.key: (audit[leaf.key]["raw"] if leaf.key in audit else None) for leaf in q.LEAVES},
        "coverage": {
            "pct": round(100.0 * row["quality"]["coverage"], 2),
            "costAvailable": cost_available,
            "missing": [leaf.label for leaf in q.LEAVES if leaf.key not in leaves],
            "provisional": row["quality"]["provisional"],
            "provisionalReasons": row["quality"]["provisionalReasons"],
        },
        "cost": {
            "apiUsd": row["api"]["costUsd"],
            "planUsd": row["planScore"]["costUsd"],
            "notRanked": plan.get("notRanked"),
            "route": _route_view(route, plan.get("grade"), plan.get("multiple")),
            "subset": row["cost"]["subset"],
            "partialComponents": row["cost"]["partialComponents"],
            "workload": row["cost"]["workload"],
            "planFlags": plan["flags"],
        },
        # Every scored value is an owner or AA measurement (provider claims never enter); Plan routes grade separately.
        "grade": "measured" if leaves else "missing",
        "pareto": {basis: model_id in pareto[basis] for basis in BASES},
        # O94/E183: a blocker carries only the reason it earns no interval label.
        "frontierStatus": {"api": ({"definite": api_frontier["definite"], "possible": api_frontier["possible"]} if "possible" in api_frontier
                                   else {"withheld": api_frontier.get("status")}) if api_frontier else None, "plan": None},
        # O48: the Plan shares are those of the configuration's own plan row (its selected route).
        "scenario": {"api": shares["api"].get(model_id), "plan": shares["plan"].get(row.get("planRowId"))},
        "flags": _row_flags(row),
        "tier": _tier(row["planScore"]["costScore"]),
    }


# O53/O226: the site path of each ranking; the ValueRank ranking leads at /rankings/, and the common-leaf ranking's old path
# redirects to it (site/build.py REDIRECTS). The Frontier Leaders ranking moved from /rankings/ to its own path.
TRACK_PATHS = {"common": "/rankings/", "max": "/rankings/frontier-leaders/", "aicd": "/rankings/ai-coding-daily/"}
def _series(values):
    """``a``, ``a and b``, ``a, b and c`` (the emitter's series, for the leads' board lists)."""

    return " and ".join([", ".join(values[:-1]), values[-1]]) if len(values) > 1 else "none" if not values else values[0]


def _added_names(track: str) -> str:
    return _series([leaf_names.prose_name(key) for key in leaf_names.added_boards(track)])


# A-ROOTCAUSE-r249 item 4: the leads name each ranking's added non-AA boards from TRACKS plus the
# registry (common: Bug Hunt and VulcanBench; max adds LiveBench 2.0 Overall; aicd adds AI Coding
# Daily and Argo-Bench), never retyped, so a new leaf cannot be left out.
def _common_non_aa_names() -> str:
    names = [leaf_names.prose_name(key) for key in leaf_names.board_keys_in_track_order(
        leaf.key for leaf in q.TRACKS[q.DEFAULT_TRACK] if leaf.source != "aa")]
    return _series(names)


TRACK_LEADS = {
    "common": (f"Every configuration with Artificial Analysis' leaves, {_common_non_aa_names()}, at any effort, scored on the benchmarks the other two"
               " rankings share, so cheap efforts are ranked beside top ones."),
    "max": (f"The configurations LiveBench 2.0 has run, normally one per model family at its top effort (Claude Fable 5.2 twice: its xhigh board row and its max-effort value from LiveBench's notes, O227), scored on the shared benchmarks (Artificial Analysis' leaves, {_common_non_aa_names()}) plus LiveBench 2.0 Overall."),
    "aicd": f"The configurations AI Coding Daily has tested, mostly at high and medium effort, scored on the shared benchmarks plus {_added_names('aicd')}.",
}


# The Bug Hunt ranking (owner request, 2026-12-04): the whole live Bug Hunt Bench board rescored as planted plus unplanted
# bugs fixed (O163), a fourth home page tab after the three ValueRank rankings. It replaces the one-off /bughunt/ page.
BUG_HUNT_PATH = "/rankings/bug-hunt/"
BUG_HUNT_LEAD = ("Every live Bug Hunt Bench row, any model, harness and effort, ranked on bugs fixed: the planted bugs plus the"
                 " genuine unplanted bugs it fixed, counted equally as in the Bug Hunt leaf (O163). It ranks the board itself, with"
                 " no value score; cost is the board's own figure per run.")
BUG_HUNT_COST_KINDS = {
    "list": "List-rate estimate", "bill": "Billed", "floor": "Lower bound (floor)", "free": "Served free", "unknown": "Cost not published",
}


def bug_hunt_view(board: dict, routes_doc: dict, configurations: list[dict]) -> dict:
    """The Bug Hunt ranking's page and tab document: the rescored board (``data/bug_hunt_board.json``) with its labels.

    Rows carry their Plan pricing (``plan`` or null, ``planFrontier``) computed here at site-build time from the
    route registry (Advisor point 1); the board document itself is unchanged and rank is the board's on both bases.
    """

    rows = planpricing.price_rows(board["rows"], routes_doc, configurations)
    priced = [row for row in rows if (row["costUsd"] or 0) > 0]
    plan_priced = [row for row in priced if row["plan"] is not None]
    return {
        **board,
        "rows": rows,
        "short": "Bug Hunt", "label": "Bug Hunt ranking", "lead": BUG_HUNT_LEAD, "href": BUG_HUNT_PATH,
        "costKindLabels": BUG_HUNT_COST_KINDS,
        "unpricedRows": [row["id"] for row in board["rows"] if not (row["costUsd"] or 0) > 0],
        "planPricedRows": len(plan_priced),
        "pricedBasisRows": len(priced),
        "planFrontier": [row["id"] for row in plan_priced if row["planFrontier"]],
        "planFrontierRows": sum(1 for row in plan_priced if row["planFrontier"]),
    }


def build_bundle(data: Path = DATA, track: str | None = None) -> Bundle:
    """The site bundle. With no track, the leading ranking's bundle, carrying every other ranking in ``extras["tracks"]``;
    a configuration ranked only in another ranking takes its model page from that ranking (O53)."""

    if track is not None:
        with q.active_track(track):
            return _track_bundle(data, track)
    primary = build_bundle(data, q.DEFAULT_TRACK)
    others = {other: build_bundle(data, other) for other in q.TRACKS if other != q.DEFAULT_TRACK}
    primary.extras["tracks"] = others
    primary.extras["bugHunt"] = bug_hunt_view(json.loads((data / "bug_hunt_board.json").read_text()),
                                           json.loads((data / "plan_cost_routes.json").read_text()),
                                           configurations_from_scores(json.loads((data / "scores.json").read_text())))
    for slug, doc in primary.models.items():
        home = q.DEFAULT_TRACK
        if not doc["summary"]["rankingEligible"]:
            # O53: a configuration the ValueRank ranking does not rank takes its page from the first ranking that does.
            home = next((other for other, bundle in others.items() if bundle.models[slug]["summary"]["rankingEligible"]), q.DEFAULT_TRACK)
        if home != q.DEFAULT_TRACK:
            primary.models[slug] = others[home].models[slug]
        bundles = {q.DEFAULT_TRACK: primary, **others}
        primary.models[slug]["rankings"] = [
            {"track": key, "label": q.TRACK_LABELS[key], "href": TRACK_PATHS[key], "shown": key == home,
             "rankingEligible": entry["rankingEligible"], "rank": entry["rank"], "overall": entry["overall"]}
            for key, bundle in bundles.items() for entry in bundle.rankings["models"] if entry["slug"] == slug
        ]
    return primary


def _track_bundle(data: Path, track: str) -> Bundle:
    inputs = _load(data)
    scores = inputs["scores"]
    v3 = scores["v3"] if track == q.DEFAULT_TRACK else scores["v3Tracks"][track]
    roster = scores["models"]
    slugs = [slugify(source["id"]) for source in roster]
    if len(set(slugs)) != len(slugs):
        raise ValueError("duplicate model slug in data/scores.json")
    rows = {row["id"]: row for row in v3["rows"]}
    if not rows:
        raise ValueError("no ranked models in the v3 section of data/scores.json")
    names = {source["id"]: source["name"] for source in roster}
    quality_ranks = competition_ranks({row_id: row["quality"]["displayed"] for row_id, row in rows.items()})
    api_intervals = v3["intervals"]["api"]
    frontier = api_intervals.get("frontier") or {}
    shares = _scenario_view(v3)
    routes = {route["id"]: route for route in inputs["routes"]["routes"]}
    ranks = {basis: {row_id: row[key]["rank"] for row_id, row in rows.items()} for basis, key in (("api", "api"), ("plan", "planScore"))}

    pareto = {basis: pareto_set(v3["rows"], v3["mainWorkload"], basis) for basis in BASES}
    entries = {slugify(source["id"]): _entry(source, rows.get(source["id"]), quality_ranks, frontier, shares, routes, pareto) for source in roster}
    # O41: a listed model (no row here) in this ranking's own listedIndicative shows that indicative coverage, not 0% / every leaf
    # missing; rank, overall and grade stay unranked.
    listed = {item["id"]: item for item in v3.get("listedIndicative") or []}
    for source in roster:
        if source["id"] not in rows and source["id"] in listed:
            entries[slugify(source["id"])]["coverage"] = listed_coverage(listed[source["id"]])
    # O53: a configuration ranked only in another ranking says which leaves this ranking lacks and where it is ranked.
    missing = {item["id"]: item["missing"] for item in v3.get("incompleteEvidence", [])}
    for source in roster:
        entry = entries[slugify(source["id"])]
        if not entry["rankingEligible"] and source.get("rankingEligible") and source["id"] in missing:
            elsewhere = [q.TRACK_NAMES[key] for key, ranked in (source.get("rankings") or {}).items() if ranked and key != track]
            entry["exclusionReasons"] = [f"Not in the {q.TRACK_NAMES[track]}: no " + ", ".join(q.ALL_LEAVES[key].label for key in missing[source["id"]])
                                         + (f"; ranked in the {', '.join(elsewhere)}" if elsewhere else "")]
    # O42: the band of rank positions each ranked row cannot be separated from under benchmark sampling noise.
    bands = {basis: v3["diagnostics"]["rankSeparability"][basis]["bands"] for basis in BASES}
    transferred = set(v3["diagnostics"]["rankSeparability"]["planAssumedRouteRows"])
    for source in roster:
        plan_row = (rows.get(source["id"]) or {}).get("planRowId")
        entries[slugify(source["id"])]["band"] = {"api": bands["api"].get(source["id"]), "plan": bands["plan"].get(plan_row)}
        # I28: a Plan band on an owner-named transfer excludes the transfer's error.
        entries[slugify(source["id"])]["bandExcludesTransfer"] = plan_row in transferred
    # O184: ranked rows first, then a ranking's subset-workload rows (ranked only within their workload), then rows ranked on the
    # API basis only because they have no Plan route (O224, by API rank), then the rest.
    ordered = sorted(entries.values(), key=lambda entry: (entry["rank"]["plan"] is None, not entry.get("rankNote"), entry["rank"]["api"] is None,
                                                          entry["rank"]["plan"] or 0, entry["rank"]["api"] or 0, entry["name"]))
    plan_models = _plan_models(v3, entries, routes, shares, bands, transferred)
    rankings = {
        "track": {"key": track, "label": q.TRACK_LABELS[track], "href": TRACK_PATHS[track]},
        "version": VERSION,
        "publishDate": DATE,
        "observedAt": scores["observedAt"],
        "methodologyVersion": v3["methodologyVersion"],
        "basketVersion": v3["basketVersion"],
        "bases": BASES,
        "defaultBasis": "plan",
        "costWeightPct": COST_WEIGHT_PCT,
        "exchangeRate": {basis: {k: v3["exchangeRate"][basis][k] for k in ("valuePointsPerCostDoubling", "qualityPointsPerCostDoubling", "anchorRatio")} for basis in BASES},
        "planExploratory": v3["identificationYield"]["exploratory"],
        "modelInclusion": model_inclusion(scores.get("frontierSelection"), roster),
        "dimensions": dimensions(),
        "categories": CATEGORIES,
        "models": ordered,
        "planModels": plan_models,
        "picks": {basis: build_picks(ordered, basis, BASES) for basis in BASES},
    }
    current = {
        "version": VERSION,
        "dateIso": dt.datetime.strptime(DATE, "%B %d, %Y").date().isoformat(),
        "dateHuman": DATE,
        "modelCount": len(rows),
        "dimensionCount": len(rankings["dimensions"]),
        "ranks": {row_id: {basis: ranks[basis][row_id] for basis in BASES} for row_id in rows},
    }
    bundle = Bundle(
        data=data,
        extras={"method": _method_summary(v3, names)},
        rankings=rankings,
        models={},
        plans=_plans(inputs, entries, v3),
        benchmarks=_benchmarks(inputs, v3),
        tb4=_tb4(inputs, roster, configurations_from_scores(scores)),
        changelog=build_changelog(inputs["history"], current, names),
        livebench=_livebench(inputs),
    )
    bundle.models = {
        slugify(source["id"]): _model_doc(source, entries[slugify(source["id"])], rows.get(source["id"]), inputs, current, v3)
        for source in roster
    }
    return bundle


def _plan_models(v3: dict, entries: dict, routes: dict, shares: dict, bands: dict, transferred: set) -> list[dict]:
    """O48: the Plan-basis table, one entry per configuration and plan (``key`` is unique; ``slug`` still links the
    model page), followed by the roster rows that have no ranked configuration."""

    result = []
    for item in v3["planRows"]:
        entry = entries[slugify(item["configurationId"])]
        result.append({
            **entry,
            # A DOM id and CSS selector token: the plan row id's "@" becomes "--".
            "key": slugify(item["id"]).replace("@", "--"),
            "name": f"{entry['name']} · {item['plan']}",
            "planRow": {"plan": item["plan"], "routeId": item["routeId"], "multiple": item["multiple"], "representative": item["representative"]},
            "rank": {**entry["rank"], "plan": item["rank"]},
            "overall": {**entry["overall"], "plan": item["value"]},
            "costDims": {**entry["costDims"], "plan": item["costScore"]},
            "cost": {**entry["cost"], "planUsd": item["costUsd"], "notRanked": None, "route": _route_view(routes.get(item["routeId"] or ""), item["grade"], item["multiple"]),
                     "planFlags": item["flags"]},
            "band": {**entry["band"], "plan": bands["plan"].get(item["id"])},
            "bandExcludesTransfer": item["id"] in transferred,
            "scenario": {**entry["scenario"], "plan": shares["plan"].get(item["id"])},
            "tier": _tier(item["costScore"]),
        })
    ranked = {item["configurationId"] for item in v3["planRows"]}
    result += [entry for entry in entries.values() if entry["slug"] not in {slugify(row_id) for row_id in ranked}]
    return sorted(result, key=lambda entry: (entry["rank"]["plan"] is None, entry["rank"]["api"] is None, entry["rank"]["plan"] or 0,
                                             entry["rank"]["api"] or 0, entry["name"]))


def _method_summary(v3: dict, names: dict) -> dict:
    """The methodology facts the pages quote: cost label, basket, anchors, exchange rate, streams and the bar."""

    main = v3["mainWorkload"]
    admission = v3["admission"]
    scenarios = v3.get("scenarios") or {}
    bar = (v3["barPolicy"]["bars"] or [None])[0]
    return {
        "methodologyVersion": v3["methodologyVersion"],
        "costLabel": v3["costBoundary"]["label"],
        "basket": {
            "version": v3["basketVersion"],
            "admitted": [{"key": key, "label": basket.COMPONENT_LABELS.get(key, key)} for key in admission["admitted"]],
            "pending": [{"key": key, "label": basket.COMPONENT_LABELS.get(key, key)} for key, item in admission["components"].items() if not item["admitted"]],
        },
        "anchorVersion": v3["anchorVersion"],
        "anchors": {basis: {key: v3["workloads"][main]["anchors"][basis][key] for key in ("low", "high")} for basis in BASES},
        "exchangeRate": v3["exchangeRate"],
        "planExploratory": v3["identificationYield"]["exploratory"],
        # E196: the nominal 25% next to cost's share of the variance in value on the common panel (E189).
        "costVarianceShare": {basis: (v3["costInfluence"][basis]["commonWorkload"]["varianceAllocation"] or {}).get("cost") for basis in BASES},
        "streamDescriptions": scenarios.get("streamDescriptions", {}),
        "notQuantified": scenarios.get("notQuantified", []),
        # E192: the bar is a frozen quality level; the configuration at the median is named for audit only.
        "barLevel": f"quality {bar['level']:.1f} (the displayed quality of {names.get(bar['levelConfiguration'], bar['levelConfiguration'])} at freeze)" if bar else None,
        "barPolicy": f"lower median of {v3['barPolicy']['populationRule']}",
        # O34: the other ladder levels (lower and upper quartile), each a frozen quality level.
        "barLadder": [f"quality {item['level']:.1f}" for item in v3["barPolicy"]["bars"][1:]],
    }


# --- per-model documents --------------------------------------------------------------------


def _listed_leaf_evidence(source: dict, inputs: dict, v3: dict) -> dict:
    """O41: the observed leaves of a listed-but-not-ranked model, read exactly as the score build
    read them (valuerank.value_v3.leaf_evidence over the AA metrics page), so the model page shows
    the same values the indicative quality was renormalised from. Ranked rows never use this:
    their leaves come from the v3 row byte-for-byte."""

    metrics = (inputs.get("aaMetrics") or {}).get("models", {}).get(source["id"], {}).get("metrics", {})
    accuracy, non_hallucination = metrics.get("omniAccuracy"), metrics.get("omniNonHallucination")
    hallucination = 1.0 - non_hallucination if non_hallucination is not None else None
    page = {
        "slug": source.get("aaSlug"),
        "frontiercode20": metrics.get("frontierCode20", metrics.get("frontiercode20")),
        "terminalBench41": metrics.get("terminalBenchV41"),
        "gdpPdfAllPass": metrics.get("gdpPdfAllPass"),
        "automationbenchPartialScore": metrics.get("automationBenchAA"),
        "hleDiamond": metrics.get("hleDiamond"),
        "terminalBenchScience": metrics.get("terminalBenchScience"),
        "frontierphysics": metrics.get("frontierPhysics"),
        "omniscience": q.omniscience_index_from_rates(accuracy, hallucination)
        if accuracy is not None and (hallucination is not None or accuracy == 1.0) else None,
        "omniscienceAccuracy": accuracy,
        "omniscienceHallucinationRate": hallucination,
    }
    documents = {"leafEvidence": inputs.get("leafEvidence") or {}, "tb4": inputs["tb4"], "sweTracks": inputs["sweTracks"]}
    bug_hunt = {item["modelId"]: item for item in inputs["bugHunt"].get("models", [])}.get(source["id"])
    scale = v3.get("bugHuntScale")
    if scale:
        q.BUG_HUNT_SCALE.update(scale)
    return value_v3.leaf_evidence(source["id"], source.get("aaVariant"), page, inputs["tb4"].get("rows", []),
                                  bug_hunt, value_v3.leaf_supplements(documents), value_v3.track_records(documents))


def _aa_capture_date(scores: dict) -> str | None:
    """AA's chart capture day (scores.frontierSelection.capturedAt, the "Chart observed" instant),
    not scores.observedAt (the build stamp) (val-r1 finding 6)."""

    captured = (scores.get("frontierSelection") or {}).get("capturedAt")
    return captured[:10] if captured else None


def _swe_track_provenance(inputs: dict) -> dict:
    """{leaf: (publisher, capture day)} from the swe_tracks capture the build reads, for every
    leaf that capture carries (val-r1 finding 6)."""

    swe = inputs.get("sweTracks") or {}
    return {key: (source.get("publisher"), (source.get("capturedAt") or swe.get("capturedAt") or "")[:10] or None)
            for key, source in (swe.get("sources") or {}).items() if source.get("publisher")}


def _leaf_docs(row: dict | None, inputs: dict, listed: dict | None = None) -> list[dict]:
    """Every quality leaf for one model in weight order, with its source and evidence (missing ones included).

    ``listed`` (O41) carries {leaves, auditByLeaf} rebuilt from the source record for a model with
    no v3 row; a ranked row's docs are unchanged."""

    if row:
        leaves = row["quality"]["leaves"]
        audit = {item["leaf"]: item for item in row["quality"]["clipAudit"]}
    elif listed:
        leaves, audit = listed["leaves"], listed["auditByLeaf"]
    else:
        leaves, audit = {}, {}
    aa_observed = _aa_capture_date(inputs["scores"])
    swe_provenance = _swe_track_provenance(inputs)
    observed = {
        "deepswe": inputs["deepswe"].get("observedAt"),
        "bugHunt": inputs["bugHunt"].get("snapshotDate"),
        "terminalBench": (inputs["tb4"].get("observedAt") or "")[:10] or None,
        **{key: day for key, (_publisher, day) in swe_provenance.items()},
    }
    docs = []
    for leaf in sorted(q.LEAVES, key=lambda item: -item.weight):
        present = leaf.key in leaves
        detail = leaves.get(leaf.key, {})
        variant = " / ".join(str(part) for part in (detail.get("configuration"), detail.get("agent") or detail.get("harness")) if part) or None
        docs.append({
            "key": leaf.key,
            "label": leaf.label,
            "category": CATEGORIES[GROUP_CATEGORY[leaf.group]],
            "weightPct": round((100.0 - COST_WEIGHT_PCT) * leaf.weight / 100.0, 4),
            "value": audit[leaf.key]["raw"] if present else None,
            "decimals": 3 if "(0-1)" in LEAF_INFO[leaf.key]["unit"] else 1,
            "unit": LEAF_INFO[leaf.key]["unit"],
            "normalized": detail.get("z"),
            "source": _leaf_source(leaf.key, detail, swe_provenance) if present else None,
            "observedAt": (observed.get(leaf.key) or aa_observed) if present else None,
            "evaluatedVariant": variant,
            "note": (SITE_NOTE_TEXT if present and detail.get("recordType") == "siteNote"
                     else f"Saturates the scoring anchor ({audit[leaf.key]['anchorPosition']})." if present and audit[leaf.key]["anchorPosition"] != "inside" else None),
            "grade": ("claim" if detail.get("sourceType") == "model_provider_claim" else "measured") if present else "missing",
        })
    return docs


def _leaf_source(key: str, detail: dict, swe_provenance: dict | None = None) -> dict:
    """The public source of one leaf: an O36/O37 gap fill names its publisher; a Terminal-Bench gap fill is tbench.ai's;
    a non-AA leaf names its swe_tracks publisher (val-r1 finding 6), never the AA fallback."""

    if detail.get("sourceType"):
        return {"name": detail["source"], "url": detail.get("url") or LEAF_INFO[key]["url"]}
    if key == "terminalBench" and detail.get("agent") != value_v3.DEFAULT_TB_HARNESS:
        return {"name": TB_GAP_SOURCE, "url": LEAF_INFO[key]["url"]}
    if key in SOURCE_NAMES:
        return {"name": SOURCE_NAMES[key], "url": LEAF_INFO[key]["url"]}
    publisher = (swe_provenance or {}).get(key, (None, None))[0]
    if publisher:
        return {"name": publisher, "url": LEAF_INFO[key]["url"]}
    return {"name": AA_SOURCE, "url": LEAF_INFO[key]["url"]}


def _component_docs(row: dict | None) -> list[dict]:
    if row is None:
        return []
    detail = row["cost"]["componentsDetail"]
    return [
        {
            "key": key,
            "label": basket.COMPONENT_LABELS.get(key, key),
            "costUsd": detail[key]["costUsd"],
            "completeness": detail[key]["completeness"],
            "source": detail[key]["source"],
            # Reviewer 72 (O123): the agent a component's cost was run in is printed beside that cost.
            "agent": (detail[key].get("detail") or {}).get("agent"),
            "admitted": key in row["cost"]["components"],
        }
        for key in basket.TARGET_COMPONENTS
        if key in detail
    ]


def _listed_plan_rows(source: dict, routes: dict, api_usd: float | None) -> list[dict]:
    """O41: every registry route naming a listed (not ranked) model, shown as listed: no selected
    route, no Plan rank or value. ``modelIds`` is the naming in plan_cost_routes.json."""

    result = []
    for route in (routes.values() if isinstance(routes, dict) else routes):
        if source["id"] not in (route.get("modelIds") or []):
            continue
        view = _route_view(route)
        multiple = view["comparisonMultiple"]
        result.append({
            **{k: v for k, v in view.items() if k != "sourceModel"},
            "case": None,
            "officialDisplayEligible": True,
            "planIntervalEligible": False,
            "usdPerRun": api_usd / multiple if api_usd is not None and multiple and multiple > 0 else None,
            "selected": False,
            "planRank": None,
            "planValue": None,
            "listed": True,
        })
    result.sort(key=lambda plan: (plan["usdPerRun"] is None, plan["usdPerRun"] or 0, plan["id"]))
    return result


def _plan_rows(row: dict | None, routes: dict, plan_rows: list | None = None) -> list[dict]:
    """Every route-measurement pair naming the model, classified (E106), with its cost on this model's basket and, for
    the route its plan row ranks on (O48), that row's Plan rank and value."""

    if row is None:
        return []
    ranked = {item["routeId"]: item for item in plan_rows or [] if item["configurationId"] == row["id"] and item["routeId"]}
    selected = row["plan"].get("routeId")
    api = row["api"]["costUsd"]
    result = []
    for item in row["plan"]["admission"]:
        route = routes[item["routeId"].split("#")[0]]
        # v-72b2: a route this model's plan row ranks on is shown, and costed, at the multiple that row was scored at (a
        # pooled ``#m<n>`` multiple included); an admission row with no plan row keeps the registry comparison multiple.
        view = _route_view(route, scored_multiple=(ranked.get(item["routeId"]) or {}).get("multiple"))
        multiple = view["comparisonMultiple"]
        result.append({
            **{k: v for k, v in view.items() if k != "sourceModel"},
            "case": item["case"],
            "officialDisplayEligible": item["officialDisplayEligible"],
            "planIntervalEligible": item["planIntervalEligible"],
            "usdPerRun": api / multiple if api is not None and multiple > 0 else None,
            "selected": item["routeId"] == selected,
            "planRank": (ranked.get(item["routeId"]) or {}).get("rank"),
            "planValue": (ranked.get(item["routeId"]) or {}).get("value"),
        })
    result.sort(key=lambda plan: (not plan["selected"], plan["usdPerRun"] is None, plan["usdPerRun"] or 0, plan["id"]))
    return result


def _scenario_doc(v3: dict, model_id: str, plan_row: str | None = None) -> dict:
    scenarios = v3.get("scenarios") or {}
    if scenarios.get("status") != "current":
        return {"status": scenarios.get("status"), "api": [], "plan": []}
    result = {"status": "current"}
    for basis in ("api", "plan"):
        result[basis] = []
        # O48: the Plan streams rank plan rows; a model page shows its own plan row (its selected route).
        key = plan_row if basis == "plan" else model_id
        for run in scenarios["results"][basis]:
            # O154: S1T's alternative is the recentred, clipped Jeffreys draw; every other alternative is endpoint-heavy.
            kernel = "primary" if not run["alternative"] else "recentred" if run["stratum"] == "S1T" else "endpoint-heavy"
            base = {"stratum": run["stratum"], "kernel": kernel, "targetProfile": run.get("targetProfile")}
            # E167: a transfer-dependent row is declared unevaluable in the transfers-off Plan streams.
            reason = next((item["reason"] for item in run.get("excluded", []) if item["row"] == key), None)
            if key in run["rows"]:
                result[basis].append({**base, "unevaluable": None, **{event: run["rows"][key][event]["share"] for event in ("top1", "top3", "frontier")}})
            elif reason:
                result[basis].append({**base, "unevaluable": reason, "top1": None, "top3": None, "frontier": None})
    return result


def _model_doc(source: dict, entry: dict, row: dict | None, inputs: dict, current: dict, v3: dict) -> dict:
    model_id = source["id"]
    routes = {route["id"]: route for route in inputs["routes"]["routes"]}
    frontier_rows = [item for item in inputs["report"]["frontier"] if item.get("valueRankModelId") == model_id]
    on_frontier = bool(frontier_rows)
    # O41: a listed-but-not-ranked model (no v3 row, present in listedIndicative) shows its
    # indicative quality/coverage and sourced leaves instead of an empty page. Ranked rows
    # (row is not None) take the unchanged path below, byte-for-byte.
    listed_entry = next((item for item in v3.get("listedIndicative") or [] if item.get("id") == model_id), None) if row is None else None
    listed_leaves = None
    indicative = None
    summary_quality, summary_coverage = entry["quality"], entry["coverage"]
    if listed_entry is not None:
        evidence = _listed_leaf_evidence(source, inputs, v3)
        provenance = evidence["provenance"]
        listed_leaves = {
            "leaves": {key: {**provenance[key], "z": observation.z} for key, observation in evidence["observations"].items()},
            "auditByLeaf": {item["leaf"]: item for item in evidence["clipAudit"]},
        }
        indicative = {
            "label": value_v3.INDICATIVE_LABEL,
            "quality": listed_entry["quality"],
            "coverage": listed_entry["coverage"],
            "missing": list(listed_entry.get("missing") or []),
            "api": dict(listed_entry["api"]),
            "plan": dict(listed_entry["plan"]),
        }
        summary_quality = listed_entry["quality"]
        summary_coverage = listed_coverage(listed_entry)
    document = {
        "slug": entry["slug"],
        "name": entry["name"],
        "developer": entry["developer"],
        "aaUrl": entry["aaUrl"],
        "aaVariant": entry["aaVariant"],
        "selectedPage": entry["aaUrl"],
        "summary": {
            "rank": entry["rank"],
            "overall": entry["overall"],
            "quality": summary_quality,
            "qualityRank": entry["qualityRank"],
            "coverage": summary_coverage,
            "grade": entry["grade"],
            "rankingEligible": entry["rankingEligible"],
            "exclusionReasons": entry["exclusionReasons"],
            "flags": entry["flags"],
        },
        "dimensions": _leaf_docs(row, inputs, listed_leaves),
        "cost": {
            **entry["cost"],
            **({"apiUsd": indicative["api"]["costUsd"], "planUsd": indicative["plan"]["costUsd"]} if indicative else {}),
            "costScore": entry["costDims"],
            "components": _component_docs(row),
            "aaCostCaveat": row.get("aaCostCaveat") if row else None,
            "selectionReason": row["plan"]["selectionReason"] if row else None,
            "planAmount": row["plan"]["amount"] if row else None,
        },
        **({"indicative": indicative} if indicative else {}),
        "plans": _plan_rows(row, routes, v3.get("planRows", [])) if row else _listed_plan_rows(source, routes, (indicative or {}).get("api", {}).get("costUsd")),
        "scenarios": _scenario_doc(v3, model_id, (row or {}).get("planRowId")),
        "intervals": {"api": entry["frontierStatus"]["api"], "plan": None},
        "history": model_history(inputs["history"], current, model_id),
        "frontier": {
            "onAaFrontier": on_frontier,
            "aaFrontierNote": (
                f"On the observed Artificial Analysis Intelligence Index versus total cost frontier as {frontier_rows[0]['name']}."
                if on_frontier
                else "Not on the observed Artificial Analysis Intelligence Index versus total cost frontier."
            ),
            "tier": entry["aaFrontierTier"],
            "configuration": entry["aaFrontierConfiguration"],
            "intelligenceGap": entry["aaFrontierIntelligenceGap"],
            "footnote": entry["aaFrontierFootnote"],
        },
    }
    return document


# --- plans, benchmarks, TB4 -------------------------------------------------------------------


def _allowance_evidence(inputs: dict) -> list[dict]:
    """Independent allowance measurements per plan (research Tables 3 and 3b), graded, with the dated range and the
    ids of the routes priced on that plan. Shown for comparison: only the rows a route rests on are route figures (Wokey's for Claude, O235; SemiAnalysis's for ChatGPT)."""

    routes = {route["id"]: route for route in inputs["routes"]["routes"]}
    ranked = ranked_route_ids(inputs["scores"])
    return [
        {
            "plan": plan["plan"],
            "provider": plan.get("provider"),
            "planFeeUsd": plan["planFeeUsd"],
            "routeIds": route_ids_for_plan(plan, inputs["routes"]),
            # The exact controlled measurements ValueRank prices on this plan (not O88 same-model transfers).
            "measuredRoutes": [
                {"id": route_id, "planLabel": routes[route_id].get("planLabel"), "valueMultiple": routes[route_id]["valueMultiple"], **_range_fields(routes[route_id])}
                for route_id in route_ids_for_plan(plan, inputs["routes"])
                if routes[route_id].get("evidenceClass") in plan_routes.CONTROLLED_KINDS
            ],
            # O235: the owner-admitted routes (Wokey's gateway medians, the O234 owner reading) the plan is priced on.
            "ownerAdmittedRoutes": [
                {"id": route_id, "planLabel": routes[route_id].get("planLabel"), "valueMultiple": routes[route_id]["valueMultiple"], **_range_fields(routes[route_id])}
                for route_id in route_ids_for_plan(plan, inputs["routes"])
                if routes[route_id].get("ownerMeasurementReportPair")
            ],
            "range": allowance_range(plan),
            "asOfNote": inputs["allowances"].get("asOfNote"),
            "changeNote": plan.get("changeNote"),
            "rankedRows": ranked_rows_sentence(plan, inputs["routes"], ranked),
            "measurements": [
                {
                    "measurer": m["measurer"],
                    "evidenceClass": m["evidenceClass"],
                    "evidenceLabel": class_label(m["evidenceClass"]),
                    "grade": evidence.measurement_grade(m["evidenceClass"]),
                    "sourceGrade": m.get("sourceGrade"),
                    "reportedFigure": m.get("reportedFigure"),
                    "planLabelAsReported": m.get("planLabelAsReported"),
                    "method": m.get("method"),
                    "pricedModel": m.get("pricedModel"),
                    "window": m.get("window"),
                    "reportDate": m["reportDate"],
                    "weeklyEquivalentUsd": m["weeklyEquivalentUsd"],
                    "impliedMonthlyMultiple": m["impliedMonthlyMultiple"],
                    "sourceUrl": m.get("sourceUrl"),
                    "note": m.get("note"),
                    "supersededBy": m.get("supersededBy"),
                }
                for m in plan["measurements"]
            ],
        }
        for plan in inputs["allowances"]["plans"]
    ]


def _worked_example_slugs(entries: dict) -> list[str]:
    """Deterministic derivation of the plans-page worked-example slugs from the bundle entries.

    Candidates are ranking-eligible rows with a Plan rank and a Plan route
    (``cost.route`` not ``None``). Rows whose route grade is measured (controlled
    measurement) or estimate (concordant reports) are preferred over
    assumption-graded rows when any such row exists; within the preferred pool
    rows are ordered by Plan rank, ties by slug. The first row is taken, then
    the first later row from a different developer. If fewer than two qualify,
    as many as qualify are returned (zero allowed): ``plans_page`` then renders
    an empty example instead of raising ``KeyError`` for a departed slug."""
    eligible = [
        entry for entry in entries.values()
        if entry["rankingEligible"] and entry["rank"]["plan"] is not None and entry["cost"]["route"] is not None
    ]
    preferred = [e for e in eligible if e["cost"]["route"]["grade"] in ("measured", "estimate")]
    ordered = sorted(preferred or eligible, key=lambda e: (e["rank"]["plan"], e["slug"]))
    if not ordered:
        return []
    first = ordered[0]
    second = next((e for e in ordered[1:] if e["developer"] != first["developer"]), None)
    return [first["slug"]] + ([second["slug"]] if second else [])


def _plans(inputs: dict, entries: dict, v3: dict) -> dict:
    routes = inputs["routes"]
    scores = inputs["scores"]
    measured = {slugify(model_id): row for model_id, row in v3["measuredOnlyPlanView"]["rows"].items()}
    return {
        "asOf": routes.get("asOf"),
        "upstream": {"aaIndexVersion": positioning.index_version(scores), "observedAt": _aa_capture_date(scores) or scores["observedAt"][:10]},
        "policy": routes["evidencePolicy"],
        "identificationYield": v3["identificationYield"],
        "routes": [
            {
                "id": route["id"],
                "provider": route.get("provider"),
                "planLabel": route.get("planLabel"),
                "planFeeUsd": route.get("planPriceUsd"),
                "valueMultiple": route["valueMultiple"],
                **_range_fields(route),
                "apiEquivalentUsd": route.get("apiEquivalentUsd"),
                "grade": evidence.route_grade(route.get("evidenceClass"), bool(route.get("sameModelAcrossEfforts")), route),
                "evidenceLabel": plan_evidence_label(route),
                "sourceModel": route.get("sourceModel"),
                "sourceUrl": route.get("sourceUrl"),
                "sourceDate": route.get("sourcePublicationDate"),
                "modelSlugs": [slugify(model_id) for model_id in route["modelIds"]],
                "notes": route.get("notes"),
            }
            for route in routes["routes"]
        ],
        "candidates": [
            {
                "slug": slug,
                "name": entry["name"],
                "rank": entry["rank"],
                "apiUsd": entry["cost"]["apiUsd"],
                "planUsd": entry["cost"]["planUsd"],
                "notRanked": entry["cost"]["notRanked"],
                "routeId": entry["cost"]["route"]["id"] if entry["cost"]["route"] else None,
                "flags": entry["cost"]["planFlags"],
                "measuredOnly": measured.get(slug),
            }
            for slug, entry in sorted(entries.items())
            if entry["rankingEligible"]
        ],
        "workedExample": {"slugs": _worked_example_slugs(entries)},
        "allowanceEvidence": _allowance_evidence(inputs),
    }


def _vulcan_partial_sentence(inputs: dict) -> str:
    """E364: the vulcanBench note's partial-task clause, derived from the swe_tracks records of the
    published roster that were judged on fewer than 23 tasks and record a timeouts-as-zero figure.
    Empty when no such record exists, so the clause is omitted rather than naming a stale model."""

    roster = {source["id"]: source["name"] for source in inputs["scores"]["models"]}
    partials = [record for record in inputs["sweTracks"]["records"]
                if record.get("leaf") == "vulcanBench" and record.get("tasks", 23) < 23
                and record.get("modelId") in roster and record.get("combinedTimeoutsZero") is not None]
    clauses = [f"{roster[r['modelId']]} is judged on {r['tasks']} of 23, and the board's figure counting "
               f"the unjudged tasks as 0 ({r['combinedTimeoutsZero']:.2f}) is recorded beside it"
               for r in partials]
    return (": " + "; ".join(clauses) + " (E364).") if clauses else ""


def _benchmarks(inputs: dict, v3: dict) -> dict:
    deepswe, bug_hunt = inputs["deepswe"], inputs["bugHunt"]
    rows = v3["rows"]

    def coverage(key: str) -> dict:
        return {"available": sum(1 for row in rows if key in row["quality"]["leaves"]), "cohort": len(rows)}

    owners = {
        "deepswe": ("Artificial Analysis Coding Agent Index", deepswe.get("observedAt")),
        "bugHunt": ("Bug Hunt Bench benchmark owner", bug_hunt.get("snapshotDate")),
        **_swe_track_provenance(inputs),
    }
    aa_observed = _aa_capture_date(inputs["scores"]) or (inputs["scores"]["observedAt"] or "")[:10]
    sources = []
    for leaf in q.LEAVES:
        owner, observed = owners.get(leaf.key, ("Artificial Analysis", aa_observed))
        sources.append({
            "id": leaf.key,
            "name": leaf.label,
            "owner": owner,
            "url": LEAF_INFO[leaf.key]["url"],
            "observedAt": observed,
            "role": f"quality leaf ({CATEGORIES[GROUP_CATEGORY[leaf.group]]})",
            "weightPct": round((100.0 - COST_WEIGHT_PCT) * leaf.weight / 100.0, 4),
            "coverage": coverage(leaf.key),
            "unit": LEAF_INFO[leaf.key]["unit"],
            "execution": "AA-run" if leaf.source == "aa" else "independent",
            "notes": (LEAF_NOTES[leaf.key].replace(". Its published standard error",
                     _vulcan_partial_sentence(inputs) + " Its published standard error")
                      if leaf.key == "vulcanBench" else LEAF_NOTES.get(leaf.key)),
        })
    admission = v3["admission"]
    report = inputs["report"]
    return {
        "sources": sources,
        "basket": {
            "version": v3["basketVersion"],
            "admitted": [{"key": key, "label": basket.COMPONENT_LABELS.get(key, key)} for key in admission["admitted"]],
            "pending": [
                {"key": key, "label": basket.COMPONENT_LABELS.get(key, key), "covered": item["covered"], "ranked": item["ranked"]}
                for key, item in admission["components"].items()
                if not item["admitted"]
            ],
            "referencePanelSize": admission["jointCovered"],
            "requiredPanelSize": admission["requiredPanelSize"],
        },
        "qualitySourceShares": v3["diagnostics"]["qualitySourceShares"],
        "frontier": {
            "status": report["completeness"]["status"],
            "checkedAt": report["checkedAt"],
            "observedAt": report["observedAt"],
            "sourceUrl": report["sourceUrl"],
            "benchmarkVersion": report["benchmarkVersion"],
            "definition": report["frontierDefinition"],
            "note": report["completeness"]["note"],
            "rows": [
                {
                    "aaId": row["aaId"],
                    "name": row["name"],
                    "evaluatedVariant": row["evaluatedVariant"],
                    "intelligenceIndex": row["intelligenceIndex"],
                    "totalCostUsd": row["totalCostUsd"],
                    "family": row["family"],
                    "slug": slugify(row["valueRankModelId"]) if row["valueRankModelId"] else None,
                    "sourceUrl": row["sourceUrl"],
                }
                for row in report["frontier"]
            ],
        },
    }


def _livebench(inputs: dict) -> dict:
    """Matched LiveBench rows (retired as a quality leaf, owner decision O26), cheapest first."""

    document = inputs["livebench"]
    frontier = set(document.get("pareto", []))
    sources = {**document["models"], **document.get("supplementalModels", {})}
    rows = [
        {
            "id": slugify(model_id),
            "name": item["name"],
            "livebenchModel": item.get("livebenchModel"),
            "overallScore": item["overallScore"],
            "instructionFollowingScore": item.get("instructionFollowingScore"),
            "costPerSuccessfulTaskUsd": item.get("costPerSuccessfulTaskUsd"),
            "pareto": model_id in frontier,
        }
        for model_id, item in sources.items()
        if item.get("overallScore") is not None
    ]
    rows.sort(key=lambda row: (row["costPerSuccessfulTaskUsd"] is None, row["costPerSuccessfulTaskUsd"] or 0, row["id"]))
    return {"release": document["release"], "observedAt": document["observedAt"], "rows": rows}


def _tb4(inputs: dict, roster: list[dict], configurations: list[dict]) -> dict:
    document = inputs["tb4"]
    claims = {claim["cohortModelId"]: claim for claim in document["providerClaims"]}
    best, frontier = -float("inf"), 0
    for row in sorted(document["rows"], key=lambda item: (item["costUsd"] is None, item["costUsd"] or 0, -item["resolutionRate"])):
        if row["costUsd"] is not None and row["resolutionRate"] > best:
            best, frontier = row["resolutionRate"], frontier + 1
    mapping = {}
    for source in roster:
        model_id = source["id"]
        official, claim = document["cohortRows"].get(model_id), claims.get(model_id)
        if official:
            entry = {"status": "official", "rank": official["rank"], "resolutionRatePct": official["resolutionRatePct"], "evaluatedModel": official["model"]}
        elif claim:
            entry = {"status": "provider_claim", "rank": None, "resolutionRatePct": claim["valuePct"], "evaluatedModel": claim["evaluatedModel"]}
        else:
            entry = {"status": "missing", "rank": None, "resolutionRatePct": None, "evaluatedModel": None}
        mapping[slugify(model_id)] = entry
    rows = planpricing.price_rows(
        document["rows"], inputs["routes"], configurations,
        names=TERMINAL_BENCH_NAMES,
        model_of=lambda row: row["baseModel"],
        effort_of=lambda row: exact_match.split_effort(row["model"])[1] or "",
        quality_of=lambda row: row["resolutionRatePct"],
        id_of=lambda row: row["model"],
    )
    priced = [row for row in rows if (row["costUsd"] or 0) > 0]
    plan_priced = [row for row in priced if row["plan"] is not None]
    return {
        **document, "rows": rows, "frontierCount": frontier, "cohortMapping": mapping,
        "planPricedRows": len(plan_priced),
        "pricedBasisRows": len(priced),
        "planFrontier": [row["model"] for row in plan_priced if row["planFrontier"]],
        "planFrontierRows": sum(1 for row in plan_priced if row["planFrontier"]),
    }


# --- page view models ------------------------------------------------------------------------


def _cost_label(entry: dict, basis: str) -> str:
    value = entry["cost"]["apiUsd"] if basis == "api" else entry["cost"]["planUsd"]
    return "no cost data" if value is None else f"${value:,.2f} per basket run"


def index_page(bundle: Bundle) -> dict:
    rankings = bundle.rankings
    ranked = [m for m in rankings["models"] if m["rankingEligible"]]
    by_slug = {m["slug"]: m for m in rankings["models"]}
    quality = min((m for m in ranked if m["qualityRank"] is not None), key=lambda m: (m["qualityRank"], m["name"]))
    headline = {}
    for basis, picks in rankings["picks"].items():
        value = by_slug[picks["value"]["slug"]]
        # O17, the provisional rule and E167: a leader scored on a subset workload, with provisional quality or, on the
        # Plan basis, through an owner assumption (named by kind) says so.
        route = value["cost"]["route"] or {}
        transfer = basis == "plan" and route.get("grade") == "assumption"
        assumption = plan_routes.OWNER_ASSUMPTIONS[route.get("assumptionKind") or "transfer"][0] if transfer else None
        caveats = [label for flag, label in ((value["cost"]["subset"], "subset cost"), (value["coverage"]["provisional"], "provisional quality"), (transfer, assumption)) if flag]
        lead = f"{value['name']} leads the {rankings['bases'][basis]['label']} at {value['overall'][basis]:.1f}" + (f" ({', '.join(caveats)})" if caveats else "")
        headline[basis] = f"{lead} and also leads on quality." if value is quality else f"{lead}; {quality['name']} leads on quality."
    return {
        "headline": headline,
        "cohort": len(rankings["models"]),
        # ValueRank's scope: the software-engineering share of quality and its leaves, stated on the home page.
        "focus": {"swePct": q.GROUPS["swe"], "sweLeaves": [leaf.label for leaf in q.LEAVES if leaf.group == "swe"]},
        "picks": rankings["picks"],
        "models": [
            {
                "slug": m["slug"],
                "name": m["name"],
                "developer": m["developer"],
                "rank": m["rank"],
                "overall": m["overall"],
                "quality": m["quality"],
                "qualityRank": m["qualityRank"],
                "grade": m["grade"],
                "costDims": m["costDims"],
                "cost": m["cost"],
                "coveragePct": m["coverage"]["pct"],
                "coverage": m["coverage"],
                "tier": m["tier"],
                "flags": m["flags"],
            }
            for m in ranked
        ],
        "dimensions": rankings["dimensions"],
        "chart": {
            basis: [
                {
                    "slug": m["slug"],
                    "name": m["name"],
                    "x": m["cost"]["apiUsd"] if basis == "api" else m["cost"]["planUsd"],
                    "y": m["quality"],
                    "pareto": m["pareto"][basis],
                    "costLabel": _cost_label(m, basis),
                }
                for m in ranked
                if (m["cost"]["apiUsd"] if basis == "api" else m["cost"]["planUsd"]) is not None
            ]
            for basis in rankings["bases"]
        },
        "rankingsJson": rankings,
        # O226: the home page leaderboard has a tab per ranking, the ValueRank ranking first.
        "tracks": [_home_track(key, bundle if key == q.DEFAULT_TRACK else bundle.extras["tracks"][key]) for key in q.TRACKS],
        "bugHunt": _home_bug_hunt(bundle.extras["bugHunt"]),
    }


HOME_ROWS = 10  # rows per ranking on the home page; the ranking pages list every row


def _home_track(track: str, bundle: Bundle) -> dict:
    """O226: one home page tab: the ranking's name, lead, size and its first rows on the default basis (the server-rendered
    fallback the script replaces), with its rankings JSON for the script (the ValueRank ranking's is the page's own)."""

    rankings = bundle.rankings
    basis = rankings["defaultBasis"]
    ranked = [m for m in rankings["models"] if m["rankingEligible"]]
    # Rows without a rank on the default basis (no Plan route, O224) are left out, as the script leaves them out.
    order = sorted((m for m in ranked if m["rank"][basis] is not None), key=lambda m: (m["rank"][basis], m["rank"]["api"] or 0))
    return {
        "key": track, "short": q.TRACK_SHORT[track], "label": q.TRACK_LABELS[track], "lead": TRACK_LEADS[track], "href": TRACK_PATHS[track],
        "default": track == q.DEFAULT_TRACK, "ranked": len(ranked), "leaves": len(q.TRACKS[track]),
        "models": [{"slug": m["slug"], "name": m["name"], "developer": m["developer"], "rank": m["rank"], "overall": m["overall"],
                    "quality": m["quality"], "cost": m["cost"], "grade": m["grade"]} for m in order[:HOME_ROWS]],
        "json": None if track == q.DEFAULT_TRACK else rankings,
    }


def _home_bug_hunt(view: dict) -> dict:
    """The Bug Hunt tab: its first rows on each basis for the table and every priced row's point for the chart."""

    points = [{key: row[key] for key in ("id", "vendor", "harness", "planted", "unplanted", "total", "costUsd", "costKind", "frontier", "plan", "planFrontier")}
              for row in view["rows"] if (row["costUsd"] or 0) > 0]
    plan_rows = sorted((row for row in view["rows"] if row["plan"] is not None), key=lambda row: row["rank"])[:HOME_ROWS]
    return {
        **{key: view[key] for key in ("short", "label", "lead", "href", "liveRows", "frontierRows", "boardUpdated", "readAt", "source", "costKindLabels",
                                       "planPricedRows", "pricedBasisRows", "planFrontierRows")},
        "rows": view["rows"][:HOME_ROWS],
        "planRows": plan_rows,
        "json": {"rows": points, "totalRows": view["pricedBasisRows"]},
    }


def bug_hunt_page(bundle: Bundle) -> dict:
    view = bundle.extras["bugHunt"]
    return {"bugHunt": view, "bugHuntJson": {"rows": [row for row in view["rows"] if (row["costUsd"] or 0) > 0]}}


COLUMN_ORDER = (
    ("rank", "Rank"), ("name", "Model"), ("overall", "Value"), ("quality", "Quality"), ("cost", "Cost"),
    ("grade", "Evidence"), ("coverage", "Coverage"), ("developer", "Developer"), ("qualityRank", "Quality rank"),
    ("speed", "Speed"), ("ii", "Intelligence Index"), ("band", "Noise band"),
)
DEFAULT_COLUMNS = tuple(key for key, _label in COLUMN_ORDER[:7])


def rankings_page(bundle: Bundle) -> dict:
    """Column keys match ``assets/js/filters.js`` (``name`` is the model column)."""

    rankings = bundle.rankings
    columns = [{"key": key, "label": label} for key, label in COLUMN_ORDER]
    columns += [{"key": d["key"], "label": d["label"]} for d in rankings["dimensions"] if d["key"] != COST_KEY]
    track = rankings["track"]["key"]
    return {
        # O53/O226: each ranking has its own page; the heading names it and links the others.
        "heading": "Rankings" if track == q.DEFAULT_TRACK else q.TRACK_LABELS[track],
        "trackLead": TRACK_LEADS[track],
        "action": TRACK_PATHS[track],
        "trackLinks": [{"label": q.TRACK_LABELS[key], "href": TRACK_PATHS[key], "current": key == track} for key in q.TRACKS],
        "rankingsJson": rankings,
        "nearFrontierGap": rankings["modelInclusion"]["nearFrontierGap"],
        "providers": sorted({m["developer"] for m in rankings["models"]}),
        "grades": list(evidence.GRADES),
        "columns": [{**column, "sortable": True, "default": column["key"] in DEFAULT_COLUMNS} for column in columns],
    }


def models_page(bundle: Bundle) -> dict:
    """The ``/models/`` index: every roster model, ranked first, with both ranks and the evidence grade."""

    models = [
        {
            "slug": m["slug"], "name": m["name"], "developer": m["developer"], "rank": m["rank"], "overall": m["overall"],
            "grade": m["grade"], "rankingEligible": m["rankingEligible"], "coveragePct": m["coverage"]["pct"],
        }
        for m in bundle.rankings["models"]
    ]
    ranked = sum(1 for m in models if m["rankingEligible"])
    return {"models": models, "rankedCount": ranked, "unrankedCount": len(models) - ranked}


def _basis_notes(bundle: Bundle) -> dict:
    """The plan-basis caveats (unit, failure rate, upstream dependence, tier rule) for this publication's snapshot."""

    upstream = bundle.plans["upstream"]
    return positioning.basis_notes(upstream["aaIndexVersion"], upstream["observedAt"])


def model_page(bundle: Bundle, slug: str) -> dict:
    document = bundle.models[slug]
    related = [
        {"slug": m["slug"], "name": m["name"], "developer": m["developer"], "rank": m["rank"], "overall": m["overall"]}
        for m in bundle.rankings["models"]
        if m["developer"] == document["developer"] and m["slug"] != slug
    ]
    route_ids = {plan["id"] for plan in document["plans"]}
    allowance = [entry for entry in bundle.plans["allowanceEvidence"] if route_ids.intersection(entry["routeIds"])]
    return {**document, "related": related, "basisNotes": _basis_notes(bundle), "allowanceEvidence": allowance}


def plans_page(bundle: Bundle) -> dict:
    # The slugs are derived in _plans from the same entries the rankings are built
    # from, so a slug present there is present here. Re-derive against this
    # bundle's rankings anyway (a bundle assembled from documents of different
    # vintages must not KeyError on a departed slug), and fall back to any
    # still-valid document slugs only when derivation finds none. A document
    # slug that is present but unrouted still raises below, as before.
    by_slug = {m["slug"]: m for m in bundle.rankings["models"]}
    derived = _worked_example_slugs(by_slug)
    document_slugs = bundle.plans.get("workedExample", {}).get("slugs", [])
    # A hand-set document slug naming a present but unrouted row keeps the old
    # guard (raise below); absent slugs fall back to the derivation.
    slugs = document_slugs if any(s in by_slug and by_slug[s]["cost"]["route"] is None for s in document_slugs) else (derived or [s for s in document_slugs if s in by_slug])
    example = []
    for slug in slugs:
        entry = by_slug[slug]
        route = entry["cost"]["route"]
        if route is None:
            raise ValueError(f"worked example model {slug} has no plan route")
        example.append(
            {
                "slug": slug,
                "name": entry["name"],
                "routeLabel": route["planLabel"],
                "planFeeUsd": route["planFeeUsd"],
                "valueMultiple": route["valueMultiple"],
                "comparisonMultiple": route["comparisonMultiple"],
                "valueMultipleLower": route["valueMultipleLower"],
                "valueMultipleUpper": route["valueMultipleUpper"],
                "grade": route["grade"],
                "evidenceLabel": route["evidenceLabel"],
                "apiUsd": entry["cost"]["apiUsd"],
                "planUsd": entry["cost"]["planUsd"],
            }
        )
    providers: dict[str, list] = {}
    for route in sorted(bundle.plans["routes"], key=lambda item: item["id"]):
        providers.setdefault(route["provider"], []).append(route)
    return {
        "plansJson": bundle.plans,
        "workedExample": {"models": example},
        "routesByProvider": dict(sorted(providers.items())),
        "positioning": positioning.positioning(),
        "basisNotes": _basis_notes(bundle),
    }


def benchmarks_page(bundle: Bundle) -> dict:
    return {"benchmarksJson": bundle.benchmarks}


def tb4_page(bundle: Bundle) -> dict:
    return {"tb4Json": bundle.tb4}


def changelog_page(bundle: Bundle) -> dict:
    # O8: rank history names models that have since left the roster; the page links only the slugs that have a model page.
    return {"changelogJson": bundle.changelog, "modelSlugs": sorted(bundle.models)}


FAQ_TEMPLATE = (
    ("How is the value score calculated?", "Cost carries a fixed {cost:.0f}% of the value score and quality the rest. The cost score compares what each configuration costs to run the SDLC cost basket once, on a log scale against frozen anchors, so equal cost ratios count equally. Quality is the weighted mean of the ranking's benchmark leaves ({leaves} in the ValueRank ranking) on fixed 0-100 anchors."),
    ("What happens when a benchmark has no result for a model?", f"ValueRank publishes three rankings, each over the configurations with its full benchmark set: the ValueRank ranking (every configuration with Artificial Analysis' benchmarks, {_common_non_aa_names()}, at any effort), the Frontier Leaders ranking (the configurations LiveBench 2.0 has run, normally one per family at its top effort, adding LiveBench 2.0, beside Artificial Analysis' benchmarks, {_common_non_aa_names()}) and the AI Coding Daily ranking (mostly high and medium efforts, adding AI Coding Daily and Argo-Bench). Within a ranking every model is scored on the same benchmarks. A result Artificial Analysis has not run comes from another party's run of the same benchmark on the exact configuration, then from the model provider's published result. A configuration still missing one after a logged exhaustive search is listed with the gap, not ranked. A configuration without a cost gets no value score."),
    ("What is the difference between the API ranking and the Plan ranking?", "Both price the same SDLC basket. The API ranking uses Artificial Analysis' cost at API rates. The Plan ranking divides it by a subscription route's Value Multiple, the API-priced usage a plan delivers per dollar of fee at full utilisation, and lists one row per configuration, on its most favorable plan; a configuration without an eligible route is not ranked on the Plan basis and stays ranked on the API basis (owner decision O224)."),
    ("What do the evidence grades mean?", "Measured values come from the benchmark owner or a controlled account measurement. Estimates are concordant end-user reports, and assumptions are owner-authorised transfers of one model's measured multiple to another."),
    ("Why is a model not ranked?", "The ranked cohort is fixed policy: every configuration Artificial Analysis plots on its Intelligence-versus-cost frontier or within 3 Index points of it, each effort as its own row. A cohort configuration missing a benchmark of every ranking after an exhaustive search is listed with the gap, not ranked; one ranked in only some rankings appears in those. Other models still have pages with what we hold."),
)

LIMITATIONS = (
    "Cost is the contestant-model API token cost of AA's runs, not total agent or workflow operating cost.",
    "Cost scores use frozen anchors; a new anchor version is a published migration, never a silent change.",
    "The basket is AA's SDLC-relevant evaluations at AA's token mix, not your own workload.",
    "Results are never transferred between model versions or reasoning efforts; missing evidence stays missing.",
    "Published values are rounded; interval outputs and scenario shares show which differences the evidence supports. Benchmark sampling noise is approximated in one scenario stream (S1T) that treats tasks as independent, so adjacent ranks often lie within that noise.",
)
EXPLORATORY_LIMITATION = "Subscription Value Multiples are measured on their own workloads; none is yet identified on the basket, so the Plan ranking is exploratory."


def methodology_page(bundle: Bundle) -> dict:
    rankings = bundle.rankings
    ranked = sorted((m for m in rankings["models"] if m["rank"]["plan"] is not None), key=lambda m: (m["rank"]["plan"], m["name"]))
    chosen = next((m for m in ranked if m["coverage"]["pct"] < 100), ranked[0])
    quality_share = 100.0 - rankings["costWeightPct"]
    observed = [d for d in rankings["dimensions"] if d["key"] != COST_KEY and chosen["dims"][d["key"]] is not None]
    observed_priority = sum(d["priority"] for d in observed)
    rows = []
    for d in rankings["dimensions"]:
        value = chosen["costDims"]["plan"] if d["key"] == COST_KEY else chosen["dims"][d["key"]]
        included = value is not None
        if not included:
            effective = 0.0
        elif d["key"] == COST_KEY:
            effective = rankings["costWeightPct"]
        else:
            effective = round(quality_share * d["priority"] / observed_priority, 4)
        rows.append({
            "key": d["key"],
            "label": d["label"],
            "weightPct": d["weightPct"],
            "normalized": value,
            "included": included,
            "effectiveWeightPct": effective,
            "contribution": round((value or 0.0) * effective / 100, 3),
        })
    return {
        "method": bundle.extras["method"],
        "dimensions": rankings["dimensions"],
        "costWeightPct": rankings["costWeightPct"],
        "exchangeRate": rankings["exchangeRate"],
        "basketVersion": rankings["basketVersion"],
        "modelInclusion": rankings["modelInclusion"],
        "weights": {d["key"]: d["weightPct"] for d in rankings["dimensions"]},
        "workedExample": {
            "slug": chosen["slug"],
            "name": chosen["name"],
            "basis": "plan",
            "overall": chosen["overall"]["plan"],
            "qualityCoveragePct": chosen["coverage"]["pct"],
            "steps": rows,
            "missing": [row["label"] for row in rows if not row["included"]],
        },
        "faq": [{"q": question, "a": answer.format(cost=rankings["costWeightPct"], leaves=len(rankings["dimensions"]) - 1)} for question, answer in FAQ_TEMPLATE],
        "limitations": [*LIMITATIONS, *([EXPLORATORY_LIMITATION] if rankings["planExploratory"] else [])],
        "methodologyUrl": AA_METHODOLOGY_URL,
        "positioning": positioning.positioning(),
        "basisNotes": _basis_notes(bundle),
        "licensing": positioning.LICENSING_STATUS,
    }


def data_page(bundle: Bundle) -> dict:
    def schema(document: dict) -> str:
        return "{" + ", ".join(document) + "}"

    sample = next(iter(bundle.models.values()))
    files = [
        ("/data/rankings.json", "Every roster model with v3 value scores, ranks, basket cost and evidence on both bases, in the ValueRank ranking.", schema(bundle.rankings)),
        *((f"/data/rankings-{track}.json", f"The same document for the {q.TRACK_NAMES[track]} (O53).", schema(other.rankings))
          for track, other in bundle.extras.get("tracks", {}).items()),
        ("/data/models/<slug>.json", "One document per roster model with every quality leaf, its source, the cost basket, plan routes, scenario shares and history.", schema(sample)),
        ("/data/plans.json", "Subscription routes, their evidence and every candidate's API and Plan basket cost.", schema(bundle.plans)),
        ("/data/benchmarks.json", "Quality-leaf sources and coverage, the admitted cost basket and the Artificial Analysis frontier.", schema(bundle.benchmarks)),
        ("/data/benchmarks/terminal-bench-4.json", "Terminal-Bench 4.1 official rows, provider claims and cohort mapping.", schema(bundle.tb4)),
        ("/data/rankings-bug-hunt.json", "The Bug Hunt ranking: every live Bug Hunt Bench row rescored as planted plus unplanted bugs fixed, with its rank, cost and frontier flag.", schema(bundle.extras["bugHunt"])),
        ("/data/changelog.json", "Versions, newest first, with recorded ranks and rank changes between consecutive releases.", schema(bundle.changelog)),
        ("/data/livebench.json", "Matched LiveBench rows (no longer scored; owner decision O26), with cost per successful task.", schema(bundle.livebench)),
    ]
    return {"files": [{"path": path, "description": description, "schema": shape} for path, description, shape in files]}
