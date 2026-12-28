"""WBS 1.2b check: no page is reported missing a field it carries.

Reads aa-pages.json (the v5.1.1 capture, with the five carried stubs) and the regenerated
aa-leaves.json / missing-aa-leaves.md. For every configuration in aa-leaves.json, each leaf the
regenerated output reports missing must be genuinely absent under the 1.2b reader rule
(FrontierCode 2.0: frontiercode20 then frontierCode20, never bare frontiercode;
AutomationBench-AA: automationbenchPartialScore only; the other leaves: their single v5.1.1 field).
Also asserts the keys of each `leaves` record are exactly the regenerated leaf labels (no CritPt v2).

Exit 0 and print `missing-field check: OK ...` when no page is misreported; exit 1 otherwise.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import build_inputs  # noqa: E402  (leaf_field_value + LEAF_FIELD_FALLBACKS are the readers under check)

LEAF_LABELS = ["FrontierCode 2.0", "Terminal-Bench 4.x (AA run, 4.1)", "GDP.pdf", "AutomationBench-AA",
               "AA-Omniscience (accuracy)", "AA-Omniscience (hallucination rate)", "HLE-Diamond",
               "Terminal-Bench-Science", "FrontierPhysics", "AA-Omniscience (index = accuracy - hallucination rate)"]


def main() -> int:
    pages = {page["id"]: page["model"] for page in json.loads((HERE / "aa-pages.json").read_text())["pages"] if "model" in page}
    leaves_doc = json.loads((HERE / "aa-leaves.json").read_text())
    problems = []
    for cid, entry in leaves_doc.items():
        model = pages.get(cid)
        if model is None:
            problems.append(f"{cid}: in aa-leaves.json but not in aa-pages.json")
            continue
        reported_missing = set(entry.get("missingLeaves") or [])
        for label in LEAF_LABELS[:-1]:
            value = build_inputs.leaf_field_value(model, label)
            if label in reported_missing and value is not None:
                problems.append(f"{cid}: reported missing {label!r} but the page carries {value!r}")
            if label not in reported_missing and value is None and label not in entry.get("leaves", {}):
                problems.append(f"{cid}: {label!r} absent from leaves record")
        if set(entry.get("leaves", {})) != set(LEAF_LABELS):
            problems.append(f"{cid}: leaves keys {sorted(entry.get('leaves', {}))} != expected {sorted(LEAF_LABELS)}")
    if problems:
        print("missing-field check: FAIL")
        for problem in problems:
            print(f"  {problem}")
        return 1
    print(f"missing-field check: OK ({len(leaves_doc)} configurations, no page reported missing a field it carries)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
