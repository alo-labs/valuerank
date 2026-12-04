"""The Bug Hunt ranking stage: rescoring a captured Bug Hunt Bench board (valuerank/build_bug_hunt_board.py)."""

from __future__ import annotations

import json
import runpy
import sys

import pytest

from valuerank import build_bug_hunt_board as board_stage

SHA = "f2a0768fa9ff26e086262643a4a8665c323f942f"
READ_AT = "2026-12-04T12:59:53Z"


def run(run_id, fixed, extras, cost, kind="list", **extra):
    return {"id": run_id, "model": run_id.split(" (")[0], "vendor": "Acme", "harness": "Codex CLI", "effort": "max",
            "n_runs": 3, "date": "2026-12-01", "fixed": fixed, "extras": extras, "cost_usd": cost, "cost_kind": kind, **extra}


def board(*runs):
    return {"meta": {"updated": "2026-12-03", "planted_total": 105, "author": "Board Author"}, "runs": list(runs)}


SAMPLE = board(
    run("Cheap (low effort)", 10, 5, 0.5),
    run("Mid (high effort) - mean of 3", 40, 30.2, 4.0),
    run("Pricey (max effort)", 35, 35.2, 20.0, "bill"),  # ties Mid on total, behind it on planted
    run("Expensive (max effort)", 60, 40, 30.0, "floor"),
    run("Dominated (medium effort)", 20, 10, 6.0),
    run("Free (stealth)", 3, 0, 0.0, "free", local=True, n_runs=None),
    run("Unknown (max effort)", 41, None, None, "unknown"),
    run("Old (max effort)", 99, 99, 1.0, superseded="Superseded by a re-run."),
)


def test_rescore_ranks_live_rows_on_planted_plus_unplanted_and_marks_the_frontier():
    rows = board_stage.rescore(SAMPLE)
    assert [row["id"] for row in rows] == [
        "Expensive (max effort)", "Mid (high effort) - mean of 3", "Pricey (max effort)", "Unknown (max effort)",
        "Dominated (medium effort)", "Cheap (low effort)", "Free (stealth)",
    ]
    assert [row["rank"] for row in rows] == [1, 2, 2, 4, 5, 6, 7]
    assert [row["total"] for row in rows] == [100.0, 70.2, 70.2, 41.0, 30.0, 15.0, 3.0]
    assert [row["plantedRank"] for row in rows] == [1, 3, 4, 2, 5, 6, 7]
    assert {row["id"] for row in rows if row["frontier"]} == {"Cheap (low effort)", "Mid (high effort) - mean of 3", "Expensive (max effort)"}
    free = rows[-1]
    assert free["local"] is True and free["nRuns"] == 1 and free["costKind"] == "free" and free["frontier"] is False
    assert rows[3]["unplanted"] == 0.0 and rows[3]["costUsd"] is None


def test_frontier_keeps_equal_points_and_drops_a_tie_that_costs_more():
    rows = [
        {"id": "a", "costUsd": 1.0, "total": 10.0}, {"id": "b", "costUsd": 1.0, "total": 10.0},
        {"id": "c", "costUsd": 2.0, "total": 10.0}, {"id": "d", "costUsd": None, "total": 50.0},
    ]
    assert board_stage.frontier_ids(rows) == {"a", "b"}


def test_build_records_the_read_and_the_counts():
    document = board_stage.build(SAMPLE, commit=SHA, read_at=READ_AT)
    assert document["schemaVersion"] == "valuerank-bug-hunt-board/v1"
    assert document["boardUpdated"] == "2026-12-03" and document["readAt"] == READ_AT and document["sourceCommit"] == SHA
    assert document["source"]["author"] == "Board Author" and document["source"]["url"] == board_stage.SITE_URL
    assert (document["boardRows"], document["liveRows"], document["pricedRows"], document["frontierRows"]) == (8, 7, 5, 3)
    assert document["plantedTotal"] == 105


@pytest.mark.parametrize("kwargs,message", [
    ({"commit": "f2a0768", "read_at": READ_AT}, "not a full commit SHA"),
    ({"commit": SHA, "read_at": "2026-12-04 12:59"}, "not a UTC ISO instant"),
])
def test_build_rejects_a_bad_read_record(kwargs, message):
    with pytest.raises(ValueError, match=message):
        board_stage.build(SAMPLE, **kwargs)


@pytest.mark.parametrize("bad,message", [
    (run("X (max effort)", 1, 0, 1.0, "estimate"), "unknown cost_kind 'estimate'"),
    (run("X (max effort)", None, 0, 1.0), "fixed is not a number: None"),
    (run("X (max effort)", True, 0, 1.0), "fixed is not a number: True"),
    (run("X (max effort)", 1, "3", 1.0), "extras is not a number: '3'"),
])
def test_rescore_rejects_a_malformed_row(bad, message):
    with pytest.raises(ValueError, match=message):
        board_stage.rescore(board(bad))


def test_rescore_rejects_a_duplicate_live_row():
    with pytest.raises(ValueError, match="duplicate live row id"):
        board_stage.rescore(board(run("X", 1, 0, 1.0), run("X", 2, 0, 1.0)))


def test_main_writes_the_default_output(tmp_path, capsys):
    source = tmp_path / "benchmark.json"
    source.write_text(json.dumps(SAMPLE))
    assert board_stage.main([str(source), "--commit", SHA, "--read-at", READ_AT], data=tmp_path) == 0
    written = json.loads((tmp_path / "bug_hunt_board.json").read_text())
    assert written == board_stage.build(SAMPLE, commit=SHA, read_at=READ_AT)
    assert json.loads(capsys.readouterr().out) == {"output": str(tmp_path / "bug_hunt_board.json"), "liveRows": 7, "frontierRows": 3, "boardUpdated": "2026-12-03"}


def test_module_entry_point_writes_the_named_output(tmp_path, monkeypatch, capsys):
    source, output = tmp_path / "benchmark.json", tmp_path / "out.json"
    source.write_text(json.dumps(SAMPLE))
    monkeypatch.setattr(sys, "argv", ["build_bug_hunt_board", str(source), str(output), "--commit", SHA, "--read-at", READ_AT])
    monkeypatch.delitem(sys.modules, "valuerank.build_bug_hunt_board", raising=False)
    with pytest.raises(SystemExit) as exit_info:
        runpy.run_module("valuerank.build_bug_hunt_board", run_name="__main__")
    assert exit_info.value.code == 0
    assert json.loads(output.read_text())["liveRows"] == 7
    capsys.readouterr()


def test_committed_snapshot_is_the_stage_output_of_the_archived_capture():
    """data/bug_hunt_board.json is exactly what the stage makes of the capture archived with it."""

    from valuerank.paths import DATA, ROOT

    capture = sorted((ROOT / "research").glob("*-bug-hunt-ranking"))[-1]  # the latest capture
    committed = json.loads((DATA / "bug_hunt_board.json").read_text())
    rebuilt = board_stage.build(json.loads((capture / "benchmark.json").read_text()), commit=committed["sourceCommit"],
                                read_at=(capture / "readAt.txt").read_text().strip())
    assert rebuilt == committed
    assert committed["sourceCommit"] in (capture / "ls-remote.txt").read_text()
