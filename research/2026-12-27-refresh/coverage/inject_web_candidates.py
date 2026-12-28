"""WBS 3a: inject the recorded I28 web-search results into leaf-searches.json (deterministic).

    python3 -I research/2026-12-27-refresh/coverage/inject_web_candidates.py

The results file defaults to the committed web-search-results-2026-12-27.json beside this script
(an explicit path argument overrides it): the parsed per-query result lists from the 2026-12-27
Bing run (see i28-websearch-log.md): {query: [{title, url, snippet}, ...]}. Every result becomes a resolved
`reject` candidate in each search naming that query (builder candidates are kept; duplicates by
URL are skipped). Re-running on a fresh builder output with the same results file reproduces
leaf-searches.json byte-for-byte. No candidate registers: no publisher is in sourceRegistry[leaf].
"""
from __future__ import annotations

import json
import sys
import urllib.parse
from pathlib import Path

HERE = Path(__file__).resolve().parent
LABEL = {"bugHunt": "Bug Hunt Bench", "vulcanBench": "VulcanBench Frontier v4 (archived)",
         "livebench2Overall": "LiveBench 2.0 Overall (release 20261106)", "aiCodingDaily": "AI Coding Daily",
         "argoBench": "Argo-Bench v1.4.3 (TextQL)", "terminalBench": "Terminal-Bench 4.1",
         "frontierCode": "FrontierCode 2.0 (AA run)", "gdpPdf": "GDP.pdf (AA)",
         "automationBench": "AutomationBench-AA v1.5 (AA run)", "omniscience": "AA-Omniscience (AA run)",
         "hle": "HLE-Diamond (AA run)", "tbScience": "Terminal-Bench-Science (AA run)",
         "frontierPhysics": "FrontierPhysics (AA run)"}
FAM = {}  # filled from coverage-2026-12-27.json membership in main()
# The leaf's own board domain (the BOARD_SOURCE / AA_BOARD_URL hosts in build_coverage.py).
# A candidate on this domain is on the board's own pages, so the generic "publisher not
# registered" boilerplate would be false for it (WBS 3a round-1 fix 6); such candidates get a
# reason naming the board page, the exact configuration and the coverage cell instead.
BOARD_DOMAIN = {"bugHunt": {"bughunt.productcompass.pm"}, "vulcanBench": {"vulcanbench.com"},
                "livebench2Overall": {"livebench.ai"}, "aiCodingDaily": {"aicodingdaily.com"},
                "argoBench": {"argo-bench.com"}, "terminalBench": {"artificialanalysis.ai", "tbench.ai", "www.tbench.ai"},
                "frontierCode": {"artificialanalysis.ai"}, "gdpPdf": {"artificialanalysis.ai"},
                "automationBench": {"artificialanalysis.ai"}, "omniscience": {"artificialanalysis.ai"},
                "hle": {"artificialanalysis.ai"}, "tbScience": {"artificialanalysis.ai"},
                "frontierPhysics": {"artificialanalysis.ai"}}
LEAF_BOARD_KEY = {"bugHunt": "bug-hunt", "vulcanBench": "vulcan-bench", "livebench2Overall": "livebench2-overall",
                  "aiCodingDaily": "aicd", "argoBench": "argo-bench"}

def coverage_status(coverage: dict, model_id: str, leaf: str) -> str:
    if leaf in LEAF_BOARD_KEY:
        board = next(b for b in coverage["benchmarks"] if b["key"] == LEAF_BOARD_KEY[leaf])
        return board["coverage"][model_id].get("status") or "missing"
    aa = coverage.get("aaLeaves", {}).get(model_id, {})
    if leaf in aa.get("missing", []):
        return "missing"
    if aa.get("values", {}).get(leaf) is not None:
        return "present"
    return "missing"


def main() -> None:
    results_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("web-search-results-2026-12-27.json")
    res = json.loads(results_path.read_text())
    qnum = {q: i + 1 for i, q in enumerate(res)}
    coverage = json.loads((HERE / "coverage-2026-12-27.json").read_text())
    fam = {r["modelId"]: (r["displayName"].rsplit(" (", 1)[0], r["effort"]) for r in coverage["membership"]["perConfiguration"]}
    doc = json.loads((HERE / "leaf-searches.json").read_text())
    total = 0
    for s in doc["searches"]:
        family, effort = fam[s["modelId"]]
        existing = {c["url"] for c in s["openWeb"]["candidates"]}
        for q in s["openWeb"]["queries"]:
            for r in res.get(q, []):
                if r["url"] in existing:
                    continue
                host = urllib.parse.urlparse(r["url"]).netloc
                if host in BOARD_DOMAIN.get(s["leaf"], set()):
                    reason = (f"the board's own page; carries no exact-configuration value of this leaf "
                              f"for {family}, effort {effort} (coverage cell: {coverage_status(coverage, s['modelId'], s['leaf'])}). "
                              f"In this run: see i28-websearch-log.md Q{qnum[q]}. [Bing run, query Q{qnum[q]}, open-web-search.md]")
                else:
                    reason = (f"not a first-party publication of {LABEL[s['leaf']]} for the exact configuration ({family}, effort {effort}): "
                              f"a page from a publisher not registered for this leaf (vendor, aggregator, press or another benchmark), "
                              f"carrying no exact-configuration value of this leaf; a registry addition would be needed to count it (I28/E239). "
                              f"In this run: see i28-websearch-log.md Q{qnum[q]}. [Bing run, query Q{qnum[q]}, open-web-search.md]")
                s["openWeb"]["candidates"].append({
                    "url": r["url"], "publisher": host or "unknown",
                    "published": "not stated in the search result",
                    "reports": (r["title"] + " \u2014 " + r["snippet"])[:300],
                    "resolution": "reject",
                    "reason": reason,
                    "foundBy": "Bing web search (curl), owner's Mac, run 2026-12-27T08:46Z to 08:49Z",
                    "query": q})
                existing.add(r["url"])
                total += 1
    (HERE / "leaf-searches.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"injected": total, "resultsFile": str(results_path)}))


if __name__ == "__main__":
    main()
