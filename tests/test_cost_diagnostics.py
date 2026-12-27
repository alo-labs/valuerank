"""v3 cost diagnostics: Index figures, basket readiness, the SWE companion and the matched-cost object."""

from __future__ import annotations

import pytest

from valuerank import basket
from valuerank import cost_diagnostics as cd
from valuerank import quality as q

MAIN = "w-main"


def evaluations(cost_per_task: float, *, skip=()) -> list[dict]:
    tasks = {**basket.INDEX_SDLC_TASKS, **basket.INDEX_RESIDUAL_TASKS}
    return [{"slug": slug, "costPerTask": cost_per_task} for slug in tasks if slug not in skip]


def make_row(row_id: str, *, cai=100.0, tb=50.0, index_cost=1.0, workload=MAIN, skip=(), z=50.0, half=0.0, cost=None, complete=True):
    components = {key: {"costUsd": 10.0, "completeness": basket.COMPLETE} for key in basket.INDEX_SDLC_TASKS}
    components["terminalbench-4-1"] = {"costUsd": tb, "completeness": basket.COMPLETE}
    if cai is not None:
        components[basket.CODING_AGENT_INDEX] = {"costUsd": cai, "completeness": basket.COMPLETE if complete else basket.UNRESOLVED}
    admitted = [key for key in components if components[key]["completeness"] == basket.COMPLETE]
    total = cost if cost is not None else sum(components[key]["costUsd"] for key in admitted)
    return {
        "id": row_id,
        "page": {"intelligenceIndexEvaluations": evaluations(index_cost, skip=skip)},
        "components": components,
        "cost": {"workload": workload, "costUsd": total, "lowUsd": total - half, "highUsd": total + half, "components": admitted},
        "evidence": {"observations": {leaf.key: q.Observation(z) for leaf in q.LEAVES}},
    }


def admission(rows):
    components = {component: {"admitted": component not in basket.CHART_COMPONENTS, "available": len(rows), "covered": len(rows)}
                  for component in basket.TARGET_COMPONENTS}
    return {"components": components, "admitted": [key for key, item in components.items() if item["admitted"]]}


def test_index_diagnostics_divide_the_total_by_the_index():
    page = {"intelligenceIndex": 50.0, "intelligenceIndexCost": {"total": 1000.0}, "canonicalIntelligenceIndexTokenCount": {"output": 5}, "outputSpeedVariance": {"median": 70.0}}
    assert cd.index_diagnostics(page) == {
        "intelligenceIndex": 50.0, "indexTotalCostUsd": 1000.0, "usdPerIndexPoint": 20.0, "indexTokens": {"output": 5}, "outputSpeedTokensPerSecond": 70.0,
    }
    assert cd.index_diagnostics({"intelligenceIndex": 0, "intelligenceIndexCost": {"total": 5.0}})["usdPerIndexPoint"] is None
    empty = cd.index_diagnostics({})
    assert empty["usdPerIndexPoint"] is None and empty["indexTotalCostUsd"] is None and empty["outputSpeedTokensPerSecond"] is None


def test_basket_readiness_prices_leaves_by_family_and_reports_concentration():
    rows = [make_row("a"), make_row("b", cai=None), make_row("s", workload="w-subset"), make_row("z", cost=0.0)]
    with q.active_track("max"):  # the Frontier Leaders ranking's weights (O226 made the common-leaf ranking the default)
        result = cd.basket_readiness(rows, admission(rows), MAIN)
    agents = result["components"][basket.CODING_AGENT_INDEX]
    assert agents["status"] == "admitted" and agents["tasks"] == 322 and agents["missingConfigurations"] == ["b"]
    # O50: Terminal-Bench (11%) runs inside the Coding Agent Index v2.0; its FrontierCode is version 1.1, not the leaf's 2.0 (O136).
    assert agents["pricedQualityWeight"] == pytest.approx(550 / 49 / 100)  # O230: Terminal-Bench carries 550/49
    assert result["components"]["itbench-aa"]["tasks"] == "chart total (no task count)"
    assert result["components"]["itbench-aa"]["missingConfigurations"] == ["a", "b", "s", "z"]
    assert result["components"]["terminal-bench-science"]["tasks"] == 70 and result["components"]["aa-briefcase"]["pricedQualityWeight"] == 0.0
    assert result["pricedLeaves"] == ["automationBench", "frontierCode", "gdpPdf", "tbScience", "terminalBench"]
    # FrontierCode 2.0 750/49, Terminal-Bench 550/49, AutomationBench 40/3, GDP.pdf 20/3 and Terminal-Bench-Science 10/3 percent of quality (O61, O136, O137, O210, O220).
    assert result["pricedMixCoverage"] == pytest.approx((750 / 49 + 550 / 49 + 40 / 3 + 20 / 3 + 10 / 3) / 100)  # O230 weights
    assert set(result["expenditure"]) == {"a", "b"}  # main workload with a positive cost only
    shares = result["expenditure"]["a"]["shares"]
    assert sum(shares.values()) == pytest.approx(1.0) and result["expenditure"]["a"]["hhi"] == pytest.approx(sum(s * s for s in shares.values()))
    assert result["overlap"] == {"terminal-bench-v4": [basket.CODING_AGENT_INDEX, "terminalbench-4-1"]}
    assert result["familyConcentration"] == {basket.CODING_AGENT_INDEX: cd.POOLED}


def test_swe_companion_flags_a_ratio_far_from_the_median():
    rows = [make_row("a"), make_row("b"), make_row("c"), make_row("far", cost=10000.0), make_row("none", cai=None), make_row("s", workload="w-subset")]
    result = cd.swe_companion(rows, MAIN)
    assert set(result["rows"]) == {"a", "b", "c", "far"} and result["unidentified"] == ["none"]
    assert result["rows"]["far"]["flag"] is True and result["rows"]["a"]["flag"] is False
    assert result["rows"]["a"]["cSweUsd"] == pytest.approx(150.0)
    assert cd.swe_companion([make_row("none", cai=None)], MAIN)["medianRatio"] is None


def test_matched_cost_reversals_need_separated_basket_intervals_and_warnings_need_a_rank_gap():
    rows = [make_row(f"r{i}", index_cost=1.0 + i, cai=100.0 * (8 - i)) for i in range(8)]
    rows.append(make_row("overlap", index_cost=1.0, cai=100.0, half=1000.0))
    rows.append(make_row("gap", skip=("frontierphysics",)))
    rows.append(make_row("subset", workload="w-subset"))
    rows.append(make_row("unsolved", index_cost=2.0, z=0.0))
    with q.active_track("max"):  # the Frontier Leaders ranking's leaves (O226 made the common-leaf ranking the default)
        result = cd.matched_cost(rows, MAIN)
    assert result["status"] == "evaluated" and result["pricedQualityWeight"] == pytest.approx(1 - (400 + 750) / 49 / 100 - 0.1)  # O230: all but Bug Hunt, LiveBench 2.0 Overall and VulcanBench
    # O55, O61, O230: LiveBench 2.0 Overall, Bug Hunt and VulcanBench run outside every AA cost component (O220 removed GDPval-AA and AA-LCR; O225 the Vals leaf).
    assert set(result["unpricedLeaves"]) == {"bugHunt", "livebench2Overall", "vulcanBench"}
    assert result["unidentified"] == ["gap", "subset"]
    assert sum(result["definition"]["weights"].values()) == pytest.approx(1.0) and len(result["definition"]["id"]) == 16
    # The r-rows price in opposite orders on C^match and C_W; the wide 'overlap' row never forms a reversal.
    assert ["r0", "r7"] in result["reversals"] and not any("overlap" in pair for pair in result["reversals"])
    assert result["warnings"] and all(abs(result["rows"][row]["matchRank"] - result["rows"][row]["basketRank"]) > 3 for row in result["warnings"])
    feasibility = result["feasibility"]
    assert feasibility["r0"]["terminalBench"]["costPerSolvedTaskUsd"] == pytest.approx(66.0 / (66 * 0.5))
    assert feasibility["r0"]["omniscience"]["costPerSolvedTaskUsd"] is None  # an index score is not a solved fraction
    assert feasibility["unsolved"]["hle"]["costPerSolvedTaskUsd"] is None and feasibility["gap"]["frontierPhysics"]["passCostUsd"] is None


def test_matched_cost_is_unidentified_below_forty_percent_priced_weight(monkeypatch):
    monkeypatch.setattr(cd, "MATCHED_FAMILIES", {"hle": cd.MATCHED_FAMILIES["hle"]})
    result = cd.matched_cost([make_row("a")], MAIN)
    assert result["status"] == "unidentified (priced quality weight below 40%)" and result["rows"] == {} and result["warnings"] == []


def test_matched_cost_without_a_panel_has_no_median():
    empty = cd.matched_cost([make_row("s", workload="w-subset")], MAIN)
    assert empty["status"] == "evaluated" and empty["panel"] == [] and empty["medianRatio"] is None and empty["unidentified"] == ["s"]


def make_stale_row(row_id: str, *, index_cost=1.0):
    """A row whose stored frontierphysics evaluation lacks costPerTask (the pinned-snapshot
    shape) but whose raw weighted list prices all nine evaluations."""
    row = make_row(row_id, index_cost=index_cost)
    stored = []
    for item in row["page"]["intelligenceIndexEvaluations"]:
        entry = dict(item)
        if entry["slug"] == "frontierphysics":
            entry.pop("costPerTask", None)
        stored.append(entry)
    row["page"] = {
        "intelligenceIndexEvaluations": stored,
        "intelligenceIndexCostPerTask": {"evaluations": [
            {"slug": slug, "weightedCostPerTask": index_cost * weight}
            for slug, weight in basket.INDEX_EVALUATION_WEIGHTS.items()]},
    }
    return row


def test_matched_cost_panel_includes_a_row_with_a_stale_stored_frontierphysics_row():
    """Red-first (Advisor §5.4): matched_cost reads page_evaluations, so FrontierPhysics prices
    from the raw list when the stored row is stale; the matched panel is not empty."""
    rows = [make_stale_row("a", index_cost=1.0), make_stale_row("b", index_cost=2.0)]
    with q.active_track("max"):
        result = cd.matched_cost(rows, MAIN)
    assert result["panel"] == ["a", "b"]
    assert result["feasibility"]["a"]["frontierPhysics"]["passCostUsd"] == pytest.approx(54.0)
    assert result["feasibility"]["b"]["frontierPhysics"]["passCostUsd"] == pytest.approx(108.0)


def test_frontierphysics_is_a_matched_family_but_not_a_solved_fraction_leaf():
    """WBS 1.3 (E367): `frontierPhysics` prices through the `frontierphysics` residual slug (54 tasks)
    like CritPt did, but FrontierPhysics is a partial-credit leaf, so no cost-per-solved-task."""
    assert cd.LEAF_FAMILIES["frontierPhysics"] == "frontierphysics" and "critpt" not in cd.LEAF_FAMILIES
    assert cd.MATCHED_FAMILIES["frontierPhysics"] == ("frontierphysics", 54)
    assert "frontierPhysics" not in cd.SOLVED_FRACTION_LEAVES and "critpt" not in cd.SOLVED_FRACTION_LEAVES
    row = make_row("a")
    with q.active_track("max"):
        result = cd.matched_cost([row], MAIN)
    assert result["definition"]["families"]["frontierPhysics"] == {"family": "frontierphysics", "evaluation": "frontierphysics", "tasks": 54}
    assert result["feasibility"]["a"]["frontierPhysics"]["passCostUsd"] == pytest.approx(54.0)
    assert result["feasibility"]["a"]["frontierPhysics"]["costPerSolvedTaskUsd"] is None
