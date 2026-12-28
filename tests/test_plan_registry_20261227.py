"""WBS 4.3 (v3.14.0): the plan-registry apply for the 2026-12-27 refresh.

Red-first contract for research/2026-12-27-refresh/plan/apply_plan_registry.py
against PLAN.md item 4.3 (revision 50) and decisions E371, E372, E375, E378,
E379. Every test here must fail on the pre-apply registry for the behavioural
reason named in its docstring, and pass after the apply script runs.
"""

import copy
import importlib.util
import json
from datetime import date
from pathlib import Path

import pytest

from valuerank import plan_admission, plan_routes
from valuerank.site.evidence import route_grade
from valuerank import publication
from valuerank.value_v3 import cell_search_dates, check_freshness, configuration_family

ROOT = Path(__file__).resolve().parents[1]
PLAN = ROOT / "research/2026-12-27-refresh/plan"
BUILD_DAY = date(2026, 12, 28)  # planned build day, slipped from 2026-12-31 (PLAN 4.3 slip mechanism)
D = "2026-12-26"  # freshness entry searchedOn (plan-evidence day)

_spec = importlib.util.spec_from_file_location("apply_plan_registry", PLAN / "apply_plan_registry.py")
apply_plan_registry = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(apply_plan_registry)  # main() is guarded; import has no side effects

# E375 route-to-API-id map: every effort maps to its base API id.
API_MAP = {
    "opencode-go-claude-haiku-5-5-dollar-limit": "claude-haiku-5-5",
    "opencode-go-claude-haiku-5-5-high-dollar-limit": "claude-haiku-5-5",
    "opencode-go-claude-haiku-5-5-low-dollar-limit": "claude-haiku-5-5",
    "opencode-go-claude-haiku-5-5-max-dollar-limit": "claude-haiku-5-5",
    "opencode-go-claude-haiku-5-5-medium-dollar-limit": "claude-haiku-5-5",
    "opencode-go-gpt-6-luna-dollar-limit": "gpt-6-luna",
    "opencode-go-gpt-6-luna-high-dollar-limit": "gpt-6-luna",
    "opencode-go-gpt-6-luna-low-dollar-limit": "gpt-6-luna",
    "opencode-go-gpt-6-luna-medium-dollar-limit": "gpt-6-luna",
    "opencode-go-gpt-6-luna-xhigh-dollar-limit": "gpt-6-luna",
    "opencode-go-mimo-v2-6-pro-dollar-limit": "mimo-v2.6-pro",
}
WOK_E = ["claude-pro-wokey-o235", "claude-max5x-wokey-o235", "claude-max20x-wokey-o235"]
CAUTION = "typed Anthropic limit record of 2026-12-21"
LABEL_ONLY_IDS = ["opencode-go-deepseek-flash-1214-relabel", "opencode-go-hy41-flash-o8-disposition"]
PROPOSE_FALSE_ID = "anthropic-fable-pro-credits-only-confirmed-2026-12-27"


def load_routes():
    return json.loads((ROOT / "data/plan_cost_routes.json").read_text())


def load_reports_doc():
    return json.loads((ROOT / "data/plan_reports.json").read_text())


def by_id(doc):
    return {r["id"]: r for r in doc["routes"]}


def widened_policy(doc):
    """The 4.3 dates: reporting window ending on the build day (E374/E213)."""
    pol = copy.deepcopy(doc["evidencePolicy"])
    pol["reportingWindow"] = {"start": "2026-11-28", "end": "2026-12-28"}
    return pol


def families():
    mapping = json.loads((ROOT / "data/aa_mapping.json").read_text())
    return {item["id"]: configuration_family(item) for item in mapping}, mapping


def api_go():
    api = json.loads((PLAN / "freshness/archive/opencode-go-v1-models.json").read_text())
    return {m["id"]: m["go"]["monthly_usage"]["go"] for m in api["data"]
            if m.get("go") and (m["go"].get("monthly_usage") or {}).get("go") is not None}


def strings_of(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from strings_of(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from strings_of(value)


def wokey_rule_set(doc):
    ids = {r["id"] for r in doc["routes"] if r["id"] in WOK_E}
    assert ids == set(WOK_E)
    rule = set(ids)
    for route in doc["routes"]:
        if route.get("donorRouteId") in ids:
            rule.add(route["id"])
    return rule


# --- search log entries (4.3 writes) ---

def test_anthropic56_entry_written_without_freshness_strings():
    """RED: the targeted Claude 5.6 entry is absent today; after apply it has
    targetedCells true and no freshnessCheck/changesFound string (requirement e)."""
    doc = load_routes()
    entry = next((e for e in doc["evidencePolicy"]["searchLog"]
                  if e.get("providers") == ["Anthropic"] and "Claude Opus 5.6" in (e.get("models") or [])), None)
    assert entry is not None, "no Anthropic Claude 5.6 search-log entry"
    assert entry.get("targetedCells") is True
    assert "freshnessCheck" not in entry
    assert "changesFound" not in entry  # stripped in the transform, source file untouched
    assert entry.get("searchedOn") == "2026-12-27"
    assert [s["stage"] for s in entry["stages"]] == [
        "plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research", "HyperResearch"]


def test_fable_haiku_staged_entry_cell_search_dates():
    """RED: no staged Fable/Haiku entry today; after apply cell_search_dates
    for its six cells equals the entry's searchedOn (4.3)."""
    doc = load_routes()
    entry = next((e for e in doc["evidencePolicy"]["searchLog"]
                  if "Claude Fable 5.2" in (e.get("models") or []) and "Claude Haiku 5.5" in (e.get("models") or [])
                  and e.get("searchedOn") == "2026-12-27"), None)
    assert entry is not None, "no 2026-12-27 Fable/Haiku staged entry"
    assert entry.get("targetedCells") is True and "freshnessCheck" not in entry
    reports = load_reports_doc()
    dates = cell_search_dates(doc["evidencePolicy"], reports["listedPlans"])
    for model in ("Claude Fable 5.2", "Claude Haiku 5.5"):
        for plan in ("Claude Pro", "Claude Max 5x", "Claude Max 20x"):
            assert dates.get((model, plan)) == entry["searchedOn"], (model, plan)


def test_kimi_and_opencode_staged_entries():
    """RED: neither staged entry exists today (E375 owed searches)."""
    doc = load_routes()
    log = doc["evidencePolicy"]["searchLog"]
    kimi = [e for e in log if e.get("providers") == ["Kimi"] and e.get("searchedOn") == "2026-12-27"]
    oc = [e for e in log if e.get("providers") == ["OpenCode Go (O198)"] and e.get("searchedOn") == "2026-12-27"]
    assert len(kimi) == 1 and len(oc) == 1
    for entry in (kimi[0], oc[0]):
        assert entry.get("targetedCells") is True and not entry.get("singleProvider")
        assert [s["stage"] for s in entry["stages"]] == [
            "plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research", "HyperResearch"]


def test_freshness_entry_shape_and_dates():
    """RED: no 2026-12-26 freshnessCheck entry today. After apply: unstaged,
    changesFound is the E375 list of dicts, searchCutoff/asOf = D, window the
    build-day window (requirements c, g)."""
    doc = load_routes()
    pol = doc["evidencePolicy"]
    entry = next((e for e in pol["searchLog"] if e.get("freshnessCheck") and e.get("searchedOn") == D), None)
    assert entry is not None, "no all-provider freshness entry of 2026-12-26"
    assert entry.get("stages") in (None, [])
    found = entry["changesFound"]
    assert isinstance(found, list) and found and all(isinstance(c, dict) for c in found)
    keys = {(c["provider"], c["type"], c["date"]) for c in found}
    assert keys == {
        ("Anthropic", "limit", "2026-12-21"),
        ("Anthropic", "reset", "2026-12-21"),
        ("Kimi", "limit", "2026-12-26"),
        ("OpenCode Go (O198)", "limit", "2026-12-26"),
    }
    # the two OpenCode Go limit records: Argon adverse, Kimi benign (E375)
    oc = [c for c in found if c["provider"] == "OpenCode Go (O198)"]
    assert len(oc) == 2
    recs = {json.dumps(c["record"], sort_keys=True) for c in oc}
    assert any('"gemini-4-argon"' in r and '"adverse"' in r for r in recs)
    assert any('"kimi-k3-1-pro"' in r and '"benign"' in r for r in recs)
    assert pol["searchCutoff"] == D and doc["asOf"] == D
    assert pol["reportingWindow"] == {"start": "2026-11-28", "end": "2026-12-28"}


def test_check_freshness_passes_and_fails_without_owed_entries():
    """RED: check_freshness raises today (no staged Anthropic entry on/after
    the check). After apply it passes; removing the Kimi or OpenCode staged
    entry, or predating the Anthropic one, makes it fail (E375)."""
    doc = load_routes()
    pol = doc["evidencePolicy"]
    check_freshness(pol, BUILD_DAY)
    entry = next(e for e in pol["searchLog"] if e.get("freshnessCheck") and e.get("searchedOn") == D)
    assert entry.get("stages") in (None, [])  # unstaged: not its own owed search, not the three-stage clock
    for provider in ("Kimi", "OpenCode Go (O198)"):
        reduced = copy.deepcopy(pol)
        reduced["searchLog"] = [e for e in reduced["searchLog"] if e.get("providers") != [provider]]
        with pytest.raises(ValueError, match="no three-stage search after it"):
            check_freshness(reduced, BUILD_DAY)
    predated = copy.deepcopy(pol)
    for e in predated["searchLog"]:
        if e.get("providers") == ["Anthropic"] and e.get("searchedOn") == "2026-12-27":
            e["searchedOn"] = "2026-12-20"
    with pytest.raises(ValueError, match="Anthropic change"):
        check_freshness(predated, BUILD_DAY)
    # searchCutoff still equals the freshness entry's searchedOn (single-provider entries present)
    assert pol["searchCutoff"] == D


def test_check_freshness_string_changesfound_guard():
    """RED: a string changesFound raises TypeError today (iterating a string
    yields characters). After the 4.3 guard it raises ValueError; legacy
    string entries (non-freshness) still pass (E375 guard test)."""
    stages = [{"stage": n, "record": "r", "outcome": "o"} for n in
              ("plain web search", "Claude's Deep Research", "Silver Bullet's Deep Research")]
    monthly = {"searchedOn": "2026-10-25", "providers": ["Anthropic"], "stages": stages}
    check = {"searchedOn": "2026-11-20", "freshnessCheck": True, "changesFound": "a limit changed"}
    with pytest.raises(ValueError):
        check_freshness({"searchLog": [monthly, check]}, date(2026, 11, 25))
    legacy = {"searchedOn": "2026-11-26", "providers": ["Anthropic"], "changesFound": "text", "stages": stages}
    assert check_freshness({"searchLog": [monthly, legacy]}, date(2026, 11, 25)) is not None
    # the registry's own legacy string entries pass the guard untouched
    doc = load_routes()
    legacy_days = [e["searchedOn"] for e in doc["evidencePolicy"]["searchLog"]
                   if isinstance(e.get("changesFound"), str)]
    assert {"2026-11-26", "2026-12-02", "2026-12-17"} <= set(legacy_days)


# --- typed records / partitionSplits ---

def test_profile_records_returns_every_new_typed_record():
    """RED: none of the E375 records (three Claude, Kimi, two OpenCode limit,
    Muse availability, Google Helium) is in partitionSplits today."""
    doc = load_routes()
    records = plan_admission.profile_records(doc["evidencePolicy"]["reportEligibilityProfile"])
    def has(provider, day, typ, **kw):
        return any(r.get("provider") == provider and r.get("date") == day and r.get("type") == typ
                   and all(r.get(k) == v for k, v in kw.items()) for r in records)
    assert has("Anthropic", "2026-12-21", "limit", direction="benign", meterFamily="Claude")
    assert has("Anthropic", "2026-12-21", "reset", meterFamily="Claude")
    assert has("Anthropic", "2026-12-21", "availability", meterFamily="Claude")
    assert has("Kimi", "2026-12-26", "limit", direction="benign")
    assert has("OpenCode", "2026-12-26", "limit", direction="adverse")
    assert has("OpenCode", "2026-12-26", "limit", direction="benign")
    assert has("OpenCode", "2026-12-16", "availability")
    assert has("Google", "2026-12-18", "availability")
    # exactly three Claude 2026-12-21 records, exactly the E375 OpenCode pair
    claude = [r for r in records if r.get("provider") == "Anthropic" and r.get("date") == "2026-12-21"]
    assert sorted(r["type"] for r in claude) == ["availability", "limit", "reset"]
    oc = [r for r in records if r.get("provider") == "OpenCode" and r.get("date") == "2026-12-26" and r.get("type") == "limit"]
    assert {tuple(r.get("modelIds") or ()) for r in oc} == {("gemini-4-argon",), ("kimi-k3-1-pro",)}
    # directions come from the registry grammar, never the lane's free text (E375)
    plan_admission.check_directions(records)
    splits = plan_admission.splitting(records)
    assert any(r["provider"] == "Kimi" and r["type"] == "limit" for r in splits)
    assert not any(r.get("date") == "2026-12-21" and r.get("type") == "availability" for r in splits)


def test_propose_to_registry_false_is_skipped_generically():
    """Requirement a. RED: the record is absent today for the wrong reason;
    the generic filter is unit-checked through the script's propose_ok on a
    synthetic twin of the lane record, and the named id appears in no registry list after apply."""
    lane = json.loads((PLAN / "anthropic-fable-haiku/reports.json").read_text())
    rec = next(r for r in lane["changeRecords"] if r["id"] == PROPOSE_FALSE_ID)
    assert rec.get("proposeToRegistry") is False
    doc = load_routes()
    text = json.dumps(doc["evidencePolicy"])
    assert PROPOSE_FALSE_ID not in text
    assert "anthropic-fable-pro-credits-only" not in text
    # generic: the script's own filter drops a record carrying the flag, and
    # keeps it once the flag is removed (unit check of propose_ok)
    twin = copy.deepcopy(rec)
    twin["id"] = "synthetic-propose-false"
    assert twin["proposeToRegistry"] is False
    assert apply_plan_registry.propose_ok(twin) is False
    del twin["proposeToRegistry"]
    assert apply_plan_registry.propose_ok(twin) is True


def test_label_only_records_omitted_from_partition_splits():
    """Requirement b. RED: the DeepSeek/Hy4.1 lane records carry only
    adoption/label fields plan_admission never reads; after apply neither id
    is in partitionSplits or changesFound (named explicitly)."""
    lane = json.loads((PLAN / "opencode-go/reports.json").read_text())
    for rid in LABEL_ONLY_IDS:
        rec = next(r for r in lane["changeRecords"] if r["id"] == rid)
        assert "adoption" in rec and "not a partitionSplit" in rec["adoption"]
    doc = load_routes()
    splits = doc["evidencePolicy"]["reportEligibilityProfile"]["partitionSplits"]
    fresh = next(e for e in doc["evidencePolicy"]["searchLog"] if e.get("freshnessCheck") and e.get("searchedOn") == D)
    for rid in LABEL_ONLY_IDS:
        assert not any(s.get("id") == rid for s in splits), rid
        assert not any(c["record"].get("id") == rid for c in fresh["changesFound"]), rid


def test_kimi_record_splits_every_kimi_plan():
    """RED: splitting() has no Kimi 2026-12-26 record today. After apply:
    applies() true for every distinct Kimi plan in plan_reports.json;
    kojimako stays partition 1 on Allegro, a synthetic 2026-12-27 report
    on the same plan gets partition 2 (O84, 4.3)."""
    doc = load_routes()
    records = plan_admission.profile_records(doc["evidencePolicy"]["reportEligibilityProfile"])
    splits = plan_admission.splitting(records)
    kimi = [r for r in splits if r["provider"] == "Kimi" and r["date"] == "2026-12-26"]
    assert len(kimi) == 1 and kimi[0].get("direction") == "benign"
    reports = load_reports_doc()
    plans = sorted({r["plan"] for r in reports["reports"] if r["provider"] == "Kimi"})
    assert plans
    for plan in plans:
        assert plan_admission.applies(kimi[0], {"provider": "Kimi", "plan": plan, "modelId": "kimi-k3-1-pro"})
    koj = next(r for r in reports["reports"] if r["id"] == "kojimako-allegro-5h-1025")
    assert plan_admission.partition(koj, splits) == 1
    synth = {**koj, "id": "synthetic-kimi-2026-12-27", "windowStart": "2026-12-27", "windowEnd": "2026-12-27",
             "reportDate": "2026-12-27"}
    assert plan_admission.partition(synth, splits) == 2


def test_opencode_records_flag_only_argon_and_kimi():
    """RED: no OpenCode limit records today. After apply, of all provider_
    dollar_limit routes only Argon and Kimi K3.1 Pro are flagged by the two
    records (E375); applies() reads provider OpenCode + plans [OpenCode Go]."""
    doc = load_routes()
    records = plan_admission.profile_records(doc["evidencePolicy"]["reportEligibilityProfile"])
    recs = [r for r in records if r.get("provider") == "OpenCode" and r.get("date") == "2026-12-26" and r.get("type") == "limit"]
    assert len(recs) == 2
    # E375: Argon narrowed to [OpenCode Go] (only Argon's Go limit changed;
    # applies() narrows by modelIds); the Kimi record keeps the lane's three Go plans
    argon = next(r for r in recs if r.get("modelIds") == ["gemini-4-argon"])
    kimi = next(r for r in recs if r.get("modelIds") == ["kimi-k3-1-pro"])
    assert argon.get("plans") == ["OpenCode Go"] and argon.get("direction") == "adverse"
    assert kimi.get("plans") == ["OpenCode Go", "OpenCode Go Plus", "OpenCode Go Teams"]
    assert kimi.get("direction") == "benign"
    flagged = {r["id"] for r in doc["routes"] if r.get("evidenceClass") == "provider_dollar_limit"
               and any(plan_admission.applies(rec, r) for rec in recs)}
    assert flagged == {"opencode-go-gemini-4-argon-dollar-limit", "opencode-go-kimi-k3-1-pro-dollar-limit"}


def test_semianalysis_change_dates_stand_with_new_records():
    """RED: passes today only vacuously; with the 2026-12-21 records present
    the SemiAnalysis routes keep their flags and Wokey/assumption routes
    carry none (4.3 pins this; run against the post-apply registry)."""
    doc = load_routes()
    records = plan_admission.profile_records(doc["evidencePolicy"]["reportEligibilityProfile"])
    assert any(r.get("date") == "2026-12-21" for r in records), "2026-12-21 records absent: test is vacuous"
    plan_admission.check_change_records(doc["routes"], records, BUILD_DAY)
    routes = by_id(doc)
    assert routes["claude-pro-opus55-semianalysis"]["changeDetectedOn"] == "2026-09-28"
    assert routes["claude-pro-opus55-semianalysis"]["blockingChangeOn"] == "2026-10-09"
    for rid in ("claude-max5x-opus55-semianalysis", "claude-max20x-opus55-semianalysis"):
        assert routes[rid]["changeDetectedOn"] == "2026-09-28"
        assert routes[rid]["blockingChangeOn"] == "2026-10-07"
    for rid in WOK_E:
        assert "changeDetectedOn" not in routes[rid] and "blockingChangeOn" not in routes[rid]


def test_semianalysis_reread_record():
    """RED: no 2026-12-26 reread today. After apply: the O130 record with the
    plan's full sha256, deduped on readOn+sha256 (4.3)."""
    doc = load_routes()
    rereads = doc["sourceEvidence"]["semianalysis"]["rereads"]
    hits = [r for r in rereads if r.get("readOn") == "2026-12-26"]
    assert len(hits) == 1
    assert hits[0]["sha256"] == "b3a07ebe7876a7ccd6ffc4d18b7e478b54f7bc7b3256c101ac9e8bdc79e474f0"
    assert hits[0]["file"] == "research/2026-12-27-refresh/plan/freshness/archive/semianalysis-anthropic-subscriptions-offer-5x.html"
    assert hits[0]["fetchedAt"] == "2026-12-26T23:45:56Z" and hits[0].get("result")


# --- routes: E371 Claude 5.6 ---

def test_e371_routes_exist_grade_assumption_and_cover_ids():
    """RED: no 5.6 routes today. After apply: 27 routes (9 ids x 3 plans),
    grade assumption, modelled on the Fable 5.1 Wokey template (E371)."""
    doc = load_routes()
    routes = by_id(doc)
    _, mapping = families()
    opus = sorted(i["id"] for i in mapping if i["id"] == "claude-opus-5-6" or i["id"].startswith("claude-opus-5-6-"))
    sonnet = sorted(i["id"] for i in mapping if i["id"] == "claude-sonnet-5-6" or i["id"].startswith("claude-sonnet-5-6-"))
    assert len(opus) == 5 and len(sonnet) == 4
    plan_slug = {"Claude Pro": "pro", "Claude Max 5x": "max5x", "Claude Max 20x": "max20x"}
    donor = {"Claude Pro": "claude-pro-wokey-o235", "Claude Max 5x": "claude-max5x-wokey-o235",
             "Claude Max 20x": "claude-max20x-wokey-o235"}
    template = routes["claude-max5x-claude-fable-5-1-common-wokey-assumption"]
    for cid in opus + sonnet:
        for plan, slug in plan_slug.items():
            rid = f"claude-{slug}-{cid}-common-wokey-assumption"
            assert rid in routes, rid
            route = routes[rid]
            assert route.get("modelIds") == [cid]
            assert route.get("plan") == plan
            assert route.get("donorRouteId") == donor[plan]
            assert route.get("valueMultipleKind") == "user_assumption"
            assert route.get("sourceEvidenceClass") == "owner_admitted_gateway_median"
            assert plan_routes.evidence_grade(route, cid) == "assumption"
            # field-for-field on the Fable 5.1 template (E371); the donor's own
            # per-plan figures (fee, multiple, window, URLs) come from that donor
            for field in ("numeratorKind", "allocationRegime", "confidence", "provisional"):
                assert route.get(field) == template.get(field), (rid, field)
            for field in ("planPriceUsd", "apiEquivalentUsd", "valueMultiple", "sourceEvidenceId",
                          "sourceUrl", "sourceUrls", "measurementWindow", "validFrom", "checkedOn",
                          "sourcePublicationDate"):
                assert route.get(field) == routes[donor[plan]].get(field), (rid, field)
    wokey = routes["claude-pro-claude-opus-5-common-opus55-assumption"]
    for cid in opus + sonnet:
        route = routes[f"claude-pro-{cid}-common-wokey-assumption"]
        assert route.get("valueMultiple") == wokey["valueMultiple"] == 44.4167


def test_e371_routes_selected_for_every_56_configuration():
    """RED: route_candidates finds no route for any 5.6 id today."""
    doc = load_routes()
    routes = doc["routes"]
    registry = list(routes)
    fam, _ = families()
    for cid, effort in [("claude-opus-5-6", "max"), ("claude-opus-5-6-xhigh", "xhigh"),
                        ("claude-sonnet-5-6", "max"), ("claude-sonnet-5-6-low", "low")]:
        cands = plan_routes.route_candidates(cid, effort, routes, BUILD_DAY, registry=registry, families=fam)
        selected = plan_routes.select_route(cands)
        assert selected is not None and selected["route"]["id"].endswith("-common-wokey-assumption"), cid


# --- routes: E372 Ember clones ---

def test_e372_clones_fields_and_grades():
    """RED: no Ember high/xhigh clones today. Fields per E372: no sameModel,
    no report-pair identity fields, donor multiple 10.92 / $546, own labels
    and notes; both graders return assumption."""
    doc = load_routes()
    routes = by_id(doc)
    donor = routes["muse-code-power-muse-ember-1-1-owner-reading"]
    for effort, cid in (("high", "muse-ember-1-1-high"), ("xhigh", "muse-ember-1-1-xhigh")):
        rid = f"muse-code-power-{cid}-assumption"
        assert rid in routes, rid
        route = routes[rid]
        assert route.get("modelIds") == [cid]
        assert route.get("donorRouteId") == donor["id"]
        assert route.get("valueMultipleKind") == "user_assumption"
        assert route.get("evidenceClass") == "user_assumption"
        assert route.get("sourceEvidenceClass") == "owner_measurement"
        assert route.get("valueMultiple") == 10.92 == donor["valueMultipleLower"]
        assert route.get("apiEquivalentUsd") == 546
        assert route.get("planPriceUsd") == 50
        assert "sameModelAcrossEfforts" not in route
        for gone in ("ownerMeasurementReportPair", "independentReports", "measurementWindow",
                     "identification", "valueMultipleLower", "valueMultipleUpper", "measurementCapacityStatus"):
            assert gone not in route, (rid, gone)
        label = route.get("planLabel") or ""
        for needle in ("Muse Code Power", "$50", "Muse Ember 1.1", effort, "labelled assumption", donor["id"]):
            assert needle in label, (rid, needle, label)
        assert "owner measurement" not in label and "report pair" not in label
        assert plan_routes.evidence_grade(route, cid) == "assumption"
        assert route_grade(route.get("evidenceClass"), route.get("sameModelAcrossEfforts", False), route) == "assumption"
        assert publication.plan_evidence_label(route) == "Provisional assumption"
        notes = route.get("notes") or ""
        assert "not an owner assumption" not in notes
        assert "counts as an admitted concordant report pair" not in notes
        assert notes != donor["notes"]
        assert donor["id"] in notes and "10.92" in notes
        assert route.get("numeratorKind") == donor.get("numeratorKind")
        assert route.get("allocationRegime") == donor.get("allocationRegime")
        assert route.get("sourceEvidenceId") == donor.get("sourceEvidenceId")
        # every other donor field copied
        for field in ("validFrom", "checkedOn", "sourcePublicationDate", "sourceUrl", "confidence", "provisional"):
            assert route.get(field) == donor.get(field), (rid, field)
    plan_routes.check_same_model_routes(doc, families()[0])


def test_astra_low_routes():
    """RED: no gpt-6.3-astra-low routes today. After apply: four routes
    copied field-for-field from sibling effort routes, notes rewritten,
    checkedOn = apply day (D), planLabel unchanged (4.3)."""
    doc = load_routes()
    routes = by_id(doc)
    for plan, slug in (("ChatGPT Plus", "plus"), ("ChatGPT Pro 100", "pro100"),
                       ("ChatGPT Pro 200", "pro200"), ("ChatGPT Pro 500", "pro500")):
        rid = f"chatgpt-{slug}-gpt-6.3-astra-low-common-gpt-assumption"
        assert rid in routes, rid
        route = routes[rid]
        sibling = routes[f"chatgpt-{slug}-gpt-6.3-astra-common-gpt-assumption"]
        assert route.get("modelIds") == ["gpt-6.3-astra-low"]
        assert route.get("checkedOn") == D
        assert route.get("planLabel") == sibling.get("planLabel")
        assert route.get("donorRouteId") == sibling.get("donorRouteId")
        assert route.get("valueMultiple") == sibling.get("valueMultiple")
        notes = route.get("notes") or ""
        assert "gpt-6.3-astra-low" in notes
        for other in ("gpt-6.3-astra-medium", "gpt-6.3-astra-high", "gpt-6.3-astra-xhigh", "gpt-6.3-astra-persistent"):
            assert other not in notes
        assert "gpt-6.3-astra," not in notes.replace("gpt-6.3-astra-low", "")


def test_astra_low_selected_on_each_chatgpt_plan():
    """RED: no candidate for gpt-6.3-astra-low today (report_covers matches
    assumption routes by exact id)."""
    doc = load_routes()
    fam, _ = families()
    for plan_slug in ("plus", "pro100", "pro200", "pro500"):
        cands = plan_routes.route_candidates("gpt-6.3-astra-low", "low", doc["routes"], BUILD_DAY,
                                             registry=doc["routes"], families=fam)
        ids = {c["route"]["id"] for c in cands}
        assert f"chatgpt-{plan_slug}-gpt-6.3-astra-low-common-gpt-assumption" in ids


# --- E375 Go route updates ---

def test_go_limits_equal_api_values():
    """RED: Argon publishes $30 and Kimi $15 today; every provider_
    dollar_limit route (DeepSeek 1017 excluded by name) must equal the
    archived API go value through the map (E375)."""
    doc = load_routes()
    routes = by_id(doc)
    go = api_go()
    assert go["gemini-4-argon"] == 15 and go["kimi-k3.1-pro"] == 60 and go["muse-ember-1.1"] == 60
    for rid, api_id in API_MAP.items():
        assert routes[rid]["monthlyLimitUsd"] == go[api_id], rid
    argon = routes["opencode-go-gemini-4-argon-dollar-limit"]
    assert argon["monthlyLimitUsd"] == 15 and argon["apiEquivalentUsd"] == 15 and argon["valueMultiple"] == 1.5
    kimi = routes["opencode-go-kimi-k3-1-pro-dollar-limit"]
    assert kimi["monthlyLimitUsd"] == 60 and kimi["apiEquivalentUsd"] == 60 and kimi["valueMultiple"] == 6.0
    # closed world: no provider_dollar_limit route outside the map + named exclusions
    known = set(API_MAP) | {"opencode-go-gemini-4-argon-dollar-limit", "opencode-go-kimi-k3-1-pro-dollar-limit",
                            "opencode-go-deepseek-v4-1-flash-1017-dollar-limit",
                            "opencode-go-muse-ember-1-1-dollar-limit", "opencode-go-muse-ember-1-1-high-dollar-limit",
                            "opencode-go-muse-ember-1-1-xhigh-dollar-limit"}
    live = {r["id"] for r in doc["routes"] if r.get("evidenceClass") == "provider_dollar_limit"}
    assert live <= known, live - known
    assert set(API_MAP) <= live


def test_argon_route_rewritten_clean():
    """RED: $30 / 3.0 / 2026-11-30 text is live today. After apply: 1.5,
    fresh at the build day, label not denied, no stale derivation anywhere,
    no change flags, capturedOn/source pointed at the API archive (E375)."""
    doc = load_routes()
    route = by_id(doc)["opencode-go-gemini-4-argon-dollar-limit"]
    assert route["valueMultiple"] == 1.5
    text = "\n".join(strings_of(route))
    # E375, word for word: no "$30", 3x/3.0 derivation or "2026-11-30" text in
    # any string field of the route (no carve-out for re-capture history).
    assert "$30" not in text and "50% off" not in text and "2026-11-30" not in text
    assert "= 3x" not in text and "3.0x" not in text
    assert "changeDetectedOn" not in route and "blockingChangeOn" not in route
    assert route.get("capturedOn") == D and route.get("checkedOn") == D and route.get("sourcePublicationDate") == D
    assert "opencode-go-v1-models.json" in (route.get("sourceReference") or "")
    assert "9dc48a5eecb8b390812eeb168187479278c040de25feb2f22d3025a8fbc810cd" in (route.get("sourceReference") or "")
    assert plan_routes.expiry_status(route, BUILD_DAY, {r["id"]: r for r in doc["routes"]}) == "fresh"
    cands = plan_routes.route_candidates("gemini-4-argon", None, doc["routes"], BUILD_DAY, registry=doc["routes"])
    selected = plan_routes.select_route(cands)
    assert selected is not None and selected["route"]["valueMultiple"] == 1.5
    assert plan_routes.label_denied(selected, BUILD_DAY) is False
    assert "$15" in (route.get("planLabel") or "")


def test_kimi_go_route_six_no_stale_derivation():
    """RED: Kimi publishes 1.5 today. After apply: 6.0, no $15/1.5 text (E375)."""
    doc = load_routes()
    route = by_id(doc)["opencode-go-kimi-k3-1-pro-dollar-limit"]
    assert route["valueMultiple"] == 6.0 and route["monthlyLimitUsd"] == 60
    text = "\n".join(strings_of(route))
    assert "$15" not in text and "1.5x" not in text and "= 1.5" not in text and "15 / 10" not in text
    assert route.get("capturedOn") == D and "opencode-go-v1-models.json" in (route.get("sourceReference") or "")
    assert "$60" in (route.get("planLabel") or "")


def test_confirmed_go_routes_recaptured_fresh():
    """RED: all confirmed routes still carry capturedOn 2026-11-11 (31 days
    before the build day at the 30-day soft expiry boundary: possibly-
    superseded or worse). After apply: capturedOn/checkedOn D, API JSON in
    sources, expiry fresh (E375)."""
    doc = load_routes()
    routes = by_id(doc)
    registry = {r["id"]: r for r in doc["routes"]}
    for rid in API_MAP:
        route = routes[rid]
        assert route.get("capturedOn") == D, rid
        assert route.get("checkedOn") == D, rid
        assert "opencode-go-v1-models.json" in (route.get("sourceReference") or "")
        assert "https://opencode.ai/inference/go/v1/models" in (route.get("sourceUrls") or []), rid
        assert plan_routes.expiry_status(route, BUILD_DAY, registry) == "fresh", rid


def test_deepseek1017_superseded_note_and_expiry():
    """RED: no supersession note today. After apply: kept at capturedOn
    2026-11-11, notes line naming the 1214 relabel, possibly-superseded at
    the build day (E375)."""
    doc = load_routes()
    route = by_id(doc)["opencode-go-deepseek-v4-1-flash-1017-dollar-limit"]
    assert route.get("capturedOn") == "2026-11-11"
    notes = route.get("notes") or ""
    assert "1214" in notes and "superseded" in notes.lower()
    assert plan_routes.expiry_status(route, BUILD_DAY, {r["id"]: r for r in doc["routes"]}) == "possibly-superseded"


# --- E378 Muse Go routes ---

def test_e378_muse_go_routes_fields():
    """RED: no Muse Go routes today. Field-for-field from the updated Kimi
    template: planPriceUsd 10, limits 60/6.0, Muse prices, region caveat,
    and no Kimi string in any field (E378)."""
    doc = load_routes()
    routes = by_id(doc)
    template = routes["opencode-go-kimi-k3-1-pro-dollar-limit"]
    for rid, cid in (("opencode-go-muse-ember-1-1-dollar-limit", "muse-ember-1-1"),
                     ("opencode-go-muse-ember-1-1-high-dollar-limit", "muse-ember-1-1-high"),
                     ("opencode-go-muse-ember-1-1-xhigh-dollar-limit", "muse-ember-1-1-xhigh")):
        assert rid in routes, rid
        route = routes[rid]
        assert route.get("provider") == "OpenCode"
        assert route.get("plan") == "OpenCode Go"
        assert route.get("evidenceClass") == "provider_dollar_limit"
        assert route.get("planPriceUsd") == 10
        assert route.get("monthlyLimitUsd") == 60 and route.get("apiEquivalentUsd") == 60
        assert route.get("valueMultiple") == 6.0
        assert route.get("modelIds") == [cid]
        for field in ("valueMultipleKind", "numeratorKind", "assumptionScope", "valuationBasis",
                      "fiveHourCapShare", "weeklyCapShare"):
            assert route.get(field) == template.get(field), (rid, field)
        assert route.get("openCodePrices") == "$0.07/$0.35/$0.002"
        assert route.get("aaListPrices") == "$0.07/$0.35/$0.002"
        assert route.get("validFrom") == D and route.get("capturedOn") == D
        assert route.get("checkedOn") == D and route.get("sourcePublicationDate") == D
        assert "$60" in (route.get("planLabel") or "")
        text = "\n".join(strings_of(route))
        assert "Kimi" not in text and "kimi" not in text
        assert "limited to regions permitted by Meta's Geographic Use Policy" in (route.get("notes") or "")
        assert "opencode-go-v1-models.json" in (route.get("sourceReference") or "")


def test_e378_muse_code_power_still_wins():
    """RED: route selection crashes/finds nothing for Ember high today
    (no candidate at all). After apply: Power donor (11.48 max; 10.92
    clones for high/xhigh) still beats the restored-feeling Go 6.0 routes,
    which appear as disclosed alternatives (E378)."""
    doc = load_routes()
    fam, _ = families()
    for cid, effort, winner in (("muse-ember-1-1", "max", "muse-code-power-muse-ember-1-1-owner-reading"),
                                ("muse-ember-1-1-high", "high", "muse-code-power-muse-ember-1-1-high-assumption"),
                                ("muse-ember-1-1-xhigh", "xhigh", "muse-code-power-muse-ember-1-1-xhigh-assumption")):
        cands = plan_routes.route_candidates(cid, effort, doc["routes"], BUILD_DAY,
                                             registry=doc["routes"], families=fam)
        assert cands, cid
        selected = plan_routes.select_route(cands)
        assert selected["route"]["id"] == winner, (cid, selected["route"]["id"])
        go_ids = {c["route"]["id"] for c in cands if c["route"].get("evidenceClass") == "provider_dollar_limit"}
        assert go_ids, cid


def test_no_hy41_or_go_plus_teams_routes():
    """Requirement d. RED vacuously today (nothing exists); the applied
    registry must still have no Hy4.1 route (O8) and no route on the
    evidence-only Go Plus/Teams plans (O203)."""
    doc = load_routes()
    assert "2026-12-21" in json.dumps(doc), "registry not applied yet: vacuous"
    for route in doc["routes"]:
        assert route.get("plan") not in ("OpenCode Go Plus", "OpenCode Go Teams"), route["id"]
        if route.get("provider") == "OpenCode":
            assert "tencent-hy4-flash" not in (route.get("modelIds") or []), route["id"]
            assert "hy4-flash" not in (route.get("modelIds") or []), route["id"]


# --- E379 stamp ---

E379_ROUTES = ("chatgpt-plus-gpt-6.2-sol-user-reports", "chatgpt-plus-gpt-6.2-astra-user-reports",
               "google-ai-pro-gemini-4-neon-user-reports")


def _e379_cells(doc):
    reports = load_reports_doc()
    fam, _ = families()
    cells = plan_admission.evaluate(reports, doc["evidencePolicy"]["reportEligibilityProfile"],
                                    BUILD_DAY, fam, cell_search_dates(doc["evidencePolicy"], reports["listedPlans"]))
    return cells, fam


def test_e379_stamped_reports_pass_window_and_routes():
    """E379 green side, unconditional: every one of the seven independent
    reports carries admittedOn 2026-12-03, so the E194 window check and the
    O81 route check pass, and the multiples stay 11.72 / 8.19 / 27.93. A
    registry that lost a stamp fails here (it no longer skips to a red half)."""
    doc = load_routes()
    routes = by_id(doc)
    reports = [rep for rid in E379_ROUTES for rep in routes[rid].get("independentReports") or []]
    assert len(reports) == 7
    assert all(rep.get("admittedOn") == "2026-12-03" for rep in reports)
    plan_routes.check_report_window(doc)  # the applied window ends 2026-12-28
    cells, fam = _e379_cells(doc)
    plan_admission.check_routes(doc["routes"], cells, set(fam), plan_routes.REPORT_KINDS, fam)
    assert routes["chatgpt-plus-gpt-6.2-sol-user-reports"]["valueMultiple"] == 11.72
    assert routes["chatgpt-plus-gpt-6.2-astra-user-reports"]["valueMultiple"] == 8.19
    assert routes["google-ai-pro-gemini-4-neon-user-reports"]["valueMultiple"] == 27.93


def test_e379_unstamped_reports_stop_the_build():
    """E379 red side, on a deep copy with admittedOn removed from the seven
    reports (the pre-stamp registry; window widened to the build day as 4.3
    writes it): check_report_window raises E194 and check_routes raises O81."""
    doc = copy.deepcopy(load_routes())
    for route in doc["routes"]:
        if route["id"] in E379_ROUTES:
            for rep in route.get("independentReports") or []:
                rep.pop("admittedOn", None)
    doc["evidencePolicy"]["reportingWindow"] = {"start": "2026-11-28", "end": "2026-12-28"}
    with pytest.raises(ValueError, match="outside the report window"):
        plan_routes.check_report_window(doc)
    cells, fam = _e379_cells(doc)
    for key in (("ChatGPT Plus", "GPT-6.2 Sol"), ("ChatGPT Plus", "GPT-6.2 Astra"), ("Google AI Pro", "Gemini 4 Neon")):
        assert not [c for c in cells if (c["plan"], c["modelId"]) == key and c["status"] == "passes"], key
    with pytest.raises(ValueError, match="no passing O71 cell"):
        plan_admission.check_routes(doc["routes"], cells, set(fam), plan_routes.REPORT_KINDS, fam)


def test_wokey_caution_rule_set_exact():
    """RED: no caution text today. After apply the cautioned routes equal
    exactly the E375 rule set (three O235 routes + donorRouteId followers,
    incl. E371 routes), with no SemiAnalysis-backed or
    controlled_account_workload_projection route among them (4.3)."""
    doc = load_routes()
    rule = wokey_rule_set(doc)
    cautioned = {r["id"] for r in doc["routes"] if CAUTION in (r.get("notes") or "")}
    assert cautioned == rule, (sorted(rule - cautioned)[:5], sorted(cautioned - rule)[:5])
    for rid in rule:
        route = by_id(doc)[rid]
        assert route.get("sourceEvidenceClass") != "controlled_account_workload_projection"
        assert "semianalysis" not in str(route.get("sourceEvidenceClass") or "").lower()
        assert "controlled_account_workload_projection" not in str(route.get("assumptionScope") or "")


def test_every_donor_resolves():
    """Green today and after (0 unknown donors on 2026-12-27); guards the
    new routes' donorRouteIds (4.3)."""
    doc = load_routes()
    registry = {r["id"]: r for r in doc["routes"]}
    for route in doc["routes"]:
        if route.get("donorRouteId"):
            assert route["donorRouteId"] in registry, route["id"]
            plan_routes.donor(route, registry)


def test_window_is_thirty_days_ending_on_build_day():
    """RED: today's window ends 2026-12-17. After apply: 2026-11-28..2026-12-28;
    a 29/31-day window fails check_report_window (4.3)."""
    doc = load_routes()
    assert doc["evidencePolicy"]["reportingWindow"] == {"start": "2026-11-28", "end": "2026-12-28"}
    plan_routes.check_report_window(doc) if "2026-12-21" in json.dumps(doc) else None
    bad = copy.deepcopy(doc)
    bad["evidencePolicy"]["reportingWindow"] = {"start": "2026-11-29", "end": "2026-12-28"}
    with pytest.raises(ValueError, match="must span 30 days"):
        plan_routes.check_report_window(bad)
