"""WBS 2.2 tests for verify_aa.py (2026-12-27 refresh).

Run: .venv/bin/python -m pytest research/2026-12-27-refresh/aa/test_verify_aa.py -q
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
ROOT = HERE.parent.parent.parent  # research/2026-12-27-refresh/aa -> repo root is 3 up? aa(0) refresh(1) research(2) root(3) -> parent x3 of HERE? HERE.parent=refresh, .parent=research, .parent=root
# HERE = .../research/2026-12-27-refresh/aa ; parents: refresh, research, repo root
ROOT = HERE.parent.parent.parent

spec = importlib.util.spec_from_file_location("verify_aa", HERE / "verify_aa.py")
verify_aa = importlib.util.module_from_spec(spec)
sys.modules["verify_aa"] = verify_aa
spec.loader.exec_module(verify_aa)


def load(name):
    return json.loads((HERE / name).read_text())


def real_pts():
    return verify_aa.chart_points(load("chart-capture.json"))


# --- (a) Ember checks -------------------------------------------------------

def test_ember_roster_matches_real_chart_and_rosters():
    chart = load("chart-capture.json")
    cohort = load("cohort.json")["configurations"]
    mapping = load("aa_mapping.json")
    config_rows = load("configuration-map-proposal.json")["rows"]
    pts = verify_aa.chart_points(chart)
    plotted = verify_aa.ember_plotted_names(pts)
    # What the chart actually plots, derived from the roster file (not a literal):
    expected = {m["displayName"] for m in mapping if "Ember 1.1" in m["displayName"]}
    assert set(plotted) == expected
    assert any("(high)" in n for n in plotted)
    assert any("(xhigh)" in n for n in plotted)
    assert verify_aa.ember_roster_mismatches(pts, cohort, mapping, config_rows) == []


def test_ember_roster_rejects_max_only_chart():
    cohort = [
        {"id": "muse-ember-1-1-high", "displayName": "Muse Ember 1.1 (high)", "chartTier": "frontier"},
        {"id": "muse-ember-1-1-xhigh", "displayName": "Muse Ember 1.1 (xhigh)", "chartTier": "frontier"},
        {"id": "muse-ember-1-1", "displayName": "Muse Ember 1.1 (max)", "chartTier": "frontier"},
    ]
    mapping = [{"id": c["id"], "displayName": c["displayName"]} for c in cohort]
    config_rows = {c["id"]: {} for c in cohort}
    pts = [("Muse Ember 1.1 (max)", 37, 76.02, 0.0, 0.0)]  # max only: old assumption
    mismatches = verify_aa.ember_roster_mismatches(pts, cohort, mapping, config_rows)
    assert mismatches, "max-only chart must not pass when roster plots high/xhigh too"
    assert any("high" in m for m in mismatches)


def test_ember_roster_rejects_mapping_id_mismatch():
    cohort = [{"id": "muse-ember-1-1-high", "displayName": "Muse Ember 1.1 (high)", "chartTier": "frontier"}]
    mapping = [{"id": "muse-ember-1-1", "displayName": "Muse Ember 1.1 (high)"}]  # wrong id
    config_rows = {"muse-ember-1-1-high": {}}
    pts = [("Muse Ember 1.1 (high)", 34, 50.25, 0.0, 0.0)]
    mismatches = verify_aa.ember_roster_mismatches(pts, cohort, mapping, config_rows)
    assert mismatches and any("muse-ember-1-1-high" in m for m in mismatches)


# --- (b) carried pages exempt ----------------------------------------------

def test_carried_pages_exempt_from_tolerance_on_real_data():
    cohort = load("cohort.json")["configurations"]
    pages_doc = load("aa-pages.json")
    carried = verify_aa.carried_page_ids(pages_doc)
    assert carried == {p["id"] for p in pages_doc["pages"] if p.get("carried")}
    assert len(carried) == len([p for p in pages_doc["pages"] if p.get("carried")])
    bad, exempt = verify_aa.page_tolerance_problems(cohort, pages_doc, carried)
    assert bad == []
    assert set(exempt) == carried
    for cid in carried:  # stub really has no metrics to compare
        page = next(p for p in pages_doc["pages"] if p["id"] == cid)
        assert "intelligenceIndex" not in page["model"]


def test_carried_pages_exempt_from_7day_but_noncarried_stale_fails():
    pages_doc = {"pages": [
        {"id": "carried-1", "carried": True, "capture": {"observedAt": "2026-12-17T04:54:47Z"}, "model": {}},
        {"id": "fresh-1", "capture": {"observedAt": "2026-12-26T00:00:00Z"}, "model": {}},
        {"id": "stale-1", "capture": {"observedAt": "2026-12-10T00:00:00Z"}, "model": {}},
    ]}
    stale, exempt = verify_aa.pages_outside_7_days(
        pages_doc, "2026-12-26T22:54:29Z", {"carried-1"})
    assert exempt == ["carried-1"]
    assert stale == ["stale-1"]


# --- (c) vanished manifest rows inspected -----------------------------------

def test_vanished_rows_inspected_and_reasoned_ones_pass():
    rows = [
        {"id": "a", "label": "Agent - Old Model", "classification": "other",
         "reason": "model outside the cohort (O51)"},
        {"id": "b", "label": "Agent - Exact Model (Max)", "classification": "exact",
         "configurationId": "some-model", "reason": "agent retired; recorded 2026-12-27"},
    ]
    lines = verify_aa.vanished_inspection_lines(rows)
    assert len(lines) == len(rows)
    assert any("Agent - Old Model" in l and "other" in l for l in lines)
    assert any("Agent - Exact Model (Max)" in l and "exact" in l for l in lines)
    assert verify_aa.vanished_problems(rows, {}) == []


def test_vanished_malformed_exact_row_without_any_configuration_id_fails():
    """v-w22-apply L2: an exact row with no configurationId anywhere (not on the row, not via
    exactRegistrations) is malformed and must be rejected, reason or not."""
    rows = [{"id": "d", "label": "Agent - Ghost Model (Max)", "classification": "exact"}]
    problems = verify_aa.vanished_problems(rows, {})
    assert problems and any("Ghost Model" in p or "configurationId" in p for p in problems)
    # an exact row bound via exactRegistrations but carrying no reason still fails (existing rule)
    rows2 = [{"id": "e", "label": "Agent - Bound Model (Max)", "classification": "exact",
              "reason": "agent retired"}]
    assert verify_aa.vanished_problems(rows2, {})  # bound nowhere -> malformed, reason does not cure it
    # and a well-formed exact row with a reason passes
    rows3 = [{"id": "f", "label": "Agent - Bound Model (Max)", "classification": "exact",
              "configurationId": "some-model", "reason": "agent retired"}]
    assert verify_aa.vanished_problems(rows3, {}) == []


def test_vanished_exact_registration_without_reason_fails():
    rows = [{"id": "b", "label": "Agent - Exact Model (Max)", "classification": "exact",
             "configurationId": "some-model"}]  # no reason recorded
    problems = verify_aa.vanished_problems(rows, {})
    assert problems and any("some-model" in p for p in problems)
    # also via exactRegistrations label binding, with no configurationId on the row
    rows2 = [{"id": "c", "label": "Agent - Exact Model (Max)", "classification": "exact"}]
    problems2 = verify_aa.vanished_problems(
        rows2, {"Agent - Exact Model (Max)": "some-model"})
    assert problems2


# --- (d) expected counts from proposal/chart, no literals --------------------

def test_expected_counts_read_from_proposal_and_chart():
    proposal = load("manifest-proposal.json")
    chart = load("chart-capture.json")
    capture_configs = load("coding_agents_capture.json")["configurations"]
    summary = verify_aa.manifest_count_summary(proposal, chart)
    assert summary["newRows"] == len(proposal["newRows"])
    assert summary["relabelledRows"] == len(proposal["relabelledRows"])
    assert summary["vanishedRows"] == len(proposal["vanishedRows"])
    assert summary["circles"] == chart["circleCount"] == len(chart["hovers"])
    assert verify_aa.proposal_count_problems(proposal, capture_configs) == []
    # a relabelled row whose newLabel disagrees with the capture must be caught
    bad_proposal = json.loads(json.dumps(proposal))
    if bad_proposal["relabelledRows"]:
        bad_proposal["relabelledRows"][0]["newLabel"] = "No Such Label"
        assert verify_aa.proposal_count_problems(bad_proposal, capture_configs)


def test_unmapped_header_counts_match_chart():
    chart = load("chart-capture.json")
    text = (HERE / "unmapped-circles.md").read_text()
    counts = verify_aa.unmapped_header_counts(text)
    assert counts["plotted"] == chart["circleCount"] == len(chart["hovers"])
    assert counts["mapped"] + counts["unmapped"] == counts["plotted"]


def test_retained_matches_frontier_capture_and_inventory_files():
    cohort = load("cohort.json")["configurations"]
    retained = {r["id"] for r in cohort if r["chartTier"] == "retained"}
    frontier_retained = {r["id"] for r in load("aa_frontier_capture.json")["retained"]}
    inventory_retained = {r["id"] for r in load("aa_reconciliation_inventory.json")["retainedRows"]}
    assert retained == frontier_retained == inventory_retained


def test_verify_source_has_no_count_literals_or_old_folder_paths():
    source = (HERE / "verify_aa.py").read_text()
    assert "2026-12-27-refresh" in source
    assert "2026-12-17-ember-1-1-admission" not in source
    assert "2026-12-17" not in source  # say Dec-17 in prose; no dated-folder literal anywhere
    for token in ["==13", "==164", "len(retained)==9", "only Ember 1.1 (max)",
                  '==["Muse Ember 1.1 (max)"]']:
        assert token not in source, token
    assert not re.search(r"\b164\b", source)
    # v-w22-apply L1: the ban must also catch spaced equality and the chart-count word;
    # prove the patterns bite on synthetic bad source (the old token list missed both).
    synthetic = 'check(len(retained) == 13, "all 108 circles plotted")'
    old_tokens = ["==13", "==164", "len(retained)==9"]
    assert not any(t in synthetic for t in old_tokens)  # documents the old miss
    assert re.search(r"==\s*13\b", synthetic) and re.search(r"\b108\b", synthetic)
    assert not re.search(r"==\s*13\b", source), "spaced == 13 in verify_aa.py"
    assert not re.search(r"\b108\b", source), "\\b108\\b in verify_aa.py"
    assert not re.search(r"==\s*164\b|\b164\b", source)


def test_apply_aa_docstring_names_2026_12_27_folder():
    source = (HERE / "apply_aa.py").read_text()
    docstring = source.split('"""')[1]
    assert "2026-12-27-refresh" in docstring
    assert "2026-12-17" not in docstring


def test_verify_main_passes_on_real_data(capsys):
    assert verify_aa.main() == 0
    out = capsys.readouterr().out
    assert "E370" in out and "carried" in out.lower()
    assert "ALL PASS" in out
