"""Contract tests for the page shapes the templates and scripts read (docs/site-data-contract.md)."""

from __future__ import annotations

import json
import shutil
from pathlib import Path

import pytest

from valuerank import plan_routes, value_v3
from valuerank.paths import DATA
from valuerank.site import export, viewmodel


@pytest.fixture(scope="module")
def data(tmp_path_factory) -> Path:
    target = tmp_path_factory.mktemp("pages") / "data"
    target.mkdir()
    for source in DATA.glob("*.json"):
        shutil.copy2(source, target / source.name)
    return target


@pytest.fixture(scope="module")
def bundle(data):
    return viewmodel.build_bundle(data)


def _matched_livebench(source: dict) -> dict:
    """A copy of the pinned LiveBench document with three rows matched, so the row and flag logic runs on real shapes."""

    document = json.loads(json.dumps(source))
    template = next(iter(document["models"].values()))
    document["models"] = {
        "gpt-6-luna": {**template, "modelId": "gpt-6-luna", "name": "GPT-6 Luna", "livebenchModel": "gpt-6-luna", "matched": True,
                       "overallScore": 71.2, "instructionFollowingScore": 80.0, "costPerSuccessfulTaskUsd": 0.42},
        "gpt-6-astra": {**template, "modelId": "gpt-6-astra", "name": "GPT-6 Astra", "livebenchModel": "gpt-6-astra", "matched": True,
                        "overallScore": 74.5, "instructionFollowingScore": None, "costPerSuccessfulTaskUsd": 0.18},
        "gpt-6-1-sol": {**template, "modelId": "gpt-6-1-sol", "name": "GPT-6.1 Sol", "livebenchModel": None, "matched": False},
        "claude-opus-5-5": {**template, "modelId": "claude-opus-5-5", "name": "Claude Opus 5.5", "livebenchModel": "claude-opus-5-5", "matched": True,
                            "overallScore": 69.0, "instructionFollowingScore": 77.0, "costPerSuccessfulTaskUsd": None},
    }
    return document


def test_livebench_document_lists_matched_rows_with_frontier_flags(bundle, data):
    source = json.loads((data / "livebench.json").read_text())
    doc = bundle.livebench
    assert doc["release"] == source["release"] and doc["observedAt"] == source["observedAt"]
    # The pinned snapshot has no exact match for any cohort configuration, so the published document lists no rows and imputes none.
    sources = {**source["models"], **source.get("supplementalModels", {})}
    assert source["matchedN"] == sum(1 for item in sources.values() if item["matched"]) == 0
    assert doc["rows"] == []
    # The row and flag logic, on a copy of the same document with three matched rows and one unmatched.
    synthetic = viewmodel._livebench({"livebench": _matched_livebench(source)})
    rows = synthetic["rows"]
    assert {"id", "name", "livebenchModel", "overallScore", "instructionFollowingScore", "costPerSuccessfulTaskUsd", "pareto"} <= set(rows[0])
    assert all(row["overallScore"] is not None for row in rows)
    # A matched row is flagged exactly when LiveBench's published Pareto list names it (the list also names models outside the cohort).
    frontier = {viewmodel.slugify(i) for i in source["pareto"]}
    assert all(row["pareto"] is (row["id"] in frontier) for row in rows)
    assert {row["id"] for row in rows if row["pareto"]} == {"gpt-6-luna", "gpt-6-astra"}
    assert "gpt-6-1-sol" not in {row["id"] for row in rows}
    assert rows == sorted(rows, key=lambda row: (row["costPerSuccessfulTaskUsd"] is None, row["costPerSuccessfulTaskUsd"] or 0, row["id"]))
    assert [row["id"] for row in rows] == ["gpt-6-astra", "gpt-6-luna", "claude-opus-5-5"]


def test_export_writes_livebench_json(data, tmp_path):
    written = export.export_public_data(data, tmp_path / "out")
    assert tmp_path / "out" / "livebench.json" in written
    assert json.loads((tmp_path / "out" / "livebench.json").read_text())["rows"] == []
    # With matched rows in the source, the export carries them.
    matched = tmp_path / "matched"
    shutil.copytree(data, matched)
    source = json.loads((data / "livebench.json").read_text())
    (matched / "livebench.json").write_text(json.dumps(_matched_livebench(source)))
    export.export_public_data(matched, tmp_path / "out2")
    assert [row["id"] for row in json.loads((tmp_path / "out2" / "livebench.json").read_text())["rows"]] == ["gpt-6-astra", "gpt-6-luna", "claude-opus-5-5"]


def test_export_writes_frontier_tier_fields_and_model_inclusion(data, tmp_path):
    export.export_public_data(data, tmp_path / "out")
    rankings = json.loads((tmp_path / "out" / "rankings.json").read_text())
    assert {"aaFrontierTier", "aaFrontierConfiguration", "aaFrontierIntelligenceGap", "aaFrontierFootnote"} <= set(rankings["models"][0])
    assert "frontierRule" in rankings["modelInclusion"]
    model_doc = json.loads((tmp_path / "out" / "models" / "gpt-6-1-sol.json").read_text())
    assert {"tier", "configuration", "intelligenceGap", "footnote"} <= set(model_doc["frontier"])


def test_models_index_lists_every_roster_model_ranked_first(bundle, tmp_path):
    page = viewmodel.models_page(bundle)
    models = page["models"]
    # 41 configurations, 20 ranked in the ValueRank (common-leaf) ranking at v3.14.0 (data/scores.json v3.rows).
    assert len(models) == 41
    assert {"slug", "name", "developer", "rank", "overall", "grade", "rankingEligible", "coveragePct"} <= set(models[0])
    ranked = [m for m in models if m["rank"]["plan"] is not None]
    plan_ranks = [m["rank"]["plan"] for m in ranked]
    assert plan_ranks == sorted(plan_ranks) and plan_ranks[0] == 1 and len(ranked) == 20
    # O224: a row ranked on the API basis only would follow the Plan-ranked rows; none does at v3.14.0.
    assert models[:20] == ranked and all(m["rank"] == {"api": None, "plan": None} for m in models[20:])
    # O51: every configuration with the ValueRank ranking's full set has a cost and a rank there.
    assert [m["slug"] for m in models[20:] if m["rankingEligible"]] == []
    assert len(models) == 41 and page["rankedCount"] == 20 and page["unrankedCount"] == 21
    # O184: a subset-workload row, ranked only within its workload, follows the ranked rows. This release has no subset row,
    # so a copy of the data gives GPT-6.2 Sol (max) the engine's outcome for one (v3.14.0: GPT-6.2 Astra (max) is unranked).
    copy = tmp_path / "data"
    copy.mkdir()
    for source in DATA.glob("*.json"):
        shutil.copy2(source, copy / source.name)
    scores = json.loads((copy / "scores.json").read_text())
    astra = next(row for row in scores["v3"]["rows"] if row["id"] == "gpt-6.2-sol")
    astra["cost"].update({"subset": True, "workload": "subset-gpt-6.2-sol"})
    astra["api"].update({"rank": None, "rankWithinWorkload": 1, "rankNote": "O184: ranked only within its own subset workload"})
    astra["planScore"].update({"rank": None, "rankWithinWorkload": 1})
    (copy / "scores.json").write_text(json.dumps(scores))
    moved = viewmodel.models_page(viewmodel.build_bundle(copy))["models"]
    # O184: the 19 other Plan-ranked rows, then GPT-6.2 Sol (max) with its own-workload rank.
    assert [m["rank"]["plan"] is not None for m in moved[:20]] == [True] * 19 + [False] and moved[19]["slug"] == "gpt-6-2-sol"


def test_index_models_carry_the_coverage_object(bundle):
    first = viewmodel.index_page(bundle)["models"][0]
    assert set(first["coverage"]) == {"pct", "costAvailable", "missing", "provisional", "provisionalReasons"}


def test_rankings_columns_use_the_script_catalogue_keys(bundle):
    columns = viewmodel.rankings_page(bundle)["columns"]
    keys = [c["key"] for c in columns]
    assert keys[:7] == ["rank", "name", "overall", "quality", "cost", "grade", "coverage"]
    assert {"developer", "qualityRank", "speed", "ii", "frontierCode", "omniscience"} <= set(keys)
    assert "costComposite" not in keys and "model" not in keys
    assert all(c["sortable"] is True and c["label"] for c in columns)
    assert [c["key"] for c in columns if c["default"]] == keys[:7]


def _expected_worked_example_slugs(models):
    """The documented derivation rule, recomputed independently of the implementation.

    Prefer rows whose route grade is measured or estimate over assumption-graded rows,
    then order by Plan rank (ties by slug); take the first row, then the first later row
    from a different developer."""
    def ordered(rows):
        preferred = [m for m in rows if m["cost"]["route"]["grade"] in ("measured", "estimate")]
        pool = preferred or rows
        return sorted(pool, key=lambda m: (m["rank"]["plan"], m["slug"]))
    eligible = [m for m in models if m["rankingEligible"] and m["rank"]["plan"] is not None and m["cost"]["route"] is not None]
    ranked = ordered(eligible)
    if not ranked:
        return []
    first = ranked[0]
    second = next((m for m in ranked[1:] if m["developer"] != first["developer"]), None)
    return [first["slug"]] + ([second["slug"]] if second else [])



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


def test_plans_worked_example_has_a_models_list(bundle):
    example = viewmodel.plans_page(bundle)["workedExample"]
    expected = _expected_worked_example_slugs(bundle.rankings["models"])
    assert [m["slug"] for m in example["models"]] == expected
    assert bundle.plans["workedExample"] == {"slugs": expected}
    assert {"slug", "name", "apiUsd", "valueMultiple", "planUsd", "routeLabel", "grade", "evidenceLabel", "planFeeUsd"} <= set(example["models"][0])
    # x-72b rework: the identity is asserted for EVERY worked-example row, unconditionally. The cost is scored at the
    # route's comparison multiple (its E74 lower bound when a range is recorded), so that multiple is what is exposed.
    registry = {route["id"]: route for route in json.loads((bundle.data / "plan_cost_routes.json").read_text())["routes"]}
    by_slug = {m["slug"]: m for m in bundle.rankings["models"]}
    assert example["models"]
    for model in example["models"]:
        route = registry[by_slug[model["slug"]]["cost"]["route"]["id"]]
        assert model["comparisonMultiple"] == _scored_multiple(bundle, model["slug"], route)
        assert model["planUsd"] == pytest.approx(model["apiUsd"] / model["comparisonMultiple"])
        assert model["valueMultipleLower"] == route.get("valueMultipleLower")
        if "valueMultipleLower" in route:
            assert model["comparisonMultiple"] == route["valueMultipleLower"] <= model["valueMultiple"]


def test_model_page_selected_route_row_is_scored_at_the_plan_row_multiple(bundle):
    """v-72b2 Medium: a model page's selected route row shows the multiple its Plan cost was scored at (the plan row's
    own multiple, a pooled ``#m<n>`` multiple included) and that cost; every row divides out at its displayed multiple."""

    rows = {r["id"].replace(".", "-"): r for r in json.loads((bundle.data / "scores.json").read_text())["v3"]["rows"]}
    selected_rows = 0
    for slug, page in bundle.models.items():
        for plan in page["plans"]:
            if plan["usdPerRun"] is not None:
                assert plan["usdPerRun"] == pytest.approx(page["cost"]["apiUsd"] / plan["comparisonMultiple"])
            if not plan["selected"]:
                continue
            selected_rows += 1
            scored = rows[slug]["plan"]
            assert plan["comparisonMultiple"] == scored["multiple"], (slug, scored["routeId"])
            assert plan["usdPerRun"] == pytest.approx(page["cost"]["planUsd"]), (slug, scored["routeId"])
    assert selected_rows


def test_plans_page_survives_removal_of_the_first_worked_example_slug(bundle):
    """Blocker 1: the example is derived, so un-ranking the first-chosen slug cannot KeyError."""
    first_slug = bundle.plans["workedExample"]["slugs"][0]
    rankings = json.loads(json.dumps(bundle.rankings))
    plans = json.loads(json.dumps(bundle.plans))
    removed = next(m for m in rankings["models"] if m["slug"] == first_slug)
    assert removed["cost"]["route"] is not None and removed["rank"]["plan"] is not None
    # Remove the row from the ranking entirely, and clear its route elsewhere, as a cohort exit would.
    rankings["models"] = [m for m in rankings["models"] if m["slug"] != first_slug]
    for candidate in plans["candidates"]:
        if candidate["slug"] == first_slug:
            candidate["routeId"] = None
    shrunk = viewmodel.Bundle(**{**bundle.__dict__, "rankings": rankings, "plans": plans})
    models = viewmodel.plans_page(shrunk)["workedExample"]["models"]
    by_slug = {m["slug"]: m for m in shrunk.rankings["models"]}
    assert models, "expected a derived worked example after removing the first-chosen slug"
    assert all(m["slug"] in by_slug for m in models)
    assert all(by_slug[m["slug"]]["rank"]["plan"] is not None for m in models)
    assert all(by_slug[m["slug"]]["cost"]["route"] is not None for m in models)
    assert [m["slug"] for m in models] == _expected_worked_example_slugs(shrunk.rankings["models"])


def test_methodology_worked_example_lists_steps_and_priorities(bundle):
    example = viewmodel.methodology_page(bundle)["workedExample"]
    assert example["name"] and example["steps"] and "rows" not in example
    assert {"label", "weightPct", "normalized", "contribution", "included", "effectiveWeightPct"} <= set(example["steps"][0])
    assert example["qualityCoveragePct"] == 100 and example["missing"] == []  # O36: every ranked row has every leaf
    cost = next(step for step in example["steps"] if step["key"] == "costComposite")
    assert cost["included"] and cost["effectiveWeightPct"] == 25.0


def test_data_page_links_are_absolute_and_include_livebench(bundle):
    paths = [f["path"] for f in viewmodel.data_page(bundle)["files"]]
    assert paths == [
        "/data/rankings.json", "/data/rankings-max.json", "/data/rankings-aicd.json", "/data/models/<slug>.json", "/data/plans.json", "/data/benchmarks.json",
        "/data/benchmarks/terminal-bench-4.json", "/data/rankings-bug-hunt.json", "/data/changelog.json", "/data/livebench.json",
    ]


def test_methodology_worked_example_shows_a_missing_leaf_at_zero_weight(bundle):
    """A row with a leaf missing (none is ranked since O36) is the example of choice; the leaf carries no weight."""

    rankings = json.loads(json.dumps(bundle.rankings))
    first = next(m for m in rankings["models"] if m["rank"]["plan"] == 1)
    first["dims"]["frontierCode"], first["coverage"]["pct"] = None, 92.5
    example = viewmodel.methodology_page(viewmodel.Bundle(**{**bundle.__dict__, "rankings": rankings}))["workedExample"]
    step = next(step for step in example["steps"] if step["key"] == "frontierCode")
    assert example["slug"] == first["slug"] and example["missing"] == [step["label"]]
    assert step["included"] is False and step["effectiveWeightPct"] == 0.0 and step["contribution"] == 0.0


def test_listed_model_page_shows_its_indicative_value_leaves_and_listed_plans(bundle, data):
    """O41 (val-r1 finding 1): a listed-but-not-ranked model (claude-opus-5-6, missing only
    VulcanBench) must not render as data-less: its page carries the listedIndicative
    coverage/quality/views under the O41 label, sourced leaves for every leaf it has
    (missing leaves stay missing), and its plan routes as listed, not ranked."""

    scores = json.loads((data / "scores.json").read_text())
    entry = next(item for item in scores["v3"]["listedIndicative"] if item["id"] == "claude-opus-5-6")
    page = viewmodel.model_page(bundle, "claude-opus-5-6")
    # Coverage in the same unit as ranked rows (pct), nonzero and matching listedIndicative.
    assert page["summary"]["coverage"]["pct"] == pytest.approx(100.0 * entry["coverage"])
    assert page["summary"]["coverage"]["pct"] != 0.0
    assert page["summary"]["coverage"]["missing"] == ["VulcanBench Frontier v4 (archived)"]
    # Indicative block: quality and both basis values from listedIndicative, under O41's label.
    indicative = page["indicative"]
    assert indicative["label"] == value_v3.INDICATIVE_LABEL
    assert indicative["quality"] == pytest.approx(entry["quality"])
    assert page["summary"]["quality"] == pytest.approx(entry["quality"])
    assert indicative["api"]["value"] == pytest.approx(entry["api"]["value"])
    assert indicative["plan"]["value"] == pytest.approx(entry["plan"]["value"])
    assert indicative["api"]["costUsd"] == pytest.approx(entry["api"]["costUsd"])
    assert indicative["plan"]["costUsd"] == pytest.approx(entry["plan"]["costUsd"])
    # Leaves: every non-missing leaf has a value and a source; the missing leaf stays missing.
    leaves = {leaf["key"]: leaf for leaf in page["dimensions"]}
    for key, leaf in leaves.items():
        if key in entry["missing"]:
            assert leaf["value"] is None and leaf["source"] is None and leaf["grade"] == "missing", key
        else:
            assert leaf["value"] is not None and leaf["source"] is not None and leaf["grade"] != "missing", key
    assert leaves["frontierCode"]["value"] == pytest.approx(0.508742171717172)
    assert leaves["hle"]["value"] == pytest.approx(0.759)
    assert leaves["bugHunt"]["value"] == pytest.approx(64.3 + 149.0)
    # Plans: every route naming the model in the registry, shown listed and not ranked.
    routes = json.loads((data / "plan_cost_routes.json").read_text())["routes"]
    expected = {route["id"] for route in routes if "claude-opus-5-6" in (route.get("modelIds") or [])}
    assert expected, "claude-opus-5-6 is named by plan routes in the committed registry"
    assert {plan["id"] for plan in page["plans"]} == expected
    assert all(plan.get("planRank") is None and plan.get("planValue") is None for plan in page["plans"])
    assert all(not plan.get("selected") for plan in page["plans"])


def test_listed_models_show_their_indicative_coverage_in_every_ranking_table_and_the_roster(bundle, data):
    """O41 (val-r2 objection 1): a listed model's row in each ranking table, and its roster entry, carries
    the coverage its own ranking's listedIndicative gives (not 0% with every leaf missing), while rank,
    overall and the evidence grade stay unranked. A listed model absent from a ranking's listedIndicative
    keeps 0% / every leaf missing there."""

    scores = json.loads((data / "scores.json").read_text())
    sections = {"common": scores["v3"], "max": scores["v3Tracks"]["max"], "aicd": scores["v3Tracks"]["aicd"]}
    rankings = {"common": bundle.rankings, "max": bundle.extras["tracks"]["max"].rankings, "aicd": bundle.extras["tracks"]["aicd"].rankings}
    checked = 0
    for track, section in sections.items():
        listed = {item["id"]: item for item in section["listedIndicative"]}
        assert listed, track
        for entry in rankings[track]["models"]:
            model_id = next(source["id"] for source in scores["models"] if viewmodel.slugify(source["id"]) == entry["slug"])
            if entry["rankingEligible"] or model_id in {row["id"] for row in section["rows"]}:
                continue
            coverage = entry["coverage"]
            if model_id in listed:
                item = listed[model_id]
                assert coverage["pct"] == pytest.approx(round(100 * item["coverage"], 2)), (track, model_id)
                assert coverage["pct"] > 0.0, (track, model_id)
                assert coverage["missing"] == [viewmodel.leaf_label(key) for key in item["missing"]], (track, model_id)
                assert coverage["costAvailable"] is (item["api"]["costUsd"] is not None), (track, model_id)
                assert entry["rank"] == {"api": None, "plan": None} and entry["overall"] == {"api": None, "plan": None}
                assert entry["rankingEligible"] is False
                assert entry["grade"] == "missing"
                checked += 1
            else:
                assert coverage["pct"] == 0.0 and coverage["costAvailable"] is False, (track, model_id)
                assert len(coverage["missing"]) == len(viewmodel.q.TRACKS[track]), (track, model_id)
    assert checked >= 3

    def opus(track):
        return next(entry for entry in rankings[track]["models"] if entry["slug"] == "claude-opus-5-6")

    assert opus("common")["coverage"]["pct"] == 90.0
    assert opus("common")["coverage"]["missing"] == ["VulcanBench Frontier v4 (archived)"]
    assert opus("common")["coverage"]["costAvailable"] is True
    assert opus("max")["coverage"]["pct"] == pytest.approx(74.69, abs=0.005)
    assert opus("max")["coverage"]["missing"] == [viewmodel.q.ALL_LEAVES[key].label for key in ("livebench2Overall", "vulcanBench")]
    assert opus("aicd")["coverage"]["pct"] == pytest.approx(76.67, abs=0.005)
    assert len(opus("aicd")["coverage"]["missing"]) == 3
    # The model page and the tables share one label mapping, so they cannot diverge.
    assert viewmodel.model_page(bundle, "claude-opus-5-6")["summary"]["coverage"] == opus("common")["coverage"]
    roster = next(m for m in viewmodel.models_page(bundle)["models"] if m["slug"] == "claude-opus-5-6")
    assert roster["coveragePct"] == 90.0


def test_leaf_sources_name_the_gap_fill_publisher():
    """O36/O37: a supplement names its publisher; a Terminal-Bench leaf on another agent is tbench.ai's gap fill."""

    filled = {"sourceType": "independent", "source": "Cognition (FrontierCode's author)", "url": "https://example.test/fc"}
    assert viewmodel._leaf_source("frontierCode", filled) == {"name": "Cognition (FrontierCode's author)", "url": "https://example.test/fc"}
    assert viewmodel._leaf_source("bugHunt", {"sourceType": "model_provider_claim", "source": "Xiaomi"})["url"] == viewmodel.LEAF_INFO["bugHunt"]["url"]
    assert viewmodel._leaf_source("terminalBench", {"agent": "Terminus 2"})["name"] == viewmodel.TB_GAP_SOURCE
    assert viewmodel._leaf_source("terminalBench", {"agent": "mini-SWE-agent"})["name"] == viewmodel.SOURCE_NAMES["terminalBench"]
    assert viewmodel._leaf_source("gdpval", {})["name"] == viewmodel.AA_SOURCE
