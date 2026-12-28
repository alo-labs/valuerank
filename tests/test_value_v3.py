"""Tests for the v3 integration: evidence, admission, anchors, scores, intervals, scenarios and the CLI."""

from __future__ import annotations

import math
import copy
import json
import runpy
import statistics
import sys
from datetime import date
from pathlib import Path
from types import SimpleNamespace

import pytest

from valuerank import anchors as anchor_math
from valuerank import basket
from valuerank import diagnostics
from valuerank import plan_routes as pr
from valuerank import plan_routes as plan_routes_module
from valuerank import quality as q
from valuerank import scenarios
from valuerank import value_v3 as v

DAY = date(2026, 10, 19)
ALL_TASKS = {**basket.INDEX_SDLC_TASKS, **basket.INDEX_RESIDUAL_TASKS}
# The engine's fixtures predate the two rankings (O53): they are scored on one ten-leaf ranking with the O49 weights.
# The engine is the same for every leaf table; the rankings' own leaf sets are tested in test_tracks.py.
FIXTURE_LEAVES = (
    q.Leaf("frontierCode", "FrontierCode 2.0", "swe", 25.0, "aa"),
    q.Leaf("terminalBench", "Terminal-Bench 4.1 (AA run)", "swe", 20.0, "aa"),
    q.Leaf("bugHunt", "Bug Hunt Bench", "swe", 15.0, "independent"),
    *q.COMMON_LEAVES,
)


@pytest.fixture(autouse=True)
def fixture_ranking():
    saved = q.TRACKS
    q.TRACKS = {q.DEFAULT_TRACK: FIXTURE_LEAVES}
    try:
        with q.active_track(q.DEFAULT_TRACK):
            yield
    finally:
        q.TRACKS = saved
        q.TRACK, q.LEAVES, q.LEAF_BY_KEY = q.DEFAULT_TRACK, saved[q.DEFAULT_TRACK], {leaf.key: leaf for leaf in saved[q.DEFAULT_TRACK]}


def page(slug: str, cost_per_task: float, **fields) -> dict:
    evaluations = [{"slug": key, "costPerTask": cost_per_task} for key in ALL_TASKS]
    model = {
        "slug": slug,
        "intelligenceIndexEvaluations": evaluations,
        "intelligenceIndexCost": {"total": cost_per_task * sum(ALL_TASKS.values())},
        "gdpval": 1500.0,
        "gdpPdfAllPass": 0.5,
        "automationbenchPartialScore": 0.5,
        "frontiercode20": 0.45,
        "terminalBench41": 0.5,
        "lcr": 0.8,
        "hleDiamond": 0.3,
        "terminalBenchScience": 0.4,
        "critptAgenticHard": 0.2,
        "frontierphysics": 0.21,
        "omniscience": 30.0,
        "omniscienceAccuracy": 0.5,
        "omniscienceHallucinationRate": 0.4,
        "price1mInputTokens": 2.0,
        "price1mOutputTokens": 10.0,
        "cacheHitPrice": 0.2,
    }
    model.update(fields)
    return {"model": model}


def comparable(leaf: str) -> dict:
    """E237: the comparability record every gap fill carries."""

    return {"benchmarkVersion": v.SUPPLEMENT_VERSIONS[leaf], "metric": "headline score", "publisher": "Registered party"}


REGISTRY = {leaf.key: ["Registered party"] for leaf in FIXTURE_LEAVES}


def documents(**overrides) -> dict:
    base = {
        "snapshot": {"pages": [page("a-max", 1.0), page("b-max", 4.0, automationbenchPartialScore=0.5625, gdpPdfAllPass=0.75), page("c-max", 0.5, frontiercode20=None)]},
        "bugHunt": {"models": [
            {"modelId": "a", "matched": True, "effort": "max", "fixedOf105": 52.0, "extras": 0.0, "sampleN": 3},
            {"modelId": "b", "matched": False, "fixedOf105": None},
        ]},
        "tb4": {"observedAt": "2026-10-19T00:00:00Z", "rows": [{"model": "Opus 5.5 (max)", "agent": "Terminus 2", "resolutionRatePct": 60.0}]},
        "codingAgents": {"capturedAt": "2026-10-18T00:00:00Z", "configurations": [
            {"label": "Agent - A (max)", "meanCostPerTaskUsd": 2.0, "totalCostUsd": 600.0, "components": []},
            {"label": "Agent - B (max)", "meanCostPerTaskUsd": 6.0, "totalCostUsd": 1800.0, "components": []},
        ]},
        "costCharts": {"capturedAt": "2026-10-18T00:00:00Z", "evaluations": [
            {"slug": "itbench-aa", "rows": [{"model": "A (max)", "totalUsd": 9, "declinedTasks": True}]},
        ]},
        "configurationMap": {"rows": {
            "a": {"coding-agent-index": None, "itbench-aa": "A (max)"},
            "b": {"coding-agent-index": None, "itbench-aa": None},
            "c": {"coding-agent-index": None, "itbench-aa": None},
        }},
        "planRoutes": {"routes": [
            {"id": "plan-a", "valueMultiple": 10.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["a"], "planPriceUsd": 20, "checkedOn": "2026-10-10",
             "allocationRegime": "single-model allocation"},
            {"id": "plan-b", "valueMultiple": 2.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["b"], "planPriceUsd": 20, "checkedOn": "2026-10-10", "allocationRegime": "single-model allocation",
             "identification": "point-identified", "valuationBasis": "release"},
        ]},
        "priceRecords": {"records": []},
        # O36: the fixture rows carry every leaf; b and c take their missing leaves from supplements.
        "leafEvidence": {"supplements": [
            {"modelId": "b", "leaf": "bugHunt", "value": 40.0, "unit": "fixedOf105", "sourceType": "independent", **comparable("bugHunt")},
            {"modelId": "c", "leaf": "bugHunt", "value": 30.0, "unit": "fixedOf105", "sourceType": "independent", **comparable("bugHunt")},
            {"modelId": "c", "leaf": "frontierCode", "value": 0.5, "unit": "fraction", "sourceType": "model_provider_claim", **comparable("frontierCode")},
        ], "searches": [], "sourceRegistry": REGISTRY},
        # O100: the fixture's one AA footnote, registered as not a pricing omission.
        "aaFootnotes": {"reviewedOn": "2026-10-18", "notes": [{"text": "A is plotted with a footnote.", "kind": "not a pricing omission", "factor": None,
                                                                "reason": "fixture"}]},
    }
    base.update(overrides)
    if "codingAgentsManifest" not in overrides:
        base["codingAgentsManifest"] = fixture_manifest(base["codingAgents"])
    return base


def fixture_manifest(capture: dict) -> dict:
    """O64: the fixture's reviewed manifest; each record gets an id (its label) and "Agent - X (max)" is X's exact record."""

    rows = {}
    for record in capture["configurations"]:
        record.setdefault("id", record["label"])
        parsed = v.parse_agent_label(record["label"])
        model = (parsed or {}).get("model") or ""
        exact = parsed is not None and parsed["effort"] == "max" and len(model) == 1
        rows[record["id"]] = {"label": record["label"], **({"classification": "exact", "configurationId": model.lower()} if exact
                                                          else {"classification": "other", "reason": "fixture"})}
    return {"rows": rows}


CONFIGURATIONS = [
    {"id": "a", "name": "A", "effort": "max", "aaSlug": "a-max", "aaNote": "A is plotted with a footnote."},
    {"id": "b", "name": "B", "effort": "max", "aaSlug": "b-max"},
    {"id": "c", "name": "C", "effort": "max", "aaSlug": "c-max"},
]


def filled(*model_ids, leaves=("bugHunt",)) -> dict:
    """O36: fixture rows outside a, b and c take their missing SWE leaves from supplements."""

    base = documents()["leafEvidence"]
    extra = [{"modelId": model_id, "leaf": leaf, "value": 50.0, "unit": "percent" if leaf != "bugHunt" else "fixedOf105", "sourceType": "independent", **comparable(leaf)}
             for model_id in model_ids for leaf in leaves]
    return {**base, "supplements": base["supplements"] + extra}


def searched(*model_ids) -> dict:
    """O36: an exhaustive search logged for every leaf of the given fixture rows, so incomplete rows are listed, not errors."""

    base = documents()["leafEvidence"]
    return {**base, "searches": [{"modelId": model_id, "leaf": leaf.key, "searchedOn": DAY.isoformat(),
                                  "openWeb": {"queries": [f"{model_id} {leaf.key}"], "candidates": []}} for model_id in model_ids for leaf in q.LEAVES]}


def assembled(**overrides):
    return v.assemble(CONFIGURATIONS, documents(**overrides), release_day=DAY)


def test_leaf_evidence_uses_exact_configurations_only():
    model = page("a-max", 1.0)["model"]
    tb4 = [{"model": "Opus 5.5 (max)", "agent": "Terminus 2", "resolutionRatePct": 60.0}]
    record = {"matched": True, "effort": "max", "fixedOf105": 52.0, "extras": 7.5, "evaluatedModel": "Opus 5.5 (max)", "harness": "Claude Code", "sampleN": 3}
    q.bug_hunt_scale([{"fixedOf105": 60.0, "extras": 59.0}])  # O170: the board's maxima, 60 + 59 = 119
    evidence = v.leaf_evidence("claude-opus-5-5", "max", model, tb4, record)
    observations = evidence["observations"]
    assert set(observations) == {leaf.key for leaf in q.LEAVES}
    # O170: planted plus genuine unplanted bugs fixed as a percentage of the board's maxima.
    assert observations["bugHunt"] == q.Observation(50.0, 100 * v.BUG_HUNT_HALF_WIDTH / 119.0)
    bug = evidence["provenance"]["bugHunt"]
    assert bug["planted"] == 52.0 and bug["unplanted"] == 7.5 and bug["harness"] == "Claude Code" and bug["runs"] == 3
    assert bug["evidence"] == {"artifact": "data/bug_hunt.json", "locator": "models[modelId=claude-opus-5-5].fixedOf105 + models[modelId=claude-opus-5-5].extras",
                               "publishedValue": 59.5}
    # The board leader on both counts scores 100.
    leader = v.leaf_evidence("claude-opus-5-5", "max", model, tb4, {**record, "fixedOf105": 60.0, "extras": 59.0})
    assert leader["observations"]["bugHunt"].z == pytest.approx(100.0)
    with pytest.raises(ValueError, match="claude-opus-5-5: the Bug Hunt record carries no unplanted-fix count, which the O163 leaf needs"):
        v.leaf_evidence("claude-opus-5-5", "max", model, tb4, {key: value for key, value in record.items() if key != "extras"})
    with pytest.raises(ValueError, match="carries no unplanted-fix count"):
        v.leaf_evidence("claude-opus-5-5", "max", model, tb4, {**record, "extras": None})
    with pytest.raises(ValueError, match=r"exceeds the board's planted plus unplanted maxima 119.0 \(O170\)"):
        v.leaf_evidence("claude-opus-5-5", "max", model, tb4, {**record, "fixedOf105": 61.0, "extras": 59.0})
    # O37: AA's own Terminal-Bench 4.1 run is the leaf; tbench.ai fills a gap only.
    assert observations["terminalBench"].z == 50.0
    assert observations["omniscience"].z == pytest.approx(65.0)
    assert evidence["provenance"]["omniscience"]["indexFromRates"] == pytest.approx(30.0)
    assert evidence["provenance"]["terminalBench"]["agent"] == "mini-SWE-agent"
    gap = v.leaf_evidence("claude-opus-5-5", "max", {**model, "terminalBench41": None}, tb4, None)
    assert gap["observations"]["terminalBench"].z == 60.0 and gap["provenance"]["terminalBench"]["agent"] == "Terminus 2"
    # A different effort never transfers; absent fields stay missing.
    sparse = v.leaf_evidence("x", "max", {"gdpval": None}, [], None)
    assert sparse["observations"] == {} and sparse["clipAudit"] == []
    index_only = v.leaf_evidence("x", "max", {"omniscience": -20.0}, [], None)
    assert index_only["observations"]["omniscience"].z == 40.0 and index_only["provenance"]["omniscience"]["indexFromRates"] is None
    with pytest.raises(ValueError, match="outside its documented domain"):
        v.leaf_evidence("x", "max", {"hleDiamond": 1.5}, [], None)
    # Reviewer 78: the index must reconstruct from accuracy and hallucination rate within half AA's display precision.
    v.leaf_evidence("x", "max", {"omniscience": 30.04, "omniscienceAccuracy": 0.5, "omniscienceHallucinationRate": 0.4}, [], None)
    with pytest.raises(ValueError, match="does not reconstruct"):
        v.leaf_evidence("x", "max", {"omniscience": 31.0, "omniscienceAccuracy": 0.5, "omniscienceHallucinationRate": 0.4}, [], None)
    # Reviewer 99: perfect accuracy with no published hallucination rate still reconstructs (I = 100), nothing unanswered.
    perfect = v.leaf_evidence("x", "max", {"omniscience": 100.0, "omniscienceAccuracy": 1.0}, [], None)
    assert perfect["provenance"]["omniscience"]["indexFromRates"] == 100.0 and perfect["provenance"]["omniscience"]["unansweredOrPartialShare"] == 0.0


def test_components_and_restricted_cost():
    components, reconciliation = v.row_components(page("a-max", 1.0)["model"], None, {"itbench-aa": None})
    assert set(components) == set(basket.INDEX_SDLC_TASKS) and reconciliation["reconciled"] is True
    assert v.restricted_cost(components, ["terminal-bench-science"]) == 70.0
    assert v.restricted_cost(components, ["terminal-bench-science", basket.CODING_AGENT_INDEX]) is None


def test_row_components_rederives_a_stale_stored_frontierphysics_row():
    """The pinned-snapshot defect: stored frontierphysics lacks costPerTask but the raw weighted
    list prices it; components must come back confirmed-complete (was: all unresolved)."""
    model = page("a-max", 1.0)["model"]
    for row in model["intelligenceIndexEvaluations"]:
        if row["slug"] == "frontierphysics":
            row.pop("costPerTask", None)
    model["intelligenceIndexCostPerTask"] = {"evaluations": [
        {"slug": slug, "weightedCostPerTask": 1.0 * basket.INDEX_EVALUATION_WEIGHTS[slug]} for slug in ALL_TASKS]}
    components, reconciliation = v.row_components(model, None, {})
    assert reconciliation["reconciled"] is True
    assert set(components) == set(basket.INDEX_SDLC_TASKS)
    assert all(item["completeness"] == basket.COMPLETE for item in components.values())


def test_assemble_admission_subset_rows_and_plan_costs():
    result = assembled()
    assert result["admitted"] == [basket.CODING_AGENT_INDEX, *basket.INDEX_SDLC_TASKS]
    rows = {row["id"]: row for row in result["rows"]}
    assert rows["c"]["cost"]["subset"] is True and rows["a"]["cost"]["fullCost"] is True
    # FrontierCode carries AA's declined-task marker for A and is pending (one row of three).
    assert "itbench-aa" in rows["a"]["components"] and result["admission"]["components"]["itbench-aa"]["admitted"] is False
    assert rows["a"]["plan"]["costUsd"] == pytest.approx(rows["a"]["cost"]["costUsd"] / 10.0)
    # O224: no route, no Plan cost (never an API-cost fallback).
    assert rows["c"]["plan"] == {"costUsd": None, "notRanked": pr.NOT_RANKED_NO_ROUTE, "flags": []}
    catalog = v.workload_catalog(result)
    assert [entry["role"] for entry in catalog.values()] == ["main", "subset"]
    with pytest.raises(ValueError, match="missing from the pinned snapshot"):
        v.assemble([{"id": "z", "name": "Z", "aaSlug": "z-max"}], documents(), release_day=DAY)
    unmapped = v.assemble([{"id": "z", "name": "Z", "aaSlug": "a-max"}], documents(leafEvidence=filled("z")), release_day=DAY)
    assert unmapped["rows"][0]["configurationMapped"] is False and basket.CODING_AGENT_INDEX not in unmapped["rows"][0]["components"]


def test_workload_catalog_skips_rows_without_any_cost():
    result = assembled(snapshot={"pages": [page("a-max", 1.0), page("b-max", 4.0), {"model": {"slug": "c-max"}}]}, leafEvidence=searched("c"))
    # O36: a page without leaves leaves the configuration incomplete, so it is listed, not ranked.
    assert [item["id"] for item in result["incomplete"]] == ["c"] and {row["id"] for row in result["rows"]} == {"a", "b"}
    assert len(v.workload_catalog(result)) == 1


def test_freeze_anchors_and_bar_reference():
    result = assembled()
    frozen = v.freeze(result, frozen_at="2026-10-19")
    main = frozen["workloads"][result["mainWorkload"]]
    assert main["role"] == "main" and main["anchors"]["api"]["referenceIds"] == ["a", "b"]
    subset = next(entry for entry in frozen["workloads"].values() if entry["role"] == "subset")
    assert subset["anchors"]["api"]["referenceIds"] == ["a", "b", "c"]
    # E192: the bar is the lower-median displayed quality of the population (a 48.5833 at the O220 weights; E367 moved
    # it from 48.55 by the fixture page's frontierphysics 0.21 vs critptAgenticHard 0.20 at 10/3% weight, +1/30; O36
    # makes every row complete; O163: a's Bug Hunt leaf is its 52 bugs fixed, unrescaled).
    assert frozen["barReferences"][0]["id"] == v.BAR_ID and frozen["barReferences"][0]["levelConfiguration"] == "a"
    assert frozen["barReferences"][0]["level"] == pytest.approx(48.5833, abs=1e-4) and frozen["barPolicy"]["population"] == ["a", "b", "c"]
    assert frozen["anchorPolicy"]["policyId"] == "complete-evidence-panel" and main["anchorStatus"] == "frozen"
    # E160: the main workload needs at least two complete-evidence references.
    lone = v.assemble(CONFIGURATIONS[:1], documents(), release_day=DAY)
    with pytest.raises(ValueError, match="main workload has 1 complete-evidence anchor references"):
        v.freeze(lone, frozen_at="2026-10-19")


def test_anchor_population_is_the_complete_evidence_panel_and_thin_subsets_have_no_anchors(monkeypatch):
    """E160: incomplete-evidence rows never set anchors; a subset workload below the minimum leaves its rows unscored."""

    result = assembled()
    main = result["mainWorkload"]
    assert v.anchor_population(result, result["admitted"]) == ["a", "b"]
    reordered = dict(result, rows=list(reversed(result["rows"])))
    assert v.freeze(reordered, frozen_at="d")["workloads"] == v.freeze(result, frozen_at="d")["workloads"]
    unresolved = assembled()
    row_b = next(row for row in unresolved["rows"] if row["id"] == "b")
    row_b["components"]["terminal-bench-science"] = dict(row_b["components"]["terminal-bench-science"], completeness=basket.UNRESOLVED)
    assert v.anchor_population(unresolved, unresolved["admitted"]) == ["a"]
    original = v.anchor_population

    def thin(assembled_, components, **kwargs):
        population = original(assembled_, components, **kwargs)
        return population if basket.CODING_AGENT_INDEX in components else population[:1]

    monkeypatch.setattr(v, "anchor_population", thin)
    routes = documents()["planRoutes"]
    routes["routes"].append({"id": "plan-c", "valueMultiple": 3.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["c"], "planPriceUsd": 20})
    with_route = assembled(planRoutes=routes)
    frozen = v.freeze(with_route, frozen_at="d")
    subset = next(workload for workload, entry in frozen["workloads"].items() if entry["role"] == "subset")
    assert frozen["workloads"][subset]["anchors"] == {"api": None, "plan": None}
    assert frozen["workloads"][subset]["anchorStatus"].startswith("unavailable")
    output = v.score(with_route, frozen)
    rows = {row["id"]: row for row in output["rows"]}
    assert rows["c"]["api"]["costScore"] is None and rows["c"]["api"]["value"] is None and rows["c"]["api"]["rank"] is None
    assert [item["workload"] for item in output["gates"]["clip"]["api"]] == [main]
    assert output["measuredOnlyPlanView"]["rows"]["c"]["costScore"] is None
    assert output["workloads"][subset]["anchorStatus"].startswith("unavailable")


def test_plan_boxes_need_an_identified_finite_multiple():
    result = assembled()
    boxes = {box.row: box for box in v.plan_boxes(result)}
    assert set(boxes) == {"b"}
    assert boxes["b"].c_low == pytest.approx(result["rows"][1]["cost"]["lowUsd"] / 2.0)
    open_set = documents()["planRoutes"]
    open_set["routes"][1].update(identification="set-identified", valueMultipleLower=1.0)
    assert v.plan_boxes(assembled(planRoutes=open_set)) == []
    unrecorded = documents()["planRoutes"]
    del unrecorded["routes"][1]["valuationBasis"]
    assert v.plan_boxes(assembled(planRoutes=unrecorded)) == []  # E138: an unrecorded basis is never interval-eligible


def scored(**overrides):
    result = assembled(**overrides)
    return result, v.freeze(result, frozen_at="2026-10-19")


def test_score_ranks_gates_disclosures_and_intervals():
    result, frozen = scored()
    output = v.score(result, frozen)
    rows = {row["id"]: row for row in output["rows"]}
    # O184: the fixture's subset-workload row is ranked within its own workload, not among the main-workload rows.
    assert sorted(row["api"]["rank"] for row in output["rows"] if row["api"]["rank"] is not None) == [1, 2]
    subset = [row for row in output["rows"] if row["api"]["rank"] is None]
    assert len(subset) == 1 and subset[0]["api"]["rankWithinWorkload"] == 1 and subset[0]["api"]["rankNote"] == v.SUBSET_RANK_NOTE
    assert rows["c"]["quality"]["status"] == "scored" and rows["a"]["plan"]["selectionReason"] == "only remaining eligible route"
    assert rows["a"]["aaCostCaveat"] is None and rows["b"]["aaCostCaveat"] is None  # a footnote without a pricing term
    assert output["gates"]["hold"] is False and output["intervals"]["api"]["status"] == "evaluated"
    # O48: the Plan basis ranks plan rows, "<configuration>@<plan>".
    assert output["intervals"]["plan"]["universe"] == ["b@plan-b"] and output["intervals"]["plan"]["adverseHulls"] == {}
    assert output["costInfluence"]["api"]["commonWorkload"]["panel"] == ["a", "b"]
    manifest = {item["rule"]: item["status"] for item in output["manifest"]}
    # O224: c has no route and no Plan row, so one of the two Plan rows (b) is identified and the E61 label does not fire.
    assert manifest["subset scoring (O17)"] == "fired" and manifest["Plan exploratory label (E61)"] == "passed"
    assert output["measuredOnlyPlanView"]["rows"]["b"]["status"] == "measured, target-workload identified"
    assert output["measuredOnlyPlanView"]["rows"]["c"]["status"] == "no measured route"
    # O36: every fixture row is complete, so both panel statistics are estimable.
    assert output["diagnostics"]["groupDrift"]["status"] == "estimated"
    assert output["diagnostics"]["qualityDispersion"]["weightedSpread"]["status"] == "estimated"
    assert manifest["configuration map coverage"] == "passed"
    mapping = documents()["configurationMap"]
    del mapping["rows"]["c"]
    unmapped, unmapped_frozen = scored(configurationMap=mapping)
    flagged = {item["rule"]: item for item in v.score(unmapped, unmapped_frozen)["manifest"]}["configuration map coverage"]
    assert flagged["status"] == "fired" and flagged["detail"].endswith(": c")


def test_score_refuses_unfrozen_workloads():
    result, frozen = scored()
    moved = dict(frozen, mainWorkload="elsewhere")
    with pytest.raises(ValueError, match="workload migration"):
        v.score(result, moved)
    trimmed = dict(frozen, workloads={result["mainWorkload"]: frozen["workloads"][result["mainWorkload"]]})
    with pytest.raises(ValueError, match="has no frozen anchors"):
        v.score(result, trimmed)


def test_score_manifest_branches_and_unevaluable_bars():
    result, frozen = scored()
    # A tight anchor object clips every row and holds the release; the reference lost its quality.
    tight = json.loads(json.dumps(frozen))
    for entry in tight["workloads"].values():
        for basis in ("api", "plan"):
            entry["anchors"][basis].update(low=1e6, high=2e6)
    output = v.score(result, tight)
    manifest = {item["rule"]: item["status"] for item in output["manifest"]}
    assert output["gates"]["hold"] is True and manifest["clip gate (E20)"] == "fired"
    # O36 keeps leafless rows out of the cohort; the scoring path still handles one defensively.
    zero_quality = assembled()
    row = next(item for item in zero_quality["rows"] if item["id"] == "c")
    row["evidence"] = {**row["evidence"], "observations": {}}
    row["summary"] = q.summarize({})
    output = v.score(zero_quality, v.freeze(zero_quality, frozen_at="d"))
    row_c = next(row for row in output["rows"] if row["id"] == "c")
    assert row_c["quality"]["status"] == "quality not scoreable — no observed leaves" and row_c["api"]["value"] is None


def test_score_flags_partial_components_dominance_and_saturation():
    routes = documents()["planRoutes"]
    routes["routes"].append({"id": "plan-a-low", "valueMultiple": 1.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["a"],
                             "planPriceUsd": 20, "checkedOn": "2026-10-10", "identification": "point-identified"})
    routes["routes"].append({"id": "plan-a-high", "valueMultiple": 50.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["a"],
                             "planPriceUsd": 20, "checkedOn": "2026-10-10", "identification": "point-identified"})
    charts = documents()["costCharts"]
    charts["evaluations"][0]["rows"] = [{"model": "A (max)", "totalUsd": 9, "declinedTasks": True}, {"model": "B (max)", "totalUsd": 30, "declinedTasks": False}]
    mapping = documents()["configurationMap"]
    mapping["rows"]["b"]["itbench-aa"] = "B (max)"
    agents = documents()["codingAgents"]
    agents["configurations"].append({"label": "Agent - C (max)", "meanCostPerTaskUsd": 2.0, "totalCostUsd": 600.0, "components": []})
    result, frozen = scored(planRoutes=routes, costCharts=charts, configurationMap=mapping, codingAgents=agents)
    assert result["admission"]["components"]["itbench-aa"]["admitted"] is False
    # E110: since O220 retired GDPval-AA's unbounded Elo no scored leaf can lie past an anchor (O170 bounds Bug Hunt by the
    # board), so the audit's disclosure is exercised with an injected saturated entry.
    audit = result["rows"][0]["evidence"]["clipAudit"]
    audit.append({**audit[0], "anchorPosition": "above", "action": "disclose saturation"})
    output = v.score(result, frozen)
    manifest = {item["rule"]: item["status"] for item in output["manifest"]}
    assert manifest["route dominance filter (E88)"] == "fired" and manifest["quality clipping audit (E110)"] == "fired"
    assert manifest["Plan exploratory label (E61)"] == "passed" and manifest["subset scoring (O17)"] == "vacuous"


def test_partial_component_rows_are_flagged():
    agents = documents()["codingAgents"]
    agents["configurations"].append({"label": "Agent - C (max)", "meanCostPerTaskUsd": 1.0, "components": []})
    mapping = documents()["configurationMap"]
    pages = [page("a-max", 1.0), page("b-max", 4.0), page("c-max", 0.5)]
    pages[2]["model"]["intelligenceIndexCost"]["total"] = 1.0  # fails reconciliation: unresolved Index components
    result, frozen = scored(codingAgents=agents, configurationMap=mapping, snapshot={"pages": pages})
    output = v.score(result, frozen)
    assert {item["rule"]: item["status"] for item in output["manifest"]}["partial component flag (E37)"] == "fired"


def test_cost_influence_flag_fires_when_quality_dominates():
    pages = [page("a-max", 1.0, hleDiamond=0.0, terminalBenchScience=0.0, frontierphysics=0.0),
             page("b-max", 1.0001, hleDiamond=1.0, terminalBenchScience=1.0, frontierphysics=1.0), page("c-max", 0.5)]
    agents = documents()["codingAgents"]
    agents["configurations"][1]["meanCostPerTaskUsd"] = 2.0
    result, frozen = scored(snapshot={"pages": pages}, codingAgents=agents)
    output = v.score(result, frozen)
    assert {item["rule"]: item["status"] for item in output["manifest"]}["cost influence flag (E91)"] == "fired"


def test_quality_agreement_and_drift_on_real_panels():
    result, frozen = scored()
    agreement = v._quality_agreement(result["rows"])
    assert agreement["panel"] == ["a", "b", "c"]  # O36/O37: every row has Bug Hunt, the one independent leaf
    assert v._group_drift(result["rows"])["panel"] == ["a", "b", "c"]

    def row(identifier, displayed, bug, tb):
        observations = {"bugHunt": q.Observation(bug), "terminalBench": q.Observation(tb)}
        return {"id": identifier, "evidence": {"observations": observations}, "summary": q.summarize(observations).__class__(**{**q.summarize(observations).__dict__, "displayed": displayed})}

    matched = v._quality_agreement([row("x", 50.0, 40.0, 40.0), row("y", 60.0, 50.0, 50.0), row("z", 70.0, 60.0, 60.0)])
    assert matched["panel"] == ["x", "y", "z"] and matched["tau"] == pytest.approx(1.0)


def agreement_row(identifier, bug, tb, **aa):
    observations = {"bugHunt": q.Observation(bug), "terminalBench": q.Observation(tb), **{key: q.Observation(z) for key, z in aa.items()}}
    return {"id": identifier, "evidence": {"observations": observations}, "summary": q.summarize(observations)}


def test_quality_substitution_agreement_holds_cost_fixed_and_swaps_quality():
    rows = [agreement_row("x", 40.0, 40.0), agreement_row("y", 50.0, 50.0), agreement_row("z", 60.0, 60.0), agreement_row("solo", 90.0, 90.0)]
    del rows[3]["evidence"]["observations"]["bugHunt"]  # off the matched panel (Bug Hunt is the one independent leaf, O37)
    # Displayed value orders z > y > x on both bases; with Q_ind swapped in, x's cheap cost puts it first on the Plan basis.
    per_row = {
        "x": {"api": {"value": 10.0, "costScore": 50.0}, "plan": {"value": 10.0, "costScore": 100.0}},
        "y": {"api": {"value": 20.0, "costScore": 50.0}, "plan": {"value": 20.0, "costScore": 0.0}},
        "z": {"api": {"value": 30.0, "costScore": 50.0}, "plan": {"value": 30.0, "costScore": 0.0}},
        "solo": {"api": {"value": 99.0, "costScore": 50.0}, "plan": {"value": 99.0, "costScore": 50.0}},
    }
    result = v._substitution_agreement(rows, per_row)
    assert result["api"]["panel"] == ["x", "y", "z"] and result["api"]["tau"] == pytest.approx(1.0)
    assert result["api"]["label"].startswith("quality-substitution value agreement, api basis")
    # Plan: substituted values x = 0.25*100 + 0.75*40 = 55, y = 37.5, z = 45 -> x > z > y against displayed z > y > x.
    assert result["plan"]["tau"] == pytest.approx(-1.0 / 3.0)


def test_disjoint_evidence_agreement_compares_aa_only_with_independent_only_quality():
    rows = [
        agreement_row("x", 40.0, 40.0, frontierCode=30.0, gdpPdf=30.0),
        agreement_row("y", 50.0, 50.0, frontierCode=50.0),
        agreement_row("z", 60.0, 60.0, frontierCode=70.0, omniscience=70.0),
        agreement_row("none", 70.0, 70.0),  # no AA-executed leaf: left out of the panel
    ]
    del rows[3]["evidence"]["observations"]["terminalBench"]  # Terminal-Bench is AA's run since O37
    result = v._disjoint_agreement(rows)
    assert result["panel"] == ["x", "y", "z"] and result["excluded"] == ["none"] and result["tau"] == pytest.approx(1.0)
    assert result["label"].startswith("disjoint-evidence agreement (restricted evidence comparison")
    assert result["retainedLeaves"]["independent"] == {"bugHunt": 100.0}
    assert set(result["retainedLeaves"]["aaExecuted"]) == {leaf.key for leaf in q.LEAVES if leaf.source == "aa"}


def test_policy_cohort_bar_is_a_sensitivity_over_frontier_families():
    """E199: the bar recomputed over frontier and near-frontier rows only, with its API result, or unavailable."""

    result, frozen = scored()
    policy = v.policy_cohort_bar(result, frozen)
    assert policy["status"] == "evaluated" and policy["bar"]["id"] == v.POLICY_BAR_ID and policy["api"]["status"] == "certified"
    for row in result["rows"][1:]:
        row["plotted"] = False
    assert v.policy_cohort_bar(result, frozen)["status"].startswith("unavailable") and v.frontier_anchor_diagnostic(result, frozen, {})["bar"]["status"].startswith("unavailable")
    for row in result["rows"][1:]:
        row["plotted"] = True
    for row in result["rows"]:
        row["cost"] = dict(row["cost"], fullCost=False)
    assert v.policy_cohort_bar(result, frozen)["api"] == {"status": "unevaluable"}


def test_the_bar_ladder_freezes_three_levels_with_the_median_first(monkeypatch):
    """O34: the lower quartile, median and upper quartile of the population, median first (the headline bar)."""

    monkeypatch.setattr(v, "quality_sd", lambda row: 1.5)  # E352: the setter's SD freezes with the bar
    rows = [{"id": f"r{index}", "summary": SimpleNamespace(displayed=value, provisional=False)} for index, value in enumerate((10.0, 20.0, 30.0, 40.0, 50.0))]
    population, bars = v.bar_levels({"rows": rows})
    assert [bar["id"] for bar in bars] == [v.BAR_ID, "bar:lower-quartile-quality", "bar:upper-quartile-quality"]
    assert [bar["levelConfiguration"] for bar in bars] == ["r2", "r1", "r3"] and population == ["r0", "r1", "r2", "r3", "r4"]
    assert [bar["levelSd"] for bar in bars] == [1.5, 1.5, 1.5]


def test_freeze_with_fewer_than_two_population_rows_pins_no_bar():
    """E192: a bar met by one configuration compares nothing, so fewer than two population rows pin no bar."""

    result = assembled()
    for row in result["rows"][1:]:
        row["summary"] = q.summarize({"frontierCode": q.Observation(50.0)})  # b and c become provisional
    frozen = v.freeze(result, frozen_at="d")
    assert frozen["barReferences"] == [] and frozen["barPolicy"]["bars"] == [] and frozen["barPolicy"]["population"] == ["a"]


def test_bar_is_a_quality_level_that_is_never_its_own_answer():
    """E192: at freeze at least two population rows are at or above the level, and the median row competes like any other."""

    result = assembled()
    frozen = v.freeze(result, frozen_at="2026-10-19")
    level = frozen["barReferences"][0]["level"]
    assert sum(row["summary"].displayed >= level for row in result["rows"] if row["id"] in frozen["barPolicy"]["population"]) >= 2
    bar = v.interval_outputs(result, frozen, "api")["bars"][0]
    assert bar["reference"]["id"] == v.BAR_ID and set(bar["rows"]) == {"a", "b"}
    # a qualifies only possibly: its quality interval straddles its own displayed quality, which set the level.
    assert bar["rows"]["a"]["possible"] == "certified" and bar["rows"]["a"]["confirmed"] == "disproved"
    # E198: the result counts the configurations that can qualify and gives each row's displayed margin to the level.
    assert bar["possibleQualifierN"] == 2 and bar["comparison"] == "compares 2 configurations that can qualify"
    assert bar["rows"]["a"]["displayedMargin"] == pytest.approx(0.0) and bar["rows"]["b"]["displayedMargin"] > 0
    high = json.loads(json.dumps(frozen))
    high["barReferences"][0]["level"] = 100.5
    assert v.interval_outputs(result, high, "api")["bars"][0]["comparison"] == v.VACUOUS_COMPARISON
    result["rows"][0]["summary"] = q.summarize({})
    assert v.interval_outputs(result, frozen, "api")["bars"][0]["rows"]["a"]["displayedMargin"] is None


def test_bar_reference_selection_is_registered_and_outcome_independent(monkeypatch):
    """E156: input order cannot change the reference; bar outcomes are never computed at selection; provisional rows are excluded."""

    result = assembled()
    frozen = v.freeze(result, frozen_at="2026-10-19")
    policy = frozen["barPolicy"]
    assert policy["policyId"] == "quality-quartile-ladder" and policy["version"] == 3 and policy["selectionCutoff"] == "2026-10-19"
    assert policy["bars"] == [{key: item[key] for key in ("id", "level", "levelConfiguration")} for item in frozen["barReferences"]]
    reordered = dict(result, rows=list(reversed(result["rows"])))
    assert v.freeze(reordered, frozen_at="2026-10-19")["barReferences"] == frozen["barReferences"]

    def refuse(*_args, **_kwargs):
        raise AssertionError("bar outcomes must not be computed while selecting the reference")

    monkeypatch.setattr(v.intervals, "cheapest_above_bar", refuse)
    assert v.freeze(result, frozen_at="2026-10-19")["barReferences"] == frozen["barReferences"]
    for row in result["rows"]:
        row["summary"] = q.summarize({"frontierCode": q.Observation(50.0)})  # every row provisional
    assert v.freeze(result, frozen_at="2026-10-19")["barReferences"] == []


def test_score_handles_rows_without_cost_and_empty_workloads():
    # c keeps every leaf (O36) but AA publishes no Index evaluation costs for it.
    result = assembled(snapshot={"pages": [page("a-max", 1.0), page("b-max", 4.0), page("c-max", 0.5, intelligenceIndexEvaluations=[], intelligenceIndexCost=None)]})
    frozen = v.freeze(result, frozen_at="d")
    frozen["workloads"]["unused"] = json.loads(json.dumps(frozen["workloads"][result["mainWorkload"]]))
    output = v.score(result, frozen)
    row_c = next(row for row in output["rows"] if row["id"] == "c")
    assert row_c["api"]["costScore"] is None and row_c["api"]["rank"] is None
    assert [item["workload"] for item in output["gates"]["clip"]["api"]] == [result["mainWorkload"]]


def test_interval_outputs_without_api_rows():
    result, frozen = scored()
    for row in result["rows"]:
        row["cost"] = dict(row["cost"], fullCost=False)
    assert v.interval_outputs(result, frozen, "api")["reason"] == "no row has FullCost on the main workload"


def test_scenarios_hash_attach_and_bar_labels():
    result, frozen = scored()
    panel = v.scenario_panel(result, "api")
    assert [item.row for item in panel] == ["a", "b"]
    assert panel[0].leaves["frontierCode"].family == panel[1].leaves["frontierCode"].family
    document = v.run_scenarios(result, frozen, n=200, seed=7)
    assert document["inputHash"] == v.scenario_hash(result, frozen, n=200, seed=7)
    assert [run["stratum"] for run in document["results"]["api"]] == ["S0", "S1", "S2", "S1", "S1M", "S1T", "S1T"]
    assert document["results"]["api"][-1]["alternative"] is True  # O154: S1T's recentred alternative
    shift = document["samplingMeanShift"]["frontierCode"]
    assert shift["postClipRow"] in {"a", "b"} and isinstance(shift["maxPostClipShift"], float)  # E303
    assert shift["row"] in {"a", "b"} and 0.0 <= shift["clipRate"] <= 1.0
    # Reviewer 102: clipped-normal kernels report their realised displacement too (no posterior shift of their own).
    kernel = scenarios.Kernel("normal", (99.0, 5.0, 0.0, 100.0), None, scenarios.TASK_SAMPLING)
    normal = v.sampling_mean_shift([scenarios.RowInputs("n", {"bugHunt": kernel, "hle": scenarios.Kernel("fixed", (50.0,))}, scenarios.Kernel("fixed", (1.0,)))], 3)
    assert normal["bugHunt"]["maxShift"] == 0.0 and normal["bugHunt"]["maxPostClipShift"] < 0.0 and normal["bugHunt"]["clipRate"] > 0.0
    assert "hle" not in normal  # a fixed kernel has no sampling displacement
    # O39: S1T redraws every observed leaf with its task-sampling noise.
    sampled = {item.row: item for item in v.scenario_panel(result, "api", sampling=True)}
    # O142: a binomial leaf draws from its Jeffreys Beta posterior; AA-Omniscience's three-outcome index keeps the clipped normal,
    # at published precision (O220 retired GDPval-AA, the one analyst-derived kernel).
    assert sampled["a"].leaves["frontierCode"].family == "beta" and sampled["a"].leaves["omniscience"].family == "normal"
    assert sampled["a"].leaves["omniscience"].derivation == scenarios.PUBLISHED_PRECISION
    tasks = v.SAMPLING_TASKS["frontierCode"]
    alpha, beta, published = sampled["a"].leaves["frontierCode"].params
    assert alpha + beta == pytest.approx(tasks + 1.0) and published == result["rows"][0]["evidence"]["observations"]["frontierCode"].z
    assert shift["maxShift"] == pytest.approx(max((scenarios.mean_shift(*item.leaves["frontierCode"].params) for item in sampled.values()), key=abs))
    assert not v.binomial_leaf("omniscience", {}) and not v.binomial_leaf("vibeCode", {"stderr": 1.0})
    assert document["results"]["api"][-1]["variedTargets"] == ["identification convention", "task sampling (independent-task approximation)"]
    assert document["streamDescriptions"]["S0"] == "published-record reporting precision" and len(document["notQuantified"]) == 1
    assert document["barLabels"][0]["status"] == "evaluated"
    current = v.attach_scenarios(v.score(result, frozen), document, document["inputHash"])
    assert current["scenarios"]["status"] == "current" and current["gates"]["hold"] is False
    stale = v.attach_scenarios(v.score(result, frozen), document, "other")
    assert stale["scenarios"]["status"].startswith("stale") and stale["gates"]["hold"] is True
    missing = v.attach_scenarios(v.score(result, frozen), None, "x")
    assert missing["scenarios"] == {"status": "missing"} and missing["manifest"][-1]["status"] == "fired"
    assert document["barLabels"][0]["level"] == frozen["barReferences"][0]["level"]
    # E19/E34/E122: the named S2 branches are listed; one agent per configuration leaves the harness band unevaluable.
    band, cache, price = document["namedBranches"]
    assert band["status"] == "unevaluable" and band["width"] is None and "results" not in band
    assert cache["status"] == price["status"] == "unevaluable" and cache["id"].startswith("cache-hit")
    # E87: every row of every stream publishes its dispersion decomposition.
    assert document["results"]["api"][0]["rows"]["a"]["dispersion"]["status"] == "defined"


def test_harness_band_runs_a_named_s2_branch_when_a_configuration_has_two_agents():
    rows = [
        {"model": "M (max)", "agent": "Terminus 2", "resolutionRatePct": 50.0},
        {"model": "M (max)", "agent": "Claude Code", "resolutionRatePct": 58.0},
        {"model": "N (high)", "agent": "Terminus 2", "resolutionRatePct": 40.0},
        {"model": "N (high)", "agent": "Codex", "resolutionRatePct": 44.0},
        {"model": "N (high)", "agent": "Muse Code", "resolutionRatePct": None},
        {"model": "Solo (max)", "agent": "Codex", "resolutionRatePct": 70.0},
    ]
    band = v.harness_band(rows)
    assert band["status"] == "evaluated" and band["spreads"] == {"M (max)": 8.0, "N (high)": 4.0} and band["width"] == 6.0
    result, frozen = scored(tb4={"observedAt": "2026-10-19T00:00:00Z", "rows": rows})
    panel = {item.row: item for item in v.scenario_panel(result, "api", harness=6.0)}
    stressed = panel["a"].leaves["bugHunt"]  # O163: a's Bug Hunt z is its 52 bugs fixed (52 planted, 0 unplanted), unrescaled
    observed = result["rows"][0]["evidence"]["observations"]["bugHunt"].z
    assert observed == 52.0
    assert stressed.params == pytest.approx((observed - 3.0, observed + 3.0)) and stressed.target == scenarios.SPECIFICATION_STRESS
    assert panel["b"].leaves["bugHunt"].target == scenarios.SPECIFICATION_STRESS  # every Bug Hunt leaf, an O36 supplement included
    # E227: AA's single-harness Terminal-Bench and FrontierCode runs are not stressed (O37, O49).
    assert panel["a"].leaves["frontierCode"].target != scenarios.SPECIFICATION_STRESS and panel["a"].leaves["terminalBench"].target != scenarios.SPECIFICATION_STRESS
    gap = {**result["rows"][0], "evidence": {**result["rows"][0]["evidence"], "provenance": {**result["rows"][0]["evidence"]["provenance"], "terminalBench": {"agent": "Codex"}}}}
    assert v.agent_run_leaves(gap) == ["bugHunt", "terminalBench"]
    document = v.run_scenarios(result, frozen, n=50, seed=7)
    branch = document["namedBranches"][0]
    assert branch["results"]["api"]["stratum"] == "S2" and branch["results"]["plan"]["transfers"] == "off"
    assert document["inputHash"] != v.scenario_hash(scored()[0], frozen, n=50, seed=7)  # the band width is a scenario input


def test_subset_bridges_pair_full_rows_on_both_workloads_and_disclose_missing_shares():
    result, frozen = scored()
    output = v.score(result, frozen)
    (bridge,) = output["diagnostics"]["subsetBridges"]
    assert bridge["subsetRows"] == ["c"] and bridge["pairedRows"] == ["a", "b"] and bridge["missingComponents"] == ["coding-agent-index"]
    share = bridge["missingExpenditureShare"]["coding-agent-index"]
    assert share["n"] == 2 and share["min"] <= share["median"] <= share["max"] and bridge["direction"].startswith("not known")
    api = bridge["bases"]["api"]
    assert api["status"] == "evaluated" and set(api["rows"]) == {"a", "b"} and api["valueDifference"]["n"] == 2
    assert api["rows"]["a"]["fullValue"] == pytest.approx(next(row for row in output["rows"] if row["id"] == "a")["api"]["value"])
    assert api["exchangeRates"]["subset"]["anchorRatio"] != api["exchangeRates"]["main"]["anchorRatio"]
    # A subset workload without anchors reports their status; no expenditure evidence leaves the shares empty.
    unanchored = json.loads(json.dumps(frozen))
    subset = next(key for key, entry in unanchored["workloads"].items() if entry["role"] == "subset")
    unanchored["workloads"][subset].update(anchors={"api": None, "plan": None}, anchorStatus="unavailable: fewer than 2 complete-evidence references")
    per_row = {row["id"]: {basis: {"value": row[key]["value"]} for basis, key in (("api", "api"), ("plan", "planScore"))} for row in output["rows"]}
    (empty,) = v.subset_bridges(result, unanchored, per_row, {})
    assert empty["bases"]["api"] == {"status": "unavailable: fewer than 2 complete-evidence references"}
    assert empty["missingExpenditureShare"]["coding-agent-index"] == {"median": None, "min": None, "max": None, "n": 0}


def test_cost_component_family_registers_one_removal_per_admitted_unit():
    result, frozen = scored()
    family = v.score(result, frozen)["diagnostics"]["costComponentFamily"]
    assert [item["component"] for item in family] == result["admitted"] and {item["status"] for item in family} == {"evaluated"}
    assert all(item["component"] not in item["alternativeWorkload"]["components"] for item in family)


def test_workday_status_needs_an_evidenced_quota_schema():
    assert v.workday_status(None)["status"].startswith("not applicable")
    route = {"route": {"id": "r"}}
    assert v.workday_status(route) == {"status": "not evaluated: no evidenced quota schema for this route", "rule": v.WORKDAY_RULE}
    with pytest.raises(ValueError, match="E70 capacity program"):
        v.workday_status({"route": {"id": "r", "quotaSchema": {"windows": ["5h"]}}})
    result, frozen = scored()
    rows = {row["id"]: row for row in v.score(result, frozen)["rows"]}
    assert rows["b"]["plan"]["workday"]["status"].startswith("not evaluated") and rows["c"]["plan"]["workday"]["status"].startswith("not applicable")


def write_world(root: Path) -> Path:
    data = root / "data"
    for relative, content in {
        "aa/aa_v432_snapshot.json": documents()["snapshot"],
        "bug_hunt.json": documents()["bugHunt"],
        "tb4.json": documents()["tb4"],
        "aa/coding_agents_capture.json": documents()["codingAgents"],
        "aa/cost_charts_capture.json": documents()["costCharts"],
        "v3_configuration_map.json": documents()["configurationMap"],
        "aa/coding_agents_manifest.json": documents()["codingAgentsManifest"],
        "plan_cost_routes.json": {**documents()["planRoutes"], "evidencePolicy": {"reportingWindow": {"start": "2026-09-19", "end": "2026-10-19"}, "searchCutoff": "2026-10-19", "searchLog": [{"searchedOn": "2026-10-19"}]}},
        "price_records.json": documents()["priceRecords"],
        "leaf_evidence.json": documents()["leafEvidence"],
        "cognition_frontiercode.json": {"v1_1": {"data": {}}, "v2_0": {"data": {}}, "v2_0Map": {}},
        "fallback_prices.json": {"capturedAt": "2026-10-19T00:00:00Z", "models": {}},
        "swe_tracks.json": {"capturedAt": "2026-10-19T00:00:00Z", "sources": {}, "records": []},
        "aa_frontier_capture.json": {"captured_at": "2026-10-18T00:00:00Z", "points": []},
        # The roster is a bare JSON list; the Bug Hunt scoreboard is the O31 roster-check input.
        "aa_mapping.json": [{"id": item["id"], "displayName": item["name"]} for item in CONFIGURATIONS],
        "bug_hunt_scoreboard.json": {"capturedAt": "2026-10-21T06:30:00Z", "sourceUpdated": "2026-10-17", "rows": [{"model": "A (max effort)", "fixedOf105": 52.0, "extras": 0.0}]},
        "aa/aa_previous_capture.json": {"capturedAt": "2026-10-12T00:00:00Z", "sha256": "0" * 64, "pages": []},
        "source_rereads.json": {"recordedOn": "2026-10-19", "rereads": []},
        "plan_reports.json": {"recordedOn": "2026-10-19", "reports": []},
        "aa/aa_footnote_register.json": documents()["aaFootnotes"],
        "scores.json": {
            "models": [{"id": item["id"], "name": item["name"], "aaVariant": item["effort"], "aaSlug": item["aaSlug"], "rankingEligible": True,
                        "rankingInclusionReasons": ["Plotted on or within the near gap of AA's rendered frontier (O51)"]} for item in CONFIGURATIONS]
            + [{"id": "out", "name": "Out", "aaSlug": "out", "rankingEligible": False, "rankingInclusionReasons": []}],
        },
    }.items():
        target = data / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        # I61 L2: every evidence artifact carries an instant; a fixture without one is stamped on the release day.
        if isinstance(content, dict) and not any(isinstance(content.get(field), str) for field in (*v.CAPTURE_FIELDS, "captured_at", "reviewedOn", "recordedOn")):
            content = {**content, "capturedAt": "2026-10-19T00:00:00Z"}
        target.write_text(json.dumps(content))
    return data


def test_command_line_freeze_scenarios_and_build(tmp_path, capsys, monkeypatch):
    data = write_world(tmp_path)
    monkeypatch.setenv("VALUERANK_NOW", "2026-10-19T12:00:00Z")
    assert v.main(["freeze"], data=data) == 0
    # O226: the fixture's one ranking is the default (common-leaf) one, whose files keep their suffix (FILE_TRACK is max).
    assert json.loads(capsys.readouterr().out)["wrote"] == "data/v3_frozen_common.json"
    configurations = v.configurations_from_scores(json.loads((data / "scores.json").read_text()))
    assert v.build(configurations, data, release_day=DAY)["scenarios"]["status"] == "missing"
    assert v.main(["scenarios", "--scenarios", "100"], data=data) == 0
    built = v.build(configurations, data, release_day=DAY)
    assert built["scenarios"]["status"] == "current" and built["scenarios"]["scenarios"] == 100
    assert v.scenario_seed(DAY) == 20261019


def test_dual_run_scores_one_evidence_set_on_two_anchor_versions(tmp_path, capsys, monkeypatch):
    """O12/E197: a re-anchoring publishes old- and new-anchor results side by side, bars included."""

    result, frozen = scored()
    wider = json.loads(json.dumps(frozen))
    wider["anchorVersion"] = "v3-next"
    for entry in wider["workloads"].values():
        for basis in ("api", "plan"):
            entry["anchors"][basis].update(high=entry["anchors"][basis]["high"] * 4)
    document = v.dual_run(result, frozen, wider)
    assert document["previousAnchorVersion"] == frozen["anchorVersion"] and document["anchorVersion"] == "v3-next"
    row = next(item for item in document["rows"] if item["row"] == "a")
    assert row["api"]["current"]["costScore"] > row["api"]["previous"]["costScore"]
    assert document["bars"]["api"]["previous"][0]["reference"]["id"] == v.BAR_ID and "previous" in document["bars"]["plan"]
    data = write_world(tmp_path)
    monkeypatch.setenv("VALUERANK_NOW", "2026-10-19T12:00:00Z")
    assert v.main(["freeze"], data=data) == 0
    capsys.readouterr()
    previous = tmp_path / "previous.json"
    previous.write_text((data / v.track_file(v.FROZEN_FILE, q.DEFAULT_TRACK)).read_text())
    assert v.main(["dual-run", "--previous", str(previous)], data=data) == 0
    dual = v.track_file(v.DUAL_RUN_FILE, q.DEFAULT_TRACK)  # O226: the default ranking's file carries its suffix
    assert json.loads(capsys.readouterr().out)["wrote"] == f"data/{dual}"
    assert all(item["api"]["previous"] == item["api"]["current"] for item in json.loads((data / dual).read_text())["rows"])
    with pytest.raises(SystemExit):
        v.main(["dual-run"], data=data)


def test_module_entry_point(tmp_path, monkeypatch):
    data = write_world(tmp_path)
    monkeypatch.setenv("VALUERANK_NOW", "2026-10-19T12:00:00Z")
    monkeypatch.setattr(v, "DATA", data)
    monkeypatch.setattr(sys, "argv", ["value_v3", "freeze"])
    monkeypatch.setattr("valuerank.paths.DATA", data)
    with pytest.raises(SystemExit) as stop:
        runpy.run_module("valuerank.value_v3", run_name="__main__")
    assert stop.value.code == 0


def test_json_default_rejects_unknown_objects():
    with pytest.raises(TypeError, match="not JSON serializable: object"):
        v._json_default(object())


def test_terminal_bench_same_harness_diagnostic():
    """E125/O37: rows whose Terminal-Bench leaf is a tbench.ai gap fill are harness-mixed; AA's run is compared with tbench.ai."""

    tb4 = [
        {"model": "Opus 5.5 (max)", "agent": "Claude Code", "resolutionRatePct": 64.0},
        {"model": "Sonnet 5.5 (max)", "agent": "Terminus 2", "resolutionRatePct": 50.0},
        {"model": "Haiku 5.5 (max)", "agent": "Terminus 2", "resolutionRatePct": 30.0},
    ]
    rows = []
    for model_id in ("claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"):
        evidence = v.leaf_evidence(model_id, "max", {}, tb4, None)
        rows.append({"id": model_id, "effort": "max", "evidence": evidence})
    rows[0]["evidence"] = v.leaf_evidence("claude-opus-5-5", "max", {"terminalBench41": 0.6}, tb4, None)  # AA's own run
    result = v._tb_same_harness(rows, tb4)
    assert result["defaultHarness"] == "mini-SWE-agent" and result["harnessMixed"] == ["claude-haiku-5-5", "claude-sonnet-5-5"]
    assert result["restricted"] == {"claude-opus-5-5": 64.0, "claude-sonnet-5-5": 50.0, "claude-haiku-5-5": 30.0}
    assert result["agreement"]["panel"] == ["claude-haiku-5-5", "claude-opus-5-5", "claude-sonnet-5-5"]


def test_abstention_sensitivity_and_demand_registry():
    # The index reconstructs from the rates (reviewer 78): I = 100 [0.2 - 0.75 (1 - 0.2)] = -40.
    pages = [page("a-max", 1.0, omniscience=-40.0, omniscienceAccuracy=0.2, omniscienceHallucinationRate=0.75), page("b-max", 4.0), page("c-max", 0.5)]
    del pages[2]["model"]["omniscience"]
    # O36: c lacks the Omniscience leaf after a logged search, so it is listed, not scored.
    result, frozen = scored(snapshot={"pages": pages}, leafEvidence=searched("c"))
    assert result["incomplete"] == [{"id": "c", "name": "C", "effort": "max", "missing": ["omniscience"]}]
    output = v.score(result, frozen)
    sensitivity = output["diagnostics"]["omniscienceAbstentionSensitivity"]
    assert sensitivity["rule"] == "z_pen = max(0, I)" and sensitivity["rankChanges"]["panel"] == ["a", "b"]
    rows = {row["id"]: row for row in output["rows"]}
    assert rows["a"]["quality"]["leaves"]["omniscience"]["abstentionPenalisedZ"] == 0.0
    assert rows["a"]["quality"]["leaves"]["omniscience"]["unansweredOrPartialShare"] == pytest.approx(0.8 * 0.25)
    # O220 retired the E181 GDPval-AA logistic sensitivity with the leaf.
    assert "gdpvalLogisticSensitivity" not in output["diagnostics"] and "gdpvalMovement" not in output["diagnostics"]
    # E128: with every question correct nothing is unanswered (the conditional hallucination rate is undefined).
    perfect = [page("a-max", 1.0, omniscience=100.0, omniscienceAccuracy=1.0, omniscienceHallucinationRate=None), page("b-max", 4.0), page("c-max", 0.5, omniscience=None)]
    perfect_rows = {row["id"]: row for row in v.score(*scored(snapshot={"pages": perfect}, leafEvidence=searched("c")))["rows"]}
    assert perfect_rows["a"]["quality"]["leaves"]["omniscience"]["unansweredOrPartialShare"] == 0.0
    registry = rows["a"]["demandRegistry"]
    assert set(registry["populations"]) == {"intelligence-index", basket.CODING_AGENT_INDEX}
    index_population = registry["populations"]["intelligence-index"]
    assert index_population["residualComponents"] == list(basket.INDEX_RESIDUAL_TASKS) and index_population["componentOutputTokens"] == {}
    assert index_population["outputEqualsReasoningPlusAnswer"] is None
    stability = output["diagnostics"]["anchorStability"]
    assert stability["exchangeRateSeries"][0]["anchorVersion"] == frozen["anchorVersion"]
    tokens = v.demand_registry(
        {"intelligenceIndexEvaluations": [{"slug": "terminal-bench-science", "outputTokensPerTask": 10.0}, {"slug": "frontierphysics", "outputTokensPerTask": 1.0}],
         "canonicalIntelligenceIndexTokenCount": {"input": 9, "output": 5, "reasoning": 3, "answer": 2}},
        ["terminal-bench-science", "gdp-pdf"],
    )
    population = tokens["populations"]["intelligence-index"]
    # Residual (excluded) evaluations keep their demand outside W; the Coding Agent Index is not admitted here.
    assert population["componentOutputTokens"] == {"terminal-bench-science": 700.0, "frontierphysics": 54.0}
    assert population["scoredComponents"] == ["gdp-pdf", "terminal-bench-science"]
    assert population["outputEqualsReasoningPlusAnswer"] is True and set(tokens["populations"]) == {"intelligence-index"}
    assert tokens["tokenOntology"]["canonicalIntelligenceIndexTokenCount.output"]["mapping"] == "inclusive"
    # E307: each admitted component outside the Index is its own population; the registry covers exactly the admitted set.
    wider = v.demand_registry({}, ["gdp-pdf", "coding-agent-index", "itbench-aa"])
    assert set(wider["populations"]) == {"intelligence-index", "coding-agent-index", "itbench-aa"}
    with pytest.raises(ValueError, match="E307"):
        v.demand_registry({}, ["gdp-pdf", "not-a-component"])


def test_unknown_fees_are_written_as_null():
    routes = documents()["planRoutes"]
    del routes["routes"][0]["planPriceUsd"]
    result, frozen = scored(planRoutes=routes)
    row_a = next(row for row in v.score(result, frozen)["rows"] if row["id"] == "a")
    assert row_a["plan"]["comparisonTuples"]["plan-a"][-1] is None
    json.dumps(row_a, allow_nan=False)


def test_deletion_branches_renormalise_the_remaining_observed_leaves():
    """E146: displayed-score deletion sensitivity per registered branch; leave-AA-out is not identifiable today."""

    branches = {item["id"]: item for item in v.deletion_branches()}
    assert len(branches) == len(q.LEAVES) + 2
    # E178: the basket-scope branch removes the leaves of the benchmarks O15 excludes from the cost basket.
    assert sorted(branches["basket-scope"]["removed"]) == ["frontierPhysics", "hle", "omniscience"] and len(basket.INDEX_RESIDUAL_TASKS) == 3
    assert branches["leave-out:bugHunt"]["labels"] == ["leave-one-benchmark-out", "leave-one-source-out"]
    assert branches["leave-out:frontierCode"]["labels"] == ["leave-one-benchmark-out"]
    observations = {"frontierCode": q.Observation(80.0), "bugHunt": q.Observation(20.0)}
    assert v.deletion_quality(observations, {"bugHunt"}) == pytest.approx(80.0)
    assert v.deletion_quality(observations, {"frontierCode", "bugHunt"}) is None
    result, frozen = scored()
    sensitivity = {item["id"]: item for item in v.score(result, frozen)["diagnostics"]["deletionSensitivity"]}
    aa_out = sensitivity["leave-source-out:Artificial Analysis"]
    # O37: Bug Hunt is the only leaf another party runs, so leave-AA-out retains its 15% of the nominal weight (O49).
    assert aa_out["status"] == "not identifiable under the coverage rule" and aa_out["retainedNominalWeight"] == pytest.approx(0.15)
    deep = sensitivity["leave-out:frontierCode"]
    assert deep["status"] == "evaluated" and deep["retainedNominalWeight"] == pytest.approx(0.75)
    assert sensitivity["basket-scope"]["status"] == "evaluated" and sensitivity["basket-scope"]["retainedNominalWeight"] == pytest.approx(0.8333, abs=1e-4)  # O220: Omniscience 10 + HLE-Diamond and FrontierPhysics 10/3 each removed
    assert deep["bases"]["api"]["rankChanges"]["panel"] == ["a", "b", "c"] and deep["unevaluableRows"] == []
    rows = [{"id": "x", "evidence": {"observations": {"frontierCode": q.Observation(50.0)}}}]
    per_row = {"x": {"api": {"value": 40.0, "costScore": 20.0}, "plan": {"value": None, "costScore": None}}}
    crafted = {item["id"]: item for item in v._deletion_sensitivity(rows, per_row)}
    assert crafted["leave-out:frontierCode"]["unevaluableRows"] == ["x"]
    assert crafted["leave-out:frontierCode"]["bases"]["api"]["kendallTauB"] is None
    assert crafted["leave-out:bugHunt"]["bases"]["plan"]["rankChanges"]["panel"] == []


def test_bar_labels_fail_when_the_compiled_dependency_graph_is_not_the_registered_one(monkeypatch):
    """E147: v1 registers singleton components; a shared varying primitive fails the build."""

    result, frozen = scored()
    original = v.scenario_panel

    def linked(assembled_, basis):
        panel = original(assembled_, basis)
        for item in panel:
            item.meta["sharedPrimitives"] = ["price-list"]
        return panel

    monkeypatch.setattr(v, "scenario_panel", linked)
    with pytest.raises(ValueError, match="registered kernel-check object"):
        v.bar_labels(result, frozen, seed=1, batch=50)


def test_standing_cost_removal_has_fixed_and_recalibrated_calculations():
    """E64/E149: AA's Index-run Terminal-Bench cost removed, scored on the original and on rebuilt anchors."""

    result, frozen = scored()
    output = v.score(result, frozen)
    removal = output["diagnostics"]["costRemoval"]
    assert removal["status"] == "evaluated" and removal["component"] == "terminalbench-4-1"
    assert "terminalbench-4-1" not in removal["alternativeWorkload"]["components"]
    api, plan = removal["bases"]["api"], removal["bases"]["plan"]
    assert api["fixedAnchors"]["label"] == v.FIXED_ANCHOR_LABEL and api["multiplePolicy"] is None
    assert plan["multiplePolicy"] == v.FIXED_MULTIPLE_LABEL
    assert api["recalibrated"]["rankChanges"]["panel"] == ["a", "b"]
    assert api["recalibrated"]["anchors"]["high"] < frozen["workloads"][result["mainWorkload"]]["anchors"]["api"]["high"]
    # Uniform per-task costs make the removal proportional: no rank changes on either calculation.
    assert api["fixedAnchors"]["rankChanges"]["maxAbsChange"] == 0 and api["recalibrated"]["rankChanges"]["maxAbsChange"] == 0
    per_row = {row["id"]: {basis: {"value": None} for basis in v.BASES} for row in result["rows"]}
    assert v.cost_removal(result, frozen, per_row, component="frontiercode") == {"component": "frontiercode", "status": "not in the admitted basket"}


def test_cost_removal_is_typed_by_basis():
    """E152 fixture: API basket 100 with Index-run Terminal-Bench 20 and displayed multiple 4 -> Plan 25, removal (100 - 20) / 4 = 20."""

    def component(cost):
        return basket.component_cost(cost, completeness=basket.COMPLETE, source="s")

    route_ = {"id": "p", "valueMultiple": 4.0}
    row = {"components": {"scicode": component(80.0), "terminalbench-4-1": component(20.0)}, "routeSelection": {"selected": {"route": route_}}}
    full, removed = ["scicode", "terminalbench-4-1"], ["scicode"]
    assert v.basis_cost_on(row, full, "plan") == 25.0 and v.basis_cost_on(row, removed, "plan") == 20.0  # never 25 - 20 = 5
    assert v.basis_cost_on(row, removed, "api") == 80.0  # scored only against API anchors
    unrouted = dict(row, routeSelection={"selected": None})
    assert v.basis_cost_on(unrouted, removed, "plan") is None  # O224: no route, no Plan cost


def test_cost_kernels_derive_the_basket_cost_from_component_draws():
    """E154: two rounded components are drawn separately and summed with the exact part; never one uniform on the sum."""

    def component(cost, half=0.0):
        return basket.component_cost(cost, half_width=half, completeness=basket.COMPLETE, source="s")

    components = {"scicode": component(100.0), "frontiercode": component(10.0, 0.5), "itbench-aa": component(20.0, 0.5)}
    row = {"components": components, "cost": {**basket.row_cost(components, list(components)), "components": list(components)}}
    kernel = v._cost_kernel(row, 130.0)
    assert kernel.family == "uniform-sum" and kernel.params == (100.0, (9.5, 10.5), (19.5, 20.5))
    halved = v._cost_kernel(row, 65.0)  # a Plan cost at multiple 2 scales every term
    assert halved.params == (50.0, (4.75, 5.25), (9.75, 10.25))
    single = {"components": {"scicode": component(100.0), "frontiercode": component(10.0, 0.5)}}
    single["cost"] = basket.row_cost(single["components"], list(single["components"]))
    assert v._cost_kernel(single, 110.0) == v._kernel(109.5, 110.5, 110.0)


def test_valuation_contract_and_cost_boundary():
    """E157/E158: AA's category-linear valuation; banded tariffs leave tariff-corrected valuation unidentified;
    each component's charge classes, with only documented exclusions."""

    flagged = v.valuation_contract("higher long-context pricing not reflected")
    assert flagged["tariffCorrectedValuation"].startswith("unidentified") and flagged["providerBillingRule"].startswith("banded")
    plain = v.valuation_contract(None)
    assert plain["providerBillingRule"] == "not recorded" and plain["valuationSufficiency"].startswith("category totals sufficient")
    assert v.cost_boundary("gdp-pdf")["preparation"] == "excluded" and v.cost_boundary("gdp-pdf")["contestantModelTokens"] == "included"
    assert v.cost_boundary("scicode")["executionEnvironment"] == "unknown"
    result, frozen = scored()
    output = v.score(result, frozen)
    assert output["costBoundary"]["label"].startswith("contestant-model API token cost")
    assert set(output["costBoundary"]["components"]) == set(result["admitted"])
    rows = {row["id"]: row for row in output["rows"]}
    assert rows["b"]["valuation"]["providerBillingRule"] == "not recorded"  # the caveated row is covered by the O94 test


def test_evidence_bundle_hashes_every_input_artifact(tmp_path, monkeypatch):
    """E159: each artifact's content hash, capture time and extractor; each leaf points to its artifact and field."""

    data = write_world(tmp_path)
    monkeypatch.setenv("VALUERANK_NOW", "2026-10-19T12:00:00Z")
    assert v.main(["freeze"], data=data) == 0
    bundle = v.evidence_bundle(data)
    # O226: the fixture's one ranking is the default common-leaf one, whose anchors keep their own key (FILE_TRACK is max).
    assert [item["key"] for item in bundle["artifacts"]] == [*v.EVIDENCE_FILES, "anchors:common"]
    snapshot = bundle["artifacts"][0]
    import hashlib
    assert snapshot["sha256"] == hashlib.sha256((data / "aa/aa_v432_snapshot.json").read_bytes()).hexdigest()
    assert snapshot["capturedAt"] == "2026-10-19T00:00:00Z" and bundle["artifacts"][-1]["capturedAt"] == "2026-10-19"
    by_key = {item["key"]: item for item in bundle["artifacts"]}
    # I61 L2: the roster, a bare list, takes the instant of the frontier capture it is derived from.
    assert by_key["roster"]["artifact"] == "data/aa_mapping.json" and by_key["roster"]["capturedAt"] == "2026-10-18T00:00:00Z"
    assert by_key["roster"]["sha256"] == hashlib.sha256((data / "aa_mapping.json").read_bytes()).hexdigest()
    assert by_key["bugHuntScoreboard"]["artifact"] == "data/bug_hunt_scoreboard.json" and by_key["bugHuntScoreboard"]["capturedAt"] == "2026-10-21T06:30:00Z"
    assert len(bundle["bundleHash"]) == 64
    configurations = v.configurations_from_scores(json.loads((data / "scores.json").read_text()))
    built = v.build(configurations, data, release_day=DAY)
    assert built["evidenceBundle"]["bundleHash"] == bundle["bundleHash"]
    leaves = {row["id"]: row["quality"]["leaves"] for row in built["rows"]}
    assert leaves["a"]["gdpPdf"]["evidence"] == {"artifact": "data/aa/aa_v432_snapshot.json", "locator": "pages[model.slug=a-max].model.gdpPdfAllPass", "publishedValue": 0.5}
    assert "gdpval" not in leaves["a"] and "lcr" not in leaves["a"]  # O220: captured on the page, not scored
    assert leaves["a"]["bugHunt"]["evidence"]["locator"] == "models[modelId=a].fixedOf105 + models[modelId=a].extras"
    assert leaves["a"]["bugHunt"]["evidence"]["artifact"] == "data/bug_hunt.json"


def test_swe_tracks_extractor_names_this_releases_builders():
    """E159 / T-CONFIRM4-r249 side note: this release's data/swe_tracks.json was written by the 2026-12-27-refresh
    e4b builder from the 2026-12-26 board captures, carrying the VulcanBench/Argo-Bench records first written by
    the 2026-12-08 adoption script; every script path the extractor names must exist."""

    import re
    extractor = v.EVIDENCE_FILES["sweTracks"][1]
    assert "research/2026-12-27-refresh/third-party/e4b/build_third_party.py" in extractor
    assert "research/2026-12-08-adopt-vulcan-argo/update_tracks.py" in extractor
    named = re.findall(r"[A-Za-z0-9_./-]+\.py", extractor)
    assert named, extractor
    for relative in named:
        assert (v.ROOT / relative).is_file(), relative


def test_tb4_extractor_names_the_capture_this_releases_rebuild():
    """A-ROOTCAUSE-r249 item 6: data/tb4.json's source.captureMethod starts with 'rebuilt', so the
    extractor names rebuild_tbench_scrape.py (the live capture script stays named as the live
    path); every script path it names must exist."""

    import json
    import re
    extractor = v.EVIDENCE_FILES["tb4"][1]
    capture_method = json.loads((v.ROOT / "data/tb4.json").read_text())["source"]["captureMethod"]
    assert capture_method.startswith("rebuilt")
    assert "research/2026-12-27-refresh/third-party/tools/rebuild_tbench_scrape.py" in extractor
    assert "scripts/scrape-tb4.js" in extractor
    assert (v.ROOT / "scripts/scrape-tb4.js").is_file()
    named = re.findall(r"[A-Za-z0-9_./-]+\.py", extractor)
    assert named, extractor
    for relative in named:
        assert (v.ROOT / relative).is_file(), relative


def test_measurement_stream_draws_the_published_confidence_interval():
    """E162/E165: Terminal-Bench's documented 95% CI enters only the S1M panel, clipped to the leaf's domain, as a conventional range."""

    result, frozen = scored()
    rows = {row["id"]: row for row in result["rows"]}
    rows["a"]["evidence"]["observations"]["terminalBench"] = q.Observation(60.0, 0.05)
    rows["a"]["evidence"]["provenance"]["terminalBench"] = {"source": "tbench", "ci95HalfWidthPct": 3.1}
    rows["b"]["evidence"]["observations"]["terminalBench"] = q.Observation(99.0, 0.05)
    rows["b"]["evidence"]["provenance"]["terminalBench"] = {"source": "tbench", "ci95HalfWidthPct": 3.1}
    plain = {item.row: item for item in v.scenario_panel(result, "api")}
    measured = {item.row: item for item in v.scenario_panel(result, "api", measurement=True)}
    assert plain["a"].leaves["terminalBench"].target == "reporting precision"
    kernel = measured["a"].leaves["terminalBench"]
    assert kernel.params == pytest.approx((56.9, 63.1)) and kernel.target == "published-interval range (conventional)" and kernel.alternative == "endpoint-heavy"
    # E182: b's interval is clipped at 100, so the kernel keeps its published 99 as the median.
    assert measured["b"].leaves["terminalBench"].family == "split-uniform" and measured["b"].leaves["terminalBench"].params == pytest.approx((95.9, 99.0, 100.0))
    assert kernel.family == "uniform"
    assert measured["a"].leaves["frontierCode"] == plain["a"].leaves["frontierCode"]
    document = v.run_scenarios(result, frozen, n=50, seed=3)
    s1m = document["results"]["api"][-3]
    assert s1m["stratum"] == "S1M" and s1m["variedTargets"] == ["identification convention", "published-interval range (conventional)", "reporting precision"]
    interpretation = document["intervalInterpretation"]["S1M"][0]
    assert interpretation["leaf"] == "terminalBench" and interpretation["kernelStatus"] == "conventional-within-CI"
    assert interpretation["permittedLabel"] == "conventional CI-range sensitivity (endpoint-conditioned; no tail model)"


def calibration_row(row_id, workload, quality, *, partial=(), not_ranked=None, grade="controlled", gate=None):
    return {
        "id": row_id,
        "cost": {"workload": workload, "partialComponents": list(partial)},
        "plan": {"notRanked": not_ranked, "grade": grade},
        "summary": SimpleNamespace(displayed=quality),
        "valuationGate": {"outcome": gate or v.GATE_COMPATIBLE},
    }


def test_measured_calibration_rescores_measured_rows_on_measured_anchors():
    """E164: holding rows, routes, costs and quality fixed, measured-evidence anchors expose the calibration effect."""

    official = anchor_math.anchor_object({"cheap": 5.0, "dear": 4000.0, "x": 10.0, "gone": 50.0}, basis="plan", workload="w1")
    frozen = {"workloads": {"w1": {"anchors": {"plan": official}}, "w2": {"anchors": {"plan": None}}}}
    rows = [
        calibration_row("x", "w1", 60.0),
        calibration_row("y", "w1", 70.0),
        calibration_row("p", "w1", 65.0, partial=["gdp-pdf"]),
        calibration_row("q", "w1", None),
        calibration_row("cheap", "w1", 40.0, grade="assumption"),
        calibration_row("dear", "w1", 50.0, not_ranked=pr.NOT_RANKED_NO_ROUTE),
        calibration_row("lone", "w2", 55.0),
    ]
    entries = {}
    for row_id, cost in (("x", 10.0), ("y", 40.0), ("p", 20.0), ("q", 30.0), ("lone", 12.0)):
        anchors = official if row_id != "lone" else None
        score = anchor_math.cost_score(cost, anchors) if anchors else None
        quality = next(row for row in rows if row["id"] == row_id)["summary"].displayed
        entries[row_id] = {"status": "measured, target-workload unmatched", "costUsd": cost, "costScore": score, "value": anchor_math.value_score(score, quality, v.BETA)}
    entries["cheap"] = entries["dear"] = {"status": "no measured route"}
    result = v._measured_calibration(rows, frozen, entries)
    w1, w2 = result["workloads"]["w1"], result["workloads"]["w2"]
    assert result["status"] == "evaluated" and w1["status"] == "evaluated"
    assert w1["references"] == ["q", "x", "y"] and w1["rows"] == ["p", "q", "x", "y"]
    assert w1["anchors"]["low"] == pytest.approx(5.0) and w1["anchors"]["high"] == pytest.approx(80.0)
    assert w1["officialAnchorProvenance"] == {"low": {"row": "cheap", "evidence": "owner-named transfer"}, "high": {"row": "dear", "evidence": "not ranked (no eligible Plan route)"}}
    assert w1["exchangeRate"]["anchorRatio"] == pytest.approx(16.0) and w1["officialExchangeRate"]["anchorRatio"] == pytest.approx(3200.0)
    assert w2 == {"rows": ["lone"], "references": ["lone"], "officialAnchorProvenance": None, "status": "measured-evidence calibration unavailable (fewer than two measured references)"}
    assert result["values"]["q"] is None and set(result["values"]) == {"p", "q", "x", "y"}
    # Cheaper, weaker rows gain on the narrow measured anchors: official y > p > x becomes x > p > y.
    assert result["reversals"] == [["p", "x"], ["p", "y"], ["x", "y"]]
    assert result["rankChange"]["changes"] == {"p": 0, "x": -2, "y": 2}
    assert result["maxAbsValueChange"] == pytest.approx(max(abs(result["values"][key] - entries[key]["value"]) for key in ("p", "x", "y")))


def test_measured_calibration_never_takes_a_row_on_a_price_not_in_force_as_reference():
    official = anchor_math.anchor_object({"x": 10.0, "y": 40.0}, basis="plan", workload="w1")
    rows = [calibration_row("x", "w1", 60.0), calibration_row("y", "w1", 70.0), calibration_row("stale", "w1", 45.0, gate=v.GATE_NOT_IN_FORCE)]
    entries = {row_id: {"status": "measured", "costUsd": cost, "costScore": None, "value": None} for row_id, cost in (("x", 10.0), ("y", 40.0), ("stale", 1000.0))}
    w1 = v._measured_calibration(rows, {"workloads": {"w1": {"anchors": {"plan": official}}}}, entries)["workloads"]["w1"]
    assert w1["references"] == ["x", "y"] and w1["rows"] == ["stale", "x", "y"]  # O29: it stays in the view, never an anchor


def test_measured_calibration_without_references_and_unknown_anchor_rows():
    official = anchor_math.anchor_object({"retired": 5.0, "x": 10.0}, basis="plan", workload="w1")
    frozen = {"workloads": {"w1": {"anchors": {"plan": official}}}}
    entries = {"x": {"status": "measured, target-workload unmatched", "costUsd": 10.0, "costScore": 50.0, "value": 55.0}}
    result = v._measured_calibration([calibration_row("x", "w1", 60.0)], frozen, entries)
    assert result["status"] == "measured-evidence calibration unavailable"
    assert result["workloads"]["w1"]["officialAnchorProvenance"]["low"] == {"row": "retired", "evidence": "not in the current table"}
    assert result["values"] == {} and result["reversals"] == [] and result["maxAbsValueChange"] is None
    assert v._plan_evidence(calibration_row("r", "w1", 1.0, grade="reports")) == "concordant reports"


def test_rounded_records_need_a_registered_joint_law():
    """E154: v1 registers only the singleton law; records linked by a sampling identity fail the build."""

    assert v.rounding_components(["frontiercode", "itbench-aa"]) == [["frontiercode"], ["itbench-aa"]]
    assert v.rounding_components(["frontiercode"], (("index-total", "residual"),)) == [["frontiercode"]]
    with pytest.raises(ValueError, match=r"no registered joint rounding law \(E154\) for the rounded-record components \[\['a', 'b', 'c'\]\]"):
        v.rounding_components(["a", "b", "c", "d"], (("a", "b"), ("b", "c")))
    assert v.JOINT_LAWS == {"singleton": "independent uniform within the reporting interval (arcsine alternative)"} and v.SAMPLING_IDENTITIES == ()


def test_core_plan_streams_run_with_transfers_off(monkeypatch):
    """E167: a transfer-dependent row is unevaluable in S1, S2 and S1M on the Plan basis; S0 keeps the displayed record."""

    routes = documents()["planRoutes"]
    routes["routes"][0].update(valueMultipleKind="user_assumption", evidenceClass="user_assumption")
    # O157: the Plan anchors freeze over measured plan rows only; with a's route assumed, b is the main workload's one measured
    # plan row (O219: one row per configuration), below the two-reference minimum.
    with pytest.raises(ValueError, match="the main workload has 1 measured Plan anchor references"):
        scored(planRoutes=routes)
    # The fixture has no third main-workload configuration, so the minimum is lowered here to test the streams themselves.
    monkeypatch.setattr(v, "MIN_ANCHOR_REFERENCES", 1)
    result, frozen = scored(planRoutes=routes)
    assert frozen["workloads"][result["mainWorkload"]]["anchors"]["plan"]["referenceIds"] == ["b@plan-b"]
    # O157: the assumed plan row is scored and flagged but stays outside the Plan clip gate, which lists it.
    (main_gate,) = [item for item in v.score(result, frozen)["gates"]["clip"]["plan"] if item["workload"] == result["mainWorkload"]]
    assert main_gate["rows"] == 1 and main_gate["outsideGate"] == ["a@plan-a"]
    rows = {row["id"]: row for row in result["rows"]}
    assert v.transfer_dependent(rows["a"]) and not v.transfer_dependent(rows["b"]) and not v.transfer_dependent(rows["c"])
    assert [item.row for item in v.scenario_panel(result, "plan")] == ["a@plan-a", "b@plan-b"]
    assert [item.row for item in v.scenario_panel(result, "plan", transfers=False)] == ["b@plan-b"]
    assert [item.row for item in v.scenario_panel(result, "api", transfers=False)] == [item.row for item in v.scenario_panel(result, "api")]
    assert v.transfers_on("S0") and not any(v.transfers_on(stratum) for stratum in ("S1", "S2", "S1M"))
    document = v.run_scenarios(result, frozen, n=50, seed=3)
    runs = {(run["stratum"], run["alternative"]): run for run in document["results"]["plan"]}
    assert runs[("S0", False)]["transfers"] == "on (the displayed record)" and runs[("S0", False)]["excluded"] == [] and "a@plan-a" in runs[("S0", False)]["rows"]
    for key in (("S1", False), ("S2", False), ("S1", True), ("S1M", False)):
        assert runs[key]["transfers"] == "off" and runs[key]["excluded"] == [{"row": "a@plan-a", "reason": "owner-named transfer: unevaluable with owner assumptions off (never reselected or replaced by API cost)"}]
        assert list(runs[key]["rows"]) == ["b@plan-b"]
    assert all("transfers" not in run and "excluded" not in run for run in document["results"]["api"])
    assert document["inputHash"] != v.run_scenarios(*scored(), n=50, seed=3)["inputHash"]


def test_plan_anchors_freeze_over_measured_plan_rows_only():
    """O157: the Plan anchors use measured plan rows only; a non-main workload with fewer than two gets no Plan anchors
    (and no Plan clip gate), while the main workload must meet the minimum; the anchor version names the policy."""

    assert v.plan_measured({"plan": {"notRanked": None, "grade": "controlled"}}) and v.plan_measured({"plan": {"notRanked": None, "grade": "reports"}})
    assert not v.plan_measured({"plan": {"notRanked": None, "grade": "assumption"}}) and not v.plan_measured({"plan": {"notRanked": pr.NOT_RANKED_NO_ROUTE}})
    result, frozen = scored()
    # O226: the fixture's ranking is the default common-leaf one, whose version keeps its suffix (FILE_TRACK is max).
    assert frozen["anchorVersion"] == f"v3-2026-10-19-a{v.ANCHOR_POLICY['version']}-common" == "v3-2026-10-19-a15-common"
    # A non-main workload whose references are b (measured) and c (no route): one measured Plan reference.
    rows = {row["id"]: row for row in result["rows"]}
    for row_id in ("b", "c"):
        rows[row_id]["components"]["itbench-aa"] = dict(rows["b"]["components"]["aa-briefcase"])
    components = [item for item in result["admitted"] if item != "coding-agent-index"] + ["itbench-aa"]
    rows["c"]["cost"] = {**rows["c"]["cost"], "components": components, "workload": basket.workload_hash(components)}
    frozen = v.freeze(result, frozen_at="2026-10-19")
    other = frozen["workloads"][basket.workload_hash(components)]
    assert other["role"] == "subset" and other["anchorStatus"] == "frozen" and other["anchors"]["api"]["referenceIds"] == ["b", "c"]
    assert other["anchors"]["plan"] is None
    assert frozen["workloads"][result["mainWorkload"]]["anchors"]["plan"]["referenceIds"] == ["a@plan-a", "b@plan-b"]
    gates = v.score(result, frozen)["gates"]["clip"]
    assert [item["workload"] for item in gates["api"]] == [result["mainWorkload"], basket.workload_hash(components)]
    assert [item["workload"] for item in gates["plan"]] == [result["mainWorkload"]] and gates["plan"][0]["outsideGate"] == []


def test_plan_amount_is_typed_by_what_the_measurement_establishes():
    """E166/E168: an amount is capacity only when the measurement establishes it, and M x F reproduces it only within one object."""

    route = {"id": "r", "valueMultiple": 10.0, "planPriceUsd": 20, "additionalCashUsd": 5}
    base = {"route": route, "grade": "controlled", "identification": "unidentified", "valuation": "unverified", "donorRouteId": None}
    established = {"measurementCapacityStatus": "capacity established on the measurement workload"}
    capacity = v.plan_amount({**base, **established})
    assert capacity["amountKind"] == "measured-workload capacity" and capacity["amountTarget"] == "measured-workload capacity"
    assert capacity["amountUsd"] == pytest.approx(250.0) and capacity["derivation"] == "measurement identity: U_obs = M_obs x F_obs"
    assert capacity["grossCashUsd"] == 25.0 and capacity["additionalCashUsd"] == 5.0 and capacity["feePeriod"] == "month"
    assert capacity["cashObjectId"] == "r:month cash" and capacity["measurementObjectId"] == "r" and capacity["capacitySolutionId"] is None
    assert capacity["interpretationLabel"] == "measured-workload capacity, API-priced USD per month" and capacity["valuationStatus"] == "unverified"
    recorded = v.plan_amount({**base, **established, "route": {**route, "apiEquivalentUsd": 240.0, "measurementWorkload": "w-meas"}, "measurementObjectId": "m1"})
    assert recorded["amountUsd"] == 240.0 and recorded["derivation"] == "measurement record: its recorded numerator U_obs = M_obs x F_obs (kind not recorded)" and recorded["workload"] == "w-meas"
    projected = v.plan_amount({**base, **established, "route": {**route, "apiEquivalentUsd": 240.0, "numeratorKind": "workload_capacity_projection"}})
    assert projected["derivation"].endswith("(workload capacity projection)")
    assert recorded["measurementObjectId"] == "m1"
    observed = v.plan_amount({**base, "grade": "reports", "measurementCapacityStatus": "eligible delivered consumption observed, capacity not established"})
    assert observed["amountKind"] == "observed eligible consumption (capacity not established)" and observed["amountTarget"] == "measured-workload consumption"
    transfer = v.plan_amount({**base, **established, "grade": "assumption", "donorRouteId": "donor"})
    assert transfer["amountKind"] == "assumed API-equivalent consumption (owner-named transfer)" and transfer["donorRouteId"] == "donor"
    assert transfer["amountUsd"] == pytest.approx(250.0) and transfer["derivation"].startswith("authorised assumption")
    ceiling = v.plan_amount({**base, "grade": "assumption", "route": {**route, "evidenceClass": "provider_quota_ceiling"}})
    assert ceiling["amountKind"].startswith("provider quota ceiling") and ceiling["amountTarget"] == "full-quota consumption"
    assert ceiling["amountUsd"] == pytest.approx(250.0) and ceiling["derivation"].startswith("quota ceiling")
    limit = v.plan_amount({**base, "grade": "assumption", "route": {**route, "evidenceClass": "provider_dollar_limit"}})
    assert limit["amountKind"].startswith("published dollar limit") and limit["amountTarget"] == "full-limit consumption"
    assert limit["amountUsd"] == pytest.approx(250.0) and limit["derivation"].startswith("published dollar limit")
    same = v.plan_amount({**base, "route": {**route, "sameModelAcrossEfforts": True}})
    assert same["amountKind"].endswith("at another effort (O88, O90)") and same["derivation"].startswith("same-model measurement")
    unpriced = v.plan_amount({**base, "grade": "assumption", "route": {**route, "evidenceClass": "provider_quota_ceiling", "planPriceUsd": None, "additionalCashUsd": None}})
    assert unpriced["amountUsd"] is None
    identified = {**base, "identification": "point-identified"}
    fixed = v.plan_amount({**identified, "route": {**route, "paymentRule": "fixed", "feePeriod": "week", "capacitySolutionId": "s1"}}, "w-main")
    assert fixed["amountKind"] == "identified target-workload capacity" and fixed["workload"] == "scored workload w-main" and fixed["feePeriod"] == "week"
    assert fixed["amountUsd"] == pytest.approx(250.0) and fixed["derivation"].startswith("valid multiplication") and fixed["capacitySolutionId"] == "s1"
    solver = v.plan_amount({**identified, "route": {**route, "targetCapacityUsd": 100.0}}, "w-main")
    assert solver["amountUsd"] == 100.0 and solver["derivation"] == "capacity solver projection (U_W*)"
    # A target multiple times another object's cash is never published as capacity (consumption-dependent payment).
    hybrid = v.plan_amount({**identified, "route": {**route, "paymentRule": "consumption-dependent"}}, "w-main")
    assert hybrid["amountUsd"] is None and hybrid["derivation"] == v.NO_TARGET_LINEAGE
    unpriced = v.plan_amount({**base, "route": {"id": "x", "valueMultiple": 1.5}})
    assert unpriced["amountUsd"] is None and unpriced["grossCashUsd"] is None and unpriced["amountKind"] == "observed eligible consumption (capacity not established)"
    assert v.plan_amount({**base, "grade": "assumption", "route": {"id": "x", "valueMultiple": 1.5}})["amountUsd"] is None
    assert v.plan_amount(None) is None


def test_route_alternatives_list_every_admissible_pair_with_its_displayed_score():
    routes = documents()["planRoutes"]
    routes["routes"].append({"id": "plan-a-low", "valueMultiple": 1.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["a"],
                             "planPriceUsd": 20, "checkedOn": "2026-10-10", "identification": "point-identified"})
    routes["routes"].append({"id": "plan-a-high", "valueMultiple": 50.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["a"],
                             "planPriceUsd": 20, "checkedOn": "2026-10-10", "identification": "point-identified"})
    result, frozen = scored(planRoutes=routes)
    rows = {row["id"]: row for row in v.score(result, frozen)["rows"]}
    alternatives = rows["a"]["plan"]["routeAlternatives"]
    table = alternatives["pairs"]
    assert [item["routeId"] for item in table] == ["plan-a-high", "plan-a-low", "plan-a"]  # comparator order
    # E179: counts and the leave-selected-out choice (plan-a-low is no longer dominated once plan-a-high leaves).
    assert alternatives["admissiblePairs"] == 3 and alternatives["unidentifiedPairs"] == 1
    assert alternatives["leaveSelectedOut"]["routeId"] == "plan-a-low"
    by_id = {item["routeId"]: item for item in table}
    assert by_id["plan-a-high"]["status"] == "selected" and by_id["plan-a-low"]["status"] == "dominated by plan-a-high (E88)"
    assert by_id["plan-a"]["status"] == "not selected by the comparator" and by_id["plan-a"]["comparisonWithSelected"] == v.ALTERNATIVE_ARITHMETIC
    assert by_id["plan-a-high"]["comparisonWithSelected"] == v.ALTERNATIVE_IDENTIFIED
    assert by_id["plan-a-high"]["displayedPlanValue"] == pytest.approx(rows["a"]["planScore"]["value"])
    assert by_id["plan-a-high"]["displayedPlanValue"] > by_id["plan-a-low"]["displayedPlanValue"]
    assert rows["c"]["plan"]["routeAlternatives"] == {"pairs": [], "admissiblePairs": 0, "unidentifiedPairs": 0, "leaveSelectedOut": None}
    unanchored = result["rows"][0]
    assert v.route_alternatives(unanchored, None)["pairs"][0]["displayedPlanValue"] is None


PRICES = {"input": 2.0, "cacheRead": 0.2, "cacheWrite": 2.0, "output": 10.0}


def priced_page(slug, cost_per_task, prices, **fields):
    """A page whose Index category costs come from 10M uncached, 100M cache-read, 5M cache-write and 2M output tokens
    priced at ``prices`` (no cache-write price is displayed, so cache writes bill at the input rate)."""

    base = page(slug, cost_per_task, **fields)
    base["model"]["intelligenceIndexCost"].update(nonCacheInput=10 * prices["input"], cacheRead=100 * prices["cacheRead"], cacheWrite=5 * prices["cacheWrite"], output=2 * prices["output"])
    base["model"]["canonicalIntelligenceIndexTokenCount"] = {"input": 115e6, "output": 2e6}
    return base


def test_displayed_prices_and_reconciliation():
    model = priced_page("a-max", 1.0, PRICES)["model"]
    assert v.displayed_prices(model) == PRICES  # cache writes at the input rate where none is listed
    assert v.displayed_prices({**model, "cacheWritePrice": 2.5})["cacheWrite"] == 2.5
    assert v.displayed_prices({**model, "cacheHitPrice": None}) is None
    assert v.reconciles(model, PRICES) is True
    assert v.reconciles(model, {**PRICES, "output": 20.0}) is False
    assert v.reconciles(page("a-max", 1.0)["model"], PRICES) is None  # category costs not published


def test_valuation_gate_outcomes():
    model = priced_page("a-max", 1.0, PRICES)["model"]
    assert v.valuation_gate(model, [], "t")["outcome"] == v.GATE_COMPATIBLE
    unpublished = v.valuation_gate(page("a-max", 1.0)["model"], [], "t")
    assert unpublished["outcome"] == v.GATE_COMPATIBLE and unpublished["reason"].startswith("category costs not published")
    record = {"id": "old", "aaSlug": "a-max", "prices": PRICES, "tariffStatus": "superseded", "effectiveFrom": "2026-01-01", "effectiveUntil": "2026-10-10"}
    # Every displayed price doubled since AA's valuation: exact revaluation by k = 2.
    doubled = {**model, "price1mInputTokens": 4.0, "cacheHitPrice": 0.4, "price1mOutputTokens": 20.0}
    stranger = {"id": "other", "aaSlug": "a-max", "prices": {**PRICES, "output": 7.0}}
    revalued = v.valuation_gate(doubled, [stranger, record], "t")  # a record that does not reconcile is skipped
    assert revalued["outcome"] == v.GATE_REVALUED and revalued["factor"] == pytest.approx(2.0) and revalued["appliedRecord"]["id"] == "old"
    # Only the output price moved: not in force at V (O29), with the convex-combination bounds.
    output_only = {**model, "price1mOutputTokens": 15.0}
    flagged = v.valuation_gate(output_only, [record], "t")
    assert flagged["outcome"] == v.GATE_NOT_IN_FORCE and flagged["flag"] == "AA cost at superseded price"
    assert flagged["bounds"]["apiCost"] == pytest.approx([1.0, 1.5]) and flagged["bounds"]["planCost"] == pytest.approx([1 / 1.5, 1.5])
    promotion = v.valuation_gate(output_only, [{**record, "tariffStatus": "promotional"}], "t")
    assert promotion["flag"] == "AA cost at standard price during a promotion"
    assert v.valuation_gate(output_only, [], "t")["outcome"] == v.GATE_UNVERIFIED
    assert v.valuation_gate({**model, "price1mOutputTokens": None}, [], "t")["reason"].startswith("AA displays no complete price vector")
    # The bounds bracket the exact repriced cost for any demand vector (C'/C is a demand-weighted mean of the ratios).
    ratios = flagged["bounds"]["ratios"]
    for demand in ({"input": 1, "cacheRead": 0, "cacheWrite": 0, "output": 9}, {"input": 5, "cacheRead": 50, "cacheWrite": 1, "output": 1}):
        before = sum(PRICES[key] * demand[key] for key in demand)
        after = sum(PRICES[key] * ratios[key] * demand[key] for key in demand)
        assert before * flagged["bounds"]["apiCost"][0] - 1e-9 <= after <= before * flagged["bounds"]["apiCost"][1] + 1e-9


def test_revalue_scales_every_priced_component():
    components = {"x": {"costUsd": 10.0, "halfWidthUsd": 0.5, "completeness": "complete"}, "y": {"costUsd": None, "halfWidthUsd": 0.0}}
    scaled = v.revalue(components, 2.0)
    assert scaled["x"]["costUsd"] == 20.0 and scaled["x"]["halfWidthUsd"] == 1.0 and scaled["y"] == components["y"]


def gated_world(gate_page, records):
    configurations = CONFIGURATIONS + [{"id": "d", "name": "D", "effort": "max", "aaSlug": "d-max"}]
    return v.assemble(configurations, gated_world_documents(gate_page, records), release_day=DAY)


def gated_world_documents(gate_page, records):
    # O49: b's FrontierCode (25%) keeps it the highest-quality row, as its DeepSWE did before.
    pages = [gate_page, page("b-max", 4.0, frontiercode20=0.75), page("c-max", 0.5), page("d-max", 2.0)]
    agents = documents()["codingAgents"]
    agents["configurations"].append({"label": "Agent - D (max)", "meanCostPerTaskUsd": 3.0, "totalCostUsd": 900.0, "components": []})
    mapping = documents()["configurationMap"]
    mapping["rows"]["d"] = {"coding-agent-index": None, "itbench-aa": None}
    routes = documents()["planRoutes"]
    routes["routes"][0].update(identification="point-identified", valuationBasis="release")
    # O157: d's measured route, so the Plan anchors keep two measured references when a leaves the anchor population.
    routes["routes"].append({"id": "plan-d", "valueMultiple": 5.0, "valueMultipleKind": "controlled_account_workload_projection", "modelIds": ["d"], "planPriceUsd": 20,
                             "checkedOn": "2026-10-10", "allocationRegime": "single-model allocation"})
    return documents(snapshot={"pages": pages}, codingAgents=agents, configurationMap=mapping, planRoutes=routes, priceRecords={"records": records},
                     leafEvidence=filled("d"))


def test_gate_effects_on_costs_anchors_routes_and_interval_labels(monkeypatch):
    record = {"id": "old", "aaSlug": "a-max", "prices": PRICES, "tariffStatus": "superseded"}
    base = gated_world(priced_page("a-max", 1.0, PRICES), [record])
    doubled = gated_world(priced_page("a-max", 1.0, PRICES, price1mInputTokens=4.0, cacheHitPrice=0.4, price1mOutputTokens=20.0), [record])
    rows = {row["id"]: row for row in doubled["rows"]}
    assert rows["a"]["valuationGate"]["outcome"] == v.GATE_REVALUED
    assert rows["a"]["cost"]["costUsd"] == pytest.approx(2.0 * next(row for row in base["rows"] if row["id"] == "a")["cost"]["costUsd"])
    flagged = gated_world(priced_page("a-max", 1.0, PRICES, price1mOutputTokens=15.0), [record])
    rows = {row["id"]: row for row in flagged["rows"]}
    assert rows["a"]["valuationGate"]["outcome"] == v.GATE_NOT_IN_FORCE
    assert rows["a"]["routeSelection"]["selected"] is None  # O29: no multiple on the row's own price record
    assert v.anchor_population(flagged, flagged["admitted"]) == ["b", "d"]
    frozen = v.freeze(flagged, frozen_at="2026-10-19")
    output = v.interval_outputs(flagged, frozen, "api")
    assert output["blockers"] == ["a"] and output["frontier"]["a"] == {"status": v.WITHHELD_LABEL}
    assert "a" not in output["universe"] and "a" not in output["unevaluable"]
    box = next(item for item in v.api_boxes(flagged) if item.row == "a")
    assert box.provisional is True and box.c_high == pytest.approx(rows["a"]["cost"]["highUsd"] * 1.5)
    # An unresolved bar (e.g. coupled boxes, E89) carries no row table to withhold from.
    with monkeypatch.context() as patch:
        patch.setattr(v.intervals, "cheapest_above_bar", lambda *_args, **_kwargs: {"status": v.intervals.UNRESOLVED, "reason": "coupled"})
        unresolved_bar = v.interval_outputs(flagged, frozen, "api")
    assert unresolved_bar["bars"][0]["status"] == v.intervals.UNRESOLVED and unresolved_bar["blockers"] == ["a"]
    # O29: a multiple valued on the row's own superseded record stays eligible.
    routes = documents()["planRoutes"]
    routes["routes"][0].update(identification="point-identified", valuationBasis="release", valuationPriceRecord="old")
    kept = v.assemble(
        CONFIGURATIONS + [{"id": "d", "name": "D", "effort": "max", "aaSlug": "d-max"}],
        {**gated_world_documents(priced_page("a-max", 1.0, PRICES, price1mOutputTokens=15.0), [record]), "planRoutes": routes},
        release_day=DAY,
    )
    assert next(row for row in kept["rows"] if row["id"] == "a")["routeSelection"]["selected"]["route"]["id"] == "plan-a"
    unverified = gated_world(priced_page("a-max", 1.0, PRICES, price1mOutputTokens=15.0), [])
    # E222: an unverified basis competes at its published record, provisional, so it can deny a label but never earn one.
    (box,) = [item for item in v.api_boxes(unverified) if item.row == "a"]
    assert box.provisional and all(item.provisional for item in v.plan_boxes(unverified) if item.row == "a")
    assert {row["id"]: row for row in unverified["rows"]}["a"]["valuationGate"]["outcome"] == v.GATE_UNVERIFIED


def test_release_publishes_gate_metering_and_source_registry_facts():
    result, frozen = scored()
    output = v.score(result, frozen)
    rows = {row["id"]: row for row in output["rows"]}
    assert rows["a"]["valuationGate"]["outcome"] == rows["a"]["tariffStatus"] == v.GATE_COMPATIBLE
    assert rows["a"]["valuation"]["tokenMeteringBasis"].startswith("not published per configuration")
    assert rows["a"]["valuation"]["cacheRateProvenance"].startswith("AA's live measurement")
    assert output["meteringMix"] == {"provider-reported": 0, "canonical-tokenizer fallback": 0, "not published per configuration": 3}
    # O220: GDPval-AA's unstated-level rating interval left with the leaf; Terminal-Bench's documented 95% interval remains.
    assert [item["leaf"] for item in output["sourceIntervals"]] == ["terminalBench"]
    assert output["sourceDates"]["LiveBench 2.0"]["release"] == "2026-10-14"


def test_a_migration_without_two_eligible_references_is_deferred():
    """E184: a newly admissible component stays pending when its workload could not be anchored; no hold."""

    result, frozen = scored()
    charts = documents()["costCharts"]
    charts["evaluations"][0]["rows"] = [{"model": "A (max)", "totalUsd": 9, "declinedTasks": False}, {"model": "B (max)", "totalUsd": 30, "declinedTasks": False}]
    mapping = documents()["configurationMap"]
    mapping["rows"]["b"]["itbench-aa"] = "B (max)"
    gained = documents(costCharts=charts, configurationMap=mapping)
    assert "itbench-aa" in v.assemble(CONFIGURATIONS, gained, release_day=DAY)["admitted"]
    # Both full rows pass the valuation gate: an ordinary migration, scored only after a new freeze.
    ordinary = v.assemble_for_release(CONFIGURATIONS, gained, frozen, release_day=DAY)
    assert ordinary["mainWorkload"] != frozen["mainWorkload"] and ordinary["deferred"] == []
    # b's AA cost cannot be valued: one eligible reference, so the migration is deferred.
    unpriced = copy.deepcopy(gained)
    unpriced["snapshot"]["pages"][1]["model"]["price1mOutputTokens"] = None
    deferred = v.assemble_for_release(CONFIGURATIONS, unpriced, frozen, release_day=DAY)
    assert deferred["mainWorkload"] == frozen["mainWorkload"] and deferred["deferred"] == [{"component": "itbench-aa", "reason": v.DEFERRED_MIGRATION}]
    output = v.score(deferred, frozen)
    manifest = {item["rule"]: item for item in output["manifest"]}
    assert manifest["anchor migration (E184)"]["status"] == "fired" and output["deferredComponents"][0]["component"] == "itbench-aa"
    assert output["gates"]["hold"] is False
    # An unchanged workload is returned as assembled.
    assert v.assemble_for_release(CONFIGURATIONS, documents(), frozen, release_day=DAY)["mainWorkload"] == result["mainWorkload"]


def test_bound_domain_checks_and_unconstructible_blockers():
    """E185: a newly priced category leaves no bound; a zero price in force leaves the Plan bound open; both unresolve."""

    model = priced_page("a-max", 1.0, PRICES)["model"]
    free_write = {"id": "free", "aaSlug": "a-max", "prices": {**PRICES, "cacheWrite": 0.0}}
    priced = {**model, "price1mOutputTokens": 15.0, "intelligenceIndexCost": {**model["intelligenceIndexCost"], "cacheWrite": 0.0}}
    gate = v.valuation_gate({**priced, "canonicalIntelligenceIndexTokenCount": {"input": 110e6, "output": 2e6}}, [free_write], "t")
    assert gate["outcome"] == v.GATE_NOT_IN_FORCE and gate["bounds"] == {"status": v.BOUND_UNAVAILABLE}
    assert v.blocker_domain(gate, "api") is None
    # Cache reads became free: r = 0 for them, so the API bound starts at 0 and the Plan bound has no upper end.
    zero_now = v.valuation_gate({**model, "cacheHitPrice": 0.0, "price1mOutputTokens": 15.0}, [{"id": "old", "aaSlug": "a-max", "prices": PRICES}], "t")
    assert zero_now["bounds"]["apiCost"] == pytest.approx([0.0, 1.5]) and zero_now["bounds"]["planCost"][1] is None
    assert v.blocker_domain(zero_now, "api") is None
    assert v.displayed_prices({**model, "price1mOutputTokens": 0.0}) is None and v.displayed_prices({**model, "cacheHitPrice": True}) is None
    assert v.reconciles(model, {**PRICES, "output": 0.0}) is False and v.reconciles(model, {**PRICES, "cacheRead": 0.0}) is False
    open_plan = {"bounds": {"status": "available", "apiCost": [0.0, 1.5], "planCost": [0.0, None]}}
    assert v.blocker_domain(open_plan, "api") is None and v.blocker_domain(open_plan, "plan") is None
    # E339: a positive lower ratio with an open upper end is the domain [low, infinity), not an unavailable one.
    assert v.blocker_domain({"bounds": {"status": "available", "apiCost": [0.0, 1.5], "planCost": [0.4, None]}}, "plan") == (0.4, math.inf)
    assert v.blocker_domain({"bounds": {"status": "available", "apiCost": [0.5, 1.5], "planCost": [0.3, 3.0]}}, "plan") == (0.3, 3.0)
    record = {"id": "free", "aaSlug": "a-max", "prices": {**PRICES, "cacheWrite": 0.0}}
    page_free = priced_page("a-max", 1.0, {**PRICES, "cacheWrite": 0.0}, price1mOutputTokens=15.0)
    world = gated_world(page_free, [record])
    rows = {row["id"]: row for row in world["rows"]}
    assert rows["a"]["valuationGate"]["bounds"] == {"status": v.BOUND_UNAVAILABLE}
    frozen = v.freeze(gated_world(priced_page("a-max", 1.0, PRICES), []), frozen_at="2026-10-19")
    output = v.interval_outputs(world, frozen, "api")
    assert output["status"] == "unresolved" and output["blockers"] == ["a"] and "a" not in output["unevaluable"]
    assert output["reason"].startswith("a blocker's current-tariff domain cannot be constructed")


def test_anchor_eligibility_table_names_each_exclusion():
    record = {"id": "old", "aaSlug": "a-max", "prices": PRICES, "tariffStatus": "superseded"}
    flagged = gated_world(priced_page("a-max", 1.0, PRICES, price1mOutputTokens=15.0), [record])
    table = {item["row"]: item for item in v.anchor_eligibility(flagged, flagged["admitted"])}
    assert table["a"]["eligible"] is False and table["a"]["reason"] == f"valuation gate: {v.GATE_NOT_IN_FORCE}"
    assert table["c"]["reason"] == "incomplete cost evidence" and table["b"] == {"row": "b", "completeEvidence": True, "valuationGate": v.GATE_COMPATIBLE, "eligible": True, "reason": None, "leavesAtNextFreeze": None}


def test_scenario_labels_never_go_to_or_past_an_unsafe_blocker(monkeypatch):
    """E186: a qualifying, possibly cheaper blocker withholds the scenario label; a blocker is never a candidate."""

    record = {"id": "old", "aaSlug": "a-max", "prices": PRICES, "tariffStatus": "superseded"}
    flagged = gated_world(priced_page("a-max", 1.0, PRICES, price1mOutputTokens=15.0), [record])
    frozen = v.freeze(flagged, frozen_at="2026-10-19")
    # At level 48.5833 (inside the blocker a's reporting-precision bounds, 48.5758-48.5908, at the fixture weights;
    # E367 moved a from 48.55 by +1/30) b is cheapest whenever a falls short, and a can reach the level and undercut
    # it; d (48.2833) falls short.
    frozen["barReferences"] = [{"id": v.BAR_ID, "level": 48.5833, "levelConfiguration": "b", "rule": "x"}]
    monkeypatch.setattr(v.scenarios, "kernel_robust_cheapest", lambda *args, **kwargs: {"label": True, "reading": "supported"})
    (bar,) = v.bar_labels(flagged, frozen, seed=1, batch=20)
    assert sorted(bar["candidates"]) == ["b"]
    assert all(result == {"label": False, "reading": v.BLOCKER_UNRESOLVED} for result in bar["candidates"].values())
    boxes = v.api_boxes(flagged)
    reference = v.intervals.Reference(v.BAR_ID, 0.0, 0.0)
    assert v.blocker_safe("b", reference, boxes, {"a"}) is False  # the blocker can qualify and be cheaper
    far = [box if box.row != "a" else v.intervals.Box("a", 1e9, 2e9, box.q_low, box.q_high, True) for box in boxes]
    assert v.blocker_safe("b", reference, far, {"a"}) is True
    assert v.blocker_safe("b", reference, [box for box in boxes if box.row != "a"], {"a"}) is False  # no constructible domain
    assert v.blocker_safe("b", v.intervals.Reference(v.BAR_ID, 101.0, 101.0), boxes, {"a"}) is True  # the blocker cannot reach the bar


def test_a_category_free_under_both_tariffs_is_left_out_of_the_bound():
    """E185: free then and free now contributes zero to both valuations; the other ratios still bound the cost."""

    free = {**PRICES, "cacheWrite": 0.0}
    model = priced_page("a-max", 1.0, free)["model"]
    gate = v.valuation_gate({**model, "cacheWritePrice": 0.0, "price1mOutputTokens": 15.0}, [{"id": "old", "aaSlug": "a-max", "prices": free}], "t")
    assert gate["outcome"] == v.GATE_NOT_IN_FORCE and set(gate["bounds"]["ratios"]) == {"input", "cacheRead", "output"}
    assert gate["bounds"]["apiCost"] == pytest.approx([1.0, 1.5])


def test_frontier_anchor_diagnostic_and_subset_intervals():
    """E187: anchors rebuilt from frontier families only; E190: interval outputs on the subset workload."""

    result, frozen = scored()
    output = v.score(result, frozen)
    frontier = output["diagnostics"]["frontierAnchors"]
    assert frontier["status"] == "evaluated" and frontier["references"] == ["a", "b"]
    assert frontier["bases"]["api"]["rankChanges"]["panel"] == ["a", "b"] and "frozenExchangeRate" in frontier["bases"]["plan"]
    (subset,) = output["subsetIntervals"].values()
    # E233: c's FrontierCode is a provider claim, so it competes as a blocker and earns no label.
    assert subset["api"]["universe"] == ["a", "b"] and subset["api"]["blockers"] == ["c"] and subset["plan"]["reason"] == v.SUBSET_PLAN_INTERVALS
    assert output["costInfluence"]["api"]["orderingAgreement"]["qualityVsValue"] is not None
    # I38: the fixture's common workload has two rows, too few for a variance split.
    assert output["costInfluence"]["api"]["commonWorkload"]["varianceAllocation"] is None
    # Reviewer 79: an O145 retained row (not plotted) leaves the frontier-only population and is named.
    retained = [dict(item, plotted=item["id"] == "a") for item in CONFIGURATIONS]
    narrow = v.assemble(retained, documents(), release_day=DAY)
    per_row = {row["id"]: {basis: {"value": 1.0} for basis in v.BASES} for row in narrow["rows"]}
    narrowed = v.frontier_anchor_diagnostic(narrow, frozen, per_row)
    assert narrowed["status"].startswith("unavailable") and narrowed["retainedExcluded"] == sorted(row["id"] for row in narrow["rows"] if row["id"] != "a")


def test_family_primary_diagnostic_rebuilds_ladder_and_anchors_on_primary_rows():
    """E205: one row per family, beside the frozen ladder and anchors (a diagnostic)."""

    result, frozen = scored()
    family = v.score(result, frozen)["diagnostics"]["familyPrimary"]
    assert family["status"] == "evaluated" and family["references"] == ["a", "b"] and [bar["id"] for bar in family["ladder"]] == [v.BAR_ID]
    assert family["frozenLadder"] == [{"id": bar["id"], "level": bar["level"]} for bar in frozen["barReferences"]]
    assert "frozenExchangeRate" in family["bases"]["plan"]
    siblings = [dict(item, familyPrimary=item["id"] != "b") for item in CONFIGURATIONS]
    narrow = v.assemble(siblings, documents(), release_day=DAY)
    per_row = {row["id"]: {basis: {"value": 1.0} for basis in v.BASES} for row in narrow["rows"]}
    lone = v.family_primary_diagnostic(narrow, frozen, per_row)
    assert lone["status"].startswith("unavailable") and "b" not in lone["population"] and "bases" not in lone
    # O157: rebuilt Plan anchors use measured references only, so a reference without a route leaves the Plan rebuild unavailable.
    rows = {row["id"]: row for row in result["rows"]}
    rows["b"]["plan"] = {**rows["b"]["plan"], "notRanked": pr.NOT_RANKED_NO_ROUTE}
    per_row = {row_id: {basis: {"value": 1.0} for basis in v.BASES} for row_id in rows}
    rebuilt = v._rebuilt_anchor_bases(result, frozen, per_row, ["a", "b"])
    assert "rankChanges" in rebuilt["api"] and rebuilt["plan"] == {"status": "unavailable: fewer than 2 measured references (O157)"}


def test_configurations_record_frontier_family_membership():
    scores = {"models": [
        {"id": "f", "name": "F", "aaSlug": "f", "rankingEligible": True, "rankingInclusionReasons": [v.RETAINED_REASON, "Required AA Intelligence Index versus total-evaluation-cost frontier family"]},
        {"id": "r", "name": "R", "aaSlug": "r", "rankingEligible": True, "rankingInclusionReasons": [v.RETAINED_REASON]},
    ]}
    # O51: every cohort configuration is plotted on or near the frontier, so a stated reason makes it a frontier-family row.
    assert [item["frontierFamily"] for item in v.configurations_from_scores(scores)] == [True, True]


def test_configuration_carries_identity_and_frontier_family_flag_for_any_row():
    """E187/O51: build_scores passes every scored row through configuration(); a plotted row is a frontier-family row."""

    frontier = {"id": "f", "name": "F", "aaVariant": "max", "aaSlug": "f-max", "aaFrontierFootnote": "note", "aaFrontierTier": "frontier",
                "rankingInclusionReasons": ["Required AA Intelligence Index versus total-evaluation-cost frontier family"]}
    assert v.configuration(frontier) == {"id": "f", "name": "F", "family": "F", "effort": "max", "aaSlug": "f-max", "aaNote": "note", "frontierFamily": True, "plotted": True, "familyPrimary": True, "aaTier": "frontier", "developer": None, "bugHuntCrossHarness": None}
    retained = {"id": "r", "name": "R", "aaSlug": "r", "rankingInclusionReasons": [v.RETAINED_REASON], "familyPrimary": False}
    assert v.configuration(retained) == {"id": "r", "name": "R", "family": "R", "effort": None, "aaSlug": "r", "aaNote": None, "frontierFamily": True, "plotted": True, "familyPrimary": False, "aaTier": None, "developer": None, "bugHuntCrossHarness": None}
    # O33: an evidenced sibling carries its AA family, which its display name no longer equals.
    sibling = {"id": "f-high", "name": "F (high)", "family": "F", "aaVariant": "high", "aaSlug": "f-high", "rankingInclusionReasons": [v.RETAINED_REASON]}
    assert v.configuration(sibling)["family"] == "F" and v.configuration(sibling)["frontierFamily"] is True
    assert v.configuration({"id": "x", "name": "X", "aaSlug": "x"})["frontierFamily"] is False  # no stated reason
    # Reviewer 79: an O145 retained row stays a cohort row but is not plotted; the two modules share the reason text.
    left = v.configuration({"id": "l", "name": "L", "aaSlug": "l", "rankingInclusionReasons": [v.LEFT_COHORT_REASON]})
    assert left["frontierFamily"] is True and left["plotted"] is False
    from valuerank import build_scores
    assert v.LEFT_COHORT_REASON == build_scores.RETAINED_REASON


def test_cheaper_siblings_lists_same_family_points_below_the_row_cost():
    """E201: cheaper plotted configurations of the same family, never the row's own effort or another family."""

    configuration = {"name": "Fam", "effort": "max", "aaSlug": "fam"}
    points = [
        {"model_name": "Fam (high)", "family": "Fam", "effort": "high", "total_cost_usd": 5.0},
        {"model_name": "Fam (max)", "family": "Fam", "effort": "max", "total_cost_usd": 4.0},
        {"model_name": "Fam (low)", "family": "Fam", "effort": "low", "total_cost_usd": 50.0},
        {"model_name": "Other", "family": "Other", "effort": None, "total_cost_usd": 1.0},
    ]
    assert v.cheaper_siblings(configuration, {"intelligenceIndexCost": {"total": 10.0}}, points) == ["Fam (high)"]
    assert v.cheaper_siblings(configuration, {}, points) == []


def test_cheaper_siblings_leave_out_ranked_configurations_and_match_on_family():
    """E201/O33: a cheaper configuration of the family that is itself ranked is evaluated, so it is not listed; a
    sibling whose name carries its effort is matched to the chart through its AA family."""

    points = [
        {"model_name": "Fam (high)", "family": "Fam", "effort": "high", "total_cost_usd": 5.0},
        {"model_name": "Fam (medium)", "family": "Fam", "effort": "medium", "total_cost_usd": 3.0},
        {"model_name": "Fam (low)", "family": "Fam", "effort": "low", "total_cost_usd": 1.0},
    ]
    page = {"intelligenceIndexCost": {"total": 10.0}}
    primary = {"name": "Fam", "effort": "max"}
    assert v.cheaper_siblings(primary, page, points, {"max", "high"}) == ["Fam (medium)", "Fam (low)"]
    sibling = {"name": "Fam (high)", "family": "Fam", "effort": "high"}
    assert v.cheaper_siblings(sibling, {"intelligenceIndexCost": {"total": 5.0}}, points, {"max", "high", "low"}) == ["Fam (medium)"]
    assert v.configuration_family({"name": "Solo"}) == "Solo"


def test_displayed_cheapest_reads_the_headline_scale_with_ties_listed():
    """E203: the cheapest non-provisional scored main-workload row reaching each bar, or none."""

    result, frozen = scored()
    ladder = dict(frozen, barReferences=[{"id": "low", "level": 0.0}, {"id": "high", "level": 101.0}])
    low, high = v.displayed_cheapest(result, ladder, "api")["bars"]
    assert low["cheapest"] and low["qualifierN"] >= 1 and low["costUsd"] is not None
    # O143: the cheaper same-family efforts a bar's cheapest row has that the ranking could not evaluate, keyed by that row.
    assert set(low["uncheckedCheaperSiblings"]) <= {row_id.split("@")[0] for row_id in low["cheapest"]}
    assert high == {"bar": "high", "level": 101.0, "qualifierN": 0, "costUsd": None, "cheapest": [], "uncheckedCheaperSiblings": {}, "uncheckedCheaperSiblingsBasis": v.SIBLING_BASIS, "noise": None}


def test_bar_currency_flags_a_headline_bar_outside_the_current_interquartile_range(monkeypatch):
    """E207: reach of each frozen bar in the current population, and an informational flag (no score changes)."""

    monkeypatch.setattr(v, "quality_sd", lambda row: 1.0)
    population = {"rows": [{"id": f"r{i}", "summary": SimpleNamespace(displayed=10.0 * i, provisional=False)} for i in range(5)]}
    _ids, bars = v.bar_levels(population)
    frozen = {"barReferences": bars}
    current = v.bar_currency(population, frozen)
    assert current["flag"] is None and current["lifetime"] == v.BAR_LIFETIME
    # Reviewer 76: bars closer than the noise margin are flagged; without a margin there is no spacing flag.
    assert current["minSpacing"] == 10.0 and current["spacingFlag"] is None
    assert "under the 12.0-point noise margin (O44)" in v.bar_currency(population, frozen, 12.0)["spacingFlag"]
    assert v.bar_currency(population, frozen, 5.0)["spacingFlag"] is None
    assert [(item["level"], item["reachN"], item["populationN"]) for item in current["bars"]] == [(20.0, 3, 5), (10.0, 4, 5), (30.0, 2, 5)]

    def moved(level):
        return {"barReferences": [dict(bar, level=level) if bar["id"] == v.BAR_ID else bar for bar in bars]}

    assert v.bar_currency(population, moved(5.0))["flag"] == v.BAR_STALE_LOW and v.bar_currency(population, moved(35.0))["flag"] == v.BAR_STALE_HIGH
    small, frozen_small = scored()
    assert v.bar_currency(small, frozen_small)["flag"] is None  # fewer than four rows: no quartiles to compare with
    empty = v.bar_currency({"rows": []}, {"barReferences": []})
    assert empty["flag"] is None and empty["bars"] == [] and empty["currentLadder"] == []


def test_the_report_window_ends_on_the_release_cutoff():
    """E213: one release cutoff; a window ending elsewhere stops the build."""

    routes = {**documents()["planRoutes"], "evidencePolicy": {"reportingWindow": {"start": "2026-09-08", "end": "2026-10-08"}}}
    with pytest.raises(ValueError, match=r"report window must end on the release cutoff 2026-10-19 \(E213\), not 2026-10-08"):
        v.assemble(CONFIGURATIONS, documents(planRoutes=routes), release_day=DAY)


def test_cost_evidence_ages_at_the_cutoff():
    """E216: the AA model-page snapshot is at most 45 days old and the price records at most 7 days at the release cutoff."""

    fresh = {**documents()["snapshot"], "capturedAt": "2026-09-04T00:00:00Z"}
    basket_captures = {"codingAgents": {**documents()["codingAgents"], "capturedAt": "2026-09-04T00:00:00Z"},
                       "costCharts": {**documents()["costCharts"], "capturedAt": "2026-09-04T00:00:00Z"}}
    assert v.assemble(CONFIGURATIONS, documents(snapshot=fresh, priceRecords={"records": [], "observedAt": "2026-10-12T00:00:00Z"}, **basket_captures),
                      release_day=DAY)["rows"]
    with pytest.raises(ValueError, match=r"AA model-page snapshot \(2026-09-03\) is more than 45 days old .* \(E216\)"):
        v.assemble(CONFIGURATIONS, documents(snapshot={**fresh, "capturedAt": "2026-09-03T23:00:00Z"}), release_day=DAY)
    with pytest.raises(ValueError, match=r"price records \(2026-10-11\) is more than 7 days old"):
        v.assemble(CONFIGURATIONS, documents(priceRecords={"records": [], "observedAt": "2026-10-11T00:00:00Z"}), release_day=DAY)


def test_the_chart_capture_and_model_pages_describe_one_aa_state():
    """E217: the chart that defines the cohort and the model-page snapshot are at most 7 days apart."""

    pages = {**documents()["snapshot"], "capturedAt": "2026-10-17T19:25:14Z"}
    near = documents(snapshot=pages, frontierCapture={"captured_at": "2026-10-10T19:25:14Z", "points": []})
    assert v.assemble(CONFIGURATIONS, near, release_day=DAY)["rows"]
    far = documents(snapshot=pages, frontierCapture={"captured_at": "2026-10-10T19:25:13Z", "points": []})
    with pytest.raises(ValueError, match=r"more than 7 days apart \(E217\)"):
        v.assemble(CONFIGURATIONS, far, release_day=DAY)


def test_reports_are_searched_within_7_days_of_the_cutoff():
    """E218: the end-user report search reaches to at most 7 days before the release cutoff."""

    def policy(searched, logged=None):
        window = {"reportingWindow": {"start": "2026-09-19", "end": "2026-10-19"}, "searchLog": [{"searchedOn": logged or searched}]}
        return {**documents()["planRoutes"], "evidencePolicy": {**window, **({"searchCutoff": searched} if searched else {})}}

    assert v.assemble(CONFIGURATIONS, documents(planRoutes=policy("2026-10-12")), release_day=DAY)["rows"]
    for searched in ("2026-10-11", None):
        with pytest.raises(ValueError, match=r"more than 7 days before the release cutoff 2026-10-19 \(E218\)"):
            v.assemble(CONFIGURATIONS, documents(planRoutes=policy(searched)), release_day=DAY)
    # I51 L6: the cutoff is the date of a logged search.
    with pytest.raises(ValueError, match=r"search cutoff 2026-10-12 is not the date of the latest all-provider search"):
        v.assemble(CONFIGURATIONS, documents(planRoutes=policy("2026-10-12", logged="2026-10-13")), release_day=DAY)
    single = policy("2026-10-12")
    single["evidencePolicy"]["searchLog"].append({"searchedOn": "2026-10-14", "singleProvider": True})
    assert v.assemble(CONFIGURATIONS, documents(planRoutes=single), release_day=DAY)["rows"]
    # I77 L5: the registry's "as of" date is its search cutoff.
    assert v.assemble(CONFIGURATIONS, documents(planRoutes={**policy("2026-10-12"), "asOf": "2026-10-12"}), release_day=DAY)["rows"]
    with pytest.raises(ValueError, match=r"the route registry is dated 2026-10-08, not its search cutoff 2026-10-12"):
        v.assemble(CONFIGURATIONS, documents(planRoutes={**policy("2026-10-12"), "asOf": "2026-10-08"}), release_day=DAY)


def test_an_o46_ceiling_is_recomputed_from_its_credits_rate_and_fee():
    """I51 L7: the stored multiple of an O46 ceiling must equal credits x rate / fee."""

    routes = documents()["planRoutes"]
    ceiling = {"id": "ceiling", "evidenceClass": "provider_quota_ceiling", "quotaCredits": 4_100_000_000, "usdPerBillionCredits": 1.44,
               "planPriceUsd": 6, "valueMultiple": 0.984}
    with pytest.raises(ValueError, match=r"ceiling: the stored multiple 0.99 is not the quota ceiling 0.9840 \(O46\)"):
        v.assemble(CONFIGURATIONS, documents(planRoutes={**routes, "routes": routes["routes"] + [dict(ceiling, valueMultiple=0.99)]}), release_day=DAY)
    # Reviewer 76: within half a unit of the fourth decimal, so a one-unit drift (0.9841) stops the build.
    with pytest.raises(ValueError, match=r"not the quota ceiling 0.9840"):
        v.assemble(CONFIGURATIONS, documents(planRoutes={**routes, "routes": routes["routes"] + [dict(ceiling, valueMultiple=0.9841)]}), release_day=DAY)


def test_an_o198_dollar_limit_is_recomputed_from_its_monthly_limit_and_fee():
    """O198: the stored multiple of a published dollar limit must equal its monthly limit over its fee."""

    routes = documents()["planRoutes"]
    limit = {"id": "go-limit", "evidenceClass": "provider_dollar_limit", "monthlyLimitUsd": 100, "planPriceUsd": 10, "valueMultiple": 10.0}
    with pytest.raises(ValueError, match=r"go-limit: the stored multiple 9.0 is not the published dollar limit 10.0000 \(O198\)"):
        v.assemble(CONFIGURATIONS, documents(planRoutes={**routes, "routes": routes["routes"] + [dict(limit, valueMultiple=9.0)]}), release_day=DAY)
    # Within half a unit of the fourth decimal, as for an O46 ceiling.
    with pytest.raises(ValueError, match=r"not the published dollar limit 10.0000"):
        v.assemble(CONFIGURATIONS, documents(planRoutes={**routes, "routes": routes["routes"] + [dict(limit, valueMultiple=10.0001)]}), release_day=DAY)


def test_observed_range_bars_bound_missing_leaves_by_the_cohort_range():
    """E219: a sensitivity, not evidence: missing leaves inside the cohort's observed range, bar results recomputed."""

    result, frozen = scored()
    ranges = v.leaf_ranges(result)
    assert set(ranges) == {leaf.key for leaf in q.LEAVES} and all(low <= high for low, high in ranges.values())
    unobserved = v.leaf_ranges({"rows": []})
    # O170: an unobserved Bug Hunt leaf takes the 0-100 domain like every other leaf.
    assert set(unobserved.values()) == {(0.0, 100.0)}
    for row in result["rows"]:
        band = v.band_summary(row["summary"], ranges)
        assert row["summary"].lower - 1e-9 <= band.lower <= band.upper <= row["summary"].upper + 1e-9
    output = v.observed_range_bars(result, frozen)
    assert output["label"] == v.BAND_LABEL and output["status"] == "evaluated" and [bar["bar"] for bar in output["bars"]] == [bar["id"] for bar in frozen["barReferences"]]
    assert v.score(result, frozen)["observedRangeBars"]["bars"] == output["bars"]


def test_required_missing_scores_say_what_would_settle_each_open_row():
    """E221: u* = (100 H - sum of observed w z) / missing weight, for rows that can but need not reach a bar."""

    summary = SimpleNamespace(observations={leaf.key: SimpleNamespace(z=60.0) for leaf in q.LEAVES if leaf.key != "frontierCode"})
    assert v.required_missing_score(summary, 50.0) == pytest.approx((5000.0 - 60.0 * 75.0) / 25.0)
    assert v.required_missing_score(SimpleNamespace(observations={leaf.key: None for leaf in q.LEAVES}), 50.0) is None
    result, frozen = scored()
    output = v.required_missing_scores(result, frozen)
    assert output["label"] == v.REQUIRED_LABEL and output["status"] == "evaluated" and [bar["bar"] for bar in output["bars"]] == [bar["id"] for bar in frozen["barReferences"]]
    assert v.score(result, frozen)["requiredMissingScores"] == output
    # E338 (reviewer 95's fixtures): at point values u* can leave 0–100 while observed-score rounding keeps the row open.
    nine = SimpleNamespace(observations={leaf.key: SimpleNamespace(z=90.0) for leaf in q.LEAVES if leaf.key != "frontierCode"})
    high, low = (v.required_missing_score(nine, level) for level in (93.0, 67.0))
    assert v.required_domain(None) is None and v.required_domain(50.0) is None and v.required_domain(0.0) is None
    assert v.required_domain(high) == v.required_domain(low) == v.REQUIRED_OUT_OF_DOMAIN and low < 0.0 < 100.0 < high


def test_the_quartile_bars_need_four_configurations(monkeypatch):
    """E215: with fewer than four, the quartile positions coincide with the headline's, so only the headline is pinned."""

    monkeypatch.setattr(v, "quality_sd", lambda row: 1.0)
    def ladder(n):
        return [bar["id"] for bar in v.bar_levels({"rows": [{"id": f"r{i}", "summary": SimpleNamespace(displayed=float(i), provisional=False)} for i in range(n)]})[1]]

    assert ladder(1) == [] and ladder(3) == [v.BAR_ID] and ladder(4) == [item[0] for item in v.BAR_LADDER]


def test_routes_inherit_their_sources_workload_mix():
    """E208: a route's token-mix status uses the category shares its source publishes; never AA's Index-wide shares."""

    routes = documents()["planRoutes"]
    sourced = {**routes, "sourceEvidence": {"lab": {"workloadMix": {"outputPct": 0.3}}},
               "routes": [dict(routes["routes"][0], sourceEvidenceId="lab"), routes["routes"][1]]}
    rows = {row["id"]: row for row in v.assemble(CONFIGURATIONS, documents(planRoutes=sourced), release_day=DAY)["rows"]}
    statuses = {row_id: [item["mixCheck"] for item in rows[row_id]["routeCandidates"]] for row_id in ("a", "b")}
    assert statuses == {"a": [pr.MIX_UNIDENTIFIED], "b": [pr.MIX_NOT_REPORTED]}


def test_a_plan_row_whose_tariff_bound_cannot_be_built_leaves_r_w(monkeypatch):
    """E183: a row on a price not in force without a current-tariff domain is not a Plan box (its claims stay unresolved)."""

    result, _frozen = scored()
    assert "b" in [box.row for box in v.plan_boxes(result)]
    row = next(item for item in result["rows"] if item["id"] == "b")
    row["valuationGate"] = {**row["valuationGate"], "outcome": v.GATE_NOT_IN_FORCE}
    monkeypatch.setattr(v, "blocker_domain", lambda gate, basis: None)
    assert "b" not in [box.row for box in v.plan_boxes(result)]


def test_common_leaf_diagnostic_drops_sparse_leaves_for_every_row():
    """E226: leaves fewer than 90% of rows observe are removed for all rows; effects, rank changes and bar reach."""

    result, frozen = scored()
    output = v.score(result, frozen)
    common = output["diagnostics"]["commonLeaf"]
    rows = result["rows"]
    counts = {leaf.key: sum(1 for row in rows if leaf.key in row["evidence"]["observations"]) for leaf in q.LEAVES}
    assert common["sparseLeaves"] == sorted(key for key, count in counts.items() if count < 0.9 * len(rows)) and common["label"] == v.COMMON_LEAF_LABEL
    per_row = {row["id"]: output_row for row in rows for output_row in [None]}
    direct = v.common_leaf_diagnostic(rows, {row["id"]: {basis: {"value": 1.0, "costScore": 50.0} for basis in v.BASES} for row in rows}, frozen, 1.0)
    for row in rows:
        quality = v.deletion_quality(row["evidence"]["observations"], set(direct["sparseLeaves"]))
        assert direct["rows"][row["id"]]["effect"] == pytest.approx(row["summary"].displayed - quality)
    assert direct["flagged"] == sorted(row_id for row_id, item in direct["rows"].items() if abs(item["costDoublings"]) > 1.0)
    assert [item["bar"] for item in direct["barReach"]] == [bar["id"] for bar in frozen["barReferences"]] and per_row


def test_unverified_and_change_flagged_rows_compete_without_labels():
    """E222/E228: such rows enter as blockers: their own frontier and bar statuses are withheld."""

    result, frozen = scored()
    row = next(item for item in result["rows"] if item["id"] == "a")
    row["valuationGate"] = {**row["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    api = v.interval_outputs(result, frozen, "api")
    assert "a" in api["blockers"] and api["frontier"]["a"] == {"status": v.WITHHELD_OTHER}
    b = next(item for item in result["rows"] if item["id"] == "b")
    selected = b["routeSelection"]["selected"]
    b["routeSelection"] = {**b["routeSelection"], "selected": {**selected, "expiry": "possibly-superseded", "route": {**selected["route"], "changeDetectedOn": "2026-10-15"}}}
    plan = v.interval_outputs(result, frozen, "plan")
    assert "b" in plan.get("blockers", []) or plan["status"] != "evaluated"


def test_expired_and_fault_window_plan_routes_stop_blocking():
    """O155: a hard-expired (in grace) or fault-window Plan route is listed and flagged but neither competes nor blocks."""

    for change in ({"expiry": "expired"}, {"faultWindow": {"id": "f"}}):
        result, frozen = scored()
        b = next(item for item in result["rows"] if item["id"] == "b")
        b["routeSelection"] = {**b["routeSelection"], "selected": {**b["routeSelection"]["selected"], **change}}
        plan = v.interval_outputs(result, frozen, "plan")
        assert plan["staleListed"] == ["b"] and "b" not in plan["universe"] and "b" not in plan.get("blockers", []) and "b" not in plan["unevaluable"]
    assert "staleListed" not in v.interval_outputs(*scored(), "api")


def test_supplements_fill_only_missing_leaves_in_source_order():
    """O36: an independent result beats a provider claim; neither replaces a leaf the primary source has."""

    documents_ = {"leafEvidence": {"supplements": [
        {"modelId": "a", "leaf": "terminalBench", "value": 40.0, "unit": "percent", "sourceType": "model_provider_claim", "url": "p", **comparable("terminalBench")},
        {"modelId": "a", "leaf": "terminalBench", "value": 30.0, "unit": "percent", "sourceType": "independent", "url": "i", **comparable("terminalBench")},
        {"modelId": "a", "leaf": "bugHunt", "value": 52.0, "unit": "fixedOf105", "sourceType": "independent", **comparable("bugHunt")},
        {"modelId": "a", "leaf": "frontierCode", "value": 0.5, "unit": "fraction", "sourceType": "independent", **comparable("frontierCode")}], "sourceRegistry": REGISTRY},
        "tb4": {"providerClaims": [{"cohortModelId": "b", "valuePct": 31.2, "eligibleForRanking": True, "claimId": "c1"},
                                   {"cohortModelId": "z", "valuePct": 9.0, "eligibleForRanking": False}]}}
    chosen = v.leaf_supplements(documents_)
    assert chosen[("a", "terminalBench")]["url"] == "i" and chosen[("b", "terminalBench")]["artifact"] == "tb4" and ("z", "terminalBench") not in chosen
    evidence = v.leaf_evidence("a", "max", {"slug": "a"}, [], None, chosen)
    assert evidence["observations"]["terminalBench"].z == 30.0 and evidence["provenance"]["terminalBench"]["sourceType"] == "independent"
    # O163: a Bug Hunt fill is a count of bugs fixed, used unrescaled.
    assert evidence["observations"]["bugHunt"].z == 52.0 and evidence["observations"]["frontierCode"].z == 50.0
    # E237: a fill without the leaf's benchmark version, or without its metric, stops the build; another leaf needs its label.
    for broken in ({"benchmarkVersion": "FrontierCode 1.0", "metric": "main"}, {"benchmarkVersion": "FrontierCode 1.1"}):
        with pytest.raises(ValueError, match=r"a: the frontierCode gap fill must state benchmark version 'FrontierCode 2.0' and its metric \(E237\)"):
            v.leaf_supplements({"leafEvidence": {"supplements": [{"modelId": "a", "leaf": "frontierCode", "sourceType": "independent", **broken}]}, "tb4": {}})
    v.check_comparability({"modelId": "a", "leaf": "hle", "benchmarkVersion": v.LEAF_LABELS["hle"], "metric": "accuracy"})
    # E239: another party's result counts only from a source registered for the leaf.
    unregistered = {"modelId": "a", "leaf": "frontierCode", "sourceType": "independent", **comparable("frontierCode"), "publisher": "Some blog"}
    with pytest.raises(ValueError, match=r"a: 'Some blog' is not a registered frontierCode source \(E239\)"):
        v.leaf_supplements({"leafEvidence": {"supplements": [unregistered], "sourceRegistry": REGISTRY}, "tb4": {}})


def test_incomplete_configurations_are_listed_not_ranked_and_need_a_logged_search():
    """O36: a configuration missing a leaf leaves the ranking; each missing leaf needs a search logged within 7 days."""

    result = assembled()
    assert all(len(row["evidence"]["observations"]) == len(q.LEAVES) for row in result["rows"])
    incomplete = result["incomplete"]
    missing = {(item["id"], leaf) for item in incomplete for leaf in item["missing"]}
    searches = [{"modelId": model_id, "leaf": leaf, "searchedOn": "2026-10-19"} for model_id, leaf in missing]
    v.check_leaf_searches(incomplete, {"leafEvidence": {"searches": searches}}, DAY)
    if missing:
        stale = [dict(item, searchedOn="2026-10-11") for item in searches]
        with pytest.raises(ValueError, match=r"no exhaustive search for .* \(O36\)"):
            v.check_leaf_searches(incomplete, {"leafEvidence": {"searches": stale}}, DAY)
    with pytest.raises(ValueError, match=r"x: no exhaustive search for frontierCode"):
        v.check_leaf_searches([{"id": "x", "missing": ["frontierCode"]}], {}, DAY)


def test_listed_frontier_family_search_needs_a_resolved_open_web_step():
    """I28: a frontier family's search logs open-web queries; each candidate is registered or rejected with a reason."""

    row = [{"id": "x", "missing": ["frontierCode"]}]
    registry = {"frontierCode": ["Artificial Analysis", "Cognition"]}
    search = {"modelId": "x", "leaf": "frontierCode", "searchedOn": "2026-10-19"}

    def check(open_web):
        documents = {"leafEvidence": {"searches": [dict(search, openWeb=open_web)], "sourceRegistry": registry}}
        v.check_leaf_searches(row, documents, DAY, frozenset({"x"}))

    v.check_leaf_searches(row, {"leafEvidence": {"searches": [search]}}, DAY)  # not a frontier family: no step needed
    check({"queries": ["x frontiercode"], "candidates": [{"url": "u", "resolution": "reject", "reason": "different effort"},
                                                           {"url": "w", "publisher": "Cognition", "resolution": "register", "reason": "added 2026-10-19"}]})
    with pytest.raises(ValueError, match=r"x: the frontierCode search logs no open-web discovery step \(I28\)"):
        check(None)
    with pytest.raises(ValueError, match=r"candidate u for frontierCode is unresolved"):
        check({"queries": ["q"], "candidates": [{"url": "u", "resolution": "reject"}]})
    with pytest.raises(ValueError, match=r"candidate u for frontierCode awaits its registry addition"):
        check({"queries": ["q"], "candidates": [{"url": "u", "publisher": "Blog", "resolution": "register", "reason": "same version"}]})


def test_sampling_noise_per_leaf_and_rank_separability():
    """O39: plug-in binomial noise from each leaf's task count, Omniscience from its +1/0/-1 question shares; the separability diagnostic counts adjacent ranks apart by more than that noise."""

    assert v.sampling_sd("frontierCode", q.Observation(50.0), {}) == pytest.approx(100 * (0.25 / 132) ** 0.5)  # FrontierCode 2.0's 132 tasks (O136)
    ternary = v.sampling_sd("omniscience", q.Observation(60.0), {"accuracy": 0.5, "hallucinationRate": 0.4})
    # O136: AA-Omniscience v1.1 has 3,000 questions.
    assert ternary == pytest.approx(100 * ((0.5 + 0.2 - 0.3 ** 2) / 3000) ** 0.5 / 2)
    jeffreys = 1800.5 / 3001
    assert v.sampling_sd("omniscience", q.Observation(60.0), {}) == pytest.approx(100 * (jeffreys * (1 - jeffreys) / 3000) ** 0.5)
    # I28: a 0% or 100% score keeps a positive spread under the (k + 1/2) / (n + 1) proportion.
    assert v.sampling_sd("frontierPhysics", q.Observation(0.0), {}) == pytest.approx(100 * ((0.5 / 55) * (54.5 / 55) / 54) ** 0.5)  # FrontierPhysics's 54 tasks (n=54 approximation, E367)
    result, frozen = scored()
    output = v.score(result, frozen)
    separability = output["diagnostics"]["rankSeparability"]
    # The fixture's c is a subset-workload row, so its mixed-display neighbours cross workloads and are counted apart (reviewer 73);
    # the main-workload pair a-b is formed within the main workload's own order whether or not c sits between them (reviewer 158).
    api = separability["api"]
    assert set(separability["valueSd"]) == {"a", "b", "c"} and api["adjacentPairs"] == 1 and api["crossWorkloadAdjacentPairs"] >= 1
    assert api["crossWorkloadAdjacentPairs"] + 1 >= 2 and (api["medianSeparation"] is None) == (api["adjacentPairs"] == 0)
    assert len(separability["assumptions"]) == len(v.SAMPLING_ASSUMPTIONS) == 4  # O225 removed the Vals standard-error assumption; O231 added Argo-Bench's
    lone = v.rank_separability({"rows": result["rows"][:1]}, {"a": {basis: {"value": 1.0} for basis in v.BASES}})
    assert {key: lone["api"][key] for key in ("adjacentPairs", "separableAdjacentPairs", "medianSeparation")} == {"adjacentPairs": 0, "separableAdjacentPairs": 0, "medianSeparation": None}
    assert lone["api"]["bands"] == {"a": [1, 1]}


def test_bug_hunt_sampling_noise_is_a_binomial_planted_part_plus_a_poisson_unplanted_count():
    """O163: the Bug Hunt leaf is a count, so its task-sampling SD is the binomial over the 105 planted bugs (Jeffreys
    plug-in) plus the unplanted fixes read as a Poisson count (floored at 0.5); O170 rescales it with the leaf, drawn inside 0-100."""

    observation = q.bug_hunt_z(59.5, v.BUG_HUNT_HALF_WIDTH)
    p = 52.5 / 106.0
    assert v.sampling_sd("bugHunt", observation, {"planted": 52.0, "unplanted": 7.5}) == pytest.approx(math.sqrt(105 * p * (1 - p) + 7.5))
    # E309: the correlation stress widens or narrows the SD by 2*rho*sqrt(vP*vU); a perfect negative one floors at 0.
    vp, vu = 105 * p * (1 - p), 7.5
    assert v.sampling_sd("bugHunt", observation, {"planted": 52.0, "unplanted": 7.5}, bug_hunt_rho=1.0) == pytest.approx(math.sqrt(vp) + math.sqrt(vu))
    assert v.sampling_sd("bugHunt", observation, {"planted": 52.0, "unplanted": 7.5}, bug_hunt_rho=-1.0) == pytest.approx(abs(math.sqrt(vp) - math.sqrt(vu)))
    # The unplanted variance never falls below 0.5, whether the count is zero, small or absent.
    for unplanted in (0.0, 0.2, None):
        assert v.sampling_sd("bugHunt", observation, {"planted": 52.0, "unplanted": unplanted}) == pytest.approx(math.sqrt(105 * p * (1 - p) + 0.5))
    # The planted part is capped at the 105 planted bugs; a Vals-style published standard error still wins.
    top = 105.5 / 106.0
    assert v.sampling_sd("bugHunt", q.bug_hunt_z(120.0), {"planted": 106.0, "unplanted": 14.0}) == pytest.approx(math.sqrt(105 * top * (1 - top) + 14.0))
    assert v.sampling_sd("bugHunt", observation, {"planted": 52.0, "unplanted": 7.5, "stderr": 2.0}) == 2.0
    # A count without a planted/unplanted split (another party's fill) is one Poisson count, floored at 0.5.
    assert v.sampling_sd("bugHunt", q.bug_hunt_z(90.0), {}) == pytest.approx(math.sqrt(90.0))
    assert v.sampling_sd("bugHunt", q.bug_hunt_z(0.0), {}) == pytest.approx(math.sqrt(0.5))
    assert not v.binomial_leaf("bugHunt", {"planted": 52.0}) and v.binomial_leaf("frontierCode", {})
    kernel = v.sampling_kernel("bugHunt", observation, {"planted": 52.0, "unplanted": 7.5})
    assert kernel.family == "normal" and kernel.params[0] == 59.5 and kernel.params[2:] == (0.0, 100.0)  # O170: 0-100 like every leaf
    assert v.sampling_kernel("omniscience", q.Observation(55.0), {"accuracy": 0.5, "hallucinationRate": 0.4}).params[2:] == (0.0, 100.0)
    # The S1T stream carries a's planted and unplanted counts from its evidence into the kernel.
    record = {"modelId": "a", "matched": True, "effort": "max", "fixedOf105": 60.0, "extras": 30.0, "sampleN": 3}
    result, _ = scored(bugHunt={"models": [record]})
    panel = {item.row: item for item in v.scenario_panel(result, "api", sampling=True)}
    drawn = panel["a"].leaves["bugHunt"]
    # O170: on the fixture board (maxima summing to 100) the count reads as its percentage, drawn inside 0-100.
    assert drawn.params[0] == 90.0 and drawn.params[3] == 100.0
    high = 60.5 / 106.0
    assert drawn.params[1] == pytest.approx(math.sqrt(105 * high * (1 - high) + 30.0))
    # E19 band: the Bug Hunt leaf is stressed on both sides inside its 0-100 domain.
    stressed = {item.row: item for item in v.scenario_panel(result, "api", harness=6.0)}["a"].leaves["bugHunt"]
    assert stressed.params == pytest.approx((87.0, 93.0))


def test_a_subset_workload_row_is_never_tested_or_banded_against_the_main_workload():
    """Reviewer 73 (O17, O117): adjacent pairs across workloads are counted apart and the subset row joins no band."""

    rows = [{"id": name, "cost": {"workload": "sub" if name == "b" else "main"}, "plan": {}, "evidence": {"observations": {}, "provenance": {}}} for name in "abc"]
    values = {"a": 60.0, "b": 59.0, "c": 58.5}
    result = v.rank_separability({"rows": rows, "mainWorkload": "main"}, {name: {basis: {"value": values[name]} for basis in v.BASES} for name in "abc"})
    # a and c are adjacent in the main workload's own order though b sits between them in the mixed display (reviewer 158).
    assert result["api"]["crossWorkloadAdjacentPairs"] == 2 and result["api"]["adjacentPairs"] == 1
    # The bands keep each row's position in the full value order (c is third), and b has none.
    assert result["api"]["bands"] == {"a": [1, 1], "c": [3, 3]}



def test_gap_fill_bars_report_each_variant():
    """E234: removing or lowering the fills is a sensitivity on the displayed-record cheapest row; labels never change."""

    result, frozen = scored()
    bars = v.gap_fill_bars(result, frozen, 5.0)
    entry = bars["bases"]["api"][0]
    assert set(entry) >= {"published", "removed", "lowered", "survives"} and bars["meanOffset"] == 5.0
    assert v.gap_fill_bars(result, frozen, None)["meanOffset"] is None


def test_rank_bands_correlation_grid_and_listed_indicative_values():
    """O42: bands of ranks within noise of the band's first row; I26: a correlation grid; O41: listed families' indicative values."""

    assert v.separation(1.0, 1.0, 0.0) == pytest.approx(1.96 * 2 ** 0.5) and v.separation(1.0, 1.0, 1.0) == 0.0
    bands = v.rank_bands([(60.0, "a"), (59.0, "b"), (50.0, "c"), (49.5, "d")], {"a": 1.0, "b": 1.0, "c": 1.0, "d": 1.0})
    assert bands == {"a": [1, 2], "b": [1, 2], "c": [3, 4], "d": [3, 4]} and v.rank_bands([], {}) == {}
    result, frozen = scored()
    output = v.score(result, frozen)
    separability = output["diagnostics"]["rankSeparability"]
    assert set(separability["api"]["byCorrelation"]) == {"0.0", "0.3", "0.6"} and separability["bias"].startswith("net direction not established")
    # E309: the separability statement restated at planted/unplanted correlations -1, 0 and +1.
    covariance = separability["api"]["bugHuntCovariance"]
    assert set(covariance) == {"-1", "+0", "+1"} and covariance["+0"]["bandsUnchanged"] is True
    assert covariance["+0"]["separableAdjacentPairs"] == separability["api"]["separableAdjacentPairs"]
    # E355: restated with LiveBench's category dependence at its sqrt(7) envelope; never a narrower statement than the primary.
    dependence = separability["api"]["liveBenchDependence"]
    assert dependence["factor"] == pytest.approx(7 ** 0.5) and dependence["qualityMargin"] >= separability["qualityMargin"] - 1e-9
    assert dependence["separableAdjacentPairs"] <= separability["api"]["separableAdjacentPairs"] and isinstance(dependence["bandsUnchanged"], bool)
    # E356: the stresses applied together never read narrower than any one of them.
    joint = separability["api"]["jointAdverseStress"]
    assert joint["liveBenchFactor"] == pytest.approx((14) ** 0.5) and joint["qualityMargin"] >= dependence["qualityMargin"] - 1e-9
    assert joint["qualityMargin"] >= covariance["+1"]["qualityMargin"] - 1e-9 and joint["separableAdjacentPairs"] <= dependence["separableAdjacentPairs"]
    assert "gdpvalWide" not in separability["api"] and set(separability["api"]["bands"]) == {"a", "b"}  # O220 retired the wide GDPval reading
    assert output["listedIndicative"] == []
    # O41: a frontier-family configuration listed for a missing leaf keeps an indicative value apart from the ranking.
    configurations = [dict(item, frontierFamily=True) for item in CONFIGURATIONS]
    pages = [page("a-max", 1.0), page("b-max", 4.0), page("c-max", 0.5, hleDiamond=None)]
    listed = v.assemble(configurations, documents(snapshot={"pages": pages}, leafEvidence=searched("c")), release_day=DAY)
    (entry,) = v.listed_indicative(listed, frozen)
    assert entry["id"] == "c" and entry["missing"] == ["hle"] and entry["label"].startswith("not ranked, not comparable")
    assert entry["api"]["value"] is not None and entry["coverage"] < 1.0
    orphan = v.listed_indicative({"listed": [dict(listed["listed"][0], cost=dict(listed["listed"][0]["cost"], workload="other"))]}, frozen)
    assert orphan[0]["api"] == {"costUsd": orphan[0]["api"]["costUsd"], "costScore": None, "value": None}


def test_listed_rows_beyond_the_anchors_are_disclosed_and_never_hold_a_release():
    """O58: the clip gate counts ranked rows only; a listed rendered-frontier row far beyond the low anchor is disclosed."""

    result, frozen = scored()
    listed = dict(result["rows"][0], id="z", name="Z (low)", aaTier="frontier", plan=dict(result["rows"][0]["plan"]))
    low = frozen["workloads"][listed["cost"]["workload"]]["anchors"]["api"]["low"]
    listed["cost"] = dict(listed["cost"], costUsd=low / 5.0)
    listed["plan"]["costUsd"] = None
    output = v.score({**result, "listed": [listed]}, frozen)
    (item,) = output["gates"]["listedBeyondAnchors"]
    assert item["id"] == "z" and item["basis"] == "api" and item["side"] == "below the low anchor" and item["factor"] == pytest.approx(5.0)
    assert item["beyondFactorLimit"] and item["renderedFrontier"] and output["gates"]["hold"] is False
    assert output["gates"]["population"].startswith("ranked rows only")
    assert v.listed_beyond_anchors([dict(listed, cost=dict(listed["cost"], costUsd=low * 2.0), aaTier="near")], frozen) == []
    assert v.listed_beyond_anchors([dict(listed, cost=dict(listed["cost"], workload="other"))], frozen) == []


def test_non_aa_sources_have_a_capture_clock():
    """O59: a non-AA source is at most 30 days old at the cutoff; O60: a capture after the cutoff needs a source that predates it."""

    from datetime import datetime, timezone

    cutoff = datetime(2026, 10, 23, 6, 26, 23, tzinfo=timezone.utc)
    day = cutoff.date()
    clock = {"source": "S", "capturedAt": "2026-10-23T07:58:31Z", "sourceUpdated": "2026-10-21"}
    v.check_source_clocks([clock, dict(clock, capturedAt="2026-10-23", sourceUpdated=None), dict(clock, capturedAt="2026-09-23T00:00:00Z")], day, cutoff)
    for bad, rule in ((dict(clock, capturedAt=None), "O59"), (dict(clock, capturedAt="2026-09-22T00:00:00Z"), "O59"),
                      (dict(clock, sourceUpdated="2026-10-23"), "O60"), (dict(clock, sourceUpdated=None), "O60"),
                      (dict(clock, capturedAt="2026-10-24", sourceUpdated=None), "O60")):
        with pytest.raises(ValueError, match=rule):
            v.check_source_clocks([bad], day, cutoff)
    documents = {"sweTracks": {"capturedAt": "2026-10-23T07:58:31Z", "sources": {"livebench2Overall": {"publisher": "P", "benchmark": "B", "updated": "2026-10-20"},
                                                                         "vibeCode": {"publisher": "Q", "benchmark": "retired (O225)"}}},
                 "bugHuntScoreboard": {"capturedAt": "2026-10-23T05:37:06Z", "sourceUpdated": "2026-10-19"}, "tb4": {},
                 "leafEvidence": {"cognitionCapture": {"file": "data/c.json", "capturedOn": "2026-10-23", "lastModified": "2026-10-22T22:28:12Z"}}}
    clocks = v.source_clocks(documents)
    assert [item["source"] for item in clocks] == ["P: B", "Bug Hunt Bench scoreboard", "Cognition: FrontierCode leaderboard"]
    assert clocks[0]["capturedAt"] == "2026-10-23T07:58:31Z" and v.source_clocks({}) == []


def test_noise_margin_companion_and_quality_margin():
    """O44: each bar's displayed-record result gets a companion at the bar plus the quality noise margin."""

    result, frozen = scored()
    margin = v.quality_margin(result)
    assert margin == pytest.approx(1.96 * 2 ** 0.5 * statistics.median(v.quality_sd(row) for row in result["rows"]))
    assert v.quality_margin({"rows": []}) is None
    entry = v.displayed_cheapest(result, frozen, "api", margin)["bars"][0]
    assert entry["margin"]["level"] == pytest.approx(entry["level"] + margin)
    assert "margin" not in v.displayed_cheapest(result, frozen, "api")["bars"][0]


def test_the_screen_reads_the_setters_frozen_noise_not_its_current_noise():
    """E352 (reviewers 127, 128): the pointwise screen takes the bar setter's SD from the bar record, frozen with the level."""

    result, frozen = scored()
    bars = frozen["barReferences"]
    pinned = {**frozen, "barReferences": [{**bar, "levelSd": 1000.0} for bar in bars]}
    bare = {**frozen, "barReferences": [{key: value for key, value in bar.items() if key != "levelSd"} for bar in bars]}
    gone = {**bare, "barReferences": [{**bar, "levelConfiguration": "left"} for bar in bare["barReferences"]]}
    frozen_sd = [bar["noise"] for bar in v.displayed_cheapest(result, pinned, "api")["bars"]]
    current_sd = [bar["noise"] for bar in v.displayed_cheapest(result, bare, "api")["bars"]]
    unknown = [bar["noise"] for bar in v.displayed_cheapest(result, gone, "api")["bars"]]
    # A frozen SD of 1000 swamps the denominator, so every non-zero Δ shrinks against the one read from the setter's current evidence.
    assert all(abs(f["delta"]) < abs(c["delta"]) for f, c in zip(frozen_sd, current_sd) if f and c and c["delta"])
    assert [item and item["status"] for item in unknown] == [None if item is None else v.NOISE_SETTER_GONE for item in current_sd]
    assert [item and item["setter"] for item in frozen_sd] == [item and item["setter"] for item in current_sd]


def test_a_configuration_has_one_plan_row_on_its_most_favorable_plan(monkeypatch):
    """O219 (amending O48): each configuration is ranked once, on the plan whose route gives the lowest Plan cost; its other
    plans are disclosed as alternatives; the band and separability rules for one configuration's several rows stay correct."""

    routes = documents()["planRoutes"]
    routes["routes"][0]["plan"] = "Plan One"
    routes["routes"].append({"id": "plan-a2", "plan": "Plan Two", "valueMultiple": 4.0, "valueMultipleKind": "controlled_account_workload_projection",
                             "modelIds": ["a"], "planPriceUsd": 20, "checkedOn": "2026-10-10", "allocationRegime": "single-model allocation"})
    result, frozen = scored(planRoutes=routes)
    variants = {row["id"]: row for row in v.plan_variants(result)["rows"]}
    # O224: c has no route, so it has no Plan row.
    assert set(variants) == {"a@plan-one", "b@plan-b"} and all(row["representative"] for row in variants.values())
    output = v.score(result, frozen)
    plan_rows = {row["id"]: row for row in output["planRows"]}
    rows = {row["id"]: row for row in output["rows"]}
    assert rows["a"]["planRowId"] == "a@plan-one" and rows["a"]["planScore"]["rank"] == plan_rows["a@plan-one"]["rank"]
    assert rows["a"]["planAlternatives"] == [{"plan": "Plan Two", "routeId": "plan-a2", "multiple": 4.0}]
    assert output["planRowRule"] == v.PLAN_ROW_RULE and "O219" in v.PLAN_ROW_RULE
    # A cheaper plan with a weaker grade still wins (the most favorable plan), and its route becomes the configuration's selection.
    routes["routes"].append({"id": "plan-a3", "plan": "Plan Three", "valueMultiple": 30.0, "valueMultipleKind": "user_assumption",
                             "evidenceClass": "user_assumption", "modelIds": ["a"], "planPriceUsd": 20, "checkedOn": "2026-10-10"})
    monkeypatch.setattr(v, "MIN_ANCHOR_REFERENCES", 1)  # a's assumed plan leaves b as the one measured Plan reference (O157)
    favoured, _ = scored(planRoutes=routes)
    row = next(item for item in favoured["rows"] if item["id"] == "a")
    assert row["routeSelection"]["plan"] == "Plan Three" and row["routeSelection"]["reason"] == plan_routes_module.FAVORABLE_PLAN
    # The band rule for a configuration's several rows (no instance since O219) stays exact.
    sd = {"a": 1.0, "b": 1.0}
    of = {"a@1": "a", "a@2": "a", "b@1": "b"}
    assert v.rank_bands([(60.0, "a@1"), (50.0, "a@2"), (59.0, "b@1")], sd, of) == {"a@1": [1, 3], "a@2": [1, 3], "b@1": [1, 3]}
    assert v.rank_bands([(60.0, "a@1"), (50.0, "b@1")], sd, of) == {"a@1": [1, 1], "b@1": [2, 2]}
    separability = output["diagnostics"]["rankSeparability"]["plan"]
    assert set(separability["bands"]) <= set(plan_rows) and separability["sameConfigurationAdjacentPairs"] == 0
    # O224: the subset-workload row c has no route, so no Plan row and no cross-workload Plan pair.
    assert separability["crossWorkloadAdjacentPairs"] == 0


def test_costed_bar_ladder_drops_rows_without_a_cost():
    """I28: the ladder over scored rows alone, beside the frozen ladder that keeps costless full-benchmark rows."""

    result, frozen = scored()
    output = v.score(result, frozen)
    ladder = output["diagnostics"]["costedBarLadder"]
    costless = sorted(row["id"] for row in output["rows"] if row["api"]["value"] is None)
    assert ladder["excluded"] == costless and ladder["population"] == len(output["rows"]) - len(costless)


def test_an_agent_pin_must_be_the_exact_record_when_one_exists():
    """E267 (I50 H1, I51 M1): one model, its identity and effort, read from the whole label; an empty or dangling pin stops
    the build when an exact record exists; a mixed-model record is never exact; effort-less rows are covered."""

    records = {"DeepSeek Harness - DeepSeek V4.1 Flash 1017 ({'reasoning_effort': 'max'})": {}, "Claude Code - Opus 5.5 (high)": {},
               "Codex - GPT-6 Luna (max) + GPT-6 Sol (max)": {}, "Claude Code - Fable 5.1 (max) (with fallback)": {},
               "Claude Code - MiMo-V2.6-Pro": {}, "Kimi Code CLI - MiMo-V2.6-Flash (high)": {}, "Odd - X (max) ({'reasoning_effort': 'low'})": {}}
    ds = {"id": "ds", "name": "DeepSeek V4.1 Flash 1017 (max)", "family": "DeepSeek V4.1 Flash 1017", "effort": "max"}
    luna = {"id": "luna", "name": "GPT-6 Luna (max)", "family": "GPT-6 Luna", "effort": "max"}
    fable = {"id": "fable", "name": "Claude Fable 5.1 (max)", "family": "Claude Fable 5.1", "effort": "max"}
    mimo = {"id": "mimo-v2-6-pro", "name": "MiMo-V2.6-Pro", "family": "MiMo-V2.6-Pro", "effort": None}
    flash = {"id": "mimo-v2-6-flash", "name": "MiMo-V2.6-Flash", "family": "MiMo-V2.6-Flash", "effort": None}
    odd = {"id": "odd", "name": "X (max)", "family": "X", "effort": "max"}
    assert v.parse_agent_label("Codex - GPT-6 Luna (max) + GPT-6 Sol (max)") is None and v.parse_agent_label("no separator") is None
    assert v.parse_agent_label("Claude Code - Fable 5.1 (max) (with fallback)") == {"agent": "Claude Code", "model": "Fable 5.1", "effort": "max"}
    assert v.exact_agent_records(luna, records) == [] and v.exact_agent_records(odd, records) == []  # mixed or self-contradicting labels
    assert v.exact_agent_records(fable, records) == ["Claude Code - Fable 5.1 (max) (with fallback)"]
    # O140: MiMo-V2.6-Flash's one reasoning mode (thinking on, default) is the "high" record.
    assert v.exact_agent_records(mimo, records) == ["Claude Code - MiMo-V2.6-Pro"] and v.exact_agent_records(flash, records) == ["Kimi Code CLI - MiMo-V2.6-Flash (high)"]
    pins = {"ds": {basket.CODING_AGENT_INDEX: "DeepSeek Harness - DeepSeek V4.1 Flash 1017 ({'reasoning_effort': 'max'})"},
            "fable": {basket.CODING_AGENT_INDEX: "Claude Code - Fable 5.1 (max) (with fallback)"},
            "mimo-v2-6-pro": {basket.CODING_AGENT_INDEX: "Claude Code - MiMo-V2.6-Pro"}}
    # E267 (I52 M1): the record is derived; a pin is only a choice among several exact records, and any other pin stops.
    assert [v.agent_record_for(row, pins, records) for row in (ds, luna, fable, mimo, flash)] == [
        "DeepSeek Harness - DeepSeek V4.1 Flash 1017 ({'reasoning_effort': 'max'})", None, "Claude Code - Fable 5.1 (max) (with fallback)",
        "Claude Code - MiMo-V2.6-Pro", "Kimi Code CLI - MiMo-V2.6-Flash (high)"]
    assert v.parse_agent_label("Odd - X (max) ({'reasoning_effort': 'low'})") is None  # a disagreeing pair never reads
    assert v.agent_record_for(ds, {}, records) == "DeepSeek Harness - DeepSeek V4.1 Flash 1017 ({'reasoning_effort': 'max'})"
    for row, pin in ((ds, "DeepSeek Harness - DeepSeek V4.1 Flash 1017 (max)"), (luna, "Codex - GPT-6 Luna (max) + GPT-6 Sol (max)"),
                     (flash, "Claude Code - MiMo-V2.6-Pro")):
        with pytest.raises(ValueError, match=f"{row['id']}: its Coding Agent Index pin .* is not an exact record"):
            v.agent_record_for(row, {row["id"]: {basket.CODING_AGENT_INDEX: pin}}, records)
    twice = {**records, "Other Agent - DeepSeek V4.1 Flash 1017 (max)": {}}
    with pytest.raises(ValueError, match="ds: AA's Coding Agent Index has several exact records"):
        v.agent_record_for(ds, {}, twice)
    assert v.agent_record_for(ds, {"ds": {basket.CODING_AGENT_INDEX: "Other Agent - DeepSeek V4.1 Flash 1017 (max)"}}, twice) == "Other Agent - DeepSeek V4.1 Flash 1017 (max)"
    # I53 M1: AA's real two-form label reads as one effort; a label the grammar cannot read for the model stops the build.
    luna_real = "Codex - GPT-6 Luna (max) ({'reasoning_effort': 'max'})"
    assert v.parse_agent_label(luna_real) == {"agent": "Codex", "model": "GPT-6 Luna", "effort": "max"}
    assert v.agent_record_for(luna, {}, {luna_real: {}}) == luna_real
    # O54: MiMo-V2.6-Pro's record at high is exact too.
    assert v.exact_agent_records(mimo, {"A - MiMo-V2.6-Pro (high)": {}}) == ["A - MiMo-V2.6-Pro (high)"]
    # E4a: persistent is its own Coding Agent effort in the grammar, matching only a persistent configuration.
    persistent = {"id": "gpt-6.3-astra-persistent", "name": "GPT-6.3 Astra (persistent)", "family": "GPT-6.3 Astra", "effort": "persistent"}
    assert v.parse_agent_label("Codex - GPT-6.3 Astra (Persistent)") == {"agent": "Codex", "model": "GPT-6.3 Astra", "effort": "persistent"}
    assert v.exact_agent_records(persistent, {"Codex - GPT-6.3 Astra (Persistent)": {}, "Codex - GPT-6.3 Astra (Max)": {}}) == ["Codex - GPT-6.3 Astra (Persistent)"]


def test_frontiercode_cross_source_reads_cognitions_2_0_board_at_exact_configurations():
    """O153: AA's FrontierCode 2.0 run against Cognition's 2.0 board through the registered exact map; a Cognition-filled
    leaf never sits on the AA side; a gap Cognition could fill without a recorded fill stops the build."""

    from types import SimpleNamespace

    def row(row_id, z=None, source=None):
        observations = {"frontierCode": SimpleNamespace(z=z)} if z is not None else {}
        return {"id": row_id, "configurationId": row_id, "evidence": {"observations": observations, "provenance": {"frontierCode": source} if source else {}}}

    cognition = {"v2_0": {"data": {"M": {"high": {"main": {"new_score": 0.40}}, "low": {"main": {"new_score": 0.20}}, "na": {"main": {"new_score": 0.10}}},
                                   "N": {"max": {"main": {"new_score": 0.30}}}}},
                 "v2_0Map": {"a": {"model": "M", "effort": "high"}, "b": {"model": "M", "effort": "low"}, "c": {"model": "N", "effort": "max"},
                             "d": {"model": "M", "effort": None}, "e": {"model": "M", "effort": "max"}}}
    assert v.cognition_score(cognition, "d") == pytest.approx(10.0) and v.cognition_score(cognition, "e") is None and v.cognition_score(cognition, "z") is None
    rows = [row("a", 42.0), row("b", 21.0), row("c", 29.0), row("f", 30.0, {"sourceType": "independent"})]
    result = v.frontiercode_cross_source(rows, cognition)
    assert result["panel"] == ["a", "b", "c"] and result["tau"] == pytest.approx(1.0) and result["scale"] == "tested"
    assert result["meanOffset"] == pytest.approx(((40 - 42) + (20 - 21) + (30 - 29)) / 3) and result["maxAbsOffset"] == pytest.approx(2.0)
    small = v.frontiercode_cross_source(rows[:1], cognition)
    assert small["tau"] is None and small["scale"] == "scale equivalence not tested" and small["meanOffset"] == pytest.approx(-2.0)
    assert v.frontiercode_cross_source([], {})["maxAbsOffset"] is None
    v.check_cognition_fills(rows + [row("z")], cognition)
    with pytest.raises(ValueError, match="O153"):
        v.check_cognition_fills([row("b")], cognition)

def test_the_manifest_registers_every_aa_row_and_matches_the_grammar():
    """O64 (I56 M1): the real manifest covers every captured row and agrees with the E267 grammar for every cohort row."""

    from valuerank.paths import DATA
    captured = json.loads((DATA / "aa" / "coding_agents_capture.json").read_text())["configurations"]
    manifest = json.loads((DATA / "aa" / "coding_agents_manifest.json").read_text())
    v.check_agent_manifest(captured, manifest)
    records = {item["label"]: item for item in captured}
    scores = json.loads((DATA / "scores.json").read_text())
    mapping = json.loads((DATA / "v3_configuration_map.json").read_text())["rows"]  # E267: a pin chooses among several exact records
    for model in scores["models"]:
        if model.get("aaFrontierTier"):
            configuration = {"id": model["id"], "name": model["name"], "family": model.get("family") or model["name"], "effort": model.get("aaVariant")}
            v.agent_record_for(configuration, mapping, records, manifest)


def test_any_change_to_aa_rows_stops_the_build_until_the_manifest_is_reviewed():
    """O64 (I56 M1): a new row, a changed label, a vanished row or two rows sharing a label all stop the build."""

    captured = [{"id": "1", "label": "Agent - A (max)"}, {"id": "2", "label": "Agent - B (max)"}]
    manifest = {"rows": {"1": {"label": "Agent - A (max)", "classification": "exact", "configurationId": "a"},
                         "2": {"label": "Agent - B (max)", "classification": "other", "reason": "outside the cohort"}}}
    v.check_agent_manifest(captured, manifest)
    for changed, message in (([*captured, {"id": "3", "label": "Claude Code + MCP - A (Max)"}], "is not in the manifest"),
                             ([captured[0], {"id": "2", "label": "Agent - B2 (max)"}], "but AA now labels it"),
                             ([captured[0]], "AA no longer lists it"),
                             ([*captured, {"id": "4", "label": "Agent - A (max)"}], "more than one Coding Agent Index row")):
        with pytest.raises(ValueError, match=message):
            v.check_agent_manifest(changed, manifest)


def test_the_manifest_and_the_grammar_must_agree():
    """O64: the manifest decides; the E267 grammar is a cross-check, and a disagreement stops the build."""

    a = {"id": "a", "name": "A (max)", "family": "A", "effort": "max"}
    records = {"Agent - A (max)": {}, "Agent - A [max]": {}}
    agree = {"rows": {"1": {"label": "Agent - A (max)", "classification": "exact", "configurationId": "a"},
                      "2": {"label": "Agent - A [max]", "classification": "other", "reason": "reviewed"}}}
    assert v.agent_record_for(a, {}, records, agree) == "Agent - A (max)"
    unread = {"rows": {"2": {"label": "Agent - A [max]", "classification": "exact", "configurationId": "a"}}}
    with pytest.raises(ValueError, match=r"a: the manifest registers \['Agent - A \[max\]'\].*grammar reads \['Agent - A \(max\)'\]"):
        v.agent_record_for(a, {}, records, unread)
    with pytest.raises(ValueError, match="the manifest registers \\[\\]"):
        v.agent_record_for(a, {}, records, {"rows": {}})


def test_assembly_reads_the_manifest():
    agents = documents()["codingAgents"]
    agents["configurations"].append({"id": "new", "label": "Claude Code + MCP - A (Max)", "meanCostPerTaskUsd": 1.0, "components": []})
    manifest = fixture_manifest(documents()["codingAgents"])
    with pytest.raises(ValueError, match="review the Coding Agent Index manifest"):
        v.assemble(CONFIGURATIONS, documents(codingAgents=agents, codingAgentsManifest=manifest), release_day=DAY)


def test_agent_safety_sums_blocked_and_fallback_attempts():
    """O63: disclosed and flagged, never a cost or quality change."""

    record = {"components": [{"attempts": 300, "safety": {"blocked": 2, "fallback": 0, "fallbackModels": []}},
                             {"attempts": 372, "safety": {"blocked": 0, "fallback": 5, "fallbackModels": ["B"]}}]}
    assert v.agent_safety(record) == {"status": "flagged", "attempts": 672, "blocked": 2, "fallback": 5, "fallbackModels": ["B"]}
    assert v.agent_safety(None) is None and v.agent_safety({"components": [{"attempts": 1}]}) == {"status": "not captured"}
    clean = {"components": [{"attempts": 1, "safety": {"blocked": 0, "fallback": None, "fallbackModels": []}}]}
    assert v.agent_safety(clean)["status"] == "none"



def test_the_basket_captures_describe_the_same_aa_state_and_predate_the_cutoff():
    """I57 M1, O65: the Coding Agent Index and cost-chart captures carry an instant within 7 days of the model pages and
    before the release cutoff."""

    pages = {"capturedAt": "2026-10-18T00:00:00Z", "pages": documents()["snapshot"]["pages"]}
    for agents, message in (({**documents()["codingAgents"], "capturedAt": None}, "carries no capture instant"),
                            ({**documents()["codingAgents"], "capturedAt": "2026-10-01T00:00:00Z"}, "more than 7 days apart"),
                            ({**documents()["codingAgents"], "capturedAt": "2026-10-20T00:00:00Z"}, r"was taken after the release cutoff \(O65\)")):
        with pytest.raises(ValueError, match=message):
            v.assemble(CONFIGURATIONS, documents(snapshot=pages, codingAgents=agents), release_day=DAY)
    # I60 L1: the chart capture is tested against the cutoff too.
    with pytest.raises(ValueError, match=r"AA frontier chart capture \(2026-10-20T00:00:00Z\) was taken after the release cutoff"):
        v.assemble(CONFIGURATIONS, documents(snapshot=pages, frontierCapture={"captured_at": "2026-10-20T00:00:00Z", "points": []}), release_day=DAY)


def test_rereads_name_the_pinned_capture_and_match_their_files(tmp_path):
    """I60 L6: an O68 re-read record names the pinned capture by hash, and each 'unchanged' result holds."""

    documents = v.load_documents(v.DATA)
    v.check_rereads(documents)
    assert all(v.reread_matches(item) for item in documents["sourceRereads"]["rereads"])
    # No re-read is recorded at this release (O211 removed the last one); a record built from the pinned Cognition capture
    # exercises the same checks, so the guard stays tested whether or not the data file carries a record.
    capture = documents["leafEvidence"]["cognitionCapture"]
    synthetic = {"source": "Cognition: FrontierCode leaderboard", "pinned": capture["file"], "file": capture["artifact"],
                 "reReadAt": "2026-11-26T00:00:00Z", "result": "unchanged", "compare": "sha256", "pinnedSha256": capture["sha256"], "lastModified": capture["lastModified"],
                 "pinnedKey": "leafEvidence.cognitionCapture.sha256"}
    v.check_rereads({**documents, "sourceRereads": {"rereads": [synthetic]}})
    assert v.reread_matches(synthetic)
    record = (documents["sourceRereads"]["rereads"] or [synthetic])[0]
    stale = {**documents, "sourceRereads": {"rereads": [{**record, "pinnedSha256": "0" * 64}]}}
    with pytest.raises(ValueError, match="not the pinned one"):
        v.check_rereads(stale)
    assert not v.reread_matches({**record, "pinnedSha256": "0" * 64})
    # A scrape is compared on named fields; a committed pinned file is checked too.
    fields = ["rows"]
    (tmp_path / "reread.json").write_text(json.dumps({"rows": [1], "capturedAt": "later"}))
    (tmp_path / "pinned.json").write_text(json.dumps({"rows": [1], "capturedAt": "earlier"}))
    (tmp_path / "other.json").write_text(json.dumps({"rows": [2]}))
    scrape = {"file": "reread.json", "pinned": "absent.json", "compare": fields, "comparedSha256": v._compared_hash({"rows": [1]}, fields)}
    assert v.reread_matches(scrape, tmp_path)
    assert v.reread_matches({**scrape, "pinned": "pinned.json"}, tmp_path)
    assert not v.reread_matches({**scrape, "comparedSha256": "0" * 64}, tmp_path)
    assert not v.reread_matches({**scrape, "pinned": "other.json"}, tmp_path)
    assert not v.reread_matches({**scrape, "file": "other.json"}, tmp_path)
    clocks = {clock["source"]: clock for clock in v.source_clocks({**documents, "sourceRereads": {"rereads": [synthetic]}})}
    assert clocks["Cognition: FrontierCode leaderboard"]["reRead"]["lastModified"] == capture["lastModified"]


def test_bug_hunt_dates_follow_o69():
    """O69, I60 L3: a Bug Hunt record dated on or after the cutoff's day stops the build; the newest date is returned."""

    records = [{"modelId": "a", "reportedOn": "2026-10-20"}, {"modelId": "b"}]
    assert v.check_bug_hunt_dates(records, date(2026, 10, 25)) == "2026-10-20"
    assert v.check_bug_hunt_dates([{"modelId": "b"}], date(2026, 10, 25)) is None
    with pytest.raises(ValueError, match="not before the release cutoff's day"):
        v.check_bug_hunt_dates(records, date(2026, 10, 20))


def test_evidence_bundle_stamps_derived_files_with_their_sources_instants():
    """I60 L6: tb4 carries its scrape's instant, Bug Hunt its latest record capture, the leaf evidence its latest search."""

    assert v.SOURCE_INSTANTS["tb4"]({"source": {"capturedAt": "s"}, "observedAt": "b"}, {}) == "s"
    assert v.SOURCE_INSTANTS["bugHunt"]({"models": [{"observedAt": "2026-10-18"}, {"observedAt": "2026-10-25"}, {}]}, {}) == "2026-10-25"
    assert v.SOURCE_INSTANTS["leafEvidence"]({"searches": [{"searchedOn": "2026-10-21", "openWeb": {"searchedOn": "2026-10-23"}}]}, {}) == "2026-10-23"
    assert v.SOURCE_INSTANTS["bugHunt"]({}, {}) is None and v.SOURCE_INSTANTS["leafEvidence"]({}, {}) is None
    # I61 L2: editorial and derived files take their review, search, re-read or source instant.
    documents = {"frontierCapture": {"captured_at": "c"}, "leafEvidence": {"cognitionCapture": {"capturedOn": "d"}}}
    assert v.SOURCE_INSTANTS["roster"]([], documents) == "c" and v.SOURCE_INSTANTS["cognitionFrontierCode"]({}, documents) == "d"
    assert v.SOURCE_INSTANTS["sourceRereads"]({"rereads": [{"reReadAt": "a"}, {"reReadAt": "b"}]}, {}) == "b"
    assert v.SOURCE_INSTANTS["sourceRereads"]({"recordedOn": "r", "rereads": []}, {}) == "r"
    assert v.SOURCE_INSTANTS["planRoutes"]({"asOf": "x", "evidencePolicy": {"searchLog": [{"searchedOn": "2026-10-21"}]}}, {}) == "2026-10-21"
    assert v.SOURCE_INSTANTS["planRoutes"]({"asOf": "x"}, {}) == "x"
    assert all(item["capturedAt"] for item in v.evidence_bundle(v.DATA)["artifacts"])


def test_an_evidence_artifact_without_an_instant_stops_the_bundle(tmp_path, monkeypatch):
    data = write_world(tmp_path)
    (data / "aa_frontier_capture.json").write_text(json.dumps({"points": []}))
    with pytest.raises(ValueError, match="no capture instant for data/aa_frontier_capture.json"):
        v.evidence_bundle(data)


def test_the_o71_search_records_three_stages_over_every_provider():
    """O71, O75, I61 L3."""

    stages = [{"stage": name, "record": "r", "outcome": "o"} for name in v.O71_STAGES]
    providers = v.cohort_providers([{"developer": "Anthropic"}, {"developer": "Moonshot AI"}, {"developer": None}])
    assert providers == {"Anthropic", "Kimi"}
    good = {"searchedOn": "2026-10-25", "providers": sorted(providers), "stages": stages}
    v.check_o71_search({"searchLog": [{"searchedOn": "2026-10-21"}, good]}, providers)
    v.check_o71_search({"searchLog": [{"searchedOn": "2026-10-21"}]})  # before O71
    v.check_o71_search({})
    v.check_o71_search({"searchLog": [{"searchedOn": None}]})
    with pytest.raises(ValueError, match="does not record the O71 stages"):
        v.check_o71_search({"searchLog": [{**good, "stages": stages[:2]}]})
    with pytest.raises(ValueError, match="does not record the O71 stages"):
        v.check_o71_search({"searchLog": [{**good, "stages": [*stages[:2], {"stage": v.O71_STAGES[2], "record": "r"}]}]})
    with pytest.raises(ValueError, match="omits Kimi"):
        v.check_o71_search({"searchLog": [{**good, "providers": ["Anthropic"]}]}, providers)
    # A single-provider entry neither sets the cutoff nor needs stages.
    v.check_o71_search({"searchLog": [good, {"searchedOn": "2026-10-26", "singleProvider": True}]})


def test_o71_coverage_is_keyed_by_model_and_plan_not_provider():
    """O71, O75 (reviewer 74 M1): a provider-level search does not cover a model it never named."""

    stages = [{"stage": name, "record": "r", "outcome": "o"} for name in v.O71_STAGES]
    plans = {"ChatGPT Plus": 20, "ChatGPT Pro 200": 200, "ChatGPT Pro 200 (grandfathered 20x)": 200, "Google AI Pro": 19.99, "Kimi Plus": 19}
    assert (v.plan_seller("ChatGPT Plus"), v.plan_seller("Google AI Pro"), v.plan_seller("Other Plan")) == ("OpenAI", "Google", None)
    configurations = [{"family": "GPT-6.1 Sol", "developer": "OpenAI"}, {"name": "GPT-6.1 Terra (max)", "family": "GPT-6.1 Terra", "developer": "OpenAI"},
                      {"name": "Gemini 4 Carbon", "developer": "Google DeepMind"}, {"name": "No developer"}, {"name": "Seller-less", "developer": "DeepSeek"}]
    earlier = {"searchedOn": "2026-10-25", "providers": ["OpenAI", "Google"], "models": ["GPT-6.1 Sol"], "stages": stages}
    coverage = v.o71_coverage({"searchLog": [{"searchedOn": "2026-10-21", "models": ["GPT-6.1 Terra"]}, earlier]}, configurations, plans)
    assert coverage == {"cells": 5, "uncovered": [("GPT-6.1 Terra", "ChatGPT Plus"), ("GPT-6.1 Terra", "ChatGPT Pro 200"), ("Gemini 4 Carbon", "Google AI Pro")]}
    with pytest.raises(ValueError, match="names these cohort model and plan cells .*: GPT-6.1 Terra on ChatGPT Plus; GPT-6.1 Terra on ChatGPT Pro 200; Gemini 4 Carbon on Google AI Pro"):
        v.check_o71_coverage({"searchLog": [earlier]}, configurations, plans)
    # A supplementary entry may restrict itself to some plans; one missing a stage covers nothing.
    partial = {"searchedOn": "2026-10-31", "singleProvider": True, "providers": ["OpenAI", "Google"], "models": ["GPT-6.1 Terra", "Gemini 4 Carbon"],
               "plans": ["ChatGPT Plus", "Google AI Pro"], "stages": stages}
    assert v.o71_coverage({"searchLog": [earlier, partial]}, configurations, plans)["uncovered"] == [("GPT-6.1 Terra", "ChatGPT Pro 200")]
    # O161: each cell's latest staged search date; a plan outside the entry's providers is not dated by it.
    dates = v.cell_search_dates({"searchLog": [earlier, partial]}, plans)
    assert dates[("GPT-6.1 Sol", "ChatGPT Plus")] == "2026-10-25" and dates[("GPT-6.1 Terra", "ChatGPT Plus")] == "2026-10-31"
    assert ("GPT-6.1 Terra", "ChatGPT Pro 200") not in dates and ("GPT-6.1 Sol", "Kimi Plus") not in dates
    assert len(v.o71_coverage({"searchLog": [earlier, {**partial, "plans": None, "stages": stages[:2]}]}, configurations, plans)["uncovered"]) == 3
    assert v.check_o71_coverage({"searchLog": [earlier, {**partial, "plans": None}]}, configurations, plans) == {"cells": 5, "uncovered": []}
    # E4a (Advisor finding): Muse Code plans are Meta's, so Meta cells are counted; Tencent has no listed plan yet.
    assert v.plan_seller("Muse Code Power") == "Meta" and v.plan_seller("Muse Code Everyday") == "Meta"
    assert v.plan_seller("Tencent Hy4 Flash") is None
    meta_configs = [{"family": "Muse Ember 1.1", "developer": "Meta"}]
    meta_plans = {"Muse Code Everyday": 5, "Muse Code High": 15, "Muse Code Power": 50, "Muse Code Maximum": 200}
    assert v.o71_coverage({"searchLog": []}, meta_configs, meta_plans)["cells"] == 4


def test_o222_requires_four_stages_and_a_search_of_every_fallback_cell():
    """O222 (2026-12-02): a search from O222_FROM on records HyperResearch as its fourth stage; a targeted search neither sets
    the cutoff nor counts as all-provider; every cohort model with no route record is searched on its seller's plans."""

    three = [{"stage": name, "record": "r", "outcome": "o"} for name in v.O71_STAGES]
    four = [*three, {"stage": "HyperResearch", "record": "r", "outcome": "o"}]
    assert v.required_stages("2026-12-01") == v.O71_STAGES and v.required_stages("2026-12-02") == v.O222_STAGES
    assert v.staged({"searchedOn": "2026-11-26", "stages": three}) and not v.staged({"searchedOn": "2026-12-02", "stages": three})
    assert v.staged({"searchedOn": "2026-12-02", "stages": four}) and not v.staged({"searchedOn": "2026-11-26", "stages": four})
    assert v.all_provider({}) and not v.all_provider({"targetedCells": True}) and not v.all_provider({"singleProvider": True})
    v.check_o71_search({"searchLog": [{"searchedOn": "2026-12-02", "providers": ["OpenAI"], "stages": four}]}, {"OpenAI"})
    with pytest.raises(ValueError, match="does not record the O71 stages"):
        v.check_o71_search({"searchLog": [{"searchedOn": "2026-12-02", "providers": ["OpenAI"], "stages": three}]}, {"OpenAI"})
    plans = {"Google AI Pro": 19.99, "Google AI Ultra 5x": 99.99, "ChatGPT Plus": 20, "ChatGPT Pro 200 (grandfathered 20x)": 200}
    configurations = [{"id": "gemini-4-neon-high", "family": "Gemini 4 Neon", "developer": "Google DeepMind"},
                      {"id": "gemini-4-neon", "family": "Gemini 4 Neon", "developer": "Google DeepMind"},
                      {"id": "gpt-6.2-sol-low", "family": "GPT-6.2 Sol", "developer": "OpenAI"}, {"id": "x", "name": "No developer"}]
    routes = [{"modelIds": ["gpt-6.2-sol"]}, {}]
    assert v.check_o222_unrouted({"searchLog": [{"searchedOn": "2026-11-26", "stages": three}]}, configurations, routes, plans) == []
    targeted = {"searchedOn": "2026-12-02", "targetedCells": True, "providers": ["Google"], "models": ["Gemini 4 Neon"], "stages": four}
    assert v.check_o222_unrouted({"searchLog": [targeted]}, configurations, routes, plans) == [("Gemini 4 Neon", "Google AI Pro"), ("Gemini 4 Neon", "Google AI Ultra 5x")]
    with pytest.raises(ValueError, match="no four-stage search .*Gemini 4 Neon on Google AI Ultra 5x"):
        v.check_o222_unrouted({"searchLog": [{**targeted, "plans": ["Google AI Pro"]}]}, configurations, routes, plans)
    with pytest.raises(ValueError, match="no four-stage search"):
        v.check_o222_unrouted({"searchLog": [{**targeted, "stages": three}]}, configurations, routes, plans)


def test_plan_evidence_names_a_same_model_measurement():
    """I75 L3: an anchor setter on an O88 route is named a same-model measurement from another effort."""

    from valuerank import plan_routes
    row = {"plan": {"notRanked": None, "grade": "controlled", "flags": [plan_routes.CROSS_EFFORT_FLAG]}}
    assert v._plan_evidence(row) == "same-model measurement from another effort"
    assert v._plan_evidence({"plan": {"notRanked": None, "grade": "controlled", "flags": []}}) == "controlled measurement"
    assert v._plan_evidence({"plan": {"notRanked": plan_routes.NOT_RANKED_NO_ROUTE}}) == "not ranked (no eligible Plan route)"


def caveat(row: dict, note: str, factor: float | None, kind: str = "pricing omission") -> dict:
    """O100: a row's AA footnote as the register classifies it."""

    row.update(aaNote=note, aaNoteClass={"text": note, "kind": kind, "factor": factor, "reason": "test"})
    return row


def test_a_row_whose_aa_cost_omits_a_pricing_term_competes_over_a_range_without_labels():
    """O94: a registered pricing omission with factor 5 widens the row's box to [C, 5C]; the row is a blocker, never an
    anchor reference, never a label candidate; O98: without a factor it competes over [C, infinity)."""

    result, frozen = scored()
    row = caveat(next(item for item in result["rows"] if item["id"] == "a"), "Model A has 5x higher pricing on longer-context inputs which are not currently reflected.", 5.0)
    assert v.caveat_factor(row) == 5.0 and v.withheld_label(row) == v.WITHHELD_CAVEAT
    box = next(item for item in v.api_boxes(result) if item.row == "a")
    assert box.provisional and box.c_high == pytest.approx(row["cost"]["highUsd"] * 5) and box.c_low == pytest.approx(row["cost"]["lowUsd"])
    api = v.interval_outputs(result, frozen, "api")
    assert "a" in api["blockers"] and api["frontier"]["a"] == {"status": v.WITHHELD_CAVEAT}
    published = {item["id"]: item for item in v.score(result, frozen)["rows"]}
    assert published["a"]["aaCostCaveat"].startswith("Model A has 5x") and published["a"]["valuation"]["tariffCorrectedValuation"].startswith("unidentified")
    # I80 M1: the row leaves the anchor population at the next freeze only; the current population keeps it.
    eligibility = next(item for item in v.anchor_eligibility(result, result["admitted"]) if item["row"] == "a")
    assert eligibility["eligible"] and eligibility["leavesAtNextFreeze"] == "AA cost omits a pricing term (O94)"
    assert "a" in v.anchor_population(result, result["admitted"]) and "a" not in v.anchor_population(result, result["admitted"], freezing=True)
    caveat(row, "Model A's cost omits a pricing term.", None)
    # O98: without a factor the row competes over [C, infinity); the outputs stay evaluated and the row is a blocker.
    unbounded = next(item for item in v.api_boxes(result) if item.row == "a")
    assert v.caveat_factor(row) is None and unbounded.c_high == math.inf and unbounded.c_low == pytest.approx(row["cost"]["lowUsd"])
    evaluated = v.interval_outputs(result, frozen, "api")
    assert evaluated["status"] != v.intervals.UNRESOLVED and "a" in evaluated["blockers"]
    components = sorted(row["components"])[:1]
    subset = v.interval_outputs(result, frozen, "api", components)
    assert subset["status"] != v.intervals.UNRESOLVED and "a" in subset["blockers"]
    assert next(item for item in v.api_boxes(result, components) if item.row == "a").c_high == math.inf
    caveat(row, "Model A declined some tasks; cost is for completed tasks only.", None, kind="not a pricing omission")
    assert v.aa_cost_caveat(row) is None and v.caveat_factor(row) is None


def test_the_aa_footnote_register_is_closed_world():
    """O100: a footnote is classified by its exact registered text; the build stops on an unregistered or changed note and
    on a malformed entry; the scenario hash covers the label blockers, boxes and bars (I83 L1)."""

    register = {"notes": [{"text": "Five times.", "kind": "pricing omission", "factor": 5.0}, {"text": "Declined.", "kind": "not a pricing omission", "factor": None}]}
    assert v.classify_footnote(None, register) is None and v.classify_footnote("Five times.", register)["factor"] == 5.0
    with pytest.raises(ValueError, match="unregistered AA footnote"):
        v.classify_footnote("Five times!", register)
    for bad in ({"text": "x", "kind": "maybe", "factor": None}, {"text": "x", "kind": "pricing omission", "factor": 0.5}):
        with pytest.raises(ValueError, match="needs a kind"):
            v.classify_footnote("x", {"notes": [bad]})
    result, frozen = scored()
    before = v.scenario_hash(result, frozen, n=10, seed=1)
    caveat(next(item for item in result["rows"] if item["id"] == "b"), "B note.", None)
    assert v.scenario_hash(result, frozen, n=10, seed=1) != before


def test_the_chart_capture_footnotes_are_registered_and_match_the_inventory():
    """I84 M1: every chart-capture footnote must be registered, and a row's inventory note must equal its point's note."""

    register = {"notes": [{"text": "Five times.", "kind": "pricing omission", "factor": 5.0}]}
    v.check_captured_footnotes({"points": [{"footnote": "Five times."}, {"footnote": None}]}, register)
    v.check_captured_footnotes(None, register)
    with pytest.raises(ValueError, match="unregistered AA footnote"):
        v.check_captured_footnotes({"near_frontier": [{"footnote": "New note."}]}, register)
    row = {"id": "a", "name": "A", "family": "A", "effort": "max", "aaNote": "Five times."}
    points = [{"family": "A", "effort": "max", "footnote": "Five times."}, {"family": "A", "effort": "low", "footnote": None}]
    assert v.chart_footnote(row, points) == "Five times." and v.chart_footnote({**row, "aaNote": None, "effort": "high"}, points) is None
    with pytest.raises(ValueError, match="differs between the reconciliation inventory and the chart capture"):
        v.chart_footnote({**row, "aaNote": None}, points)
    with pytest.raises(ValueError, match="differs"):
        v.chart_footnote(row, points + [{"family": "A", "effort": "max", "footnote": "Other."}])


def test_capture_twins_and_post_o103_surface_notes():
    """I85 L3: a frontier-list entry must equal its point; I85 L2, O103: a capture after 2026-10-28 records registered notes."""

    point = {"url": "u", "circle_id": "c", "order": 3, "total_cost_usd": 1.0, "footnote": None}
    v.check_capture_twins({"points": [point], "frontier": [{**point, "order": 1}]})
    v.check_capture_twins(None)
    for entry in ({**point, "footnote": "x"}, {**point, "circle_id": "d"}):
        with pytest.raises(ValueError, match="frontier list entry differs"):
            v.check_capture_twins({"points": [point], "near_frontier": [entry]})
    register = {"notes": [{"text": "Noted.", "kind": "not a pricing omission", "factor": None}]}
    old = {"snapshot": {"capturedAt": "2026-10-25T00:00:00Z", "pages": [{"model": {}}]}}
    v.check_surface_notes(old, register)
    v.check_surface_notes({"codingAgents": {"capturedAt": "2026-11-01T00:00:00Z", "notes": [], "configurations": [{"notes": ["Noted."]}, {"notes": []}]}}, register)
    # I86 L1: chart-level notes are gated too; I86 L4: the gate is keyed to an instant, so a later capture the same day counts.
    with pytest.raises(ValueError, match="records no notes"):
        v.check_surface_notes({"costCharts": {"capturedAt": "2026-11-01T00:00:00Z", "evaluations": [{"rows": [{"notes": []}]}]}}, register)
    with pytest.raises(ValueError, match="records no notes"):
        v.check_surface_notes({"codingAgents": {"capturedAt": "2026-10-25T10:00:00Z", "notes": [], "configurations": [{}]}}, register)
    with pytest.raises(ValueError, match="unregistered AA footnote"):
        v.check_surface_notes({"snapshot": {"capturedAt": "2026-11-01T00:00:00Z", "pages": [{"model": {"notes": ["New."]}}]}}, register)



def test_a_pricing_omission_on_any_ai_surface_makes_an_o94_row():
    """O106: notes from the chart, the model page, the Coding Agent Index and the basket cost charts are combined; a pricing
    omission anywhere makes the row an O94 row with the largest factor, none when any states none. O108, O109: only basket
    components admitted to the ranking's workload count. I87 L3, I88 L1: a chart-level pricing note applies only to the known
    configurations it lists; I87 L4, I88 L3: a basket label must name a chart row, and a chart row named as the
    configuration needs a label."""

    register = {"notes": [{"text": "Chart.", "kind": "not a pricing omission", "factor": None}, {"text": "Twice.", "kind": "pricing omission", "factor": 2.0},
                          {"text": "Thrice.", "kind": "pricing omission", "factor": 3.0}, {"text": "Open.", "kind": "pricing omission", "factor": None},
                          {"text": "Shared.", "kind": "pricing omission", "factor": 4.0, "appliesTo": ["a"]}]}
    assert v.combined_note_class([None], [], register) is None and v.combined_note_class(["Chart.", "Chart."], ["Chart."], register)["kind"] == "not a pricing omission"
    combined = v.combined_note_class(["Chart.", "Twice.", "Thrice."], [], register)
    assert combined == {"kind": "pricing omission", "text": "Twice. Thrice.", "factor": 3.0}
    assert v.combined_note_class(["Twice.", "Open."], [], register)["factor"] is None
    assert v.combined_note_class([], ["Shared."], register, "a")["factor"] == 4.0 and v.combined_note_class([], ["Shared."], register, "b") is None
    with pytest.raises(ValueError, match="must list the configurations"):
        v.combined_note_class([], ["Twice."], register, "a")
    v.check_register_subjects(register, {"a"})
    with pytest.raises(ValueError, match="applies to unknown configurations"):
        v.check_register_subjects(register, {"b"})
    assert v.page_notes(None) == [] and v.page_notes({"notes": ["Twice."]}) == ["Twice."]
    charts = {"evaluations": [{"slug": "itbench-aa", "notes": ["Shared."], "rows": [{"model": "A (max)", "notes": ["Twice."]}]},
                              {"slug": "outside-chart", "notes": ["Open."], "rows": [{"model": "A (max)", "notes": ["Open."]}]}]}
    labels = {"itbench-aa": "A (max)", "outside-chart": "A (max)"}
    assert v.chart_notes(charts, labels, "itbench-aa") == ["Twice."] and v.chart_level_notes(charts, labels, "itbench-aa") == ["Shared."]
    assert v.chart_level_notes(charts, {}, "itbench-aa") == [] and v.chart_notes(None, {}, "itbench-aa") == []
    with pytest.raises(ValueError, match="names no row on the captured chart"):
        v.chart_notes(charts, {"itbench-aa": "Renamed (max)"}, "itbench-aa")
    with pytest.raises(ValueError, match="gives it no label"):
        v.chart_notes(charts, {"itbench-aa": None}, "itbench-aa", {"id": "a", "name": "A", "effort": "max"})
    # I89 L2: the configuration's AA point name (from the chart capture) is matched too.
    points = [{"family": "Fam", "effort": "max", "model_name": "A (max)"}]
    with pytest.raises(ValueError, match="gives it no label"):
        v.chart_notes(charts, {}, "itbench-aa", {"id": "z", "name": "Zed", "family": "Fam", "effort": "max"}, points)
    assert v.chart_notes(charts, {}, "itbench-aa", {"id": "z", "name": "Zed", "family": "Fam", "effort": "low"}, points) == []
    configuration = {"id": "a", "name": "A", "effort": "max", "aaNote": "Chart."}
    documents = {"costCharts": charts, "codingAgents": {"notes": ["Shared."]}}
    sources = v.note_sources(configuration, {"notes": ["Thrice."]}, {"notes": ["Open."]}, documents, labels)
    row = {"id": "a", "aaNoteSources": sources}
    assert v.admitted_note_class(row, [], register)["factor"] == 3.0  # pending components change nothing (O109)
    assert v.admitted_note_class(row, ["itbench-aa"], register)["factor"] == 4.0
    assert v.admitted_note_class(row, ["itbench-aa", "coding-agent-index"], register)["factor"] is None
    assert v.note_sources(configuration, None, None, {}, {})["shared"]["coding-agent-index"] == []
    assert v.admitted_note_class({"id": "a", "aaNote": "Twice."}, [], register)["factor"] == 2.0
    # I89 L3: notes that count for nothing are disclosed with their surface.
    documents["costCharts"] = charts
    sources = v.note_sources(configuration, None, {"notes": ["Open."]}, documents, labels)
    disclosed = v.uncounted_notes({"aaNoteSources": sources}, ["coding-agent-index"], register)
    surfaces = {(item["surface"], item["note"]): item for item in disclosed}
    assert surfaces[("itbench-aa", "Twice.")]["factor"] == 2.0 and surfaces[("outside-chart", "Open.")]["reason"] == "chart outside the cost basket (O108)"
    assert ("coding-agent-index", "Open.") not in surfaces and v.uncounted_notes({}, []) == []
    # I90 L6: a chart-level note attaches only where the chart holds the row's label.
    assert v.chart_level_notes(charts, {"itbench-aa": "Nobody (max)"}, "itbench-aa") == []
    result, frozen = scored()
    row = next(item for item in result["rows"] if item["id"] == "a")
    row["aaNoteClass"] = combined
    assert v.aa_cost_caveat(row) == "Twice. Thrice." and v.caveat_factor(row) == 3.0


def test_regime_bounds_shared_labels_and_change_date_lint():
    """I90 L1: launch dates match AA's release dates and schedule starts are recorded changes; I90 L5: no two configurations
    share a basket label; I90 L4: a literal change date in the draft body is refused."""

    pages = {"a": {"releaseDate": "2026-09-22"}}
    records = [{"provider": "P", "date": "2026-09-29", "type": "limit"}]
    v.check_regime_bounds([{"id": "r", "modelIds": ["a"], "modelLaunchedOn": "2026-09-22", "provider": "P", "scheduleFrom": "2026-09-29"},
                           {"id": "s", "modelIds": ["z"], "modelLaunchedOn": "2026-01-01"}], pages, records)
    with pytest.raises(ValueError, match="is not AA's release date"):
        v.check_regime_bounds([{"id": "r", "modelIds": ["a"], "modelLaunchedOn": "2026-09-21"}], pages, records)
    with pytest.raises(ValueError, match="is no recorded change"):
        v.check_regime_bounds([{"id": "r", "modelIds": ["a"], "provider": "P", "scheduleFrom": "2026-09-30"}], pages, records)
    v.check_shared_labels({"a": {"itbench-aa": "A (max)"}, "b": {"itbench-aa": "B (max)"}, "c": None})
    with pytest.raises(ValueError, match="share the label"):
        v.check_shared_labels({"a": {"itbench-aa": "A (max)"}, "b": {"itbench-aa": "A (max)"}})
    charts = {"evaluations": [{"slug": "itbench-aa", "rows": [{"model": "A (max)"}, {"model": "B (max)"}]}]}
    with pytest.raises(ValueError, match="names another row than its own"):
        v.chart_notes(charts, {"itbench-aa": "B (max)"}, "itbench-aa", {"id": "a", "name": "A", "effort": "max"})
    from valuerank import draft_figures
    assert draft_figures.change_date_problems("Revision history: flagged from 2026-10-17.\nbody {{fig:x}}") == []
    assert draft_figures.change_date_problems("the routes are possibly superseded from 2026-10-11.") != []


def test_agent_effects_are_identified_only_by_models_under_two_agents():
    """O123: log C(m, a) = alpha_m + h_a over models AA lists under two or more agents, centred per connected agent group."""

    assert v.agent_effects([]) == {} and v.agent_effects([{"model": "M", "agent": "A", "meanCostPerTaskUsd": 1.0}]) == {}
    rows = [
        {"model": "M", "agent": "A", "meanCostPerTaskUsd": math.exp(1.0)}, {"model": "M", "agent": "B", "meanCostPerTaskUsd": math.exp(2.0)},
        {"model": "P", "agent": "C", "meanCostPerTaskUsd": 1.0}, {"model": "P", "agent": "D", "meanCostPerTaskUsd": math.exp(1.0)},
        {"model": "Q", "agent": "E", "meanCostPerTaskUsd": 2.0}, {"model": "R", "agent": "F"},
    ]
    effects = v.agent_effects(rows)
    assert set(effects) == {"A", "B", "C", "D"}
    assert effects["B"] - effects["A"] == pytest.approx(1.0) and effects["A"] + effects["B"] == pytest.approx(0.0)
    assert effects["D"] - effects["C"] == pytest.approx(1.0) and effects["C"] + effects["D"] == pytest.approx(0.0)


def test_harness_cost_stress_removes_each_agents_effect_and_reranks(monkeypatch):
    """O123: the named S2 stress takes C x exp(-h_a) off each row's Coding Agent Index cost; unidentified agents stay put."""

    result, frozen = scored()
    assert v.harness_cost_stress(result, frozen) == {"id": "harness cost (O123)", "stratum": "S2", "status": "unevaluable", "reason": v.HARNESS_UNEVALUABLE}
    row = next(item for item in result["rows"] if basket.CODING_AGENT_INDEX in item["cost"]["components"])
    row["components"][basket.CODING_AGENT_INDEX]["detail"]["agent"] = "Hungry"
    monkeypatch.setattr(v, "agent_effects", lambda configurations: {"Hungry": math.log(2.0)})
    stress = v.harness_cost_stress(result, frozen)
    component = row["components"][basket.CODING_AGENT_INDEX]["costUsd"]
    assert stress["status"] == "evaluated" and stress["agentEffects"] == {"Hungry": math.log(2.0)}
    assert stress["rows"][row["id"]]["adjustedCostUsd"] == pytest.approx(row["cost"]["costUsd"] - component / 2)
    assert all(item["rank"] >= 1 for item in stress["rows"].values())
    assert v.coding_agent_execution({}) is None
    assert v.coding_agent_execution(row["components"]) == {"agent": "Hungry", "configuration": row["components"][basket.CODING_AGENT_INDEX]["configuration"],
                                                          "sameExecutionAsQuality": False, "reason": v.AGENT_EXECUTION}


def test_livebench_records_must_carry_the_release_weights():
    """O122: the coding-specific share reads LiveBench's release weights, so a record on other weights stops the build."""

    good = {"modelId": "m", "leaf": q.LIVEBENCH, "weights": dict(q.LIVEBENCH_CATEGORY_WEIGHTS), "categories": {name: 80.0 for name in q.LIVEBENCH_CATEGORY_WEIGHTS}}
    sources = {q.LIVEBENCH: {"publisher": "LiveBench"}}
    assert ("m", q.LIVEBENCH) in v.track_records({"sweTracks": {"sources": sources, "records": [good]}})
    with pytest.raises(ValueError, match="differ from the release"):
        v.track_records({"sweTracks": {"sources": sources, "records": [{**good, "weights": {"coding": 1.0}}]}})
    leaves = (q.Leaf("swe", "SWE", "swe", 45.0, "aa"), q.Leaf(q.LIVEBENCH, "LiveBench", "swe", 15.0, "independent"), q.Leaf("g", "G", "professional", 40.0, "aa"))
    assert q.coding_specific_share(leaves) == pytest.approx(45 + 15 * 3.5 / 9) and q.coding_specific_share(leaves[:1]) == 45.0


def test_offsetting_names_a_cost_allocation_outside_zero_to_one():
    """E272: the realised cost allocation (E189) below 0 or above 1 is named; inside it, or undefined, nothing is."""

    def influence(api, plan):
        return {basis: {"commonWorkload": {"varianceAllocation": {"cost": share}}} for basis, share in (("api", api), ("plan", plan))}

    assert v.offsetting(influence(0.3, 0.9)) == [] and v.offsetting({}) == []
    assert v.offsetting(influence(-0.5, 1.2)) == ["API: cost term offsetting (-50% of value variance)", "Plan: quality term offsetting (cost 120% of value variance)"]


def test_rows_sharing_an_uncertain_donor_multiple_leave_the_plan_intervals_unresolved(monkeypatch):
    """E273: two configurations on one set-identified donor multiple share a factor, so E89's separability fails."""

    def row(row_id, configuration, identification="set-identified", donor="d"):
        route = {"id": f"r-{row_id}", "valueMultiple": 10.0, "valueMultipleLower": 8.0, "valueMultipleUpper": 12.0}
        return ({"id": row_id, "configurationId": configuration,
                 "routeSelection": {"selected": {"route": route, "identification": identification, "donorRouteId": donor}}}, 1.0, 2.0)

    assert v.shared_uncertain_donors([row("a@p", "a"), row("b@p", "b")]) == ["d"]
    assert v.shared_uncertain_donors([row("a@p", "a"), row("a@q", "a")]) == []  # one configuration on two plans
    assert v.shared_uncertain_donors([row("a@p", "a", "point-identified"), row("b@p", "b", "point-identified")]) == []
    assert v.shared_uncertain_donors([row("a@p", "a", "unidentified"), row("b@p", "b", donor=None)]) == []
    result, frozen = scored()
    monkeypatch.setattr(v, "plan_candidates", lambda assembled: [row("a@p", "a"), row("b@p", "b")])
    plan = v.interval_outputs(result, frozen, "plan")
    assert plan["status"] == "unresolved" and plan["reason"].endswith(": d") and plan["universe"] == ["a@p", "b@p"]


def test_route_brackets_rescore_a_transfer_and_a_cross_effort_route_at_both_ends_of_the_price_ratio():
    """O144, O146: a Claude transfer is bracketed by list prices over the shared mix, a cross-effort route by the two
    configurations' own Index token mixes; values and ranks at both ends, the other rows held at their displayed values."""

    mix = {"uncachedInputPct": 10.0, "cacheReadPct": 80.0, "outputPct": 10.0}
    cheap = {"price1mInputTokens": 1.0, "cacheHitPrice": 0.1, "price1mOutputTokens": 5.0,
             "intelligenceIndexCost": {"nonCacheInput": 10.0, "cacheRead": 10.0, "output": 50.0}}
    dear = {"price1mInputTokens": 5.0, "cacheHitPrice": 0.5, "price1mOutputTokens": 25.0,
            "intelligenceIndexCost": {"nonCacheInput": 10.0, "cacheRead": 10.0, "output": 200.0}}
    assert v.price_per_token(cheap, mix) == pytest.approx((10 * 1.0 + 80 * 0.1 + 10 * 5.0) / 100)
    assert v.price_per_token(dear, mix) / v.price_per_token(cheap, mix) == pytest.approx(5.0)
    assert v.price_per_token(cheap) == pytest.approx(70.0 / (10.0 + 100.0 + 10.0))
    assert v.price_per_token({**cheap, "cacheHitPrice": None}, mix) is None
    assert v.price_per_token({**cheap, "intelligenceIndexCost": {"nonCacheInput": 1.0}}) is None
    assert v.price_per_token({**cheap, "intelligenceIndexCost": {"nonCacheInput": 0.0, "cacheRead": 0.0, "output": 0.0}}) is None
    transfer = {"id": "t", "provider": "Anthropic", "valueMultipleKind": "user_assumption", "donorRouteId": "d"}
    effort = {"id": "e", "provider": "OpenAI", "valueMultipleKind": "user_assumption", "donorRouteId": "d2", "sameModelAcrossEfforts": True}
    assert (v.route_bracket_kind(transfer), v.route_bracket_kind(effort), v.route_bracket_kind({"provider": "OpenAI", "valueMultipleKind": "user_assumption", "donorRouteId": "d"})) == ("claude-transfer", "cross-effort", None)
    routes = [transfer, effort, {"id": "d", "modelIds": ["donor"]}, {"id": "d2", "modelIds": ["donor"]}]
    frozen = {"workloads": {"W": {"anchors": {"plan": {"low": 1.0, "high": 1000.0}}}}}

    def plan_row(row_id, configuration, route, multiple):
        return {"id": row_id, "configurationId": configuration, "cost": {"workload": "W", "costUsd": 100.0}, "plan": {"multiple": multiple},
                "routeSelection": {"selected": {"route": route} if route else None}, "summary": SimpleNamespace(displayed=60.0)}

    rows = [plan_row("a@p", "target", transfer, 10.0), plan_row("b@p", "target", effort, 10.0), plan_row("c@p", "target", None, None),
            plan_row("x@p", "nopage", transfer, 10.0)]
    per_plan = {"a@p": {"plan": {"value": 70.0}}, "b@p": {"plan": {"value": 70.0}}, "c@p": {"plan": {"value": 75.0}}, "x@p": {"plan": {"value": 1.0}}}
    out = v.route_brackets(rows, per_plan, frozen, routes, {"target": dear, "donor": cheap}, mix)
    first, second, missing = out
    assert first["rule"] == "O144" and first["priceRatio"] == pytest.approx(5.0) and first["multipleRange"] == pytest.approx([10.0, 50.0])
    assert first["valueRange"][0] < first["valueRange"][1] and first["rankRange"][0] <= first["rankRange"][1]
    assert second["rule"] == "O146" and second["priceRatio"] == pytest.approx(v.price_per_token(dear) / v.price_per_token(cheap))
    assert missing["status"].startswith("not computable")
    # Reviewer 78: the per-category bracket (cache writes included) sits beside the shared-mix one for a Claude transfer only.
    assert first["categoryMultipleRange"] is None and "categoryMultipleRange" not in second
    assert v.category_bracket({**dear, "cacheWritePrice": 6.25}, {**cheap, "cacheWritePrice": 1.25}, 10.0) == pytest.approx([10.0, 50.0])
    assert v.category_bracket({**dear, "cacheWritePrice": 25.0}, {**cheap, "cacheWritePrice": 1.25}, 10.0) == pytest.approx([10.0, 200.0])


def test_workload_cross_check_skips_a_row_without_a_per_task_cost():
    """E41, reviewer 77: a row priced by AA's own Terminal-Bench run but without a per-task cost is not in the panel."""

    observation = q.Observation(z=50.0)
    row = {"id": "a", "cost": {"workload": "W", "costUsd": 10.0}, "components": {"terminalbench-4-1": {"detail": {}}},
           "evidence": {"observations": {"terminalBench": observation}, "provenance": {"terminalBench": {"source": "AA Terminal-Bench 4.1 run"}}}}
    result = v.workload_cross_check([row, {**row, "id": "b", "cost": {"workload": "other", "costUsd": 1.0}}], "W")
    assert result["n"] == 0 and result["status"] == "undefined (panel too small)" and result["benchmark"] == "Terminal-Bench 4.1"


def test_fallback_repricing_moves_only_flagged_priced_rows():
    """O158: the fallback-attempt share of the Coding Agent Index cost re-priced to the row's own list price (scores unchanged)."""

    from types import SimpleNamespace

    def row(row_id, fallback, models, own=(4.0, 20.0), cai=1000.0):
        return {"id": row_id, "cost": {"costUsd": 2000.0}, "summary": SimpleNamespace(displayed=50.0),
                "components": {"coding-agent-index": {"costUsd": cai}},
                "agentSafety": {"attempts": 100, "fallback": fallback, "fallbackModels": models},
                "page": {"price1mInputTokens": own[0], "price1mOutputTokens": own[1]}}

    rows = [row("a", 10, ["F"]), row("b", 0, []), row("c", 5, ["G"]), row("d", 5, ["F"], own=(None, 20.0)), row("e", 5, ["F"], cai=None)]
    per_row = {item["id"]: {"api": {"value": 40.0 + index}} for index, item in enumerate(rows)}
    anchors = {"low": 100.0, "high": 10_000.0, "basis": "api"}
    result = v.fallback_repricing(rows, per_row, anchors, {"models": {"F": {"input": 5.0, "output": 25.0}}})
    a = result["rows"]["a"]
    assert a["status"] == "evaluated" and a["fallbackShare"] == pytest.approx(0.1) and a["priceRatio"] == pytest.approx([0.8, 0.8])
    assert a["costUsd"]["low"] == pytest.approx(2000.0 - 1000.0 * 0.1 * 0.2)
    assert a["value"]["low"] == pytest.approx(v.anchor_math.value_score(v.anchor_math.cost_score(a["costUsd"]["low"], anchors), 50.0, v.BETA))
    assert result["rows"]["c"]["status"] == "unpriced: G" and result["rows"]["d"]["status"].startswith("unpriced: the row's own")
    assert "b" not in result["rows"] and "e" not in result["rows"] and set(result["rankChanges"]) == {"low", "high"}
    assert v.fallback_repricing(rows[:1], per_row, None, {"models": {"F": {"input": 5.0, "output": 25.0}}})["rows"]["a"]["value"]["low"] is None


def test_bug_hunt_harness_sensitivity_moves_values_and_flags_labels():
    """E291, O162: a multi-harness row's leaf at its lowest and highest harness result; a bar's displayed cheapest that
    changes between the ends is flagged."""

    from types import SimpleNamespace

    def row(row_id, quality, cost, harnesses=None):
        observations = {key: SimpleNamespace(z=quality) for key in ("bugHunt", "frontierCode")}
        return {"id": row_id, "summary": SimpleNamespace(displayed=quality), "cost": {"costUsd": cost},
                "evidence": {"observations": observations}, "bugHuntCrossHarness": harnesses}

    harnesses = [{"harness": "x", "fixedOf105": 21.0}, {"harness": "y", "fixedOf105": 84.0}]
    rows = [row("a", 50.0, 10.0, harnesses), row("b", 55.0, 20.0), row("c", 40.0, None)]
    per_row = {item["id"]: {basis: {"value": 50.0, "costScore": 50.0} for basis in v.BASES} for item in rows}
    per_row["c"] = {basis: {"value": None, "costScore": None} for basis in v.BASES}
    bars = [{"id": "edge", "level": 52.0}, {"id": "high", "level": 99.0}]
    result = v.bug_hunt_harness_sensitivity(rows, per_row, bars)
    assert result["rows"]["a"]["low"] == 21.0 and result["rows"]["a"]["high"] == 84.0
    assert result["bases"]["api"]["largestValueMove"] > 0
    edge, high = result["labelFlags"]
    assert edge == {"bar": "edge", "displayed": "b", "low": "b", "high": "a", "flagged": True}
    assert high == {"bar": "high", "displayed": None, "low": None, "high": None, "flagged": False}
    # O163: a harness result with the scoreboard's unplanted count spans the leaf's value, planted plus unplanted.
    counted = [{"harness": "x", "fixedOf105": 21.0, "extras": 9.0, "totalFound": 30.0}, {"harness": "y", "fixedOf105": 84.0, "extras": 31.0, "totalFound": 115.0}]
    summed = v.bug_hunt_harness_sensitivity([row("a", 50.0, 10.0, counted), *rows[1:]], per_row, bars)
    assert summed["rows"]["a"] == {"low": 30.0, "high": 115.0, "harnesses": {"x": 30.0, "y": 115.0}}
    assert summed["bases"]["api"]["largestValueMove"] > result["bases"]["api"]["largestValueMove"]
    quiet = v.bug_hunt_harness_sensitivity(rows[1:], per_row)
    assert quiet["rows"] == {} and quiet["bases"]["api"]["largestValueMove"] is None and quiet["labelFlags"] == []


def test_clipped_tolerance_is_directional_and_finite():
    """E305: a clipped row's multiple can move its value in one direction only, by a finite factor."""

    exchange = {"anchorLow": 10.0, "anchorHigh": 1000.0}
    high = v.clipped_tolerance({"costUsd": 2000.0, "costScore": 0.0}, exchange, 2.0, 4.0)
    assert high["direction"] == "multiple larger" and high["factor"] == pytest.approx(2.0 * 2.0 ** 0.5) and high["otherDirection"] == "cannot move the value"
    low = v.clipped_tolerance({"costUsd": 5.0, "costScore": 100.0}, exchange, 2.0, 4.0)
    assert low["direction"] == "multiple smaller" and low["factor"] == pytest.approx(2.0 * 2.0 ** 0.5)
    assert v.clipped_tolerance({"costUsd": 5.0, "costScore": 100.0}, exchange, 40.0, 4.0)["status"].startswith("unreachable")
    assert v.clipped_tolerance({"costUsd": 5.0, "costScore": 100.0}, exchange, None, 4.0) == {"status": "unavailable"}
    assert v.clipped_tolerance({"costUsd": 5.0, "costScore": 100.0}, {}, 2.0, 4.0) == {"status": "unavailable"}


def test_o166_ranking_coverage_flags_a_drop_against_the_previous_release():
    first = v.ranking_coverage(9, 28, None)
    assert first == {"ranked": 9, "cohort": 37, "share": 9 / 37, "previousShare": None, "flag": None, "status": v.NO_PREVIOUS_COVERAGE}
    dropped = v.ranking_coverage(8, 29, {"share": 9 / 37})
    assert dropped["flag"] == v.COVERAGE_DROP_FLAG and dropped["status"] == "dropped"
    held = v.ranking_coverage(10, 27, {"share": 9 / 37})
    assert held["flag"] is None and held["status"] == "held or rose"
    assert v.ranking_coverage(0, 0, {"share": 0.5})["share"] is None


def test_a_qualifying_blocker_makes_a_comparison_substantive():
    """E315 (reviewer 83): one label-eligible qualifier and one blocker that can qualify is a comparison, not a vacuous one."""

    result = assembled()
    frozen = v.freeze(result, frozen_at="2026-10-19")
    blocked = next(row for row in result["rows"] if row["id"] == "b")
    blocked["valuationGate"] = {**blocked["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    bar = v.interval_outputs(result, frozen, "api")["bars"][0]
    assert bar["possibleQualifierN"] == 1 and bar["possibleBlockerQualifierN"] == 1
    assert bar["comparison"] == "compares 1 configurations that can qualify and 1 blocker(s) that can qualify but earn no label (E315)"


def test_o167_two_research_clocks():
    """O167: the three-stage search is at most a month old; a later freshness check meets E218's clock, and a change it finds
    needs a three-stage search for its provider after it."""

    stages = [{"stage": name, "record": "r", "outcome": "o"} for name in v.O71_STAGES]
    monthly = {"searchedOn": "2026-10-25", "providers": ["Anthropic", "OpenAI"], "stages": stages}
    check = {"searchedOn": "2026-11-20", "freshnessCheck": True, "providers": ["Anthropic", "OpenAI"], "stages": [{"stage": "plain web search"}]}
    day = date(2026, 11, 25)
    assert v.check_freshness({"searchLog": [monthly, check]}, day) == {"threeStage": "2026-10-25", "freshnessCheck": "2026-11-20"}
    # The freshness check never sets the three-stage stage record, so check_o71_search still reads the monthly search.
    v.check_o71_search({"searchLog": [monthly, check]}, {"Anthropic", "OpenAI"})
    assert v.check_freshness({"searchLog": [monthly]}, date(2026, 11, 1)) == {"threeStage": "2026-10-25", "freshnessCheck": None}
    assert v.check_freshness({"searchLog": [{"searchedOn": "2026-10-21", "stages": stages}]}, day) is None  # before O71
    assert v.check_freshness({}, day) is None
    with pytest.raises(ValueError, match="more than 31 days"):
        v.check_freshness({"searchLog": [monthly]}, date(2026, 11, 26))
    changed = {**check, "changesFound": [{"provider": "OpenAI", "kind": "limit"}]}
    with pytest.raises(ValueError, match="found a OpenAI change with no three-stage search after it"):
        v.check_freshness({"searchLog": [monthly, changed]}, day)
    rerun = {"searchedOn": "2026-11-21", "singleProvider": True, "providers": ["OpenAI"], "stages": ["plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research"]}
    assert v.check_freshness({"searchLog": [monthly, changed, rerun]}, day)["freshnessCheck"] == "2026-11-20"


def test_recalibrated_removal_anchors_read_the_eligible_population(monkeypatch):
    """E317 (reviewer 84): the rebuilt anchors read the E160/E184 population, never every row with a cost."""

    result, frozen = scored()
    per_row = {row["id"]: {basis: {"value": 50.0} for basis in v.BASES} for row in result["rows"]}
    evaluated = v.cost_removal(result, frozen, per_row)["bases"]["api"]["recalibrated"]
    assert evaluated["status"] == "evaluated" and set(evaluated["anchors"]["referenceIds"]) <= set(v.anchor_population(result, result["admitted"]))
    monkeypatch.setattr(v, "MIN_ANCHOR_REFERENCES", 99)
    held = v.cost_removal(result, frozen, per_row)["bases"]["api"]["recalibrated"]
    assert held["status"].startswith("unavailable: fewer than 99 eligible references") and "rankChanges" not in held


def test_e322_the_chart_and_the_model_pages_reconcile_on_shared_fields():
    pages = [{"model": {"slug": "m-high", "intelligenceIndex": 61.4, "intelligenceIndexCost": {"total": 100.0}}},
             {"model": {"slug": "m-low", "intelligenceIndex": None}}, {"model": {}}]
    point = {"model_name": "M (high)", "url": "https://artificialanalysis.ai/models/m-high", "total_cost_usd": 100.5, "intelligence_index_display": "61"}
    others = [{"model_name": "N", "url": None, "total_cost_usd": 1.0, "intelligence_index_display": "1"},
              {"model_name": "M (low)", "url": "https://artificialanalysis.ai/models/m-low/", "total_cost_usd": 1.0, "intelligence_index_display": "1"}]
    result = v.aa_state_reconciliation([point, *others], pages)
    assert result["reconciled"] == 1 and result["notOnACapturedPage"] == ["M (low)", "N"]
    with pytest.raises(ValueError, match="not one AA state"):
        v.aa_state_reconciliation([{**point, "total_cost_usd": 103.0}], pages)
    with pytest.raises(ValueError, match="not one AA state"):
        v.aa_state_reconciliation([{**point, "intelligence_index_display": "62"}], pages)


def test_o169_a_frozen_component_that_lost_coverage_stays_until_the_next_refreeze():
    """O169: between freezes the frozen workload holds; a component below the threshold is published, never acted on."""

    result, frozen = scored()
    lost = copy.deepcopy(frozen)
    main = lost["mainWorkload"]
    components = [*lost["workloads"][main]["components"], "itbench-aa"]
    widened = basket.workload_hash(components)
    lost["workloads"][widened] = {**lost["workloads"].pop(main), "components": components}
    lost["mainWorkload"] = widened
    kept = v.assemble_for_release(CONFIGURATIONS, documents(), lost, release_day=DAY)
    assert "itbench-aa" in kept["admitted"] and kept["deferred"] == []
    assert kept["frozenBelowThreshold"] == [{"component": "itbench-aa", "status": v.FROZEN_BELOW}]
    # Rows without the frozen component's cost are subset rows on their own workload, not dropped from W.
    lacking = [row for row in kept["rows"] if row["components"].get("itbench-aa") is None]
    assert lacking and all(row["cost"]["subset"] for row in lacking) and kept["mainWorkload"] == lost["mainWorkload"]
    output = v.score(result, frozen)
    manifest = {item["rule"]: item for item in output["manifest"]}
    assert manifest["frozen admission (O169)"]["status"] == "vacuous" and output["frozenBelowThreshold"] == []


def test_o171_noise_companion_reads_each_answer_against_benchmark_noise():
    """O171: separated, contested or rounding-stable only, at correlation 0 with the bar setter's SD."""

    rows = [("cheap", 1.0, 52.0, 1.0), ("answer", 2.0, 60.0, 1.0), ("dear", 3.0, 70.0, 1.0)]
    clear = v.noise_companion("answer", 50.0, 1.0, [rows[1], rows[2], ("cheap", 1.0, 40.0, 1.0)])
    assert clear["status"] == v.NOISE_SEPARATED and clear["contestedBy"] == [] and clear["delta"] == pytest.approx(10 / math.sqrt(2))
    # E337: the screen reports its comparison panel and bar setter; it is not a simultaneous confidence statement.
    assert clear["cheaperCompared"] == 1 and clear["setter"] is None and "not a simultaneous confidence statement" in v.NOISE_SEPARATED
    assert v.noise_companion("answer", 50.0, 1.0, rows, "dear")["setter"] == "dear"
    contested = v.noise_companion("answer", 50.0, 1.0, rows)
    assert contested["status"] == v.NOISE_CONTESTED and contested["contestedBy"] == ["cheap"]
    near = v.noise_companion("answer", 59.0, 1.0, rows)
    assert near["status"] == v.NOISE_ROUNDING_ONLY
    assert v.noise_companion(None, 50.0, 1.0, rows) is None
    # E351 (reviewer 127): a departed setter's noise is unknown, not zero, so the answer can only read rounding-stable.
    gone = v.noise_companion("answer", 50.0, None, [("answer", 2.0, 60.0, 0.0), ("cheap", 1.0, 40.0, 0.0)], "left")
    assert gone["status"] == v.NOISE_SETTER_GONE and gone["delta"] is None and gone["setter"] == "left"
    assert v.noise_companion("answer", 50.0, 0.0, [("answer", 2.0, 60.0, 0.0), ("cheap", 1.0, 49.0, 0.0)])["status"] == v.NOISE_SEPARATED
    assert v.noise_companion("answer", 50.0, 0.0, [("answer", 2.0, 60.0, 0.0), ("cheap", 1.0, 50.0, 0.0)])["status"] == v.NOISE_CONTESTED


def test_o172_each_other_ranking_carries_the_valuerank_answer():
    """O172, O226: the ValueRank (common-leaf) ranking's answer is printed beside the Frontier Leaders and AICD answers."""

    bars = lambda name: {"api": {"bars": [{"bar": "bar:median-quality", "level": 50.0, "cheapest": [name], "costUsd": 1.0, "qualifierN": 2}]}, "label": "x"}
    sections = {"max": {"displayedCheapest": bars("m")}, "aicd": {"displayedCheapest": bars("a")}, "common": {"displayedCheapest": bars("low")}}
    answers = v.common_answers(sections)
    assert set(answers) == {"max", "aicd"} and answers["max"]["ranking"] == "common"
    assert answers["max"]["bases"]["api"] == [{"bar": "bar:median-quality", "level": 50.0, "cheapest": ["low"], "costUsd": 1.0}]
    assert v.common_answers({"max": sections["max"]}) == {}


def test_o173_bug_hunt_scale_stress_moves_every_row_by_the_rescaled_leaf():
    """O173: the live scale kept, a ±10% scale move is published as a value and rank stress (cost held)."""

    result, frozen = scored()
    output = v.score(result, frozen)
    stress = output["diagnostics"]["bugHuntScaleStress"]
    assert stress["label"] == v.BUG_HUNT_SCALE_STRESS_LABEL and set(stress["bases"]["api"]) == {"0.9", "1.1"}
    rows = result["rows"]
    per_row = {row["id"]: {basis: {"value": 50.0, "costScore": 50.0} for basis in v.BASES} for row in rows}
    direct = v.bug_hunt_scale_stress(rows, per_row)
    hunted = [row for row in rows if "bugHunt" in row["evidence"]["observations"]]
    assert hunted and direct["bases"]["api"]["0.9"]["largestValueMove"] > 0.0
    # A row without a value or without a Bug Hunt leaf is left as it is.
    per_row[hunted[0]["id"]]["api"]["value"] = None
    assert v.bug_hunt_scale_stress(rows, per_row)["bases"]["api"]["1.1"]["largestValueMove"] >= 0.0
    bare = [dict(rows[0], evidence={"observations": {}})]
    assert v.bug_hunt_scale_stress(bare, {rows[0]["id"]: per_row[rows[0]["id"]]})["bases"]["api"]["0.9"]["largestValueMove"] == 0.0


def test_o182_low_workload_agreement_withholds_the_cheapest_labels(monkeypatch):
    """O182: while E41 reads low agreement, interval and scenario cheapest labels are withheld; tables stay."""

    result, frozen = scored()
    assert v.label_gate(result["rows"], result["mainWorkload"]) in (None, v.LABEL_GATE, v.LABEL_GATE_UNCHECKED)
    output = {"bars": [{"status": "certified", "confirmedCheapest": "a", "possibleCheapest": ["a"]}]}
    assert v.withhold_bars(output, None) is output
    withheld = v.withhold_bars(output, v.LABEL_GATE)
    assert withheld["bars"][0] == {"status": v.LABEL_GATE, "evaluatedStatus": "certified", "confirmedCheapest": None,
                                   "withheldConfirmedCheapest": "a", "possibleCheapest": ["a"]} and withheld["labelGate"] == v.LABEL_GATE
    monkeypatch.setattr(v, "workload_cross_check", lambda rows, main, components=None: {"warning": "low agreement", "attemptCheck": {"tau": 0.2, "warning": "low agreement"}})
    assert v.label_gate(result["rows"], result["mainWorkload"]) == v.LABEL_GATE
    # O187 (reviewer 107): a check that cannot be computed (panel below 8 rows, or no rank variation) fails safe and withholds too.
    monkeypatch.setattr(v, "workload_cross_check", lambda rows, main, components=None: {"warning": None, "attemptCheck": {"tau": None, "interval": None, "warning": None}})
    assert v.label_gate(result["rows"], result["mainWorkload"]) == v.LABEL_GATE_UNCHECKED
    monkeypatch.setattr(v, "workload_cross_check", lambda rows, main, components=None: {"warning": None, "attemptCheck": {"tau": 0.9, "interval": (0.8, 1.0), "warning": None}})
    assert v.label_gate(result["rows"], result["mainWorkload"]) is None
    monkeypatch.setattr(v, "workload_cross_check", lambda rows, main, components=None: {"warning": "low agreement", "attemptCheck": {"tau": 0.2, "warning": "low agreement"}})
    scores = v.score(result, frozen)
    assert scores["labelGate"] == v.LABEL_GATE and all(bar["status"] == v.LABEL_GATE for bar in scores["intervals"]["api"]["bars"])
    monkeypatch.setattr(v.scenarios, "kernel_robust_cheapest", lambda panel, candidate, level, seed, batch: {"label": True, "reading": "supported"})
    monkeypatch.setattr(v, "blocker_safe", lambda candidate, bar, boxes, blocked: True)
    monkeypatch.setattr(v.intervals, "cheapest_above_bar", lambda boxes, bar: {"possibleCheapest": ["a"]})
    labels = v.bar_labels(result, frozen, seed=1, batch=10)
    assert labels and all(item["candidates"]["a"] == {"label": False, "reading": v.LABEL_GATE} for item in labels)


def test_the_label_gate_also_withholds_the_subset_workload_labels(monkeypatch):
    """E349 (reviewer 124): subset-workload cheapest labels follow the ranking's cost-check gate."""

    bars = {"bars": [{"status": "certified", "confirmedCheapest": "a", "possibleCheapest": ["a"]}]}
    monkeypatch.setattr(v, "interval_outputs", lambda assembled, frozen, basis, components=None: dict(bars))
    frozen = {"workloads": {"main": {"role": "main"}, "sub": {"role": "subset", "components": ["c"]}}}
    open_ = v.subset_interval_outputs({}, frozen)["sub"]["api"]
    gated = v.subset_interval_outputs({}, frozen, v.LABEL_GATE)["sub"]["api"]
    assert open_["bars"][0]["confirmedCheapest"] == "a" and "labelGate" not in open_
    assert gated["bars"][0]["confirmedCheapest"] is None and gated["bars"][0]["status"] == v.LABEL_GATE and gated["labelGate"] == v.LABEL_GATE


def test_o184_subset_rows_rank_within_their_workload():
    """O184: main-workload rows are ranked among themselves; a subset-workload row only within its own workload."""

    values = {"a": 60.0, "b": 50.0, "s": 99.0, "t": 40.0, "u": 70.0}
    workload = {"a": "main", "b": "main", "s": "sub1", "t": "sub1", "u": "sub2"}
    headline, within = v.workload_ranks(values, workload, "main")
    assert headline == {"a": 1, "b": 2} and within == {"s": 1, "t": 2, "u": 1}
    assert v._within(within, "s") == {"rankWithinWorkload": 1, "rankNote": v.SUBSET_RANK_NOTE} and v._within(within, "a") == {} and v._within(None, "s") == {}


def test_o186_announced_limit_change_rescales_the_multiple_as_a_sensitivity():
    """O186: a route measured before a quantified provider limit change is rescored at multiple x factor (sensitivity only)."""

    frozen = {"workloads": {"w": {"anchors": {"plan": {"low": 1.0, "high": 1000.0}}}}}
    route = {"id": "r", "provider": "OpenAI", "plan": "ChatGPT Pro 200", "sourcePublicationDate": "2026-10-06"}
    row = {"id": "p", "routeSelection": {"selected": {"route": route}}, "plan": {"multiple": 10.0}, "cost": {"workload": "w", "costUsd": 1000.0},
           "summary": SimpleNamespace(displayed=60.0)}
    other = {"id": "q", "routeSelection": {"selected": None}, "plan": {}, "cost": {"workload": "w", "costUsd": 1.0}, "summary": SimpleNamespace(displayed=50.0)}
    per_plan = {"p": {"plan": {"value": 55.0}}, "q": {"plan": {"value": 70.0}}}
    records = [{"provider": "OpenAI", "plans": ["ChatGPT Pro 200"], "date": "2026-10-29", "type": "limit", "announcedFactor": 2.0},
               {"provider": "OpenAI", "plans": ["ChatGPT Plus"], "date": "2026-10-29", "type": "limit", "announcedFactor": 2.0},
               {"provider": "OpenAI", "date": "2026-10-01", "type": "limit", "announcedFactor": 3.0},
               {"provider": "OpenAI", "date": "2026-10-30", "type": "limit"}]
    result = v.announced_change_sensitivity([row, other], per_plan, frozen, records)
    assert result["label"] == v.ANNOUNCED_CHANGE_LABEL and len(result["rows"]) == 1
    item = result["rows"][0]
    assert item["scaledMultiple"] == 20.0 and item["direction"] == "likely understated" and item["value"] > 0 and item["rank"] in (1, 2)
    shrink = v.announced_change_sensitivity([row], per_plan, frozen, [dict(records[0], announcedFactor=0.5)])
    assert shrink["rows"][0]["direction"] == "likely overstated"
    assert v.announced_change_sensitivity([dict(row, plan={"multiple": None})], per_plan, frozen, records)["rows"] == []
    # E360: a record naming models rescores only those models' routes.
    scoped = dict(records[0], modelIds=["gpt-6.2-sol"])
    assert v.announced_change_sensitivity([row], per_plan, frozen, [scoped])["rows"] == []
    sol_row = dict(row, routeSelection={"selected": {"route": dict(route, modelIds=["gpt-6.2-sol-low"])}})
    assert len(v.announced_change_sensitivity([sol_row], per_plan, frozen, [scoped])["rows"]) == 1


def test_a_flagged_plan_blocker_that_an_adverse_change_postdates_competes_over_a_widened_cost_range(monkeypatch):
    """O196 (reviewer 154): a route a detected change may have superseded competes over [C, C / factor] when an adverse
    change with a stated factor postdates its evidence, [C, infinity) when the factor is not stated, and at its point record
    when the changes are benign or the route is current."""

    selected = {"route": {"provider": "A", "plan": "Max"}, "valuation": "release", "evidenceDate": "2026-09-01"}
    row = {"id": "a@p", "cost": {"fullCost": True, "workload": "W", "lowUsd": 100.0, "highUsd": 120.0}, "routeSelection": {"selected": selected}}
    flagged = [True]
    monkeypatch.setattr(v.plan_routes, "identified_bounds", lambda candidate: (8.0, 10.0))
    monkeypatch.setattr(v.plan_routes, "label_denied", lambda candidate, day: flagged[0])

    def candidates(*records, release="2026-11-01"):
        assembled = {"rows": [row], "mainWorkload": "W", "changeRecords": list(records), **({"releaseDay": release} if release else {})}
        return v.plan_candidates(assembled), v.adverse_hull(assembled, row)

    adverse = {"provider": "A", "date": "2026-10-01", "type": "limit", "direction": "adverse", "announcedFactor": 0.5}
    (found,), hull = candidates(adverse)
    assert found[1:] == (10.0, 30.0) and hull == {"factor": 0.5, "changes": ["2026-10-01"]}
    (found,), hull = candidates({**adverse, "direction": "unclear", "announcedFactor": None})
    assert found[2] == math.inf and hull["factor"] is None
    (found,), hull = candidates({**adverse, "direction": "benign", "announcedFactor": 2.0})
    assert found[1:] == (10.0, 15.0) and hull is None
    (found,), hull = candidates(adverse, release=None)  # no release day: every dated change counts
    assert found[2] == 30.0
    flagged[0] = False  # a current route keeps its point record whatever the records say
    (found,), hull = candidates(adverse)
    assert found[2] == 15.0 and hull is None
    row["routeSelection"]["selected"] = None
    assert v.adverse_hull({"rows": [row], "changeRecords": [adverse]}, row) is None


def test_leaf_evidence_reads_v511_fields_and_never_critpt_or_bare_frontiercode():
    """WBS 1.2/1.3 (E367-E369): FrontierCode 2.0 reads `frontiercode20` first, old `frontierCode20` as
    fallback, never bare `frontiercode` (FrontierCode 1.x); AutomationBench reads the new
    `automationbenchPartialScore` only (an old-only page misses the leaf); a CritPt-only page
    leaves `frontierPhysics` missing; GPT-6 Luna low's `frontierphysics` 0 scores exactly 0."""
    model = page("a-max", 1.0)["model"]
    # New fields only (the 2026-12-27 page shape), CritPt present but unscored.
    assert model["frontiercode20"] == 0.45 and model["frontierphysics"] == 0.21
    evidence = v.leaf_evidence("a", "max", model, [], None)
    obs = evidence["observations"]
    assert obs["frontierCode"].z == pytest.approx(45.0) and obs["frontierPhysics"].z == pytest.approx(21.0)
    assert obs["automationBench"].z == pytest.approx(50.0)
    assert "critpt" not in obs
    # Old FrontierCode spelling still fills (E369 fallback); bare `frontiercode` never does.
    old_only = {**model, "frontiercode20": None, "frontierCode20": 0.45, "frontiercode": 0.99}
    assert v.leaf_evidence("a", "max", old_only, [], None)["observations"]["frontierCode"].z == pytest.approx(45.0)
    bare_only = {**model, "frontiercode20": None, "frontierCode20": None, "frontiercode": 0.99}
    assert "frontierCode" not in v.leaf_evidence("a", "max", bare_only, [], None)["observations"]
    # AutomationBench: the new field only — an old-only page is missing the leaf (red behaviour, E368).
    ab_old_only = {**model, "automationbenchPartialScore": None, "automationBenchPartialScore": 0.5}
    assert "automationBench" not in v.leaf_evidence("a", "max", ab_old_only, [], None)["observations"]
    # CritPt-only page: frontierPhysics missing even though critptAgenticHard is present (E367).
    critpt_only = {**model, "frontierphysics": None}
    assert critpt_only["critptAgenticHard"] == 0.2
    assert "frontierPhysics" not in v.leaf_evidence("a", "max", critpt_only, [], None)["observations"]
    # GPT-6 Luna low on the 2026-12-26/27 page: frontierphysics 0 counts, scoring exactly 0.
    luna = {**model, "slug": "gpt-6-luna-low", "frontierphysics": 0}
    assert v.leaf_evidence("gpt-6-luna-low", "low", luna, [], None)["observations"]["frontierPhysics"].z == 0.0
    assert v.SAMPLING_TASKS["frontierPhysics"] == 54 and v.SAMPLING_TASKS["automationBench"] == 100
    assert v.FRACTION_LEAVES["frontierPhysics"] == "frontierphysics"
    assert v.FRACTION_LEAVES["automationBench"] == "automationbenchPartialScore"
    assert "critpt" not in v.FRACTION_LEAVES and "critpt" not in v.SAMPLING_TASKS
    assert "frontierPhysics" in v.BASKET_SCOPE_EXCLUDED and "critpt" not in v.BASKET_SCOPE_EXCLUDED
