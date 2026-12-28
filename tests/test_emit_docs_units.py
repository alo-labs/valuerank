"""Unit tests for the pure helpers of the Markdown emitter."""

from test_publication import FOOTNOTE, SELECTION
from valuerank import emit_docs as ed
from valuerank.publication import model_inclusion


def test_number_formatters():
    assert ed.fnum(1.234) == "1.23"
    assert ed.fnum(1.234, 1) == "1.2"
    assert ed.fnum(None) == "—"
    assert ed.fnum("x", dash="n/a") == "n/a"
    assert ed.pct(0.1234) == "12.34%"
    assert ed.pct(0.5, 0) == "50%"
    assert ed.pct(None) == "—"
    assert ed.usd(1234.5) == "$1,234.50"
    assert ed.usd(0.12345, 4) == "$0.1235"
    assert ed.usd(None) == "—"
    assert ed.share(0.5734) == "57.3%"
    assert ed.names(["a", "b"]) == "a, b"
    assert ed.names([]) == "none"
    assert ed.series([]) == "none" and ed.series(["a"]) == "a"
    assert ed.series(["a", "b"]) == "a and b" and ed.series(["a", "b", "c"]) == "a, b and c"


def test_markdown_table_aligns_numeric_columns_and_escapes_cells():
    table = ed.markdown_table(["Name", "Value"], [["a|b", 1], ["c\nd", 2.5]], numeric={1}).splitlines()
    assert table == ["| Name | Value |", "|---|---:|", "| a\\|b | 1 |", "| c d | 2.5 |"]
    assert ed.markdown_table(["Only"], []) == "| Only |\n|---|"


def test_component_labels_fall_back_to_the_key():
    assert ed.component_label("coding-agent-index") == "Coding Agent Index"
    assert ed.component_label("unknown-component") == "unknown-component"


def test_configuration_and_model_labels():
    names = {"m": "Model M"}
    assert ed.configuration_label({"id": "m", "effort": "max"}, names) == "Model M (max)"
    assert ed.configuration_label({"id": "m", "effort": None}, names) == "Model M"
    # O33: a ranked sibling's name already carries its effort, which is not repeated.
    assert ed.configuration_label({"id": "s", "effort": "xhigh"}, {"s": "Model M (xhigh)"}) == "Model M (xhigh)"
    entry = {"name": "Model M", "slug": "model-m"}
    assert ed.model_link(entry) == "[Model M](https://valuerank.alolabs.dev/models/model-m/)"
    assert ed.model_link(entry, "Model M (max)") == "[Model M (max)](https://valuerank.alolabs.dev/models/model-m/)"


def entry_with(**cost):
    base = {"subset": False, "partialComponents": [], "notRanked": None, "route": None, "apiUsd": 100.0}
    return {"cost": {**base, **cost}, "coverage": {"provisional": False}}


UNVERIFIED = {"valuationGate": {"outcome": "valuation basis unverified"}}


def test_short_flags_name_every_condition():
    assert ed.short_flags(entry_with(), {}) == "—"
    everything = entry_with(subset=True, partialComponents=["gdp-pdf"], notRanked="not ranked on the Plan basis")
    everything["coverage"]["provisional"] = True
    claimed = {"quality": {"leaves": {"deepswe": {"sourceType": "model_provider_claim"}, "hle": {}, "livebench2Overall": {"recordType": "siteNote"}}}}
    flags = ed.short_flags(everything, {"aaCostCaveat": "note", **UNVERIFIED, **claimed}).split(", ")
    assert sorted(flags) == sorted(["subset cost", "provider-claimed leaf", "site-note leaf", "provisional quality", "partial component", "valuation basis unverified", "AA cost caveat", "not ranked on Plan"])
    assert [word for word, _text in ed.FLAG_LEGEND] == [
        "subset cost", "provider-claimed leaf", "site-note leaf", "provisional quality", "partial component", "valuation basis unverified", "no cost", "AA cost caveat", "not ranked on Plan",
        "route possibly superseded", "fault window",
    ]
    # I78 L5: the selected Plan route's own lifecycle flags.
    from valuerank import plan_routes
    routed = {"plan": {"flags": ["possibly-superseded", plan_routes.FAULT_FLAG]}}
    assert ed.short_flags(entry_with(), routed) == "route possibly superseded, fault window"
    assert ed.short_flags(entry_with(), {"valuationGate": {"outcome": "compatible as captured"}}) == "—"
    assert ed.short_flags(entry_with(), UNVERIFIED) == "valuation basis unverified"


def test_a_row_without_a_cost_is_flagged_no_cost_and_nothing_cost_derived():
    """AGENTS.md: no cost means no value score; "subset cost" and "valuation basis unverified" describe a cost, so they are suppressed."""

    costless = entry_with(subset=True, apiUsd=None)
    costless["coverage"]["provisional"] = True
    assert ed.short_flags(costless, UNVERIFIED) == "provisional quality, no cost"
    assert ed.short_flags(entry_with(apiUsd=None), {}) == "no cost"


def test_short_flags_follow_the_legend_order():
    everything = entry_with(subset=True, partialComponents=["gdp-pdf"], notRanked="not ranked on the Plan basis")
    everything["coverage"]["provisional"] = True
    flags = ed.short_flags(everything, {"aaCostCaveat": "note", **UNVERIFIED}).split(", ")
    legend = [word for word, _text in ed.FLAG_LEGEND]
    assert flags == sorted(flags, key=legend.index)


def test_route_text_names_the_route_or_a_dash():
    assert ed.route_text(entry_with()) == "—"
    route = {"planLabel": "Plan X", "valueMultiple": 10.772, "grade": "measured"}
    assert ed.route_text(entry_with(route=route)) == "Plan X (10.772×, measured)"


def test_run_labels_mark_the_endpoint_heavy_kernel():
    assert ed.run_label({"stratum": "S1", "alternative": False}) == "S1"
    assert ed.run_label({"stratum": "S1", "alternative": True}) == "S1 endpoint-heavy"
    assert ed.run_label({"stratum": "S1T", "alternative": True}) == "S1T recentred"  # O154


def test_rank_change_text_reports_the_largest_moves():
    def label(ids):
        return ", ".join(ids)

    assert ed.rank_change_text({"a": 0, "b": 0}, label) == "no rank changes"
    assert ed.rank_change_text({"a": 2, "b": -2, "c": 1, "d": 0}, label) == "3 rows move; largest move 2 (a, b)"


def test_terminal_bench_and_deepswe_tables():
    tb4 = ed.tb4_table([{"rankLabel": "1", "baseModel": "B", "agent": "A", "resolutionRatePct": 50.0, "uncertaintyPct": 2.0, "tokens": "1M", "costUsd": 1234.4}])
    assert tb4 == "| 1 | B | A | 50.0% ± 2.0% | 1M | $1,234 |"
    unpriced = ed.tb4_table([{"rankLabel": "2", "baseModel": "M", "agent": "A", "resolutionRatePct": 14.5, "uncertaintyPct": 2.9, "tokens": "9.0B", "costUsd": None}])
    assert unpriced == "| 2 | M | A | 14.5% ± 2.9% | 9.0B | — |"
    rows = ed.deepswe_chart_table([
        {"sourceOrder": 1, "agent": "A", "model": "M", "effort": "high", "scorePct": 50.0, "valueRankModelId": "x", "matchNote": "ok"},
        {"sourceOrder": 2, "agent": "B", "model": "N", "scorePct": 40.0, "matchStatus": "not_selected"},
    ]).splitlines()
    assert rows == ["| 1 | A | M | high | 50.0% | Exact: x | ok |", "| 2 | B | N | not shown | 40.0% | not selected | — |"]


def test_model_inclusion_markdown_lists_rules_facts_families_and_footnotes():
    text = ed.model_inclusion_markdown(model_inclusion(SELECTION, [{"name": "Haiku", "aaFrontierFootnote": FOOTNOTE}]))
    assert text.startswith("## Model inclusion\n")
    assert "**Frontier rule.**" in text and "**Near-frontier rule.**" in text
    assert "Chart observed 2026-10-17T18:48:27Z" in text and "Within 3 Index points of the frontier at its cost." in text
    assert "- GPT-6 Luna: GPT-6 Luna (max)" in text
    assert "- Gemini 4 Argon: Gemini 4 Argon (high), 2 Index points below the frontier" in text
    assert "- GPT-6 Astra: GPT-6 Astra (xhigh), 1.5 Index points below the frontier" in text
    assert f"AA footnote (Haiku): {FOOTNOTE}" in text


def test_model_inclusion_markdown_says_one_index_point_in_the_singular():
    selection = {"nearFrontierFamilies": [{"family": "F", "configuration": "F (high)", "intelligenceGap": 1}]}
    assert "- F: F (high), 1 Index point below the frontier" in ed.model_inclusion_markdown(model_inclusion(selection, []))


def test_model_inclusion_markdown_with_no_data_renders_only_the_rules():
    text = ed.model_inclusion_markdown(model_inclusion(None, []), level="###")
    assert text.startswith("### Model inclusion")
    assert "Frontier families" not in text and "Near-frontier families" not in text and "footnote" not in text
    assert "Near-frontier rule" in text


def test_basis_notes_sentence_agrees_with_the_chart_observed_date():
    """Val-r1 finding 6: the AA-dependence sentence in the basis notes dates AA's observation
    from the chart capture (scores.frontierSelection.capturedAt, the "Chart observed" instant),
    not from the scores build stamp, so methodology's two AA-observed dates agree."""

    import json
    import re
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    scores = json.loads((root / "data" / "scores.json").read_text())
    chart_observed = scores["frontierSelection"]["capturedAt"]
    assertion = model_inclusion(scores.get("frontierSelection"), scores["models"])["observation"]
    assert assertion.startswith(f"Chart observed {chart_observed}")

    class Facts:
        pass

    facts = Facts()
    facts.scores = scores
    notes = ed.basis_notes(facts)
    assert notes["observedAt"] == chart_observed[:10]
    assert notes["observedAt"] != scores["observedAt"][:10]
    match = re.search(r"observed (\d{4}-\d{2}-\d{2})", notes["aaDependence"])
    assert match and match.group(1) == chart_observed[:10]
    assert f"observed {scores['observedAt'][:10]}" not in notes["aaDependence"]


def test_plan_amount_text_names_the_kind_and_the_donor():
    amount = {"amountUsd": 1178.0, "feePeriod": "month", "amountKind": "measured-workload capacity", "donorRouteId": None}
    assert ed.plan_amount_text(amount) == "$1,178 per month: measured-workload capacity"
    assert ed.plan_amount_text({**amount, "amountUsd": None, "donorRouteId": "d"}) == "fee not established: measured-workload capacity from d"
    assert ed.plan_amount_text(None) == "—"


def test_agreement_text_reports_tau_or_the_undefined_status():
    defined = {"label": "quality agreement", "tau": 0.5, "interval": [0.1, 0.8], "panel": ["a", "b", "c"], "status": "defined"}
    assert ed.agreement_text(defined) == "quality agreement: Kendall tau 0.50 (interval 0.10 to 0.80) on 3 rows."
    undefined = {"label": "x", "tau": None, "interval": None, "panel": ["a"], "status": "undefined (panel too small)"}
    assert ed.agreement_text(undefined) == "x: undefined (panel too small); panel of 1 rows."


def test_dispersion_text_shows_the_sd_and_covariance_term():
    assert ed.dispersion_text({"status": "defined", "valueSd": 1.234, "covarianceTerm": -0.05}) == "1.23 (-0.05)"
    assert ed.dispersion_text({"status": "no scenario SD defined"}) == "no scenario SD defined"


class StubFacts:
    """The slice of emit_docs.Facts the cost-diagnostics section reads."""

    def __init__(self, diagnostics, **v3):
        self.v3 = {"diagnostics": diagnostics, **v3}
        self.scores, self.tb4 = {"models": []}, {"rows": []}

    @staticmethod
    def labels(row_ids):
        return ", ".join(row_ids)

    @staticmethod
    def label(row_id):
        return row_id


def cost_world(**overrides):
    diagnostics = {
        "basketReadiness": {"pricedMixCoverage": 2 / 3, "pricedLeaves": ["terminalBench", "hle"], "components": {"coding-agent-index": {"status": "pending capture"}, "scicode": {"status": "admitted"}}},
        "sweCompanion": {"rows": {"a": {"flag": True}, "b": {"flag": False}}},
        "costedBarLadder": {"excluded": ["a"], "population": 2, "levels": [50.0, 45.04, 55.0]},
        "matchedCost": {"status": "evaluated", "pricedQualityWeight": 0.5, "reversals": [["a", "b"]], "warnings": []},
        "commonLeaf": {"sparseLeaves": [], "barReach": [], "bases": {basis: {"rankChanges": {"changes": {}}} for basis in ("api", "plan")}, "rows": {}, "flagged": []},
        "frontierAnchors": {"status": "evaluated", "references": ["a", "b"], "bases": {basis: {"rankChanges": {"changes": {"a": 1, "b": -1}}, "exchangeRate": {"valuePointsPerCostDoubling": 3.0}, "frozenExchangeRate": {"valuePointsPerCostDoubling": 3.5}} for basis in ("api", "plan")}, "bar": {"status": "unavailable: fewer than 2 non-provisional frontier-family configurations"}},
        "familyPrimary": {"status": "evaluated", "population": ["a", "b"], "references": ["a", "b"],
                          "ladder": [{"level": 58.27}, {"level": 50.01}, {"level": 60.88}], "frozenLadder": [{"level": 56.7}, {"level": 48.06}, {"level": 60.88}],
                          "bases": {basis: {"rankChanges": {"changes": {"a": 1, "b": -1}}, "exchangeRate": {"valuePointsPerCostDoubling": 3.04}, "frozenExchangeRate": {"valuePointsPerCostDoubling": 2.74}} for basis in ("api", "plan")}},
        "costComponentFamily": [
            {"component": "scicode", "bases": {basis: {"recalibrated": {"rankChanges": {"changes": {"a": 1, "b": -1}}, "exchangeRate": {"valuePointsPerCostDoubling": 5.0}}} for basis in ("api", "plan")}},
            {"component": "coding-agent-index", "status": "not in the admitted basket"},
            {"component": "gdpval", "bases": {basis: {"recalibrated": {"status": "unavailable: fewer than 2 eligible references (E160, E184, O157)"}} for basis in ("api", "plan")}},
        ],
        "subsetBridges": [{
            "subsetRows": ["s"], "missingComponents": ["coding-agent-index"], "pairedRows": ["a", "b"],
            "missingExpenditureShare": {"coding-agent-index": {"median": 0.4, "min": 0.1, "max": 0.6, "n": 2}, "other": {"median": None, "min": None, "max": None, "n": 0}},
            "bases": {"api": {"status": "evaluated", "valueDifference": {"median": -1.0, "min": -2.0, "max": 0.5}, "rankChanges": {"changes": {"a": 0, "b": 0}}},
                      "plan": {"status": "unavailable: fewer than 2 complete-evidence references"}},
        }],
    }
    diagnostics.update(overrides)
    currency = {"lifetime": "until the next re-freeze", "bars": [{"level": 56.7, "reachN": 18, "populationN": 35}], "currentLadder": [{"level": 56.7}], "flag": None}
    rows = [{"id": row_id, "quality": {"leaves": {}}, "plan": plan} for row_id, plan in
            (("a", {"mixCheck": "mix unidentified"}), ("b", {"mixCheck": "mix unidentified"}), ("c", {"mixCheck": "mix not reported"}), ("d", None))]
    observed = {"status": "evaluated", "bars": [{"bar": "bar:x", "possibleQualifierN": 17, "confirmedQualifierN": 5, "confirmedCheapest": None, "possibleCheapest": ["a", "b"]},
                                                {"bar": "bar:y", "possibleQualifierN": 3, "confirmedQualifierN": 3, "confirmedCheapest": "a", "possibleCheapest": ["a"]}]}
    policy = {"bars": [{"id": "bar:x", "level": 56.7}, {"id": "bar:y", "level": 60.9}]}
    required = {"status": "evaluated", "bars": [{"bar": "bar:x", "level": 56.7, "rows": [{"row": "a", "required": 27.3, "missing": ["frontierCode", "terminalBench"]}, {"row": "b", "required": None, "missing": []}]}]}
    return StubFacts(diagnostics, barCurrency=currency, rows=rows, observedRangeBars=observed, barPolicy=policy, requiredMissingScores=required)


def test_cost_diagnostics_markdown_covers_readiness_family_and_subset_bridges():
    text = ed.cost_diagnostics_markdown(cost_world())
    assert "priced leaves cover 67% of nominal quality weight (Terminal-Bench 4.1 (AA run), HLE-Diamond)" in text and "pending components: Coding Agent Index" in text
    assert "flagged far from the median ratio: a." in text and "reversals with separated intervals: 1" in text
    assert "have no cost (a); without them (2 rows) the ladder (headline, lower quartile, upper quartile) would be 50.0 / 45.0 / 55.0." in text
    assert ed.costed_ladder_text({"excluded": [], "population": 3, "levels": []}, StubFacts({})).endswith("today every such row has a cost, so the ladder is unchanged.")
    assert "| Coding Agent Index | — | — | — |" in text and "2 rows move; largest move 1" in text
    assert "values change by -1.00 points (median; -2.00 to 0.50)" in text
    assert "is 40% of the full basket (median; 10% to 60% over 2 rows)" in text and "other: no expenditure evidence" in text
    assert "Plan: unavailable: fewer than 2 complete-evidence references" in text and "the direction of its subset effect is not known" in text
    assert "anchors rebuilt from the 2 frontier and near-frontier references move API 2 rows move" in text and "(value points per cost doubling 3.00 vs 3.50 frozen)" in text
    quiet = ed.cost_diagnostics_markdown(cost_world(subsetBridges=[], matchedCost={"status": "unidentified (priced quality weight below 40%)"}, sweCompanion={"rows": {}},
                                                    frontierAnchors={"status": "unavailable: fewer than 2 frontier-family references", "bar": {"status": "unavailable"}}))
    assert "- **Frontier-families anchors (E187, diagnostic):** unavailable: fewer than 2 frontier-family references." in quiet
    assert "the ladder (headline, lower quartile, upper quartile) would be 58.3 / 50.0 / 60.9 against 56.7 / 48.1 / 60.9 frozen; anchors rebuilt from its 2 references move API 2 rows move" in text
    assert "(value points per cost doubling 3.04 vs 2.74 frozen)." in text
    assert ed.search_gap_text({"reportingWindow": {"end": "2026-10-21"}, "searchCutoff": "2026-10-08"}) == "; end-user reports were last searched on 2026-10-08, so reports dated in the 13 days after it were not searched"
    assert ed.search_gap_text({"reportingWindow": {"end": "2026-10-21"}, "searchCutoff": "2026-10-21"}) == ed.search_gap_text({"reportingWindow": {"end": "2026-10-21"}}) == ""
    assert "- **Bar currency (E207, informational):** rows reaching each frozen bar: quality 56.7: 18 of 35; the current population would freeze 56.7; lifetime until the next re-freeze; no staleness flag." in text
    assert "- **Token mix (E208):** 1 selected routes: mix not reported; 2 selected routes: mix unidentified." in text
    stale = ed.bar_currency_text({"lifetime": "l", "bars": [], "currentLadder": [], "flag": "headline bar below"})
    assert "no bar frozen; the current population would freeze unavailable" in stale and stale.endswith("flag: headline bar below.")
    assert ed.mix_check_text([{"plan": None}]) == "- **Token mix (E208):** no selected Plan route."
    assert ("- **Observed-range sensitivity (E219, not evidence; no label changes):** with each missing leaf inside the cohort's observed range for that leaf, "
            "quality 56.7: 17 can qualify, 5 confirmed; possibly cheapest a, b; quality 60.9: 3 can qualify, 3 confirmed; a confirmed cheapest.") in text
    assert ed.observed_range_text({"status": "unavailable: no bar"}, StubFacts({})).endswith("unavailable: no bar.")
    assert ("- **What would settle the headline bar (E221, not a claim):** rows that can but need not reach quality 56.7, with the mean score their missing leaves would need: "
            "a 27.3 (FrontierCode 2.0, Terminal-Bench 4.1 (AA run)); b (no missing leaf; reporting precision only).") in text
    assert ed.required_scores_text({"status": "evaluated", "bars": [{"bar": "x", "level": 50.0, "rows": []}]}, StubFacts({})).endswith("no row is open at quality 50.0.")
    assert ed.required_scores_text({"status": "evaluated", "bars": []}, StubFacts({})).endswith("no bar.")
    assert ed.required_scores_text({"status": "unavailable: x", "bars": []}, StubFacts({})).endswith("unavailable: x.")
    lone = ed.family_primary_text({"status": "unavailable: fewer than 2 family-primary references", "population": ["a"], "references": ["a"], "ladder": [], "frozenLadder": []}, StubFacts({}))
    assert lone.endswith("would be unavailable against unavailable frozen; anchors unavailable: fewer than 2 family-primary references.")
    # O157: a Plan rebuild without two measured references says so instead of a rank change.
    rate = {"valuePointsPerCostDoubling": 1.0}
    partial = ed.family_primary_text({"status": "evaluated", "population": ["a"], "references": ["a", "b"], "ladder": [], "frozenLadder": [],
                                      "bases": {"api": {"rankChanges": {"changes": {}}, "exchangeRate": rate, "frozenExchangeRate": rate},
                                                "plan": {"status": "unavailable: fewer than 2 measured references (O157)"}}}, StubFacts({}))
    assert partial.endswith("Plan anchors unavailable: fewer than 2 measured references (O157).")
    assert "No row is scored on a subset workload." in quiet and "unidentified (priced quality weight below 40%)." in quiet and "flagged far from the median ratio: none." in quiet


def test_policy_bar_text_covers_each_outcome():
    """E199: the frontier-families bar sentence for unavailable, unresolved, confirmed and non-unique results."""

    class Facts:
        label = staticmethod(lambda row_id: row_id.upper())
        labels = staticmethod(lambda row_ids: ", ".join(row_id.upper() for row_id in row_ids))

    bar = {"level": 55.04}
    assert ed.policy_bar_text({"status": "unavailable: too few"}, Facts).endswith("unavailable: too few.")
    unresolved = {"status": "evaluated", "population": ["a", "b"], "bar": bar, "api": {"status": "unresolved"}}
    assert ed.policy_bar_text(unresolved, Facts).endswith("quality 55.0 over 2 configurations; API main workload unresolved.")
    confirmed = {**unresolved, "api": {"status": "certified", "confirmedCheapest": "a", "possibleCheapest": ["a"], "comparison": "compares 2 configurations that can qualify"}}
    assert "cheapest at or above it on the API main workload: A (confirmed) (compares 2" in ed.policy_bar_text(confirmed, Facts)
    open_ = {**unresolved, "api": {**confirmed["api"], "confirmedCheapest": None, "possibleCheapest": ["a", "b"]}}
    assert "not unique; possibly A, B" in ed.policy_bar_text(open_, Facts)


def test_coding_share_text_reports_the_median_coding_share():
    """E200: coding and terminal tasks' share of the basket's cost, over full-basket rows only."""

    def row(costs, full=True):
        return {"cost": {"fullCost": full, "costUsd": sum(costs.values()), "components": list(costs),
                         "componentsDetail": {key: {"costUsd": value} for key, value in costs.items()}}}

    rows = [row({"coding-agent-index": 40.0, "gdpval-aa": 60.0}), row({"coding-agent-index": 10.0, "frontiercode-2-0": 10.0, "gdpval-aa": 80.0}), row({"gdpval-aa": 5.0}, full=False)]
    text = ed.coding_share_text({"rows": rows, "admission": {"admitted": ["gdpval-aa"]}})
    assert "make up 30% of the basket's cost (median over 2 configurations with the full basket; 20% to 40%)" in text and "SWE-Atlas" not in text
    # O50: SWE-Atlas QnA's share is stated only while the Coding Agent Index is in the basket.
    with_index = ed.coding_share_text({"rows": rows, "admission": {"admitted": ["coding-agent-index", "gdpval-aa"]}})
    assert "SWE-Atlas QnA (124 of its 322 tasks) has no quality leaf either" in with_index
    assert ed.coding_share_text({"rows": rows[2:], "admission": {"admitted": []}}) == ""
    # E343: with Terminal-Bench-Science admitted, the share is also printed with its terminal tasks counted.
    science = [row({"frontiercode-2-0": 20.0, "terminal-bench-science": 30.0, "gdpval-aa": 50.0})]
    both = ed.coding_share_text({"rows": science, "admission": {"admitted": ["frontiercode-2-0", "terminal-bench-science", "gdpval-aa"]}})
    assert "make up 20% of the basket's cost" in both and "with Terminal-Bench-Science's terminal tasks, whose quality O136 files under science, 50% (50% to 50%; E343)" in both


def test_displayed_cheapest_sentences_name_the_row_or_none():
    """E203: one sentence per basis, each bar with its cheapest row and cost, or none."""

    class Facts:
        labels = staticmethod(lambda row_ids: ", ".join(row_ids))
        v3 = {"displayedCheapest": {basis: {"bars": [
            {"level": 50.0, "cheapest": ["a"], "costUsd": 12.0, "qualifierN": 3},
            {"level": 70.0, "cheapest": [], "costUsd": None, "qualifierN": 0},
        ]} for basis in ("api", "plan")},
              "diagnostics": {"gapFillBars": {"bases": {"api": [], "plan": []}}}}

    api, plan = ed.displayed_cheapest_sentences(Facts)
    assert api == "API basis, displayed record (not a claim; E203): cheapest at or above quality 50.0: a ($12.00 per basket run; 3 reach it); at or above quality 70.0: none."
    assert plan.startswith("Plan basis, displayed record")
    # O44 companions, E234 fill sensitivity and O43's scope note appear only when present.
    for basis in ("api", "plan"):
        Facts.v3["displayedCheapest"][basis]["margin"] = 4.5
        Facts.v3["displayedCheapest"][basis]["bars"][0]["margin"] = {"level": 54.5, "cheapest": ["b"], "costUsd": 20.0, "qualifierN": 2}
        Facts.v3["displayedCheapest"][basis]["bars"][1]["margin"] = {"level": 74.5, "cheapest": [], "costUsd": None, "qualifierN": 0}
    Facts.v3["diagnostics"]["gapFillBars"]["bases"]["api"] = [{"level": 50.0, "survives": False}]
    Facts.v3["listedIndicative"] = [{"name": "Listed X"}]
    sentences = ed.displayed_cheapest_sentences(Facts)
    assert sentences[1] == ("API basis, noise-margin companion (O44; each bar plus 4.5 quality points, so the bar's own configuration cannot decide it): "
                            "cheapest at or above quality 54.5: b ($20.00 per basket run); at or above quality 74.5: none.")
    assert sentences[-2].endswith("at API quality 50.0.") and sentences[-1].endswith("(O43): Listed X.")
    # O171 noise companion and O172 ValueRank answer (O226), when present.
    Facts.v3["displayedCheapest"]["api"]["bars"][0]["noise"] = {"status": "contested: x", "delta": 2.5, "contestedBy": ["c"]}
    Facts.v3["displayedCheapest"]["api"]["bars"][1]["noise"] = None
    Facts.v3["displayedCheapest"]["plan"]["bars"][0]["noise"] = {"status": "screen passed: y", "delta": 4.0, "contestedBy": [], "cheaperCompared": 3}
    Facts.v3["commonAnswer"] = {"bases": {"api": [{"level": 48.0, "cheapest": ["low"]}, {"level": 66.0, "cheapest": []}]}}
    added = ed.displayed_cheapest_sentences(Facts)
    assert "API basis, ValueRank ranking at the same bar positions (O172, O226; its own bar levels; a displayed record, not a claim): cheapest at or above quality 48.0: low; at or above quality 66.0: none." in added
    assert any(item.startswith("API basis, pointwise noise-margin screen (O171") and item.endswith("at or above quality 50.0: contested (contested by c).") for item in added)
    assert any(item.endswith("at or above quality 50.0: screen passed, 3 cheaper rows compared.") for item in added)
    assert ed.basket_runs_text({"amountUsd": 1178.0, "feePeriod": "month"}, 9373.65) == "0.13 per month"
    assert ed.basket_runs_text(None, 10.0) == ed.basket_runs_text({"amountUsd": None}, 10.0) == ed.basket_runs_text({"amountUsd": 5.0}, None) == "—"


def test_cross_harness_text_lists_or_says_none():
    """E224: the Bug Hunt cross-harness sentence."""

    class Facts:
        names = {"g": "Gemini"}
        scores = {"models": [{"id": "g", "rankingEligible": True, "bugHuntCrossHarness": [{"harness": "A CLI", "fixedOf105": 40.7, "runs": 3}, {"harness": "B CLI", "fixedOf105": 33.0, "runs": 1}]},
                             {"id": "h", "rankingEligible": False, "bugHuntCrossHarness": [{"harness": "A", "fixedOf105": 1.0, "runs": 1}]}]}

    # A scoreboard row without an unplanted count shows its planted bugs fixed.
    assert ed.cross_harness_text(Facts) == ("Cross-harness results at the same effort, planted plus unplanted bugs fixed (E224, O163, diagnostic): "
                                            "Gemini: A CLI 40.7 (3 runs), B CLI 33.0 (1 run).")
    # O163: with the scoreboard's unplanted count, each harness shows the leaf's value, planted plus unplanted.
    Facts.scores["models"][0]["bugHuntCrossHarness"][0].update(extras=4.3, totalFound=45.0)
    assert ed.cross_harness_text(Facts).endswith("Gemini: A CLI 45.0 (3 runs), B CLI 33.0 (1 run).")
    Facts.scores = {"models": []}
    assert ed.cross_harness_text(Facts).startswith("No ranked configuration has Bug Hunt results on two harnesses")


def test_selected_agents_text_counts_in_registered_order():
    """E225: cohort rows per selected Terminal-Bench agent."""

    class Facts:
        scores = {"models": [{"id": "claude-opus-5-5", "aaVariant": "max", "rankingEligible": True},
                             {"id": "gpt-6-astra", "aaVariant": "max", "rankingEligible": True},
                             {"id": "glm-5.3", "aaVariant": "max", "rankingEligible": False}]}

    rows = [{"model": "Opus 5.5 (max)", "agent": "Claude Code"}, {"model": "GPT-6 Astra (max)", "agent": "Codex"}]
    assert ed.selected_agents_text(Facts, {"rows": rows}).endswith("(E225): Claude Code 1, Codex 1.")
    assert ed.selected_agents_text(Facts, {"rows": []}).endswith("(E225): none.")


def test_common_leaf_and_harness_texts():
    """E226/E227 diagnostic sentences."""

    class Facts:
        label = staticmethod(lambda row_id: row_id.upper())
        labels = staticmethod(lambda row_ids: ", ".join(row_id.upper() for row_id in row_ids))
        tb4 = {"rows": [{"model": "Opus 5.5 (max)", "agent": "Claude Code"}]}
        # O37: the Terminal-Bench leaf's agent is its provenance (AA's own run), not tbench.ai's row.
        v3 = {"rows": [{"id": "claude-opus-5-5", "quality": {"leaves": {"terminalBench": {"agent": "mini-SWE-agent"}}}}, {"id": "x", "quality": {"leaves": {}}}]}
        scores = {"models": [{"id": "claude-opus-5-5", "aaVariant": "max", "rankingEligible": True, "bugHunt": {"matched": True, "harness": "Claude Code"}},
                             {"id": "x", "rankingEligible": True, "bugHunt": {"matched": False, "harness": "Codex CLI"}},
                             {"id": "y", "rankingEligible": False}]}

    diagnostic = {"sparseLeaves": ["frontierCode"], "barReach": [{"level": 56.7, "displayedReachN": 18, "commonLeafReachN": 20}],
                  "bases": {basis: {"rankChanges": {"changes": {"a": 2, "b": -2}}} for basis in ("api", "plan")},
                  "rows": {"a": {"effect": -5.04}}, "flagged": ["a"]}
    text = ed.common_leaf_text(diagnostic, Facts)
    assert "(FrontierCode 2.0), API 2 rows move; largest move 2 (A, B)" in text and "quality 56.7: 18 → 20" in text and text.endswith("A -5.0.")
    assert ed.common_leaf_text({**diagnostic, "sparseLeaves": [], "flagged": []}, Facts).endswith("one cost doubling's worth: none.")
    assert ed.harness_by_leaf_text(Facts) == "- **Harness by leaf (E227):** Terminal-Bench: mini-SWE-agent 1; Bug Hunt: Claude Code 1; VulcanBench: none."
    Facts.scores = {"models": []}
    assert ed.harness_by_leaf_text(Facts).endswith("VulcanBench: none.")


def test_gap_fill_and_incomplete_texts_without_rows():
    """E234/O36: with no gap fill and no listed configuration the sentences say so or are omitted."""

    class Facts:
        v3 = {"incompleteEvidence": []}
        scores = {"models": []}
        label = staticmethod(lambda row_id: row_id.upper())
        labels = staticmethod(lambda row_ids: ", ".join(row_id.upper() for row_id in row_ids))

    assert ed.gap_fill_text({"rows": {}, "bases": {}}, Facts).endswith("no ranked row has a leaf from another party or the provider.")
    filled = {"rows": {"claude-opus-5-5": ["frontierCode"]}, "bases": {basis: {"rankChanges": {"changes": {"claude-opus-5-5": -1}}} for basis in ("api", "plan")}}
    assert ed.gap_fill_text(filled, Facts) == ("- **Gap-fill removal (E234, diagnostic; scores unchanged):** with these leaves removed and the rest renormalised — "
                                               "CLAUDE-OPUS-5-5 (FrontierCode 2.0) — API 1 row moves; largest move 1 (CLAUDE-OPUS-5-5); Plan 1 row moves; largest move 1 (CLAUDE-OPUS-5-5).")
    assert ed.incomplete_text(Facts) == ""
    Facts.v3 = {"incompleteEvidence": [{"id": "x", "name": "X", "missing": ["bugHunt"]}]}
    Facts.scores = {"models": [{"id": "x", "rankingInclusionReasons": ["Required AA Intelligence Index versus total-evaluation-cost frontier family"]}]}
    assert ed.incomplete_text(Facts).endswith("(O36, O38): X (an AA frontier family; no Bug Hunt Bench).")


def test_gap_fill_bars_text_says_whether_each_bar_survives():
    """E234: the displayed-record cheapest row with fills as published, removed and lowered by the offset."""

    class Facts:
        labels = staticmethod(lambda row_ids: ", ".join(row_ids))

    same = {"level": 55.3, "published": ["a"], "removed": ["a"], "lowered": ["a"], "survives": True}
    flip = {"level": 59.6, "published": ["a"], "removed": [], "lowered": ["b"], "survives": False}
    text = ed.gap_fill_bars_text({"meanOffset": 2.53, "bases": {"api": [same], "plan": [flip]}}, Facts)
    assert "third-party fills minus the signed mean offset +2.5 points (third party minus AA)" in text and "API quality 55.3: a in all three" in text
    assert text.endswith("Plan quality 59.6: a as published, none with the fills removed, b with third-party fills moved onto AA's scale by the signed offset.")
    assert "no measured offset" in ed.gap_fill_bars_text({"meanOffset": None, "bases": {"api": [], "plan": []}}, Facts)


def test_band_and_listed_indicative_texts():
    """O42 bands print as a rank range (or one rank); O41's table is omitted when nothing is listed."""

    class Facts:
        # O48: a configuration's Plan band is its own plan row's; I28: a band resting on a transfer is marked.
        v3 = {"listedIndicative": [], "rows": [{"id": "x", "planRowId": "x@pro"}],
              "diagnostics": {"rankSeparability": {"plan": {"bands": {"x@pro": [3, 3], "y@pro": [2, 4]}}, "api": {"bands": {"x": [1, 4]}},
                                                   "planAssumedRouteRows": ["y@pro"]}}}

    assert ed.listed_indicative_text(Facts) == ""
    assert ed.band_text(Facts, "x") == "3 / 1–4" and ed.band_text(Facts, "y") == "— / —"
    assert ed.band_text(Facts, "y@pro") == "2–4† / —"


def test_open_web_plan_row_and_costed_ladder_texts():
    """E240's discovery step, O48's plan-row table and I28's ladder sensitivity."""

    assert ed.open_web_text(None) == "—"
    step = {"searchedOn": "2026-10-23", "queries": ["q1", "q2"], "candidates": [{"resolution": "reject"}, {"resolution": "register"}]}
    assert ed.open_web_text(step) == "2026-10-23: 2 queries, 2 candidates (1 registered, 1 rejected)"

    class Facts:
        v3 = {"planRows": [
            {"id": "x@pro", "configurationId": "x", "plan": "Pro", "multiple": 2.5, "costUsd": 4.0, "value": 61.0, "quality": 70.0, "grade": "controlled", "rank": 1},
            {"id": "y@plus", "configurationId": "y", "plan": "Plus", "multiple": 2.0, "costUsd": 9.0, "value": 50.0, "quality": 60.0, "grade": "assumption", "rank": 2},
            {"id": "z@plus", "configurationId": "z", "plan": "Plus", "multiple": 2.0, "costUsd": None, "value": None, "quality": 60.0, "grade": "assumption", "rank": None},
        ], "diagnostics": {"rankSeparability": {"plan": {"bands": {"x@pro": [1, 2]}}, "planAssumedRouteRows": ["x@pro"]}}}
        # O224: w is ranked on the API basis but has no Plan route; v has neither.
        ranked = [{"slug": "w", "cost": {"notRanked": "no route"}, "rank": {"api": 3}}, {"slug": "v", "cost": {"notRanked": "no route"}, "rank": {"api": None}},
                  {"slug": "x", "cost": {"notRanked": None}, "rank": {"api": 1}}]

        @staticmethod
        def label(model_id):
            return model_id.upper()

        @staticmethod
        def source_id(entry):
            return entry["slug"]

    table = ed.plan_rows_table(Facts)
    assert "| 1 | X | Pro | 2.5× | $4.00 | 61.0 | 70.0 | controlled | 1–2† |" in table
    assert "| 2 | Y | Plus | 2× | $9.00 | 50.0 | 60.0 | assumption | — |" in table and "| Z |" not in table
    assert table.endswith("Not ranked on the Plan basis (no admitted plan route, owner decision O224; every cell searched in four stages, O222): W. "
                          "It stays ranked on the API basis.")
    Facts.ranked = Facts.ranked[2:]
    assert ed.plan_rows_table(Facts).endswith("Every configuration ranked on the API basis has an admitted plan route.")

    class Labels:
        @staticmethod
        def labels(ids):
            return ", ".join(ids)

    assert ed.costed_ladder_text({"excluded": [], "population": 3, "levels": []}, Labels).endswith("the ladder is unchanged.")
    assert ed.costed_ladder_text({"excluded": ["w"], "population": 2, "levels": [50.0, 40.0, 60.0]}, Labels).endswith(
        "(w); without them (2 rows) the ladder (headline, lower quartile, upper quartile) would be 50.0 / 40.0 / 60.0.")
    assert "would be unavailable" in ed.costed_ladder_text({"excluded": ["w"], "population": 1, "levels": []}, Labels)


def test_influence_text_explains_a_negative_cost_allocation_and_workload_dash():
    """E196: a negative covariance allocation means cost offsets quality; a row without a cost has no workload."""

    def v3(api, plan):
        return {"costInfluence": {basis: {"commonWorkload": {"varianceAllocation": {"cost": share}}} for basis, share in (("api", api), ("plan", plan))}}

    negative = ed.influence_text(v3(-0.12, 0.3))
    assert "covariance allocation of value variance is -12% on the API basis and 30% on the Plan basis" in negative
    assert "cost accounts for 40% of the variance in API value and 30% in Plan value, because quality scores spread more than cost scores" in ed.influence_text(v3(0.4, 0.3))
    assert "60% of the variance in API value and 70% in Plan value, because cost scores spread more than quality scores" in ed.influence_text(v3(0.6, 0.7))
    assert "64% of the variance in API value and 3% in Plan value, because cost scores spread more than quality scores on the API basis and less on the other" in ed.influence_text(v3(0.64, 0.03))
    assert "because cost scores spread more than quality scores on the Plan basis and less on the other" in ed.influence_text(v3(0.2, 0.9))
    # O179: a negative allocation on a basis prints the banner for that basis only.
    assert ed.negative_cost_banner(v3(-0.12, 0.3)) == ("\n\n**API basis: higher-cost configurations tend to score higher here because their quality "
                                                       "differences outweigh their cost penalties (cost's covariance allocation of value variance is -12%); at "
                                                       "equal quality, lower cost never lowers the value score. For the cheapest configuration meeting a quality "
                                                       "level, use cheapest-above-bar (O179, O180; weights unchanged).**")
    assert ed.negative_cost_banner(v3(0.4, 0.3)) == "" and ed.negative_cost_banner(v3(None, -0.5)).startswith("\n\n**Plan basis:")
    assert ed.workload_text({"cost": {"apiUsd": None}}) == ed.DASH
    assert ed.influence_text(v3(0.4, 0.3), short=True) == "; 40% of API and 30% of Plan value variance"
    above = ed.influence_text(v3(1.2, 0.3))
    assert "is 120% on the API basis and 30% on the Plan basis; an allocation above 100% means quality's is negative" in above


def test_outside_roster_text_counts_roster_models_outside_the_cohort():
    """O132: with roster models outside the cohort the sentence counts them; with none it says so."""

    assert ed.outside_roster_text(3) == "The remaining 3 roster models are not ranked; each keeps a page with the evidence held for it."
    assert ed.outside_roster_text(0).startswith("Every roster model is a cohort configuration")


def test_listed_beyond_text_names_each_ranking_and_a_frontier_point():
    """O58: listed rows beyond a ranking's API anchors are disclosed per ranking; a ranking without one says so."""

    from types import SimpleNamespace

    item = {"name": "Z (low)", "basis": "api", "side": "below the low anchor", "factor": 4.8, "renderedFrontier": True}
    plan = dict(item, basis="plan")
    other = SimpleNamespace(track="aicd", v3={"gates": {"listedBeyondAnchors": [plan]}})
    facts = SimpleNamespace(track="max", v3={"gates": {"listedBeyondAnchors": [item]}}, tracks={"aicd": other})
    assert ed.listed_beyond_text(facts) == (
        "Frontier Leaders ranking, listed beyond the API anchors: Z (low) (below the low anchor, by a factor of 4.8, a point on AA's rendered frontier). "
        "AI Coding Daily ranking: no listed configuration lies beyond the API anchors.")


def test_scenario_panel_note_names_subset_rows_only_when_there_are_some():
    """E266: subset-workload rows are not in the scenario panel, and the scenario tables say so."""

    from types import SimpleNamespace

    rows = [{"id": "a", "cost": {"workload": "w"}}, {"id": "b", "cost": {"workload": "s"}}]
    facts = SimpleNamespace(v3={"rows": rows, "mainWorkload": "w"}, label=lambda model_id: model_id.upper())
    assert ed.scenario_panel_note(facts).startswith("The scenario panel is the 1 rows scored on the main workload (E96, E266); B (subset workload)")
    assert ed.scenario_panel_note(SimpleNamespace(v3={"rows": rows[:1], "mainWorkload": "w"}, label=str)) == "The scenario panel is the 1 rows scored on the main workload (E96, E266).\n\n"


def test_report_cells_without_any_cell_say_so():
    """I78 L5: a release with no report cell prints that it has none."""

    class Facts:
        v3 = {"planAllowanceCells": []}

    assert ed.report_cells_markdown(Facts()) == "No report cell."


def test_harness_cost_text_lists_agents_and_the_stress():
    """O123: the agents behind each row's Coding Agent Index cost, and the stress's effects and ranks when evaluated."""

    class Facts:
        v3 = {"rows": [{"id": "a", "codingAgent": {"agent": "Codex"}}, {"id": "b", "codingAgent": None}]}

        def label(self, row_id):
            return row_id.upper()

    evaluated = {"status": "evaluated", "agentEffects": {"Codex": 0.25}, "rows": {"a": {"rank": 2}, "b": {"rank": None}}}
    text = ed.harness_cost_text(evaluated, Facts())
    assert "Codex +0.25" in text and "A 2; B None" in text and "A: Codex" in text
    quiet = ed.harness_cost_text({"status": "unevaluable", "reason": "no pair"}, type("F", (), {"v3": {"rows": []}, "label": lambda self, i: i})())
    assert quiet == "- **Harness cost (O123, S2 stress):** unevaluable: no pair."


def test_safety_flags_follow_every_label_their_row_earns():
    """Reviewer 72 (O63): a flagged row's safety refusals are printed beside its interval and scenario labels."""

    from types import SimpleNamespace

    rows = [{"id": "a", "agentSafety": {"status": "flagged", "blocked": 0, "fallback": 76, "attempts": 870}},
            {"id": "b", "agentSafety": {"status": "clear"}}, {"id": "c"}]
    facts = SimpleNamespace(v3={"rows": rows}, labels=lambda ids: ", ".join(item.upper() for item in ids))
    assert ed.label_safety_note(facts, ["a@plan", "b", "c"]) == (
        " Safety-refusal flags (O63; costs and scores unchanged) on these rows: A (0 blocked and 76 fallback attempts of 870).")
    assert ed.label_safety_note(facts, ["b", "c"]) == ""
    # O160: under a firing E41 warning every label note carries it; no labels, no note.
    warned = SimpleNamespace(v3={"rows": rows, "diagnostics": {"workloadCrossCheck": {"warning": "uncertain agreement", "tau": 0.547, "n": 20}}}, labels=facts.labels)
    assert ed.label_safety_note(warned, ["b"]).startswith(" These labels carry the workload cross-check warning (E41, O160, O183: cost per solved task, τ_b 0.55 on 20 configurations, uncertain agreement)")
    # O183: a low success-adjusted reading no longer withholds the labels on its own; issued labels carry it.
    low = SimpleNamespace(v3={"rows": rows, "diagnostics": {"workloadCrossCheck": {"warning": "low agreement", "tau": 0.347, "n": 20}}}, labels=facts.labels)
    assert "low agreement" in ed.label_safety_note(low, ["b"]) and "cross-check warning" not in ed.label_safety_note(low, [])
    assert ed.label_safety_note(warned, []) == ""
    # O162: a harness-sensitive bar is named beside the labels.
    flagged = SimpleNamespace(v3={"rows": rows, "diagnostics": {"bugHuntHarnessSensitivity": {"labelFlags": [
        {"bar": "bar:median-quality", "displayed": "b", "low": "b", "high": "a", "flagged": True}, {"bar": "bar:x", "displayed": None, "low": None, "high": None, "flagged": False}]}}}, labels=facts.labels)
    assert ed.label_safety_note(flagged, ["b"]) == " Harness-sensitive bars (O162): median-quality (B, A across the harness ends)."


def test_plan_evidence_line_counts_ranked_rows_by_route_state():
    """Reviewer 72: the Plan ranking's route evidence is counted where its table is read."""

    from valuerank import plan_routes

    rows = [{"rank": 1, "flags": []}, {"rank": 2, "flags": ["possibly-superseded", "expired"]}, {"rank": 3, "flags": [plan_routes.FAULT_FLAG]},
            {"rank": 4, "flags": []}, {"rank": None, "flags": ["expired"]}]
    assert ed.plan_evidence_line(rows) == ("Route evidence over its 4 ranked rows: 2 on a current route; 1 possibly superseded, 1 expired and 1 in a fault "
                                           "window (a row can carry several flags).")


def test_research_coverage_text_states_the_covered_cells_only_when_recorded():
    """O71, O75 (reviewer 74 M1): the methodology states the model × plan research coverage the build checked."""

    assert ed.research_coverage_text({}) == ""
    assert ed.research_coverage_text({"planResearchCoverage": None}) == ""
    assert "all 31 cohort model × first-party plan cells have a staged search (three O71 stages, four from O222, 2026-12-02)" in ed.research_coverage_text({"planResearchCoverage": {"cells": 31, "uncovered": []}})


def test_route_brackets_markdown_says_none_without_bracketed_rows():
    """O144, O146: a release with no cross-model or cross-effort assumed Plan route prints the rule and says so."""

    class Facts:
        v3 = {}

    text = ed.route_brackets_markdown(Facts())
    assert text.startswith("A plan meter counts tokens (O126)") and text.endswith("Scores and ranks are unchanged.\n\nNo Plan row rests on such a route.")
    Facts.v3 = {"planRouteBrackets": []}
    assert text == ed.route_brackets_markdown(Facts())


def test_route_brackets_markdown_tables_evaluated_rows_and_names_unevaluated_ones():
    """O144, O146: evaluated rows show their ranges (a single rank when the bracket moves none); the rest are named."""

    def item(row_id, rank_range, status="evaluated", rule="O144"):
        return {"rowId": row_id, "configurationId": row_id.split("@")[0], "rule": rule, "status": status, "priceRatio": 0.5,
                "multipleRange": [29.315, 58.63], "valueRange": [62.21, 64.4356], "rankRange": rank_range}

    class Facts:
        v3 = {"planRouteBrackets": [item("a@claude-pro", [5, 10]), item("b@claude-max-5x", [3, 3], rule="O146"),
                                    item("c@claude-pro", None, status="unavailable: no token mix"), item("c@claude-max-5x", None, status="unavailable")]}
        label = staticmethod(lambda row_id: row_id.upper())

    text = ed.route_brackets_markdown(Facts())
    assert "\n\n2 rows bracketed; 1 change Plan rank within their bracket. Not computable: C.\n\n" in text
    assert "| Plan row | Rule | Price ratio r | Multiple range | Plan value range | Plan rank range |" in text
    assert "| A on claude-pro | O144 | 0.500 | 29.32–58.63 | 62.21–64.44 | 5–10 |" in text
    assert "| B on claude-max-5x | O146 | 0.500 | 29.32–58.63 | 62.21–64.44 | 3 |" in text
    Facts.v3["planRouteBrackets"] = Facts.v3["planRouteBrackets"][:2]
    assert "1 change Plan rank within their bracket.\n\n" in ed.route_brackets_markdown(Facts()) and "Not computable" not in ed.route_brackets_markdown(Facts())


def test_displayed_cheapest_sentences_mark_an_aa_cost_caveat_on_a_cheapest_row():
    """I80 L5 (O94): a bar's cheapest row whose AA cost omits a pricing term is marked with its factor, or without one."""

    class Facts:
        labels = staticmethod(lambda row_ids: ", ".join(row_ids))
        label = staticmethod(lambda row_id: row_id.upper())
        v3 = {"displayedCheapest": {basis: {"bars": [
            {"level": 50.0, "cheapest": ["a"], "costUsd": 12.0, "qualifierN": 3},
            {"level": 60.0, "cheapest": ["b@plan"], "costUsd": 20.0, "qualifierN": 2, "margin": {"level": 64.0, "cheapest": ["c"], "costUsd": 30.0}},
        ], "margin": 4.0} for basis in ("api", "plan")},
              "rows": [{"id": "a", "aaCostCaveat": True, "aaCostCaveatFactor": 5.0}, {"id": "b", "aaCostCaveat": True}, {"id": "c"}],
              "diagnostics": {"gapFillBars": {"bases": {"api": [], "plan": []}}}}

    caveat = next(item for item in ed.displayed_cheapest_sentences(Facts) if item.startswith("AA cost caveat (O94"))
    assert caveat == ("AA cost caveat (O94; ranked at the published cost, no label of its own) on these bars' cheapest rows: "
                      "A (AA's cost omits a pricing term; up to 5× on its cost); B (AA's cost omits a pricing term; no factor stated).")


def test_displayed_cheapest_sentences_name_unchecked_cheaper_siblings():
    """O143: cheaper same-family efforts the ranking could not evaluate are named beside the displayed-record answer, per basis."""

    class Facts:
        labels = staticmethod(lambda row_ids: ", ".join(row_ids))
        label = staticmethod(lambda row_id: row_id.upper())
        v3 = {"displayedCheapest": {
            "api": {"bars": [{"level": 50.0, "cheapest": ["b"], "costUsd": 12.0, "qualifierN": 3, "uncheckedCheaperSiblings": {"b": ["B (high)", "B (low)"]}},
                             {"level": 60.0, "cheapest": ["a"], "costUsd": 20.0, "qualifierN": 2, "uncheckedCheaperSiblings": {"a": ["A (medium)"]}}]},
            "plan": {"bars": [{"level": 50.0, "cheapest": ["a"], "costUsd": 2.0, "qualifierN": 4, "uncheckedCheaperSiblings": {}}]}},
              "diagnostics": {"gapFillBars": {"bases": {"api": [], "plan": []}}}}

    sentences = ed.displayed_cheapest_sentences(Facts)
    assert sentences[1] == ("API basis, cheaper same-family efforts on AA's chart that this ranking could not evaluate (O143, E201c): "
                            "below A: A (medium); below B: B (high), B (low).")
    # The Plan basis has none, so its displayed record is followed by no O143 sentence.
    assert len(sentences) == 3 and sentences[2].startswith("Plan basis, displayed record")
    assert not any("O143" in sentence for sentence in sentences[2:])


def test_bar_currency_text_appends_the_spacing_flag_only_when_set():
    """E207: the bar-currency line carries a spacing flag when one is recorded."""

    currency = {"lifetime": "l", "bars": [{"level": 56.7, "reachN": 2, "populationN": 3}], "currentLadder": [{"level": 56.7}], "flag": None}
    plain = ed.bar_currency_text(currency)
    assert plain.endswith("lifetime l; no staleness flag.") and "Spacing flag" not in plain
    assert ed.bar_currency_text({**currency, "spacingFlag": None}) == plain
    spaced = ed.bar_currency_text({**currency, "spacingFlag": "bars closer than the noise margin"})
    assert spaced == plain + " Spacing flag: bars closer than the noise margin."
    flagged = ed.bar_currency_text({**currency, "flag": "headline bar below", "spacingFlag": "x"})
    assert flagged.endswith("flag: headline bar below. Spacing flag: x.")


def test_cohort_route_labels_a_configuration_kept_after_leaving_the_frontier():
    """O145: a configuration that left the frontier and near gap is kept one more release under its own cohort route,
    and an earlier route in COHORT_ROUTES takes precedence when a row carries several reasons."""

    assert ed.COHORT_ROUTES[-1] == ("Left AA's rendered frontier and near gap at this release",
                                    "Left the frontier and near gap at this release, kept one more release (O145)")
    left = "Left AA's rendered frontier and near gap at this release; kept one more release, flagged 'left cohort' (O145)"
    facts = type("FactsStub", (), {"scores": {"models": [{"id": "x", "rankingInclusionReasons": [left]},
                                                         {"id": "y", "rankingInclusionReasons": [left, "Near-frontier AA family (gap 2)"]}]}})()
    assert ed.Facts.cohort_route(facts, "x") == "Left the frontier and near gap at this release, kept one more release (O145)"
    assert ed.Facts.cohort_route(facts, "y") == "Near-frontier family"


def test_workload_cross_check_is_printed_suppressed_or_absent_and_shared_costs_need_a_shared_row():
    """E41, reviewer 77: the cross-check line names a suppression with its panel; the shared-cost table needs a shared row."""

    from types import SimpleNamespace

    class Labels:
        @staticmethod
        def labels(ids):
            return ", ".join(ids)

    assert ed.workload_cross_check_text(Labels, None) == "- **Workload cross-check (E41):** not computed."
    suppressed = {"benchmark": "Terminal-Bench 4.1", "panel": [], "n": 0, "minRows": 8, "tau": None, "interval": None, "warning": None}
    assert "suppressed: 0 rows, below the 8-row floor; panel (0): none." in ed.workload_cross_check_text(Labels, suppressed)
    computed = dict(suppressed, panel=["a"], n=9, tau=0.4, interval=None, warning="low agreement")
    assert "τ_b 0.40, low agreement; panel (9): a." in ed.workload_cross_check_text(Labels, computed)
    assert ed.crosscheck_warning({}) == "" and "below the pre-registered 0.5" in ed.crosscheck_warning({"diagnostics": {"workloadCrossCheck": computed}})
    facts = SimpleNamespace(v3={"rows": [{"id": "x", "cost": {"costUsd": 1.0}}], "mainWorkload": "w1"})
    other = SimpleNamespace(v3={"rows": [{"id": "y", "cost": {"costUsd": 2.0}}], "mainWorkload": "w2"})
    assert ed.cross_ranking_costs(facts, "aicd", other) == "" and ed.cross_ranking_costs(facts, "common", other) == ""
    # O226 review M5: a ranking on the ValueRank ranking's own basket has nothing to set beside it.
    same = SimpleNamespace(v3={"rows": [{"id": "y", "cost": {"costUsd": 2.0}}], "mainWorkload": "w1"})
    assert ed.cross_ranking_costs(SimpleNamespace(v3={**facts.v3, "rows": same.v3["rows"]}), "aicd", same) == ""


def test_cost_removal_rows_state_an_unavailable_recalibration():
    """E317: recalibrated anchors without two eligible references say so instead of a rank change."""

    removal = {"bases": {"plan": {"multiplePolicy": "fixed", "fixedAnchors": {"label": "f", "rankChanges": {"changes": {}}},
                                  "recalibrated": {"label": "r", "status": "unavailable: fewer than 2 eligible references (E160, E184, O157)"}}}}
    rows = ed.cost_removal_rows(removal, StubFacts({}))
    assert rows[1] == ["plan", "r; fixed", "unavailable: fewer than 2 eligible references (E160, E184, O157)"]
    text = ed.cost_diagnostics_markdown(cost_world())
    assert "| GDPval-AA v2.1 | unavailable: fewer than 2 eligible references (E160, E184, O157) |" in text or "unavailable: fewer than 2 eligible references" in text


def test_rank_text_shows_a_subset_rows_own_workload_rank():
    """O184: a subset-workload row shows its within-workload rank; a main row its rank; no rank a dash."""

    assert ed.rank_text(3) == 3 and ed.rank_text(None) == ed.DASH and ed.rank_text(None, {"rank": None}) == ed.DASH
    assert ed.rank_text(None, {"rankWithinWorkload": 1}) == "1 (own workload, O184)"


def test_allowance_range_lines_name_exact_measurements_and_say_when_no_route_is_priced():
    from valuerank import emit_docs as emitter

    allowances = {"plans": [
        {"plan": "P", "provider": "X", "planFeeUsd": 200, "measurements": [
            {"measurer": "A", "evidenceClass": "controlled_account_measurement", "reportDate": "2030-01-05",
             "weeklyEquivalentUsd": {"low": 1700, "high": 1700}, "impliedMonthlyMultiple": {"low": 34.0, "high": 34.0}}]},
        {"plan": "Orphan", "provider": "Y", "planFeeUsd": 10, "measurements": [
            {"measurer": "B", "evidenceClass": "single_seat_measurement", "reportDate": "2030-01-01",
             "weeklyEquivalentUsd": {"low": 4, "high": 4}, "impliedMonthlyMultiple": {"low": 1.6, "high": 1.6}}]},
    ]}
    routes = {"routes": [
        {"id": "m", "plan": "P", "planLabel": "P · exact", "valueMultiple": 34.5, "evidenceClass": "controlled_account_workload_projection"},
        {"id": "t", "plan": "P", "planLabel": "P · transfer", "valueMultiple": 34.5, "evidenceClass": "user_assumption"},
    ]}
    lines = emitter.allowance_range_lines(allowances, routes).splitlines()
    assert lines[0] == "- P: $1,700 per week (34.0× the $200 fee) from 1 measurer, 2030-01-05. ValueRank prices 2 routes on this plan; measured on the exact model: P · exact at 34.50×. No ranked Plan row is priced on this plan, so the range shows how far measurements differ, not a range for a ranked route."
    assert lines[1] == "- Orphan: $4 per week (1.6× the $10 fee) from 1 measurer, 2030-01-01. No ValueRank route is priced on this plan. No ranked Plan row is priced on this plan, so the range shows how far measurements differ, not a range for a ranked route."
    only_transfer = {"routes": routes["routes"][1:]}
    assert emitter.allowance_range_lines(allowances, only_transfer).splitlines()[0].endswith("ValueRank prices 1 route on this plan. No ranked Plan row is priced on this plan, so the range shows how far measurements differ, not a range for a ranked route.")
    ranked_lines = emitter.allowance_range_lines(allowances, routes, {"m"}).splitlines()
    assert ranked_lines[0].endswith("34.50×. 1 ranked Plan row is priced on this plan.")
    assert emitter.allowance_range_lines(allowances, routes, {"m", "t"}).splitlines()[0].endswith("2 ranked Plan rows are priced on this plan.")


def test_a_site_note_leaf_is_marked_in_the_leaf_cell():
    """O227, E361: the leaf tables mark a value read from a benchmark owner's note."""

    assert ed.leaf_cell({"z": 84.2, "recordType": "siteNote"}) == "84.2 (site note)"
    assert ed.leaf_cell({"z": 84.9}) == "84.9"
    assert ed.SITE_NOTE_FOOTNOTE.startswith(ed.SITE_NOTE_MARK.strip())


def test_leaf_set_text_names_the_extra_outside_leaf():
    """A-ROOTCAUSE-r249 item 4: 'every ranking shares' only for the common outside set; the
    AI Coding Daily ranking names Argo-Bench, the one outside leaf it alone carries (O231)."""
    assert ed.leaf_set_text([leaf for leaf in ed.q.TRACKS["common"]]).endswith(
        "plus the 6 leaves outside software engineering every ranking shares")
    aicd = ed.leaf_set_text([leaf for leaf in ed.q.TRACKS["aicd"]])
    assert "plus the 6 leaves outside software engineering every ranking shares, and Argo-Bench" in aicd
    assert "7 leaves outside" not in aicd


def test_sampling_counts_text_includes_the_added_boards():
    """A-ROOTCAUSE-r249 item 4: the S1T count list carries Argo-Bench's 210 tasks and
    VulcanBench's published standard error beside AI Coding Daily's projects."""
    text = ed.sampling_counts_text()
    assert "AI Coding Daily's 8 graded projects" in text
    assert "Argo-Bench's 210 tasks" in text
    assert "VulcanBench's published standard error" in text


def test_board_source_bullets_cover_every_registered_board():
    """A-ROOTCAUSE-r249 item 4: one Sources bullet per registered board, publisher and URL from
    swe_tracks.json (Bug Hunt's publication URL); fill sources stay allowed extras."""
    text = ed.board_source_bullets()
    for name in ("Bug Hunt Bench", "VulcanBench", "LiveBench 2.0 Overall", "AI Coding Daily", "Argo-Bench"):
        assert name in text
    assert "https://argo-bench.com/#leaderboard" in text and "TextQL" in text
    assert "https://vulcanbench.com/leaderboard.html" in text


def test_frontierphysics_transform_and_sampling_label():
    """WBS 1.3 (E367): emit_docs carries the `frontierPhysics` transform and names its 54 tasks in the
    sampling-counts sentence (no `critpt` leaf entries remain)."""
    assert ed.LEAF_TRANSFORMS["frontierPhysics"] == "z = 100 × score"
    assert "critpt" not in ed.LEAF_TRANSFORMS
    text = ed.sampling_counts_text()
    assert "FrontierPhysics 54" in text and "CritPt" not in text
