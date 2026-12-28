"""WBS 3e (PLAN.md rev 50): compare expected_gate.json with valuation_gate.

Runs valuerank.value_v3.valuation_gate over every AA page in
research/2026-12-27-refresh/aa/aa-pages.json (captured 2026-12-26T23:04:25Z)
joined with data/price_records.json exactly as value_v3.assemble joins them
(record aaSlug == page slug, or page slug in record aaSlugs), and diffs the
outcome, applied record id and implied band tokens against expected_gate.json
(the intended result AFTER the 3e registration).

Carried stubs (WBS 2.1 / E370): assemble builds its pages map from every
snapshot entry's model.slug and calls valuation_gate for every configuration
with no exemption for carried pages, so this check gates them too. A carried
stub model carries no metrics/costs or displayed prices, so valuation_gate
returns "valuation basis unverified" (AA displays no complete price vector)
for each one. They are expected rows in expected_gate.json and are printed
below -- never silently excluded. The expected page count is derived from
aa-pages.json (all pages minus none; carried ones included as gated rows).

Usage: python3 -I research/2026-12-27-refresh/prices/check_gate.py
Exit 0 = green (every row matches), 1 = red (mismatches printed), 2 = setup error.
Reads only local files; executes no downloaded code.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT))

from valuerank import value_v3 as v  # noqa: E402

def main() -> int:
    expected = json.loads((HERE / "expected_gate.json").read_text(encoding="utf-8"))
    pages_doc = json.loads((ROOT / "research/2026-12-27-refresh/aa/aa-pages.json").read_text(encoding="utf-8"))
    registry = json.loads((ROOT / "data/price_records.json").read_text(encoding="utf-8"))
    records = registry["records"]
    captured_at = pages_doc["capturedAt"]

    # Mirror assemble: pages keyed by model slug for EVERY snapshot entry,
    # carried stubs included (their stub models are in the map too).
    pages = {}
    carried = []
    for entry in pages_doc["pages"]:
        model = entry.get("model")
        if model:
            pages[model["slug"]] = (entry["id"], model)
            if entry.get("carried"):
                carried.append(entry["id"])

    rows = expected["rows"]
    row_ids = [row["id"] for row in rows]
    page_ids = [page_id for page_id, _ in pages.values()]
    # Derived setup check: expected rows must cover exactly the pages in
    # aa-pages.json (carried included, since assemble gates them).
    if len(row_ids) != len(set(row_ids)) or set(row_ids) != set(page_ids):
        missing = sorted(set(page_ids) - set(row_ids))
        extra = sorted(set(row_ids) - set(page_ids))
        print(f"setup: expected_gate.json rows do not cover aa-pages.json pages "
              f"(expected derived from aa-pages.json: {len(page_ids)} pages, "
              f"{len(row_ids)} rows; missing={missing} extra={extra})")
        return 2

    mismatches = []
    for row in rows:
        slug = row["aaSlug"]
        if slug not in pages:
            mismatches.append(f"{row['id']}: no page for slug {slug}")
            continue
        page_id, page = pages[slug]
        if page_id != row["id"]:
            mismatches.append(f"{row['id']}: page id {page_id} != expected id")
        mine = [r for r in records if r.get("aaSlug") == slug or slug in r.get("aaSlugs", [])]
        gate = v.valuation_gate(page, mine, captured_at)
        applied_id = (gate.get("appliedRecord") or {}).get("id")
        if gate["outcome"] != row["expectedOutcome"]:
            mismatches.append(
                f"{row['id']}: outcome {gate['outcome']!r} != expected {row['expectedOutcome']!r}")
        if applied_id != row["appliedRecordId"]:
            mismatches.append(
                f"{row['id']}: appliedRecord {applied_id!r} != expected {row['appliedRecordId']!r}")
        if gate.get("impliedBandTokens") != row["impliedBandTokens"]:
            mismatches.append(
                f"{row['id']}: impliedBandTokens {gate.get('impliedBandTokens')!r} "
                f"!= expected {row['impliedBandTokens']!r}")

    unverified = []
    for row in rows:
        slug = row["aaSlug"]
        _, page = pages[slug]
        mine = [r for r in records if r.get("aaSlug") == slug or slug in r.get("aaSlugs", [])]
        if v.valuation_gate(page, mine, captured_at)["outcome"] == v.GATE_UNVERIFIED:
            unverified.append(row["id"])

    print(f"pages checked: {len(rows)} (capturedAt {captured_at})")
    print(f"carried stubs gated like every other page (assemble runs valuation_gate on them; "
          f"stub has no displayed prices so outcome is unverified): {carried}")
    print(f"registry observedAt: {registry.get('observedAt')}")
    print(f"valuation basis unverified ({len(unverified)}): {unverified}")
    if mismatches:
        print(f"RED: {len(mismatches)} mismatch(es) against expected_gate.json:")
        for line in mismatches:
            print(f"  - {line}")
        return 1
    print("GREEN: every row matches expected_gate.json (outcome, applied record, band tokens)")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
