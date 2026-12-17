"""E4a: corrections to E1's applied AA files that the scratch build proved necessary (idempotent).

Run after research/2026-12-17-ember-1-1-admission/aa/apply_aa.py:
    python3 research/2026-12-17-ember-1-1-admission/e4a/post_apply_fixups.py [--root DIR]

1. data/aa_reconciliation_inventory.json: the Gemini 4 Neon near rows (medium/high/xhigh, all gap 2 at this capture) name
   requiredFamilyModelId "gemini-4-neon" (xhigh). build_scores' E193/O51 rule ranks a near family's SMALLEST-GAP, then cheapest,
   near point as its primary configuration, which is now Gemini 4 Neon (medium) = gemini-4-neon-medium (gap 2, $1,865.54).
   (On 2026-12-03 xhigh had gap 0, so the old id was right.)
"""
from __future__ import annotations
import argparse, json
from pathlib import Path

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[3]))
    root = Path(ap.parse_args().root)
    path = root / "data/aa_reconciliation_inventory.json"
    doc = json.loads(path.read_text())
    near = doc["nearFrontierRows"]
    families = {}
    for row in near:
        families.setdefault(row["family"], []).append(row)
    changed = 0
    for family, rows in families.items():
        primary = min(rows, key=lambda r: (r["intelligenceGap"], r["totalCostUsd"], r["name"]))
        slug = primary["sourceUrl"].rsplit("/", 1)[-1]
        if family != "Gemini 4 Neon":
            continue
        for row in rows:
            if row["requiredFamilyModelId"] != slug:
                row["requiredFamilyModelId"] = slug
                changed += 1
    if changed:
        path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"changedRows": changed}))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
