"""E4c release (v3.13.0): plan registry and release-record gates.

TDD for the E4c apply script (research/2026-12-17-ember-1-1-admission/e4c/apply_plan_registry.py):
the December all-provider search entry, the typed change records, Tencent's listed plans and
seller, GPT-6.3 Astra's O45 routes, the O236 token, and the E170 price-review record.
"""
from __future__ import annotations

import json
from pathlib import Path

import pytest

from valuerank import value_v3 as v
from valuerank.paths import ROOT


def _routes():
    return json.loads((ROOT / "data/plan_cost_routes.json").read_text())


def _reports():
    return json.loads((ROOT / "data/plan_reports.json").read_text())


def _splits(routes):
    return routes["evidencePolicy"]["reportEligibilityProfile"]["partitionSplits"]


def test_all_provider_december_entry_names_tencent_and_every_cohort_family():
    routes = _routes()
    entry = max(
        (e for e in routes["evidencePolicy"]["searchLog"] if e.get("searchedOn") == "2026-12-17"),
        key=lambda e: 0 if e.get("targetedCells") else 1,
    )
    assert not entry.get("targetedCells") and not entry.get("singleProvider") and not entry.get("freshnessCheck")
    assert v.staged(entry) and v.all_provider(entry)
    assert set(entry["providers"]) == {"Anthropic", "OpenAI", "Google", "Meta", "Tencent"}
    for model in ["Claude Fable 5.2", "Claude Haiku 5.5", "Claude Opus 5.5", "GPT-6 Luna",
                  "GPT-6.1 Terra", "GPT-6.1 Sol", "GPT-6.2 Sol", "GPT-6.2 Astra", "GPT-6.3 Astra",
                  "Gemini 4 Neon", "Gemini 4 Carbon", "Muse Ember 1.1", "Muse Ember", "Tencent Hy4 Flash"]:
        assert model in entry["models"], model
    stages = tuple(s.get("stage") for s in entry["stages"])
    assert stages == v.required_stages("2026-12-17")
    assert all(s.get("record") and s.get("outcome") for s in entry["stages"])
    # Stage 1 ran as the Mac WebSearch supplement in extended mode for every provider (orchestrator fact).
    assert "WebSearch supplement" in entry["stages"][0].get("outcome", "")


def test_window_search_cutoff_and_asof_follow_e213_e218():
    routes = _routes()
    ep = routes["evidencePolicy"]
    assert ep["reportingWindow"] == {"start": "2026-11-17", "end": "2026-12-17"}
    assert ep["searchCutoff"] == "2026-12-17"
    assert routes["asOf"] == "2026-12-17"


def test_muse_code_targeted_search_is_recorded():
    entry = [e for e in _routes()["evidencePolicy"]["searchLog"]
             if e.get("searchedOn") == "2026-12-12" and e.get("targetedCells")]
    assert len(entry) == 1
    assert entry[0].get("record", "").startswith("research/2026-12-12-muse-code-four-stage/")


def test_tencent_listed_plans_and_seller():
    listed = _reports()["listedPlans"]
    assert listed["Token Plan Personal Lite"] == 7
    assert listed["Token Plan Personal Standard"] == 17
    assert listed["Token Plan Personal Pro"] == 51
    assert listed["Token Plan Personal Max"] == 103
    assert v.PLAN_SELLER.get("Token Plan") == "Tencent"
    assert v.plan_seller("Token Plan Personal Lite") == "Tencent"


def test_gpt63_astra_o45_routes_cover_every_effort_with_lower_of_multiples():
    routes = _routes()
    by_plan = {}
    for plan in ["ChatGPT Plus", "ChatGPT Pro 100", "ChatGPT Pro 200", "ChatGPT Pro 500"]:
        measured = [r for r in routes["routes"] if r["plan"] == plan
                    and r["valueMultipleKind"] == "controlled_account_workload_projection"
                    and r.get("sourceEvidenceId") == "semianalysis"]
        lowest = min(measured, key=lambda r: (r["valueMultiple"], r["id"]))
        by_plan[plan] = (lowest["id"], lowest["valueMultiple"])
    for cid in ["gpt-6.3-astra", "gpt-6.3-astra-medium", "gpt-6.3-astra-high",
                "gpt-6.3-astra-xhigh", "gpt-6.3-astra-persistent"]:
        for plan, (donor, multiple) in by_plan.items():
            matches = [r for r in routes["routes"] if r["plan"] == plan and r["modelIds"] == [cid]]
            assert len(matches) == 1, (cid, plan)
            r = matches[0]
            assert r["donorRouteId"] == donor and r["valueMultiple"] == multiple
            assert r["donorRule"] == "lower-of"
            assert "user assumption" in r["notes"]


def test_typed_change_records_registered():
    routes = _routes()
    splits = _splits(routes)
    def find(provider, date, type_):
        return [s for s in splits if s["provider"] == provider and s["date"] == date and s["type"] == type_]
    # OpenAI GPT-6.3 Astra limit (benign, model-scoped, factor 3)
    recs = [s for s in find("OpenAI", "2026-12-11", "limit") if s.get("modelIds") == ["gpt-6.3-astra"]]
    assert len(recs) == 1 and recs[0].get("direction") == "benign" and recs[0].get("announcedFactor") == 3.0
    # Anthropic purchased-credit expiry: credit, adverse, in force 2026-12-07
    recs = find("Anthropic", "2026-12-07", "credit")
    assert len(recs) == 1 and recs[0].get("direction") == "adverse"
    # E365 Meta video-creation metering-only note is logged, splits nothing
    recs = [s for s in splits if "video creation" in (s.get("basis") or "")]
    assert len(recs) == 1 and recs[0]["type"] == "metering"
    assert "E365" in recs[0]["basis"]
    # Google Carbon price record (unclear, not a split type price blocks? price IS blocking; direction unclear allowed)
    recs = find("Google", "2026-12-01", "price")
    assert len(recs) == 1
    # Tencent intl promo metering records present, typed metering
    recs = [s for s in splits if s["provider"] == "Tencent" and s["type"] == "metering"]
    assert len(recs) >= 2


def test_semianalysis_x_post_is_not_a_route():
    routes = _routes()
    assert not any(r.get("sourceModel") == "GPT-6.3 Astra" for r in routes["routes"])
    assert not any("52" == str(r.get("valueMultiple")) for r in routes["routes"]
                   if "gpt-6.3" in " ".join(r.get("modelIds") or []))


def test_new_reports_in_table_with_archives():
    reports = {r["id"]: r for r in _reports()["reports"]}
    for rid in ["aicodingdaily-plus-gpt63astra-wk", "slopsubs-a1-ember11-everyday-wk",
                "owner-ember11-power-wk", "apprehensive-ultra-fable52-wk"]:
        assert rid in reports, rid
        assert (reports[rid].get("archive") or {}).get("sha256"), rid
    # GPT-6.3 Astra Plus: exactly one firm eligible weekly observer, so no pair
    assert reports["aicodingdaily-plus-gpt63astra-wk"]["valueLower"] == 120.31
    assert reports["individualplus2011-plus-gpt63astra-table"].get("derived") is True


def test_o236_token_replaces_placeholder_in_code_and_data():
    for path in [ROOT / "valuerank/quality.py", ROOT / "valuerank/value_v3.py",
                 ROOT / "data/swe_tracks.json"]:
        text = path.read_text()
        assert "O2XX-AICD" not in text, path
        assert "O236" in text, path


def test_price_records_review_records_e4b_and_e170():
    doc = json.loads((ROOT / "data/price_records.json").read_text())
    assert doc["observedAt"].startswith("2026-12-17")
    # E366 (phase A): four in-force banded records replace the empty registry; the
    # E4b review still records that no superseded/promotional tariff is in force and
    # that Fable 5.2 (no provider-page long rates) stays unverified.
    assert {r["id"] for r in doc["records"]} == {
        "openai-gpt-6-luna-banded-2026-12-17", "openai-gpt-6-1-sol-banded-2026-12-17",
        "anthropic-claude-haiku-5-5-banded-2026-12-17", "meta-muse-ember-1-0-banded-2026-12-17"}
    assert all(r["kind"] == "banded" and r["tariffStatus"] == "in-force" for r in doc["records"])
    assert "E4b" in doc["review"] and "unverified" in doc["review"] and "E366" in doc["review"]
