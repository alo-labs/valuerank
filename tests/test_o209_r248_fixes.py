"""E4f TDD tests for the O209 review of r248 / v3.13.0 (M2, M3 code changes).

M2: the O234 route note in data/plan_cost_routes.json must carry the amended O234
wording (Ember 1.1 admitted at v3.13.0; the route prices its Plan rows), not the
pre-admission "after the 2026-12-03 cutoff / moves no ranking / not in the cohort".
M3: valuerank/emit_docs.py's AI Coding Daily leaf formula must divide by 80 (O236),
matching LEAF_DOMAINS "points of 80" (tests/test_e4b_aicd.py).
"""
from __future__ import annotations

import json

from valuerank import emit_docs
from valuerank.paths import DATA

ROUTE_ID = "muse-code-power-muse-ember-1-1-owner-reading"


def test_m3_aicd_formula_divides_by_80():
    formula = emit_docs.LEAF_TRANSFORMS["aiCodingDaily"]
    assert "points / 80" in formula, formula
    assert "points / 90" not in formula, formula


def test_m2_o234_route_note_amended():
    doc = json.loads((DATA / "plan_cost_routes.json").read_text())
    route = next(r for r in doc["routes"] if r["id"] == ROUTE_ID)
    notes = route["notes"]
    # Stale pre-admission claims must be gone.
    assert "after the 2026-12-03 release cutoff" not in notes, notes
    assert "moves no ValueRank ranking" not in notes, notes
    assert "Muse Ember 1.1 is not in the cohort" not in notes, notes
    # Amended O234 wording (AGENTS.md O234 amendment at v3.13.0) must be present.
    assert "v3.13.0" in notes, notes
    assert "prices Muse Ember 1.1 (max)" in notes, notes
