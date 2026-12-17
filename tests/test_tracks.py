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
        {"modelId": "a", "leaf": "aiCodingDaily", "value": 40.0, "sourceLabel": "A (High)", "effort": "high", "match": "owner (O54)"},
    ],
}


def evidence(track: str) -> dict:
    page = {"slug": "a-max", "terminalBench41": None}
    with q.active_track(track):
        return v.leaf_evidence("a", "max", page, [], None, {}, v.track_records({"sweTracks": DOCUMENT}))


def test_track_records_attach_their_source_and_score_only_in_their_ranking():
    max_effort, aicd = evidence("max"), evidence("aicd")
    # O225: Vibe Code Bench is no leaf of any ranking, so its record scores nowhere.
    assert set(max_effort["observations"]) == set() and set(aicd["observations"]) == {"aiCodingDaily"}
    assert aicd["observations"]["aiCodingDaily"].z == pytest.approx(50.0) and aicd["provenance"]["aiCodingDaily"]["match"] == "owner (O54)"
    assert v.track_records({}) == {}


def test_a_published_standard_error_is_the_leaf_noise():
    # E256: a leaf whose source publishes a standard error takes it as its SD (Vibe Code Bench until O225; none today).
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
    assert v.track_summary("max")["default"] is False and v.track_summary("common")["default"] is True  # O226
    with q.active_track("aicd"):
        assert {leaf.key for leaf in v.aa_leaves()} | {leaf.key for leaf in v.independent_leaves()} == set(q.LEAF_BY_KEY)
        assert "aiCodingDaily" in {leaf.key for leaf in v.independent_leaves()}
        assert v.source_leaves()["Artificial Analysis"][:2] == ("frontierCode", "terminalBench")


def test_a_publisher_of_one_leaf_is_its_own_source_branch():
    """E258: Bug Hunt and LiveBench 2.0 Overall (O61) are single-leaf sources whose leave-one-out branch carries both labels
    (Vals AI was one from O221 until O225 dropped its last leaf); Artificial Analysis keeps its multi-leaf source branch."""

    with q.active_track("max"):  # the Frontier Leaders ranking; O226 made the common-leaf ranking the default
        branches = {branch["id"]: branch for branch in v.deletion_branches()}
    assert "leave-source-out:Vals AI" not in branches and "leave-source-out:LiveBench" not in branches
    assert branches["leave-source-out:Artificial Analysis"]["labels"] == ["leave-one-source-out"]
    assert branches["leave-out:livebench2Overall"]["labels"] == ["leave-one-benchmark-out", "leave-one-source-out"]
    assert "leave-out:vibeCode" not in branches
    assert branches["leave-out:bugHunt"]["labels"] == ["leave-one-benchmark-out", "leave-one-source-out"]
    with q.active_track("aicd"):
        assert set(v.source_leaves()) == {"Artificial Analysis"}


def test_ai_coding_daily_noise_has_a_narrow_reading():
    """E263, O228; O2XX-AICD: n = 8 (the wide reading) scores the noise; n = 80 (one trial per point) is a named sensitivity."""

    wide = v.sampling_sd("aiCodingDaily", q.Observation(50.0), {})
    narrow = v.sampling_sd("aiCodingDaily", q.Observation(50.0), {}, tasks_of={**v.SAMPLING_TASKS, "aiCodingDaily": v.AICD_NARROW_TASKS})
    assert wide == pytest.approx(100 * (4.5 / 9 * (1 - 4.5 / 9) / 8) ** 0.5) and narrow == pytest.approx(100 * (40.5 / 81 * (1 - 40.5 / 81) / 80) ** 0.5)


def test_livebench_noise_uses_the_release_weights():
    """O67: the weighted Overall's noise weights each category draw by the release's weight."""

    categories = {name: 50.0 for name in v.LIVEBENCH_CATEGORY_TASKS}
    weights = {name: 1.0 for name in v.LIVEBENCH_CATEGORY_TASKS} | {"long_agentic": 2.0, "coding": 1.5, "design": 1.5}
    unit = v.sampling_sd("livebench2Overall", q.Observation(50.0), {"categories": categories})
    weighted = v.sampling_sd("livebench2Overall", q.Observation(50.0), {"categories": categories, "weights": weights})
    assert weighted != unit and weighted > 0


def test_a_note_sourced_livebench_overall_reads_the_overall_as_every_category():
    """E361 (O227): a LiveBench value from the board's notes has no category scores; its SD reads the Overall as every
    category's score under the release's weights, and its evidence says it is a site note and links the note."""

    note = v.sampling_sd("livebench2Overall", q.Observation(84.2), {"recordType": "siteNote"})
    categories = {name: 84.2 for name in v.LIVEBENCH_CATEGORY_TASKS}
    assert note == pytest.approx(v.sampling_sd("livebench2Overall", q.Observation(84.2), {"categories": categories, "weights": q.LIVEBENCH_CATEGORY_WEIGHTS}))
    with pytest.raises(ValueError, match="E361 admits only a site note"):
        v.sampling_sd("livebench2Overall", q.Observation(84.2), {})
    sources = {**DOCUMENT["sources"], "livebench2Overall": {"benchmark": "LiveBench 2.0 Overall", "publisher": "LiveBench", "updated": "2026-11-06",
                                                            "url": "https://livebench.ai/data/20261106/table.csv", "harness": "own", "unit": "percent"}}
    record = {"modelId": "claude-fable-5-2", "leaf": "livebench2Overall", "value": 84.2, "sourceLabel": "notes.json", "effort": "max",
              "provenance": "siteNote", "url": "https://livebench.ai/data/20261106/notes.json"}
    page = {"slug": "claude-fable-5-2", "terminalBench41": None}
    with q.active_track("max"):
        found = v.leaf_evidence("claude-fable-5-2", "max", page, [], None, {}, v.track_records({"sweTracks": {"sources": sources, "records": [record]}}))
    assert found["provenance"]["livebench2Overall"]["recordType"] == "siteNote"
    assert found["provenance"]["livebench2Overall"]["url"].endswith("notes.json")
    assert "recordType" not in evidence("aicd")["provenance"]["aiCodingDaily"]


@pytest.mark.parametrize("change, message", [
    ({"provenance": "rumour"}, "unknown record provenance"),
    ({"modelId": "other"}, "needs its own owner decision"),
    ({"value": 85.0}, "needs its own owner decision"),
    ({"categories": {"Coding": 80.0}}, "a site note has none"),
    ({"provenance": None}, "a LiveBench board row needs category scores"),
])
def test_only_an_admitted_category_free_site_note_passes(change, message):
    """E361 guard: a site note must be owner-admitted (O227) and category-free, and a LiveBench board row must have categories."""

    record = {"modelId": "claude-fable-5-2", "leaf": "livebench2Overall", "value": 84.2, "effort": "max", "provenance": "siteNote", **change}
    with pytest.raises(ValueError, match=message):
        v.track_records({"sweTracks": {"sources": {"livebench2Overall": {}}, "records": [record]}})
