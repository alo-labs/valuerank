"""O235: Claude plan allowances from Wokey's gateway medians, corroborated by the owner's own measurement.

Every Claude configuration's Plan-basis Value Multiple comes from one of three owner-admitted Wokey routes (Pro, Max 5x,
Max 20x; median priced, middle half disclosed in the report fields, monthly = weekly x 52/12). Opus 5.5 takes them at the
reports grade (mixed-model, plan-level data, by owner authorisation); every other Claude model takes them as the O40/O217
labelled transfer; the SemiAnalysis Opus routes stay recorded and are outranked through O78; the O218 Ultra report route is
excluded; Fable 5.1 moves to Wokey too (owner, 2026-12-17 05:15 UTC).
"""

from __future__ import annotations

import json
from datetime import date

import pytest

from valuerank import plan_routes
from valuerank.paths import DATA, ROOT
from valuerank.publication import plan_evidence_label
from valuerank.site import evidence, planpricing
from valuerank.value_v3 import configuration_family, configurations_from_scores

WOKEY = {
    "claude-pro-wokey-o235": ("Claude Pro", 20, 205, (193, 213), 49, ("2026-12-07", "2026-12-14"), 44.4167),
    "claude-max5x-wokey-o235": ("Claude Max 5x", 100, 785, (741, 826), 10, ("2026-11-30", "2026-12-07"), 34.0167),
    "claude-max20x-wokey-o235": ("Claude Max 20x", 200, 1974, (1779, 2098), 25, ("2026-12-07", "2026-12-14"), 42.77),
}
OPUS_EFFORTS = ["claude-opus-5-5", "claude-opus-5-5-high", "claude-opus-5-5-xhigh", "claude-opus-5-5-medium"]
HAIKU = ["claude-haiku-5-5", "claude-haiku-5-5-medium", "claude-haiku-5-5-low"]
FABLE_52 = ["claude-fable-5-2", "claude-fable-5-2-xhigh", "claude-fable-5-2-high"]
SEMIANALYSIS_OPUS = {"claude-pro-opus55-semianalysis", "claude-max5x-opus55-semianalysis", "claude-max20x-opus55-semianalysis"}


@pytest.fixture(scope="module")
def routes_doc():
    return json.loads((DATA / "plan_cost_routes.json").read_text())


@pytest.fixture(scope="module")
def by_id(routes_doc):
    return {route["id"]: route for route in routes_doc["routes"]}


@pytest.fixture(scope="module")
def families():
    scores = json.loads((DATA / "scores.json").read_text())
    return {config["id"]: configuration_family(config) for config in configurations_from_scores(scores)}


@pytest.fixture(scope="module")
def context(routes_doc):
    return planpricing.release_context(routes_doc)


def candidates_for(model_id, effort, routes_doc, context, families):
    day, window, faults = context
    return plan_routes.route_candidates(model_id, effort, routes_doc["routes"], day, window=window, faults=faults, families=families)


def selection_for(model_id, effort, routes_doc, context, families):
    return plan_routes.favorable_selection(candidates_for(model_id, effort, routes_doc, context, families))


# --- the three Wokey routes ------------------------------------------------------------------------------------------


@pytest.mark.parametrize("route_id", sorted(WOKEY))
def test_wokey_route_record(by_id, routes_doc, route_id):
    plan, fee, weekly, (low, high), accounts, (start, end), multiple = WOKEY[route_id]
    route = by_id[route_id]
    assert route["plan"] == plan and route["planPriceUsd"] == fee  # canonical plan key; aliases are display-only
    assert route["provider"] == "Anthropic"
    assert route["modelIds"] == OPUS_EFFORTS  # Opus first: O144 brackets read modelIds[0]
    assert route["ownerMeasurementReportPair"] is True and route["ownerDecision"] == "O235"
    assert "identification" not in route
    # Median priced: no lower/upper bound on the route; the middle half sits in the report fields.
    assert "valueMultipleLower" not in route and "valueMultipleUpper" not in route
    assert route["valueMultiple"] == pytest.approx(multiple, abs=1e-3)
    assert route["apiEquivalentUsd"] == pytest.approx(weekly * 52 / 12, abs=0.01)
    assert route["valueMultiple"] == pytest.approx(route["apiEquivalentUsd"] / fee, abs=1e-3)
    assert "52/12" in route["notes"]
    assert route["sourceEvidenceId"] == "wokey-2026-12-14" and "wokey-2026-12-14" in routes_doc["sourceEvidence"]
    assert route["measurementCapacityStatus"] in plan_routes.CAPACITY_STATUSES
    assert route["valuationBasis"] if "valuationBasis" in route else True
    wokey = next(report for report in route["independentReports"] if report["observer"].startswith("Wokey"))
    assert (wokey["weeklyValueLowerUsd"], wokey["weeklyValueUpperUsd"]) == (low, high)
    assert wokey["accounts"] == accounts and wokey["measurementWindow"] == {"start": start, "end": end}
    assert wokey["weeklyMedianUsd"] == weekly
    assert route["measurementWindow"] == {"start": start, "end": end}


def test_owner_corroboration_is_recorded_on_max_and_ultra_only(by_id):
    for route_id, expected in (("claude-pro-wokey-o235", 1), ("claude-max5x-wokey-o235", 2), ("claude-max20x-wokey-o235", 2)):
        reports = by_id[route_id]["independentReports"]
        assert len(reports) == expected, route_id
        assert len({report["observer"] for report in reports}) == len(reports)
    assert by_id["claude-pro-wokey-o235"]["planLabel"].count("owner measurement") == 0  # Pro rests on Wokey alone
    for route_id in ("claude-max5x-wokey-o235", "claude-max20x-wokey-o235"):
        assert "corroborated by owner measurement" in by_id[route_id]["planLabel"]


def test_labels_name_o235_not_o234(by_id):
    for route_id in WOKEY:
        route = by_id[route_id]
        assert "O235" in route["planLabel"] and "O234" not in route["planLabel"]
        label = plan_evidence_label(route)
        assert "O235" in label and "O234" not in label and "Wokey" in label
        assert evidence.route_grade(route.get("evidenceClass"), False, route) == "estimate"
    # The O234 route keeps its own label.
    assert "O234" in plan_evidence_label({"ownerMeasurementReportPair": True, "ownerDecision": "O234"})


def test_route_grades_as_reports_and_is_fresh_though_dated_after_the_cutoff(by_id, context):
    day = context[0]
    for route_id in WOKEY:
        route = by_id[route_id]
        assert plan_routes.evidence_grade(route, "claude-opus-5-5") == "reports"
        assert plan_routes.expiry_status(route, day, by_id) == "fresh"
    # At the v3.13.0 cutoff (2026-12-17) the Wokey evidence (2026-12-07..14) is no longer after the cutoff: the
    # owner-admission-after-cutoff scenario is exercised at the original 2026-12-03 cutoff, where every Wokey
    # route's evidence date (measurement-window end) is strictly after that day and still fresh.
    fixture_day = date(2026, 12, 3)
    for route_id in WOKEY:
        route = by_id[route_id]
        assert plan_routes.evidence_date(route, by_id) > fixture_day  # O234/O203 precedent: admitted by owner decision, cutoff not moved
        assert plan_routes.expiry_status(route, fixture_day, by_id) == "fresh"


# --- selection ---------------------------------------------------------------------------------------------------------


@pytest.mark.parametrize("model_id", OPUS_EFFORTS)
def test_opus_55_every_effort_selects_pro_wokey_at_reports_grade(routes_doc, context, families, model_id):
    effort = {"claude-opus-5-5": "max"}.get(model_id, model_id.rsplit("-", 1)[-1])
    candidates = candidates_for(model_id, effort, routes_doc, context, families)
    selection = plan_routes.favorable_selection(candidates)
    selected = selection["selected"]
    assert selected["route"]["id"] == "claude-pro-wokey-o235" and selection["plan"] == "Claude Pro"
    assert selected["grade"] == "reports"
    assert plan_routes.comparison_multiple(selected["route"]) == pytest.approx(44.4167, abs=1e-3)
    # The SemiAnalysis (and O88) routes on the same plans stay candidates but are outranked through O78.
    marked = plan_routes.post_change_ranks([item for item in candidates if item["grade"] != "diagnostic"])
    superseded = [item["route"]["id"] for item in marked if item.get("postChangeSuperseded")]
    assert superseded, model_id
    assert all(("semianalysis" in route_id or "common-opus55" in route_id) for route_id in superseded)


def test_opus_55_semianalysis_routes_are_superseded_not_deleted(by_id, routes_doc, context, families):
    assert SEMIANALYSIS_OPUS <= set(by_id)  # still recorded
    candidates = plan_routes.post_change_ranks(candidates_for("claude-opus-5-5", "max", routes_doc, context, families))
    controlled = {item["route"]["id"]: item for item in candidates if item["route"]["id"] in SEMIANALYSIS_OPUS}
    assert set(controlled) == SEMIANALYSIS_OPUS
    assert all(item.get("postChangeSuperseded") for item in controlled.values())


@pytest.mark.parametrize("model_id", HAIKU)
def test_haiku_selects_the_pro_transfer_at_the_assumption_grade(by_id, routes_doc, context, families, model_id):
    effort = {"claude-haiku-5-5": "xhigh"}.get(model_id, model_id.rsplit("-", 1)[-1])
    selected = selection_for(model_id, effort, routes_doc, context, families)["selected"]
    assert selected["grade"] == "assumption"
    assert selected["route"]["plan"] == "Claude Pro"
    assert selected["route"]["donorRouteId"] == "claude-pro-wokey-o235"
    assert plan_routes.comparison_multiple(selected["route"]) == pytest.approx(44.4167, abs=1e-3)


@pytest.mark.parametrize("model_id", FABLE_52)
def test_fable_52_selects_ultra_and_has_no_pro_candidate(routes_doc, context, families, model_id):
    effort = {"claude-fable-5-2": "max"}.get(model_id, model_id.rsplit("-", 1)[-1])
    candidates = candidates_for(model_id, effort, routes_doc, context, families)
    assert "Claude Pro" not in {item["route"]["plan"] for item in candidates}  # O217: Fable 5.2 is on Pro only through credits
    selection = plan_routes.favorable_selection(candidates)
    selected = selection["selected"]
    assert selection["plan"] == "Claude Max 20x" and selected["grade"] == "assumption"
    assert selected["route"]["donorRouteId"] == "claude-max20x-wokey-o235"
    assert plan_routes.comparison_multiple(selected["route"]) == pytest.approx(42.77, abs=1e-3)


def test_fable_51_moves_to_wokey_on_max_and_ultra_without_pro(by_id, routes_doc, context, families):
    # Owner (2026-12-17 05:15 UTC): "Move Fable 5.1 to Wokey too".
    excluded = {entry["id"]: entry for entry in routes_doc["excludedRoutes"]}
    for route_id in ("claude-max5x-fable51-semianalysis", "claude-max20x-fable51-semianalysis"):
        assert route_id not in by_id
        assert "O235" in excluded[route_id]["exclusionReason"] and excluded[route_id]["excludedOn"] == "2026-12-17"
    candidates = candidates_for("claude-fable-5-1", "xhigh", routes_doc, context, families)
    assert {item["route"]["plan"] for item in candidates} == {"Claude Max 5x", "Claude Max 20x"}
    expected = {"Claude Max 5x": ("claude-max5x-wokey-o235", 34.0167), "Claude Max 20x": ("claude-max20x-wokey-o235", 42.77)}
    for item in candidates:
        donor, multiple = expected[item["route"]["plan"]]
        assert item["grade"] == "assumption" and item["route"]["donorRouteId"] == donor
        assert plan_routes.comparison_multiple(item["route"]) == pytest.approx(multiple, abs=1e-3)
        assert item["route"]["modelIds"] == ["claude-fable-5-1"]
        assert "Fable" in item["route"]["notes"] and "sub-cap" in item["route"]["notes"]  # the recorded caution
    selection = plan_routes.favorable_selection(candidates)
    assert selection["plan"] == "Claude Max 20x"
    assert plan_routes.comparison_multiple(selection["selected"]["route"]) == pytest.approx(42.77, abs=1e-3)


def test_o218_ultra_report_route_is_excluded_not_a_candidate(by_id, routes_doc, context, families):
    assert "claude-max20x-opus55-user-reports" not in by_id
    entry = next(item for item in routes_doc["excludedRoutes"] if item["id"] == "claude-max20x-opus55-user-reports")
    assert "O235" in entry["exclusionReason"] and "O86" in entry["exclusionReason"] and entry["excludedOn"] == "2026-12-17"
    for model_id in OPUS_EFFORTS:
        ids = {item["route"].get("routeId", item["route"]["id"]) for item in candidates_for(model_id, "max", routes_doc, context, families)}
        assert "claude-max20x-opus55-user-reports" not in ids


# --- the transfers --------------------------------------------------------------------------------------------------


def test_every_anthropic_transfer_stores_its_donors_multiple(by_id):
    wokey_donors = set(WOKEY)
    transfers = [route for route in by_id.values() if route.get("provider") == "Anthropic" and route.get("donorRouteId")]
    # v3.14.0 registry: 77 Wokey repointed transfers (incl. the 2 Fable 5.1) + 9 O88 efforts on SemiAnalysis.
    assert len(transfers) == 77 + 9
    repointed = [route for route in transfers if route["donorRouteId"] in wokey_donors]
    assert len(repointed) == 77
    for route in transfers:
        donor = by_id[route["donorRouteId"]]
        assert route["valueMultiple"] == donor["valueMultiple"] and route["apiEquivalentUsd"] == donor["apiEquivalentUsd"], route["id"]
        assert route["plan"] == donor["plan"] and route["planPriceUsd"] == donor["planPriceUsd"], route["id"]
    for route in repointed:
        assert route["sourceEvidenceId"] == "wokey-2026-12-14", route["id"]
        assert route["sourceEvidenceClass"] == by_id[route["donorRouteId"]]["valueMultipleKind"]
        assert route["valueMultipleKind"] == "user_assumption" and route.get("sourceModel") is None
        assert "O235" in route["planLabel"] and "O234" not in route["planLabel"]
        assert not route.get("sameModelAcrossEfforts")
    # The O88 efforts keep their SemiAnalysis donor (check_same_model_routes needs a controlled donor).
    o88 = [route for route in transfers if route.get("sameModelAcrossEfforts")]
    assert len(o88) == 9 and all(route["donorRouteId"] in SEMIANALYSIS_OPUS for route in o88)


def test_repointed_route_ids_are_kept(by_id):
    for route_id in ("claude-pro-claude-haiku-5-5-common-opus55-assumption", "claude-max20x-claude-fable-5-2-common-opus55-assumption",
                     "claude-pro-claude-sonnet-5-5-common-opus55-assumption"):  # test_terminal_bench_plan_pricing.py pins this id
        assert by_id[route_id]["donorRouteId"] in WOKEY


def test_no_route_still_cites_semianalysis_except_the_opus_figures_and_their_o88_efforts(by_id):
    cites = {route_id for route_id, route in by_id.items() if route.get("sourceEvidenceId") == "semianalysis" and route.get("provider") == "Anthropic"}
    assert cites == SEMIANALYSIS_OPUS | {route_id for route_id, route in by_id.items()
                                         if route.get("sameModelAcrossEfforts") and route.get("provider") == "Anthropic"}


# --- plan cost, text and the record ----------------------------------------------------------------------------------


def test_plan_cost_flags_the_post_cutoff_owner_admission(by_id, routes_doc, context, families):
    # At the original 2026-12-03 cutoff the Wokey evidence (2026-12-14) is post-cutoff owner-admitted (O235) and
    # flagged; at the committed v3.13.0 cutoff (2026-12-17) it is no longer post-cutoff and must not be flagged.
    fixture_day = date(2026, 12, 3)
    day_f, window, faults = context
    candidates = plan_routes.route_candidates("claude-opus-5-5", "max", routes_doc["routes"], fixture_day, window=window, faults=faults, families=families)
    selected = plan_routes.favorable_selection(candidates)["selected"]
    assert selected["route"]["id"] == "claude-pro-wokey-o235"
    cost = plan_routes.plan_cost(1000.0, selected, fixture_day)
    assert cost["costUsd"] == pytest.approx(1000.0 / 44.4167, abs=0.01)
    assert any("O235" in flag and "after the 2026-12-03 cutoff" in flag for flag in cost["flags"]), cost["flags"]
    assert date.fromisoformat(cost["evidenceDate"]) > fixture_day
    # Coverage: plan_routes.py line 1003 (the owner-admitted flag) is reached only in this post-cutoff scenario.
    # Committed-cutoff behaviour: same selection, no such flag.
    committed = plan_routes.plan_cost(1000.0, selection_for("claude-opus-5-5", "max", routes_doc, context, families)["selected"], day_f)
    assert not any("owner-admitted evidence dated after" in flag for flag in committed["flags"]), committed["flags"]
    # Site flags (planpricing.py:105-108): a transfer resting on the owner-admitted Wokey donor, dated after the
    # fixture cutoff, carries both the dated-after flag and the rests-on flag. Fable 5.2's Ultra transfer rests
    # on claude-max20x-wokey-o235 (evidence 2026-12-14 > 2026-12-03); at the committed cutoff it is not dated after.
    transfer_candidates = plan_routes.route_candidates("claude-fable-5-2", "max", routes_doc["routes"], fixture_day, window=window, faults=faults, families=families)
    transfer = next(item for item in transfer_candidates if item["route"]["id"] == "claude-max20x-claude-fable-5-2-common-opus55-assumption")
    assert transfer["route"].get("ownerDecision") == "O235" and not transfer["route"].get("ownerMeasurementReportPair")
    site_flags = planpricing._flags(transfer, "claude-fable-5-2", fixture_day, exact=True)
    assert "dated after the 2026-12-03 cutoff" in site_flags, site_flags
    assert "rests on an owner-admitted Wokey figure (O235)" in site_flags, site_flags
    committed_flags = planpricing._flags(transfer, "claude-fable-5-2", day_f, exact=True)
    assert "dated after the 2026-12-17 cutoff" not in committed_flags, committed_flags


def test_claude_application_text_names_wokey_and_the_precedence(routes_doc):
    text = routes_doc["evidencePolicy"]["claudeApplication"]
    assert "O235" in text and "Wokey" in text and "SemiAnalysis" in text and "O218" in text
    assert routes_doc["sourceEvidence"]["wokey-2026-12-14"]["publicationDate"] == "2026-12-14"


def test_agents_md_records_o235_after_o234():
    text = (ROOT / "AGENTS.md").read_text()
    assert "O235" in text and text.index("O235") > text.index("O234")
    for needle in ("Yes pls and also update the Claude allowance as per Wokey reports", "Pro $205/wk n=49", "Max $785/wk n=10",
                   "Ultra $1,974/wk n=25", "52/12", "Fable 5.1", "O218"):
        assert needle in text, needle


def test_archive_holds_the_wokey_pages_and_owner_notes():
    archive = ROOT / "research" / "2026-12-17-claude-wokey-allowance"
    for name in ("README.md", "claude-max-limits.html", "claude-pro-vs-max.html", "2026-12-17-claude-plan-value.md",
                 "2026-12-17-claude-allowance-measurement.md"):
        assert (archive / name).is_file(), name
    readme = (archive / "README.md").read_text()
    for needle in ("sha256", "$1,974 ($1,779-$2,098)", "$785 ($741-$826)", "$205 ($193-$213)", "Data updated 2026-12-14"):
        assert needle.lower() in readme.lower(), needle


def test_outranked_routes_say_so_in_their_record_and_label(by_id):
    outranked = {route_id: route for route_id, route in by_id.items() if route.get("outrankedBy")}
    assert len(outranked) == 3 + 9  # the SemiAnalysis Opus routes and the O88 efforts that follow them
    for route_id, route in outranked.items():
        assert route["outrankedBy"]["decision"] == "O235" and route["outrankedBy"]["route"] in WOKEY
        assert by_id[route["outrankedBy"]["route"]]["plan"] == route["plan"]
        label = plan_evidence_label(route)
        assert "outranked on this plan by" in label and route["outrankedBy"]["route"] in label, route_id
    assert "outranked" not in plan_evidence_label(by_id["claude-pro-wokey-o235"])
