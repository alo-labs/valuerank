"""Re-align data/swe_tracks.json with the 2026-12-03 board re-read (O223, O145): keep one record per exact cell of a
cohort configuration, point each locator at the 2026-12-03 capture, check its value there, and date each source.

    PYTHONPATH=. python3 research/2026-12-03-recapture/update_swe_tracks.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PARTY = "research/2026-12-03-recapture/third-party"
COVERAGE = json.loads((ROOT / PARTY / "coverage-2026-12-03.json").read_text())
VALS = json.loads((ROOT / PARTY / "vals-catalogue-2026-12-03.json").read_text())
COHORT = [item["id"] for item in json.loads((ROOT / "data/aa_mapping.json").read_text())]
VALS_BY_SLUG = {item["slug"]: item for item in VALS["benchmarks"]}
BOARD_BY_KEY = {item["key"]: item for item in COVERAGE["benchmarks"]}
LEAVES = {
    "vibeCode": ("vals-catalogue-2026-12-03.json", "slug", "vibe-code", VALS_BY_SLUG),
    "codeMigration": ("vals-catalogue-2026-12-03.json", "slug", "code-migration-v1-1", VALS_BY_SLUG),
    "livebench2Overall": ("coverage-2026-12-03.json", "key", "livebench2-overall", BOARD_BY_KEY),
    "aiCodingDaily": ("coverage-2026-12-03.json", "key", "aicd", BOARD_BY_KEY),
}


def main() -> None:
    path = ROOT / "data" / "swe_tracks.json"
    document = json.loads(path.read_text())
    previous = {(record["modelId"], record["leaf"]): record for record in document["records"]}
    records, changed = [], []
    for leaf, (file, field, key, boards) in LEAVES.items():
        board = boards[key]
        for model_id in COHORT:
            cell = board["coverage"].get(model_id)
            if not cell or cell["status"] != "exact":
                continue
            record = dict(previous.get((model_id, leaf)) or {})
            if not record:
                raise ValueError(f"{model_id}/{leaf}: a new exact cell needs its record written by hand")
            if record["value"] != cell["value"]:
                changed.append({"modelId": model_id, "leaf": leaf, "was": record["value"], "now": cell["value"]})
                record["value"] = cell["value"]
            if leaf == "aiCodingDaily":
                # The board re-dated rows it re-ran without changing their scores; the record carries the row's date.
                row = next(item for item in cell["rows"] if item["leaf80"] == cell["value"])
                record["tested"], record["harness"] = row["tested"], row["harness"]
            record["locator"] = f"{PARTY}/{file} benchmarks[{field}={key}].coverage[{model_id}]"
            records.append(record)
        source = document["sources"][leaf]
        source["capturedAt"] = board["readAt"]
        if leaf in ("vibeCode", "codeMigration"):
            source["updated"] = board["updated"]
        if leaf == "aiCodingDaily":
            source["updated"] = "2026-12-01"
            # 2026-12-03: the board added a 10-point Improve-Speed column (its total is now out of 100); the leaf keeps its
            # O215 definition, the four quality columns out of 80, and the new column is a stored diagnostic only.
            source["metric"] = ("judged points out of 80 (the 10-point bug-finding column, the 10-point Improve-Speed column the board "
                                "added by 2026-12-03 and the consistency penalty are excluded: bug finding overlaps Bug Hunt, O215)")  # the board's last changelog entry ("December 1st, 2026 (Added Step 5 Model)")
    dropped = sorted({f"{m}/{l}" for (m, l) in previous} - {f"{r['modelId']}/{r['leaf']}" for r in records})
    document["records"] = records
    document["capturedAt"] = max(source["capturedAt"] for source in document["sources"].values())
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"records": len(records), "changed": changed, "dropped": dropped}, indent=1))


if __name__ == "__main__":
    main()
