"""O230, O231 (v3.11.0): log the O36 search for every cohort configuration without a VulcanBench or Argo-Bench value.

The search is the 2026-12-04 benchmark research (Rigorous pass, research/2026-12-04-benchmark-candidates/: the full
VulcanBench board re-read by one rater and two verifiers, and Argo-Bench screened by the lead and re-checked blind by a
Pi agent from the board's data file on 2026-12-08), plus the 2026-12-08 captures in this folder. Nothing is imputed.

    PYTHONPATH=. python3 research/2026-12-08-adopt-vulcan-argo/log_search.py
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REL = "research/2026-12-08-adopt-vulcan-argo"
RUN = "research/2026-12-04-benchmark-candidates"
SEARCHED_ON = "2026-12-08"
LEAVES = {
    "vulcanBench": {
        "sources": [f"https://vulcanbench.com/leaderboard.html (Frontier v4, archived 2026-12-05, last updated 2026-11-24): every row of "
                    f"assets/data/swe-v4-board.csv, read 2026-12-08 ({REL}/vulcan/swe-v4-board.csv)",
                    f"{RUN}/results/latest/cells.json (VulcanBench B1-B31: one rater and two verifiers, 2026-12-04)"],
        "notes": {"gemini-4-carbon": "No Gemini 4 Carbon row at any effort on the v4 board (Gemini 4 Neon only); the v5 board publishes draft data at top effort only, not results.",
                  "muse-ember": "No Muse Ember row at any effort on the v4 board (Meta's only rows are Muse Wonder Full).",
                  "muse-ember-xhigh": "No Muse Ember row at any effort on the v4 board (Meta's only rows are Muse Wonder Full)."},
    },
    "argoBench": {
        "sources": [f"https://argo-bench.com/#leaderboard, All settings view (v1.4.3, data updated 2026-11-20): every row of the board's data chunk, "
                    f"read 2026-12-08 ({REL}/argo/rows.json)",
                    f"{RUN}/assess/screening-rigorous/argo-bench-AB.json and {RUN}/verify/coverage-pi/argo-bench-B.json (lead and blind Pi check agree on every cell)"],
        "notes": {},
    },
}
DEFAULT_NOTE = {
    "vulcanBench": "The v4 board has this model, but not at this effort; nothing is transferred across efforts (O36).",
    "argoBench": "Argo-Bench runs every model at low to extra high only (no max setting) and Gemini 4 Neon only up to high; this configuration has no row at its effort. Nothing is transferred across efforts (O36).",
}
OPEN_WEB = {
    "searchedOn": "2026-12-04",
    "record": f"{RUN}/report.md",
    "queries": [f"Benchmark-candidate research, Quick, Standard and Rigorous passes ({RUN}/: ledger.json, 718 rows from nine discovery angles)",
                f"Scope follow-up 2026-12-08 (Amendment 8): game-building and data-analysis boards screened, coverage re-checked blind by Pi agents ({RUN}/verify/coverage-pi/)"],
    "candidates": [],
}


def main() -> None:
    path = ROOT / "data" / "leaf_evidence.json"
    document = json.loads(path.read_text())
    searches = document["searches"]
    if any(item["leaf"] in LEAVES for item in searches):
        raise ValueError("the O230/O231 search entries are already present")
    have = {(r["modelId"], r["leaf"]) for r in json.loads((ROOT / "data" / "swe_tracks.json").read_text())["records"]}
    cohort = [entry["id"] for entry in json.loads((ROOT / "data" / "aa_mapping.json").read_text())]
    added = []
    for leaf, spec in LEAVES.items():
        for model in cohort:
            if (model, leaf) in have:
                continue
            searches.append({"modelId": model, "leaf": leaf, "searchedOn": SEARCHED_ON, "result": "not found",
                             "searchKind": "O230/O231 leaf search", "sources": spec["sources"],
                             "notes": spec["notes"].get(model, DEFAULT_NOTE[leaf]), "openWeb": OPEN_WEB})
            added.append((model, leaf))
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps(added))


if __name__ == "__main__":
    main()
