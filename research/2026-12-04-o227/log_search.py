"""O228 (v3.10.0): log the O36 search for the one cohort configuration whose AI Coding Daily row has no Improve-Speed score.

GPT-6.1 Sol (medium) keeps its 80-point row on the 2026-12-03 read, but the row (Codex CLI, tested 2026-11-13) was not
re-run for Improve-Speed, so the 90-point leaf has no value for it and it leaves the AI Coding Daily ranking (listed, not
ranked). The search entry reuses the 2026-12-03 capture; the open-web step is the one logged for the leaf's other searches.

    PYTHONPATH=. python3 research/2026-12-04-o227/log_search.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MODEL, LEAF = "gpt-6.1-sol-medium", "aiCodingDaily"


def main() -> None:
    path = ROOT / "data" / "leaf_evidence.json"
    document = json.loads(path.read_text())
    searches = document["searches"]
    if any(item["modelId"] == MODEL and item["leaf"] == LEAF for item in searches):
        raise ValueError("the O228 search entry is already present")
    template = max((item for item in searches if item["leaf"] == LEAF), key=lambda item: item["searchedOn"])
    searches.append({
        "modelId": MODEL, "leaf": LEAF, "searchedOn": "2026-12-03", "result": "not found", "searchKind": "O53 track leaf search",
        "sources": ["https://aicodingdaily.com/leaderboard, every row including hidden older models (last update December 1st, "
                    "2026, read 2026-12-03T04:55:23Z: research/2026-12-03-recapture/third-party/coverage-2026-12-03.json)"],
        "notes": "O228: the leaf is 90 points with Improve-Speed. GPT-6.1-Sol (Medium) [Codex CLI, 2026-11-13] has 80 quality "
                 "points (73.94) and no Improve-Speed score (one of the board's 7 rows without it), so it has no 90-point value; "
                 "nothing is imputed. No other GPT-6.1-Sol medium row exists.",
        "openWeb": template["openWeb"],
    })
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
