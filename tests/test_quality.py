"""Tests for the v3 quality leaf table, transforms, coverage, bounds and provisional rule."""

from __future__ import annotations

import math

import pytest

from valuerank import quality as q


def full_observations(z: float = 50.0) -> dict:
    return {leaf.key: q.Observation(z) for leaf in q.LEAVES}


def test_default_track_leaf_key_set_is_pinned_literally():
    # CF1: pin the exact key set so a leaf add/remove/rename in the default ranking fails loudly,
    # rather than silently flowing into derived counts elsewhere.
    assert {leaf.key for leaf in q.TRACKS[q.DEFAULT_TRACK]} == {
        "frontierCode", "terminalBench", "bugHunt", "vulcanBench", "gdpPdf",
        "automationBench", "omniscience", "hle", "tbScience", "frontierPhysics",
    }


def test_leaf_weights_sum_to_the_group_shares_and_to_100():
    assert sum(leaf.weight for leaf in q.LEAVES) == pytest.approx(100.0)
    for group, share in q.GROUPS.items():
        assert sum(leaf.weight for leaf in q.LEAVES if leaf.group == group) == pytest.approx(share)
    assert set(q.GROUP_LABELS) == set(q.GROUPS)
    assert q.LEAF_BY_KEY["omniscience"].weight == 10.0  # O26: instruction following retired
    assert "livebenchIF" not in q.LEAF_BY_KEY


def test_source_shares_split_aa_run_and_independent_weight():
    # O226: the default ranking is the ValueRank (common-leaf) ranking; O230: Bug Hunt (12.5%) and VulcanBench (10%) are independent there.
    assert q.source_shares() == {"aa": pytest.approx(0.775), "independent": pytest.approx(0.225)}
    with q.active_track("max"):
        shares = q.source_shares()
    # O37: Terminal-Bench is AA's own run; in the Frontier Leaders ranking Bug Hunt, LiveBench 2.0 Overall and VulcanBench are
    # independent (O55, O61, O230): 400/49 + 750/49 + 10 = 1640/49 points of quality.
    assert shares["aa"] == pytest.approx(1 - 1640 / 4900)
    assert shares["independent"] == pytest.approx(1640 / 4900)
    with q.active_track("aicd"):
        # Bug Hunt 10, AI Coding Daily 25/3, VulcanBench 10 and Argo-Bench 5 (O231) are independent.
        assert q.source_shares() == {"aa": pytest.approx(2 / 3), "independent": pytest.approx(1 / 3)}


def test_new_leaves_take_their_owner_weights():
    """O230: VulcanBench takes 10 of software engineering's 60 points in every ranking; O231: Argo-Bench takes 5 of general
    professional work's 20 in the AI Coding Daily ranking only, GDP.pdf and AutomationBench-AA sharing the rest in proportion."""

    for track, leaves in q.TRACKS.items():
        weights = {leaf.key: leaf.weight for leaf in leaves}
        assert weights["vulcanBench"] == 10.0, track
        assert ("argoBench" in weights) == (track == "aicd"), track
    with q.active_track("aicd"):
        assert {key: q.LEAF_BY_KEY[key].weight for key in ("gdpPdf", "automationBench", "argoBench")} == {"gdpPdf": 5.0, "automationBench": 10.0, "argoBench": 5.0}
        assert q.LEAF_BY_KEY["aiCodingDaily"].weight == pytest.approx(25 / 3)
    assert q.LEAF_BY_KEY["frontierCode"].weight == pytest.approx(125 / 6) and q.LEAF_BY_KEY["bugHunt"].weight == 12.5


def test_each_ranking_weighs_100_percent_with_software_engineering_at_60():
    """O53-O55: both rankings keep the group shares; the active ranking is restored after the block."""

    for track, leaves in q.TRACKS.items():
        assert sum(leaf.weight for leaf in leaves) == pytest.approx(100.0), track
        assert sum(leaf.weight for leaf in leaves if leaf.group == "swe") == pytest.approx(60.0), track
    with q.active_track("aicd") as leaves:
        assert q.TRACK == "aicd" and q.LEAVES is leaves and "aiCodingDaily" in q.LEAF_BY_KEY
    assert q.TRACK == q.DEFAULT_TRACK == "common" and "aiCodingDaily" not in q.LEAF_BY_KEY  # O226
    assert set(q.ALL_LEAVES) == {leaf.key for leaves in q.TRACKS.values() for leaf in leaves}


def test_ai_coding_daily_points_are_scored_out_of_80():
    # O236 (2026-12-17): the board's new weights; Laravel 10 + React-TS 10 + Python 20 + Improve-Speed 20 + Edge 20 = 80.
    assert q.aicd_z(40.0).z == pytest.approx(50.0) and q.aicd_z(80.0).z == 100.0 and q.aicd_z(95.0).z == 100.0
    assert q.unclipped_z("aiCodingDaily", 99.0) == pytest.approx(123.75)
    # A leaf outside the active ranking keeps its own nominal weight in the clipping audit.
    assert q.clip_audit("aiCodingDaily", 30.0)["weight"] == pytest.approx(25 / 3)  # O230


def test_observation_bounds_are_clipped_to_the_domain():
    assert (q.Observation(99.9, 0.5).low, q.Observation(99.9, 0.5).high) == (pytest.approx(99.4), 100.0)
    assert (q.Observation(0.2, 0.5).low, q.Observation(0.2, 0.5).high) == (0.0, pytest.approx(0.7))


def test_percent_and_fraction_transforms_clip_and_scale_precision():
    assert q.percent_z(78.8, 0.05) == q.Observation(78.8, 0.05)
    assert q.percent_z(120.0).z == 100.0 and q.percent_z(-5.0).z == 0.0
    observation = q.fraction_z(0.796666666666667, 0.0005)
    assert observation.z == pytest.approx(79.6666666666667)
    assert observation.half_width == pytest.approx(0.05)


def test_bug_hunt_release_vector():
    """O170: planted plus unplanted bugs fixed as a percentage of the live board's planted and unplanted maxima."""

    saved = dict(q.BUG_HUNT_SCALE)
    try:
        board = [{"model": "a", "harness": "x", "fixedOf105": 57.0, "extras": 20.0}, {"model": "b", "harness": "y", "fixedOf105": 44.3, "extras": 65.3}, {"fixedOf105": 10.0}]
        assert q.bug_hunt_scale(board) == {"maxPlanted": 57.0, "maxUnplanted": 65.3, "scale": pytest.approx(122.3),
                                           "maxPlantedRuns": ["a / x"], "maxUnplantedRuns": ["b / y"]}
        best = q.bug_hunt_z(44.3 + 65.3, 0.05)
        assert best.z == pytest.approx(100 * 109.6 / 122.3) and best.half_width == pytest.approx(5 / 122.3) and best.upper == 100.0
        assert q.bug_hunt_z(-1.0).z == 0.0 and q.bug_hunt_z(130.0).z == 100.0
        assert q.clip_audit("bugHunt", 61.15)["unclippedZ"] == pytest.approx(50.0)
    finally:
        q.BUG_HUNT_SCALE.update(saved)


def test_observation_upper_defaults_to_the_0_100_scale():
    """O163: an observation's ceiling is its own; the default stays 100."""

    assert q.Observation(99.9, 0.5).upper == 100.0 and q.Observation(99.9, 0.5).high == 100.0
    assert q.Observation(99.9, 0.5, math.inf).high == pytest.approx(100.4)
    assert q.Observation(60.0, 5.0, 62.0).high == 62.0


def test_omniscience_index_is_monotone_in_outcomes():
    """O28: z = (I + 100) / 2 with I = 100 (correct - incorrect) / all questions."""

    assert q.omniscience_index_z(50.0).z == 75.0 and q.omniscience_index_z(-100.0).z == 0.0
    assert q.omniscience_from_counts(60, 0, 10, 30) == (pytest.approx(50.0), pytest.approx(75.0))
    # Kimi K3's fixture: turning an abstention into a correct answer raises the score (the retired (2A + N)/3 fell 82 -> 66).
    assert q.omniscience_from_counts(99, 0, 1, 0)[1] > q.omniscience_from_counts(98, 0, 1, 1)[1]
    assert q.omniscience_from_counts(60, 0, 9, 31)[1] > q.omniscience_from_counts(60, 0, 10, 30)[1]
    assert q.omniscience_from_counts(0, 0, 0, 10) == (0.0, 50.0)  # all abstention
    # Reconciliation with AA's accuracy and conditional hallucination rate (GPT-6 Astra xhigh, 2026-10-17 snapshot).
    assert q.omniscience_index_from_rates(0.6185, 0.4831804281345566) == pytest.approx(43.416666666666664)
    # Reviewer 99: perfect accuracy leaves h undefined; the index is 100 whatever (or whether) h is published.
    assert q.omniscience_index_from_rates(1.0, None) == q.omniscience_index_from_rates(1.0, 0.0) == 100.0


def test_summarize_full_coverage_row():
    with q.active_track("max"):
        summary = q.summarize(full_observations(50.0))
    assert summary.coverage == pytest.approx(1.0)
    assert summary.displayed == pytest.approx(50.0)
    assert (summary.lower, summary.upper) == (pytest.approx(50.0), pytest.approx(50.0))
    assert summary.provisional is False and summary.provisional_reasons == ()
    assert summary.swe_leaves == 5 and summary.swe_weight == pytest.approx(0.6)  # O221, O225: Code Migration and Vibe Code Bench left; O230: VulcanBench joined


def test_summarize_renormalises_over_observed_leaves_and_bounds_missing_ones():
    with q.active_track("max"):  # the Frontier Leaders (max-effort) ranking's weights; O226 made common the default
        observations = full_observations(80.0)
        observations["bugHunt"] = q.Observation(20.0, 1.0)
        del observations["hle"]
        summary = q.summarize(observations)
        expected_coverage = 1 - (10 / 3) / 100  # O220: HLE-Diamond carries 10/3
        assert summary.coverage == pytest.approx(expected_coverage)
        weighted = sum(leaf.weight * observations[leaf.key].z for leaf in q.LEAVES if leaf.key in observations)
        assert summary.displayed == pytest.approx(weighted / (100 * expected_coverage))
        assert summary.lower == pytest.approx((weighted - 400 / 49 * 1.0) / 100)  # O230: Bug Hunt carries 400/49
        assert summary.upper == pytest.approx((weighted + 400 / 49 * 1.0 + (10 / 3) * 100) / 100)
        assert summary.provisional is False
        # O170: a missing Bug Hunt leaf is bounded by 100 like every other leaf (E302's 210 retired).
        del observations["bugHunt"]
        without = q.summarize(observations)
        observed = sum(leaf.weight * observations[leaf.key].high for leaf in q.LEAVES if leaf.key in observations)
        weight = next(leaf.weight for leaf in q.LEAVES if leaf.key == "bugHunt")
        assert without.upper == pytest.approx((observed + weight * 100 + (10 / 3) * 100) / 100) and q.MISSING_UPPER == {}


def test_provisional_rule_reports_every_failed_condition():
    observations = {"bugHunt": q.Observation(40.0), "gdpPdf": q.Observation(60.0)}
    with q.active_track("aicd"):
        summary = q.summarize(observations)
    assert summary.provisional is True
    assert summary.provisional_reasons == (
        "coverage 15% below 70%",
        "1 SWE leaves observed (need 2)",
        "observed SWE weight 10% below 40%",
    )  # O230: FrontierCode weighs 17.5 in this ranking, below the 20-point required-leaf line, so its absence is not a reason here


def test_provisional_when_only_frontiercode_is_missing():
    observations = full_observations()  # the ValueRank ranking (O226)
    del observations["frontierCode"]
    summary = q.summarize(observations)
    assert summary.coverage == pytest.approx(1 - 125 / 600)
    # Coverage clears 70%, but the other SWE leaves carry only 39⅙% of quality, and FrontierCode weighs 20⅚% (O230).
    assert summary.provisional_reasons == ("observed SWE weight 39% below 40%", "FrontierCode 2.0 missing")


def test_a_missing_frontiercode_is_not_required_in_the_ai_coding_daily_ranking():
    """O230: FrontierCode weighs 17.5 there, below the 20-point required-leaf line, so its absence alone is no provisional reason."""

    with q.active_track("aicd"):
        assert q.LEAF_BY_KEY["frontierCode"].weight < q.REQUIRED_LEAF_WEIGHT
        observations = full_observations()
        del observations["frontierCode"]
        summary = q.summarize(observations)
    assert summary.coverage == pytest.approx(0.825) and summary.provisional is False and summary.provisional_reasons == ()


def test_summarize_with_no_observations_has_no_displayed_quality():
    summary = q.summarize({})
    assert summary.displayed is None and summary.coverage == 0.0
    assert summary.lower == 0.0 and summary.upper == pytest.approx(100.0)


def test_summarize_rejects_unknown_leaves():
    with pytest.raises(ValueError, match="unknown quality leaves: livebenchIF"):
        q.summarize({"livebenchIF": q.Observation(1.0)})


def test_composite_requires_every_leaf():
    values = {leaf.key: 40.0 for leaf in q.LEAVES}
    assert q.composite(values) == pytest.approx(40.0)
    del values["frontierPhysics"]
    with pytest.raises(ValueError, match="missing: frontierPhysics"):
        q.composite(values)


def test_clip_audit_discloses_saturation_and_rejects_domain_violations():
    """E110: valid saturation is disclosed; values outside the documented domain are rejected."""

    inside = q.clip_audit("terminalBench", 72.0)
    assert inside["domainValid"] and inside["anchorPosition"] == "inside" and inside["action"] == "none" and inside["clippingAmount"] == 0.0
    # O170: the count is rescaled by the board's maxima (the fixture board's sum to 100).
    assert q.clip_audit("bugHunt", 50.0)["unclippedZ"] == pytest.approx(50.0)
    many = q.clip_audit("bugHunt", 117.0)
    assert many["domainValid"] and many["anchorPosition"] == "above" and many["action"] == "disclose saturation"
    assert q.clip_audit("bugHunt", -1.0)["domainValid"] is False
    assert q.LEAF_DOMAINS["bugHunt"][1:] == (0.0, math.inf)
    assert q.clip_audit("hle", 0.5)["unclippedZ"] == 50.0
    omni = q.clip_audit("omniscience", 43.4)
    assert omni["raw"] == 43.4 and omni["unclippedZ"] == pytest.approx(71.7)
    for key, raw in (("terminalBench", 101.0), ("tbScience", -0.1), ("omniscience", 120.0), ("automationBench", float("nan")), ("frontierPhysics", True), ("hle", None)):
        bad = q.clip_audit(key, raw)
        assert bad["domainValid"] is False and bad["action"].startswith("reject") and bad["unclippedZ"] is None


def test_frontierphysics_succeeds_critpt_at_the_same_weight():
    """WBS 1.3 (E367): the knowledge slot's third leaf is frontierPhysics (FrontierPhysics, AA-run,
    10/3% in every ranking), read from AA's `frontierphysics` field; `critpt` is no longer a leaf."""
    for track in ("common", "max", "aicd"):
        with q.active_track(track):
            leaf = q.LEAF_BY_KEY["frontierPhysics"]
            assert leaf.label == "FrontierPhysics" and leaf.source == "aa" and leaf.group == "knowledge"
            assert leaf.weight == pytest.approx(10.0 / 3.0)
            assert "critpt" not in q.LEAF_BY_KEY
    assert q.ALL_LEAVES["frontierPhysics"].label == "FrontierPhysics"
    assert q.LEAF_DOMAINS["frontierPhysics"] == ("fraction", 0.0, 1.0)
    assert "critpt" not in q.LEAF_DOMAINS
