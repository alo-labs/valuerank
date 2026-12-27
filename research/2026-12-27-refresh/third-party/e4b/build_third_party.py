"""WBS 3a: apply the 2026-12-26 third-party captures to data/.

    python3 -I research/2026-12-27-refresh/third-party/e4b/build_third_party.py [--root DIR] [--dry-run]

Owned outputs: data/bug_hunt.json + data/bug_hunt_scoreboard.json (Bug Hunt pinned at f74fd0b; the
O163/O170 leaf is planted + unplanted, rescaled by the build from the scoreboard's maxima),
data/swe_tracks.json (LiveBench 2.0 Overall release 20261106 as re-read 2026-12-26 with its identical
table recorded, VulcanBench v4 headline with E364 flags, Argo-Bench v1.4.3, AI Coding Daily at the
O236 80-point weights with the E376 sixth-column exclusion), and the legacy data/livebench.json cohort
alignment (the pinned snapshot extended to the 41-row cohort).

Inputs are the committed captures only: research/2026-12-27-refresh/third-party/ (raw boards) and
.../coverage/coverage-2026-12-27.json (WBS 3a per-configuration matching). Nothing is fetched. The
O230/O231 source texts are carried over from data/swe_tracks.json; the vibeCode and codeMigration
records/sources are untouched (both leaves left the rankings, O221/O225). Copied from the previous
release's e4b builder and adapted per WBS 3 item 3a (constants pointed at this capture, fresh Bug Hunt
notes from readAt/BUG_COMMIT, source dates derived from this capture, E376 AICD metric wording).
"""

from __future__ import annotations

import argparse
import csv
import hashlib
from datetime import datetime
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]  # research/<release>/third-party/e4b/ is three levels below the repo root
TP = ROOT / "research" / "2026-12-27-refresh" / "third-party"
TP_REL = "research/2026-12-27-refresh/third-party"
COV_REL = "research/2026-12-27-refresh/coverage/coverage-2026-12-27.json"
BUG_COMMIT = "f74fd0bfa6658b8de6ee09a9c8f3cda526fe8bdb"  # full SHA from third-party/bughunt/ls-remote.txt (HEAD)
BOARD_READ_AT = "2026-12-26T23:21:47Z"  # third-party/bughunt/readAt.txt
LIVEBENCH_READ_AT = "2026-12-26T23:21:45Z"  # third-party/livebench/readAt.txt
VULCAN_READ_AT = "2026-12-26T23:21:50Z"  # third-party/vulcan/readAt.txt
AICD_READ_AT = "2026-12-26T23:22:18Z"  # third-party/aicd/livewire.readAt.txt
ARGO_READ_AT = "2026-12-26T23:22:10Z"  # third-party/argo/readAt.txt
COHORT = [row["id"] for row in json.loads((HERE.parents[1] / "aa" / "cohort.json").read_text())["configurations"]]
COVERAGE = json.loads((HERE.parents[1] / "coverage" / "coverage-2026-12-27.json").read_text())


def board(key: str) -> dict:
    return next(item for item in COVERAGE["benchmarks"] if item["key"] == key)


def aicd_points(row: dict) -> float | None:
    """O236: Laravel + React-TS + Python + Improve-Speed + Edge (the sixth project column and the penalty out).

    A row without Improve-Speed (missing, blank or null) loses the leaf (as O228). The excluded sixth
    column is not read here: a blank sixth column keeps the 80-point value (E376/3a; the coverage builder
    carries it as a null bug diagnostic)."""
    if row.get("speed") in (None, ""):
        return None
    return round(float(row["laravel"]) + float(row["react"]) + float(row["python"]) + float(row["speed"]) + float(row["edge"]), 2)


def _dump(path: Path, document) -> None:
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- Bug Hunt

def scoreboard_document() -> dict:
    """Every live row of the captured board at f74fd0b (superseded rows left out, as the board view does)."""
    raw = json.loads((TP / "bughunt" / "benchmark.json").read_text())
    content = (TP / "bughunt" / "benchmark.json").read_bytes()
    rows = [{"model": run["id"], "harness": run["harness"], "fixedOf105": float(run["fixed"]),
             "extras": float(run.get("extras") or 0.0)}
            for run in raw["runs"] if not run.get("superseded")]
    previous = json.loads((ROOT / "data" / "bug_hunt_scoreboard.json").read_text())
    return {**previous, "sourceCommit": BUG_COMMIT,
            "sourceUrl": f"https://github.com/phuryn/bug-hunt-bench/blob/{BUG_COMMIT}/data/benchmark.json",
            "capturedAt": BOARD_READ_AT, "sourceUpdated": raw["meta"]["updated"],
            "sha256": hashlib.sha256(content).hexdigest(), "rows": rows}


def bug_hunt_document() -> dict:
    bug = board("bug-hunt")
    document = json.loads((ROOT / "data" / "bug_hunt.json").read_text())
    previous = {model["modelId"]: model for model in document["models"]}
    models = []
    for model_id in COHORT:
        cell = bug["coverage"][model_id]
        old = previous.get(model_id) or {}
        if cell["status"] == "exact":
            runs = cell.get("nRuns") or 1
            fresh = {
                "modelId": model_id, "matched": True, "matchStatus": "matched", "evaluatedModel": cell["sourceLabel"],
                "fixedOf105": float(cell["value"]), "extras": float(cell["extras"]), "totalFound": round(float(cell["value"]) + float(cell["extras"]), 2),
                "sampleN": runs, "aggregation": "mean" if runs > 1 else "single run",
                "effort": cell["effort"], "effortStatus": "the board's effort label", "harness": cell["harness"],
                "harnessVersion": cell.get("harnessVersion"), "route": "the harness's own provider route",
                "sourceType": "benchmark_owner", "observedAt": bug["readAt"][:10], "reportedOn": cell["date"], "sourceCommit": BUG_COMMIT,
                "sourceUrl": f"https://github.com/phuryn/bug-hunt-bench/blob/{BUG_COMMIT}/results/run-notes.md",
                # E206 (2026-12-03 pattern): a rerun on a newer harness supersedes the board's older rows.
                **({"selectionReason": "the board marks the older row(s) of this configuration superseded by this rerun on a newer harness version: "
                                       + "; ".join(f"{row['id']} ({row['fixed']}, {row['date']})" for row in cell["supersededRowsOnBoard"])}
                   if cell.get("supersededRowsOnBoard") else {}),
            }
            # Keep a carried-over record (with its run-note detail) only when the board's value, extras and
            # selection state are unchanged; the pin moves to f74fd0b either way.
            if (old.get("matched") and old.get("fixedOf105") == fresh["fixedOf105"] and old.get("extras") == fresh["extras"]
                    and old.get("evaluatedModel") == fresh["evaluatedModel"] and bool(old.get("selectionReason")) == bool(fresh.get("selectionReason"))):
                models.append({**old, "sourceCommit": BUG_COMMIT})
            else:
                fresh["note"] = cell.get("note") or f"Owner-published {'mean of ' + str(runs) if runs > 1 else 'single run'}, read {bug['readAt'][:10]} at {BUG_COMMIT[:7]} (E206 largest-sample selection over the live board)."
                if cell.get("note"):
                    fresh["note"] = cell["note"] + f" Read {bug['readAt'][:10]} at {BUG_COMMIT[:7]}."
                models.append(fresh)
        else:
            models.append({"modelId": model_id, "matched": False,
                           "matchStatus": "effort_not_established" if cell["status"] == "plausible" else "no_exact_owner_result",
                           "note": cell.get("note") or "No owner-published run of this exact configuration."})
    document.update({"snapshotDate": bug["updated"], "sourceCommit": BUG_COMMIT, "models": models})
    document["sources"] = {"homepage": "https://bughunt.productcompass.pm/",
                           "scoreboard": f"https://github.com/phuryn/bug-hunt-bench/blob/{BUG_COMMIT}/data/benchmark.json",
                           "runNotes": f"https://github.com/phuryn/bug-hunt-bench/blob/{BUG_COMMIT}/results/run-notes.md"}
    return document


# ---------------------------------------------------------------- swe_tracks

CAT_KEYS = {"Long Agentic": "long_agentic", "Reasoning": "reasoning", "Coding": "coding", "Browser": "browser",
            "Data Analysis": "data_analysis", "Research": "research", "Design": "design"}
WEIGHTS = {"long_agentic": 2.0, "reasoning": 1.0, "coding": 1.5, "browser": 1.0, "data_analysis": 1.0, "research": 1.0, "design": 1.5}


def swe_track_records(previous_records: list[dict]) -> list[dict]:
    previous = {(r["modelId"], r["leaf"]): r for r in previous_records}
    records: list[dict] = [r for r in previous_records if r["leaf"] in ("vibeCode", "codeMigration")]
    dropped = []

    live = board("livebench2-overall")
    for model_id in COHORT:
        cell = live["coverage"][model_id]
        if cell["status"] == "exact":
            categories = {CAT_KEYS[name]: float(value) for name, value in cell["categories"].items()}
            record = {"modelId": model_id, "leaf": "livebench2Overall", "value": cell["value"],
                      "sourceLabel": cell["sourceLabel"], "effort": cell["effort"],
                      "locator": f"{COV_REL} benchmarks[key=livebench2-overall].coverage[{model_id}]",
                      "categories": categories, "weights": dict(WEIGHTS)}
            if cell.get("note"):
                record["note"] = cell["note"]
            records.append(record)
    # O227 site note, carried over verbatim (its locator still names the 2026-12-03 capture of release 20261106).
    if ("claude-fable-5-2", "livebench2Overall") in previous:
        records.append(previous[("claude-fable-5-2", "livebench2Overall")])

    aicd = board("aicd")
    for model_id in COHORT:
        cell = aicd["coverage"][model_id]
        if cell["status"] != "exact":
            continue
        rows = cell["rows"]
        if len(rows) != 1:
            raise ValueError(f"{model_id}: expected the single selected AICD row, got {len(rows)}")
        chosen = rows[0]
        value = aicd_points({k: chosen[k] for k in ("laravel", "react", "python", "speed", "edge")})
        if value is None:
            dropped.append(f"{model_id}/aiCodingDaily (no Improve-Speed)")
            continue
        if abs(value - round(cell["valueNew80Scaled100"] * 80 / 100, 2)) > 0.011:
            raise ValueError(f"{model_id}: leaf sum {value} disagrees with the coverage builder's scaled value {cell['valueNew80Scaled100']}")
        record = {"modelId": model_id, "leaf": "aiCodingDaily", "value": value,
                  "sourceLabel": cell["sourceLabel"], "effort": cell["effort"],
                  "locator": f"{COV_REL} benchmarks[key=aicd].coverage[{model_id}]",
                  "harness": chosen["harness"], "tested": chosen["tested"],
                  "components": {k: chosen[k] for k in ("laravel", "react", "python", "speed", "edge")}}
        if cell.get("note"):
            record["note"] = cell["note"]
        diag = cell.get("diagnostics") or {}
        record["diagnostics"] = {"total": diag.get("total"), "bug": diag.get("bug"), "penalty": diag.get("penalty"),
                                 "note": "The sixth project column and the consistency penalty are not in the leaf (O236); a blank sixth column is null here."}
        records.append(record)

    vulcan_cap = json.loads((TP / "vulcan" / "capture.json").read_text())
    vulcan_file = next(item for item in vulcan_cap["files"] if item["file"] == "swe-v4-board.csv")
    vulcan = board("vulcan-bench")
    for model_id in COHORT:
        cell = vulcan["coverage"][model_id]
        if cell["status"] != "exact":
            continue
        record = {"modelId": model_id, "leaf": "vulcanBench", "value": cell["value"], "stderr": cell["stderr"],
                  "sourceLabel": cell["sourceLabel"], "effort": cell["effort"], "harness": cell["harness"],
                  "locator": f"{TP_REL}/vulcan/swe-v4-board.csv line {cell['csvLine']} (sha256 {vulcan_file['sha256'][:12]})",
                  "tasks": cell["nJudged"], "passed": cell["passedOf23"], "protocol": cell["protocol"],
                  **({"combinedTimeoutsZero": cell["combinedTimeoutsZero"]} if cell.get("combinedTimeoutsZero") is not None else {}),
                  "url": "https://vulcanbench.com/" + cell["report"] if cell.get("report") else None}
        if cell.get("flagNlt23"):
            record["flagNlt23"] = True
            record["note"] = cell.get("note") or f"E364: judged on {cell['nJudged']} of the suite's 23 tasks (flagged n<23)."
        elif cell.get("note"):
            record["note"] = cell["note"]
        records.append(record)

    argo = board("argo-bench")
    for model_id in COHORT:
        cell = argo["coverage"][model_id]
        if cell["status"] != "exact":
            continue
        records.append({"modelId": model_id, "leaf": "argoBench", "value": cell["value"],
                        "sourceLabel": cell["sourceLabel"], "effort": cell["effort"],
                        "locator": f"{COV_REL} benchmarks[key=argo-bench].coverage[{model_id}]",
                        "solvedShare": cell.get("solvedShare"), "costPerTaskUsd": cell.get("costPerTaskUsd")})

    return records, dropped


def swe_tracks_document() -> tuple[dict, list[str]]:
    document = json.loads((ROOT / "data" / "swe_tracks.json").read_text())
    records, dropped = swe_track_records(document["records"])
    livebench_headers = (TP / "livebench" / "table-20261106.headers.txt").read_text()
    livebench_last_modified = next((ln.split(": ", 1)[1].strip() for ln in livebench_headers.splitlines()
                                    if ln.lower().startswith("last-modified:")), "2026-12-22T20:53:18Z")
    document["sources"]["livebench2Overall"] = {
        "benchmark": "LiveBench 2.0 Overall (release 2026-11-06)",
        "publisher": "LiveBench",
        "updated": "2026-11-06",
        "updatedBasis": ("the release label (20261106, O211 pin kept, E373); re-read in full on 2026-12-26 with the table "
                         "byte-identical to the previous capture (HTTP Last-Modified " + livebench_last_modified + " on this capture's headers file); "
                         "no in-place edit is claimed on this capture"),
        "url": "https://livebench.ai/data/20261106/table.csv",
        "harness": "LiveBench's own, one run per model at its top effort",
        "metric": "LiveBench's weighted Overall of the seven category scores (Long Agentic 2, Coding 1.5, Design 1.5, Reasoning, Browser, Data Analysis and Research 1; O67), 0-100",
        "unit": "percent",
        "sampling": {"kind": "categories", "tasks": {"long_agentic": 18, "reasoning": 4, "coding": 29, "browser": 25, "data_analysis": 3, "research": 22, "design": 25}},
        "capturedAt": LIVEBENCH_READ_AT,
    }
    aicd_capture = json.loads((TP / "aicd" / "capture.json").read_text())
    aicd_updated = datetime.strptime(aicd_capture["boardUpdated"].replace("th,", ",").replace("st,", ",").replace("nd,", ",").replace("rd,", ","),
                                     "%B %d, %Y").date().isoformat()
    document["sources"]["aiCodingDaily"] = {
        "benchmark": "AI Coding Daily LLM Coding Leaderboard (Laravel 10 + React-TS 10 + Python 20 + Improve-Speed 20 + Edge 20 = 80 points; O236)",
        "publisher": "AI Coding Daily (Povilas Korop)",
        "updated": aicd_updated,
        "updatedBasis": ("the board's own 'Last update: " + aicd_capture["boardUpdated"] + "' (capture.json boardUpdated), read 2026-12-26; "
                         "columns reordered to Laravel, React-TS, Python, Improve-Speed, Bug Fixing Test, Edge-case Testing (WBS 1.5 header binding)"),
        "url": "https://aicodingdaily.com/leaderboard",
        "harness": "varies by model: Claude Code, Codex CLI, OpenCode, Antigravity, Muse Code (named on each record)",
        "metric": ("judged points out of 80: Laravel + React-TS + Python + Improve-Speed + Edge-case at the board's maxima (O236); "
                    "the board's sixth project column ('Bug Fixing Test' at this capture, 'Bug Finding Test' on 2026-12-17) and the "
                    "consistency penalty are excluded (O236)"),
        "unit": "points of 80",
        "sampling": {"kind": "tasks", "tasks": 8, "unit": "graded projects (Laravel, React-TS, Python, 4 edge-case projects and Improve-Speed)"},
        "capturedAt": AICD_READ_AT,
    }
    vulcan_src = dict(document["sources"]["vulcanBench"])
    vulcan_capture = json.loads((TP / "vulcan" / "capture.json").read_text())
    vulcan_src.update({"updated": vulcan_capture["boardUpdated"],
                       "updatedBasis": ("the board's own 'Updated 2026-12-15' on the page as captured 2026-12-26; the suite was archived on "
                                        "2026-12-05 (a dated past event; the captured page shows no archive notice) with every column as published "
                                        "(O230). E364: the headline combined score over judged tasks is the leaf value; rows judged on fewer than 23 tasks are flagged"),
                       "capturedAt": VULCAN_READ_AT})
    document["sources"]["vulcanBench"] = vulcan_src
    argo_src = dict(document["sources"]["argoBench"])
    argo_rows = json.loads((TP / "argo" / "rows.json").read_text())
    argo_src.update({"updated": argo_rows["boardUpdated"],
                     "updatedBasis": argo_rows.get("updatedBasis", "the board data's own update instant (v1.4.3)") + " (data chunk B622PqOf.js)",
                     "capturedAt": ARGO_READ_AT})
    document["sources"]["argoBench"] = argo_src
    # AICD rows in this capture were tested on or before the board date 2026-12-26: no O69 later row on this capture.
    document["records"] = records
    document["capturedAt"] = max(source["capturedAt"] for source in document["sources"].values())
    return document, dropped


# ---------------------------------------------------------------- legacy livebench.json

def livebench_legacy_document() -> dict:
    """Extend the pinned legacy snapshot to the 41-row cohort (pattern from earlier releases): no new
    configuration has a verified exact row in that legacy release, so each gets the unmatched row."""
    from valuerank.fetch_livebench import COHORT_MAP

    document = json.loads((ROOT / "data" / "livebench.json").read_text())
    names = {item["id"]: item["displayName"] for item in json.loads((ROOT / "data" / "aa_mapping.json").read_text())}
    for model_id, mapped in COHORT_MAP.items():
        if model_id in document["models"]:
            continue
        if mapped is not None:
            raise ValueError(f"{model_id}: a mapped configuration needs the release files, not an extension")
        document["models"][model_id] = {"modelId": model_id, "name": names[model_id], "livebenchModel": None, "matched": False,
                                        "matchStatus": "no_verified_exact_mapping",
                                        "coverageNote": "No exact mapped task-and-cost result in the pinned LiveBench snapshot; no score is imputed.",
                                        "tasks": {}, "categoryScores": {}, "overallScore": None, "instructionFollowingScore": None,
                                        "costPerSuccessfulTaskUsd": None}
    document["models"] = {model_id: document["models"][model_id] for model_id in COHORT_MAP}
    document["cohortN"] = len(document["models"])
    document["matchedN"] = sum(1 for item in document["models"].values() if item["matched"])
    document["missingModels"] = [item["name"] for item in document["models"].values() if not item["matched"]]
    document["observedAt"] = LIVEBENCH_READ_AT
    return document


def main() -> int:
    ap = argparse.ArgumentParser(prog="e4b_build_third_party")
    ap.add_argument("--root", default=None)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    global ROOT, TP, COHORT, COVERAGE
    root = Path(args.root) if args.root else ROOT
    ROOT = root
    TP = root / "research" / "2026-12-27-refresh" / "third-party"
    COHORT = [row["id"] for row in json.loads((root / "research" / "2026-12-27-refresh" / "aa" / "cohort.json").read_text())["configurations"]]
    COVERAGE = json.loads((root / "research" / "2026-12-27-refresh" / "coverage" / "coverage-2026-12-27.json").read_text())

    scoreboard = scoreboard_document()
    bug_hunt = bug_hunt_document()
    tracks, dropped = swe_tracks_document()
    legacy = livebench_legacy_document()
    summary = {
        "bugHuntMatched": sum(1 for m in bug_hunt["models"] if m["matched"]),
        "bugHuntCohort": len(bug_hunt["models"]),
        "scoreboardRows": len(scoreboard["rows"]),
        "sweRecords": {leaf: sum(1 for r in tracks["records"] if r["leaf"] == leaf) for leaf in sorted({r["leaf"] for r in tracks["records"]})},
        "aicdDroppedNoSpeed": dropped,
        "livebenchLegacyMatched": legacy["matchedN"],
        "livebenchLegacyCohort": legacy["cohortN"],
    }
    if not args.dry_run:
        _dump(root / "data" / "bug_hunt_scoreboard.json", scoreboard)
        _dump(root / "data" / "bug_hunt.json", bug_hunt)
        _dump(root / "data" / "swe_tracks.json", tracks)
        _dump(root / "data" / "livebench.json", legacy)
    print(json.dumps(summary, indent=1))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
