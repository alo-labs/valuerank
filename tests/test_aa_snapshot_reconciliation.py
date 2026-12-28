"""Regression test for the FrontierPhysics stale-derivation defect (Advisor report §5.2, §5.5).

The pinned snapshot data/aa/aa_v432_snapshot.json was derived before "frontierphysics": 0.10 entered
INDEX_EVALUATION_WEIGHTS, so every stored frontierphysics row lacks costPerTask. Option B (read-time
derivation via basket.page_evaluations) leaves the pinned bytes untouched; this test pins that:
the file's sha256, exactly the nine registered slugs in each raw list, numeric derived costs, and
confirmed-complete reconciliation on every page with a raw list.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from valuerank import basket

ROOT = Path(__file__).resolve().parent.parent
SNAPSHOT = ROOT / "data" / "aa" / "aa_v432_snapshot.json"
PINNED_SHA256 = "7b42e37198b0399509526483e215d4f37eac47a51b1bcc050c496e006ce30d4a"
REGISTERED = set(basket.INDEX_EVALUATION_WEIGHTS)


def test_pinned_snapshot_bytes_are_unchanged():
    assert hashlib.sha256(SNAPSHOT.read_bytes()).hexdigest() == PINNED_SHA256


def test_snapshot_rederives_complete_within_tolerance_on_every_page_with_a_raw_list():
    pages = json.loads(SNAPSHOT.read_text())["pages"]
    with_raw = [p for p in pages
                if (((p.get("model") or {}).get("intelligenceIndexCostPerTask") or {}).get("evaluations"))]
    assert len(with_raw) == 36

    max_error = 0.0
    for entry in with_raw:
        model = entry["model"]
        raw = model["intelligenceIndexCostPerTask"]["evaluations"]
        raw_slugs = [item.get("slug") for item in raw]
        # Loud failure: an AA rename/addition names the slug here, not as a downstream O157.
        assert set(raw_slugs) == REGISTERED, f"{entry['id']}: raw slugs {sorted(raw_slugs)}"
        assert not [slug for slug in raw_slugs if slug not in REGISTERED], \
            f"{entry['id']}: unweighted raw slug(s)"
        derived = basket.page_evaluations(model)
        for row in derived:
            assert row["slug"] in REGISTERED
            assert isinstance(row.get("costPerTask"), (int, float)) and row["costPerTask"] > 0, \
                f"{entry['id']}: {row['slug']} has no numeric derived costPerTask"
        _components, reconciliation = basket.index_components(
            derived, (model.get("intelligenceIndexCost") or {}).get("total"))
        assert reconciliation["reconciled"] is True, f"{entry['id']}: {reconciliation}"
        assert all(item["completeness"] == basket.COMPLETE for item in _components.values())
        max_error = max(max_error, reconciliation["relativeError"])
    assert max_error <= 1e-3
