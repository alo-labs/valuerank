"""O230 and O231 (v3.11.0): add the VulcanBench and Argo-Bench leaves' records to data/swe_tracks.json.

- O230: VulcanBench Frontier v4 (archived 2026-12-05, board last updated 2026-11-24) is a software-engineering leaf in all
  three rankings: the board CSV's combined score (combined_33, 0-100) with its published standard error, for each cohort
  configuration with an exact model and effort row.
- O231: Argo-Bench v1.4.3 (TextQL) is a general-professional-work leaf in the AI Coding Daily ranking: the "All settings"
  view's mean task score out of 100 over 210 tasks, for each cohort configuration with an exact model and effort row.

Exact model and effort only (O36): nothing is transferred across efforts or versions.

    PYTHONPATH=. python3 research/2026-12-08-adopt-vulcan-argo/update_tracks.py
"""

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
REL = HERE.relative_to(ROOT).as_posix()
# The cohort (data/aa_mapping.json) as model family and effort, in the board's names.
FAMILIES = {"GPT-6.2 Astra": "gpt-6.2-astra", "GPT-6.2 Sol": "gpt-6.2-sol", "GPT-6.1 Sol": "gpt-6.1-sol", "GPT-6.1 Terra": "gpt-6.1-terra",
            "GPT-6 Luna": "gpt-6-luna", "Gemini 4 Neon": "gemini-4-neon", "Gemini 4 Carbon": "gemini-4-carbon",
            "Fable 5.2": "claude-fable-5-2", "Opus 5.5": "claude-opus-5-5", "Haiku 5.5": "claude-haiku-5-5", "Muse Ember": "muse-ember"}
VULCAN_EFFORTS = {"max": "max", "extra-high": "xhigh", "high": "high", "medium": "medium", "low": "low"}


def cohort() -> dict:
    """(family slug, effort) -> config id, from the roster's own variant names."""

    out = {}
    for entry in json.loads((ROOT / "data" / "aa_mapping.json").read_text()):
        variant = entry["aaVariant"]
        effort = {"max": "max", "xhigh": "xhigh", "high": "high", "medium": "medium", "low": "low"}.get(variant)
        if effort is None:
            raise ValueError(f"{entry['id']}: unknown variant {variant!r}")
        family = next(slug for slug in FAMILIES.values() if entry["id"] == slug or entry["id"].startswith(slug + "-"))
        out[(family, effort)] = entry["id"]
    return out


def vulcan_records(ids: dict) -> list[dict]:
    capture = json.loads((HERE / "vulcan" / "capture.json").read_text())
    board = next(item for item in capture["files"] if item["file"] == "swe-v4-board.csv")
    records = []
    with open(HERE / "vulcan" / "swe-v4-board.csv", newline="") as handle:
        for line, row in enumerate(csv.DictReader(handle), start=2):
            family = FAMILIES.get(row["model"])
            config = ids.get((family, VULCAN_EFFORTS[row["effort"]])) if family else None
            if config is None:
                continue
            records.append({
                "modelId": config, "leaf": "vulcanBench", "value": round(float(row["combined_33"]), 4),
                "stderr": round(float(row["combined_33_se"]), 4), "sourceLabel": f"{row['model']} ({row['effort']})",
                "effort": VULCAN_EFFORTS[row["effort"]], "harness": row["harness"],
                "locator": f"{REL}/vulcan/swe-v4-board.csv line {line} (sha256 {board['sha256'][:12]})",
                "tasks": int(row["n"]), "passed": int(row["passed"]), "protocol": row["protocol"],
                # E364: the board's own figure with each timed-out run counted as 0 over all 23, where it publishes one.
                **({"combinedTimeoutsZero": round(float(row["combined_timeouts_zero"]), 4)} if row.get("combined_timeouts_zero") else {}),
                "url": "https://vulcanbench.com/" + row["report"] if row.get("report") else None,
            })
    return records


def argo_records(ids: dict) -> list[dict]:
    rows = json.loads((HERE / "argo" / "rows.json").read_text())
    records = []
    for row in rows["rows"]:
        family = FAMILIES.get(row["model"].removeprefix("Claude ").strip()) or FAMILIES.get(row["model"])
        config = ids.get((family, row["effort"])) if family else None
        if config is None:
            continue
        records.append({
            "modelId": config, "leaf": "argoBench", "value": row["score"], "sourceLabel": f"{row['model']} {row['setting']}",
            "effort": row["effort"], "locator": f"{REL}/argo/rows.json (from {rows['source']})",
            "solvedShare": row.get("solved"), "costPerTaskUsd": row.get("cost"),
        })
    return records


def main() -> None:
    path = ROOT / "data" / "swe_tracks.json"
    document = json.loads(path.read_text())
    if any(record["leaf"] in ("vulcanBench", "argoBench") for record in document["records"]):
        raise ValueError("the O230/O231 records are already present")
    ids = cohort()
    vulcan, argo = vulcan_records(ids), argo_records(ids)
    vcap = json.loads((HERE / "vulcan" / "capture.json").read_text())
    acap = json.loads((HERE / "argo" / "rows.json").read_text())
    document["sources"]["vulcanBench"] = {
        "benchmark": "VulcanBench Frontier v4 (archived suite; combined score)",
        "publisher": "VulcanBench (Morgan Linton)",
        "updated": vcap["boardUpdated"],
        "updatedBasis": "the board's own 'Updated 2026-11-24'; the board was archived on 2026-12-05 with every column as published (O230)",
        "url": "https://vulcanbench.com/leaderboard.html",
        "harness": "each vendor's own agent CLI (Claude Code, Codex, Antigravity), named on each record",
        "metric": "the board's combined score (combined_33: 50% functional correctness by hidden tests, 33% code quality judged by a model panel, 8.5% lint and complexity, 8.5% security), 0-100, over the row's judged tasks, with its published standard error; where runs timed out the board also publishes the score with each timeout counted as 0, recorded beside the value (E364)",
        "unit": "percent",
        "sampling": {"kind": "publishedStandardError", "tasks": 23},
        "capturedAt": next(item["fetchedAt"] for item in vcap["files"] if item["file"] == "swe-v4-board.csv"),
    }
    document["sources"]["argoBench"] = {
        "benchmark": "Argo-Bench v1.4.3 (TextQL; All settings view)",
        "publisher": "TextQL",
        "updated": acap["boardUpdated"],
        "updatedBasis": acap["updatedBasis"],
        "url": "https://argo-bench.com/#leaderboard",
        "harness": "the benchmark's published reference agent (warehouse, sandbox and tools); the board names no other agent",
        "metric": "mean task score out of 100 over 210 enterprise data-science tasks (O231)",
        "unit": "percent",
        "sampling": {"kind": "tasks", "tasks": 210, "unit": "tasks (mean task score read as a binomial share, an assumption)"},
        "capturedAt": acap["capturedAt"],
    }
    document["records"] = document["records"] + vulcan + argo
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"vulcanBench": sorted(r["modelId"] for r in vulcan), "argoBench": sorted(r["modelId"] for r in argo)}, indent=1))


if __name__ == "__main__":
    main()
