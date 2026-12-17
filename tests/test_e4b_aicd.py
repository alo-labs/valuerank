"""E4b (O2XX-AICD): AI Coding Daily's leaf follows the board's 2026-12-06 weights.

Laravel 10 + React-TS 10 + Python 20 + Improve-Speed 20 + Edge 20 = 80 points,
scaled to 0-100; Bug Finding and the consistency penalty stay out, and a row
without Improve-Speed loses the leaf (as O228).
"""

from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

from valuerank import quality as q
from valuerank import value_v3 as v
from valuerank.paths import ROOT


def _apply_script():
    spec = importlib.util.spec_from_file_location(
        "e4b_build_third_party", ROOT / "research" / "2026-12-17-ember-1-1-admission" / "e4b" / "build_third_party.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_leaf_is_80_points_scaled_to_100():
    assert q.AICD_POINTS == 80.0
    assert q.aicd_z(40.0).z == pytest.approx(50.0)
    assert q.aicd_z(80.0).z == 100.0
    assert q.aicd_z(95.0).z == 100.0  # clipped, as before
    # Muse Ember 1.1 (max): 63.80 points at the new maxima reads 79.75.
    assert q.aicd_z(63.8).z == pytest.approx(79.75)


def test_the_documented_domain_is_points_of_80():
    assert q.LEAF_DOMAINS["aiCodingDaily"] == ("points of 80", 0.0, 80.0)
    assert q.clip_audit("aiCodingDaily", 80.0)["domainValid"]
    assert not q.clip_audit("aiCodingDaily", 80.5)["domainValid"]


def test_the_track_unit_is_points_of_80_not_90():
    assert v.TRACK_UNITS["points of 80"] is q.aicd_z
    assert "points of 90" not in v.TRACK_UNITS


def test_the_narrow_noise_reading_is_one_trial_per_point_of_80():
    assert v.AICD_NARROW_TASKS == 80


def test_a_swe_track_record_in_points_of_80_scores_scaled():
    document = {
        "sources": {"aiCodingDaily": {"benchmark": "AI Coding Daily", "publisher": "AI Coding Daily",
                                      "updated": "2026-12-15", "url": "https://aicodingdaily.com/leaderboard",
                                      "harness": "varies", "unit": "points of 80"}},
        "records": [{"modelId": "muse-ember-1-1", "leaf": "aiCodingDaily", "value": 63.8,
                     "sourceLabel": "Muse Ember 1.1 (Max)", "effort": "max", "harness": "OpenCode",
                     "tested": "2026-12-09"}],
    }
    page = {"slug": "muse-ember-1-1", "terminalBench41": None}
    with q.active_track("aicd"):
        evidence = v.leaf_evidence("muse-ember-1-1", "max", page, [], None, {}, v.track_records({"sweTracks": document}))
    assert evidence["observations"]["aiCodingDaily"].z == pytest.approx(79.75)


def test_the_apply_scripts_leaf_sum_excludes_bug_finding_and_penalty():
    apply = _apply_script()
    row = {"laravel": 8.45, "react": 9.0, "python": 15.8, "speed": 13.8, "edge": 16.75, "bug": 17.08, "penalty": -0.04}
    assert apply.aicd_points(row) == pytest.approx(63.8)


@pytest.mark.parametrize("row", [
    {"laravel": 8.45, "react": 9.0, "python": 15.8, "edge": 16.75},                    # no Improve-Speed key
    {"laravel": 8.45, "react": 9.0, "python": 15.8, "speed": "", "edge": 16.75},       # blank Improve-Speed
    {"laravel": 8.45, "react": 9.0, "python": 15.8, "speed": None, "edge": 16.75},     # missing Improve-Speed
])
def test_a_row_without_improve_speed_loses_the_leaf(row):
    apply = _apply_script()
    assert apply.aicd_points(row) is None
