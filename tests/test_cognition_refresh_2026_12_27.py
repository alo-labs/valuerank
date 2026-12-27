"""WBS 3d (2026-12-27 refresh): Cognition FrontierCode 2.0 re-capture and the five O153 supplements for the
carried configurations (E370). LiveBench stays on 20261106 and is not touched here."""

import copy
import hashlib
import json
from datetime import date, datetime, timezone
from pathlib import Path
from types import SimpleNamespace

import pytest

from valuerank import value_v3 as v

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
CAPTURE_DIR = ROOT / "research/2026-12-27-refresh/third-party/cognition"
CARRIED = ["gpt-6.2-astra-xhigh", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-astra-medium", "gpt-6.2-astra-high"]
METRIC = "main new_score (percent; Cognition FrontierCode 2.0 board, exact model and effort)"


def leaf_evidence():
    return json.loads((DATA / "leaf_evidence.json").read_text())


def cognition():
    return json.loads((DATA / "cognition_frontiercode.json").read_text())


def supplements_for(model_id):
    return [entry for entry in leaf_evidence()["supplements"] if entry.get("modelId") == model_id and entry.get("leaf") == "frontierCode"]


def test_each_carried_configuration_has_a_cognition_supplement_with_the_exact_metric():
    """E370/3d: one supplement per carried stub, carrying exactly the plan's metric literal."""
    for model_id in CARRIED:
        entries = supplements_for(model_id)
        assert len(entries) == 1, f"{model_id}: {len(entries)} frontierCode supplements"
        entry = entries[0]
        assert entry["metric"] == METRIC
        assert entry["benchmarkVersion"] == "FrontierCode 2.0"
        assert entry["publisher"] == "Cognition (FrontierCode's author)"
        assert entry["sourceType"] == "independent"
        # D-units amendment (2026-12-27): FrontierCode's documented raw domain is fraction 0-1
        # (quality.LEAF_DOMAINS, E110 clip_audit), so the supplement carries the board percent / 100.
        assert entry["unit"] == "fraction"
        assert 0 <= entry["value"] <= 1
        assert entry.get("artifact") in (None, "leafEvidence")


def test_each_supplement_passes_E237_and_E239():
    """E237 (benchmark version + metric) and E239 (registered publisher) via leaf_supplements on the real file."""
    documents = {"leafEvidence": leaf_evidence(), "tb4": {"providerClaims": []}}
    chosen = v.leaf_supplements(documents)  # raises on any E237/E239 breach
    for model_id in CARRIED:
        assert (model_id, "frontierCode") in chosen


def test_supplement_values_equal_the_board_through_v2_0Map():
    """3d/D-units: value = Cognition percent score / 100 read through v2_0Map (cognition_score), never hard-coded."""
    cog = cognition()
    for model_id in CARRIED:
        (entry,) = supplements_for(model_id)
        percent = v.cognition_score(cog, model_id)
        assert percent is not None
        assert entry["value"] == pytest.approx(percent / 100)


def _stub_row(model_id):
    return {"id": model_id, "configurationId": model_id,
            "evidence": {"observations": {}, "provenance": {}}}


def test_real_supplements_feed_leaf_evidence_at_fraction_scale_without_domain_error():
    """D-units amendment: the REAL data/leaf_evidence.json supplements, through value_v3.leaf_evidence()
    (which applies E110 clip_audit to supplement values; frontierCode documented domain is fraction 0-1),
    give each carried id frontierCode at fraction scale (publishedValue = percent/100, z = percent)
    with no ValueError. No rescaling workaround: the record itself must be unit fraction, 0 <= value <= 1.
    """
    cog = cognition()
    documents = {"leafEvidence": leaf_evidence(), "tb4": {"providerClaims": []}}
    chosen = v.leaf_supplements(documents)  # E237/E239 on the real file
    for model_id in CARRIED:
        (entry,) = supplements_for(model_id)
        assert entry["unit"] == "fraction"
        assert 0 <= entry["value"] <= 1
        percent = v.cognition_score(cog, model_id)
        assert percent is not None
        assert entry["value"] == pytest.approx(percent / 100)
        evidence = v.leaf_evidence(model_id, None, {"slug": model_id}, [], None, chosen)  # must not raise
        assert evidence["observations"]["frontierCode"].z == pytest.approx(percent)
        published = evidence["provenance"]["frontierCode"]["evidence"]["publishedValue"]
        assert published == pytest.approx(percent / 100)
        audit = [item for item in evidence["clipAudit"] if item["leaf"] == "frontierCode"]
        assert len(audit) == 1 and audit[0]["unit"] == "fraction" and audit[0]["domainValid"] is True


def test_check_cognition_fills_passes_with_supplements_and_stops_when_one_is_removed():
    """O153/3d/D-units: stubs without AA's run but with Cognition rows pass only while their (real,
    fraction-scale) supplement is present; leaf_evidence() is fed the REAL supplements, no workaround."""
    cog = cognition()
    documents = {"leafEvidence": leaf_evidence(), "tb4": {"providerClaims": []}}
    chosen = v.leaf_supplements(documents)

    def rows_with(chosen_):
        rows = []
        for model_id in CARRIED:
            evidence = v.leaf_evidence(model_id, None, {"slug": model_id}, [], None, chosen_)
            rows.append({"id": model_id, "configurationId": model_id, "evidence": evidence})
        return rows

    v.check_cognition_fills(rows_with(chosen), cog)  # passes with the supplements present
    assert all("frontierCode" in row["evidence"]["observations"] for row in rows_with(chosen))
    # Red case: delete one entry in a temp copy; the build must stop.
    reduced = copy.deepcopy(documents)
    reduced["leafEvidence"]["supplements"] = [
        entry for entry in reduced["leafEvidence"]["supplements"]
        if not (entry.get("modelId") == CARRIED[0] and entry.get("leaf") == "frontierCode")
    ]
    with pytest.raises(ValueError, match="O153"):
        v.check_cognition_fills(rows_with(v.leaf_supplements(reduced)), cog)


def test_cross_source_diagnostic_still_runs_on_the_real_board():
    """E234/O153: frontiercode_cross_source runs over rows with AA runs and the re-captured board."""
    cog = cognition()
    rows = []
    for model_id in CARRIED:
        rows.append({"id": model_id, "configurationId": model_id,
                     "evidence": {"observations": {"frontierCode": SimpleNamespace(z=40.0)},
                                  "provenance": {"frontierCode": {"sourceType": "independent"}}}})
    for model_id, z in (("claude-fable-5-2", 48.0), ("gpt-6.2-sol", 44.0), ("gemini-4-neon", 45.0)):
        rows.append({"id": model_id, "configurationId": model_id,
                     "evidence": {"observations": {"frontierCode": SimpleNamespace(z=z)}, "provenance": {}}})
    result = v.frontiercode_cross_source(rows, cog)
    assert result["panel"] == ["claude-fable-5-2", "gemini-4-neon", "gpt-6.2-sol"]
    assert result["tau"] == pytest.approx(1.0)


def test_cognition_capture_clock_fresh_and_stale_capture_stops_the_build():
    """O59/3d: cognitionCapture.capturedOn within 30 days passes; more than 30 days before the cutoff stops."""
    capture = leaf_evidence()["cognitionCapture"]
    captured_on = date.fromisoformat(capture["capturedOn"])
    # The re-capture is dated on the fetch day and therefore fresh at the 2026-12-27 cutoff day.
    assert captured_on.isoformat() == "2026-12-27"
    clocks = v.source_clocks({"leafEvidence": leaf_evidence()})
    (clock,) = [item for item in clocks if item["source"] == "Cognition: FrontierCode leaderboard"]
    cutoff = datetime(2026, 12, 27, 12, 0, tzinfo=timezone.utc)
    v.check_source_clocks([clock], cutoff.date(), cutoff)
    stale = dict(clock, capturedAt=(cutoff.date().fromordinal(cutoff.date().toordinal() - 31)).isoformat())
    with pytest.raises(ValueError, match="O59"):
        v.check_source_clocks([stale], cutoff.date(), cutoff)


def test_capture_artifact_is_fresh_dated_with_sha256_and_last_modified():
    """3d: the dated artifact matches cognitionCapture.sha256; lastModified is the fetch's Last-Modified header."""
    capture = leaf_evidence()["cognitionCapture"]
    artifact = ROOT / capture["artifact"]
    assert artifact.is_relative_to(CAPTURE_DIR)
    assert "-2026-12-27" in artifact.name
    assert hashlib.sha256(artifact.read_bytes()).hexdigest() == capture["sha256"]
    board = json.loads((DATA / "cognition_frontiercode.json").read_text())["v2_0"]
    assert board == json.loads(artifact.read_text())
    assert capture["lastModified"] == "2026-12-25T00:36:46Z"


def test_cohort_mapping_is_complete_for_the_current_cohort():
    """3d: the dated capture JSON reviews every current cohort configuration exactly once, exact/no row only."""
    cohort = json.loads((ROOT / "research/2026-12-27-refresh/aa/cohort.json").read_text())["configurations"]
    capture_files = sorted(CAPTURE_DIR.glob("frontiercode-2.0-2026-12-27.json"))
    assert len(capture_files) == 1
    capture = json.loads(capture_files[0].read_text())
    configurations = capture["cohortMapping"]["configurations"]
    assert [item["configurationId"] for item in configurations] == [item["id"] for item in cohort]
    assert all(item["status"] in ("exact", "no row") for item in configurations)
    cog = cognition()
    for item in configurations:
        if item["status"] == "exact":
            mapped = (cog.get("v2_0Map") or {}).get(item["configurationId"])
            assert mapped is not None and mapped["model"] == item["cognitionModel"] and mapped["effort"] == item["cognitionEffort"]
            assert v.cognition_score(cog, item["configurationId"]) == pytest.approx(100.0 * item["cognitionNewScoreRaw"])
            assert item["cognitionScorePct"] == round(100.0 * item["cognitionNewScoreRaw"], 1)
        else:
            assert item["configurationId"] not in (cog.get("v2_0Map") or {})
