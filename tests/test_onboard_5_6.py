"""WBS 1.4: one matching test per new cohort configuration (2026-12-27 cohort).

Each test names a row the boards actually list under an exact model and effort
(research/2026-12-27-refresh/third-party/new-rows.md, read 2026-12-26) and
asserts the matcher resolves it to exactly that configuration — never to a
sibling effort or version. Rows a board lists only at another effort, or not
at all, stay unmatched (recorded in notes/wbs1.4-notes.md).
"""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from valuerank import bug_hunt_names, build_scores, build_tb4, exact_match as em, fetch_livebench

NEW12 = (
    ("claude-opus-5-6-low", "low"),
    ("claude-opus-5-6-medium", "medium"),
    ("claude-opus-5-6-high", "high"),
    ("claude-opus-5-6-xhigh", "xhigh"),
    ("claude-opus-5-6", "max"),
    ("claude-sonnet-5-6-low", "low"),
    ("claude-sonnet-5-6-medium", "medium"),
    ("claude-sonnet-5-6-high", "high"),
    ("claude-sonnet-5-6", "max"),
    ("muse-ember-1-1-high", "high"),
    ("muse-ember-1-1-xhigh", "xhigh"),
    ("gpt-6.3-astra-low", "low"),
)

# tbench.ai TB 4.1 rendered rows (third-party/tbench/rows-v41.json; PLAN 1.4).
TB4_ROWS = [
    {"model": "Opus 5.6 (max)", "agent": "Claude Code", "resolutionRatePct": 70.30},
    {"model": "Sonnet 5.6 (max)", "agent": "Claude Code", "resolutionRatePct": 69.39},
    {"model": "Muse Ember 1.1 (xhigh)", "agent": "Muse Code", "resolutionRatePct": 47.27},
    {"model": "GPT-6.3 Astra (max)", "agent": "Codex", "resolutionRatePct": 68.18},
]

# Bug Hunt current (non-superseded) rows (third-party/bughunt/rows.json).
BUG_HUNT_ROWS = [
    {"model": "Opus 5.6 (max effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 64.3},
    {"model": "Opus 5.6 (xhigh effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 58.0},
    {"model": "Opus 5.6 (high effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 52.7},
    {"model": "Opus 5.6 (medium effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 51.0},
    {"model": "Opus 5.6 (low effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 51.3},
    {"model": "Sonnet 5.6 (max effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 49.0},
    {"model": "Sonnet 5.6 (xhigh effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 44.0},
    {"model": "Sonnet 5.6 (high effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 43.7},
    {"model": "Sonnet 5.6 (medium effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 37.3},
    {"model": "Sonnet 5.6 (low effort) - mean of 3", "harness": "Claude Code", "fixedOf105": 38.3},
    {"model": "Muse Ember 1.1 (max effort, Muse Code, Meta API) - mean of 5", "harness": "Muse Code", "fixedOf105": 34.8},
    {"model": "Muse Ember 1.1 (xhigh effort, Muse Code, Meta API) - mean of 5", "harness": "Muse Code", "fixedOf105": 34.0},
    {"model": "Muse Ember 1.1 (high effort, Muse Code, Meta API) - mean of 5", "harness": "Muse Code", "fixedOf105": 34.2},
    {"model": "GPT-6.3 Astra (low effort) - mean of 3", "harness": "Codex CLI", "fixedOf105": 50.3},
]


# --- tbench.ai: TB4_BASE_NAMES (select_tb4_row) + EXACT_ALIAS (build_tb4) ---

def test_tb4_opus_5_6_max_matches_its_max_row_only():
    assert em.tb4_model_ids("Opus 5.6") == ("claude-opus-5-6", "claude-opus-5-6-xhigh", "claude-opus-5-6-high", "claude-opus-5-6-medium", "claude-opus-5-6-low")
    assert em.select_tb4_row("claude-opus-5-6", "max", TB4_ROWS)["resolutionRatePct"] == 70.30
    assert build_tb4.EXACT_ALIAS["Opus 5.6 (max)"] == "claude-opus-5-6"


@pytest.mark.parametrize("model_id,effort", [p for p in NEW12 if p[0].startswith("claude-opus-5-6-")])
def test_tb4_opus_5_6_sibling_efforts_never_take_the_max_row(model_id, effort):
    assert em.select_tb4_row(model_id, effort, TB4_ROWS) is None


def test_tb4_sonnet_5_6_max_matches_its_max_row_only():
    assert em.tb4_model_ids("Sonnet 5.6") == ("claude-sonnet-5-6", "claude-sonnet-5-6-high", "claude-sonnet-5-6-medium", "claude-sonnet-5-6-low")
    assert em.select_tb4_row("claude-sonnet-5-6", "max", TB4_ROWS)["resolutionRatePct"] == 69.39
    assert build_tb4.EXACT_ALIAS["Sonnet 5.6 (max)"] == "claude-sonnet-5-6"


@pytest.mark.parametrize("model_id,effort", [p for p in NEW12 if p[0].startswith("claude-sonnet-5-6-")])
def test_tb4_sonnet_5_6_sibling_efforts_never_take_the_max_row(model_id, effort):
    assert em.select_tb4_row(model_id, effort, TB4_ROWS) is None


def test_tb4_muse_ember_1_1_xhigh_matches_its_xhigh_row_only():
    assert em.tb4_model_ids("Muse Ember 1.1") == ("muse-ember-1-1", "muse-ember-1-1-high", "muse-ember-1-1-xhigh")
    assert em.select_tb4_row("muse-ember-1-1-xhigh", "xhigh", TB4_ROWS)["resolutionRatePct"] == 47.27
    assert build_tb4.EXACT_ALIAS["Muse Ember 1.1 (xhigh)"] == "muse-ember-1-1-xhigh"
    # The board lists no high or max Ember 1.1 row: those configurations stay unmatched here.
    assert em.select_tb4_row("muse-ember-1-1-high", "high", TB4_ROWS) is None
    assert em.select_tb4_row("muse-ember-1-1", "max", TB4_ROWS) is None


def test_tb4_gpt_6_3_astra_low_has_no_row_and_never_takes_max_or_persistent():
    assert em.select_tb4_row("gpt-6.3-astra-low", "low", TB4_ROWS) is None
    # The family's max row belongs to the max (and only the max) configuration.
    assert em.select_tb4_row("gpt-6.3-astra", "max", TB4_ROWS)["resolutionRatePct"] == 68.18
    assert em.select_tb4_row("gpt-6.3-astra-persistent", "persistent", TB4_ROWS) is None


def test_tb4_exact_alias_dropped_departed_ids_and_no_bare_name_fallback():
    for departed in ("gemini-4-carbon", "muse-ember-xhigh", "claude-opus-5-5"):
        assert departed not in build_tb4.EXACT_ALIAS.values(), departed
    assert build_tb4.COHORT_ALIAS == {}


# --- Bug Hunt: scoreboard name matching (build_scores) + name map (bug_hunt_names) ---

@pytest.mark.parametrize(("model_id", "effort", "display", "short"), [
    ("claude-opus-5-6-low", "low", "Claude Opus 5.6 (low)", "Opus 5.6 (low)"),
    ("claude-opus-5-6-medium", "medium", "Claude Opus 5.6 (medium)", "Opus 5.6 (medium)"),
    ("claude-opus-5-6-high", "high", "Claude Opus 5.6 (high)", "Opus 5.6 (high)"),
    ("claude-opus-5-6-xhigh", "xhigh", "Claude Opus 5.6 (xhigh)", "Opus 5.6 (xhigh)"),
    ("claude-opus-5-6", "max", "Claude Opus 5.6 (max)", "Opus 5.6 (max)"),
    ("claude-sonnet-5-6-low", "low", "Claude Sonnet 5.6 (low)", "Sonnet 5.6 (low)"),
    ("claude-sonnet-5-6-medium", "medium", "Claude Sonnet 5.6 (medium)", "Sonnet 5.6 (medium)"),
    ("claude-sonnet-5-6-high", "high", "Claude Sonnet 5.6 (high)", "Sonnet 5.6 (high)"),
    ("claude-sonnet-5-6", "max", "Claude Sonnet 5.6 (max)", "Sonnet 5.6 (max)"),
    ("muse-ember-1-1-high", "high", "Muse Ember 1.1 (high)", "Muse Ember 1.1 (high)"),
    ("muse-ember-1-1-xhigh", "xhigh", "Muse Ember 1.1 (xhigh)", "Muse Ember 1.1 (xhigh)"),
    ("gpt-6.3-astra-low", "low", "GPT-6.3 Astra (low)", "GPT-6.3 Astra (low)"),
])
def test_bug_hunt_scoreboard_matches_each_new_configuration_at_its_own_effort(model_id, effort, display, short):
    # Roster names as build_scores derives them from the AA entry (display name + short-name family).
    # The family name matches the board row at every effort; exactness is efforts_match (as in
    # check_bug_hunt_selection / bug_hunt_cross_harness): only the row at this configuration's effort counts.
    names = build_scores.roster_names({"displayName": display, "aaShortName": short})
    matched = build_scores.scoreboard_matches(names, [
        {"model": row["model"]} for row in BUG_HUNT_ROWS
    ], family_names={"muse ember", "muse ember 1.1"})
    exact = [e for e, _name in matched if em.efforts_match(model_id, effort, e)]
    assert exact == [effort], model_id
    # exact_match accepts the record only at the configuration's own effort.
    assert em.bug_hunt_matches(model_id, effort, {"matched": True, "effort": effort, "fixedOf105": 1.0}) is True
    sibling = "max" if effort != "max" else "low"
    assert em.bug_hunt_matches(model_id, effort, {"matched": True, "effort": sibling, "fixedOf105": 1.0}) is False


def test_bug_hunt_names_cover_the_new_families_once():
    assert bug_hunt_names.BUG_HUNT_NAMES["Opus 5.6"] == ("Claude Opus 5.6", "claude-opus-5-6")
    assert bug_hunt_names.BUG_HUNT_NAMES["Sonnet 5.6"] == ("Claude Sonnet 5.6", "claude-sonnet-5-6")
    assert bug_hunt_names.BUG_HUNT_NAMES["Muse Ember 1.1"] == ("Muse Ember 1.1", "muse-ember-1-1")
    assert bug_hunt_names.BUG_HUNT_NAMES["GPT-6.3 Astra"] == ("GPT-6.3 Astra", "gpt-6.3-astra")
    # Each new board base name appears exactly once across the merged map.
    merged = list(bug_hunt_names.TERMINAL_BENCH_NAMES)
    for base in ("Opus 5.6", "Sonnet 5.6"):
        assert merged.count(base) == 1


# --- LiveBench (pinned legacy release; E373 stays on 20261106-class snapshot) ---

@pytest.mark.parametrize(("model_id", "effort"), NEW12)
def test_livebench_legacy_map_covers_each_new_id_with_no_verified_row(model_id, effort):
    # The pinned 2026_06_25 release predates every new configuration; the exact
    # rule is an explicit None (no verified exact row), never a guessed name.
    assert fetch_livebench.COHORT_MAP[model_id] is None


def test_livebench_legacy_map_has_no_bare_name_effort_assignment():
    # No new id is mapped to a bare LiveBench model name (which would need a
    # research record + id under O135/O66); all stay explicitly unmatched.
    assert all(fetch_livebench.COHORT_MAP[mid] is None for mid, _ in NEW12)


# --- Provider map (build_scores DEVELOPER/SHORT) keyed by display name ---

@pytest.mark.parametrize(("display", "developer", "short"), [
    ("Claude Opus 5.6 (low)", "Anthropic", "Opus 5.6 (low)"),
    ("Claude Opus 5.6 (medium)", "Anthropic", "Opus 5.6 (medium)"),
    ("Claude Opus 5.6 (high)", "Anthropic", "Opus 5.6 (high)"),
    ("Claude Opus 5.6 (xhigh)", "Anthropic", "Opus 5.6 (xhigh)"),
    ("Claude Opus 5.6 (max)", "Anthropic", "Opus 5.6 (max)"),
    ("Claude Sonnet 5.6 (low)", "Anthropic", "Sonnet 5.6 (low)"),
    ("Claude Sonnet 5.6 (medium)", "Anthropic", "Sonnet 5.6 (medium)"),
    ("Claude Sonnet 5.6 (high)", "Anthropic", "Sonnet 5.6 (high)"),
    ("Claude Sonnet 5.6 (max)", "Anthropic", "Sonnet 5.6 (max)"),
    ("Muse Ember 1.1 (high)", "Meta", "Muse Ember 1.1 (high)"),
    ("Muse Ember 1.1 (xhigh)", "Meta", "Muse Ember 1.1 (xhigh)"),
    ("Muse Ember 1.1 (max)", "Meta", "Muse Ember 1.1 (max)"),
    ("GPT-6.3 Astra (low)", "OpenAI", "GPT-6.3 Astra (low)"),
])
def test_provider_map_names_each_new_display_name(display, developer, short):
    assert build_scores.DEVELOPER[display] == developer
    assert build_scores.SHORT[display] == short


# --- LiveBench legacy map: key set equals the committed cohort exactly (verifier M1) ---

def test_livebench_cohort_map_keys_equal_the_cohort_json_id_set():
    # Read the id set from the committed cohort file (no hard-coded literals) so departed ids
    # cannot linger in COHORT_MAP and the map cannot miss a cohort id.
    cohort_path = Path(__file__).resolve().parents[1] / "research" / "2026-12-27-refresh" / "aa" / "cohort.json"
    cohort_ids = {item["id"] for item in json.loads(cohort_path.read_text())["configurations"]}
    assert len(cohort_ids) == len(json.loads(cohort_path.read_text())["configurations"])
    assert set(fetch_livebench.COHORT_MAP) == cohort_ids
    assert sorted(set(fetch_livebench.COHORT_MAP) - cohort_ids) == []
    assert sorted(cohort_ids - set(fetch_livebench.COHORT_MAP)) == []
