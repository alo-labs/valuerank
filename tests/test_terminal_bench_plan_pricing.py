"""Terminal-Bench 4.1 Plan-basis pricing (owner scope addition, 2026-12-17).

The stand-alone benchmark page gets the same Plan / API switch as Bug Hunt, priced by the shared
``valuerank.site.planpricing`` helper (model first, then effort; ``favorable_selection``; lower bound;
Any harness). Plan cost = the row's total cost / the selected Value Multiple; rows without a route are
null (hidden in Plan mode) and carry their own Plan frontier. Board rank and API figures are unchanged.
"""

from __future__ import annotations

import copy
import json

import pytest

from valuerank import plan_routes
from valuerank.paths import DATA
from valuerank.site import planpricing, viewmodel
from valuerank.value_v3 import configuration_family, configurations_from_scores


@pytest.fixture(scope="module")
def bundle():
    return viewmodel.build_bundle(DATA)


@pytest.fixture(scope="module")
def scores():
    return json.loads((DATA / "scores.json").read_text())


@pytest.fixture(scope="module")
def routes_doc():
    return json.loads((DATA / "plan_cost_routes.json").read_text())


@pytest.fixture(scope="module")
def tb4(bundle):
    return bundle.tb4


@pytest.fixture(scope="module")
def source_rows():
    return json.loads((DATA / "tb4.json").read_text())["rows"]


def by_model(doc):
    return {row["model"]: row for row in doc["rows"]}


def test_cohort_rows_get_exactly_plans_candidate_multiple_and_route(tb4, scores, routes_doc):
    """Parity with Bug Hunt: a cohort row carries plans.json's representative Plan row for its configuration."""
    representative = {
        item["configurationId"]: item
        for item in scores["v3"]["planRows"] if item.get("representative")
    }
    checked = 0
    zero_cost_cohort = {}
    for row in tb4["rows"]:
        cohort_id = row["cohortModelId"]
        if cohort_id is None:
            continue
        expected = representative.get(cohort_id)
        if expected is None:
            # Cohort but unranked in ValueRank (no representative Plan row): GPT-6.3 Astra is priced from the
            # route registry (O45 routes) on this board; Gemini 4 Carbon and Muse Ember have no eligible route
            # and stay null, hidden in Plan mode. Parity is with the registry's favourable selection.
            day, window, faults = planpricing.release_context(routes_doc)
            configurations = {item["id"]: item for item in configurations_from_scores(scores)}
            families = {item["id"]: configuration_family(item) for item in configurations.values()}
            candidates = plan_routes.route_candidates(cohort_id, configurations[cohort_id].get("effort"), routes_doc["routes"], day, window=window, faults=faults, families=families)
            registry_selected = plan_routes.favorable_selection(candidates)["selected"]
            if registry_selected is None:
                assert row["plan"] is None, row["model"]
            else:
                assert row["plan"] is not None, row["model"]
                assert row["plan"]["routeId"] == registry_selected["route"]["id"], row["model"]
                assert row["plan"]["valueMultiple"] == pytest.approx(plan_routes.comparison_multiple(registry_selected["route"])), row["model"]
            continue
        # A zero-cost cohort row stays null (plan cost is cost/multiple); its representative exists and would have
        # priced it at a positive cost. Recorded, then checked against the explicit expectation after the loop.
        if not row["costUsd"]:
            assert row["plan"] is None, row["model"]
            zero_cost_cohort[row["model"]] = (cohort_id, expected["routeId"].split("#")[0], expected["multiple"])
            continue
        checked += 1
        assert row["plan"] is not None, row["model"]
        assert row["plan"]["modelId"] == cohort_id, row["model"]
        assert row["plan"]["routeId"] == expected["routeId"].split("#")[0], row["model"]
        assert row["plan"]["valueMultiple"] == pytest.approx(expected["multiple"]), row["model"]
        assert row["plan"]["costUsd"] == pytest.approx(row["costUsd"] / expected["multiple"]), row["model"]
    assert checked > 0
    # Zero-cost cohort rows (data/tb4.json costUsd 0.0): exactly Muse Ember 1.1 (xhigh) at v3.14.0. It has a representative
    # Plan row (the E372 xhigh assumption route at the 10.92 donor multiple) yet no Plan cost, since 0 / multiple has no
    # basis; a second such row, or one that gains a cost, fails here instead of being skipped.
    assert zero_cost_cohort == {
        "Muse Ember 1.1 (xhigh)": ("muse-ember-1-1-xhigh", "muse-code-power-muse-ember-1-1-xhigh-assumption", pytest.approx(10.92))}


def test_non_cohort_rows_with_route_records_are_priced(tb4):
    rows = by_model(tb4)
    sonnet = rows["Sonnet 5.5 (max)"]
    assert sonnet["plan"] is not None
    assert sonnet["plan"]["modelId"] == "claude-sonnet-5-5"
    assert sonnet["plan"]["routeId"] == "claude-pro-claude-sonnet-5-5-common-opus55-assumption"
    assert sonnet["plan"]["costUsd"] == pytest.approx(sonnet["costUsd"] / sonnet["plan"]["valueMultiple"])
    assert sonnet["plan"]["grade"] in {"controlled", "reports", "assumption"}
    assert sonnet["plan"]["planLabel"]

    astra = rows["GPT-6 Astra (max)"]
    assert astra["plan"]["modelId"] == "gpt-6-astra"
    assert astra["plan"]["routeId"] == "chatgpt-pro200-gpt6astra-semianalysis"

    fable = rows["Fable 5.1 (xhigh)"]
    assert fable["plan"]["modelId"] == "claude-fable-5-1"

    kimi = rows["Kimi K3.1 Pro (max)"]
    assert kimi["plan"] is not None and kimi["plan"]["modelId"] == "kimi-k3-1-pro"

    deepseek = rows["DeepSeek V4.1 Flash 1017 (max)"]
    assert deepseek["plan"] is not None
    assert deepseek["plan"]["valueMultiple"] == pytest.approx(10.0)

    mimo = rows["MiMo V2.6 Pro (none)"]
    assert mimo["plan"] is not None and mimo["plan"]["modelId"] == "mimo-v2-6-pro"


def test_rows_without_a_route_are_null_and_no_sibling_transfer(tb4):
    rows = by_model(tb4)
    assert rows["Copilot Fusion (max)"]["plan"] is None
    assert rows["Gemini 4 Carbon (high)"]["plan"] is None
    assert rows["Muse Ember (xhigh)"]["plan"] is None
    # No sibling-version transfer: GPT-5.6 Terra stays unpriced though GPT-5.6 Sol has a route.
    assert rows["GPT-5.6 Terra (max)"]["plan"] is None
    assert rows["GPT-5.6 Sol (max)"]["plan"] is not None
    assert rows["Gemini 4 Hydrogen (high)"]["plan"] is None


def test_rows_without_a_positive_cost_stay_null(tb4):
    rows = by_model(tb4)
    # v3.14.0 board: Muse Spark 1.3 (xhigh) now carries a positive cost; the zero-cost rows are below.
    assert rows["Muse Spark 1.3 (xhigh)"]["costUsd"] == 2000.0
    assert rows["Hy4 Flash (none)"]["costUsd"] == 0
    assert rows["Hy4 Flash (none)"]["plan"] is None
    # The zero-cost rows of the board are exactly these three (Muse Ember 1.1 (xhigh) is a cohort row, the other two are not).
    zero = {row["model"] for row in tb4["rows"] if not row["costUsd"]}
    assert zero == {"Muse Ember 1.1 (xhigh)", "Hy4 Flash (none)", "Inkling Small (none)"}
    for row in tb4["rows"]:
        if not row["costUsd"]:
            assert row["plan"] is None, row["model"]


def test_effort_is_matched_model_first_then_effort(tb4):
    rows = by_model(tb4)
    # Haiku 5.5 at max has its own effort-suffixed route id (model first, then effort).
    assert rows["Haiku 5.5 (max)"]["plan"]["modelId"] == "claude-haiku-5-5-max"
    # The unsuffixed gemini-4-neon configuration is xhigh (Advisor point 4 for Bug Hunt).
    assert rows["Gemini 4 Neon (xhigh)"]["plan"]["modelId"] == "gemini-4-neon"
    assert rows["Opus 5.5 (max)"]["plan"]["modelId"] == "claude-opus-5-5"


def test_counts_and_plan_frontier(tb4):
    priced = [row for row in tb4["rows"] if (row["costUsd"] or 0) > 0]
    plan_priced = [row for row in priced if row["plan"] is not None]
    assert tb4["pricedBasisRows"] == len(priced) == 60
    assert tb4["planPricedRows"] == len(plan_priced) == 27
    # Frontier recomputed independently on plan cost against the resolution rate.
    expected = {
        row["model"] for row in plan_priced
        if not any(other is not row and other["plan"]["costUsd"] <= row["plan"]["costUsd"]
                   and other["resolutionRatePct"] >= row["resolutionRatePct"]
                   and (other["plan"]["costUsd"] < row["plan"]["costUsd"]
                        or other["resolutionRatePct"] > row["resolutionRatePct"]) for other in plan_priced)
    }
    assert set(tb4["planFrontier"]) == expected
    assert tb4["planFrontierRows"] == len(expected)
    for row in tb4["rows"]:
        assert row["planFrontier"] == (row["model"] in expected)


def test_api_document_and_frontier_count_are_unchanged(tb4, source_rows):
    stripped = [{key: value for key, value in row.items() if key not in ("plan", "planFrontier")} for row in tb4["rows"]]
    assert stripped == source_rows
    # The API frontier count keeps its existing scan over the source rows.
    best, frontier = -float("inf"), 0
    for row in sorted(source_rows, key=lambda item: (item["costUsd"] is None, item["costUsd"] or 0, -item["resolutionRate"])):
        if row["costUsd"] is not None and row["resolutionRate"] > best:
            best, frontier = row["resolutionRate"], frontier + 1
    assert tb4["frontierCount"] == frontier
    assert tb4["rowN"] == len(source_rows) == 63


def test_tb4_page_carries_the_priced_document(bundle):
    page = viewmodel.tb4_page(bundle)
    assert page["tb4Json"] is bundle.tb4
    assert page["tb4Json"]["planPricedRows"] == bundle.tb4["planPricedRows"]


def _tb4_with_rows(rows, scores):
    inputs = viewmodel._load(DATA)
    inputs["tb4"] = {**inputs["tb4"], "rows": rows}
    return viewmodel._tb4(inputs, scores["models"], configurations_from_scores(scores))


def test_unmapped_name_resembling_a_routed_family_stops_the_build(scores, source_rows):
    rows = copy.deepcopy(source_rows)
    rows[0]["baseModel"] = "GPT-6.4 Astra"
    rows[0]["model"] = "GPT-6.4 Astra (max)"
    with pytest.raises(ValueError, match="GPT-6.4 Astra"):
        _tb4_with_rows(rows, scores)


def test_unmapped_name_not_resembling_a_routed_family_is_null(scores, source_rows):
    rows = copy.deepcopy(source_rows)
    rows[0]["baseModel"] = "Zorblax Nine"
    rows[0]["model"] = "Zorblax Nine (max)"
    doc = _tb4_with_rows(rows, scores)
    assert doc["rows"][0]["plan"] is None
    assert doc["rows"][0]["planFrontier"] is False
