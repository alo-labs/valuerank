#!/usr/bin/env python3
"""Rescore a captured Bug Hunt Bench board for the Bug Hunt ranking (home page tab and /rankings/bug-hunt/).

The board scores planted bugs only and lists the genuine unplanted bugs a model fixed ("extras") beside them.
The Bug Hunt ranking counts both at equal weight, as the Bug Hunt leaf does (owner decision O163), and ranks
every live board row: a row the board marks ``superseded`` is left out. It is a view of the whole board, not a
ValueRank ranking: it has no value score, uses no anchors and never changes a leaf.

Usage: ``python3 -m valuerank.build_bug_hunt_board BOARD_JSON --commit SHA --read-at ISO [OUTPUT]``, where
BOARD_JSON is ``data/benchmark.json`` from the board's repository (byte-identical to the site's copy), SHA is
the repository commit it was read at and ISO the UTC instant of the read. OUTPUT defaults to
``data/bug_hunt_board.json``.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from valuerank.paths import DATA

SCHEMA = "valuerank-bug-hunt-board/v1"
SITE_URL = "https://bughunt.productcompass.pm/"
DATA_URL = "https://bughunt.productcompass.pm/data/benchmark.json"
REPO_URL = "https://github.com/phuryn/bug-hunt-bench"
COST_KINDS = {"list", "bill", "floor", "free", "unknown"}


def _number(row: dict, key: str, *, required: bool) -> float | None:
    value = row.get(key)
    if value is None and not required:
        return None
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{row.get('id')!r}: {key} is not a number: {value!r}")
    return float(value)


def competition_ranks(values: list[float]) -> list[int]:
    """1 = highest; equal values share the better rank."""

    return [1 + sum(1 for other in values if other > value) for value in values]


def frontier_ids(rows: list[dict]) -> set[str]:
    """The rows with a positive cost that no other such row beats: nothing as cheap or cheaper fixes as many bugs
    with one of the two strictly better."""

    priced = [row for row in rows if row["costUsd"] is not None and row["costUsd"] > 0]
    return {
        row["id"]
        for row in priced
        if not any(
            other is not row
            and other["costUsd"] <= row["costUsd"]
            and other["total"] >= row["total"]
            and (other["costUsd"] < row["costUsd"] or other["total"] > row["total"])
            for other in priced
        )
    }


def rescore(board: dict) -> list[dict]:
    """Every live board row with planted, unplanted and total bugs fixed, its rank, planted rank and frontier flag."""

    rows = []
    for run in board["runs"]:
        if run.get("superseded"):
            continue
        cost_kind = run.get("cost_kind")
        if cost_kind not in COST_KINDS:
            raise ValueError(f"{run.get('id')!r}: unknown cost_kind {cost_kind!r}")
        planted = _number(run, "fixed", required=True)
        unplanted = _number(run, "extras", required=False) or 0.0
        rows.append({
            "id": run["id"],
            "model": run["model"],
            "vendor": run["vendor"],
            "harness": run["harness"],
            "effort": run.get("effort"),
            "nRuns": int(run.get("n_runs") or 1),
            "date": run.get("date"),
            "local": bool(run.get("local")),
            "planted": planted,
            "unplanted": unplanted,
            "total": round(planted + unplanted, 1),
            "costUsd": _number(run, "cost_usd", required=False),
            "costKind": cost_kind,
        })
    if len({row["id"] for row in rows}) != len(rows):
        raise ValueError("duplicate live row id on the Bug Hunt board")
    rows.sort(key=lambda row: (-row["total"], -row["planted"], row["costUsd"] is None, row["costUsd"] or 0.0, row["id"]))
    frontier = frontier_ids(rows)
    for row, rank, planted_rank in zip(rows, competition_ranks([r["total"] for r in rows]), competition_ranks([r["planted"] for r in rows])):
        row["rank"] = rank
        row["plantedRank"] = planted_rank
        row["frontier"] = row["id"] in frontier
    return rows


def build(board: dict, *, commit: str, read_at: str) -> dict:
    if not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise ValueError(f"not a full commit SHA: {commit!r}")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", read_at):
        raise ValueError(f"not a UTC ISO instant: {read_at!r}")
    meta = board["meta"]
    rows = rescore(board)
    return {
        "schemaVersion": SCHEMA,
        "benchmark": "Bug Hunt Bench",
        "scoring": "Planted bugs fixed plus genuine unplanted bugs fixed, counted equally (as the Bug Hunt leaf, O163); live board rows only.",
        "boardUpdated": meta["updated"],
        "readAt": read_at,
        "sourceCommit": commit,
        "source": {"publisher": "Bug Hunt Bench", "author": meta.get("author"), "url": SITE_URL, "dataUrl": DATA_URL, "repoUrl": REPO_URL},
        "plantedTotal": meta["planted_total"],
        "boardRows": len(board["runs"]),
        "liveRows": len(rows),
        "pricedRows": sum(1 for row in rows if row["costUsd"] is not None and row["costUsd"] > 0),
        "frontierRows": sum(1 for row in rows if row["frontier"]),
        "rows": rows,
    }


def main(argv: list[str] | None = None, *, data: Path = DATA) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("board")
    parser.add_argument("output", nargs="?")
    parser.add_argument("--commit", required=True)
    parser.add_argument("--read-at", required=True)
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)
    document = build(json.loads(Path(args.board).read_text()), commit=args.commit, read_at=args.read_at)
    output = Path(args.output) if args.output else data / "bug_hunt_board.json"
    output.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"output": str(output), "liveRows": document["liveRows"], "frontierRows": document["frontierRows"], "boardUpdated": document["boardUpdated"]}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
