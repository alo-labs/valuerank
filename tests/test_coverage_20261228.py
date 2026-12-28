"""Retrospective coverage for PR 48 (XCOV48-2026-12-28): branches the refreshed
real data no longer reaches, exercised on synthetic inputs.

These tests cover existing code as it stands at 869201b2; they are not TDD
red/green. Each asserts the observable behaviour of the branch it reaches (the
matched/skipped row, the absent leaf line, the kept-vs-default scale, the
footnote, the ``None`` rank), so expected values were derived from the code
before being asserted -- mutating an expected value below turns the test red.

Synthetic inputs only: no test reads the refreshed ``data/`` cohort, so coverage
no longer depends on what that cohort happens to contain.
"""

from __future__ import annotations

from types import SimpleNamespace

import pytest

from valuerank import aa_reconciliation as rec
from valuerank import anchors as anchor_math
from valuerank import basket as b
from valuerank import emit_docs as ed
from valuerank import quality as q
from valuerank import value_v3 as v
from valuerank.site import viewmodel as vm


# --------------------------------------------------------------------------- aa_reconciliation 135->140


def test_chart_bare_row_skips_page_effort_check_and_reaches_fallback_check():
    """aa_reconciliation.py:135->140 (E4a): a chart-bare row (captured effort
    ``None``) whose page effort is the recorded ``_CHART_BARE_PAGE_EFFORT`` makes
    the condition at 135 false -- captured effort is ``None``, a page effort is
    recorded, and the roster effort equals it -- so matching falls through to
    the E214 fallback check at 140 instead of ``continue``-ing at 136.

    The fall-through is observable two ways: with a matching page effort the
    row matches, and with ``captured["fallback"]`` true against a page without
    the qualifier the E214 check at 140 is what rejects it (``None``), which a
    version that ``continue``-d at 136 would also give only via the wrong path;
    the match case distinguishes them (136 would have skipped the match).

    Root cause (git-checked): origin/main's inventory carried
    ``tencent-hy4-flash`` ("Tencent Hy4 Flash", evaluatedVariant ``reasoning``,
    captured effort ``None``, page effort ``high`` per
    ``exact_match.CHART_BARE_PAGE_EFFORT``); the refreshed HEAD inventory has no
    such row, so no real row takes this arc.
    """
    bare_row = {"aaId": "tencent-hy4-flash", "name": "Tencent Hy4 Flash",
                "evaluatedVariant": "reasoning", "isReasoning": True}
    page = {"aaSlug": "tencent-hy4-flash", "aaVariant": "high",
            "aaName": "Tencent Hy4 Flash (high)", "aaShortName": "Tencent Hy4 Flash",
            "isReasoning": True}
    # Efforts differ (None vs "high") but 135 is false: falls through, matches.
    assert rec.exact_roster_match(bare_row, [("tencent-hy4-flash", page)]) == "tencent-hy4-flash"
    # Same fall-through, now decided by E214 at 140: the captured row names a
    # fallback the page does not, so it is rejected there, not at 136.
    fallback_row = {**bare_row, "evaluatedVariant": "reasoning with fallback"}
    assert rec.exact_roster_match(fallback_row, [("tencent-hy4-flash", page)]) is None
    # Control: a different page effort still fails at 135 (selected != recorded).
    wrong_page = {**page, "aaVariant": "low", "aaName": "Tencent Hy4 Flash (low)"}
    assert rec.exact_roster_match(bare_row, [("tencent-hy4-flash", wrong_page)]) is None


# --------------------------------------------------------------------------- basket 99->98, 106->112


def _basket_model(stored, raw_slugs):
    """A synthetic page: stored evaluation rows plus a raw weighted list."""
    return {
        "intelligenceIndexEvaluations": stored,
        "intelligenceIndexCostPerTask": {"evaluations": [
            {"slug": slug, "weightedCostPerTask": 0.5 * b.INDEX_EVALUATION_WEIGHTS[slug]}
            for slug in raw_slugs]},
    }


def test_page_evaluations_skips_non_dict_stored_rows():
    """basket.py:99->98: a non-dict stored entry is skipped when building
    ``stored_by_slug`` (the ``isinstance`` guard at 99 jumps back to the loop
    head at 98), and is kept verbatim at the end (115-117) because its slug is
    ``None``, which is in no derived slug set.

    Root cause: the pinned snapshots on both origin/main (38 pages) and HEAD
    (41 pages) carry only dict rows in ``intelligenceIndexEvaluations``
    (verified by counting non-dict entries: 0 in both), so the guard never
    fires on real data; it protects against a malformed capture entry.
    """
    model = _basket_model(
        ["not-a-row", {"slug": "aa-briefcase", "score": 0.42}],
        ["aa-briefcase"],
    )
    rows = b.page_evaluations(model)
    # The dict row's extra stored key is carried over by slug (107-109).
    assert rows[0]["slug"] == "aa-briefcase"
    assert rows[0]["score"] == 0.42
    assert rows[0]["costPerTask"] == pytest.approx(0.5)
    # The non-dict entry survives untouched at the end, with no merged fields.
    assert rows[1] == "not-a-row"
    assert len(rows) == 2


def test_page_evaluations_derived_row_without_stored_row_keeps_derived_only():
    """basket.py:106->112: when no stored row has a derived row's slug,
    ``stored_row`` is ``None`` and the merge block (107-111) is skipped
    (106 -> 112): the derived row stands alone, with no carried-over stored
    keys and no stored ``costPerTask`` override.

    Root cause: in both snapshots every raw slug already has a stored row
    (derived-without-stored count 0 on origin/main and on HEAD), so the
    ``stored_row is None`` path never ran on real data. It is the case of a
    raw slug the capture-time stored list pre-dates (e.g. a newly registered
    evaluation appearing in the raw list first).
    """
    model = _basket_model(
        [{"slug": "aa-briefcase", "score": 0.42, "costPerTask": 9.9}],
        ["aa-briefcase", "frontierphysics"],
    )
    rows = b.page_evaluations(model)
    # aa-briefcase has a stored row: score carried over; stored costPerTask is
    # kept because it has no derivedFrom marker (110-111).
    assert rows[0]["slug"] == "aa-briefcase"
    assert rows[0]["score"] == 0.42
    assert rows[0]["costPerTask"] == 9.9
    # frontierphysics has no stored row: derived fields only (106 -> 112).
    assert rows[1]["slug"] == "frontierphysics"
    assert rows[1]["costPerTask"] == pytest.approx(0.5)
    assert rows[1]["indexWeight"] == pytest.approx(0.10)
    assert "score" not in rows[1]
    assert len(rows) == 2


# --------------------------------------------------------------------------- emit_docs 1660


def _calibration_facts(*, cross_effort_ids):
    """Facts for ``calibration_markdown`` with one evaluated workload and the
    given calibration rows flagged (or not) ``crossEffort``."""
    measured_rows = {
        "a": {"value": 10.0, "crossEffort": "a" in cross_effort_ids},
        "b": {"value": 20.0, "crossEffort": "b" in cross_effort_ids},
    }
    v3_row = {"id": "a", "aaCostCaveat": False}
    facts = SimpleNamespace(
        v3={"rows": [v3_row], "measuredOnlyPlanView": {
            "rows": measured_rows,
            "calibration": {
                "rule": "synthetic rule", "status": "evaluated",
                "workloads": {"wl": {
                    "status": "evaluated", "officialAnchorProvenance": None,
                    "anchors": {"low": 1.0, "high": 2.0},
                    "officialExchangeRate": None,
                    "exchangeRate": {"anchorRatio": 3.0},
                    "references": ["a"], "rows": ["a", "b"],
                }},
                "values": {"a": 11.0, "b": 22.0},
                "rankChange": {"changes": {}},
                "reversals": [], "maxAbsValueChange": 7.0,
            },
        }},
    )
    facts.label = lambda row_id: row_id.upper()
    facts.labels = lambda row_ids: ", ".join(row_id.upper() for row_id in row_ids)
    return facts


def test_calibration_markdown_footnote_only_for_cross_effort_reference():
    """emit_docs.py:1660: with a calibration row carrying ``crossEffort``, the
    "‡ measured on the same model at another effort" footnote line is appended,
    and its row label in the table carries the ‡ mark (1651). Without any
    cross-effort calibration row, neither the mark nor the footnote appears.

    Root cause (git-checked against data/scores.json): origin/main's main
    (``v3``) calibration had ``gpt-6.1-sol-medium`` with ``crossEffort`` true
    (measured via an O88 same-model-across-efforts route), so the footnote
    printed. In the HEAD refresh that configuration is gone from ``v3`` rows
    and from measured rows entirely (its route remains in the registry), so no
    calibration row is cross-effort and line 1660 never runs.
    """
    text = ed.calibration_markdown(_calibration_facts(cross_effort_ids={"a"}))
    assert "A ‡" in text
    assert "‡ measured on the same model at another effort (an O88 route; measured evidence under O90)." in text
    assert "B ‡" not in text

    plain = ed.calibration_markdown(_calibration_facts(cross_effort_ids=set()))
    assert "‡" not in plain


# --------------------------------------------------------------------------- viewmodel 685->687


def _listed_inputs():
    """Minimal inputs for ``_listed_leaf_evidence``: one AA page with a Bug
    Hunt record, empty tb4/leaves/sweTracks."""
    return {
        "aaMetrics": {"models": {"m-x": {"metrics": {}}}},
        "leafEvidence": {"supplements": [], "sourceRegistry": {}},
        "tb4": {"rows": []},
        "sweTracks": {"sources": {}, "records": []},
        "bugHunt": {"models": [{
            "modelId": "m-x", "matched": True, "effort": "high",
            "fixedOf105": 30.0, "extras": 22.5, "sampleN": 3,
            "evaluatedModel": "M X (high)", "harness": "Harness H",
        }]},
    }


def test_listed_leaf_evidence_without_bug_hunt_scale_keeps_current_scale():
    """viewmodel.py:685->687: when ``v3`` has no ``bugHuntScale`` the
    ``q.BUG_HUNT_SCALE.update(scale)`` at 686 is skipped (685 -> 687) and Bug
    Hunt is scored on whatever scale is currently in force -- here the
    conftest fixture scale (100), so 52.5 bugs read as z = 52.5.

    Root cause: every section HEAD's build reads (``v3`` and both
    ``v3Tracks``) carries ``bugHuntScale`` -- ``score`` writes it from
    ``assembled["bugHuntScale"]`` -- so ``scale`` is always truthy on real
    data; the skip matters only for a v3 section built without one (older
    frozen files, synthetic inputs). The update at 686 must not be assumed.
    """
    source = {"id": "m-x", "aaSlug": "m-x", "aaVariant": "high"}
    # Sanity: the fixture scale is 100 (tests/conftest.py autouse fixture).
    assert q.BUG_HUNT_SCALE["scale"] == 100.0
    v3_no_scale = {"rows": []}
    result = vm._listed_leaf_evidence(source, _listed_inputs(), v3_no_scale)
    assert "bugHuntScale" not in v3_no_scale  # the precondition: no scale key
    observation = result["observations"]["bugHunt"]
    assert observation.z == pytest.approx(52.5)  # 100 * 52.5 / 100
    assert result["provenance"]["bugHunt"]["planted"] == 30.0
    assert result["provenance"]["bugHunt"]["unplanted"] == 22.5
    # The skipped update left the in-force scale untouched.
    assert q.BUG_HUNT_SCALE["scale"] == 100.0

    # Control: when v3 does carry a scale it is applied (686 runs). 52.5 bugs
    # on a 210 scale read as z = 25.0, and the module scale is updated.
    try:
        vm._listed_leaf_evidence(
            source, _listed_inputs(),
            {"rows": [], "bugHuntScale": {"maxPlanted": 140.0, "maxUnplanted": 70.0, "scale": 210.0}})
        assert q.BUG_HUNT_SCALE["scale"] == 210.0
        result_scaled = vm._listed_leaf_evidence(source, _listed_inputs(), {"rows": []})
        assert result_scaled["observations"]["bugHunt"].z == pytest.approx(25.0)
    finally:
        q.BUG_HUNT_SCALE.update({"maxPlanted": 60.0, "maxUnplanted": 40.0, "scale": 100.0})


# --------------------------------------------------------------------------- value_v3 3014, 3023->3026


def _outside_member(row_id, *, cost, displayed, workload="main"):
    """A synthetic assembled row for ``_valuation_outside_entries``.

    ``summary`` is an object with a ``displayed`` attribute, matching the
    assembled rows the function reads (``row["summary"].displayed``)."""
    return {
        "id": row_id,
        "cost": {"workload": workload, "costUsd": cost},
        "plan": {"costUsd": cost},
        "summary": SimpleNamespace(displayed=displayed),
        "valuationGate": {"outcome": v.GATE_UNVERIFIED},
    }


# anchor_object over references 10 and 100 pads to low=5, high=200.
_ANCHORS = anchor_math.anchor_object({"r1": 10.0, "r2": 100.0}, basis="api", workload="main")


def test_valuation_outside_member_with_missing_or_nonpositive_cost_is_skipped():
    """value_v3.py:3014: a valuation-outside member whose basis cost is ``None``
    or ``<= 0`` is skipped (``continue`` at 3014) and produces no entry, while a
    member with a positive cost beside it is listed normally.

    Root cause: every HEAD valuation-outside row (the Fable 5.2 family on the
    api and plan gates) has a large positive cost and a printed quality, and
    ``displayed`` is never ``None`` for a ranked row in the refreshed data, so
    neither the cost guard nor the ``None``-quality arc below runs. A row
    can be ranked with no cost score (no basket cost) or no quality (no
    observed leaves) -- those rows must not crash the disclosure, hence the
    guards. Synthetic members reach them directly.
    """
    members = [
        _outside_member("no-cost", cost=None, displayed=50.0),
        _outside_member("zero-cost", cost=0.0, displayed=50.0),
        _outside_member("priced", cost=250.0, displayed=50.0),
    ]
    workload_values = {"priced": 40.0, "other": 30.0}
    entries = v._valuation_outside_entries(
        members, "api", _ANCHORS, {}, workload_values,
        ranks_main={"priced": 2}, ranks_within={}, main="main", o94_applies=False)
    # Only the priced member is listed; the cost-less members are skipped.
    assert [entry["row"] for entry in entries] == ["priced"]
    entry = entries[0]
    assert entry["reason"] == v.GATE_UNVERIFIED
    assert entry["costUsd"] == 250.0
    assert entry["side"] == "above"
    assert entry["beyondFactor"] == pytest.approx(1.25)  # 250 / high 200
    assert entry["exceedsFactorLimit"] is False
    # unclipped score 100*(ln200-ln250)/(ln200-ln5); value = .25*score+.75*50.
    assert entry["unclippedCostScore"] == pytest.approx(-6.04908764544621)
    assert entry["unclippedValue"] == pytest.approx(35.98772808863845)
    # Rank among workload values {priced: 40, other: 30}: none above 35.99 -> 1.
    assert entry["unclippedRank"] == 1
    assert entry["clippedRank"] == 2
    assert entry["currentTariffCostUsd"] is None  # outcome is not GATE_NOT_IN_FORCE


def test_valuation_outside_member_without_quality_keeps_none_unclipped_rank():
    """value_v3.py:3023->3026: when ``unclipped_value`` is ``None`` (quality
    ``None``, so ``value_score`` at 3017 returns ``None``), ``unclipped_rank``
    stays ``None`` (3023 -> 3026) instead of being competition-ranked; the
    entry is still listed with its cost score and factor.

    Root cause: as above -- no ranked row in the refreshed build has
    ``displayed is None``, so every real valuation-outside entry takes the
    ranked branch at 3023-3025. Synthetic member with ``displayed=None``
    reaches the guard directly.
    """
    members = [_outside_member("no-quality", cost=250.0, displayed=None)]
    entries = v._valuation_outside_entries(
        members, "api", _ANCHORS, {}, {"no-quality": 10.0, "other": 99.0},
        ranks_main={"no-quality": 7}, ranks_within={}, main="main", o94_applies=False)
    assert len(entries) == 1
    entry = entries[0]
    assert entry["row"] == "no-quality"
    assert entry["reason"] == v.GATE_UNVERIFIED
    assert entry["costUsd"] == 250.0
    assert entry["unclippedCostScore"] == pytest.approx(-6.04908764544621)
    # No quality -> no unclipped value -> no unclipped rank (3023 -> 3026),
    # even though another row's published value (99.0) exceeds any value here.
    assert entry["unclippedValue"] is None
    assert entry["unclippedRank"] is None
    assert entry["clippedRank"] == 7
    assert entry["beyondFactor"] == pytest.approx(1.25)
