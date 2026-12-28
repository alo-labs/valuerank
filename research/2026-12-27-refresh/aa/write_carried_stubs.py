"""WBS 2.1 (2026-12-27 refresh, E370): replace each `error` entry in aa-pages.json with a carried stub.

Run before apply_aa.py (which copies aa-pages.json verbatim to data/aa/aa_v432_snapshot.json):
    python3 research/2026-12-27-refresh/aa/write_carried_stubs.py

Each of the five carried ids (gpt-6.2-astra-xhigh, gpt-6.2-astra, gpt-6.1-sol, gpt-6.2-astra-medium,
gpt-6.2-astra-high: retained under O145, unplotted at the 2026-12-27 capture, their AA pages failed to
capture) gets exactly this stub, in place, preserving page order and the v5.1.1 document stamp:
    {"id", "url", "requestedName" (data/aa_mapping displayName), "carried": true,
     "capture": {"observedAt": <2026-12-17 capture instant>},
     "model": {"slug": <aaSlug>, "effort": {"slug": <aaVariant>}, "notes": []}}
No metrics, costs or other model keys: no 2026-12-17 metric or cost value enters the new state (E370).
`<aaSlug>`/`<aaVariant>` are the data/aa_mapping values, asserted equal to the Dec-17 page's
model.slug / model.effort.slug (identity checks in build_aa_metrics then pass).

Idempotent: a second run is byte-identical (the stub is rebuilt identically in place).
"""
from __future__ import annotations

import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent.parent
PAGES_PATH = HERE / "aa-pages.json"
MAPPING_PATH = ROOT / "data" / "aa_mapping.json"
PREV_PAGES_PATH = ROOT / "research/2026-12-17-ember-1-1-admission/aa/aa-pages.json"
CARRIED_IDS = ["gpt-6.2-astra-xhigh", "gpt-6.2-astra", "gpt-6.1-sol", "gpt-6.2-astra-medium", "gpt-6.2-astra-high"]


def build_stubs(document: dict, mapping: list, prev_document: dict) -> dict:
    """Return a copy of the aa-pages document with each carried `error` entry replaced by its stub."""
    by_mapping = {row["id"]: row for row in mapping}
    prev_pages = {page["id"]: page for page in prev_document.get("pages", [])}
    observed_at = prev_document["capturedAt"]
    result = {**document, "pages": [dict(page) for page in document["pages"]]}
    by_id = {page["id"]: page for page in result["pages"]}
    for model_id in CARRIED_IDS:
        page = by_id.get(model_id)
        if page is None:
            raise ValueError(f"{model_id}: carried id missing from aa-pages.json")
        row = by_mapping.get(model_id)
        prev = prev_pages.get(model_id)
        if row is None or prev is None or "model" not in prev:
            raise ValueError(f"{model_id}: no aa_mapping row or Dec-17 page to identify the stub")
        slug, variant = row["aaSlug"], row["aaVariant"]
        if slug != prev["model"].get("slug"):
            raise ValueError(f"{model_id}: aa_slug {slug!r} != Dec-17 model.slug {prev['model'].get('slug')!r}")
        if variant != (prev["model"].get("effort") or {}).get("slug"):
            raise ValueError(f"{model_id}: aa_variant {variant!r} != Dec-17 model.effort.slug "
                             f"{(prev['model'].get('effort') or {}).get('slug')!r}")
        stub = {"id": model_id, "url": page["url"], "requestedName": row["displayName"], "carried": True,
                "capture": {"observedAt": observed_at},
                "model": {"slug": slug, "effort": {"slug": variant}, "notes": []}}
        result["pages"][result["pages"].index(page)] = stub
    return result


def main() -> None:
    document = json.loads(PAGES_PATH.read_text())
    mapping = json.loads(MAPPING_PATH.read_text())
    prev_document = json.loads(PREV_PAGES_PATH.read_text())
    rebuilt = build_stubs(document, mapping, prev_document)
    PAGES_PATH.write_text(json.dumps(rebuilt, indent=2, ensure_ascii=False) + "\n")
    print(f"carried stubs: {len(CARRIED_IDS)} written to {PAGES_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
