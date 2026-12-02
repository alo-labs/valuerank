"""O53-O55: the two rankings' leaf sets, their evidence file, per-ranking files and the added leaves' noise."""

from __future__ import annotations

import pytest

from valuerank import quality as q
from valuerank import value_v3 as v

DOCUMENT = {
    "sources": {
        "vibeCode": {"benchmark": "Vibe Code Bench v1.1", "publisher": "Vals AI", "updated": "2026-10-20", "url": "https://www.vals.ai/benchmarks/vibe-code",
                     "harness": "OpenHands", "unit": "percent"},
        "aiCodingDaily": {"benchmark": "AI Coding Daily", "publisher": "AI Coding Daily", "updated": "2026-10-21", "url": "https://aicodingdaily.com/leaderboard",
                          "harness": "varies", "unit": "points of 80"},
    },
    "records": [
        {"modelId": "a", "leaf": "vibeCode", "value": 90.0, "stderr": 1.5, "sourceLabel": "vendor/a", "effort": "max"},
        {"modelId": "a", "leaf": "aiCodingDaily", "value": 60.0, "sourceLabel": "A (High)", "effort": "high", "match": "owner (O54)"},
    ],
}


def evidence(track: str) -> dict:
    page = {"slug": "a-max", "terminalBench41": None}
    with q.active_track(track):
        return v.leaf_evidence("a", "max", page, [], None, {}, v.track_records({"sweTracks": DOCUMENT}))


def test_track_records_attach_their_source_and_score_only_in_their_ranking():
    max_effort, aicd = evidence("max"), evidence("aicd")
    assert set(max_effort["observations"]) == {"vibeCode"} and set(aicd["observations"]) == {"aiCodingDaily"}
    vibe = max_effort["provenance"]["vibeCode"]
    assert max_effort["observations"]["vibeCode"].z == 90.0 and vibe["stderr"] == 1.5 and vibe["source"] == "Vals AI: Vibe Code Bench v1.1"
    assert vibe["evidence"] == {"artifact": "data/swe_tracks.json", "locator": "records[modelId=a, leaf=vibeCode].value", "publishedValue": 90.0}
    assert aicd["observations"]["aiCodingDaily"].z == pytest.approx(75.0) and aicd["provenance"]["aiCodingDaily"]["match"] == "owner (O54)"
    assert v.track_records({}) == {}


def test_a_published_standard_error_is_the_leaf_noise():
    assert v.sampling_sd("vibeCode", q.Observation(90.0), {"stderr": 1.5}) == 1.5
    # E264, O67: LiveBench 2.0 Overall is the release's weighted mean of seven categories (unit weights here), each a binomial share of its published task count.
    categories = {name: 50.0 for name in v.LIVEBENCH_CATEGORY_TASKS}
    variance = sum(((0.5 * n + 0.5) / (n + 1)) * (1 - (0.5 * n + 0.5) / (n + 1)) / n for n in v.LIVEBENCH_CATEGORY_TASKS.values())
    assert v.sampling_sd("livebench2Overall", q.Observation(50.0), {"categories": categories}) == pytest.approx(100 * variance ** 0.5 / 7)


def test_each_ranking_keeps_its_own_files_and_summary():
    assert v.track_file("v3_frozen.json", "max") == "v3_frozen.json"
    assert v.track_file("v3_scenarios.json", "aicd") == "v3_scenarios_aicd.json"
    summary = v.track_summary("aicd")
    assert summary["key"] == "aicd" and summary["default"] is False and summary["label"] == "AI Coding Daily ranking"
    assert sum(leaf["weight"] for leaf in summary["leaves"]) == pytest.approx(100.0)
    assert v.track_summary("max")["default"] is True
    with q.active_track("aicd"):
        assert {leaf.key for leaf in v.aa_leaves()} | {leaf.key for leaf in v.independent_leaves()} == set(q.LEAF_BY_KEY)
        assert "aiCodingDaily" in {leaf.key for leaf in v.independent_leaves()}
        assert v.source_leaves()["Artificial Analysis"][:2] == ("frontierCode", "terminalBench")


def test_a_publisher_of_one_leaf_is_its_own_source_branch():
    """E258: since O221 dropped Code Migration, Vals AI publishes one leaf in the max-effort ranking, so like Bug Hunt and
    LiveBench 2.0 Overall (O61) it is a single-leaf source whose leave-one-out branch carries both labels; Artificial
    Analysis keeps its multi-leaf source branch."""

    branches = {branch["id"]: branch for branch in v.deletion_branches()}
    assert "leave-source-out:Vals AI" not in branches and "leave-source-out:LiveBench" not in branches
    assert branches["leave-source-out:Artificial Analysis"]["labels"] == ["leave-one-source-out"]
    assert branches["leave-out:livebench2Overall"]["labels"] == ["leave-one-benchmark-out", "leave-one-source-out"]
    assert branches["leave-out:vibeCode"]["labels"] == ["leave-one-benchmark-out", "leave-one-source-out"]
    assert branches["leave-out:bugHunt"]["labels"] == ["leave-one-benchmark-out", "leave-one-source-out"]
    with q.active_track("aicd"):
        assert set(v.source_leaves()) == {"Artificial Analysis"}


def test_ai_coding_daily_noise_has_a_narrow_reading():
    """E263: n = 7 (the wide reading) scores the noise; n = 80 is a named sensitivity, smaller by about sqrt(80/7)."""

    wide = v.sampling_sd("aiCodingDaily", q.Observation(50.0), {})
    narrow = v.sampling_sd("aiCodingDaily", q.Observation(50.0), {}, tasks_of={**v.SAMPLING_TASKS, "aiCodingDaily": v.AICD_NARROW_TASKS})
    assert wide == pytest.approx(100 * (4 / 8 * (1 - 4 / 8) / 7) ** 0.5) and narrow == pytest.approx(100 * (40.5 / 81 * (1 - 40.5 / 81) / 80) ** 0.5)


def test_livebench_noise_uses_the_release_weights():
    """O67: the weighted Overall's noise weights each category draw by the release's weight."""

    categories = {name: 50.0 for name in v.LIVEBENCH_CATEGORY_TASKS}
    weights = {name: 1.0 for name in v.LIVEBENCH_CATEGORY_TASKS} | {"long_agentic": 2.0, "coding": 1.5, "design": 1.5}
    unit = v.sampling_sd("livebench2Overall", q.Observation(50.0), {"categories": categories})
    weighted = v.sampling_sd("livebench2Overall", q.Observation(50.0), {"categories": categories, "weights": weights})
    assert weighted != unit and weighted > 0
