"""WBS 3a (third-party builder): behavioural red-first tests for the copied 2026-12-27 e4b builder.

Pattern: research/2026-12-17-ember-1-1-admission/e4b/build_third_party.py, adapted per PLAN.md
WBS 3 item 3a. Import by path (repo pattern: tests/test_swe_tracks_selection.py).
"""

from __future__ import annotations

import importlib.util
import hashlib
import json
import shutil
from datetime import datetime
from pathlib import Path

import pytest

from valuerank.paths import ROOT

BUILDER = ROOT / "research/2026-12-27-refresh/third-party/e4b/build_third_party.py"
TP = ROOT / "research/2026-12-27-refresh/third-party"
BUG_COMMIT = "f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb"
DEC17_COMMIT = "436b2f3ffeae4fbb6c38ceb06af9435549b703aa"
BUG_HUNT_V3_13_0 = TP / "bughunt/bug_hunt-v3.13.0.json"  # byte copy of `git show c69cd76e:data/bug_hunt.json` (tag v3.13.0)
BUG_HUNT_V3_13_0_SHA256 = "658dd57ed0ffcfb10c6250033cb38885a35aba708b947d8c00c116ba2a8dfdc6"
BANNED = ("as re-read 2026-12-17", "the Bug Finding column", "ClNXxhj3", "2026-12-06", "December 15th",
          "2026-12-16", "2026-12-14T19:58:23Z", "five models")


def load(path: Path):
    return json.loads(path.read_text())


@pytest.fixture(scope="module")
def builder():
    spec = importlib.util.spec_from_file_location("build_third_party_20261227", BUILDER)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def parse_long_date(text: str) -> str:
    for fmt in ("%B %d, %Y", "%B %dth, %Y", "%B %dnd, %Y", "%B %drd, %Y", "%B %dst, %Y"):
        try:
            return datetime.strptime(text.strip(), fmt).date().isoformat()
        except ValueError:
            continue
    raise ValueError(text)


def test_copied_builder_names_no_dec17_path_instant_or_commit():
    """3a: a test asserts the copied builder names no 2026-12-17 path, no 2026-12-17 read instant and not
    the Dec-17 commit; BUG_COMMIT is the full f74fd0b SHA and *_READ_AT come from this capture."""
    text = BUILDER.read_text()
    for banned in ("2026-12-17-ember-1-1-admission", DEC17_COMMIT, "2026-12-17T04:"):
        assert banned not in text, banned
    assert BUG_COMMIT in text
    assert BUG_COMMIT in (TP / "bughunt/ls-remote.txt").read_text()


def test_sources_updated_derived_from_capture_and_banned_strings_absent(builder):
    """3a red test: each built sources[key].updated equals its expected value derived from the capture file
    (AICD from aicd/capture.json boardUpdated "December 26th, 2026" -> 2026-12-26; Argo the date of
    argo/rows.json's update instant -> 2026-12-22; Vulcan from vulcan/capture.json boardUpdated -> 2026-12-15;
    LiveBench the release label 20261106 -> 2026-11-06), and no metric/updatedBasis of those sources contains
    a banned stale literal."""
    tracks, _dropped = builder.swe_tracks_document()
    sources = tracks["sources"]
    aicd_expected = parse_long_date(load(TP / "aicd/capture.json")["boardUpdated"])
    assert aicd_expected == "2026-12-26"
    assert sources["aiCodingDaily"]["updated"] == aicd_expected
    argo_basis = load(TP / "argo/rows.json")["updatedBasis"]
    assert "2026-12-22T12:02:23" in argo_basis
    assert sources["argoBench"]["updated"] == "2026-12-22"
    # WBS 3a round-1 fix 3: the built Argo updatedBasis always names the data chunk (PLAN 3a).
    assert "B622PqOf.js" in sources["argoBench"]["updatedBasis"]
    assert sources["vulcanBench"]["updated"] == load(TP / "vulcan/capture.json")["boardUpdated"] == "2026-12-15"
    # WBS 3a round-1 fix 2: the builder reads the Vulcan updated date from vulcan/capture.json
    # boardUpdated (PLAN 3a: each sources[key].updated is set from the matching capture file),
    # it does not hard-code the literal (the value assertion above would pass either way).
    builder_text = BUILDER.read_text()
    assert '"vulcan" / "capture.json"' in builder_text
    assert '"updated": "2026-12-15"' not in builder_text
    assert sources["livebench2Overall"]["updated"] == "2026-11-06"
    for key in ("aiCodingDaily", "argoBench", "vulcanBench", "livebench2Overall"):
        for field in ("metric", "updatedBasis"):
            value = sources[key].get(field) or ""
            for banned in BANNED:
                assert banned not in value, (key, field, banned)


def test_e376_aicd_metric_wording_in_both_branches(builder):
    """3a/E376: the AICD metric text says, whichever branch is taken, that the board's sixth project column
    ('Bug Fixing Test' at this capture, 'Bug Finding Test' on 2026-12-17) and the consistency penalty are
    excluded (O236). WBS 1.5 archived no project-identity evidence, so the O215 overlap reason is NOT kept."""
    tracks, _ = builder.swe_tracks_document()
    metric = tracks["sources"]["aiCodingDaily"]["metric"]
    assert "sixth project column" in metric
    assert "'Bug Fixing Test' at this capture" in metric
    assert "'Bug Finding Test' on 2026-12-17" in metric
    assert "consistency penalty are excluded (O236)" in metric
    assert "O215" not in metric


def test_fresh_bug_hunt_notes_use_readat_and_commit_carried_notes_unchanged(builder, tmp_path, monkeypatch):
    """3a: fresh Bug Hunt records' note takes its read date from bug["readAt"][:10] and its commit from
    BUG_COMMIT, never the literal "2026-12-17" or "436b2f3"; carried records keep their note."""
    # WBS 3a round-2 N1/R2-1: the baseline is the pinned v3.13.0 release file (no git history needed, so it
    # also runs on a depth-1 CI checkout). The builder reads its previous input from ROOT/data/bug_hunt.json,
    # so build against a tmp tree holding the pinned file there: the fresh-note branch runs whatever the
    # live data/bug_hunt.json (the builder's own output) currently holds.
    assert hashlib.sha256(BUG_HUNT_V3_13_0.read_bytes()).hexdigest() == BUG_HUNT_V3_13_0_SHA256
    (tmp_path / "data").mkdir()
    shutil.copyfile(BUG_HUNT_V3_13_0, tmp_path / "data" / "bug_hunt.json")
    monkeypatch.setattr(builder, "ROOT", tmp_path)
    document = builder.bug_hunt_document()
    bug = builder.board("bug-hunt")
    previous = {m["modelId"]: m for m in load(BUG_HUNT_V3_13_0)["models"]}
    fresh_ids = []
    for model in document["models"]:
        if not model.get("matched"):
            continue
        note = model.get("note") or ""
        old = previous.get(model["modelId"]) or {}
        carried = (old.get("matched") and old.get("fixedOf105") == model.get("fixedOf105")
                   and old.get("extras") == model.get("extras")
                   and old.get("evaluatedModel") == model.get("evaluatedModel")
                   and bool(old.get("selectionReason")) == bool(model.get("selectionReason")))
        if carried:
            # carried records keep their note verbatim (only the pin moves); everything else is carried-identical
            assert note == (old.get("note") or ""), model["modelId"]
        else:
            fresh_ids.append(model["modelId"])
            assert "2026-12-17" not in note and DEC17_COMMIT[:7] not in note, (model["modelId"], note)
    # the fresh branch must actually be exercised: 12 matched records are fresh vs v3.13.0 at this pin
    assert len(fresh_ids) == 12, fresh_ids
    # a fresh record (no Dec-17 carry-over) must not contain either literal
    assert builder.BUG_COMMIT == BUG_COMMIT
    assert bug["readAt"][:10] == "2026-12-26"


def test_read_at_constants_match_this_capture(builder):
    """3a: *_READ_AT constants are pointed at this capture's files (readAt.txt / capture.json instants)."""
    assert builder.BOARD_READ_AT == (TP / "bughunt/readAt.txt").read_text().strip() == "2026-12-26T23:21:47Z"
    assert builder.LIVEBENCH_READ_AT == (TP / "livebench/readAt.txt").read_text().strip() == "2026-12-26T23:21:45Z"
    assert builder.VULCAN_READ_AT == (TP / "vulcan/readAt.txt").read_text().strip() == "2026-12-26T23:21:50Z"
    assert builder.AICD_READ_AT == (TP / "aicd/livewire.readAt.txt").read_text().strip() == "2026-12-26T23:22:18Z"
    assert builder.ARGO_READ_AT == (TP / "argo/readAt.txt").read_text().strip() == "2026-12-26T23:22:10Z"
