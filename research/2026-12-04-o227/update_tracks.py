"""O227 and O228 (v3.10.0): update data/swe_tracks.json on the unchanged 2026-12-03 capture.

- O227: Claude Fable 5.2 (max) gets LiveBench 2.0 Overall 84.2 from LiveBench's notes.json (carried in the capture as
  siteNoteOverallAtMax): a note, not a board row, so the record has no category scores, links notes.json and is flagged "site-note leaf".
- O228: the AI Coding Daily leaf becomes 90 points: the four quality columns (80) plus the 10-point Improve-Speed column
  of the same row. Bug Finding and the consistency penalty stay out (O215). A configuration whose row has no
  Improve-Speed result loses the leaf (nothing is imputed).

    PYTHONPATH=. python3 research/2026-12-04-o227/update_tracks.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PARTY = "research/2026-12-03-recapture/third-party"
COVERAGE = {item["key"]: item for item in json.loads((ROOT / PARTY / "coverage-2026-12-03.json").read_text())["benchmarks"]}
NOTE_MODEL = "claude-fable-5-2"


def main() -> None:
    path = ROOT / "data" / "swe_tracks.json"
    document = json.loads(path.read_text())
    aicd, livebench = COVERAGE["aicd"]["coverage"], COVERAGE["livebench2-overall"]["coverage"]
    records, dropped, changed = [], [], []
    for record in document["records"]:
        if record["leaf"] == "aiCodingDaily":
            cell = aicd[record["modelId"]]
            row = next(item for item in cell["rows"] if item["leaf80"] == cell["value"] and item["tested"] == record["tested"])
            if row["speed"] is None:
                dropped.append(record["modelId"])
                continue
            value = round(row["leaf80"] + row["speed"], 2)
            changed.append({"modelId": record["modelId"], "was80": record["value"], "speed": row["speed"], "now90": value})
            record = {**record, "value": value, "components": {
                "laravel": row["laravel"], "react": row["react"], "python": row["python"], "edge": row["edge"], "speed": row["speed"]}}
        records.append(record)
    if any(r["modelId"] == NOTE_MODEL and r["leaf"] == "livebench2Overall" for r in records):
        raise ValueError("the O227 record is already present")
    cell = livebench[NOTE_MODEL]
    records.append({
        "modelId": NOTE_MODEL, "leaf": "livebench2Overall", "value": cell["siteNoteOverallAtMax"], "sourceLabel": "notes.json (Claude Fable 5.2, max)",
        "effort": "max", "provenance": "siteNote", "url": "https://livebench.ai/data/20261106/notes.json",
        "locator": f"{PARTY}/coverage-2026-12-03.json benchmarks[key=livebench2-overall].coverage[{NOTE_MODEL}].siteNoteOverallAtMax",
        "note": ("O227: LiveBench's notes.json states 84.2 Overall for the max-effort run (84.9 at xhigh); the release table has no row "
                 "and no category scores for it, so this is a site note, flagged "site-note leaf" in the ranking tables' Flags column and marked in leaf tables. Its sampling SD reads the Overall "
                 "in every category (E361)."),
    })
    document["records"] = records
    source = document["sources"]["aiCodingDaily"]
    source["benchmark"] = ("AI Coding Daily LLM Coding Leaderboard (Laravel quality + React-TS quality + Python quality + edge-case testing "
                           "+ Improve-Speed, max 90; O228)")
    source["metric"] = ("judged points out of 90: the four quality columns (80) and the 10-point Improve-Speed column the board added by "
                        "2026-12-03 (O228); the 10-point bug-finding column and the consistency penalty are excluded (bug finding overlaps Bug Hunt, O215)")
    source["unit"] = "points of 90"
    source["sampling"] = {"kind": "tasks", "tasks": 8,
                          "unit": "graded projects (Laravel, React-TS, Python, 4 edge-case projects and Improve-Speed)"}
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"aicdChanged": len(changed), "aicdDropped": dropped, "livebenchNote": NOTE_MODEL}, indent=1))


if __name__ == "__main__":
    main()
