"""E4g TDD tests for the O209 confirmation round of r248 / v3.13.0.

Item 2 (Medium): O166 compares against the previous release. The previous release for v3.14.0 is
v3.13.0 (the v3.14.0 RELEASE_NOTES in valuerank/site/changelog.py compares ranks against v3.13.0),
so data/previous_ranking_coverage.json must pin v3.13.0 with the counts v3.13.0 published in
origin/main data/scores.json: max 8 of 38, aicd 14 of 38, common 29 of 38.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

from valuerank import site  # noqa: F401  (package import smoke)
from valuerank.paths import DATA
from valuerank.site import changelog

ROOT = Path(__file__).resolve().parents[1]


def _previous_release() -> str:
    """The release the current release's changelog note compares against (v3.13.0 -> v3.12.0)."""
    current = json.loads((DATA / "scores.json").read_text())["version"]
    note = changelog.RELEASE_NOTES[current]
    match = re.search(r"against (v\d+\.\d+\.\d+)", note)
    assert match, note
    return match.group(1)


def test_previous_coverage_pin_equals_previous_release():
    pin = json.loads((DATA / "previous_ranking_coverage.json").read_text())
    assert pin["version"] == _previous_release(), pin["version"]


def test_previous_coverage_counts_are_v312_published():
    pin = json.loads((DATA / "previous_ranking_coverage.json").read_text())
    assert pin["version"] == "v3.13.0", pin["version"]
    assert pin["tracks"]["max"]["ranked"] == 8 and pin["tracks"]["max"]["cohort"] == 38
    assert pin["tracks"]["aicd"]["ranked"] == 14 and pin["tracks"]["aicd"]["cohort"] == 38
    assert pin["tracks"]["common"]["ranked"] == 29 and pin["tracks"]["common"]["cohort"] == 38
