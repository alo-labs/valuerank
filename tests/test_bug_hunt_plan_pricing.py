"""Bug Hunt Plan-basis pricing at site-build time (Advisor points 1-6, 9-10; O234 for Ember 1.1)."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from valuerank import plan_routes
from valuerank.paths import DATA
from valuerank.site import viewmodel
from valuerank.value_v3 import configuration_family, configurations_from_scores


@pytest.fixture(scope="module")
def board():
    return json.loads((DATA / "bug_hunt_board.json").read_text())


@pytest.fixture(scope="module")
def routes_doc():
    return json.loads((DATA / "plan_cost_routes.json").read_text())


@pytest.fixture(scope="module")
def scores():
    return json.loads((DATA / "scores.json").read_text())


@pytest.fixture(scope="module")
def view(board, routes_doc, scores):
    return viewmodel.bug_hunt_view(board, routes_doc, configurations_from_scores(scores))


def by_id(view):
    return {row["id"]: row for row in view["rows"]}


def test_cohort_configs_get_exactly_plans_candidate_multiple_and_route(view, scores, routes_doc):
    """Advisor 2 parity: every cohort config on the board carries plans.json's representative Plan row."""
    representative = {
        item["configurationId"]: item
        for item in scores["v3"]["planRows"] if item.get("representative")
    }
    configurations = {item["id"]: item for item in configurations_from_scores(scores)}
    checked = 0
    for row in view["rows"]:
        plan = row["plan"]
        # A cohort row is one whose board name+effort maps to a cohort configuration (pricing model recorded on the row).
        model_id = (plan or {}).get("modelId")
        if model_id is None or model_id not in configurations:
            continue
        expected = representative.get(model_id)
        if expected is None:
            # Cohort but unranked in ValueRank (no representative Plan row), e.g. GPT-6.3 Astra: the board still
            # prices it from the route registry (O45 common-GPT routes) when a route exists, and null otherwise.
            # Parity is then with the registry's own favourable selection for that configuration.
            from valuerank.site import planpricing

            day, window, faults = planpricing.release_context(routes_doc)
            families = {item["id"]: configuration_family(item) for item in configurations.values()}
            candidates = plan_routes.route_candidates(model_id, configurations[model_id].get("effort"), routes_doc["routes"], day, window=window, faults=faults, families=families)
            registry_selected = plan_routes.favorable_selection(candidates)["selected"]
            if registry_selected is None:
                assert plan is None, row["id"]
            else:
                assert plan["routeId"] == registry_selected["route"]["id"], row["id"]
                assert plan["valueMultiple"] == pytest.approx(plan_routes.comparison_multiple(registry_selected["route"])), row["id"]
            continue
        checked += 1
        # plans.json candidates name the base route; the scores plan row names its #m<n> partition.
        assert plan["routeId"] == expected["routeId"].split("#")[0], row["id"]
        assert plan["valueMultiple"] == pytest.approx(expected["multiple"]), row["id"]
        if row["costUsd"]:
            assert plan["costUsd"] == pytest.approx(row["costUsd"] / expected["multiple"]), row["id"]
    assert checked > 0


def test_viewmodel_candidate_route_matches_bug_hunt_plan_route(view, scores):
    """The same parity seen from plans.json: representative row ids are the Bug Hunt plan routes."""
    representative = {
        item["configurationId"]: item
        for item in scores["v3"]["planRows"] if item.get("representative")
    }
    for row in view["rows"]:
        plan = row.get("plan")
        if plan and plan["modelId"] in representative:
            assert plan["routeId"] == representative[plan["modelId"]]["routeId"].split("#")[0]


def test_non_cohort_models_with_route_records_are_priced(view):
    rows = by_id(view)
    # Sonnet 5.5 (non-cohort) on Claude plans, GPT-5.6 Sol, GPT-6 Astra, Fable 5.1, OpenCode Go routes.
    sonnet = next(r for r in view["rows"] if r["model"] == "Sonnet 5.5" and r["effort"] == "high")
    assert sonnet["plan"] is not None and sonnet["plan"]["costUsd"] == pytest.approx(sonnet["costUsd"] / sonnet["plan"]["valueMultiple"])
    assert sonnet["plan"]["grade"] in {"controlled", "reports", "assumption"}
    assert sonnet["plan"]["planLabel"]
    gpt56 = next(r for r in view["rows"] if r["model"] == "GPT-5.6 Sol" and r["effort"] == "max")
    assert gpt56["plan"] is not None
    astra6 = next(r for r in view["rows"] if r["model"] == "GPT-6 Astra" and r["effort"] == "max")
    assert astra6["plan"] is not None and astra6["plan"]["modelId"] == "gpt-6-astra"
    fable51 = next(r for r in view["rows"] if r["model"] == "Fable 5.1" and r["effort"] == "max")
    assert fable51["plan"] is not None and fable51["plan"]["modelId"] == "claude-fable-5-1"
    argon = next(r for r in view["rows"] if r["model"] == "Gemini 4 Argon")
    assert argon["plan"] is not None and argon["plan"]["routeId"].startswith("opencode-go-")
    deepseek = next(r for r in view["rows"] if r["model"] == "DeepSeek V4.1 Flash 1017" and r["effort"] == "max")
    assert deepseek["plan"] is not None and deepseek["plan"]["valueMultiple"] == pytest.approx(10.0)
    kimi = next(r for r in view["rows"] if r["model"] == "Kimi K3.1 Pro")
    assert kimi["plan"] is not None and kimi["plan"]["modelId"] == "kimi-k3-1-pro"
    mimo = next(r for r in view["rows"] if r["model"] == "MiMo-V2.6-Pro")
    assert mimo["plan"] is not None
    assert rows  # silence linter-style unused


def test_rows_without_a_route_are_null_and_no_sibling_transfer(view):
    rows = view["rows"]
    by_model = {(r["model"], r["effort"]): r for r in rows}
    # No sibling-version transfer (Advisor 6): GPT-6.3 Astra now has its own O45 common-GPT routes (v3.13.0), so
    # it is priced on its own route, never on GPT-6.2's; the route id is the 6.3 route, not a sibling transfer.
    gpt63 = by_model[("GPT-6.3 Astra", "max")]["plan"]
    assert gpt63 is not None and gpt63["routeId"] == "chatgpt-pro500-gpt-6.3-astra-common-gpt-assumption"
    assert gpt63["valueMultiple"] == pytest.approx(10.772)
    assert by_model[("GPT-5.6 Terra", "max")]["plan"] is None
    assert by_model[("Haiku 4.5", "default")]["plan"] is None
    assert by_model[("DeepSeek V4.1 Flash 1214", "max")]["plan"] is None
    assert by_model[("DeepSeek V4.1 Flash", "max")]["plan"] is None
    # Unpriced board rows stay null even when the model has a route.
    for row in rows:
        if not row["costUsd"]:
            assert row["plan"] is None


# Explicit per-effort expectation for every Muse Ember 1.1 board row, read from the committed v3.14.0 data
# (data/plan_cost_routes.json routes muse-code-power-muse-ember-1-1-{owner-reading,high-assumption,xhigh-assumption};
# data/scores.json v3.planRows). The O234 owner-reading route (reports) prices max and every effort without its own
# E372 labelled assumption; high and xhigh take the E372 assumption routes (grade assumption, donor = the owner-reading route).
_OWNER_READING = "muse-code-power-muse-ember-1-1-owner-reading"
_O234 = "owner measurement counted as a concordant report pair (O234)"
_CAPACITY = "observed usage; capacity not established"
_EFFORT_INVARIANT = "effort-invariant allowance (O87/O88)"
EMBER_1_1_EXPECTED = {
    "xhigh": ("muse-ember-1-1-xhigh", "muse-code-power-muse-ember-1-1-xhigh-assumption", "assumption",
              ["owner assumption: owner-named transfer", _CAPACITY]),
    "max": ("muse-ember-1-1", _OWNER_READING, "reports", [_O234, _CAPACITY]),
    "high": ("muse-ember-1-1-high", "muse-code-power-muse-ember-1-1-high-assumption", "assumption",
             ["owner assumption: owner-named transfer", _CAPACITY]),
    "medium": ("muse-ember-1-1", _OWNER_READING, "reports", [_O234, _EFFORT_INVARIANT, _CAPACITY]),
    "low": ("muse-ember-1-1", _OWNER_READING, "reports", [_O234, _EFFORT_INVARIANT, _CAPACITY]),
    "minimal": ("muse-ember-1-1", _OWNER_READING, "reports", [_O234, _EFFORT_INVARIANT, _CAPACITY]),
}


def test_ember_1_1_priced_at_cost_over_lower_bound(view):
    ember = [r for r in view["rows"] if r["model"] == "Muse Ember 1.1"]
    # The board carries exactly these six efforts; a row appearing or disappearing is a data change to re-pin here.
    assert {r["effort"] for r in ember} == set(EMBER_1_1_EXPECTED) and len(ember) == len(EMBER_1_1_EXPECTED)
    for row in ember:
        model_id, route_id, grade, flags = EMBER_1_1_EXPECTED[row["effort"]]
        plan = row["plan"]
        assert plan is not None, row["id"]
        assert plan["modelId"] == model_id, row["id"]
        assert plan["routeId"] == route_id, row["id"]
        assert plan["grade"] == grade, row["id"]
        assert plan["flags"] == flags, row["id"]
        assert plan["valueMultiple"] == pytest.approx(10.92)
        assert plan["costUsd"] == pytest.approx(row["costUsd"] / 10.92)
        if grade == "assumption":
            assert "labelled assumption (donor muse-code-power-muse-ember-1-1-owner-reading, E372)" in plan["planLabel"]
        else:
            assert "(O234)" in plan["planLabel"]


def test_plan_frontier_and_counts(view, board):
    priced = [r for r in view["rows"] if (r["costUsd"] or 0) > 0]
    plan_priced = [r for r in priced if r["plan"] is not None]
    assert view["planPricedRows"] == len(plan_priced)
    assert view["liveRows"] == board["liveRows"]
    # Frontier recomputed independently on plan cost.
    expected = {
        r["id"] for r in plan_priced
        if not any(o is not r and o["plan"]["costUsd"] <= r["plan"]["costUsd"] and o["total"] >= r["total"]
                   and (o["plan"]["costUsd"] < r["plan"]["costUsd"] or o["total"] > r["total"]) for o in plan_priced)
    }
    assert set(view["planFrontier"]) == expected
    assert view["planFrontierRows"] == len(expected)
    for row in view["rows"]:
        assert row["planFrontier"] == (row["id"] in expected)
    # API frontier is untouched.
    assert [r["frontier"] for r in view["rows"]] == [r["frontier"] for r in board["rows"]]


def test_flags_publish_grade_basis_and_effort_invariance(view):
    # Fable 5.2 at low has no cohort config or exact route: priced at model level, flagged effort-invariant.
    low = next(r for r in view["rows"] if r["model"] == "Fable 5.2" and r["effort"] == "low")
    assert low["plan"] is not None
    assert any("effort-invariant" in flag for flag in low["plan"]["flags"])
    # Assumption-graded rows say so.
    assumption_rows = [r for r in view["rows"] if r["plan"] and r["plan"]["grade"] == "assumption"]
    assert assumption_rows
    assert all(any("assumption" in flag or "transfer" in flag or "ceiling" in flag or "dollar limit" in flag
                   for flag in r["plan"]["flags"]) for r in assumption_rows)


def test_unmapped_name_resembling_a_routed_family_stops_the_build(board, routes_doc, scores):
    doctored = json.loads(json.dumps(board))
    doctored["rows"][0]["model"] = "GPT-6.4 Astra"
    doctored["rows"][0]["id"] = "GPT-6.4 Astra (max effort) - mean of 3"
    with pytest.raises(ValueError, match="GPT-6.4 Astra"):
        viewmodel.bug_hunt_view(doctored, routes_doc, configurations_from_scores(scores))


def test_unmapped_name_not_resembling_a_routed_family_is_null(board, routes_doc, scores):
    doctored = json.loads(json.dumps(board))
    doctored["rows"][0]["model"] = "Zorblax Nine"
    doctored["rows"][0]["id"] = "Zorblax Nine (max effort) - mean of 3"
    result = viewmodel.bug_hunt_view(doctored, routes_doc, configurations_from_scores(scores))
    assert result["rows"][0]["plan"] is None


def test_unsuffixed_cohort_ids_keep_their_real_effort(view):
    # claude-haiku-5-5 is xhigh and gemini-4-neon is xhigh (Advisor 4): board xhigh rows map to the cohort configs.
    haiku = next(r for r in view["rows"] if r["model"] == "Haiku 5.5" and r["effort"] == "xhigh")
    assert haiku["plan"]["modelId"] == "claude-haiku-5-5"
    neon = next(r for r in view["rows"] if r["model"] == "Gemini 4 Neon" and r["effort"] == "xhigh")
    assert neon["plan"]["modelId"] == "gemini-4-neon"
    # MiMo-V2.6-Pro takes its high/effort-invariant pricing (AA config is high, O54; board records enabled/default).
    mimo = next(r for r in view["rows"] if r["model"] == "MiMo-V2.6-Pro" and r["effort"] == "enabled")
    assert mimo["plan"]["modelId"] == "mimo-v2-6-pro"


def test_release_context_mirrors_value_v3_window_and_faults(routes_doc):
    from valuerank.site import planpricing

    day, window, faults = planpricing.release_context(routes_doc)
    policy = routes_doc["evidencePolicy"]
    assert day.isoformat() == policy["reportingWindow"]["end"]
    assert window == policy["reportingWindow"]
    assert faults == policy["reportEligibilityProfile"]["accountingFaultDays"]


def test_scaled_tier_route_is_labelled_scaled(routes_doc, scores):
    """O232: a scaled Muse Code tier route (if one is ever recorded) carries the scaled flag."""
    doc = json.loads(json.dumps(routes_doc))
    base = next(r for r in doc["routes"] if r["id"] == "muse-code-power-muse-ember-1-1-owner-reading")
    scaled = {**base, "id": "muse-code-maximum-muse-ember-1-1-scaled",
              "plan": "Muse Code Maximum", "planPriceUsd": 200, "scaledFromRouteId": base["id"],
              "ownerMeasurementReportPair": False, "valueMultipleKind": "user_assumption",
              "evidenceClass": "user_assumption"}
    doc["routes"].append(scaled)
    board = {"rows": [{"id": "Muse Ember 1.1 (max effort, Muse Code, Meta API) - mean of 5", "model": "Muse Ember 1.1",
                       "vendor": "Meta", "harness": "Muse Code", "effort": "max", "nRuns": 5, "date": "2026-12-17",
                       "local": False, "planted": 34.8, "unplanted": 71.2, "total": 106.0, "costUsd": 0.54,
                       "costKind": "list", "rank": 1, "plantedRank": 1, "frontier": False}]}
    # The scaled Maximum route ties Power's multiple but is an assumption, so Power still wins; force the
    # scaled route to win by giving it the largest multiple.
    scaled["valueMultiple"] = scaled["valueMultipleUpper"] = 99.0
    scaled["valueMultipleLower"] = 99.0
    result = viewmodel.bug_hunt_view(board, doc, configurations_from_scores(scores))
    plan = result["rows"][0]["plan"]
    assert plan["routeId"] == scaled["id"]
    assert any("scaled" in flag and "O232" in flag for flag in plan["flags"])
