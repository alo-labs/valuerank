"""WBS 3a (coverage builder): behavioural red-first tests for the copied 2026-12-27 builder.

Pattern: research/2026-12-17-ember-1-1-admission/coverage/build_coverage.py, adapted per
PLAN.md WBS 3 item 3a. These tests import the copied builder by path (repo pattern for
research tests: tests/test_swe_tracks_selection.py imports a research builder via
importlib + valuerank.paths.ROOT, so the builders stay beside their scripts and the tests
live here, not beside them; testpaths = ["tests"] means beside-script tests would not be
collected by the default run).
"""

from __future__ import annotations

import importlib.util
import json
import urllib.parse
from datetime import date
from pathlib import Path

import pytest

from valuerank.paths import ROOT

BUILDER = ROOT / "research/2026-12-27-refresh/coverage/build_coverage.py"
COVERAGE_DOC = ROOT / "research/2026-12-27-refresh/coverage/coverage-2026-12-27.json"
LEAF_SEARCHES = ROOT / "research/2026-12-27-refresh/coverage/leaf-searches.json"
COHORT = ROOT / "research/2026-12-27-refresh/aa/cohort.json"
PLANNED_CUTOFF = date(2026, 12, 28)
STUBS = {"gpt-6.2-astra-xhigh", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-astra-medium", "gpt-6.2-astra-high"}


@pytest.fixture(scope="module")
def builder():
    spec = importlib.util.spec_from_file_location("build_coverage_20261227", BUILDER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load(path: Path):
    return json.loads(path.read_text())


@pytest.fixture(scope="module")
def coverage_doc():
    return load(COVERAGE_DOC)


@pytest.fixture(scope="module")
def cohort_ids():
    return [c["id"] for c in load(COHORT)["configurations"]]


def test_copied_builder_names_no_dec17_path_instant_or_commit():
    """3a: the copied builder names no 2026-12-17 path, no 2026-12-17 read instant and not the Dec-17 commit.
    (The string 2026-12-17 may appear only as the carried stub's own capture.observedAt provenance and as a
    dated mention of the previous capture, never as a read instant.)"""
    text = BUILDER.read_text()
    for banned in ("2026-12-17-ember-1-1-admission", "436b2f3ffeae4fbb6c38ceb06af9435549b703aa",
                   "tbench-scrape-2026-12-17", "tbench-v40-scrape-2026-12-17", "coverage-2026-12-17",
                   "2026-12-17T04:", "2026-12-17T23:"):
        assert banned not in text, banned


def test_cohort_sha_and_41_configurations(builder, cohort_ids):
    """3a/1.2b: the cohort is the existing aa/cohort.json, never regenerated (sha256 ce013b3c...e47002), 41 configurations."""
    import hashlib

    assert hashlib.sha256(COHORT.read_bytes()).hexdigest() == "ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002"
    assert len(cohort_ids) == 41
    assert builder.CONFIGS_IDS == cohort_ids if hasattr(builder, "CONFIGS_IDS") else [c["id"] for c in builder.CONFIGS] == cohort_ids


def test_frontier_physics_replaces_critpt_in_all_three_field_tables(builder):
    """3a: frontierPhysics replaces critpt in FRACTION_FIELDS/AA_LEAF_KEYS/TRACKS; no frontierCode20 (old
    spelling), automationBenchPartialScore (old spelling) or critptAgenticHard anywhere in the tables."""
    assert builder.FRACTION_FIELDS.get("frontierPhysics") == "frontierphysics"
    assert builder.FRACTION_FIELDS.get("frontierCode") == "frontiercode20"
    assert builder.FRACTION_FIELDS.get("automationBench") == "automationbenchPartialScore"
    assert "critpt" not in builder.FRACTION_FIELDS
    assert "frontierPhysics" in builder.AA_LEAF_KEYS and "critpt" not in builder.AA_LEAF_KEYS
    for track in ("common", "max", "aicd"):
        assert "frontierPhysics" in builder.TRACKS[track][1], track
        assert "critpt" not in builder.TRACKS[track][1], track
    tables = repr((builder.FRACTION_FIELDS, builder.AA_LEAF_KEYS, builder.TRACKS))
    for banned in ("frontierCode20", "automationBenchPartialScore", "critptAgenticHard"):
        assert banned not in tables, banned


def test_aa_leaf_searches_shape_for_missing_pairs(coverage_doc):
    """3a: an AA-leaf missing pair gets a board-leaf-shaped search that passes apply_leaf_evidence's shape
    checks (searchedOn, openWeb queries, every candidate resolved) and names the stub page + re-read date.
    The register-only promise: no candidate registers a publisher that is not already in
    sourceRegistry[leaf] of data/leaf_evidence.json."""
    searches = load(LEAF_SEARCHES)["searches"]
    by_pair = {(s["modelId"], s["leaf"]): s for s in searches}
    registry = load(ROOT / "data/leaf_evidence.json")["sourceRegistry"]
    for leaf in ("frontierCode", "terminalBench", "gdpPdf", "automationBench", "omniscience", "hle", "tbScience", "frontierPhysics"):
        entry = by_pair[("gpt-6.2-astra-high", leaf)]
        assert entry["searchedOn"] >= "2026-12-27", entry
        assert entry.get("openWeb", {}).get("queries"), entry["modelId"]
        for cand in entry["openWeb"].get("candidates", []):
            assert cand.get("resolution") in ("register", "reject") and cand.get("reason"), cand
            if cand["resolution"] == "register":
                assert cand.get("publisher") in registry.get(leaf, []), (leaf, cand)
        assert any("artificialanalysis.ai/models/gpt-6-2-astra-high" in s for s in entry["sources"]), entry["sources"]


def test_every_missing_leaf_pair_has_search_within_7_days_of_planned_cutoff(coverage_doc):
    """3a: before the 7.2a rehearsal, every (id, missing leaf) pair of every incomplete configuration has a
    search dated within 7 days of the planned cutoff 2026-12-28 (value_v3.check_leaf_searches)."""
    from valuerank.value_v3 import check_leaf_searches

    searches = load(LEAF_SEARCHES)["searches"]
    registry = load(ROOT / "data/leaf_evidence.json")["sourceRegistry"]
    incomplete = [{"id": r["modelId"], "name": r["displayName"], "effort": r["effort"], "missing": r["missingUnion"]}
                  for r in coverage_doc["membership"]["perConfiguration"] if r["missingUnion"]]
    documents = {"leafEvidence": {"searches": searches, "sourceRegistry": registry}}
    # strictest reading: frontier set = every cohort id, so every search must carry a resolved open-web step
    check_leaf_searches(incomplete, documents, PLANNED_CUTOFF, frozenset(r["id"] for r in incomplete))


def test_blank_sixth_aicd_column_keeps_80_points_with_null_bug_diagnostic(builder):
    """3a: a blank sixth project column gives bug: None in the diagnostics and keeps the 80-point leaf value."""
    vals = builder.aicd_values({"laravel": "9.37", "react": "9.92", "python": "17.77", "speed": "14.52",
                                "edge": "20", "bug": "", "penalty": "0"})
    assert vals["bug"] is None
    assert vals["new80Points"] == 71.58  # 9.37+9.92+17.77+14.52+20


def test_blank_o236_column_drops_the_leaf(builder):
    """3a/O228/O236: a blank in any of the five O236 columns still drops the leaf (raises, as the builder
    refuses a row it cannot score) -- never silently zero-fills."""
    base = {"laravel": "9", "react": "9", "python": "17", "speed": "14", "edge": "20", "bug": "19", "penalty": "0"}
    for col in ("laravel", "react", "python", "speed", "edge"):
        row = dict(base, **{col: ""})
        with pytest.raises((ValueError, TypeError)):
            builder.aicd_values(row)


BOARD_DOMAIN = {
    "bugHunt": "bughunt.productcompass.pm",
    "vulcanBench": "vulcanbench.com",
    "livebench2Overall": "livebench.ai",
    "aiCodingDaily": "aicodingdaily.com",
    "argoBench": "argo-bench.com",
    "terminalBench": "artificialanalysis.ai",
    "frontierCode": "artificialanalysis.ai",
    "gdpPdf": "artificialanalysis.ai",
    "automationBench": "artificialanalysis.ai",
    "omniscience": "artificialanalysis.ai",
    "hle": "artificialanalysis.ai",
    "tbScience": "artificialanalysis.ai",
    "frontierPhysics": "artificialanalysis.ai",
}
LEAF_BOARD_KEY = {"bugHunt": "bug-hunt", "vulcanBench": "vulcan-bench", "livebench2Overall": "livebench2-overall",
                  "aiCodingDaily": "aicd", "argoBench": "argo-bench"}

def _coverage_status(coverage_doc, model_id, leaf):
    if leaf in LEAF_BOARD_KEY:
        board = next(b for b in coverage_doc["benchmarks"] if b["key"] == LEAF_BOARD_KEY[leaf])
        return board["coverage"][model_id].get("status")
    return "missing" if leaf in coverage_doc["aaLeaves"][model_id].get("missing", []) else "present"

def test_board_domain_candidates_get_truthful_reject_reason():
    """WBS 3a round-1 fix 6: a candidate on the leaf's own board domain is first-party, so the
    'publisher not registered' boilerplate must not be applied to it; the reason names the board's
    own page, the exact configuration and the coverage status. The two vulcanbench.com pages for
    gpt-6.3-astra-low (coverage cell absent) are the case in point. Non-board-domain Bing
    candidates keep the existing boilerplate; builder candidates are untouched."""
    searches = load(LEAF_SEARCHES)["searches"]
    coverage_doc = load(COVERAGE_DOC)
    board_domain_hits = 0
    for s in searches:
        family_effort = s["modelId"]
        for cand in s.get("openWeb", {}).get("candidates", []):
            host = urllib.parse.urlparse(cand["url"]).netloc
            injected = str(cand.get("foundBy", "")).startswith("Bing")
            if injected and host == BOARD_DOMAIN.get(s["leaf"]):
                board_domain_hits += 1
                status = _coverage_status(coverage_doc, s["modelId"], s["leaf"])
                assert "the board's own page" in cand["reason"], cand
                assert "carries no exact-configuration value" in cand["reason"], cand
                assert f"coverage cell: {status}" in cand["reason"], cand
                assert "publisher not registered" not in cand["reason"], cand
                assert "not a first-party publication" not in cand["reason"], cand
            elif injected and host != "vulcanbench.com":
                # the generic boilerplate stays for pages that are not the board's own domain
                # (vulcanbench.com on any other leaf takes neither branch: it is not that leaf's
                # board page, and the boilerplate as written names the wrong leaf family)
                assert "publisher not registered" in cand["reason"], cand
    assert board_domain_hits >= 1
    # the concrete round-1 case: both vulcanbench.com pages for gpt-6.3-astra-low / vulcanBench
    entry = next(s for s in searches if s["modelId"] == "gpt-6.3-astra-low" and s["leaf"] == "vulcanBench")
    vd = [c for c in entry["openWeb"]["candidates"] if urllib.parse.urlparse(c["url"]).netloc == "vulcanbench.com"
          and str(c.get("foundBy", "")).startswith("Bing")]
    assert {c["url"] for c in vd} == {"https://vulcanbench.com/models/gpt-6-astra.html",
                                      "https://vulcanbench.com/benchmarks.html"}
    for cand in vd:
        assert "coverage cell: absent" in cand["reason"], cand

def test_injector_default_results_path_is_committed_file():
    """WBS 3a round-1 fix 5: the injector defaults to the committed web-search-results JSON beside
    it (sha256 945f40bf...), not an uncommitted /tmp path; the README names that committed path."""
    import hashlib
    text = (ROOT / "research/2026-12-27-refresh/coverage/inject_web_candidates.py").read_text()
    assert 'Path(__file__).with_name("web-search-results-2026-12-27.json")' in text
    assert "/tmp/wbs3a-search/results.json" not in text
    results = ROOT / "research/2026-12-27-refresh/coverage/web-search-results-2026-12-27.json"
    assert hashlib.sha256(results.read_bytes()).hexdigest() == "945f40bfbb8a79cdc7ac124cac64106e8cd5ed4031e26188b15ad00ffc77c2c1"
    readme = (ROOT / "research/2026-12-27-refresh/coverage/README.md").read_text()
    assert "inject_web_candidates.py research/2026-12-27-refresh/coverage/web-search-results-2026-12-27.json" in readme
    assert "<results.json>" not in readme

def test_built_coverage_aicd_and_aa_shapes(coverage_doc, cohort_ids):
    """The built file: 41 configurations, aicd cells carry 80-point values with components, AA leaves use
    the v5.1.1 fields, and the five carried stubs are missing every AA leaf."""
    assert [c["modelId"] for c in coverage_doc["membership"]["perConfiguration"]] == cohort_ids
    aicd = next(b for b in coverage_doc["benchmarks"] if b["key"] == "aicd")
    cell = aicd["coverage"]["gpt-6.2-astra-high"]
    if cell["status"] == "exact":
        assert cell["value"] == pytest.approx(100 * 71.58 / 80, abs=0.02)
        assert cell["diagnostics"]["bug"] is None
    for stub in STUBS:
        assert set(coverage_doc["aaLeaves"][stub]["missing"]) >= {"frontierCode", "frontierPhysics", "automationBench"}, stub
