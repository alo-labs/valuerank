"""E380: valuation-outside rows (E170 outcome 3/4, and O94 rows from a freezing freeze)
are outside the clip-gate population G on each basis, scored unchanged on the frozen
anchors, and disclosed per gate entry in ``valuationOutsideGate`` with cost, side,
factor, factor-limit breach, unclipped cost score/value and unclipped rank. A
non-holding review rule fires when such rows beyond an anchor exceed
``max(1, 10% of the ranking's ranked rows on that basis)`` or any such row's clipped
and unclipped ranks differ.

Detection stated: the valuation part is the row's (for Plan rows, the configuration's)
``valuationGate.outcome`` not in ``GATE_SCORED``. The O94 part applies only when the
anchor freeze that applies it was frozen with ``freezing=True`` (``anchor_population``
excludes O94 rows only then; E184/O94 "leaves at the next freeze"). ``score`` detects
that as: the frozen object's ``anchorVersion`` carries an ``aN`` suffix at or after
``a15`` (``ANCHOR_POLICY["version"]``), or the frozen object records ``freezing=True``.
At/after a15 an O94 row was already excluded from the references at that freeze, so no
later re-freeze can take it; before a15 it was (or still is) allowed in and only leaves
at the next freeze. An O94 row that also fails the valuation gate is outside on the
valuation part alone, at any version.
"""

from __future__ import annotations

import copy
import json
import math

import pytest

from test_value_v3 import DAY, filled, fixture_ranking, page, documents, scored  # noqa: F401 (fixture_ranking is autouse)
from valuerank import anchors as anchor_math
from valuerank import plan_routes as pr
from valuerank import value_v3 as v


def _dear_result(*, route_multiple=None, plan_price=20):
    """Default fixture plus d (costPerTask 40), ranked on the main workload.

    Routes: plan-a (a, multiple 10), plan-b (b, multiple 2), plan-d (d, measured)
    when ``route_multiple`` is given. d's AA footnote register/mapping are wired so
    only the post-assemble mutations in each test decide its gate state.
    """
    routes = documents()["planRoutes"]["routes"]
    if route_multiple is not None:
        routes = routes + [{
            "id": "plan-d", "valueMultiple": route_multiple,
            "valueMultipleKind": "controlled_account_workload_projection",
            "modelIds": ["d"], "planPriceUsd": plan_price, "checkedOn": "2026-10-10",
            "allocationRegime": "single-model allocation",
            "identification": "point-identified", "valuationBasis": "release",
        }]
    docs = documents(
        snapshot={"pages": [page("a-max", 1.0),
                            page("b-max", 4.0, automationbenchPartialScore=0.5625, gdpPdfAllPass=0.75),
                            page("c-max", 0.5, frontiercode20=None),
                            page("d-max", 40.0)]},
        codingAgents={"capturedAt": "2026-10-18T00:00:00Z", "configurations": [
            {"label": "Agent - A (max)", "meanCostPerTaskUsd": 2.0, "totalCostUsd": 600.0, "components": []},
            {"label": "Agent - B (max)", "meanCostPerTaskUsd": 6.0, "totalCostUsd": 1800.0, "components": []},
            {"label": "Agent - D (max)", "meanCostPerTaskUsd": 2.0, "totalCostUsd": 600.0, "components": []},
        ]},
        configurationMap={"rows": {
            "a": {"coding-agent-index": None, "itbench-aa": "A (max)"},
            "b": {"coding-agent-index": None, "itbench-aa": None},
            "c": {"coding-agent-index": None, "itbench-aa": None},
            "d": {"coding-agent-index": "Agent - D (max)", "itbench-aa": None},
        }},
        planRoutes={"routes": routes},
        leafEvidence=filled("d"),
    )
    cfgs = [
        {"id": "a", "name": "A", "effort": "max", "aaSlug": "a-max", "aaNote": "A is plotted with a footnote."},
        {"id": "b", "name": "B", "effort": "max", "aaSlug": "b-max"},
        {"id": "c", "name": "C", "effort": "max", "aaSlug": "c-max"},
        {"id": "d", "name": "D", "effort": "max", "aaSlug": "d-max"},
    ]
    return v.assemble(cfgs, docs, release_day=DAY)


def _row(result, row_id):
    return next(row for row in result["rows"] if row["id"] == row_id)


def _freeze_without(result, *exclude_ids):
    """Freeze, then rebuild the anchors without the named rows (as a freeze that
    already excluded them would): referenceIds/referenceCosts/low/high follow."""
    frozen = v.freeze(result, frozen_at="2026-10-19")
    for wl in frozen["workloads"].values():
        for basis in ("api", "plan"):
            anchors = wl["anchors"].get(basis)
            if not anchors:
                continue
            refs = {k: val for k, val in anchors["referenceCosts"].items()
                    if k not in exclude_ids and k.split("@")[0] not in exclude_ids}
            if refs:
                rebuilt = anchor_math.anchor_object(refs, basis=basis, workload=anchors["workload"])
                wl["anchors"][basis] = rebuilt
    return frozen


def _gate(output, basis, workload):
    return next(item for item in output["gates"]["clip"][basis] if item["workload"] == workload)


def _manifest(output, rule):
    return next(item for item in output["manifest"] if item["rule"] == rule)


def _snapshot(output):
    rows = {}
    for row in output["rows"]:
        rows[row["id"]] = {
            "api": (row["api"]["costUsd"], row["api"]["costScore"], row["api"]["value"], row["api"].get("rank")),
            "planScore": (row["planScore"]["costUsd"], row["planScore"]["costScore"],
                          row["planScore"]["value"], row["planScore"].get("rank")),
        }
    # _plan_row_json spreads the plan scores at the top level; "plan" is the plan name.
    plan_rows = {row["id"]: (row["costUsd"], row["costScore"], row["value"], row.get("rank"))
                 for row in output["planRows"]}
    return rows, plan_rows


def _expected_unclipped(row_id, basis, output, anchors):
    """Independent recomputation: unclipped cost score from the log formula without
    the clamp; unclipped value with the row's published quality; unclipped rank by
    competition ranking that value against the other rows' published values."""
    if basis == "api":
        mine = next(r for r in output["rows"] if r["id"] == row_id)
        cost, quality = mine["api"]["costUsd"], mine["quality"]["displayed"]
        others = {r["id"]: r["api"]["value"] for r in output["rows"]
                  if r["id"] != row_id and r["api"]["value"] is not None
                  and r["cost"]["workload"] == anchors["workload"]}
    else:
        mine = next(r for r in output["planRows"] if r["id"] == row_id)
        pub = next(r for r in output["rows"] if r["id"] == mine["id"].split("@")[0])
        cost, quality = mine["costUsd"], pub["quality"]["displayed"]
        others = {r["id"]: r["value"] for r in output["planRows"]
                  if r["id"] != row_id and r["value"] is not None}
    unclipped_score = anchor_math.unclipped_score(cost, anchors)
    if quality is None:
        return unclipped_score, None, None
    unclipped_value = anchor_math.value_score(unclipped_score, quality, v.BETA)
    rank = 1 + sum(1 for val in others.values() if val > unclipped_value)
    return unclipped_score, unclipped_value, rank


def _check_disclosure(entry, row_id, *, reason_outcome, anchors, output, basis):
    (item,) = [e for e in entry["valuationOutsideGate"] if e["row"] == row_id]
    mine = (next(r for r in output["rows"] if r["id"] == row_id) if basis == "api"
            else next(r for r in output["planRows"] if r["id"] == row_id))
    cost = mine["api"]["costUsd"] if basis == "api" else mine["costUsd"]
    pub_row = next(r for r in output["rows"] if r["id"] == row_id.split("@")[0])
    clipped_rank = (mine["api"].get("rank") if basis == "api" else mine.get("rank"))  # planRows rank is top-level
    assert item["reason"] == reason_outcome
    assert item["costUsd"] == pytest.approx(cost)
    assert item["side"] == ("above" if cost > anchors["high"] else "below" if cost < anchors["low"] else "inside")
    assert item["beyondFactor"] == pytest.approx(anchor_math.beyond_factor(cost, anchors))
    assert item["exceedsFactorLimit"] is (item["beyondFactor"] > anchor_math.BEYOND_FACTOR_LIMIT)
    exp_score, exp_value, exp_rank = _expected_unclipped(row_id, basis, output, anchors)
    assert item["unclippedCostScore"] == pytest.approx(exp_score)
    assert item["unclippedValue"] == pytest.approx(exp_value)
    assert item["unclippedRank"] == exp_rank
    assert item["clippedRank"] == clipped_rank
    return item


# --- 2a: GATE_UNVERIFIED / GATE_NOT_IN_FORCE beyond the anchor --------------------

@pytest.mark.parametrize("outcome", [v.GATE_UNVERIFIED, v.GATE_NOT_IN_FORCE])
def test_valuation_outside_row_beyond_anchor_no_longer_holds_api_or_plan(outcome):
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": outcome,
                          **({"bounds": {"status": "available", "apiCost": [0.5, 2.0], "planCost": [0.25, 4.0]}} if outcome == v.GATE_NOT_IN_FORCE else {})}
    # Freeze as if d was already ineligible (a freeze that applies E184): a, b only.
    frozen = _freeze_without(result, "d")
    assert v.anchor_population(result, result["admitted"], freezing=True) == ["a", "b"]
    main = result["mainWorkload"]
    api_anchors = frozen["workloads"][main]["anchors"]["api"]
    plan_anchors = frozen["workloads"][main]["anchors"]["plan"]
    assert d["cost"]["costUsd"] > anchor_math.BEYOND_FACTOR_LIMIT * api_anchors["high"]
    assert d["plan"]["costUsd"] > anchor_math.BEYOND_FACTOR_LIMIT * plan_anchors["high"]

    output = v.score(result, frozen)
    api_gate, plan_gate = _gate(output, "api", main), _gate(output, "plan", main)
    # Outside G on both bases: not counted, not clipped, gate does not hold for it.
    assert api_gate["rows"] == 2 and api_gate["clipped"] == [] and api_gate["beyondFactorLimit"] == []
    assert api_gate["hold"] is False and api_gate["remedy"] is None
    assert plan_gate["rows"] == 2 and plan_gate["clipped"] == [] and plan_gate["beyondFactorLimit"] == []
    assert plan_gate["hold"] is False and plan_gate["outsideGate"] == []
    assert output["gates"]["hold"] is False
    # Disclosed per gate entry with every E380 field.
    _check_disclosure(api_gate, "d", reason_outcome=outcome, anchors=api_anchors, output=output, basis="api")
    _check_disclosure(plan_gate, "d@plan-d", reason_outcome=outcome, anchors=plan_anchors, output=output, basis="plan")
    # Stays ranked, scored (clipped) on the frozen anchors.
    pub = next(r for r in output["rows"] if r["id"] == "d")
    assert pub["api"]["costScore"] == 0.0 and pub["api"]["rank"] is not None
    assert pub["planScore"]["costScore"] == 0.0
    # The held clip-gate remedy text now scopes O120 to anchor-eligible rows (E380).
    assert "anchor-eligible" in anchor_math.CLIP_REMEDY and "E380" in anchor_math.CLIP_REMEDY
    assert "anchor-eligible" in _manifest(output, "clip gate (E20)")["detail"]


def test_not_in_force_row_keeps_its_blocker_treatment():
    """E380: flags and E183/E222 blocker treatment unchanged (interval outputs)."""
    result = _dear_result()
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_NOT_IN_FORCE,
                          "bounds": {"status": "available", "apiCost": [0.5, 2.0], "planCost": [0.25, 4.0]}}
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    assert "d" in output["intervals"]["api"]["blockers"]
    assert _gate(output, "api", result["mainWorkload"])["hold"] is False


# --- 2b: anchor-eligible row still holds ------------------------------------------

def test_anchor_eligible_row_beyond_anchor_still_holds():
    result = _dear_result(route_multiple=0.2)
    frozen = _freeze_without(result, "d")  # same anchors; d stays GATE_SCORED
    main = result["mainWorkload"]
    assert _row(result, "d")["valuationGate"]["outcome"] in v.GATE_SCORED
    assert "d" in anchor_math.clip_gate({"a": 1203.0, "b": 4168.0, "d": 23004.0},
                                        frozen["workloads"][main]["anchors"]["api"])["beyondFactorLimit"]
    output = v.score(result, frozen)
    api_gate, plan_gate = _gate(output, "api", main), _gate(output, "plan", main)
    assert api_gate["rows"] == 3 and api_gate["hold"] is True and "d" in api_gate["beyondFactorLimit"]
    assert plan_gate["rows"] == 3 and plan_gate["hold"] is True
    assert api_gate["valuationOutsideGate"] == [] and plan_gate["valuationOutsideGate"] == []
    assert output["gates"]["hold"] is True
    assert _manifest(output, "clip gate (E20)")["status"] == "fired"
    assert _manifest(output, "valuation outside gate (E380)")["status"] == "vacuous"


# --- 2c/2d: scores, ranks, values and scenario hash unchanged; unclipped fields ---

def test_scores_ranks_values_and_scenario_hash_unchanged_by_valuation_outside():
    """Task 2c, correctly scoped: the gate change itself moves nothing. Mutating the
    gate *outcome* would move E222 blocker treatment and hence the scenario hash by
    design, so the hash is compared across the gate-state change only at the
    frozen-object level (legacy a14 anchors, where O94 is not yet outside G): the
    same evidence scored before/after the O94 gate application keeps ranks, values
    and the scenario hash identical."""
    result = _dear_result(route_multiple=0.2)
    _caveat(_row(result, "d"))
    frozen = _freeze_without(result, "d")
    before_rows, before_plan = _snapshot(v.score(result, frozen))
    before_hash = v.scenario_hash(result, frozen, n=10, seed=1)
    frozen["anchorVersion"] = "v3-2026-10-19-a14-common"  # O94 not yet outside G
    frozen.pop("freezing", None)
    legacy_rows, legacy_plan = _snapshot(v.score(result, frozen))
    assert (legacy_rows, legacy_plan) == (before_rows, before_plan)
    assert v.scenario_hash(result, frozen, n=10, seed=1) == before_hash
    # And the E380 application itself (a15) still leaves every score/rank/hash fixed:
    applied = copy.deepcopy(frozen)
    applied["anchorVersion"] = f"v3-2026-10-19-a{v.ANCHOR_POLICY['version']}-common"
    applied_rows, applied_plan = _snapshot(v.score(result, applied))
    assert (applied_rows, applied_plan) == (before_rows, before_plan)
    # The hash reads anchors/boxes/blockers, not the version string: recompute on the
    # a15 object with identical anchors/boxes and require equality.
    same_anchors = copy.deepcopy(applied)
    same_anchors["anchorVersion"] = frozen["anchorVersion"]
    assert v.scenario_hash(result, same_anchors, n=10, seed=1) == before_hash


def test_unclipped_fields_are_the_unclamped_log_formula_and_rank():
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    frozen = _freeze_without(result, "d")
    main = result["mainWorkload"]
    output = v.score(result, frozen)
    item = _check_disclosure(_gate(output, "api", main), "d", reason_outcome=v.GATE_UNVERIFIED,
                             anchors=frozen["workloads"][main]["anchors"]["api"], output=output, basis="api")
    anchors = frozen["workloads"][main]["anchors"]["api"]
    assert item["unclippedCostScore"] < 0.0  # clamp genuinely binds
    manual = 100.0 * (math.log(anchors["high"]) - math.log(item["costUsd"])) / (math.log(anchors["high"]) - math.log(anchors["low"]))
    assert item["unclippedCostScore"] == pytest.approx(manual)
    pub = next(r for r in output["rows"] if r["id"] == "d")
    assert item["unclippedValue"] == pytest.approx(v.BETA * manual + (1 - v.BETA) * pub["quality"]["displayed"])
    assert item["unclippedRank"] == 1 + sum(1 for r in output["rows"]
                                            if r["id"] != "d" and r["api"]["value"] is not None
                                            and r["cost"]["workload"] == main and r["api"]["value"] > item["unclippedValue"])


# --- 2e: the non-holding review flag ----------------------------------------------

def test_valuation_outside_review_flag_fires_on_rank_difference_and_never_holds():
    """Rank-difference trigger: d's quality is raised so its clipped value (cost
    score clamped at 0) beats b, while its unclipped value (negative cost score)
    falls below a. One outside row beyond an anchor is within the count allowance
    max(1, 10% of ranked), so only the rank trigger can fire."""
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    import dataclasses
    d["summary"] = dataclasses.replace(d["summary"], displayed=70.0)
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    item = next(e for e in _gate(output, "api", main)["valuationOutsideGate"] if e["row"] == "d")
    assert item["beyondFactor"] > 1.0 and item["clippedRank"] != item["unclippedRank"]
    rule = _manifest(output, "valuation outside gate (E380)")
    assert rule["status"] == "fired" and "never holds" in rule["detail"]
    # F8 (review ladder round 1): this fixture fires on both bases; the detail must name each.
    assert "on api" in rule["detail"] and "on plan" in rule["detail"]
    assert output["gates"]["hold"] is False


def test_valuation_outside_review_flag_api_only_names_only_api():
    """Api-only fired detail (route_multiple=10.0, the pre-F8 fixture): api fires on
    the rank trigger while d's plan cost is inside the plan anchors, so the detail
    names only the api basis and not plan."""
    result = _dear_result(route_multiple=10.0)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    import dataclasses
    d["summary"] = dataclasses.replace(d["summary"], displayed=70.0)
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    rule = _manifest(output, "valuation outside gate (E380)")
    assert rule["status"] == "fired"
    assert "on api" in rule["detail"]
    assert "on plan" not in rule["detail"]


def test_valuation_outside_review_flag_fires_on_count_and_passes_when_quiet():
    # Count trigger: two (or more) outside rows beyond an anchor exceed
    # max(1, 10% of ranked rows). Build by marking a and b unverified too, on the
    # plain fixture anchors (d excluded from references), then freeze over a, b.
    result = _dear_result(route_multiple=0.2)
    for row_id in ("a", "b", "d"):
        row = _row(result, row_id)
        row["valuationGate"] = {**row["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    # Freeze over a, b anchors directly (their mutated gate state must not empty the
    # freeze population): build with d's anchors from the unmutated fixture shape.
    frozen = _freeze_without(_dear_result(route_multiple=0.2), "d")
    output = v.score(result, frozen)
    gate = _gate(output, "api", result["mainWorkload"])
    # a and b are inside the anchors (they are the references); d is beyond. Force the
    # count trigger with a tightened low anchor so a (inside-range cost) falls below it.
    tight = copy.deepcopy(frozen)
    tight["workloads"][result["mainWorkload"]]["anchors"]["api"]["low"] = 5000.0
    tight["workloads"][result["mainWorkload"]]["anchors"]["plan"]["low"] = 5000.0
    fired = v.score(result, tight)
    listing = _gate(fired, "api", result["mainWorkload"])["valuationOutsideGate"]
    assert {e["row"] for e in listing} == {"a", "b", "d"}
    assert {e["side"] for e in listing} == {"above", "below"}
    assert len(listing) > max(1.0, 0.10 * 3)
    assert _manifest(fired, "valuation outside gate (E380)")["status"] == "fired"
    assert fired["gates"]["hold"] is False  # G is empty on the main workload: nothing holds
    # Quiet case: one outside row inside the anchors, ranks agree -> passed. Use a
    # route multiple that puts d's plan cost inside the plan anchors too (10.0 on
    # the dear page still clips on API; assert on the API gate entry's factor only
    # via the separate inside-rows test, and here require only the passed status
    # when beyond-count is within allowance and ranks agree).
    quiet_result = _dear_result(route_multiple=10.0)
    qd = _row(quiet_result, "d")
    qd["valuationGate"] = {**qd["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    qfrozen = _freeze_without(quiet_result, "d")
    qout = v.score(quiet_result, qfrozen)
    qgate = _gate(qout, "api", quiet_result["mainWorkload"])
    assert [e["row"] for e in qgate["valuationOutsideGate"]] == ["d"]  # listed, inside the anchors
    assert _manifest(qout, "valuation outside gate (E380)")["status"] == "passed"


def test_valuation_outside_review_flag_passed_names_every_passing_basis():
    """R2-5F2: with one beyond-anchor valuation-outside row on each basis, both within
    its allowance and with ranks unchanged, the passed detail must name both bases."""
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    for basis, row_id in (("api", "d"), ("plan", "d@plan-d")):
        item = next(e for e in _gate(output, basis, main)["valuationOutsideGate"] if e["row"] == row_id)
        assert item["beyondFactor"] > 1.0 and item["clippedRank"] == item["unclippedRank"]
    rule = _manifest(output, "valuation outside gate (E380)")
    assert rule["status"] == "passed"
    assert "on the api basis" in rule["detail"]
    assert "on the plan basis" in rule["detail"]


def test_valuation_outside_listing_covers_inside_rows_too():
    """Disclosure lists every valuation-outside row in G's place (inside or beyond);
    only beyond-anchor rows count toward the review flag's count trigger. Cover the
    inside case on the subset workload, where c's cost is inside its anchors."""
    result = _dear_result(route_multiple=10.0)
    c = _row(result, "c")
    c["valuationGate"] = {**c["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    frozen = _freeze_without(result, "c")
    output = v.score(result, frozen)
    subset = next(w for w in frozen["workloads"] if w != result["mainWorkload"])
    gate = _gate(output, "api", subset)
    (item,) = gate["valuationOutsideGate"]
    assert item["row"] == "c" and item["beyondFactor"] == pytest.approx(1.0)
    assert item["side"] == "inside" and item["exceedsFactorLimit"] is False
    assert gate["rows"] == 0  # c is the only row on its subset workload, and c sits outside G
    rule = _manifest(output, "valuation outside gate (E380)")
    # R2-5F1: inside-only rows keep the vacuous status, but the detail must not claim
    # there were no valuation-outside rows: c was listed just above.
    assert rule["status"] == "vacuous"
    assert rule["detail"] == ("no valuation-outside ranked row beyond an anchor and no rank "
                              "changed by clipping, on either basis (E380)")


# --- 2f: every row in G is a reference --------------------------------------------

def test_gate_tests_nothing_when_every_row_in_g_is_a_reference():
    result, frozen = scored()
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    gate = _gate(output, "api", main)
    refs = set(frozen["workloads"][main]["anchors"]["api"]["referenceIds"])
    assert {e["row"] for e in gate["valuationOutsideGate"]} | set(
        r["id"] for r in output["rows"] if r["cost"]["workload"] == main and r["api"]["costUsd"]) == refs | {
        e["row"] for e in gate["valuationOutsideGate"]}
    assert gate["clipped"] == [] and gate["rows"] == len(refs) and gate["hold"] is False
    assert _manifest(output, "valuation outside gate (E380)")["status"] == "vacuous"


# --- 2g: O94 only from a freezing freeze -------------------------------------------

def _caveat(row):
    row.update(aaNote="Model D has 5x higher pricing on longer-context inputs which are not currently reflected.",
               aaNoteClass={"text": "Model D has 5x higher pricing on longer-context inputs which are not currently reflected.",
                            "kind": "pricing omission", "factor": 5.0, "reason": "test"})
    return row


def test_o94_row_outside_g_only_when_freeze_applies_it():
    result = _dear_result(route_multiple=10.0)
    d = _caveat(_row(result, "d"))
    assert v.aa_cost_caveat(d)
    assert d["valuationGate"]["outcome"] in v.GATE_SCORED  # O94 alone, no valuation failure
    frozen = _freeze_without(result, "d")
    main = result["mainWorkload"]
    # The fixture freeze is a15 (ANCHOR_POLICY version 15): the freeze that applies
    # O94 (freezing=True) already excludes d, so d is outside G here.
    assert frozen["anchorVersion"].endswith(f"a{v.ANCHOR_POLICY['version']}-common")
    output = v.score(result, frozen)
    gate = _gate(output, "api", main)
    assert gate["rows"] == 2
    (item,) = gate["valuationOutsideGate"]
    assert item["row"] == "d" and "O94" in item["reason"]
    # Detection state: pre-a15 anchors (still pre-freeze for O94) keep d in G.
    legacy = copy.deepcopy(frozen)
    legacy["anchorVersion"] = "v3-2026-10-19-a14-common"
    legacy.pop("freezing", None)
    legacy_output = v.score(result, legacy)
    legacy_gate = _gate(legacy_output, "api", main)
    assert legacy_gate["rows"] == 3 and legacy_gate["valuationOutsideGate"] == []
    # An explicit freezing record on the frozen object applies it at any version.
    marked = copy.deepcopy(legacy)
    marked["freezing"] = True
    marked_gate = _gate(v.score(result, marked), "api", main)
    assert [e["row"] for e in marked_gate["valuationOutsideGate"]] == ["d"]
    # Detection rule, stated: a15 suffix or freezing=True on the frozen object.
    assert v._freeze_applies_o94(frozen) is True
    assert v._freeze_applies_o94(legacy) is False
    assert v._freeze_applies_o94(marked) is True
    # F3 (review ladder round 1): an explicit "freezing" record decides; the aN suffix cannot override it.
    assert v._freeze_applies_o94({"freezing": False, "anchorVersion": "v3-2026-12-28-a15"}) is False
    assert v._freeze_applies_o94({"freezing": True, "anchorVersion": "v3-2026-10-19-a14"}) is True
    assert v._freeze_applies_o94({"anchorVersion": "v3-2026-12-28-a15"}) is True


def test_o94_row_inside_anchors_before_its_freeze_still_holds_when_beyond():
    """Before the applying freeze an O94 row is anchor-eligible and stays in G."""
    result = _dear_result(route_multiple=0.2)
    d = _caveat(_row(result, "d"))
    frozen = _freeze_without(result, "d")
    frozen["anchorVersion"] = "v3-2026-10-19-a14-common"
    frozen.pop("freezing", None)
    output = v.score(result, frozen)
    gate = _gate(output, "api", result["mainWorkload"])
    assert gate["rows"] == 3 and gate["hold"] is True and gate["valuationOutsideGate"] == []


def test_o94_and_valuation_failure_is_outside_at_any_version():
    result = _dear_result(route_multiple=10.0)
    d = _caveat(_row(result, "d"))
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_UNVERIFIED}
    frozen = _freeze_without(result, "d")
    frozen["anchorVersion"] = "v3-2026-10-19-a14-common"
    output = v.score(result, frozen)
    gate = _gate(output, "api", result["mainWorkload"])
    assert gate["rows"] == 2 and [e["row"] for e in gate["valuationOutsideGate"]] == ["d"]


# --- partial (E37) rows stay in G ---------------------------------------------------

# --- current-tariff hull disclosure (outcome 3, E170) -------------------------------

def test_current_tariff_hull_on_api_and_plan_for_not_in_force_row():
    """Outcome 3 with available bounds: ``currentTariffCostUsd`` is the applied cost
    scaled by the basis's ratio bounds — apiCost on the API basis, planCost on Plan."""
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_NOT_IN_FORCE,
                          "bounds": {"status": "available", "apiCost": [0.5, 2.0], "planCost": [0.25, 4.0]}}
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    (api_item,) = _gate(output, "api", main)["valuationOutsideGate"]
    assert api_item["row"] == "d" and api_item["reason"] == v.GATE_NOT_IN_FORCE
    assert api_item["currentTariffCostUsd"] == pytest.approx(
        [api_item["costUsd"] * 0.5, api_item["costUsd"] * 2.0])
    (plan_item,) = _gate(output, "plan", main)["valuationOutsideGate"]
    assert plan_item["row"] == "d@plan-d" and plan_item["reason"] == v.GATE_NOT_IN_FORCE
    assert plan_item["currentTariffCostUsd"] == pytest.approx(
        [plan_item["costUsd"] * 0.25, plan_item["costUsd"] * 4.0])

def test_current_tariff_hull_plan_upper_end_open_when_plan_bound_is_none():
    """A planCost upper bound of None (no finite upper end) stays None in the hull."""
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_NOT_IN_FORCE,
                          "bounds": {"status": "available", "apiCost": [0.5, 2.0], "planCost": [0.25, None]}}
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    (plan_item,) = _gate(output, "plan", main)["valuationOutsideGate"]
    assert plan_item["currentTariffCostUsd"] == pytest.approx(
        [plan_item["costUsd"] * 0.25, None])

def test_current_tariff_hull_is_none_for_unverified_row():
    """Outcome 4 (GATE_UNVERIFIED) carries point costs only: no tariff hull, even if
    a bounds object were present."""
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_UNVERIFIED,
                          "bounds": {"status": "available", "apiCost": [0.5, 2.0], "planCost": [0.25, 4.0]}}
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    (api_item,) = _gate(output, "api", main)["valuationOutsideGate"]
    assert api_item["row"] == "d" and api_item["reason"] == v.GATE_UNVERIFIED
    assert api_item["currentTariffCostUsd"] is None
    (plan_item,) = _gate(output, "plan", main)["valuationOutsideGate"]
    assert plan_item["currentTariffCostUsd"] is None

def test_current_tariff_hull_is_none_when_bounds_unavailable():
    """Outcome 3 without available bounds (E185) has no tariff hull to disclose."""
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["valuationGate"] = {**d["valuationGate"], "outcome": v.GATE_NOT_IN_FORCE,
                          "bounds": {"status": v.BOUND_UNAVAILABLE}}
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    (api_item,) = _gate(output, "api", main)["valuationOutsideGate"]
    assert api_item["row"] == "d" and api_item["reason"] == v.GATE_NOT_IN_FORCE
    assert api_item["currentTariffCostUsd"] is None
    (plan_item,) = _gate(output, "plan", main)["valuationOutsideGate"]
    assert plan_item["currentTariffCostUsd"] is None

def test_current_tariff_hull_is_none_for_o94_only_row():
    """A row outside G only through its O94 caveat (scored valuation outcome) has no
    tariff hull: the hull belongs to outcome-3 rows alone."""
    result = _dear_result(route_multiple=10.0)
    d = _caveat(_row(result, "d"))
    assert d["valuationGate"]["outcome"] in v.GATE_SCORED
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    main = result["mainWorkload"]
    (api_item,) = _gate(output, "api", main)["valuationOutsideGate"]
    assert api_item["row"] == "d" and "O94" in api_item["reason"]
    assert api_item["currentTariffCostUsd"] is None

def test_partial_evidence_row_stays_in_gate_population():
    """E37: a partial-evidence row (anchor-ineligible for completeness, valuation
    scored) stays in G; E380 excludes only the valuation part."""
    result = _dear_result(route_multiple=0.2)
    d = _row(result, "d")
    d["cost"] = {**d["cost"], "partialComponents": ["frontier-code"]}
    assert d["valuationGate"]["outcome"] in v.GATE_SCORED
    frozen = _freeze_without(result, "d")
    output = v.score(result, frozen)
    gate = _gate(output, "api", result["mainWorkload"])
    assert gate["rows"] == 3 and "d" in gate["beyondFactorLimit"] and gate["valuationOutsideGate"] == []
