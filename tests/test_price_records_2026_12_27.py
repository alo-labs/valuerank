"""WBS 3e (2026-12-27 refresh): the E377 GPT-6.3 Astra banded record and clocks.

Asserts (brief item 5):
- data/price_records.json top-level observedAt is within 7 days of
  2026-12-28T00:00Z (the planned cutoff day, PLAN.md E374) and not after it;
- the new E377 banded record's band (threshold, short/long price vectors and
  multipliers) and its source page sha256 match the archive in
  research/2026-12-27-refresh/prices/ (manifest.json + the archived bytes);
- the record scopes exactly the six GPT-6.3 Astra AA slugs and verifies the
  four rows that fail flat (high/xhigh/max/persistent) while low/medium stay
  flat-compatible.
Written TDD-first for WBS 3e: red on the 2026-12-17 registry.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from valuerank import value_v3 as v
from valuerank.paths import ROOT

REGISTRY = ROOT / "data/price_records.json"
PRICES = ROOT / "research/2026-12-27-refresh/prices"
PAGES = ROOT / "research/2026-12-27-refresh/aa/aa-pages.json"
EXPECTED = PRICES / "expected_gate.json"
NEW_RECORD_ID = "openai-gpt-6-3-astra-banded-2026-12-27"
NEW_SLUGS = ["gpt-6-3-astra", "gpt-6-3-astra-low", "gpt-6-3-astra-medium",
             "gpt-6-3-astra-high", "gpt-6-3-astra-xhigh", "gpt-6-3-astra-persistent"]
SHORT = {"input": 8.0, "cacheRead": 0.4, "cacheWrite": 10.0, "output": 40.0}
LONG = {"input": 16.0, "cacheRead": 0.8, "cacheWrite": 20.0, "output": 60.0}
CUTOFF_DAY = datetime(2026, 12, 28, tzinfo=timezone.utc)


def _registry() -> dict:
    return json.loads(REGISTRY.read_text(encoding="utf-8"))


def _new_record() -> dict:
    found = [r for r in _registry()["records"] if r.get("id") == NEW_RECORD_ID]
    assert found, f"{NEW_RECORD_ID} must be registered in data/price_records.json (E377)"
    return found[0]


def _parse_instant(text: str) -> datetime:
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def test_price_records_observed_at_within_7_days_of_cutoff_day():
    observed = _registry()["observedAt"]
    instant = _parse_instant(observed)
    age_days = (CUTOFF_DAY - instant).total_seconds() / 86400
    assert 0 <= age_days <= 7, (
        f"price_records observedAt {observed} is {age_days:.2f} days before "
        f"{CUTOFF_DAY.strftime('%Y-%m-%dT%H:%M:%SZ')}; E216/3e require <= 7 days (value_v3 PRICE_RECORD_MAX_AGE_DAYS)")


def test_new_record_band_matches_archive():
    record = _new_record()
    assert record["kind"] == "banded"
    assert record["tariffStatus"] == "in-force"
    assert record["threshold"] == 272000
    assert record["prices"] == SHORT
    assert record["longPrices"] == LONG
    assert record["inputMultiplier"] == 2.0
    assert record["outputMultiplier"] == 1.5
    assert record["aaSlug"] == "gpt-6-3-astra"
    assert sorted(record["aaSlugs"]) == sorted(NEW_SLUGS)


def test_new_record_source_sha256_matches_archived_page():
    record = _new_record()
    source = record["source"]
    archived = ROOT / source["file"]
    assert archived.exists(), f"archived source page missing: {source['file']}"
    assert archived.is_relative_to(PRICES), "source page must be in the 2026-12-27 prices archive"
    digest = hashlib.sha256(archived.read_bytes()).hexdigest()
    assert digest == source["sha256"], (
        f"source sha256 {source['sha256']} != archived bytes {digest}")
    manifest = json.loads((PRICES / "manifest.json").read_text(encoding="utf-8"))
    by_file = {f["file"]: f for f in manifest["files"]}
    entry = by_file.get(archived.name)
    assert entry is not None, f"{archived.name} missing from the archive manifest.json"
    assert entry["sha256"] == source["sha256"]


def test_new_record_verifies_the_four_flat_failures():
    record = _new_record()
    pages_doc = json.loads(PAGES.read_text(encoding="utf-8"))
    pages = {e["model"]["slug"]: e["model"] for e in pages_doc["pages"] if e.get("model")}
    expected = {r["aaSlug"]: r for r in json.loads(EXPECTED.read_text(encoding="utf-8"))["rows"]}
    for slug in NEW_SLUGS:
        gate = v.valuation_gate(pages[slug], [record], pages_doc["capturedAt"])
        assert gate["outcome"] == v.GATE_COMPATIBLE, slug
        assert gate["impliedBandTokens"] == expected[slug]["impliedBandTokens"], slug
        if slug in ("gpt-6-3-astra-low", "gpt-6-3-astra-medium"):
            assert gate.get("appliedRecord") is None, slug  # flat wins; band solves at L=0
        else:
            assert gate["appliedRecord"]["id"] == NEW_RECORD_ID, slug
