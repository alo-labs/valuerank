"""WBS 4.3 (v3.14.0): apply the December 2026 plan-search record to the registries.

Idempotent. Run: PYTHONPATH=. python3 research/2026-12-27-refresh/plan/apply_plan_registry.py

Writes (PLAN.md item 4.3, revision 50):
- data/plan_cost_routes.json: the four staged searchLog entries (Claude 5.6 targeted;
  Fable 5.2/Haiku 5.5 incremental; Kimi; OpenCode Go) and the all-provider freshness
  entry (freshnessCheck true, unstaged, changesFound as E375 dicts); the typed change
  records in reportEligibilityProfile.partitionSplits (three Claude 2026-12-21 records,
  the Kimi weekly-quota limit, the two OpenCode Go limit records, the Muse Ember 1.1
  availability record, the Google Helium availability record); the E371 Claude 5.6
  Wokey assumption routes (27), the E372 Ember clones (2), the GPT-6.3 Astra low
  common-GPT routes (4), the E378 Muse Go routes (3); the E375 route updates
  (Argon $15/1.5, Kimi K3.1 Pro $60/6.0, DeepSeek 1017 supersession note, 11 confirmed
  Go re-captures); the O235 caution lines; the E379 admittedOn stamp; the O130
  SemiAnalysis reread; reportingWindow/searchCutoff/asOf rolled to the planned
  build day 2026-12-28 with plan-evidence day D = 2026-12-26.

Binding requirements honoured generically:
- a record carrying proposeToRegistry:false is skipped (never written anywhere);
- records excluded only by an adoption/label field (DeepSeek 1214 relabel,
  Hy4.1 disposition) are omitted from partitionSplits explicitly by id;
- the anthropic-56 entry's freshnessCheck/changesFound strings are stripped here,
  in the transform; the hashed plan/ source files are never edited.
"""
import copy
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROUTES_PATH = ROOT / "data" / "plan_cost_routes.json"
PLAN = ROOT / "research" / "2026-12-27-refresh" / "plan"
BUILD_DAY = "2026-12-28"          # planned build day (slipped from 2026-12-31; PLAN 4.3 slip mechanism)
WINDOW_START = "2026-11-28"       # BUILD_DAY - 30 days (E213)
API_FILE = "research/2026-12-27-refresh/plan/freshness/archive/opencode-go-v1-models.json"
API_SHA = "9dc48a5eecb8b390812eeb168187479278c040de25feb2f22d3025a8fbc810cd"
DOCS_FILE = "research/2026-12-27-refresh/plan/freshness/archive/opencode-go-docs.html"
CAUTION = (" Caution (v3.14.0): a typed Anthropic limit record of 2026-12-21 temporarily doubled "
           "Claude usage limits (holiday promotion, benign); the O235 Wokey medians stand through "
           "it as owner-admitted evidence, and are conservative while the promotion runs.")
LABEL_ONLY_IDS = {"opencode-go-deepseek-flash-1214-relabel", "opencode-go-hy41-flash-o8-disposition"}
CONFIRMED_GO = [
    "opencode-go-claude-haiku-5-5-dollar-limit", "opencode-go-claude-haiku-5-5-high-dollar-limit",
    "opencode-go-claude-haiku-5-5-low-dollar-limit", "opencode-go-claude-haiku-5-5-max-dollar-limit",
    "opencode-go-claude-haiku-5-5-medium-dollar-limit",
    "opencode-go-gpt-6-luna-dollar-limit", "opencode-go-gpt-6-luna-high-dollar-limit",
    "opencode-go-gpt-6-luna-low-dollar-limit", "opencode-go-gpt-6-luna-medium-dollar-limit",
    "opencode-go-gpt-6-luna-xhigh-dollar-limit",
    "opencode-go-mimo-v2-6-pro-dollar-limit",
]
CLAUDE_PLANS = ["Claude Pro", "Claude Max 5x", "Claude Max 20x"]
GO_PLANS = ["OpenCode Go", "OpenCode Go Plus", "OpenCode Go Teams"]


def load_json(path):
    return json.loads(path.read_text())


def propose_ok(record):
    """Generic honouring of proposeToRegistry:false (any record carrying it)."""
    return record.get("proposeToRegistry") is not False


def registry_record(rec):
    """A lane changeRecord reduced to the registry keys it proposes."""
    out = {"provider": rec["provider"], "date": rec["date"], "type": rec["type"]}
    for key in ("plans", "modelIds", "meterFamily", "direction", "basis", "announcedFactor", "validUntil"):
        if rec.get(key) is not None:
            out[key] = rec[key]
    if rec.get("id"):
        out["id"] = rec["id"]
    return out


def typed_records():
    """The E375 typed records, built from the lane files where they propose them."""
    recs = []

    def add(rec):
        if propose_ok(rec) and rec.get("id") not in LABEL_ONLY_IDS:
            recs.append(registry_record(rec))

    a56 = load_json(PLAN / "anthropic-56/reports.json")
    by_a56 = {r["id"]: r for r in a56["changeRecords"]}
    # (a) limit, benign (never the lane's "favourable (temporary)"); validUntil kept as a note
    r = by_a56["anthropic-holiday-2x-2026-12-21"]
    recs.append({"provider": "Anthropic", "plans": CLAUDE_PLANS, "meterFamily": "Claude",
                 "date": "2026-12-21", "type": "limit", "direction": "benign",
                 "basis": ("provider announcement (O77/O99): Anthropic holiday promotion in force 2026-12-21 "
                           "(usable to 2027-01-03): usage limits doubled on eligible paid plans, so usage counted "
                           "half toward the five-hour and weekly limits; standing limits unchanged after expiry. "
                           f"validUntil {r['validUntil']} is kept here as a note only. Direction benign: "
                           "the promotion enlarges what the fee buys while it runs; the O235 Wokey medians stand "
                           "through it (owner-admitted evidence, conservative during the promotion, E375). "
                           "Archived plan/anthropic-56/stage1/archive/anthropic-news-opus56-probe1.html (SHA-256 "
                           "7c54e79e269c15950f66fdc0003fdcf311063d0c83b05e82ca1e0ac3e9322618) and "
                           "plan/anthropic-56/stage2/archive/anthropic-holiday-promo-19096155.html (SHA-256 "
                           "40569ef26d1803facd1cf3d045e3895a1cd9bfff24c51580ec68df5d54fe2694)."),
                 "id": r["id"]})
    # (b) reset, no direction (O156)
    r = by_a56["anthropic-banked-reset-2026-12-21"]
    recs.append({"provider": "Anthropic", "plans": CLAUDE_PLANS, "meterFamily": "Claude",
                 "date": "2026-12-21", "type": "reset",
                 "basis": ("provider announcement (O77/O99/O156): one free banked reset of usage limits for users "
                           "already on an eligible plan (usable by 2026-12-24 23:59 PT); a reading spanning the "
                           "grant without stated use stays flagged, a reading using it is excluded (O112). No "
                           "partition split for standing allowances. Archived "
                           "plan/anthropic-56/stage1/archive/anthropic-news-opus56-probe1.html."),
                 "id": r["id"]})
    # (c) availability, flag only (O105); the Anthropic O105 record, not added twice
    r = by_a56["anthropic-56-availability-2026-12-21"]
    recs.append({"provider": "Anthropic", "plans": CLAUDE_PLANS, "meterFamily": "Claude",
                 "date": "2026-12-21", "type": "availability",
                 "basis": ("provider announcement (O77/O105): Claude Opus 5.6 and Claude Sonnet 5.6 available on "
                           "all paid plans from 2026-12-21, including Claude Pro as included models; API list "
                           "prices unchanged (Opus 5.6 $4/$20, Sonnet 5.6 $2/$10 per MTok). Typed availability: "
                           "flags without splitting (O105). Archived "
                           "plan/anthropic-56/stage1/archive/anthropic-news-opus56-probe1.html and "
                           "plan/anthropic-56/stage1/archive/anthropic-api-pricing.html. The freshness lane's "
                           "Anthropic availability finding (plan/freshness/freshness.json) is this same record."),
                 "id": r["id"]})
    # Kimi: provider-only like the existing 2026-10-24 split (five registry keys, R1)
    kimi = load_json(PLAN / "kimi/reports.json")
    add(kimi["changeRecords"][0])
    # OpenCode Go: Argon + Kimi limit records and the Muse availability record;
    # DeepSeek/Hy4.1 excluded above by id (label-only), proposeToRegistry honoured.
    oc = load_json(PLAN / "opencode-go/reports.json")
    for rec in oc["changeRecords"]:
        if rec["id"] in ("opencode-go-gemini-4-argon-limit-15", "opencode-go-kimi-k3-1-pro-limit-60",
                         "opencode-go-muse-ember-1-1-availability-2026-12-16"):
            rec = {**rec, "plans": ["OpenCode Go"] if rec["id"].endswith("argon-limit-15") else rec["plans"],
                   "basis": rec.get("change", "") + " " + rec.get("effect", "")}
            add(rec)
    # anthropic-fable-haiku lane: every record carrying proposeToRegistry:false is skipped
    fh = load_json(PLAN / "anthropic-fable-haiku/reports.json")
    for rec in fh["changeRecords"]:
        add(rec)
    # Google Helium availability (O105), from the freshness lane
    recs.append({"provider": "Google", "plans": ["Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x"],
                 "date": "2026-12-18", "type": "availability",
                 "basis": ("provider announcement (O105): Gemini Helium is now available across all plans "
                           "(Antigravity changelog, Model launch 2026-12-18, archived "
                           "plan/freshness/archive/google-antigravity-changelog.md); no quota, fee or API "
                           "list-price change. Typed availability: flags without splitting."),
                 "id": "google-helium-availability-2026-12-18"})
    return recs


def staged_entry(lane, strip_freshness=False):
    entry = copy.deepcopy(load_json(PLAN / lane / "search-log-entry.json"))
    if strip_freshness:
        entry.pop("freshnessCheck", None)
        entry.pop("changesFound", None)
    return entry


def main():
    routes = load_json(ROUTES_PATH)
    ep = routes["evidencePolicy"]
    log = ep["searchLog"]

    freshness = load_json(PLAN / "freshness/freshness.json")
    # D, the plan-evidence day (4.3): the freshness entry's searchedOn, read from
    # plan/freshness/ as the day the check ran (its sources' fetch stamps, 2026-12-26;
    # E375 pins this day throughout). The lane file's asOf is its write date.
    stamps = [s["fetchUtc"] for p in freshness["providers"] for s in p.get("sources", []) if s.get("fetchUtc")]
    day = max(stamps)[:10]

    def has_entry(match):
        return any(match(e) for e in log)

    added_entries = 0
    entries = [
        staged_entry("anthropic-56", strip_freshness=True),
        staged_entry("anthropic-fable-haiku"),
        staged_entry("kimi"),
        staged_entry("opencode-go"),
    ]
    for entry in entries:
        key = (entry.get("searchedOn"), tuple(entry.get("providers") or ()), tuple(entry.get("models") or ()))
        if not has_entry(lambda e, k=key: (e.get("searchedOn"), tuple(e.get("providers") or ()),
                                           tuple(e.get("models") or ())) == k):
            log.append(entry)
            added_entries += 1

    records = typed_records()
    claude_limit = next(r for r in records if r["type"] == "limit" and r["provider"] == "Anthropic")
    claude_reset = next(r for r in records if r["type"] == "reset")
    kimi_rec = next(r for r in records if r["provider"] == "Kimi")
    argon_rec = next(r for r in records if r.get("modelIds") == ["gemini-4-argon"])
    kimi_go_rec = next(r for r in records if r.get("modelIds") == ["kimi-k3-1-pro"])
    helium_rec = next(r for r in records if r.get("id") == "google-helium-availability-2026-12-18")
    changes_found = [
        {"provider": "Anthropic", "type": "limit", "date": "2026-12-21", "record": claude_limit},
        {"provider": "Anthropic", "type": "reset", "date": "2026-12-21", "record": claude_reset},
        {"provider": "Kimi", "type": "limit", "date": "2026-12-26", "record": kimi_rec},
        {"provider": "OpenCode Go (O198)", "type": "limit", "date": "2026-12-26", "record": argon_rec},
        {"provider": "OpenCode Go (O198)", "type": "limit", "date": "2026-12-26", "record": kimi_go_rec},
    ]
    fresh_entry = {
        "searchedOn": day,
        "freshnessCheck": True,
        "scope": ("O167 all-provider freshness check for the v3.14.0 release: limit, price, metering, credit and "
                  "reset changes on every provider's first-party plans after 2026-12-17 (Anthropic, OpenAI, "
                  "Google, Meta, OpenCode Go, Xiaomi, Tencent, xAI, Z.AI, Kimi). The check ran one search per "
                  "provider, not the O222 stages, so stages is empty (unstaged, as on 2026-12-03): a stage tuple "
                  "would let it satisfy its own owed-search test. Record: research/2026-12-27-refresh/plan/freshness/."),
        "record": "research/2026-12-27-refresh/plan/freshness/",
        "providers": ["Anthropic", "OpenAI", "Google", "Meta", "OpenCode Go (O198)", "Xiaomi", "Tencent", "xAI", "Z.AI", "Kimi"],
        "changesFound": changes_found,
        "logged": [
            {"provider": "Anthropic", "date": "2026-12-21", "type": "availability",
             "item": "Claude Opus 5.6 / Sonnet 5.6 availability (O105 record anthropic-56-availability-2026-12-21 in partitionSplits; not in changesFound, 4.3(c))"},
            {"provider": "Google", "date": "2026-12-18", "type": "availability",
             "item": "Gemini Helium availability (O105 record google-helium-availability-2026-12-18 in partitionSplits)"},
            {"provider": "OpenCode", "date": "2026-12-16", "type": "availability",
             "item": "Muse Ember 1.1 added to OpenCode Go at $60 (O105 record opencode-go-muse-ember-1-1-availability-2026-12-16 in partitionSplits)"},
            {"provider": "Xiaomi", "item": "no change found after the 2026-12-27 built-in-browser re-read (page last updated 2026-11-19; fees/quotas equal the O46 ceilings' inputs); see plan/freshness/DECISIONS-PENDING.md"},
            {"provider": "Z.AI", "item": "no dated change found after the 2026-12-27 built-in-browser re-read (Lite $18 / Pro $80 / Max $168 monthly, unchanged); see plan/freshness/DECISIONS-PENDING.md"},
        ],
    }
    prior = next((i for i, e in enumerate(log) if e.get("freshnessCheck")
                   and e.get("record") == fresh_entry["record"]), None)
    if prior is None:
        log.append(fresh_entry)
        added_entries += 1
    else:
        log[prior] = fresh_entry  # upsert by record path: a rerun refreshes, never duplicates

    ep["reportingWindow"] = {"start": WINDOW_START, "end": BUILD_DAY}
    ep["searchCutoff"] = day
    routes["asOf"] = day

    splits = ep["reportEligibilityProfile"]["partitionSplits"]

    def split_key(s):
        return (s["provider"], s["date"], s["type"], tuple(s.get("modelIds") or ()), tuple(s.get("plans") or (s.get("meterFamily"),)))

    have = {split_key(s) for s in splits}
    added_records = 0
    for rec in records:
        if split_key(rec) not in have:
            splits.append(copy.deepcopy(rec))
            added_records += 1

    # O130 SemiAnalysis reread (deduped on readOn+sha256)
    semi = routes["sourceEvidence"]["semianalysis"]
    rereads = semi.setdefault("rereads", [])
    semi_rec = {"readOn": "2026-12-26",
                "result": ("the selected SemiAnalysis article page was fetched again (public part) in the "
                           "2026-12-26 freshness lane for the v3.14.0 re-capture; stripped visible text is "
                           "identical to the 2026-12-17 capture except the subscriber count (257 -> 260), and "
                           "the two figures stated in body text ($2,485 of Fable 5.1 on Max 20x; $2,897 of "
                           "GPT-6 Astra on Pro 200) still equal the transcription; the other transcribed figures "
                           "sit in chart images this read cannot decode, so they are not re-verified. Within "
                           "30 days of the cutoff (O130). See plan/freshness/README.md."),
                "file": "research/2026-12-27-refresh/plan/freshness/archive/semianalysis-anthropic-subscriptions-offer-5x.html",
                "sha256": "b3a07ebe7876a7ccd6ffc4d18b7e478b54f7bc7b3256c101ac9e8bdc79e474f0",
                "fetchedAt": "2026-12-26T23:45:56Z"}
    if not any(r.get("readOn") == semi_rec["readOn"] and r.get("sha256") == semi_rec["sha256"] for r in rereads):
        rereads.append(semi_rec)

    by_id = {r["id"]: r for r in routes["routes"]}
    added_routes = 0

    def add_route(route):
        nonlocal added_routes
        if route["id"] not in by_id:
            routes["routes"].append(route)
            by_id[route["id"]] = route
            added_routes += 1

    # E371: Claude 5.6 Wokey assumption routes, field for field on the Fable 5.1 template
    mapping = load_json(ROOT / "data/aa_mapping.json")
    opus_ids = [i["id"] for i in mapping if i["id"] == "claude-opus-5-6" or i["id"].startswith("claude-opus-5-6-")]
    sonnet_ids = [i["id"] for i in mapping if i["id"] == "claude-sonnet-5-6" or i["id"].startswith("claude-sonnet-5-6-")]
    plan_slug = {"Claude Pro": "pro", "Claude Max 5x": "max5x", "Claude Max 20x": "max20x"}
    plan_fee = {"Claude Pro": "$20", "Claude Max 5x": "$100", "Claude Max 20x": "$200"}
    for cid in opus_ids + sonnet_ids:
        display = next(i["displayName"] for i in mapping if i["id"] == cid)
        family = next(i.get("family") or i["displayName"] for i in mapping if i["id"] == cid)
        for plan, slug in plan_slug.items():
            donor_id = {"pro": "claude-pro-wokey-o235", "max5x": "claude-max5x-wokey-o235",
                        "max20x": "claude-max20x-wokey-o235"}[slug]
            donor = by_id[donor_id]
            template = by_id["claude-max5x-claude-fable-5-1-common-wokey-assumption"]
            route = copy.deepcopy(template)
            route["id"] = f"claude-{slug}-{cid}-common-wokey-assumption"
            route["donorRouteId"] = donor_id
            route["plan"] = plan
            route["planLabel"] = f"{plan} {plan_fee[plan]} · {family} ({cid}) on Wokey, labelled assumption (O235, E371)"
            route["planPriceUsd"] = donor["planPriceUsd"]
            route["apiEquivalentUsd"] = donor["apiEquivalentUsd"]
            route["valueMultiple"] = donor["valueMultiple"]
            route["sourceUrl"] = donor["sourceUrl"]
            route["sourceUrls"] = copy.deepcopy(donor["sourceUrls"])
            route["measurementWindow"] = copy.deepcopy(donor["measurementWindow"])
            route["validFrom"] = donor["validFrom"]
            route["checkedOn"] = donor["checkedOn"]
            route["sourcePublicationDate"] = donor["sourcePublicationDate"]
            route["sourceEvidenceId"] = donor["sourceEvidenceId"]
            route["modelIds"] = [cid]
            route["assumptionScope"] = (f"user-authorized cross-model application (O40, O217, O235) to {display} "
                                        "as a separate labelled assumption route (E371): no admitted report covers "
                                        "this cell in the 2026-12-21..27 window (every 5.6 reading falls inside "
                                        "the holiday promotion), so after the mandatory four-stage search "
                                        "(plan/anthropic-56/) the O235 Wokey median is applied as an assumption")
            route["allocationRegime"] = ("Claude weekly all-model limit, mixed-model gateway traffic (Wokey); "
                                        "plan-level, not Opus 5.5 alone; applied to this model as a labelled assumption")
            route["notes"] = (
                f"E371 (v3.14.0): {display} takes {plan}'s O235 Wokey gateway median "
                f"({donor['valueMultiple']}x on the {plan_fee[plan]} fee, {donor['valueMultipleKind']}, donor "
                f"{donor_id}) as a separate labelled assumption route, modelled field for field on "
                "claude-max5x-claude-fable-5-1-common-wokey-assumption; it is not added to the Opus 5.5-only "
                "claude-*-wokey-o235 routes, which are graded reports. The mandatory four-stage search "
                "(plan/anthropic-56/, searchedOn 2026-12-27) found no admitted report for any 5.6 cell: both "
                "models launched 2026-12-21, so every possible reading falls inside the temporary holiday "
                "promotion (typed limit record, benign). Re-run these cells for post-2027-01-03 readings at "
                "the next refresh. Caution: the Wokey figure is mixed-model plan-level data, allowances are "
                "model-specific, and the numerator is the plan's median, not a measurement of this model." + CAUTION)
            add_route(route)

    # E372: Muse Ember 1.1 high/xhigh clones of the O234 owner reading
    donor = by_id["muse-code-power-muse-ember-1-1-owner-reading"]
    for effort, cid in (("high", "muse-ember-1-1-high"), ("xhigh", "muse-ember-1-1-xhigh")):
        route = copy.deepcopy(donor)
        route["id"] = f"muse-code-power-{cid}-assumption"
        route["donorRouteId"] = donor["id"]
        route["modelIds"] = [cid]
        route["valueMultipleKind"] = "user_assumption"
        route["evidenceClass"] = "user_assumption"
        route["sourceEvidenceClass"] = "owner_measurement"
        route["valueMultiple"] = 10.92
        route["apiEquivalentUsd"] = 546
        route["planLabel"] = (f"Muse Code Power $50 · Muse Ember 1.1 ({effort}) · labelled assumption "
                              f"(donor {donor['id']}, E372)")
        route["assumptionScope"] = (f"labelled assumption (E372): Muse Ember 1.1 ({effort}) takes the O234 owner "
                                    "reading's comparison multiple at its lower bound (10.92x); allowances may "
                                    "differ by effort, so this is not a measurement of this effort")
        route["notes"] = (
            f"E372 (v3.14.0): Muse Ember 1.1 ({effort}) takes a separate labelled user_assumption route on Muse "
            f"Code Power with donorRouteId {donor['id']} (the O234 owner reading of Muse Ember 1.1 max). Priced "
            "at the donor's lower bound, 10.92x ($546/month on the $50 fee; the donor's midpoint is 11.48x), so "
            "this clone is never cheaper than the donor row. Caution: allowances may differ by effort and the "
            "donor reading is one owner's account in its first days; this route assumes, and does not measure, "
            "the same allowance at this effort. Everyday, High and Maximum have no Ember route.")
        for gone in ("ownerMeasurementReportPair", "independentReports", "measurementWindow", "identification",
                     "valueMultipleLower", "valueMultipleUpper", "measurementCapacityStatus"):
            route.pop(gone, None)
        add_route(route)

    # GPT-6.3 Astra low common-GPT routes (copy siblings field for field)
    for plan, slug in (("ChatGPT Plus", "plus"), ("ChatGPT Pro 100", "pro100"),
                       ("ChatGPT Pro 200", "pro200"), ("ChatGPT Pro 500", "pro500")):
        rid = f"chatgpt-{slug}-gpt-6.3-astra-low-common-gpt-assumption"
        if rid in by_id:
            by_id[rid]["checkedOn"] = day  # pinned to D so a rerun is byte-identical
            continue
        sibling = by_id[f"chatgpt-{slug}-gpt-6.3-astra-common-gpt-assumption"]
        route = copy.deepcopy(sibling)
        route["id"] = rid
        route["modelIds"] = ["gpt-6.3-astra-low"]
        route["checkedOn"] = day
        route["notes"] = (
            f"Common GPT user assumption for gpt-6.3-astra-low on {plan}: the lower of the two SemiAnalysis "
            f"model-conditional figures ({sibling['sourceModel']}'s {sibling['valueMultiple']}x, donor "
            f"{sibling['donorRouteId']}; the other donor's figure is higher). The owner authorises the same "
            "ChatGPT plan multiples for every GPT model; the lower-of selection applies only to GPT rows "
            "without their own figure (owner decision O45, 2026-10-23). It does not measure gpt-6.3-astra-low. "
            "GPT-6.3 Astra low entered the cohort with the 2026-12-26 re-capture; efforts pool one search "
            "(O87) and an allowance is effort-invariant, so low takes the same common-GPT route as its sibling "
            "efforts (written by WBS 4.3, checkedOn the apply day). Original figures and workload are retained "
            "in sourceEvidence.semianalysis.")
        # planLabel unchanged: the siblings' label is effort-neutral
        add_route(route)

    # E375 Go route updates
    def go_source(multiple_desc, new_limit):
        return (f"OpenCode model-list API read 2026-12-26 (SHA-256 {API_SHA}, {API_FILE}); "
                f"published {multiple_desc} monthly dollar limit {new_limit} on the $10 Go plan. "
                "The docs page archive/opencode-go-docs.html (MANIFEST.tsv:10) carries no per-model "
                "dollar figure and is kept in sourceUrls for the fee and terms only (E375).")

    argon = by_id["opencode-go-gemini-4-argon-dollar-limit"]
    argon.update({
        "planLabel": "OpenCode Go $10 · Gemini 4 Argon · published dollar limit ($15 a month)",
        "apiEquivalentUsd": 15.0, "valueMultiple": 1.5, "monthlyLimitUsd": 15,
        "checkedOn": day, "sourcePublicationDate": day, "capturedOn": day,
        "sourceReference": "Owner decisions O198 and O199; " + go_source("Go", 15),
        "sourceUrl": "https://opencode.ai/inference/go/v1/models",
        "openCodePrices": "$4.00/$20.00/$0.20",
        "aaListPrices": "$4.00/$20.00/$0.20 (OpenCode list)",
        "notes": ("Owner decision O198, re-captured at the new limit (E375, v3.14.0): OpenCode's published "
                  "monthly limit for Gemini 4 Argon on the $10 Go plan is now $15 (adverse limit change from the "
                  "2026-11-11 read, first seen 2026-12-26, typed record in partitionSplits), a hard "
                  "cap metered at OpenCode's listed token prices, so the multiple is 15 / 10 = 1.5x at full use "
                  "of the limit; it is the plan's terms, not an end-user measurement. The 5-hour (20%) and "
                  "weekly (50%) caps do not change the monthly figure. Re-captured 2026-12-26 from the archived "
                  "model-list API (go 15); no changeDetectedOn or blockingChangeOn (the route rests on the new "
                  "limit). Go Plus and Go Teams are not Plan-basis plans (O199)."),
    })
    argon.pop("changeDetectedOn", None)
    argon.pop("blockingChangeOn", None)

    kimi_go = by_id["opencode-go-kimi-k3-1-pro-dollar-limit"]
    kimi_go.update({
        "planLabel": "OpenCode Go $10 · Kimi K3.1 Pro · published dollar limit ($60 a month)",
        "apiEquivalentUsd": 60.0, "valueMultiple": 6.0, "monthlyLimitUsd": 60,
        "checkedOn": day, "sourcePublicationDate": day, "capturedOn": day,
        "sourceReference": "Owner decisions O198 and O199; " + go_source("Go", 60),
        "sourceUrl": "https://opencode.ai/inference/go/v1/models",
        "notes": ("Owner decision O198, re-captured at the published limit (E375, v3.14.0): OpenCode's "
                  "published monthly limit for Kimi K3.1 Pro on the $10 Go plan is $60 (the archived API read "
                  "shows go 60; benign limit change, first seen 2026-12-26, typed record in "
                  "partitionSplits), a hard cap on usage metered at OpenCode's listed token prices, so the "
                  "multiple is 60 / 10 = 6.0x at full use of the limit; it is the plan's terms, not an "
                  "end-user measurement and not a ceiling to be replaced by user reports. The 5-hour (20%) "
                  "and weekly (50%) caps do not change the monthly figure. OpenCode's listed price equals "
                  "AA's list price. Go Plus and Go Teams are not Plan-basis plans (O199)."),
    })

    deepseek = by_id["opencode-go-deepseek-v4-1-flash-1017-dollar-limit"]
    sup = (" Superseded (v3.14.0, E375): OpenCode now lists the 1214 snapshot "
           "(deepseek-v4.1-flash, \"DeepSeek V4.1 Flash 1214\") at the same $100 Go limit and the 1017 "
           "snapshot no longer appears; 1214 evidence is never transferred to 1017 (O8), so this route "
           "is kept at its 2026-11-11 capture and publishes possibly-superseded. Both DeepSeek snapshots "
           "are outside the cohort.")
    if "1214 snapshot" not in (deepseek.get("notes") or ""):
        deepseek["notes"] = (deepseek.get("notes") or "") + sup

    for rid in CONFIRMED_GO:
        route = by_id[rid]
        route["capturedOn"] = day
        route["checkedOn"] = day
        if "opencode-go-v1-models.json" not in (route.get("sourceReference") or ""):
            route["sourceReference"] = ((route.get("sourceReference") or "").rstrip()
                                        + f" Re-captured 2026-12-26 from the archived model-list API "
                                          f"(SHA-256 {API_SHA}, {API_FILE}); limit unchanged (E375).")
        if "https://opencode.ai/inference/go/v1/models" not in (route.get("sourceUrls") or []):
            route.setdefault("sourceUrls", []).append("https://opencode.ai/inference/go/v1/models")

    # E378: Muse Ember 1.1 on OpenCode Go, built from the updated Kimi template
    template = by_id["opencode-go-kimi-k3-1-pro-dollar-limit"]
    for rid, cid, effort_label in (
            ("opencode-go-muse-ember-1-1-dollar-limit", "muse-ember-1-1", "Muse Ember 1.1"),
            ("opencode-go-muse-ember-1-1-high-dollar-limit", "muse-ember-1-1-high", "Muse Ember 1.1 (high)"),
            ("opencode-go-muse-ember-1-1-xhigh-dollar-limit", "muse-ember-1-1-xhigh", "Muse Ember 1.1 (xhigh)")):
        if rid in by_id:
            continue
        route = copy.deepcopy(template)
        route["id"] = rid
        route["planLabel"] = f"OpenCode Go $10 · {effort_label} · published dollar limit ($60 a month)"
        route["modelIds"] = [cid]
        route["validFrom"] = day
        route["checkedOn"] = day
        route["sourcePublicationDate"] = day
        route["capturedOn"] = day
        route["openCodePrices"] = "$0.07/$0.35/$0.002"
        route["aaListPrices"] = "$0.07/$0.35/$0.002"
        route["sourceReference"] = ("Owner decisions O198 and O199; " + go_source("Go", 60)
                                    + " Per-model fields set fresh from the archived muse-ember-1.1 cost "
                                      "block and AA's Muse Ember 1.1 prices, never copied across models (O8).")
        route["notes"] = (
            "Owner decision O198 (E378, v3.14.0): OpenCode's published monthly limit for Muse Ember 1.1 on "
            "the $10 Go plan, $60, is the plan's actual limit (a hard cap on usage metered at OpenCode's "
            "listed token prices), so the multiple is 60 / 10 = 6.0x at full use of the limit; it is the "
            "plan's terms, not an end-user measurement. Muse Ember 1.1 joined OpenCode Go on 2026-12-16 "
            "(typed availability record in partitionSplits). Caveat: the docs state \"Availability is "
            "limited to regions permitted by Meta's Geographic Use Policy\" (archive/opencode-go-docs.md; "
            "the API row carries limited_regions true). The 5-hour (20%) and weekly (50%) caps do not "
            "change the monthly figure. OpenCode's listed price equals AA's list price. Go Plus and Go "
            "Teams are not Plan-basis plans (O199).")
        add_route(route)

    # E379 stamp (O127): record the existing v3.7.0 admission on each report
    for rid in ("chatgpt-plus-gpt-6.2-sol-user-reports", "chatgpt-plus-gpt-6.2-astra-user-reports",
                "google-ai-pro-gemini-4-neon-user-reports"):
        for report in by_id[rid].get("independentReports") or []:
            report["admittedOn"] = "2026-12-03"

    # E375 caution lines: exactly the three O235 routes plus donorRouteId followers
    wokey_ids = {"claude-pro-wokey-o235", "claude-max5x-wokey-o235", "claude-max20x-wokey-o235"}
    cautioned = 0
    for route in routes["routes"]:
        if route["id"] in wokey_ids or route.get("donorRouteId") in wokey_ids:
            if CAUTION.strip() not in (route.get("notes") or ""):
                route["notes"] = (route.get("notes") or "").rstrip() + CAUTION
                cautioned += 1

    ROUTES_PATH.write_text(json.dumps(routes, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"dayD": day, "addedEntries": added_entries, "addedRecords": added_records,
                      "addedRoutes": added_routes, "cautionedNow": cautioned,
                      "routes": len(routes["routes"]), "splits": len(splits),
                      "searchLog": len(log)}, indent=1))


if __name__ == "__main__":
    main()
