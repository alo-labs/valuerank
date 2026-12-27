"""O153 (2026-11-01) / WBS 3d (2026-12-27 refresh): re-capture Cognition's FrontierCode 2.0 board and merge it into data/.

Copied from research/2026-12-03-recapture/build_cognition.py with ROOT recomputed for this depth (parents[3])
and pointed at the new dated files (ROOT parents[3] in the plan's depth reaches research/ from
third-party/cognition/, so parents[4] is the repo root here). Reads the fresh capture in third-party/cognition/ (data.json and the
reviewed cohort mapping) and writes data/cognition_frontiercode.json["v2_0"] (the board verbatim) and
["v2_0Map"] (cohort id -> Cognition model and effort, exact matches only), points leaf_evidence.json's
cognitionCapture at the new artifact, and writes the five O153 supplements for the carried stubs (E370).
Idempotent: a second run is byte-identical.
"""

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
CAPTURE = ROOT / "research/2026-12-27-refresh/third-party/cognition"
CARRIED = ["gpt-6.2-astra-xhigh", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-astra-medium", "gpt-6.2-astra-high"]
METRIC = "main new_score (percent; Cognition FrontierCode 2.0 board, exact model and effort)"


def supplement(model_id: str, board: dict, mapped: dict) -> dict:
    """One O153 supplement: the score read from the v2_0 board through v2_0Map at the exact model and effort."""

    raw = ((((board.get("data") or {}).get(mapped["model"]) or {}).get(mapped["effort"] or "na") or {}).get("main", {})).get("new_score")
    if raw is None:
        raise ValueError(f"{model_id}: no Cognition FrontierCode 2.0 row at {mapped['model']} ({mapped['effort']})")
    # D-units amendment (2026-12-27): FrontierCode's documented raw domain is fraction 0-1
    # (valuerank/quality.py LEAF_DOMAINS, E110 clip_audit, applied by leaf_evidence() to the raw
    # supplement value with no unit conversion), and every precedent fill uses fraction.
    # So the supplement carries Cognition's percent score / 100 as unit "fraction"; the
    # metric literal still names the board's percent score it derives from.
    percent = 100.0 * raw
    return {"modelId": model_id, "leaf": "frontierCode", "value": round(percent / 100, 4),
            "benchmarkVersion": "FrontierCode 2.0", "metric": METRIC,
            "publisher": "Cognition (FrontierCode's author)", "sourceType": "independent", "unit": "fraction",
            "url": "https://cognition.com/data/frontier-code-2.0/data.json"}


def main() -> None:
    raw = (CAPTURE / "frontier-code-2.0-data-2026-12-27.json").read_bytes()
    capture = json.loads((CAPTURE / "frontiercode-2.0-2026-12-27.json").read_text())
    exact = {item["configurationId"]: {"model": item["cognitionModel"], "effort": item["cognitionEffort"], "harness": item["cognitionHarness"],
                                       **({"caveat": item["caveat"]} if item.get("caveat") else {})}
             for item in capture["cohortMapping"]["configurations"] if item["status"] == "exact"}
    board = json.loads(raw)
    path = ROOT / "data/cognition_frontiercode.json"
    document = json.loads(path.read_text())
    document["v2_0"] = board
    document["v2_0Map"] = dict(sorted(exact.items()))
    path.write_text(json.dumps(document, indent=1, ensure_ascii=False) + "\n")
    path = ROOT / "data/leaf_evidence.json"
    evidence = json.loads(path.read_text())
    evidence["cognitionCapture"] = {"url": "https://cognition.com/data/frontier-code-2.0/data.json", "lastModified": capture["dataJsonLastModified"],
                                    "capturedOn": capture["capturedAt"][:10], "sha256": hashlib.sha256(raw).hexdigest(),
                                    "file": "data/cognition_frontiercode.json", "artifact": "research/2026-12-27-refresh/third-party/cognition/frontier-code-2.0-data-2026-12-27.json",
                                    "note": "O153: Cognition's FrontierCode 2.0 board gap-fills the leaf after AA's run (exact model and effort, v2_0Map) and feeds the AA-Cognition agreement diagnostic."}
    supplements = [entry for entry in evidence.get("supplements", []) if entry.get("modelId") not in CARRIED or entry.get("leaf") != "frontierCode"]
    for model_id in CARRIED:
        if model_id not in exact:
            raise ValueError(f"{model_id}: carried configuration has no exact row on Cognition's FrontierCode 2.0 board; no supplement written")
        supplements.append(supplement(model_id, board, exact[model_id]))
    evidence["supplements"] = supplements
    path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"exact": len(exact), "supplements": len(CARRIED)}))


if __name__ == "__main__":
    main()
