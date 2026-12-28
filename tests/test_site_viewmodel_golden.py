"""Golden checks of the v3 site view models against the committed snapshots (copied, never the live tree)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from valuerank import plan_routes
from valuerank import positioning
from valuerank import quality as q
from valuerank.paths import DATA
from valuerank.release import DATE, VERSION
from valuerank.site import export, viewmodel


def _copy_data(destination: Path) -> Path:
    destination.mkdir(parents=True)
    for source in DATA.glob("*.json"):
        shutil.copy2(source, destination / source.name)
    return destination


@pytest.fixture(scope="module")
def data(tmp_path_factory) -> Path:
    return _copy_data(tmp_path_factory.mktemp("golden") / "data")


@pytest.fixture(scope="module")
def bundle(data):
    return viewmodel.build_bundle(data)


@pytest.fixture(scope="module")
def scores(data):
    return json.loads((data / "scores.json").read_text())


@pytest.fixture(scope="module")
def v3(scores):
    return scores["v3"]


@pytest.fixture(scope="module")
def v3_rows(v3):
    return {row["id"]: row for row in v3["rows"]}


def by_slug(rankings):
    return {m["slug"]: m for m in rankings["models"]}


def _edit(data: Path, name: str, change) -> None:
    path = data / name
    document = json.loads(path.read_text())
    change(document)
    path.write_text(json.dumps(document))


@pytest.fixture(scope="module")
def synthetic(tmp_path_factory):
    """The bundle of a copied data directory carrying engine outcomes the 2026-12-03 cohort has no instance of.

    GPT-6.2 Sol (xhigh), a main-workload row on both frontiers of the ValueRank ranking (O226), is moved onto a subset workload (O17), left out of the
    scenario streams as the scenario engine leaves such a row, and given the engine's O184 outcome for such a row (no
    cross-workload rank, a within-workload rank and a rank note; the release has no subset-workload row); a ranked row
    made routeless has no plan route and is not ranked on the Plan basis (O224); GPT-6.2 Sol (max) carries an AA cost caveat; Claude Opus
    5.6 (max) has a provider-claimed Terminal-Bench 4.1 result and no official row (data/tb4.json has no provider claims in
    this release, so the claim record is written here in full). (v3.14.0: the v3.13.0 synthetic subjects GPT-6.2 Astra (xhigh),
    Claude Opus 5.5 and GPT-6.1 Sol are no longer ranked in data/scores.json, so ranked equivalents take their places.)
    """

    data = _copy_data(tmp_path_factory.mktemp("synthetic") / "data")

    def change_scores(scores):
        rows = {row["id"]: row for row in scores["v3"]["rows"]}
        solx = rows["gpt-6.2-sol-xhigh"]
        solx["cost"]["subset"], solx["cost"]["workload"] = True, "subset-gpt-6.2-sol-xhigh"
        note = "O184: ranked only within its own subset workload"
        solx["api"].update({"rank": None, "rankWithinWorkload": 1, "rankNote": note})
        solx["planScore"].update({"rank": None, "rankWithinWorkload": 1})
        for item in scores["v3"]["planRows"]:
            if item["configurationId"] == "gpt-6.2-sol-xhigh":
                item["rank"] = None
        for basis, key in (("api", "gpt-6.2-sol-xhigh"), ("plan", solx.get("planRowId"))):
            for run in scores["v3"]["scenarios"]["results"][basis]:
                run["rows"].pop(key, None)
                run["excluded"] = [item for item in run.get("excluded", []) if item["row"] != key]
        routeless = rows["gpt-6.2-sol-low"]
        # O224: without a route the row has no Plan cost, rank or row.
        routeless["plan"].update({"notRanked": "not ranked on the Plan basis: no eligible Plan route (O224)", "costUsd": None, "routeId": None,
                               "admission": [], "amount": None, "grade": None})
        routeless["planScore"].update({"costUsd": None, "costScore": None, "value": None, "rank": None})
        scores["v3"]["planRows"] = [item for item in scores["v3"]["planRows"] if item["configurationId"] != "gpt-6.2-sol-low"]
        rows["gpt-6.2-sol"]["aaCostCaveat"] = "long-context pricing applies above 200K input tokens"

    _edit(data, "scores.json", change_scores)
    _edit(data, "tb4.json", lambda tb4: tb4["providerClaims"].append({
        "claimId": "claude-opus-56-high-terminal-bench-41", "benchmark": "Terminal-Bench", "benchmarkVersion": "4.1",
        "component": "resolutionRate", "cohortModelId": "claude-opus-5-6-high", "evaluatedModel": "Claude Opus 5.6 (high)",
        "value": 0.287, "valuePct": 28.7, "sourceType": "model_provider_claim", "publisher": "Anthropic", "publishedOn": "2026-11-20",
        "sourceUrl": "https://example.invalid/synthetic-claim", "eligibleForRanking": True}))
    return viewmodel.build_bundle(data)


# --- rankings.json: identity with the v3 section of scores.json ----------------------------------


def test_rankings_header_and_bases(bundle, scores, v3):
    rankings = bundle.rankings
    assert rankings["version"] == VERSION and rankings["publishDate"] == DATE
    assert rankings["observedAt"] == scores["observedAt"] and rankings["defaultBasis"] == "plan"
    assert rankings["methodologyVersion"] == v3["methodologyVersion"] == "3.12.0" and rankings["basketVersion"] == "SDLC basket v1"  # data/scores.json v3.methodologyVersion
    assert {basis: rankings["bases"][basis]["costUnit"] for basis in ("api", "plan")} == {"api": "USD per basket run", "plan": "USD per basket run"}
    assert rankings["costWeightPct"] == 25.0
    assert set(rankings["categories"]) == {"cost", "code", "prod", "rely", "intel"}
    assert rankings["exchangeRate"]["api"]["valuePointsPerCostDoubling"] == v3["exchangeRate"]["api"]["valuePointsPerCostDoubling"]
    assert rankings["planExploratory"] is v3["identificationYield"]["exploratory"] is True


def test_dimensions_are_cost_and_the_leading_rankings_quality_leaves(bundle):
    dims = bundle.rankings["dimensions"]
    assert [d["key"] for d in dims] == [viewmodel.COST_KEY, *(leaf.key for leaf in q.LEAVES)]
    assert all(d["category"] in bundle.rankings["categories"] for d in dims)
    assert all(d["sourceUrl"] for d in dims[1:]) and dims[0]["sourceUrl"] is None


def test_roster_has_41_models_with_the_20_valuerank_rows_ranked_first(bundle, v3, v3_rows, synthetic):
    # 41 configurations at the 2026-12-28 re-capture; since O226 the headline
    # ValueRank (common-leaf) ranking ranks the rows of data/scores.json v3.rows (O36), 20 at this release.
    models = bundle.rankings["models"]
    assert len(models) == 41 and sum(m["rankingEligible"] for m in models) == len(v3_rows) == 20
    leading, trailing = models[:20], models[20:]
    assert all(m["rankingEligible"] and m["rank"]["api"] is not None and not m["rankNote"] for m in leading)
    plan_ranks = [m["rank"]["plan"] for m in leading]
    # O224: Gemini 4 Carbon, the only row without an eligible Plan route, left at O230, so every ranked row is Plan-ranked.
    # O223 (confirmation review N1): Gemini 4 Neon's controlled report pair pools, so it is Plan-ranked.
    assert plan_ranks == sorted(plan_ranks) and plan_ranks[0] == 1 and None not in plan_ranks
    # O184: a subset-workload row is ranked only within its workload and follows the ranked rows. This release has no
    # subset-workload row, so the synthetic copy makes GPT-6.2 Sol (xhigh) one.
    # The synthetic copy also leaves GPT-6.2 Sol (low) without a Plan route, so 18 rows keep a Plan rank, then GPT-6.2 Sol
    # (xhigh) with its own-workload rank, then GPT-6.2 Sol (low), ranked on the API basis only (O224).
    moved = synthetic.rankings["models"]
    assert moved[18]["slug"] == "gpt-6-2-sol-xhigh" and moved[18]["rank"]["plan"] is None
    assert moved[18]["rankNote"] and moved[18]["rankWithinWorkload"]["api"] == 1
    assert all(m["rank"]["plan"] is not None for m in moved[:18])
    assert moved[19]["slug"] == "gpt-6-2-sol-low" and moved[19]["rank"]["api"] and moved[19]["rank"]["plan"] is None
    listed_by_slug = {viewmodel.slugify(item["id"]): item for item in v3["listedIndicative"]}
    for model in trailing:
        assert model["rank"] == {"api": None, "plan": None} and model["overall"] == {"api": None, "plan": None}
        assert model["costDims"] == {"api": None, "plan": None} and model["pareto"] == {"api": False, "plan": False}
        if model["rankingEligible"]:
            continue
        assert model["exclusionReasons"] and all(v is None for v in model["dims"].values())
        # O41: a listed row in this ranking's own listedIndicative shows that indicative coverage (computed here from the data,
        # not by the viewmodel helper); a row absent from it keeps 0% with every leaf missing. Rank, overall and grade stay unranked.
        assert model["grade"] == "missing"
        entry = listed_by_slug.get(model["slug"])
        if entry is None:
            assert model["coverage"]["pct"] == 0.0 and not model["coverage"]["costAvailable"]
            assert model["coverage"]["missing"] == [leaf.label for leaf in q.LEAVES]
        else:
            assert model["coverage"]["pct"] == round(100 * entry["coverage"], 2)
            assert model["coverage"]["missing"] == [q.ALL_LEAVES[key].label for key in entry["missing"]]
            assert model["coverage"]["costAvailable"] is (entry["api"]["costUsd"] is not None)
    # O36/O38: a cohort configuration missing a benchmark after the logged search is listed with the gap, not ranked.
    # O53, O226: the reason names what each ranking lacks, the ValueRank ranking first; Muse Ember lacks Bug Hunt and VulcanBench,
    # which every ranking needs (O230), and Argo-Bench, which the AI Coding Daily ranking needs (O231).
    opus56 = by_slug(bundle.rankings)["claude-opus-5-6"]
    assert not opus56["rankingEligible"] and opus56["exclusionReasons"][-1] == (
        "Incomplete benchmark evidence after an exhaustive search (O36, O53): ValueRank ranking: no VulcanBench Frontier v4 (archived); "
        "Frontier Leaders ranking: no LiveBench 2.0 Overall, VulcanBench Frontier v4 (archived); "
        "AI Coding Daily ranking: no AI Coding Daily (excl. bug finding), VulcanBench Frontier v4 (archived), Argo-Bench v1.4.3 (TextQL)")
    # O226: Claude Fable 5.2 (max), which lacks LiveBench 2.0 Overall and AI Coding Daily, is ranked in the ValueRank ranking,
    # as is every configuration with AA's leaves, Bug Hunt and VulcanBench (Fable 5.2 (xhigh) too); Claude Opus 5.6 has no
    # VulcanBench row and is listed, not ranked (O230).
    assert all(by_slug(bundle.rankings)[slug]["rankingEligible"] for slug in ("claude-fable-5-2", "claude-fable-5-2-xhigh"))
    assert not by_slug(bundle.rankings)["claude-opus-5-6"]["rankingEligible"]
    # O51: every cohort configuration has an AA cost today, so no ranked row lacks a value score.
    assert not [m for m in trailing if m["rankingEligible"]]


def test_entries_reproduce_the_v3_rows_exactly(bundle, v3_rows):
    models = by_slug(bundle.rankings)
    for row_id, row in v3_rows.items():
        model = models[viewmodel.slugify(row_id)]
        assert model["overall"] == {"api": row["api"]["value"], "plan": row["planScore"]["value"]}
        assert model["rank"] == {"api": row["api"]["rank"], "plan": row["planScore"]["rank"]}
        assert model["costDims"] == {"api": row["api"]["costScore"], "plan": row["planScore"]["costScore"]}
        assert model["cost"]["apiUsd"] == row["api"]["costUsd"] and model["cost"]["planUsd"] == row["planScore"]["costUsd"]
        assert model["quality"] == row["quality"]["displayed"] and model["cost"]["subset"] is row["cost"]["subset"]
        assert model["coverage"]["pct"] == round(100 * row["quality"]["coverage"], 2)
        assert {key for key, value in model["dims"].items() if value is not None} == set(row["quality"]["leaves"])


def test_value_is_the_fixed_cost_share_rule_on_unrounded_inputs(bundle):
    for model in bundle.rankings["models"]:
        for basis in ("api", "plan"):
            if model["overall"][basis] is not None:
                assert model["overall"][basis] == 0.25 * model["costDims"][basis] + 0.75 * model["quality"]


def test_ranks_are_competition_ranks_on_unrounded_values(bundle, synthetic):
    # O184: competition ranks run over the main-workload rows; a subset-workload row takes none (none in this release).
    ranked = [m for m in bundle.rankings["models"] if m["rankingEligible"] and m["overall"]["plan"] is not None and not m["rankNote"]]
    assert len(ranked) == 20  # v3.14.0: the ValueRank ranking's 20 rows, every one with an eligible Plan route
    api_ranked = [m for m in bundle.rankings["models"] if m["rankingEligible"] and m["overall"]["api"] is not None and not m["rankNote"]]
    assert len(api_ranked) == 20
    for model in api_ranked:
        assert model["rank"]["api"] == 1 + sum(1 for other in api_ranked if other["overall"]["api"] > model["overall"]["api"])
    # O219: the Plan basis ranks one plan row per configuration (its most favorable plan), so there are as many plan rows as
    # ranked configurations, each a different configuration.
    plan_rows = [m for m in bundle.rankings["planModels"] if m["rankingEligible"] and m["overall"]["plan"] is not None]
    assert len(plan_rows) == len(ranked) and len({m["key"] for m in plan_rows}) == len({m["slug"] for m in plan_rows}) == len(plan_rows)
    # O184: subset-workload plan rows take no rank among the main-workload plan rows. Every plan row of this release is on
    # the main workload; the synthetic copy's GPT-6.2 Astra (xhigh) plan rows are the unranked, noted ones.
    main_rows = [row for row in plan_rows if row["rank"]["plan"] is not None]
    assert len(main_rows) == len(plan_rows) == 20  # O224: no Plan row without a route
    moved = [m for m in synthetic.rankings["planModels"] if m["rankingEligible"] and m["overall"]["plan"] is not None]
    unranked = [row for row in moved if row["rank"]["plan"] is None]
    assert unranked and {row["slug"] for row in unranked} == {"gpt-6-2-sol-xhigh"} and all(row["rankNote"] for row in unranked)
    for row in main_rows:
        assert row["rank"]["plan"] == 1 + sum(1 for other in main_rows if other["overall"]["plan"] > row["overall"]["plan"])


def test_plan_cost_is_api_cost_over_the_selected_multiple_or_absent_without_a_route(bundle, data):
    routes = {route["id"]: route for route in json.loads((data / "plan_cost_routes.json").read_text())["routes"]}
    for model in bundle.rankings["models"]:
        if not model["rankingEligible"]:
            continue
        cost = model["cost"]
        if cost["apiUsd"] is None:  # no cost: no Plan cost either
            assert cost["planUsd"] is None and cost["route"] is None and cost["notRanked"] is None
        elif cost["route"] is None:  # O224: no route, no Plan cost or rank (never an API-cost fallback)
            assert cost["notRanked"] and cost["planUsd"] is None and model["rank"]["plan"] is None
        else:
            route = routes[cost["route"]["id"]]
            # A report route is scored at its E33 pool (unrounded), not the registry's rounded valueMultiple.
            # O234, O235: an owner-admitted route (Wokey's medians, the owner's reading) is priced at its recorded multiple, not pooled.
            multiple = (plan_routes.pooled_reports(route["independentReports"])["multiple"]
                        if route.get("independentReports") and not route.get("ownerMeasurementReportPair")
                        else plan_routes.comparison_multiple(route))
            assert cost["planUsd"] == pytest.approx(cost["apiUsd"] / multiple)


def test_pareto_flags_follow_the_main_workload_point_estimates(bundle, v3, synthetic):
    models = by_slug(bundle.rankings)
    for basis in ("api", "plan"):
        expected = {viewmodel.slugify(row_id) for row_id in viewmodel.pareto_set(v3["rows"], v3["mainWorkload"], basis)}
        assert {slug for slug, m in models.items() if m["pareto"][basis]} == expected
    # O226: on the ValueRank ranking GPT-6.2 Sol (xhigh) and GPT-6.2 Sol (max) are on the API frontier; GPT-6.2 Sol (low) is
    # dominated.
    assert models["gpt-6-2-sol-xhigh"]["pareto"]["api"] and models["gpt-6-2-sol"]["pareto"]["api"] and not models["gpt-6-2-sol-low"]["pareto"]["api"]
    assert not models["gpt-6-2-astra"]["pareto"]["api"] and models["gpt-6-2-sol-xhigh"]["pareto"]["plan"]
    # O17: a subset-workload row is never on the main-workload frontier. This release has no subset row, so the synthetic
    # copy moves GPT-6.2 Sol (xhigh), on both frontiers above, onto a subset workload.
    assert not [m for m in models.values() if m["cost"]["subset"]]
    moved = by_slug(synthetic.rankings)
    assert not moved["gpt-6-2-sol-xhigh"]["pareto"]["api"] and not moved["gpt-6-2-sol-xhigh"]["pareto"]["plan"] and moved["gpt-6-2-sol"]["pareto"]["api"]


def test_flags_name_subset_rows(bundle, synthetic):
    # O17: a row scored on its own subset workload is flagged (this release has none; the synthetic copy makes GPT-6.2 Astra
    # (xhigh) one).
    solx = by_slug(synthetic.rankings)["gpt-6-2-sol-xhigh"]
    assert solx["cost"]["subset"] is True and solx["coverage"]["provisional"] is False and solx["flags"][0].startswith("Subset cost")
    flagged = {m["slug"] for m in bundle.rankings["models"] for flag in m["flags"] if flag.startswith("Subset cost")}
    assert flagged == {m["slug"] for m in bundle.rankings["models"] if m["cost"]["subset"]} == set()
    moved = {m["slug"] for m in synthetic.rankings["models"] for flag in m["flags"] if flag.startswith("Subset cost")}
    assert moved == {m["slug"] for m in synthetic.rankings["models"] if m["cost"]["subset"]} == {"gpt-6-2-sol-xhigh"}
    sol = by_slug(synthetic.rankings)["gpt-6-2-sol"]
    assert any(flag.startswith("AA cost caveat") for flag in sol["flags"])
    # O175 subject probe: GPT-6.2 Sol (max) carries no partial component in the v3.14.0 build (bundle rankings flags).
    solmax = by_slug(bundle.rankings)["gpt-6-2-sol"]
    assert not solmax["cost"]["partialComponents"] and "Partial cost component: AA marks tasks missing or declined" not in solmax["flags"]


def test_picks_reference_ranked_models_with_plain_reasons(bundle):
    models = by_slug(bundle.rankings)
    for basis, picks in bundle.rankings["picks"].items():
        assert len({picks[kind]["slug"] for kind in ("value", "other", "budget")}) == 3
        for pick in picks.values():
            assert models[pick["slug"]]["rankingEligible"] and len(pick["reason"].split()) < 25
        assert "per basket run" in picks["value"]["reason"]
    assert bundle.rankings["picks"]["api"]["value"]["slug"] == "gpt-6-2-sol"  # v3.14.0: GPT-6.2 Sol (max) leads the ValueRank API ranking (data/scores.json)
    assert bundle.rankings["picks"]["api"]["value"]["reason"].startswith("GPT-6.2 Sol (max) has the highest overall score")


# --- per-model documents -------------------------------------------------------------------------


def test_model_documents_cover_the_roster(bundle):
    assert set(bundle.models) == {m["slug"] for m in bundle.rankings["models"]} and len(bundle.models) == 41  # data/scores.json cohort


def test_model_document_leaves_components_routes_and_scenarios(bundle, v3_rows):
    doc = bundle.models["claude-fable-5-2-high"]  # v3.14.0: GPT-6.1 Sol is no longer ranked; ranked Claude Fable 5.2 (high) takes its probe role (carries coding-agent-index, non-report priced)
    row = v3_rows["claude-fable-5-2-high"]
    keys = [d["key"] for d in doc["dimensions"]]
    assert keys == [leaf.key for leaf in sorted(q.LEAVES, key=lambda leaf: -leaf.weight)]
    leaves = {d["key"]: d for d in doc["dimensions"]}
    frontiercode = leaves["frontierCode"]
    # Absolute pin: the committed AA snapshot's frontiercode20 for claude-fable-5-2-high (data/aa/aa_v432_snapshot.json pages[model.slug].model.frontiercode20).
    assert frontiercode["value"] == pytest.approx(0.4913, abs=1e-4) and frontiercode["grade"] == "measured"
    assert frontiercode["normalized"] == row["quality"]["leaves"]["frontierCode"]["z"] and frontiercode["source"]["url"].startswith("https://artificialanalysis.ai")
    # O163/O170: the Bug Hunt leaf is planted plus unplanted bugs fixed, as a percentage of the board's scale
    # (64.7 + 149.0 = 213.7, data/scores.json v3.bugHuntScale); value read from the probe row's leaf.
    # Absolute pin: data/bug_hunt.json claude-fable-5-2-high fixedOf105 43 + extras 16.5 = 59.5, evaluated as "Fable 5.2 (high effort) - mean of 2".
    assert leaves["bugHunt"]["value"] == pytest.approx(59.5)
    assert leaves["bugHunt"]["normalized"] == row["quality"]["leaves"]["bugHunt"]["z"] == pytest.approx(100 * 59.5 / 213.7)  # 213.7 = data/scores.json v3.bugHuntScale
    assert "Fable 5.2 (high effort)" in leaves["bugHunt"]["evaluatedVariant"]
    assert leaves["omniscience"]["unit"].startswith("AA Omniscience Index")
    components = {c["key"]: c for c in doc["cost"]["components"]}
    # O137: the v5 basket prices FrontierCode 2.0 inside the v5 Index; FrontierCode's O116 chart stand-in retired, so no
    # component carries it. O57, O226: the ValueRank ranking's own admission leaves the Coding Agent Index pending (its exact
    # cost covers too few of its 20 rows), so the page's home basket does not admit it.
    assert components["coding-agent-index"]["admitted"] is False and components["frontiercode-2-0"]["admitted"] is True
    assert "frontiercode" not in components and components["terminal-bench-science"]["admitted"] is True
    assert sum(c["costUsd"] for c in components.values() if c["admitted"]) == pytest.approx(doc["cost"]["apiUsd"])
    assert doc["cost"]["costScore"] == by_slug(bundle.rankings)["claude-fable-5-2-high"]["costDims"]
    selected = [plan for plan in doc["plans"] if plan["selected"]]
    assert len(selected) == 1 and selected[0]["id"] == doc["cost"]["route"]["id"] and doc["plans"][0] is selected[0]
    for plan in doc["plans"]:
        assert plan["usdPerRun"] == pytest.approx(doc["cost"]["apiUsd"] / plan["valueMultiple"]) and plan["case"] in (2, 3, "identified")
    assert doc["scenarios"]["status"] == "current" and {run["stratum"] for run in doc["scenarios"]["api"]} == {"S0", "S1", "S2", "S1M", "S1T"}
    # Claude Fable 5.2 (high) interval verdict in the v3.14.0 build: withheld (unverified valuation basis, E222).
    assert set(doc["intervals"]["api"]) == {"withheld"} and "unverified valuation basis" in doc["intervals"]["api"]["withheld"]


def test_unranked_and_subset_documents(bundle, synthetic, v3_rows, data, v3):
    from valuerank import value_v3

    unranked = bundle.models["gpt-6-2-astra"]  # listed, not ranked in v3.14.0 (O36, O53; O41): measured leaves and listed routes, not an empty page
    entry = next(item for item in v3["listedIndicative"] if item["id"] == "gpt-6.2-astra")
    assert unranked["summary"]["rankingEligible"] is False and unranked["cost"]["components"] == []
    routes = json.loads((data / "plan_cost_routes.json").read_text())["routes"]
    expected_plans = {route["id"] for route in routes if "gpt-6.2-astra" in (route.get("modelIds") or [])}
    assert expected_plans and len(unranked["plans"]) == len(expected_plans) and {plan["id"] for plan in unranked["plans"]} == expected_plans
    assert all(plan.get("listed") is True and plan.get("planRank") is None and plan.get("planValue") is None and not plan.get("selected") for plan in unranked["plans"])
    assert {d["key"] for d in unranked["dimensions"] if d["grade"] == "missing"} == set(entry["missing"])
    for dimension in unranked["dimensions"]:
        if dimension["key"] in entry["missing"]:
            assert dimension["source"] is None and dimension["value"] is None
        else:
            assert dimension["source"] is not None and dimension["value"] is not None and dimension["grade"] != "missing"
    assert unranked["indicative"]["label"] == value_v3.INDICATIVE_LABEL == entry["label"]
    assert unranked["indicative"]["quality"] == entry["quality"]
    # O17: a subset-workload row is outside the main-workload scenario streams (no such row in this release: synthetic
    # GPT-6.2 Astra (xhigh)); every real ranked row is in them.
    assert all(bundle.models[viewmodel.slugify(row_id)]["scenarios"]["api"] for row_id in v3_rows)
    solx = synthetic.models["gpt-6-2-sol-xhigh"]
    assert solx["scenarios"]["status"] == "current" and solx["scenarios"]["api"] == [] and solx["scenarios"]["plan"] == []
    assert len(bundle.models["gpt-6-2-sol"]["scenarios"]["api"]) == 7
    # The synthetic copy leaves GPT-6.2 Sol (low) without a Plan route (O224).
    opus = synthetic.models["gpt-6-2-sol-low"]
    assert opus["plans"] == [] and opus["cost"]["notRanked"] and opus["cost"]["planUsd"] is None
    assert opus["cost"]["route"] is None and opus["cost"]["planAmount"] is None and unranked["cost"]["planAmount"] is None


def test_transfer_rows_are_unevaluable_in_the_transfers_off_plan_streams(bundle):
    """E167: the core Plan streams run with owner-named transfers off; E166: the selected amount says what it measures."""

    # GPT-6.1 Terra (max) is on the common-GPT transfer (an owner-named transfer from GPT-6.1 Sol on ChatGPT Pro 500).
    terra = bundle.models["gpt-6-1-terra-xhigh"]
    plan = {(run["stratum"], run["kernel"]): run for run in terra["scenarios"]["plan"]}
    assert plan[("S0", "primary")]["unevaluable"] is None and plan[("S0", "primary")]["top1"] is not None
    # O154: S1T also runs with its recentred alternative, labelled as such (S1's alternative is endpoint-heavy).
    assert list(plan) == [("S0", "primary"), ("S1", "primary"), ("S2", "primary"), ("S1", "endpoint-heavy"), ("S1M", "primary"), ("S1T", "primary"), ("S1T", "recentred")]
    for key in (("S1", "primary"), ("S2", "primary"), ("S1", "endpoint-heavy"), ("S1M", "primary"), ("S1T", "primary"), ("S1T", "recentred")):
        assert plan[key]["unevaluable"].startswith("owner-named transfer") and plan[key]["top1"] is None
    assert all(run["unevaluable"] is None for run in terra["scenarios"]["api"])
    assert terra["cost"]["planAmount"]["amountKind"] == "assumed API-equivalent consumption (owner-named transfer)"
    assert terra["cost"]["planAmount"]["amountUsd"] == pytest.approx(5386.0) and terra["cost"]["planAmount"]["donorRouteId"] == "chatgpt-pro500-gpt61sol-semianalysis"
    sol = bundle.models["gpt-6-2-sol"]
    assert all(run["unevaluable"] is None for run in sol["scenarios"]["plan"]) and len(sol["scenarios"]["plan"]) == 7
    # GPT-6.2 Sol (max) is priced on observed eligible consumption (capacity not established).
    assert sol["cost"]["planAmount"]["amountKind"] == "observed eligible consumption (capacity not established)"


def test_model_history_and_frontier_notes(bundle):
    # v3.14.0: Claude Opus 5.5 left the cohort; history/frontier notes are probed on ranked GPT-6.2 Sol (max) and
    # unranked GPT-6.1 Sol, whose frontier tier/gap come from the 2026-12-28 chart (data/aa_frontier_capture.json).
    solmax = bundle.models["gpt-6-2-sol"]
    assert solmax["history"][-1]["version"] == VERSION and solmax["history"][-1]["rank"] == solmax["summary"]["rank"]
    assert solmax["frontier"]["onAaFrontier"] is False and solmax["frontier"]["tier"] == "near" and solmax["frontier"]["intelligenceGap"] == 0
    sol = bundle.models["gpt-6-1-sol"]
    assert sol["frontier"]["onAaFrontier"] is False and "Not on" in sol["frontier"]["aaFrontierNote"] and sol["frontier"]["tier"] == "left cohort"
    assert sol["frontier"]["tier"] == "left cohort" and sol["frontier"]["intelligenceGap"] is None


# --- plans, benchmarks, tb4, changelog -----------------------------------------------------------


def test_plans_document(bundle, v3, synthetic):
    plans = bundle.plans
    # O45/O46: one route record per model and plan.
    assert plans["asOf"] == "2026-12-26" and len(plans["routes"]) == 275 and len(plans["candidates"]) == 20  # data/plans.json at the v3.14.0 build (20 ranked candidates)
    assert plans["identificationYield"] == v3["identificationYield"]
    route = next(r for r in plans["routes"] if r["id"] == "claude-pro-opus55-semianalysis")
    assert route["grade"] == "measured" and route["modelSlugs"] == ["claude-opus-5-5"] and route["valueMultiple"] == 58.9
    # An owner-named transfer is no measured route: GPT-6.1 Terra's official route is the common-GPT assumption on ChatGPT Pro 500,
    # and it has no measured route in v3.14.0 (GPT-6.2 Astra is unranked, hence no candidate).
    terra = next(c for c in plans["candidates"] if c["slug"] == "gpt-6-1-terra-xhigh")
    assert terra["routeId"] == "chatgpt-pro500-gpt-6.1-terra-xhigh-common-gpt-assumption"
    assert terra["measuredOnly"]["status"] == "no measured route"
    # O223 (confirmation review N1, N2): Gemini 4 Neon takes its pooled Google AI Pro report route, in the measured-only view too.
    neon = next(c for c in plans["candidates"] if c["slug"] == "gemini-4-neon")
    assert neon["routeId"] == "google-ai-pro-gemini-4-neon-user-reports" and not neon.get("notRanked") and neon["rank"]["plan"] == 9  # v3.14.0 common Plan rank (data/scores.json)
    assert neon["measuredOnly"]["routeId"] == "google-ai-pro-gemini-4-neon-user-reports#m1"
    # A row no route names is not ranked on the Plan basis (O224; the synthetic copy removes Opus's routes).
    unrouted = next(c for c in synthetic.plans["candidates"] if c["slug"] == "gpt-6-2-sol-low")
    assert unrouted["notRanked"] and unrouted["routeId"] is None and unrouted["planUsd"] is None and unrouted["rank"]["plan"] is None
    # Old pin (claude-opus-5-5: measuredOnly "measured, target-workload unmatched" + "workload-unmatched" flag), re-pointed to GPT-6.2 Sol (max):
    # unconditional, the subject is a ranked v3.14.0 candidate on a measured ChatGPT Plus report route (data/scores.json v3 planRows).
    solmax = next(c for c in plans["candidates"] if c["slug"] == "gpt-6-2-sol")
    assert solmax["measuredOnly"]["status"] == "measured, target-workload unmatched" and "workload-unmatched" in solmax["flags"]
    assert solmax["routeId"] == "chatgpt-plus-gpt-6.2-sol-user-reports"
    # The property is a data fact of the whole release, so its exact holders are pinned: 8 of the 20 candidates (the Gemini 4 Neon and
    # GPT-6.2 Sol families); every other candidate is "no measured route" (11) or workload-identified (1), so a row losing it fails here.
    unmatched = {c["slug"] for c in plans["candidates"] if c["measuredOnly"]["status"] == "measured, target-workload unmatched"}
    assert unmatched == {"gemini-4-neon", "gemini-4-neon-high", "gemini-4-neon-medium", "gpt-6-2-sol", "gpt-6-2-sol-high", "gpt-6-2-sol-low",
                         "gpt-6-2-sol-medium", "gpt-6-2-sol-xhigh"}
    assert all("workload-unmatched" in c["flags"] for c in plans["candidates"] if c["slug"] in unmatched)
    assert not [c for c in plans["candidates"] if c["slug"] == "claude-opus-5-6"]  # Claude Opus 5.6 is unranked in v3.14.0, so it has no candidate
    # Derived, not hardcoded (blocker 1): measured/estimate-routed rows first, then Plan rank (ties by slug).
    eligible = [m for m in bundle.rankings["models"] if m["rankingEligible"] and m["rank"]["plan"] is not None and m["cost"]["route"] is not None]
    preferred = [m for m in eligible if m["cost"]["route"]["grade"] in ("measured", "estimate")]
    ordered = sorted(preferred or eligible, key=lambda m: (m["rank"]["plan"], m["slug"]))
    expected_slugs = [ordered[0]["slug"], next(m["slug"] for m in ordered[1:] if m["developer"] != ordered[0]["developer"])] if ordered else []
    assert plans["workedExample"] == {"slugs": expected_slugs}


def test_benchmarks_document(bundle, v3):
    doc = bundle.benchmarks
    assert [s["id"] for s in doc["sources"]] == [leaf.key for leaf in q.LEAVES]
    frontiercode = next(s for s in doc["sources"] if s["id"] == "frontierCode")
    # O226, O230: the ValueRank ranking's FrontierCode carries 15.625% of value, over its 20 rows.
    assert frontiercode["weightPct"] == pytest.approx(15.625) and frontiercode["coverage"] == {"available": 20, "cohort": 20} and frontiercode["execution"] == "AA-run"
    assert next(s for s in doc["sources"] if s["id"] == "bugHunt")["execution"] == "independent"
    # O37: Terminal-Bench is AA's own run; tbench.ai only fills a gap.
    terminal = next(s for s in doc["sources"] if s["id"] == "terminalBench")
    assert terminal["execution"] == "AA-run" and terminal["owner"] == "Artificial Analysis" and terminal["notes"].startswith("AA's own run")
    assert next(s for s in doc["sources"] if s["id"] == "omniscience")["notes"].startswith("Scored as AA's Omniscience Index")
    assert [c["key"] for c in doc["basket"]["admitted"]] == v3["admission"]["admitted"]
    # O137: FrontierCode's O116 stand-in retired (FrontierCode 2.0 is admitted). O57, O226: the ValueRank ranking leaves the
    # Coding Agent Index pending beside ITBench-AA.
    assert {c["key"] for c in doc["basket"]["pending"]} == {"coding-agent-index", "itbench-aa"} and "frontiercode-2-0" in v3["admission"]["admitted"]
    assert doc["basket"]["referencePanelSize"] >= doc["basket"]["requiredPanelSize"]
    frontier = doc["frontier"]
    # data/aa_frontier_capture.json: 17 rendered-frontier points at the 2026-12-28 capture; GPT-6.1 Sol (max) is left cohort, not on it.
    assert frontier["status"] == "complete" and len(frontier["rows"]) == 17
    assert all(r["aaId"] != "gpt-6-1-sol" for r in frontier["rows"])


def test_tb4_document(bundle, data, synthetic):
    tb4 = json.loads((data / "tb4.json").read_text())
    doc = bundle.tb4
    # Rows carry their site-build Plan pricing; stripping it reproduces the source document exactly.
    stripped = [{key: value for key, value in row.items() if key not in ("plan", "planFrontier")} for row in doc["rows"]]
    assert stripped == tb4["rows"] and doc["frontierCount"] >= 1 and len(doc["cohortMapping"]) == 41  # data/tb4.json cohort at v3.14.0
    assert doc["cohortMapping"]["gpt-6-2-astra"]["status"] == "official"
    # A provider claim fills a cohort configuration with no official row (data/tb4.json has none this release; synthetic claim).
    assert doc["cohortMapping"]["claude-opus-5-6-high"]["status"] == "missing"
    assert synthetic.tb4["cohortMapping"]["claude-opus-5-6-high"] == {
        "status": "provider_claim", "rank": None, "resolutionRatePct": 28.7, "evaluatedModel": "Claude Opus 5.6 (high)"}
    # O33: the exact GPT-6.2 Astra (max) row belongs to that effort only, not to the family's other efforts.
    assert doc["cohortMapping"]["gpt-6-2-astra"]["evaluatedModel"] == "GPT-6.2 Astra (max)"
    assert doc["cohortMapping"]["gpt-6-2-astra-high"]["status"] == doc["cohortMapping"]["gpt-6-2-astra-xhigh"]["status"] == "missing"
    assert doc["cohortMapping"]["gpt-6-2-sol"]["status"] == "official" and doc["cohortMapping"]["gpt-6-2-sol"]["evaluatedModel"] == "GPT-6.2 Sol (max)"


def test_rendered_changelog_links_only_existing_model_pages(bundle):
    """O8: every /models/<slug>/ href on the rendered changelog is a model page of this release; departed models are plain text."""

    import re

    from valuerank.site import build as site_build

    page = {**viewmodel.changelog_page(bundle), **site_build.page_meta("/changelog/", "Changelog", "d", "changelog")}
    html = site_build.render(site_build.jinja_env(), "changelog.html", {"site": site_build.site_context(bundle), "page": page})
    linked = set(re.findall(r'href="/models/([^/"]+)/"', html))
    assert linked and linked <= set(bundle.models)
    named = {c["slug"] for v in bundle.changelog["versions"] for c in v["rankChanges"]}
    departed = named - set(bundle.models)
    assert departed  # data fact at v3.14.0: the rank history names models that left the roster (Opus 5.5, Haiku 5.5, ...)
    assert linked == named & set(bundle.models)
    for slug in departed:
        assert f'/models/{slug}/' not in html
    for v in bundle.changelog["versions"]:
        for c in v["rankChanges"]:
            if c["slug"] in departed:
                from html import escape
                assert escape(c["name"]) in html, c["slug"]


def test_changelog_document(bundle):
    versions = bundle.changelog["versions"]
    assert versions[0]["version"] == VERSION and versions[0]["models"] == 20 and versions[0]["dimensions"] == len(bundle.rankings["dimensions"]) == 11  # v3.14.0: 20 ranked (data/scores.json)
    assert versions[-1]["version"] == "v1.5.0" and versions[-1]["rankChanges"] == []


# --- page view models ----------------------------------------------------------------------------


def test_index_page(bundle):
    page = viewmodel.index_page(bundle)
    # O226: the headline is the ValueRank ranking's (v3.14.0 figures from data/scores.json).
    assert page["headline"]["api"] == "GPT-6.2 Sol (max) leads the API ranking at 51.7; Gemini 4 Neon (xhigh) leads on quality."
    assert page["headline"]["plan"] == "Muse Ember 1.1 (max) leads the Plan ranking at 57.8; Gemini 4 Neon (xhigh) leads on quality."
    assert page["picks"] == bundle.rankings["picks"] and page["rankingsJson"] is bundle.rankings
    assert len(page["models"]) == 20 and page["dimensions"] == bundle.rankings["dimensions"]
    # A row without a cost has no point, and since O224 neither has a row without a Plan route on the Plan chart.
    assert len(page["chart"]["api"]) == 20 and len(page["chart"]["plan"]) == 20
    assert set(page["chart"]["plan"][0]) == {"slug", "name", "x", "y", "pareto", "costLabel"}
    assert page["chart"]["api"][0]["costLabel"].endswith("per basket run")


def test_rankings_and_models_pages(bundle):
    page = viewmodel.rankings_page(bundle)
    assert page["grades"] == ["measured", "claim", "estimate", "assumption"]
    assert [c["key"] for c in page["columns"] if c["default"]] == ["rank", "name", "overall", "quality", "cost", "grade", "coverage"]
    assert {c["key"] for c in page["columns"]} >= {leaf.key for leaf in q.LEAVES}
    models = viewmodel.models_page(bundle)
    assert models["rankedCount"] == 20 and models["unrankedCount"] == 21  # v3.14.0: 20 ranked, 21 listed (data/scores.json)


def test_model_page(bundle):
    page = viewmodel.model_page(bundle, "gpt-6-1-sol")
    assert {r["slug"] for r in page["related"]} >= {"gpt-6-2-astra", "gpt-6-2-sol", "gpt-6-2-sol-high"}  # GPT-6 Luna (xhigh) left the cohort in v3.14.0
    assert all(r["developer"] == "OpenAI" and r["slug"] != "gpt-6-1-sol" for r in page["related"])



def _scored_multiple(bundle, slug, route):
    """The multiple a row's Plan cost is scored at: the registry route's comparison multiple (E74 lower bound when a
    range is recorded), or, for a pooled report group (``#m<n>`` candidate, O87/E102), the geometric-mean pool of its
    surviving independent reports, read from the score document's own plan row and bounded by those reports."""

    selected = next(r for r in json.loads((bundle.data / "scores.json").read_text())["v3"]["rows"] if r["id"].replace(".", "-") == slug)["plan"]
    if "#" not in selected["routeId"]:
        assert selected["multiple"] == plan_routes.comparison_multiple(route)
        return plan_routes.comparison_multiple(route)
    reports = [report["multiple"] for report in route["independentReports"]]
    assert min(reports) <= selected["multiple"] <= max(reports)
    return selected["multiple"]


def test_plans_page(bundle):
    page = viewmodel.plans_page(bundle)
    assert page["plansJson"] is bundle.plans
    assert [m["slug"] for m in page["workedExample"]["models"]] == bundle.plans["workedExample"]["slugs"]
    # x-72b rework: unconditional, over every worked-example model, at the multiple the cost is scored at (E74 lower bound).
    registry = {route["id"]: route for route in json.loads((bundle.data / "plan_cost_routes.json").read_text())["routes"]}
    by_slug = {m["slug"]: m for m in bundle.rankings["models"]}
    assert page["workedExample"]["models"]
    for model in page["workedExample"]["models"]:
        route = registry[by_slug[model["slug"]]["cost"]["route"]["id"]]
        assert model["comparisonMultiple"] == _scored_multiple(bundle, model["slug"], route)
        assert model["planUsd"] == pytest.approx(model["apiUsd"] / model["comparisonMultiple"])
        assert model["valueMultipleLower"] == route.get("valueMultipleLower")
    assert list(page["routesByProvider"]) == sorted(page["routesByProvider"])


def test_benchmark_pages_wrap_their_documents(bundle):
    assert viewmodel.benchmarks_page(bundle) == {"benchmarksJson": bundle.benchmarks}
    assert viewmodel.tb4_page(bundle) == {"tb4Json": bundle.tb4}
    # O8: the changelog links /models/<slug>/ only for slugs that have a page, so the page view model carries those slugs.
    assert viewmodel.changelog_page(bundle) == {"changelogJson": bundle.changelog, "modelSlugs": sorted(bundle.models)}


def test_methodology_page(bundle, v3):
    page = viewmodel.methodology_page(bundle)
    method = page["method"]
    assert method["costLabel"].startswith("contestant-model API token cost") and method["barLevel"] == "quality 48.4 (the displayed quality of Muse Ember 1.1 (max) at freeze)"  # v3.14.0: the ValueRank ranking's a15 anchors
    assert method["anchors"]["api"]["low"] == v3["workloads"][v3["mainWorkload"]]["anchors"]["api"]["low"]
    assert method["streamDescriptions"]["S0"] == "published-record reporting precision" and method["notQuantified"]
    example = page["workedExample"]
    model = by_slug(bundle.rankings)[example["slug"]]
    # O36: every ranked row has every leaf, so the example has full coverage.
    assert example["overall"] == model["overall"]["plan"] and example["qualityCoveragePct"] == model["coverage"]["pct"] == 100
    rows = example["steps"]
    assert sum(r["contribution"] for r in rows) == pytest.approx(example["overall"], abs=0.05)
    assert sum(r["effectiveWeightPct"] for r in rows) == pytest.approx(100, abs=0.01)
    assert example["missing"] == [r["label"] for r in rows if not r["included"]]
    assert page["limitations"][-1].startswith("Subscription Value Multiples") and page["faq"]


def test_data_page(bundle):
    page = viewmodel.data_page(bundle)
    assert [f["path"] for f in page["files"]] == [
        "/data/rankings.json", "/data/rankings-max.json", "/data/rankings-aicd.json", "/data/models/<slug>.json", "/data/plans.json",
        "/data/benchmarks.json", "/data/benchmarks/terminal-bench-4.json", "/data/rankings-bug-hunt.json", "/data/changelog.json", "/data/livebench.json",
    ]
    assert all(f["description"] and f["schema"] for f in page["files"])


# --- export ----------------------------------------------------------------------------------------


def test_export_writes_every_public_file_deterministically(data, tmp_path):
    first = export.export_public_data(data, tmp_path / "one")
    second = export.export_public_data(data, tmp_path / "two")
    relative = sorted(p.relative_to(tmp_path / "one").as_posix() for p in first)
    assert len(first) == 50 and "plans.json" in relative and "rankings-bug-hunt.json" in relative  # 9 site documents and 41 model documents (data/scores.json cohort)
    for left, right in zip(sorted(first), sorted(second)):
        assert left.read_bytes() == right.read_bytes()
    text = (tmp_path / "one" / "rankings.json").read_text()
    assert text.endswith("}\n") and json.loads(text)["version"] == VERSION


def test_export_does_not_escape_non_ascii(data, tmp_path):
    export.export_public_data(data, tmp_path / "out")
    plans = (tmp_path / "out" / "plans.json").read_text()
    assert "\\u00" not in plans and "·" in plans


def test_no_nan_or_infinity_leaks_into_public_json(data, tmp_path):
    for path in export.export_public_data(data, tmp_path / "out"):
        json.loads(path.read_text(), parse_constant=lambda c: pytest.fail(f"{c} in {path}"))


# --- the second ranking (O53) ------------------------------------------------------------------------


def test_the_ai_coding_daily_ranking_is_a_bundle_of_its_own(bundle, scores):
    other = bundle.extras["tracks"]["aicd"]
    rankings = other.rankings
    assert rankings["track"] == {"key": "aicd", "label": "AI Coding Daily ranking", "href": "/rankings/ai-coding-daily/"}
    assert bundle.rankings["track"]["key"] == "common" and set(bundle.extras["tracks"]) == {"aicd", "max"}  # O226
    ranked = {m["slug"] for m in rankings["models"] if m["rankingEligible"]}
    assert len(ranked) == len(scores["v3Tracks"]["aicd"]["rows"]) == 10  # v3.14.0 AI Coding Daily ranked rows (data/scores.json)
    assert "aiCodingDaily" in {d["key"] for d in rankings["dimensions"]} and "vibeCode" not in {d["key"] for d in rankings["dimensions"]}
    # O226: a configuration the ValueRank ranking ranks takes its model page from it, and every page lists all three rankings.
    sol_high = bundle.models["gpt-6-2-sol-high"]
    assert sol_high["summary"]["rankingEligible"] is True and "aiCodingDaily" not in {d["key"] for d in sol_high["dimensions"]}
    assert [(r["track"], r["shown"], r["rankingEligible"]) for r in sol_high["rankings"]] == [("common", True, True), ("max", False, False), ("aicd", False, True)]
    sol = bundle.models["gpt-6-1-sol"]
    assert [(r["track"], r["shown"], r["rankingEligible"]) for r in sol["rankings"]] == [("common", True, False), ("max", False, False), ("aicd", False, False)]  # GPT-6.1 Sol is ranked in no ranking in v3.14.0
    page = viewmodel.rankings_page(other)
    assert page["heading"] == "AI Coding Daily ranking" and page["action"] == "/rankings/ai-coding-daily/"
    assert [link["current"] for link in page["trackLinks"]] == [False, False, True]
    assert viewmodel.rankings_page(bundle)["heading"] == "Rankings"


def test_a_configuration_the_valuerank_ranking_leaves_out_takes_its_page_from_another_ranking(tmp_path):
    # O53/O226: no configuration in this release is ranked elsewhere but not in the ValueRank ranking, so a copy drops
    # GPT-6.2 Sol (max), ranked in the Frontier Leaders ranking, from the ValueRank ranking.
    data = _copy_data(tmp_path / "data")

    def drop(scores):
        scores["v3"]["rows"] = [row for row in scores["v3"]["rows"] if row["id"] != "gpt-6.2-sol"]
        scores["v3"]["incompleteEvidence"].append({"id": "gpt-6.2-sol", "missing": ["bugHunt"]})

    _edit(data, "scores.json", drop)
    sol = viewmodel.build_bundle(data).models["gpt-6-2-sol"]
    assert sol["summary"]["rankingEligible"] is True
    assert [(r["track"], r["shown"], r["rankingEligible"]) for r in sol["rankings"]] == [("common", False, False), ("max", True, True), ("aicd", False, False)]


# --- landscape handoff (research/2026-10-17): upstream, allowance evidence by measurer, positioning ----------------


def test_plans_document_carries_upstream_and_allowance_evidence(bundle, scores):
    plans = bundle.plans
    assert plans["upstream"] == {"aaIndexVersion": scores["frontierSelection"]["indexVersion"], "observedAt": scores["frontierSelection"]["capturedAt"][:10]}
    entries = plans["allowanceEvidence"]
    assert [e["plan"] for e in entries] == ["Claude Max 20x", "Claude Max 5x", "Claude Pro", "ChatGPT Pro 200", "Muse Code Power"]  # O234, O235
    claude, gpt = entries[0], entries[3]
    # O235: the O218 user-report route is excluded; Wokey's Max 20x route is the owner-admitted one priced on the plan.
    assert "claude-max20x-opus55-semianalysis" in claude["routeIds"] and "claude-max20x-wokey-o235" in claude["routeIds"]
    assert "claude-max20x-opus55-user-reports" not in claude["routeIds"]
    assert [r["id"] for r in claude["ownerAdmittedRoutes"]] == ["claude-max20x-wokey-o235"] and claude["ownerAdmittedRoutes"][0]["valueMultiple"] == 42.77
    assert "chatgpt-pro200-gpt61sol-semianalysis" in gpt["routeIds"]
    assert [r["id"] for r in claude["measuredRoutes"]] == ["claude-max20x-opus55-semianalysis"]  # O235: Fable 5.1's SemiAnalysis route moved to excludedRoutes
    assert claude["measuredRoutes"][0] == {"id": "claude-max20x-opus55-semianalysis", "planLabel": "Claude Max $200 · Opus 5.5", "valueMultiple": 58.63}
    assert [r["id"] for r in gpt["measuredRoutes"]] == ["chatgpt-pro200-gpt61sol-semianalysis", "chatgpt-pro200-gpt6astra-semianalysis"]
    routes = json.loads((bundle.data / "plan_cost_routes.json").read_text())["routes"]
    assert all(route["plan"] == "Claude Max 20x" for route in routes if route["id"] in claude["routeIds"])
    assert len(claude["routeIds"]) == sum(1 for route in routes if route.get("plan") == "Claude Max 20x")
    assert claude["range"] == {  # O235: plus Wokey's 2026-12-14 median (and its middle half) and the owner's sourcevo reading
        "weeklyUsd": {"low": 1630, "high": 2930}, "monthlyMultiple": {"low": 35.0, "high": 58.6},
        "measurerCount": 5, "earliest": "2026-09-25", "latest": "2026-12-17", "supersededCount": 1,  # range unchanged in v3.14.0 (data/plans.json allowance evidence)
        "supersededBy": "past ValueRank's 90-day evidence expiry and 30-day grace",
    }
    pro = next(e for e in entries if e["plan"] == "Claude Pro")
    max5 = next(e for e in entries if e["plan"] == "Claude Max 5x")
    assert pro["range"]["weeklyUsd"] == {"low": 193, "high": 213} and pro["range"]["monthlyMultiple"] == {"low": 41.82, "high": 46.15}
    assert [r["valueMultiple"] for r in pro["ownerAdmittedRoutes"]] == [44.4167] and [r["valueMultiple"] for r in max5["ownerAdmittedRoutes"]] == [34.0167]
    assert gpt["range"]["supersededCount"] == 2 and gpt["range"]["monthlyMultiple"] == {"low": 10.42, "high": 13.4}
    muse = entries[4]
    assert muse["routeIds"] == ["muse-code-power-muse-ember-1-1-owner-reading", "muse-code-power-muse-ember-1-1-high-assumption", "muse-code-power-muse-ember-1-1-xhigh-assumption"]  # E372 high/xhigh assumption routes in data/plan_cost_routes.json
    assert muse["range"]["monthlyMultiple"] == {"low": 10.92, "high": 12.05}
    assert claude["asOfNote"].startswith("Claude rows updated 2026-12-17") and "2026-10-30" in claude["changeNote"]
    assert claude["rankedRows"] == "3 ranked Plan rows are priced on this plan." and gpt["changeNote"] is None  # O235: Fable 5.2 on Max 20x
    assert gpt["rankedRows"].startswith("No ranked Plan row")
    grades = {m["measurer"]: m["grade"] for m in claude["measurements"]}
    assert grades["Wokey"] == "measured" and grades["Wokey (gateway medians, 2026-12-14 update)"] == "measured" and grades["Hacker News post (aray07)"] == "estimate"
    for entry in entries:
        for m in entry["measurements"]:
            assert {"evidenceClass", "evidenceLabel", "grade", "sourceGrade", "reportedFigure", "planLabelAsReported", "method",
                    "pricedModel", "window", "reportDate", "weeklyEquivalentUsd", "impliedMonthlyMultiple", "sourceUrl", "note", "supersededBy"} <= set(m)


def test_pages_carry_positioning_and_plan_basis_notes(bundle, scores):
    expected_notes = positioning.basis_notes(scores["frontierSelection"]["indexVersion"], scores["frontierSelection"]["capturedAt"][:10])
    plans = viewmodel.plans_page(bundle)
    methodology = viewmodel.methodology_page(bundle)
    assert plans["basisNotes"] == expected_notes == methodology["basisNotes"]
    assert plans["positioning"] == positioning.positioning() == methodology["positioning"]
    assert methodology["licensing"] == positioning.LICENSING_STATUS
    assert "v5.1.1" in expected_notes["aaDependence"] and "2026-12-26" in expected_notes["aaDependence"]  # AA chart capture (frontierSelection.capturedAt)/index version
    fable = viewmodel.model_page(bundle, "claude-fable-5-2")
    assert fable["basisNotes"] == expected_notes
    assert [e["plan"] for e in fable["allowanceEvidence"]] == ["Claude Max 20x", "Claude Max 5x"]  # v3.14.0: Claude Opus 5.5 left the cohort; Fable 5.2 is the Claude probe
    assert [e["plan"] for e in viewmodel.model_page(bundle, "gpt-6-2-sol")["allowanceEvidence"]] == ["ChatGPT Pro 200"]  # GPT-6.1 Sol is unranked in v3.14.0
    no_routes = next(slug for slug, document in bundle.models.items() if not document["plans"])
    assert viewmodel.model_page(bundle, no_routes)["allowanceEvidence"] == []


# --- Bug Hunt ranking ------------------------------------------------------------------------------


def test_bug_hunt_ranking_tab_and_page(bundle, data):
    """The fourth home tab and /rankings/bug-hunt/ carry the rescored board (data/bug_hunt_board.json) unchanged."""

    board = json.loads((data / "bug_hunt_board.json").read_text())
    view = bundle.extras["bugHunt"]
    # Rows carry site-build Plan pricing on top of the board fields (Advisor point 1); board fields themselves are unchanged.
    assert [{k: v for k, v in row.items() if k not in ("plan", "planFrontier")} for row in view["rows"]] == board["rows"]
    assert view["href"] == viewmodel.BUG_HUNT_PATH == "/rankings/bug-hunt/"
    assert view["planPricedRows"] == sum(1 for row in view["rows"] if row["plan"] is not None)
    assert view["planFrontierRows"] == len(view["planFrontier"]) > 0
    assert view["label"] == "Bug Hunt ranking" and view["short"] == "Bug Hunt"
    assert view["unpricedRows"] == [row["id"] for row in board["rows"] if not (row["costUsd"] or 0) > 0]
    assert set(view["costKindLabels"]) >= {row["costKind"] for row in board["rows"]}
    tab = viewmodel.index_page(bundle)["bugHunt"]
    assert tab["rows"] == view["rows"][: viewmodel.HOME_ROWS] and tab["liveRows"] == board["liveRows"]
    assert len(tab["planRows"]) == viewmodel.HOME_ROWS and all(row["plan"] is not None for row in tab["planRows"])
    assert len(tab["json"]["rows"]) == board["pricedRows"] and all(point["costUsd"] > 0 for point in tab["json"]["rows"])
    assert sum(point["frontier"] for point in tab["json"]["rows"]) == board["frontierRows"]
    page = viewmodel.bug_hunt_page(bundle)
    assert page["bugHunt"] is view and [row["id"] for row in page["bugHuntJson"]["rows"]] == [point["id"] for point in tab["json"]["rows"]]
    # Ranked on planted plus unplanted, best first; a tie shares the better rank.
    totals = [row["total"] for row in board["rows"]]
    assert totals == sorted(totals, reverse=True)
    assert all(row["rank"] == 1 + sum(1 for other in totals if other > row["total"]) for row in board["rows"])
