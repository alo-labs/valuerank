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
    assert "FrontierPhysics" in body and re.search(r"FrontierPhysics[^|\n]{0,80}\b54\b", body)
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
