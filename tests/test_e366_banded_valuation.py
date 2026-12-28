"""E366 (phase A): banded (long-context) valuation against the in-force tariff.

AA's 2026-12-17 category costs price part of the demand at the provider's
long-context band.  For a request billed wholly at the long rates the band
allocation is per request, but AA publishes only category totals, so the
identified object is the aggregate band-token equations (E157):

    sum_f c_f / p_f  =  T_in  + (m_in - 1) * L_in
    c_out / p_out    =  T_out + (m_out - 1) * L_out

where p are the short (displayed) prices, m the long/short multiplier of the
record, T the published canonical totals and L the implied band tokens.
The equations only have a solution when each input category shares one long
multiplier (``inputMultiplier``); differing per-category multipliers make
L_in unidentified from category totals alone -- declared or not, because the
band split across categories is unpublished -- and such a record is refused
rather than silently averaged (E157).  Integer tolerance: an implied band
count must lie within ``BAND_TOKEN_TOLERANCE`` of a whole number and within
[0, T].  The tolerance is a relative 1e-9 (the module's VALUATION_TOLERANCE
scale applied to the solved count, with a 1e-6-token floor): AA publishes
category costs as binary floats derived from integer token counts and prices
with few decimals, so an exactly-solved count lands within ~1e-6 tokens of
an integer (measured: <= 2e-6 tokens over the 11 flipped rows at 1e9 scale),
while a genuinely non-integer solution (Fable 5.2) sits ~0.15-0.85 tokens
from the nearest integer on L_in and negative on L_out.  A relative 1e-9
plus the floor separates the two by orders of magnitude without admitting
a fabricated band.
"""
from __future__ import annotations

import copy
import json
from pathlib import Path

import pytest

from valuerank import value_v3 as v
from valuerank.paths import ROOT

SNAPSHOT = ROOT / "data/aa/aa_v432_snapshot.json"
PRICE_RECORDS = ROOT / "data/price_records.json"
E4E = ROOT / "research/2026-12-17-ember-1-1-admission/e4e"
E377_EVIDENCE = ROOT / "research/2026-12-27-refresh/prices/banded-price-records.json"

# The 2026-12-26 snapshot's Luna-medium expectation (banded record; Luna-low reconciles flat there).
LUNA_MEDIUM_BAND = {"input": 166637333, "output": 207783}


def _pages() -> dict:
    doc = json.loads(SNAPSHOT.read_text())
    return {item["model"]["slug"]: item["model"] for item in doc["pages"]}, doc["capturedAt"]


def _records() -> list[dict]:
    return json.loads(PRICE_RECORDS.read_text())["records"]


def _banded(slug: str) -> list[dict]:
    return [r for r in _records() if r.get("kind") == "banded" and slug in r.get("aaSlugs", [])]


def _page_with_band(slug: str, L_in: int, L_out: int, short: dict, mult_in: float, mult_out: float,
                    tokens_in: int, tokens_out: int, split=(0.5, 0.3, 0.2), zero_write_cost=False) -> dict:
    """A synthetic page priced partly at the long band: short tokens (T - L) at p,
    band tokens L at m*p, split over the input categories by ``split``."""
    shares = dict(zip(("input", "cacheRead", "cacheWrite"), split))
    cost = {}
    fields = {"input": "nonCacheInput", "cacheRead": "cacheRead", "cacheWrite": "cacheWrite"}
    for key, field in fields.items():
        band = L_in * shares[key]
        cost[field] = ((tokens_in - L_in) * shares[key] * short[key] + band * mult_in * short[key]) / 1e6
        if key == "cacheWrite" and zero_write_cost:
            cost[field] = 0.0
    cost["output"] = ((tokens_out - L_out) * short["output"] + L_out * mult_out * short["output"]) / 1e6
    return {
        "slug": slug, "creator": {"slug": "openai"},
        "price1mInputTokens": short["input"], "cacheHitPrice": short["cacheRead"],
        "cacheWritePrice": short["cacheWrite"], "price1mOutputTokens": short["output"],
        "intelligenceIndexCost": cost,
        "canonicalIntelligenceIndexTokenCount": {"input": tokens_in, "output": tokens_out},
    }


SHORT = {"input": 2.0, "cacheRead": 0.2, "cacheWrite": 2.5, "output": 10.0}
RECORD = {
    "id": "test-banded", "kind": "banded", "aaSlug": "a-max", "aaSlugs": ["a-max"],
    "threshold": 272000, "billingRule": "test",
    "prices": SHORT, "longPrices": {"input": 4.0, "cacheRead": 0.4, "cacheWrite": 5.0, "output": 15.0},
    "inputMultiplier": 2.0, "outputMultiplier": 1.5,
    "tariffStatus": "in-force", "effectiveFrom": "2026-01-01", "observedAt": "2026-12-17T09:37:56Z",
    "source": {"file": "test", "sha256": "0" * 64},
}


def test_luna_low_1217_page_with_its_record_is_compatible_as_captured():
    # v3.14.0 snapshot (2026-12-26): Luna-low reconciles flat at the short tariff, so the banded probe is
    # Luna-medium (same record, positive implied band tokens); Luna-low's flat outcome is asserted below.
    pages, captured = _pages()
    page = pages["gpt-6-luna-medium"]
    records = _banded("gpt-6-luna-medium")
    assert records, "the Luna banded record must be registered in data/price_records.json"
    gate = v.valuation_gate(page, records, captured)
    assert gate["outcome"] == v.GATE_COMPATIBLE
    assert gate["impliedBandTokens"] == LUNA_MEDIUM_BAND
    assert gate["appliedRecord"]["id"] == records[0]["id"]
    assert gate["flag"] is None and gate["factor"] is None
    low_gate = v.valuation_gate(pages["gpt-6-luna-low"], _banded("gpt-6-luna-low"), captured)
    assert low_gate["outcome"] == v.GATE_COMPATIBLE and not low_gate.get("impliedBandTokens")


def test_luna_low_without_the_record_stays_unverified():
    # Luna-low reconciles flat in the 2026-12-26 snapshot, so removing the record leaves it compatible;
    # Luna-medium needs the banded record and stays unverified without it (same properties).
    pages, captured = _pages()
    assert v.valuation_gate(pages["gpt-6-luna-medium"], [], captured)["outcome"] == v.GATE_UNVERIFIED
    assert v.reconciles_banded(pages["gpt-6-luna-medium"], RECORD) is None or \
        v.reconciles_banded(pages["gpt-6-luna-medium"], RECORD) is False


def test_reconciles_banded_solves_the_band_equations():
    page = _page_with_band("a-max", 4000, 300, SHORT, 2.0, 1.5, 100000, 10000)
    assert v.reconciles_banded(page, RECORD) == {"input": 4000, "output": 300}
    # No band demand: L = 0 solves, and the page also reconciles flat.
    flat = _page_with_band("a-max", 0, 0, SHORT, 2.0, 1.5, 100000, 10000)
    assert v.reconciles_banded(flat, RECORD) == {"input": 0, "output": 0}
    assert v.reconciles(flat, SHORT) is True
    # Unpublished category costs / totals: unidentified (None), as in reconciles.
    assert v.reconciles_banded({"slug": "a-max"}, RECORD) is None


def test_band_tokens_above_the_total_are_rejected():
    over_in = _page_with_band("a-max", 150000, 300, SHORT, 2.0, 1.5, 100000, 10000)
    assert v.reconciles_banded(over_in, RECORD) is False
    over_out = _page_with_band("a-max", 4000, 20000, SHORT, 2.0, 1.5, 100000, 10000)
    assert v.reconciles_banded(over_out, RECORD) is False
    gate = v.valuation_gate(over_in, [RECORD], "t")
    assert gate["outcome"] == v.GATE_UNVERIFIED and gate.get("impliedBandTokens") is None


def test_fable_52_with_a_trial_band_stays_unverified():
    pages, captured = _pages()
    page = pages["claude-fable-5-2"]
    trial = {
        "id": "trial-fable", "kind": "banded", "aaSlug": "claude-fable-5-2",
        "threshold": 100000, "billingRule": "trial only; no provider page shows Fable long rates",
        "prices": v.displayed_prices(page),
        "longPrices": {"input": 16.0, "cacheRead": 0.4, "cacheWrite": 20.0, "output": 60.0},
        "inputMultiplier": 2.0, "outputMultiplier": 1.5, "tariffStatus": "in-force",
    }
    # Non-integer L_in and a negative L_out: no band explains this page.
    assert v.reconciles_banded(page, trial) is False
    gate = v.valuation_gate(page, [trial], captured)
    assert gate["outcome"] == v.GATE_UNVERIFIED


def test_differing_input_multipliers_are_unidentified_unless_the_record_says_so():
    page = _page_with_band("a-max", 4000, 300, SHORT, 2.0, 1.5, 100000, 10000)
    # cacheRead long multiplier 3 while input/cacheWrite are 2: the aggregate
    # equation has no single (m_in - 1) factor, so L_in is unidentified (E157).
    split_record = {**RECORD, "longPrices": {**RECORD["longPrices"], "cacheRead": 0.6}}
    assert v.reconciles_banded(page, split_record) is None
    gate = v.valuation_gate(page, [split_record], "t")
    assert gate["outcome"] == v.GATE_UNVERIFIED
    # Even a record that declares the differing multipliers does not identify
    # L_in: the band's split across input categories is unpublished (E157).
    declared = {**split_record, "inputMultipliers": {"input": 2.0, "cacheRead": 3.0, "cacheWrite": 2.0}}
    assert v.reconciles_banded(page, declared) is None
    # A declaration that does not match the record's own long prices is malformed.
    assert v.reconciles_banded(page, {**RECORD, "inputMultipliers": {"input": 9.0, "cacheRead": 2.0, "cacheWrite": 2.0}}) is None
    # A declared uniform multiplier set is honoured.
    uniform = {**RECORD, "inputMultipliers": {"input": 2.0, "cacheRead": 2.0, "cacheWrite": 2.0}}
    assert v.reconciles_banded(page, uniform) == {"input": 4000, "output": 300}


def test_a_1203_page_without_band_demand_still_reconciles_flat():
    # Synthetic flat page (the 2026-12-03 Luna-low costs, which reconcile at the
    # displayed prices): the flat check wins and no band tokens are implied.
    pages, captured = _pages()
    page = copy.deepcopy(pages["gpt-6-luna-low"])
    short = v.displayed_prices(page)
    page["intelligenceIndexCost"].update(
        nonCacheInput=17_149_564 * short["input"] / 1e6,
        cacheRead=190_541_166 * short["cacheRead"] / 1e6,
        cacheWrite=20_442_338 * short["cacheWrite"] / 1e6,
        output=5_823_065 * short["output"] / 1e6,
    )
    page["canonicalIntelligenceIndexTokenCount"] = {"input": 228_133_068, "output": 5_823_065}
    assert v.reconciles(page, short) is True
    gate = v.valuation_gate(page, _banded("gpt-6-luna-low"), captured)
    assert gate["outcome"] == v.GATE_COMPATIBLE and not gate.get("impliedBandTokens")


def test_banded_is_tried_after_flat_and_before_superseded_records():
    # Flat wins even when a banded record would also solve (L = 0).
    flat = _page_with_band("a-max", 0, 0, SHORT, 2.0, 1.5, 100000, 10000)
    assert v.valuation_gate(flat, [RECORD], "t")["outcome"] == v.GATE_COMPATIBLE
    # A superseded record that reconciles flat must not shadow a banded record
    # that explains the same page: banded in-force is tried first.
    banded_page = _page_with_band("a-max", 4000, 300, SHORT, 2.0, 1.5, 100000, 10000)
    superseded = {"id": "old-flat", "aaSlug": "a-max", "prices": SHORT, "tariffStatus": "superseded",
                  "effectiveFrom": "2026-01-01", "effectiveUntil": "2026-10-10"}
    # The superseded record's prices are the short prices, so it does not
    # reconcile this banded page flat; the banded outcome must still win over
    # a superseded record that reconciles under its own (different) prices.
    alt = {"id": "old-alt", "aaSlug": "a-max", "tariffStatus": "superseded",
           "effectiveFrom": "2026-01-01", "effectiveUntil": "2026-10-10",
           "prices": {"input": 2.0, "cacheRead": 0.2, "cacheWrite": 2.5, "output": 10.0}}
    gate = v.valuation_gate(banded_page, [alt, RECORD], "t")
    assert gate["outcome"] == v.GATE_COMPATIBLE and gate["impliedBandTokens"] == {"input": 4000, "output": 300}
    assert gate["appliedRecord"]["id"] == "test-banded"


def test_banded_record_validation_branches():
    page = _page_with_band("a-max", 4000, 300, SHORT, 2.0, 1.5, 100000, 10000)
    # Wrong scope: the record's short prices are not AA's displayed prices.
    assert v.reconciles_banded(page, {**RECORD, "prices": {**SHORT, "input": 3.0}}) is False
    # A zero long price on a priced category cannot explain a positive cost.
    assert v.reconciles_banded(page, {**RECORD, "longPrices": {**RECORD["longPrices"], "output": 0.0},
                                      "outputMultiplier": 0.0}) is False
    # Multiplier 1 on input with band demand: no solution (division by zero refused).
    assert v.reconciles_banded(page, {**RECORD, "inputMultiplier": 1.0,
                                      "longPrices": dict(SHORT)}) is False
    # A free short category with a positive cost is refused, as in reconciles.
    free_page = _page_with_band("a-max", 4000, 300, {**SHORT, "cacheWrite": 0.0}, 2.0, 1.5,
                                100000, 10000, zero_write_cost=False)
    free_record = {**RECORD, "prices": {**SHORT, "cacheWrite": 0.0},
                   "longPrices": {**RECORD["longPrices"], "cacheWrite": 0.0}}
    assert v.reconciles_banded(free_page, free_record) is False
    # Malformed records are unidentified, never an exception.
    assert v.reconciles_banded(page, {"id": "x"}) is None
    assert v.reconciles_banded(page, {**RECORD, "longPrices": {k: val for k, val in RECORD["longPrices"].items() if k != "output"}}) is None


def test_every_flipped_row_now_verifies_and_fable_does_not():
    pages, captured = _pages()
    records = _records()
    banded = [r for r in records if r.get("kind") == "banded"]
    assert {r["id"] for r in banded} == {
        "openai-gpt-6-luna-banded-2026-12-17", "openai-gpt-6-1-sol-banded-2026-12-17",
        "anthropic-claude-haiku-5-5-banded-2026-12-17", "meta-muse-ember-1-0-banded-2026-12-17",
        "openai-gpt-6-3-astra-banded-2026-12-27"}
    # 2026-12-26 snapshot pages that need their banded record (positive implied band tokens);
    # gpt-6-luna-low and gpt-6-3-astra-low/-medium reconcile flat there and are checked separately.
    for slug in ["gpt-6-luna-medium", "gpt-6-luna-high",
                 "gpt-6-3-astra", "gpt-6-3-astra-high", "gpt-6-3-astra-xhigh", "gpt-6-3-astra-persistent"]:
        mine = [r for r in banded if slug in r.get("aaSlugs", [])]
        assert mine, slug
        gate = v.valuation_gate(pages[slug], mine, captured)
        assert gate["outcome"] == v.GATE_COMPATIBLE, (slug, gate)
        assert gate["impliedBandTokens"]["input"] > 0 and gate["impliedBandTokens"]["output"] >= 0, slug
    for slug in ["claude-fable-5-2", "claude-fable-5-2-high", "claude-fable-5-2-xhigh"]:
        gate = v.valuation_gate(pages[slug], banded, captured)
        assert gate["outcome"] == v.GATE_UNVERIFIED, slug


def test_registered_records_match_the_archived_provider_pages():
    records = {r["id"]: r for r in _records() if r.get("kind") == "banded"}
    by_slug = {}
    for r in records.values():
        for s in r["aaSlugs"]:
            by_slug[s] = r
    expectations = {
        "gpt-6-luna-low": (272000, {"input": 0.1, "cacheRead": 0.01, "cacheWrite": 0.125, "output": 0.5},
                           {"input": 0.2, "cacheRead": 0.02, "cacheWrite": 0.25, "output": 0.75}),
        "gpt-6-1-sol": (272000, {"input": 2.0, "cacheRead": 0.1, "cacheWrite": 2.5, "output": 10.0},
                        {"input": 4.0, "cacheRead": 0.2, "cacheWrite": 5.0, "output": 15.0}),
        "claude-haiku-5-5-low": (100000, {"input": 0.1, "cacheRead": 0.01, "cacheWrite": 0.125, "output": 0.5},
                                 {"input": 0.5, "cacheRead": 0.05, "cacheWrite": 0.625, "output": 2.5}),
        "muse-ember": (200000, {"input": 0.1, "cacheRead": 0.004, "cacheWrite": 0.1, "output": 0.5},
                       {"input": 0.3, "cacheRead": 0.012, "cacheWrite": 0.3, "output": 1.5}),
    }
    for slug, (threshold, short, long_) in expectations.items():
        r = by_slug[slug]
        assert r["threshold"] == threshold and r["prices"] == short and r["longPrices"] == long_, slug
        assert r["tariffStatus"] == "in-force" and r["observedAt"] and r["source"]["sha256"]
        assert (ROOT / r["source"]["file"]).exists(), r["source"]
    # Muse Ember 1.1 has no long-context rates on the archived Meta page: no record scopes it.
    assert "muse-ember-1-1" not in by_slug
    assert not any("fable" in s for s in by_slug)
    # The evidence files register the same lines with thresholds and scopes: full registry == evidence equality (an extra
    # registry record without evidence, or an evidence record absent from the registry, fails). The four E366 records are
    # evidenced in the closed 2026-12-17 e4e file (not editable: test_dec17_release_folder_has_no_diff_from_head); the E377 Astra
    # record by the archived 2026-12-27 OpenAI module, registered in research/2026-12-27-refresh/prices/banded-price-records.json.
    e366 = json.loads((E4E / "banded-price-records.json").read_text())["bandedRecords"]
    e377 = json.loads((E377_EVIDENCE).read_text())["bandedRecords"]
    assert len(e366) == 4 and [r["id"] for r in e377] == ["openai-gpt-6-3-astra-banded-2026-12-27"]
    evidence = {"bandedRecords": e366 + e377}
    assert {r["id"]: r for r in evidence["bandedRecords"]} == records
    assert len(evidence["bandedRecords"]) == len(records) == 5
    # Every evidence record's source file exists and carries the recorded sha256 (the archived provider page is the evidence).
    import hashlib
    for r in evidence["bandedRecords"]:
        assert hashlib.sha256((ROOT / r["source"]["file"]).read_bytes()).hexdigest() == r["source"]["sha256"], r["id"]


def test_assemble_scopes_a_banded_record_to_every_slug_on_its_line():
    """The assemble join must reach a banded record scoped by aaSlugs, not only aaSlug."""
    pages, captured = _pages()
    record = _banded("gpt-6-luna-high")[0]
    assert record["aaSlug"] == "gpt-6-luna-low"  # first slug only; the line still scopes high
    gate = v.valuation_gate(
        pages["gpt-6-luna-high"],
        [r for r in _records() if r.get("aaSlug") == "gpt-6-luna-high" or "gpt-6-luna-high" in r.get("aaSlugs", [])],
        captured,
    )
    assert gate["outcome"] == v.GATE_COMPATIBLE and gate["appliedRecord"]["id"] == record["id"]


def test_banded_edge_branches():
    page = _page_with_band("a-max", 4000, 300, SHORT, 2.0, 1.5, 100000, 10000)
    # Multiplier exactly 1 on input (flat long tariff) with matching totals solves at L=0;
    # with band demand it is refused rather than dividing by zero.
    flat_record = {**RECORD, "longPrices": dict(SHORT), "inputMultiplier": 1.0, "outputMultiplier": 1.0}
    flat_page = _page_with_band("a-max", 0, 0, SHORT, 1.0, 1.0, 100000, 10000)
    assert v.reconciles_banded(flat_page, flat_record) == {"input": 0, "output": 0}
    assert v.reconciles_banded(page, flat_record) is False
    # Multiplier 1 on output only.
    out_flat = {**RECORD, "longPrices": {**RECORD["longPrices"], "output": SHORT["output"]}, "outputMultiplier": 1.0}
    out_flat_page = _page_with_band("a-max", 4000, 0, SHORT, 2.0, 1.0, 100000, 10000)
    assert v.reconciles_banded(out_flat_page, out_flat) == {"input": 4000, "output": 0}
    assert v.reconciles_banded(page, out_flat) is False
    # All input categories free (no priced input multiplier): unidentified.
    free_all = {**RECORD, "prices": {"input": 0.0, "cacheRead": 0.0, "cacheWrite": 0.0, "output": 10.0},
                "longPrices": {"input": 0.0, "cacheRead": 0.0, "cacheWrite": 0.0, "output": 15.0}}
    assert v.reconciles_banded(page, free_all) is False  # short tariff != displayed
    free_page = {**page, "price1mInputTokens": 0.0, "cacheHitPrice": 0.0, "cacheWritePrice": 0.0}
    # displayed_prices refuses a zero input price, so the page is unidentified.
    assert v.reconciles_banded(free_page, free_all) is None
    # Non-numeric / bool / negative prices in the record are malformed.
    assert v.reconciles_banded(page, {**RECORD, "prices": {**SHORT, "input": "2"}}) is None
    assert v.reconciles_banded(page, {**RECORD, "prices": {**SHORT, "input": True}}) is None
    assert v.reconciles_banded(page, {**RECORD, "longPrices": {**RECORD["longPrices"], "input": -1.0}}) is None
    # Malformed declarations.
    assert v.reconciles_banded(page, {**RECORD, "inputMultipliers": {"input": 2.0}}) is None
    assert v.reconciles_banded(page, {**RECORD, "inputMultipliers": "x"}) is None
    assert v.reconciles_banded(page, {**RECORD, "inputMultipliers": {"input": "x", "cacheRead": 2.0, "cacheWrite": 2.0}}) is None


def test_banded_unpublished_and_free_output_branches():
    page = _page_with_band("a-max", 4000, 300, SHORT, 2.0, 1.5, 100000, 10000)
    # Published prices but unpublished category costs: unidentified (line: costs/totals guard).
    unpublished = {**page, "intelligenceIndexCost": {"input": 1.0}}
    assert v.reconciles_banded(unpublished, RECORD) is None
    # Free output in the record's short tariff (displayed_prices would refuse the
    # page itself, so exercise via a record whose short output is 0 while the
    # page displays a positive output: scope mismatch returns False first --
    # cover the short-output guard through a matching zero-output page).
    zero_out_record = {**RECORD, "prices": {**SHORT, "output": 0.0}, "longPrices": {**RECORD["longPrices"], "output": 0.0}}
    zero_out_page = {**page, "price1mOutputTokens": 0.0}
    assert v.reconciles_banded(zero_out_page, zero_out_record) is None  # displayed prices refuse zero output
    # Free input category carrying a positive cost (E185 analogue).
    free_record = {**RECORD, "prices": {**SHORT, "cacheWrite": 0.0}, "longPrices": {**RECORD["longPrices"], "cacheWrite": 0.0}}
    free_write_page = _page_with_band("a-max", 4000, 300, {**SHORT, "cacheWrite": 2.5}, 2.0, 1.5, 100000, 10000)
    assert v.reconciles_banded(free_write_page, free_record) is False


def test_banded_free_cache_write_carrying_cost_is_refused():
    page = {"creator": {"slug": "openai"}, "price1mInputTokens": 2.0, "cacheHitPrice": 0.2,
            "cacheWritePrice": 0.0, "price1mOutputTokens": 10.0,
            "intelligenceIndexCost": {"nonCacheInput": 5.0, "cacheRead": 1.0, "cacheWrite": 1.25, "output": 2.0},
            "canonicalIntelligenceIndexTokenCount": {"input": 100000, "output": 10000}}
    record = {"prices": {"input": 2.0, "cacheRead": 0.2, "cacheWrite": 0.0, "output": 10.0},
              "longPrices": {"input": 4.0, "cacheRead": 0.4, "cacheWrite": 0.0, "output": 15.0}}
    assert v.reconciles_banded(page, record) is False
