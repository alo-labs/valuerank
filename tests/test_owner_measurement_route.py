"""O234: the owner's Ember 1.1 Muse Code Power reading as an admitted concordant report pair."""

from __future__ import annotations

import json

import pytest

from valuerank import plan_routes
from valuerank.paths import DATA
from valuerank.publication import plan_evidence_label
from valuerank.site import evidence


@pytest.fixture(scope="module")
def routes_doc():
    return json.loads((DATA / "plan_cost_routes.json").read_text())


@pytest.fixture(scope="module")
def ember_route(routes_doc):
    matches = [r for r in routes_doc["routes"] if r["id"] == "muse-code-power-muse-ember-1-1-owner-reading"]
    assert len(matches) == 1
    return matches[0]


def test_route_record_numbers(ember_route):
    assert ember_route["modelIds"] == ["muse-ember-1-1"]
    assert ember_route["plan"] == "Muse Code Power"
    assert ember_route["planPriceUsd"] == 50
    assert ember_route["valueMultipleLower"] == pytest.approx(10.92)
    assert ember_route["valueMultiple"] == pytest.approx(11.48)
    assert ember_route["valueMultipleUpper"] == pytest.approx(12.05)
    assert ember_route["identification"] == "set-identified"
    # Monthly = weekly x 52/12 is in the notes, and the mid matches fee x multiple.
    assert ember_route["apiEquivalentUsd"] == pytest.approx(11.48 * 50)
    assert "52/12" in ember_route["notes"]
    assert "O234" in ember_route["planLabel"] or "owner measurement" in ember_route["planLabel"]


def test_route_grades_as_reports_not_assumption_or_diagnostic(ember_route):
    assert plan_routes.evidence_grade(ember_route, "muse-ember-1-1") == "reports"
    # The site grade for an O234 route is estimate (reports), never assumption.
    assert evidence.route_grade(ember_route.get("evidenceClass"), bool(ember_route.get("sameModelAcrossEfforts")), ember_route) == "estimate"
    label = plan_evidence_label(ember_route)
    assert "owner measurement" in label.lower() and "O234" in label


def test_route_evidence_dated_2026_12_17_is_fresh_in_the_window_unflagged_at_the_cutoff_and_flagged_at_an_earlier_one(ember_route, routes_doc):
    from datetime import date

    from valuerank.site import planpricing

    day, window, faults = planpricing.release_context(routes_doc)
    candidates = plan_routes.route_candidates(
        "muse-ember-1-1", "max", routes_doc["routes"], day, window=window, faults=faults,
        families={"muse-ember-1-1": "Muse Ember 1.1"},
    )
    selected = [c for c in candidates if c["route"]["id"] == ember_route["id"]]
    assert selected and selected[0]["grade"] == "reports"
    assert selected[0]["expiry"] == "fresh"
    # The Ember 1.1 evidence is dated 2026-12-17 (sourcePublicationDate): the exact date is pinned. Rule check: O60
    # (value_v3.check_source_clocks) lets material dated after the cutoff stand only if its own last update predates
    # the cutoff's DAY, i.e. strictly `< release_day`; the plan-side flag (plan_routes.plan_cost) fires on `> release_day`.
    # 2026-12-17 < 2026-12-28 satisfies the stricter O60 form, so both are asserted (strict <, inside the report window).
    evidence_date = date.fromisoformat(selected[0]["evidenceDate"])
    assert evidence_date == date(2026, 12, 17)
    assert date.fromisoformat(window["start"]) <= evidence_date < day == date.fromisoformat(window["end"])
    assert not any("dated after" in flag for flag in plan_routes.plan_cost(1000.0, selected[0], day)["flags"])
    # The dated-after-the-cutoff scenario is the same route at the earlier 2026-12-03 cutoff, below.
    fixture_day = date(2026, 12, 3)
    fixture_candidates = plan_routes.route_candidates(
        "muse-ember-1-1", "max", routes_doc["routes"], fixture_day, window=window, faults=faults,
        families={"muse-ember-1-1": "Muse Ember 1.1"},
    )
    fixture_selected = [c for c in fixture_candidates if c["route"]["id"] == ember_route["id"]]
    assert fixture_selected and fixture_selected[0]["grade"] == "reports"
    assert fixture_selected[0]["expiry"] == "fresh"
    assert date.fromisoformat(fixture_selected[0]["evidenceDate"]) > fixture_day
    assert any("dated after the 2026-12-03 cutoff" in flag for flag in planpricing._flags(fixture_selected[0], "muse-ember-1-1", fixture_day, exact=True))
    assert any("owner-admitted evidence dated after the 2026-12-03 cutoff (O234)" in flag for flag in plan_routes.plan_cost(1000.0, fixture_selected[0], fixture_day)["flags"])


def test_meter_denomination_recorded(routes_doc):
    meters = routes_doc["evidencePolicy"]["meterDenominations"]
    assert "Muse Code Power" in meters
    assert meters["Muse Code Power"]["denomination"] in plan_routes.METER_DENOMINATIONS


def test_o234_route_prices_a_muse_ember_1_1_max_plan_row(routes_doc):
    """E4a step 5: the O234 route prices a Muse Ember 1.1 (max) Plan row (selected, not diagnostic)."""

    from datetime import date

    from valuerank.site import planpricing

    day, window, faults = planpricing.release_context(routes_doc)
    candidates = plan_routes.route_candidates(
        "muse-ember-1-1", "max", routes_doc["routes"], day, window=window, faults=faults,
        families={"muse-ember-1-1": "Muse Ember 1.1"},
    )
    selection = plan_routes.favorable_selection(candidates)
    assert selection["selected"] is not None
    assert selection["selected"]["route"]["id"] == "muse-code-power-muse-ember-1-1-owner-reading"
    assert selection["selected"]["grade"] == "reports"
    cost = plan_routes.plan_cost(1000.0, selection["selected"])
    assert cost["costUsd"] is not None and cost["costUsd"] < 1000.0
    # Plan row identity: one row per configuration on its most favorable plan (O219).
    assert selection["selected"]["route"]["plan"] == "Muse Code Power"
