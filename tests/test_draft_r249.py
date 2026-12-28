"""WBS 6a red test for draft r249 (ValueRank v3.14.0 methodology specification).

Resolves the latest draft source the way ``draft_figures.latest_source`` and
``emit_docs`` do, takes the body above ``## Revision history``, and asserts the
6a bans and requirements (PLAN.md rev 50, WBS 6a). While only r248 exists the
test must fail on the bans; on r249 it must pass.
"""

from __future__ import annotations

import re
from pathlib import Path

from valuerank import draft_figures as f

BANNED_LITERALS = [
    "657",
    "CritPt v2 40",
    "automationBenchPartialScore",
    "frontierCode20",
    "a13 anchor objects against the a14",
    "third under Intelligence Index v5.0.2",
    "v3-2026-12-17-a14",
    "fills none today",
    "labels are issued again",
    "v5 board is draft data",
    "runs v4 only on request",
    "v4 runs only on request",
    "excluded because it overlaps",
]

# CritPt may still appear as history / raw-unscored, never as the scored leaf:
# no scored-leaf phrasing naming CritPt, and no CritPt leaf descriptor row.
CRITPT_SCORED_PATTERNS = [
    r"CritPt v2 hard subset \(40 problems",
    r"`critptAgenticHard`\) \(the slots",
    r"C_6 \+ C_HLE-Diamond \+ C_Omniscience \+ C_CritPt v2 is reconciled",
    r"\(AA-Omniscience, HLE-Diamond, CritPt v2; retained nominal weight",
    r"C_HLE-Diamond \+ C_Omniscience \+ C_CritPt v2 reproduces",
]


def _body() -> tuple[Path, str]:
    source = f.latest_source()
    text = source.read_text()
    body = text.split(f.HISTORY_HEADING)[0]
    return source, body


def test_latest_source_is_r249():
    source, _ = _body()
    assert source.name == "draft-r249.src.md", f"latest source is {source.name}, expected draft-r249.src.md"


def test_body_bans_old_values_and_literals():
    _, body = _body()
    for literal in BANNED_LITERALS:
        assert literal not in body, f"banned literal still in body: {literal!r}"


def test_body_no_critpt_key_as_scored_leaf():
    _, body = _body()
    for pattern in CRITPT_SCORED_PATTERNS:
        assert not re.search(pattern, body), f"CritPt still stated as scored leaf: {pattern!r}"
    # The scored leaf is FrontierPhysics under its new key and AA field.
    assert "frontierPhysics" in body
    assert "frontierphysics" in body


def test_present_tense_index_statements_name_v5_1_1():
    _, body = _body()
    lines = body.splitlines()

    def line_containing(fragment: str) -> str:
        for line in lines:
            if fragment in line:
                return line
        raise AssertionError(f"no line containing {fragment!r}")

    # Chart identity (r248:28): the current chart is named v5.1.1.
    chart = line_containing("AA chart identity")
    assert "Intelligence Index v5.1.1" in chart
    assert "Intelligence Index v5.0 (" not in chart
    assert "also under Index v5.0," not in chart

    # Basket definition (r248:42): the six SDLC evaluations of the current Index.
    basket = line_containing("six SDLC evaluations of AA's Intelligence Index")
    assert "Intelligence Index v5.1.1" in basket
    assert "Intelligence Index v5.0.2:" not in basket

    # Terminal-Bench 4.1 descriptor (r248:76): AA's run in the current Index.
    tb = line_containing("Terminal-Bench 4.1 (AA's own run")
    assert "Intelligence Index v5.1.1" in tb
    assert "Intelligence Index v5.0.2" not in tb


def test_new_field_names_present():
    _, body = _body()
    assert "automationbenchPartialScore" in body
    assert "frontiercode20" in body
    assert "AutomationBench-AA v1.5" in body or "AutomationBench-AA (v1.5" in body or "v1.5" in body


def test_aicd_sixth_column_branch_not_confirmed_wording():
    _, body = _body()
    # WBS 1.5: project identity NOT confirmed -> dated-facts exclusion, no
    # present-tense overlap reason (also banned above as a literal).
    assert "'Bug Finding Test' until the 2026-12-17 capture" in body
    assert "'Bug Fixing Test' at 2026-12-26" in body
    assert "excluded because it overlaps" not in body


# --- WBS 6a round-1 fixes (Triager t-w6a-r1: F1-F5) -------------------------

COHORT = Path(__file__).resolve().parents[1] / "research" / "2026-12-27-refresh" / "aa" / "cohort.json"


def test_every_name_placeholder_id_is_in_the_dec27_cohort():
    # F1: render() raises FigureError on a {{name:<id>}} id that is not a configuration
    # (draft_figures.py render, scope == "name"), so every id must be in aa/cohort.json.
    import json

    ids = {item["id"] for item in json.loads(COHORT.read_text())["configurations"]}
    assert len(ids) == 41
    _, body = _body()
    used = [m.group("path").strip() for m in f.PLACEHOLDER.finditer(body) if m.group("scope") == "name"]
    missing = sorted({i for i in used if i not in ids})
    assert not missing, f"{{{{name:<id>}}}} ids not in the 41-id cohort: {missing}"


def test_f1_departed_carbon_sentence_is_generic():
    _, body = _body()
    assert "such a configuration has no Plan row in the max-effort ranking" in body
    assert "gemini-4-carbon" not in body


def test_f2_pinned_facts_present():
    _, body = _body()
    assert "FrontierPhysics (54 tasks" in body
    assert "AutomationBench-AA v1.5 (100 tasks" in body
    # no max-effort attemptCheck.tau placeholder (it is None when labels are withheld; fmt(None) raises)
    assert not re.search(r"\{\{max:diagnostics\.workloadCrossCheck\.attemptCheck\.tau", body)
    assert "{{fig:evidence.subsetPooledRoutes}}" in body


def test_f3_o223_subset_pooling_is_past_tense():
    _, body = _body()
    assert "At O223 the route pooled the controlled pair, and Gemini 4 Neon ranked on it and left the not-ranked list" in body
    assert "Gemini 4 Neon ranks on it" not in body
    assert "leaves the not-ranked list" not in body


def test_f4_meter_denominations_cites_registry_checked_on_not_unrecorded_date():
    _, body = _body()
    assert "each plan's meterDenominations entry in the registry, checkedOn 2026-10-30" in body
    assert "read at the 2026-12-26 registry" not in body


def test_f5_e371_routes_are_created_not_admitted():
    _, body = _body()
    assert "the Claude 5.6 routes created under E371 are labelled user assumptions" in body
    assert "routes admitted under E371" not in body

# --- O209 review of r249 (T-REVIEW-r249: M1-M8, L1-L9) ----------------------

def test_o209_m1_report_routes_count_by_admission_not_window():
    _, body = _body()
    assert ("count under O127 by their 2026-12-03 admission; their reports are dated 2026-11-26 "
            "to 2026-11-30, in part before the window's first day") in body
    assert "dated 2026-11-30), are inside the window" not in body

def test_o209_m2_staged_search_and_targeted_searches_named_not_search_cutoff():
    _, body = _body()
    assert ("the staged search of 2026-12-17 named the cohort's models of its day again; "
            "the targeted four-stage searches of 2026-12-27 named Claude Opus 5.6 and Claude "
            "Sonnet 5.6, which joined since (E371)") in body
    assert "the search of {{fig:evidence.searchCutoff}} named the cohort's models again" not in body

def test_o209_m3_a6_anchor_value_is_a_literal_not_the_live_placeholder():
    _, body = _body()
    assert "from 5,668.20 to 9,037.99 USD" in body
    assert "{{aicd:workloads.9c122a3ecb672aae.anchors.api.high|,.2f}}" not in body

def test_o209_m4_previous_capture_was_under_v5_0_2():
    _, body = _body()
    assert "AA Intelligence Index v5.1.1 (v5.0 was published around 2026-10-27; O132 re-captured every AA source under v5.0" in body
    assert "({{fig:aa.previousCapture}}), which was under Index v5.0.2" in body
    assert "also under Intelligence Index v5.1.1" not in body
    assert "published around 2026-10-27 in its first form" not in body

def test_o209_m5_neither_leading_count_and_every_ranking_wording():
    _, body = _body()
    assert "{{fig:neitherLeading}} are in neither ({{fig:excluded}} are in no ranking, counting the ValueRank ranking, O226)" in body
    assert "only when it lacks every ranking's set, the ValueRank ranking's included (O226; today {{fig:excluded}})" in body
    assert "and {{fig:excluded}} are in neither" not in body
    assert "lacks both sets (today {{fig:excluded}})" not in body

def test_o209_m6_panel_fell_from_8_to_5_for_the_named_reason():
    _, body = _body()
    assert ("At the 2026-12-26 capture the panel fell from 8 to 5 ranked configurations: "
            "Claude Opus 5.5 (max) left the cohort, and GPT-6.1 Sol (max) and GPT-6.2 Astra (max), "
            "carried stubs with no AA leaves (E370), became listed rows") in body
    assert "the panel fell to about five ranked configurations at this capture, when the previous release's max-effort rows left the cohort" not in body

def test_o209_m7_e380_marked_pending_editor_proposal():
    source, body = _body()
    full = source.read_text()
    assert "editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds" in body
    assert "E380 (editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds) takes valuation-outside rows" in full
    assert "as amended by E380" not in full
    assert body.count("; E380 proposes to limit that remedy to anchor-eligible rows") == 2
    assert "At the 2026-12-26 capture, Claude Fable 5.2 (max) stands 2.27× above the API high anchor in the ValueRank ranking and 2.62× in Frontier Leaders, both past the factor-2 limit, and its clipped and unclipped ValueRank API ranks differ (10 against 14)" in body
    assert "stands 2.27× past the factor-2 limit" not in body
    assert "(10 against 14). on each basis" not in body

def test_o209_m8_banded_rows_split_ranked_from_listed():
    _, body = _body()
    assert ("among ranked rows, GPT-6 Luna at medium and high verify through the E366 in-force banded record "
            "with whole-number implied band tokens, and Claude Fable 5.2 at max, xhigh and high keep outcome "
            "(4), valuation basis unverified") in body
    assert ("every other ranked row is compatible as captured flat. Among listed rows, GPT-6.3 Astra "
            "at high, xhigh, max and persistent verify through the new E377 banded record "
            "(OpenAI Standard Long above 272,000 input tokens) with whole-number implied band tokens, "
            "the nine Claude Opus 5.6 and Claude Sonnet 5.6 rows keep outcome (4), and the five carried "
            "stubs gate as unverified (no displayed prices, E370)") in body
    assert "the newest Claude generation's rows with the other Claude generation's rows named in the 3e reading keep outcome (4)" not in body

def test_o209_l1_side_includes_inside():
    _, body = _body()
    assert "side (above, below or inside)" in body
    assert "side (above/below)" not in body

def test_o209_l2_rationale_is_not_could_never_clear():
    _, body = _body()
    assert "could not be cleared by any step of ours" in body
    assert "could never clear" not in body

def test_o209_l3_semianalysis_measurement_owns_its_last_current_day():
    _, body = _body()
    assert "The SemiAnalysis measurement's last Current day is {{fig:semianalysis.lastCurrent}} (age 30)" in body
    assert "likewise. Its last Current day" not in body

def test_o209_l4_named_with_both_multiples_today_none():
    _, body = _body()
    assert "is named with both multiples (today: {{fig:evidence.subsetPooledRoutes}})" in body
    assert "is named with both multiples in {{fig:evidence.subsetPooledRoutes}}" not in body

def test_o209_l5_bare_name_examples_are_current_cohort_members():
    _, body = _body()
    assert "(e.g. GPT-6.1 Sol, Tencent Hy4 Flash)" in body
    assert "(e.g. Claude Opus 5.5, Gemini 4 Carbon)" not in body

def test_o209_l6_carbon_offered_until_it_left():
    _, body = _body()
    assert "Carbon was later offered on Google AI Ultra and Pro, and had no admitted route until it left the cohort at the 2026-12-26 capture (it had left every ranking at O230, and became a retained row at the 2026-12-17 re-capture, kept one release under O145)" in body
    assert "left the cohort (O230)" not in body
    assert "Carbon is now offered on Google AI Ultra and Pro, but no concordant pair of reports admits a route, so it is not ranked on the Plan basis, O224" not in body

def test_o209_l7_label_chronology_in_order():
    _, body = _body()
    assert "withheld from the O223 re-capture to O227; issued from O227 to O230; withheld from O230 to the 2026-12-17 re-capture; issued at v3.13.0 with the panel at the floor; withheld again from this re-capture" in body
    assert "withheld from O230, as between the O223 re-capture and O227" not in body
    assert "withheld withheld" not in body
    assert "O187; At the 2026-12-26 capture" not in body
    assert "configurations. (below E41" not in body
    assert "withheld, O187. At the 2026-12-26 capture the panel fell" in body

def test_o209_l8_claude_pages_named_and_only_fable_rows_ranked():
    _, body = _body()
    assert "the remaining 12 Claude pages: Claude Opus 5.6 at five efforts, Claude Sonnet 5.6 at four and Claude Fable 5.2 at three, within 8.75e-4" in body
    assert "(the newest Claude generations) within 8.75e-4" not in body
    assert "only the three Claude Fable 5.2 pages among them are ranked rows" in body

def test_o209_l9_can_but_need_not_example_limited_to_aicd():
    _, body = _body()
    assert "a row that can but need not qualify is typically the bar's own configuration in the AI Coding Daily ranking ({{aicd:intervals.api.bars[0].reference.levelConfiguration|name}})" in body
    assert "a row that can but need not qualify is typically the bar's own configuration ({{max:intervals.api.bars[0].reference.levelConfiguration|name}}" not in body

# --- O209 confirmation round 3 of r249 (T-CONFIRM2-r249: M1, L1-L6) --------

def test_o209_r3_m1_announced_change_in_force_since_2026_12_14():
    _, body = _body()
    assert "Announced change, in force since 2026-12-14 (reviewer 78)" in body
    assert "OpenAI's release notes of 2026-12-14 put it in force, still without per-plan sizes, so it is recorded as a metering change, which splits and flags nothing (O77, O99), and is re-typed at a later release if sizes are published (registry `reportEligibilityProfile.partitionSplits`; the announcement itself in `evidencePolicy.announcedChanges`)" in body
    assert "takes effect after this release's cutoff" not in body
    assert "Announced change, not yet in force" not in body

def test_o209_r3_l1_carbon_left_cohort_at_2026_12_26_capture():
    _, body = _body()
    assert "had no admitted route until it left the cohort at the 2026-12-26 capture (it had left every ranking at O230, and became a retained row at the 2026-12-17 re-capture, kept one release under O145)" in body
    assert "left the cohort at the 2026-12-17 re-capture" not in body

def test_o209_r3_l2_eighty_point_columns():
    _, body = _body()
    assert "AI Coding Daily's 80-point columns (Laravel, React-TS, Python, Improve-Speed and Edge-case at the board's maxima, O236)" in body
    assert "90-point columns" not in body

def test_o209_r3_l3_eighty_point_binomial_reading():
    _, body = _body()
    assert "80-point binomial reading" in body
    assert "90-point binomial" not in body

def test_o209_r3_l4_harness_list_antigravity_muse_code():
    _, body = _body()
    assert "Claude Code, Codex CLI, OpenCode, Antigravity or Muse Code" in body
    assert "Devin or DeepSeek's harness" not in body

def test_o209_r3_l5_frontiercode_weight_in_valuerank_ranking():
    rendered = (Path(__file__).resolve().parents[1] / "research" / "2026-10-19-methodology-codesign" / "draft-r249.md").read_text()
    assert "(none in the max-effort or AI Coding Daily ranking; FrontierCode, 20.83%, in the ValueRank ranking)" in rendered
    assert "FrontierCode in the AI Coding Daily ranking" not in rendered

def test_o209_r3_l6_search_cutoff_excludes_targeted_cells():
    _, body = _body()
    assert "not marked `singleProvider` or `targetedCells`" in body

# --- O209 confirmation round 4 of r249 (T-CONFIRM3-r249: L1-L7) -------------

def test_o209_r4_l1_s1t_reads_vulcanbench_published_standard_error():
    _, body = _body()
    assert "S1T reads one source-supported uncertainty, VulcanBench's published per-row standard error" in body
    assert "Argo-Bench with n equal to its task count" in body
    assert "S1T reads no source-supported uncertainty" not in body
    assert "had no source-supported standard error until O230 added VulcanBench" in body

def test_o209_r4_l2_harness_band_registered_leaves_only():
    _, body = _body()
    assert "to every agent-run leaf the branch registers (Bug Hunt and a Terminal-Bench gap fill; AI Coding Daily and VulcanBench, also run in agents, are not stressed)" in body
    assert "transfers to Bug Hunt" in body
    assert "Bug Hunt, AI Coding Daily, VulcanBench and a tbench.ai gap fill measure" in body
    assert "(Bug Hunt, AI Coding Daily and a Terminal-Bench gap fill)" not in body

def test_o209_r4_l3_independent_panel_examples_name_every_ranking():
    _, body = _body()
    assert "(Bug Hunt and VulcanBench in the ValueRank ranking, with LiveBench 2.0 Overall in the max-effort ranking, and with AI Coding Daily and Argo-Bench in the AI Coding Daily ranking;" in body
    assert "Bug Hunt with LiveBench 2.0 Overall, or Bug Hunt with AI Coding Daily" not in body

def test_o209_r4_l4_source_clocks_list_includes_vulcanbench_and_argobench():
    _, body = _body()
    assert "(LiveBench 2.0, AI Coding Daily, VulcanBench, Argo-Bench, the Bug Hunt scoreboard" in body

def test_o209_r4_l5_single_leaf_source_list_includes_vulcanbench_and_argobench():
    _, body = _body()
    assert "(Bug Hunt Bench and VulcanBench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily and Argo-Bench in the AI Coding Daily ranking)" in body
    assert "(Bug Hunt Bench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily in its ranking)" not in body

def test_o209_r4_l6_board_dates_rendered_from_source_clocks():
    rendered = (Path(__file__).resolve().parents[1] / "research" / "2026-10-19-methodology-codesign" / "draft-r249.md").read_text()
    assert "until the board's own date of 2026-12-15" in rendered
    assert "data of 2026-12-22 at this capture" in rendered
    assert "the board (data of 2026-11-20)" not in rendered

def test_o209_r4_l7_two_marks_named_and_targeted_cells_defined():
    _, body = _body()
    assert "is logged with one of the two marks" in body
    assert "`targetedCells` marks a search of named model and plan cells" in body
    assert "is logged with the mark and" not in body

# --- O209 confirmation round 5 of r249 (T-CONFIRM4-r249: L1-L9) -------------

def test_o209_r5_l1_independent_shares_name_vulcanbench_and_argobench():
    _, body = _body()
    assert "(Bug Hunt, LiveBench 2.0 Overall and VulcanBench)" in body
    assert "(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench); the ValueRank ranking is {{fig:common.share.aa}} and {{fig:common.share.independent}} (Bug Hunt and VulcanBench); a gap fill" in body
    assert "independent, meaning executed by a party other than AA (Bug Hunt and LiveBench 2.0 Overall)" not in body
    assert "(Bug Hunt and AI Coding Daily); a gap fill" not in body

def test_o209_r5_l2_valuerank_ranking_includes_vulcanbench_since_o230():
    rendered = (Path(__file__).resolve().parents[1] / "research" / "2026-10-19-methodology-codesign" / "draft-r249.md").read_text()
    assert "with AA's leaves, Bug Hunt and, since O230, VulcanBench, at any effort" in rendered
    assert "(ten at O121, eleven from O210 until O220, nine until O230)" in rendered
    assert "Bug Hunt 12.5, as O230 shrank them in proportion beside VulcanBench's 10)" in rendered
    assert "with AA's leaves and Bug Hunt, at any effort" not in rendered

def test_o209_r5_l3_same_non_swe_leaves_apart_from_argobench_at_o231():
    _, body = _body()
    assert "are the same in both apart from Argo-Bench, which the AI Coding Daily ranking adds at O231 beside GDP.pdf and AutomationBench-AA at reduced weights (six since O220, at the weights in the table below)" in body
    assert "are the same in both (six since O220" not in body

def test_o209_r5_l4_closed_source_list_includes_vulcanbench_and_textql():
    _, body = _body()
    assert "and LiveBench, AI Coding Daily, VulcanBench and TextQL (Argo-Bench) for the leaves they run, E257" in body
    assert "and LiveBench and AI Coding Daily for the leaves they run, E257" not in body

def test_o209_r5_l5_comparability_record_names_vulcanbench_and_argobench():
    _, body = _body()
    assert "at the board's maxima, O236), VulcanBench Frontier v4 (O230), Argo-Bench v1.4.3 (O231))" in body
    assert "at the board's maxima, O236))" not in body

def test_o209_r5_l6_third_party_records_and_pinned_fields_include_added_leaves():
    _, body = _body()
    assert "(Bug Hunt, tbench.ai, Vals, LiveBench, AI Coding Daily, VulcanBench, Argo-Bench)" in body
    assert "(Bug Hunt, tbench.ai, Vals, LiveBench, AI Coding Daily)" not in body
    assert "and the consistency penalty excluded (O236), and, since O230 and O231, VulcanBench Frontier v4's combined score and Argo-Bench's mean task score." in body
    assert "and the consistency penalty excluded (O236)." not in body

def test_o209_r5_l7_added_leaf_board_rows_can_name_two_harnesses():
    _, body = _body()
    assert "the one added-leaf board whose rows can name one configuration under two harnesses (VulcanBench names one vendor agent CLI per model, and LiveBench and Argo-Bench run one harness, as Vals did while it ran a leaf)" in body
    assert "the one added-leaf board that runs models on different harnesses" not in body

def test_o209_r5_l8_harness_by_leaf_includes_argobench_and_vulcanbench():
    _, body = _body()
    assert "LiveBench and Argo-Bench run one harness for every model, and Bug Hunt, AI Coding Daily and VulcanBench name the harness on each record" in body
    assert "LiveBench runs one harness for every model, and Bug Hunt and AI Coding Daily name the harness on each record" not in body

def test_o209_r5_l9_vulcanbench_22_of_23_rows_named_at_2026_12_26_capture():
    rendered = (Path(__file__).resolve().parents[1] / "research" / "2026-10-19-methodology-codesign" / "draft-r249.md").read_text()
    assert "is recorded beside the value and not scored; at the 2026-12-26 capture Muse Ember 1.1 (max) and Gemini 4 Neon (xhigh) are each judged on 22 of 23, the latter with no such figure published" in rendered

# --- O209 confirmation round 6 of r249 (V-CONFIRM4-r249-fixes2: N1) -------

def test_o209_n1_missing_leaves_added_leaf_clause_is_conditional_without_vulcanbench():
    """N1: the missing-leaves passage must not quantify over today's excluded set (every excluded
    configuration is in missingCore) nor list VulcanBench -- a leaf every ranking carries
    (quality.TRACKS) -- among the added-leaf reasons. The added leaves are LiveBench 2.0 Overall
    (max-effort), AI Coding Daily and Argo-Bench (AI Coding Daily ranking); the claim is a
    conditional, and each resulting sentence names fewer than three boards (no scope-set
    enumeration is owed)."""
    from valuerank import leaf_names

    source, body = _body()
    line = next(ln for ln in body.splitlines() if "Missing leaves today:" in ln)
    segment = line.split("Missing leaves today:", 1)[1].split("Gap fills today:", 1)[0]
    assert "the other excluded configurations each lack at least one added leaf" not in segment
    assert "each lack at least one added leaf of each ranking" not in segment
    assert "is not excluded but listed beside that ranking (O38, O226)" in segment
    assert "excluded only by an added leaf would lack" not in segment
    named = leaf_names.named_boards(segment.replace("AI Coding Daily ranking", "AI Coding ranking"))
    assert "vulcanBench" not in named, sorted(named)
    assert {"livebench2Overall", "aiCodingDaily", "argoBench"} <= named, sorted(named)
    assert "VulcanBench and Argo-Bench have not run" not in segment
    assert "data/leaf_evidence.json" in segment
    # Honest enumeration: any sentence in the passage naming >=3 boards names a scope set.
    scopes = leaf_names.scope_sets()
    for sentence in re.split(r"(?<=[.])\s+(?=[A-Z*(])", "Missing leaves today:" + segment):
        boards = leaf_names.named_boards(sentence.replace("AI Coding Daily ranking", "AI Coding ranking"))
        assert len(boards) < 3 or boards in scopes, (sorted(boards), sentence[:160])

# --- O209 confirmation round 6 (T-CONFIRM5-r249) L1-L7, L9: red-first pins ---

_ROOT = Path(__file__).resolve().parents[1]


def test_o209_r6_l1_added_leaf_configuration_is_listed_not_excluded():
    _, body = _body()
    assert "is not excluded but listed beside that ranking (O38, O226)" in body
    assert "excluded only by an added leaf would lack" not in body
    assert "AI Coding Daily runs mostly high and medium efforts" in body
    assert "Argo-Bench runs no max effort and has not run every configuration below it" in body


def test_o209_r6_l2_methodology_cites_o121_weights_not_o55():
    text = (_ROOT / "methodology.md").read_text()
    assert "at the O55 weights" not in text
    assert "at the weights O121 took from O49, as O230 shrank them beside VulcanBench (" in text


def test_o209_r6_l3_readme_shared_benchmarks_names_aa_leaves():
    text = (_ROOT / "README.md").read_text()
    assert "shared benchmarks (Bug Hunt and VulcanBench)" not in text
    assert "shared benchmarks (Artificial Analysis' leaves, Bug Hunt and VulcanBench)" in text


def test_o209_r6_l4_methodology_sampling_counts_no_stray_and():
    text = (_ROOT / "methodology.md").read_text()
    assert "tasks (mean task score read as a binomial share, an assumption), and VulcanBench's" not in text
    assert "VulcanBench's published standard error in place of a count" in text


def test_o209_r6_l5_sampling_noise_item_covers_vulcanbench_and_argobench():
    _, body = _body()
    assert "VulcanBench's published per-row standard error is read as it stands (O230)" in body
    assert "Argo-Bench's mean task score is read as a binomial share over its task count (an assumption, O231)" in body


def test_o209_r6_l6_scores_harness_by_leaf_includes_vulcanbench():
    lines = [ln for ln in (_ROOT / "scores.md").read_text().splitlines() if "Harness by leaf (E227)" in ln]
    assert lines, "no Harness by leaf lines"
    for ln in lines:
        assert "VulcanBench:" in ln, ln


def test_o209_r6_l7_s1t_stream_description_names_vulcanbench_standard_error():
    import json as _json
    data = _json.loads((_ROOT / "data" / "scores.json").read_text())
    found = []
    def _walk(o):
        if isinstance(o, dict):
            if "streamDescriptions" in o and "S1T" in o["streamDescriptions"]:
                found.append(o["streamDescriptions"]["S1T"])
            for v in o.values():
                _walk(v)
        elif isinstance(o, list):
            for v in o:
                _walk(v)
    _walk(data)
    assert found, "no streamDescriptions.S1T"
    for desc in found:
        assert "VulcanBench's published standard error" in desc, desc
    _, body = _body()
    assert "independent-task approximation), VulcanBench's published standard error and Bug Hunt's single-run dispersion" in body
    assert "independent-task approximation), Bug Hunt's single-run dispersion" not in body


def test_o209_r6_l9_max_ranking_normally_one_per_family():
    _, body = _body()
    assert "it normally holds one configuration per family (two for a family whose second effort is a LiveBench site note, O227) only because" in body
    assert "it holds one configuration per family only because" not in body


# --- O209 confirmation round 7 (T-CONFIRM6-r249) L1-L3: red-first pins ---

def test_o209_r7_l1_effort_fields_include_vulcanbench_and_argobench():
    _, body = _body()
    assert "VulcanBench's effort column and the effort in Argo-Bench's row label" in body
    assert "AI Coding Daily's labelled effort. Nothing is transferred" not in body


def test_o209_r7_l2_vulcanbench_published_se_s1t_only():
    _, body = _body()
    assert "VulcanBench's published standard error enters S1T only, O230)" in body
    assert "and, until O225, Vals' standard errors entered S1T only, E256)" not in body


def test_o209_r7_l3_valuerank_ranking_share_named():
    source, _ = _body()
    text = source.read_text()
    assert text.count("{{fig:common.share.independent}}") >= 3
    rendered = (_ROOT / "research/2026-10-19-methodology-codesign/draft-r249.md").read_text()
    assert "33% in the max-effort ranking, 33% in the AI Coding Daily ranking and 22% in the ValueRank ranking" in rendered
