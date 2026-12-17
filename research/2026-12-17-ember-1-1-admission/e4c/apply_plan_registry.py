"""E4c (v3.13.0): apply the E3 December plan-search record to the registries.

Idempotent. Run: PYTHONPATH=. python3 research/2026-12-17-ember-1-1-admission/e4c/apply_plan_registry.py

Writes:
- data/plan_cost_routes.json: one December all-provider searchLog entry (Anthropic, OpenAI,
  Google, Meta, Tencent; four stages in order; every cohort family named), the 2026-12-12
  Muse Code targeted entry, reportingWindow/searchCutoff/asOf rolled to the 2026-12-17 cutoff
  (E213/E218), typed change records (O99/O105/O111), GPT-6.3 Astra's O45 common-GPT routes,
  the SemiAnalysis-read re-read record (O130), and the O234 route note amended for Ember 1.1's admission (E4f). The 2026-12-14 SemiAnalysis X post on
  GPT-6.3 Astra is recorded as a watch item only (O40): it creates no route.
- data/plan_reports.json: Tencent's International listed plans, and the E3 lanes' new reports
  (archived with SHA-256) tabulated with the engine's flags so admission is decided by the build.
- data/price_records.json: review text appended with the E170 finding (no record added).

Stage 1 for every provider ran as the Mac WebSearch supplement in extended mode after the Pi
lanes ended (the stronger form of plain web search); that is recorded in the search entry.
"""
import copy
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ROUTES_PATH = ROOT / "data" / "plan_cost_routes.json"
REPORTS_PATH = ROOT / "data/plan_reports.json"
PRICES_PATH = ROOT / "data/price_records.json"
PLAN = ROOT / "research" / "2026-12-17-ember-1-1-admission" / "plan"
CHATGPT = ["ChatGPT Plus", "ChatGPT Pro 100", "ChatGPT Pro 200", "ChatGPT Pro 500"]
CUTOFF = "2026-12-17"

ALL_PROVIDERS = ["Anthropic", "OpenAI", "Google", "Meta", "Tencent"]
ALL_MODELS = ["Claude Fable 5.2", "Claude Haiku 5.5", "Claude Opus 5.5",
              "GPT-6 Luna", "GPT-6.1 Terra", "GPT-6.1 Sol", "GPT-6.2 Sol", "GPT-6.2 Astra", "GPT-6.3 Astra",
              "Gemini 4 Neon", "Gemini 4 Carbon", "Muse Ember 1.1", "Muse Ember", "Tencent Hy4 Flash"]
ALL_PLANS = ["Claude Pro", "Claude Max 5x", "Claude Max 20x",
             "ChatGPT Plus", "ChatGPT Pro 100", "ChatGPT Pro 200", "ChatGPT Pro 500",
             "Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x",
             "Muse Code Everyday", "Muse Code High", "Muse Code Power", "Muse Code Maximum",
             "Token Plan Personal Lite", "Token Plan Personal Standard",
             "Token Plan Personal Pro", "Token Plan Personal Max"]

STAGE_RECORDS = {
    "Anthropic": ("research/2026-12-17-ember-1-1-admission/plan/anthropic/stage1/README.md",
                  "research/2026-12-17-ember-1-1-admission/plan/anthropic/stage2/README.md",
                  "research/2026-12-17-ember-1-1-admission/plan/anthropic/stage3/README.md",
                  "research/2026-12-17-ember-1-1-admission/plan/anthropic/stage4/README.md"),
    "OpenAI": ("research/2026-12-17-ember-1-1-admission/plan/openai/stage1/README.md",
               "research/2026-12-17-ember-1-1-admission/plan/openai/stage2/README.md",
               "research/2026-12-17-ember-1-1-admission/plan/openai/stage3/README.md",
               "research/2026-12-17-ember-1-1-admission/plan/openai/stage4/README.md (full redo)"),
    "Google": ("research/2026-12-17-ember-1-1-admission/plan/google/stage1/README.md",
               "research/2026-12-17-ember-1-1-admission/plan/google/stage2/README.md",
               "research/2026-12-17-ember-1-1-admission/plan/google/stage3/README.md",
               "research/2026-12-17-ember-1-1-admission/plan/google/stage4/README.md"),
    "Meta": ("research/2026-12-17-ember-1-1-admission/plan/meta/stage1/README.md",
             "research/2026-12-17-ember-1-1-admission/plan/meta/stage2/README.md",
             "research/2026-12-17-ember-1-1-admission/plan/meta/stage3/README.md",
             "research/2026-12-17-ember-1-1-admission/plan/meta/stage4/README.md"),
    "Tencent": ("research/2026-12-17-ember-1-1-admission/plan/tencent/stage1/README.md",
                "research/2026-12-17-ember-1-1-admission/plan/tencent/stage2/README.md",
                "research/2026-12-17-ember-1-1-admission/plan/tencent/stage3/README.md",
                "research/2026-12-17-ember-1-1-admission/plan/tencent/stage4/README.md"),
}

SUPPLEMENT_NOTE = ("Stage 1 for every provider ran as the Mac session's WebSearch supplement in extended mode "
                   "(stage1/supplement-websearch.md and archive-websearch/ in each lane), the stronger form of "
                   "plain web search, after the Pi lanes' direct-fetch sweeps; the Anthropic lane's own "
                   "check_deliverables.py still FAILs its stage-1 WebSearch line only because that supplement ran "
                   "in extended mode, and the lane-local check is left as it is.")

STAGE_OUTCOMES = [
    ("plain web search",
     "Plain web search (direct fetches in the Pi lanes, then the Mac WebSearch supplement in extended mode for every provider)",
     "Anthropic: 67 archives; Huryn's two in-window Max 5x readings counted. OpenAI: 45 rows; 2026-12-11 GPT-6.3 Astra launch and 2026-12-14 shared meter found. Google: official pages, forum and GitHub issues; Carbon price step noted. Meta: 25 archives; video-creation metering wording found (E365). Tencent: 40 archives; no eligible report. " + SUPPLEMENT_NOTE),
    ("Claude's Deep Research",
     "Claude's Deep Research (anthropic-skills:deep-research method by hand in each lane)",
     "Anthropic: Apprehensive_Sky5123 is one 4-week fit (one observer). OpenAI: no new eligible report. Google: no new concordant pair. Meta: no second observer. Tencent: intl docs 81315-81318 read in full; no eligible report."),
    ("Silver Bullet's Deep Research",
     "Silver Bullet's Deep Research (silver-deep-research, deep mode, in each lane)",
     "Every lane PASS on its phase/citation gates; no new concordant pair on any cell (OpenAI quote check: 3 of 8 exact, not used alone for any verdict)."),
    ("HyperResearch",
     "HyperResearch (hyperresearch 0.13.3; full tier by hand in the Anthropic, Google, Meta and OpenAI lanes after claude -p returned HTTP 401 on the expired sign-in; Tencent by a nested Pi run on omniroute/ember-1.1-free; browser-fetcher skipped, no real browser)",
     "All five lanes completed with run verify PASSED and finish done (OpenAI redone at the full 16-step tier, light run preserved in stage4/run-light/); no new admitting pair anywhere. Anthropic: Ultra Fable pair discordant. OpenAI: GPT-6.3 Astra Plus stays single-observer. Tencent: China Hy4 flash coefficients found on 1823/133811."),
]

ALL_PROVIDER_ENTRY = {
    "searchedOn": CUTOFF,
    "scope": ("December all-provider four-stage search (O222) for the v3.13.0 release: every cohort model "
              "(Claude Fable 5.2, Claude Haiku 5.5, Claude Opus 5.5; GPT-6 Luna, GPT-6.1 Terra, GPT-6.1 Sol, "
              "GPT-6.2 Sol, GPT-6.2 Astra, GPT-6.3 Astra; Gemini 4 Neon, Gemini 4 Carbon; Muse Ember 1.1, Muse Ember; "
              "Tencent Hy4 Flash; efforts pool, O87) on every listed first-party plan of Anthropic, OpenAI, Google, "
              "Meta and Tencent, window 2026-11-17..2026-12-17 (E213). Per-lane records: "
              "research/2026-12-17-ember-1-1-admission/plan/{anthropic,openai,google,meta,tencent}/."),
    "record": "research/2026-12-17-ember-1-1-admission/plan/",
    "providers": ALL_PROVIDERS,
    "models": ALL_MODELS,
    "plans": ALL_PLANS,
    "reached": ("provider pricing, help, release-note and docs pages (archived with SHA-256); SemiAnalysis article "
                "re-read (O130); Hacker News Algolia; Reddit via Arctic Shift (partly HTTP 422/429); Bluesky; "
                "GitHub issue/code search; Google AI developer forum; OpenAI community; X posts by id via fxtwitter; "
                "Meta trackers (NavHur/slopsubs); Tencent Cloud docs (intl 1300/81315-81318, China 1823/*); "
                "AI Coding Daily and Wokey as cross-checks. " + SUPPLEMENT_NOTE),
    "unreachable": ("reddit.com directly (HTTP 403; mirror used); X search and Threads search (login walls); "
                    "Bluesky search API (HTTP 403 in the Anthropic lane); LINUX DO and Zhihu (Cloudflare, not "
                    "automated); PullPush (403); Arctic Shift subreddit grids partly HTTP 422/429 or 400; "
                    "Reddit 2026-12-13..17 in the Meta lane (not reached, stated as a gap); claude -p (HTTP 401, "
                    "expired sign-in on the Mac, so HyperResearch ran by hand / by nested Pi as recorded per stage)"),
    "changesFound": ("research/2026-12-17-ember-1-1-admission/plan/*/README.md and reports.json: OpenAI GPT-6.3 Astra launch "
                     "2026-12-11 (limit, benign, model-scoped, factor 3.0); OpenAI Chat/Work shared meter 2026-12-14 (metering, "
                     "logged); Anthropic purchased-credit expiry in force 2026-12-07 (credit, adverse for purchased credits only); "
                     "Google Carbon API list price $2/$10 -> $4/$20 on 2026-12-01 (price, unclear) and reported quota-weight doubling "
                     "(metering, aggregator-sourced, logged); Tencent Hy4 flash coefficient promotions (metering, logged); "
                     "Meta Muse Code 'video creation' metering wording (E365, metering-only, logged); SemiAnalysis 2026-12-14 X post "
                     "on GPT-6.3 Astra recorded as a watch item only (O40, not the selected article, changes nothing)."),
    "qualifyingNewReports": 0,
    "qualifyingNewReportsNote": ("no new concordant weekly or monthly pair on any cell in the 2026-11-17..2026-12-17 window. "
                                 "Already-admitted pairs stand (GPT-6.2 Sol/Astra on ChatGPT Plus and Gemini 4 Neon on Google AI Pro, "
                                 "O223; the owner's O234 Muse Ember 1.1 Power reading; the O235 Wokey Claude medians admitted by main's "
                                 "v3.12.0). GPT-6.3 Astra x ChatGPT Plus has one firm eligible observer (AI Coding Daily, 2026-12-12); "
                                 "Tencent Hy4 Flash has none on any Token Plan tier. Anthropic cells: Huryn and Apprehensive readings "
                                 "are single-observer in their cells and the Ultra Fable pair is discordant (O86)."),
    "stages": [
        {"stage": stage, "actualStage": actual,
         "record": "; ".join(STAGE_RECORDS[p][i] for p in ALL_PROVIDERS),
         "outcome": outcome}
        for i, (stage, actual, outcome) in enumerate(STAGE_OUTCOMES)
    ],
}

MUSE_CODE_ENTRY = {
    "searchedOn": "2026-12-12",
    "targetedCells": True,
    "scope": ("Targeted four-stage search (O222/O224) of Muse Ember 1.1 and Muse Ember on every Muse Code tier "
              "(Everyday $5, High $15, Power $50, Maximum $200); readings dated 2026-10-02 or later."),
    "record": "research/2026-12-12-muse-code-four-stage/",
    "providers": ["Meta"],
    "models": ["Muse Ember 1.1", "Muse Ember"],
    "plans": ["Muse Code Everyday", "Muse Code High", "Muse Code Power", "Muse Code Maximum"],
    "reached": "extended web search plus GitHub, Hacker News and Reddit sweeps; Meta docs, product and pricing pages; NavHur/slopsubs",
    "unreachable": "linux.do (403); X and Threads search (login walls; 15 of 16 X posts fetched by id); Bluesky public AppView (403 at the edge); GitHub code search (needs a login); stage-3 Arctic Shift grid stopped partway",
    "changesFound": "research/2026-12-12-muse-code-four-stage/README.md: no fee or limit-size change; the Ember 1.1 API free week 2026-12-08..15 (API only) and the 2026-10-12 metering fix are context; the 'video creation' wording was first seen after this search (E365)",
    "qualifyingNewReports": 0,
    "qualifyingNewReportsNote": ("one measured Ember 1.1 Everyday weekly reading from one observer (NavHur/slopsubs A1, about $6.40 a week) "
                                 "and one Ember 1.0 five-hour reading (A2, never converted, O80/O82); no second independent observer on any tier; "
                                 "the owner's O234 Power reading of 2026-12-16..17 is recorded separately and is already routed"),
    "stages": [
        {"stage": "plain web search", "actualStage": "plain web search (extended web search)",
         "record": "research/2026-12-12-muse-code-four-stage/stage1/README.md",
         "outcome": "found A1 and A2, both from one observer (NavHur/slopsubs, one Everyday subscription)"},
        {"stage": "Claude's Deep Research", "actualStage": "Claude's Deep Research (anthropic-skills:deep-research, three researcher lanes plus a writer)",
         "record": "research/2026-12-12-muse-code-four-stage/stage2/README.md",
         "outcome": "no second observer; found the masc null reading and the developing-today pooled figures (no model or tokens, not convertible)"},
        {"stage": "Silver Bullet's Deep Research", "actualStage": "Silver Bullet's Deep Research (silver-deep-research, deep mode)",
         "record": "research/2026-12-12-muse-code-four-stage/stage3/README.md",
         "outcome": "no second observer; strict claim check passed (17 factual claims supported); Reddit grid partial as recorded"},
        {"stage": "HyperResearch", "actualStage": "HyperResearch (hyperresearch 0.13.3, full profile, own venv and vault outside the repo)",
         "record": "research/2026-12-12-muse-code-four-stage/stage4/README.md",
         "outcome": "99 archived pages, hashes match; no second observer; nearest miss (Qiita token counts on a free route) carries no plan gauge"},
    ],
}

# Typed change records (O99/O105/O111), appended to reportEligibilityProfile.partitionSplits.
# Only limit/price records split; credit/availability flag; metering/reset are logged (O99-O112).
CHANGE_RECORDS = [
    {"provider": "OpenAI", "plans": CHATGPT, "modelIds": ["gpt-6.3-astra"], "date": "2026-12-11", "type": "limit", "direction": "benign",
     "announcedFactor": 3.0,
     "basis": "provider announcement (O77, O101): OpenAI's GPT-6.3 Astra launch post (2026-12-11), \"We're increasing GPT-6.3 Astra usage by 3x compared to GPT-6.2 Astra for ChatGPT Plus, Pro, and Business users\" (archived plan/openai/stage4/archive/x-thsottiaux-2131473806346813510.json; pricing page Plus row GPT-6.3 Astra 18-150 vs GPT-6.2 Astra 6-50 local messages/5h); model-scoped to GPT-6.3 Astra (E360), so it splits only GPT-6.3 Astra cells; factor 3.0 is vs GPT-6.2 Astra's allowance, not vs other models. Eligible GPT-6.3 Astra readings before this date (none in the window) would sit in the earlier partition."},
    {"provider": "OpenAI", "plans": CHATGPT, "date": "2026-12-14", "type": "metering",
     "basis": "provider announcement (O77): OpenAI release notes 2026-12-14 and help article 20001625: \"Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex ... Your usage for ChatGPT and Codex will be measured in tokens\"; no per-plan sizes published, so logged as metering (O99), splits nothing. GitHub reports of a lower per-token multiplier after the merge are unpriced observer claims; if confirmed at a later release with sizes, E4/O167 re-types it then (flagged in plan/openai/README.md)."},
    {"provider": "OpenAI", "plans": CHATGPT, "date": "2026-12-12", "type": "reset",
     "basis": "thsottiaux, X, 2026-12-12 04:09:55 UTC (\"Reset landed\"); the Codex reset tracker lists an \"all\" reset on 2026-12-12 (archived plan/openai/stage4/): a documented periodic reset record (O112/O156/O196); a reading spanning it carries the across-resets flag and counts as usual. No GPT-6.3 Astra verdict changes either way (plan/openai/stage4/README.md Part D)."},
    {"provider": "Anthropic", "plans": ["Claude Pro", "Claude Max 5x", "Claude Max 20x"], "date": "2026-12-07", "type": "credit", "direction": "adverse",
     "basis": "provider announcement (O77, O99, O111): Anthropic usage-credits help page (announced 2026-11-26, in force 2026-12-07): usage credits purchased on or after 2026-12-07 expire 12 months after purchase; credits bought before do not expire; plan allowances untouched. Typed credit: flags and blocks routes resting on purchased credits (Fable 5.2 on Pro only, which has no included-allowance route in any case); no partition split for included allowances. Supersedes the announcedChanges entry of 2026-11-26 at this release (announcedChanges rule). Archived plan/anthropic/stage1/archive/anthropic-usage-credits.html."},
    {"provider": "Google", "plans": ["Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x"], "modelIds": ["gemini-4-carbon"], "date": "2026-12-01", "type": "price", "direction": "unclear",
     "basis": "provider API list price (ai.google.dev pricing, archived plan/google/stage1/archive/gemini-api-pricing.txt): Gemini 4 Carbon $2/$10/$0.10 -> $4/$20/$0.20 per 1M on 2026-12-01. Google publishes no quota-dollar figure and does not state whether the plan meter tracks the list price, so direction is unclear (O196); not a plan-fee change. Scoped to Gemini 4 Carbon."},
    {"provider": "Google", "plans": ["Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x"], "modelIds": ["gemini-4-carbon"], "date": "2026-12-01", "type": "metering",
     "basis": "NOT a provider announcement (O99/O101): Wokey (aggregator) reports Google doubled Carbon's Antigravity quota weight 1.5x -> 3x list at about 13:30 UTC 2026-12-01 (factor 0.5 as the aggregator states it, shown in the lane record, not verified against a Google source); observer GitHub #2199 measured Carbon at about 3x Neon per dollar on the 5h meter. Logged as metering: flags nothing and splits nothing (LOGGED_TYPES). Neon unchanged. Archived plan/google/stage2/archive/wokey.html."},
    {"provider": "Google", "plans": ["Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x"], "date": "2026-12-01", "type": "reset",
     "basis": "reported one-time global reset of Antigravity Gemini quotas on 2026-12-01 (about 06:19 UTC per research/2026-12-03-recapture/plan/freshness/README.md): a documented reset record (O112/O156); a reading spanning it carries the across-resets flag. The 2026-11-23 9to5Google article predates it and is context only."},
    {"provider": "Google", "plans": ["Google AI Pro", "Google AI Ultra 5x", "Google AI Ultra 20x"], "modelIds": ["gemini-4-argon", "gemini-3-8-flash"], "date": "2026-11-30", "type": "availability",
     "basis": "Gemini 4 Argon and Gemini 3.8 Flash leave Antigravity on 2026-11-30 (9to5Google 2026-11-23 article; the current models table no longer lists Argon's paid-plan rows). Scoped to these two non-cohort model ids, so it flags no Neon or Carbon route (applies() scopes by modelIds); typed availability, flags without splitting (O105)."},
    {"provider": "Meta", "plans": ["Muse Code Everyday", "Muse Code High", "Muse Code Power", "Muse Code Maximum"], "date": "2026-12-17", "type": "metering",
     "basis": "E365 (editorial, undated change, first seen 2026-12-17; the record date is the first-seen day, not a change date): Meta's Muse Code subscriptions docs page now lists \"video creation\" among the uses that share the plan allowance (\"including coding, image generation, video creation and 3D asset creation\"), against \"including coding, image generation and 3D asset creation\" in the 2026-11-26, 2026-12-02 and 2026-12-12 snapshots; first seen between 2026-12-12 and 2026-12-17, no size, window or date of change stated. Metering-only (O83/O99): it changes what draws on the meter, not the allowance's size and not a credit grant (O111 does not apply), so it is logged, splits nothing and flags nothing. Disclosed beside the O234 route. Archived plan/meta/stage4/archive/dev-meta-products-muse-code.html (subscriptions page wording in plan/meta/stage1/archive/meta-subscriptions.html)."},
    {"provider": "Tencent", "plans": ["Token Plan Personal Lite", "Token Plan Personal Standard", "Token Plan Personal Pro", "Token Plan Personal Max"], "modelIds": ["tencent-hy4-flash"], "date": "2026-12-04", "type": "metering",
     "basis": "provider announcement (O77, O101) on Tencent's intl pricing page (doc 1300/81316): Hy4 flash Promotion 1 coefficient change (list 10.938/43.906/0.469 -> 9.625/38.638/0.413 credits per 1M, factor 0.88) for 2026-12-04 00:00 to 2026-12-16 12:00 Beijing, after the 50% promotion of 2026-11-16..12-03. A metering-only coefficient move (O99): logged, splits nothing; no Hy4 flash limit, plan price, allotment or availability change was found since 2026-11-26. Archived plan/tencent/stage2/archive/tencent-doc-intl-1300-81316.html."},
    {"provider": "Tencent", "plans": ["Token Plan Personal Lite", "Token Plan Personal Standard", "Token Plan Personal Pro", "Token Plan Personal Max"], "modelIds": ["tencent-hy4-flash"], "date": "2026-12-16", "type": "metering",
     "basis": "provider announcement (O77, O101) on Tencent's intl pricing page (doc 1300/81316): \"After the promotion ends, the credit prices of applicable models will revert to the list prices shown in Credit Deduction Prices\"; the revert to list (9.625 -> 10.938) is recorded at the printed Promotion 1 end instant. Metering-only (O99): logged, splits nothing. Archived plan/tencent/stage2/archive/tencent-doc-intl-1300-81316.html."},
]

GPT63_IDS = ["gpt-6.3-astra", "gpt-6.3-astra-medium", "gpt-6.3-astra-high", "gpt-6.3-astra-xhigh", "gpt-6.3-astra-persistent"]
CHATGPT_PLANS = {"ChatGPT Plus": "plus", "ChatGPT Pro 100": "pro100", "ChatGPT Pro 200": "pro200", "ChatGPT Pro 500": "pro500"}


def _flags(**kw):
    base = {k: False for k in ("provisional", "mixedModel", "modelUnstated", "tierUnstated", "lowerBound", "aggregator", "challenged", "derived", "anomaly")}
    base.update(kw)
    return base


def _row(ident, provider, plan, model_id, stage, observer, url, report_date, unit, low, high, note, archive, *,
         window_start=None, window_end=None, window_stated=False, effort=None, why="", eligible=False, sources=None, **flags):
    out = {"id": ident, "provider": provider, "plan": plan, "modelId": model_id, "stage": stage,
           "windowStart": window_start, "windowEnd": window_end or report_date, "windowStated": window_stated}
    out.update(_flags(**flags))
    out.update({"observer": observer, "effort": effort, "url": url, "reportDate": report_date, "unit": unit,
                "valueLower": low, "valueUpper": high, "note": note,
                "source": sources or [f"research/2026-12-17-ember-1-1-admission/plan/{provider.lower()}/reports.json"],
                "recorderReading": {"eligibleInPartition": eligible, "why": why}, "archive": archive})
    return out


def _arch(file_rel, url, sha, fetched=None, span=None):
    a = {"file": file_rel, "url": url, "sha256": sha}
    if fetched: a["fetchedAt"] = fetched
    if span: a["span"] = span
    return a


def new_reports(existing_ids):
    """The E3 lanes' new reports, tabulated with the engine's flags. Ids already present are replaced by id."""
    P = "research/2026-12-17-ember-1-1-admission/plan"
    rows = []
    # --- OpenAI: GPT-6.3 Astra Plus single firm observer + derived weekly (not admitted) ---
    rows.append(_row(
        "aicodingdaily-plus-gpt63astra-wk", "OpenAI", "ChatGPT Plus", "gpt-6.3-astra", "S1", "AI Coding Daily",
        "https://aicodingdaily.com/subscription-usage", "2026-12-12", "week", 120.31, 170.86,
        "AI Coding Daily fixed 20-prompt coding run at Low/Medium/High effort (list-price costs $5.98/$7.82/$15.88), weekly meter read before and after (4%/6%/12%); the weekly hull $120.31-$170.86 is the runner's arithmetic over the whole-percent gauge (E3 OpenAI lane, reports.json). One firm eligible observer; no second window-stated weekly observer, so the cell does not pass (O86/O124).",
        _arch(f"{P}/openai/stage1/archive/aicodingdaily-subscription-usage.html", "https://aicodingdaily.com/subscription-usage",
              "68c3fcd25fb424b5dba1d5d9972324068da2f84074dffd54f8bd108bf4c85ac7", "2026-12-17T05:04:57Z"),
        window_start="2026-12-12", window_end="2026-12-12", window_stated=True, effort="low/medium/high",
        why="single firm weekly observer in window; cell needs a second concordant observer (O86)", eligible=True,
        sources=[f"{P}/openai/reports.json", f"{P}/openai/stage1/README.md"]))
    rows.append(_row(
        "individualplus2011-plus-gpt63astra-table", "OpenAI", "ChatGPT Plus", "gpt-6.3-astra", "S1", "IndividualPlus2011",
        "https://www.reddit.com/r/codex/comments/", "2026-12-12", "week", 106.8, 106.8,
        "Observer's table: 5-hour $17.80 measured; the $106.80 weekly figure is his own 5h x6 derivation with no measurement window stated (O194 timing-unresolved for the week; the 5h reading stays 5h, O82). Not admitted.",
        _arch(f"{P}/openai/stage1/archive/arctic-author-IndividualPlus2011.json", "https://www.reddit.com/r/codex (Arctic Shift author pull)",
              "0d5fd77db4e92811edb5d493ace3a054b8b49632132b3cb7b0e7668fab0aa02b"),
        window_start=None, window_end="2026-12-12", window_stated=False,
        why="weekly figure is a 5h derivation with no stated window (O194/O82)", eligible=False, derived=True,
        sources=[f"{P}/openai/reports.json"]))
    # --- Meta: A1 weekly single observer, A2 five-hour, owner O234 pair carrier ---
    rows.append(_row(
        "slopsubs-a1-ember11-everyday-wk", "Meta", "Muse Code Everyday", "muse-ember-1-1", "S1", "NavHur/slopsubs (PedroNavHur)",
        "https://raw.githubusercontent.com/NavHur/slopsubs/main/research/plans.md", "2026-12-08", "week", 6.181, 6.639,
        "44 review sessions on 2026-12-08 (150.8M cached input, 7.9M fresh input, 2.68M output; $1.79 at list), weekly gauge 35% -> 63% (whole-percent gauge, 27-29 points): $6.40 a week ($6.18-$6.64), $27.74 a month, 5.55x the $5 fee. Single observer; inside the Ember 1.1 API free week (plan gauge still moved). No pair.",
        _arch(f"{P}/meta/stage1/archive/gh-slopsubs-plans-md.txt", "https://raw.githubusercontent.com/NavHur/slopsubs/main/research/plans.md",
              "fbc7fa76657c0f600863691b0b98fb9cd527c8f5852bb5047d40beff2fde50d3"),
        window_start="2026-12-08", window_end="2026-12-08", window_stated=True, effort="high",
        why="single weekly observer; no second observer on any tier (O86)", eligible=True,
        sources=[f"{P}/meta/reports.json", f"{P}/meta/stage1/README.md"]))
    rows.append(_row(
        "slopsubs-a2-ember10-everyday-5h", "Meta", "Muse Code Everyday", "muse-ember", "S1", "NavHur/slopsubs",
        "https://api.github.com/repos/NavHur/slopsubs/pulls/84", "2026-11-16", "5h", 1.157, 1.62,
        "10 runs on 2026-11-16, about $0.0405 at list (upper bound, cache state unknown), 3% (2.5-3.5) of the five-hour window: $1.35 per five hours. A five-hour figure never converts to a billing period (O80/O82).",
        _arch(f"{P}/meta/stage1/archive/gh-slopsubs-pr84.json", "https://api.github.com/repos/NavHur/slopsubs/pulls/84",
              "3a8da7a5449e299c18b0945ed59eb4b09257e83eec2f6af37fba5c34a9a8ea74"),
        window_start="2026-11-16", window_end="2026-11-16", window_stated=True, effort="high",
        why="five-hour unit only (O80/O82); never converted", eligible=True,
        sources=[f"{P}/meta/reports.json"]))
    rows.append(_row(
        "owner-ember11-power-wk", "Meta", "Muse Code Power", "muse-ember-1-1", "S1", "ValueRank owner (own Muse Code account)",
        "research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md", "2026-12-17", "week", 126.0, 139.0,
        "Owner's own Muse Code Power reading (O234): weekly dashboard readings 3-6% against API-priced spend (8,933 calls, about 96% cache) imply a $126-139/week allowance; monthly x52/12 gives $546-602, i.e. 10.92-12.05x on the $50 fee. Counts as an admitted concordant report pair by O234 standing and is already routed (muse-code-power-muse-ember-1-1-owner-reading, priced at the 10.92x lower bound); it is not a second observer for any other cell. Dated on the cutoff day, not after it.",
        _arch(f"{P}/meta/reports/archive/owner-muse-power-value-2026-12-17.md", "repo:research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md",
              "5142a8fbcd0a0981505fcdc9c835792b27c2bf3debc8277293883cb02f43630a", "2026-12-17T01:20:00Z"),
        window_start="2026-12-16", window_end="2026-12-17", window_stated=True,
        why="admitted pair by O234 owner standing (10.92 <= 1.20 x 12.05); already routed, priced at the lower bound", eligible=True,
        sources=[f"{P}/meta/reports.json", "research/2026-12-17-muse-ember-1-1-plan-reading/2026-12-17-muse-power-value.md"]))
    # --- Anthropic: Huryn (already present ids huryn-max-* keep; tabulate only the new Ultra readings) ---
    rows.append(_row(
        "apprehensive-ultra-fable52-wk", "Anthropic", "Claude Max 20x", "claude-fable-5-2", "S2", "Apprehensive_Sky5123 (Reddit)",
        "https://www.reddit.com/r/Anthropic/comments/1yazhu4/", "2026-12-02", "week", 712.0, 712.0,
        "Same 4-week fit as the Opus reading: 'Fable: $712' for a full week at API list prices (author states Fable rests on the fewest points; whether $712 is the full-week value or the 50%-cap value is not stated, so it is tabulated as the author states it). Tested against orwamahmoud's provisional full-week equivalent ($1,049-1,162): discordant (1,049.09 > 1.20 x 712 = 854.40, O86, on every basis). One firm observer; the cell admits nothing.",
        _arch(f"{P}/anthropic/stage2/archive/arctic-author-Apprehensive_Sky5123.json", "https://www.reddit.com/r/Anthropic/comments/1yazhu4/",
              "96b9f21e28ccd2bedd88ebf436fe506583300c872c319877ad1f77b1f8cd1e49", "2026-12-17T05:11:16Z"),
        window_start=None, window_end="2026-12-02", window_stated=False,
        why="one firm observer in the fit; pair with orwamahmoud is discordant under O86 on every basis", eligible=True,
        sources=[f"{P}/anthropic/reports.json"]))
    rows.append(_row(
        "orwamahmoud-ultra-fable52-wk", "Anthropic", "Claude Max 20x", "claude-fable-5-2", "S1", "orwamahmoud (Bluesky)",
        "https://api.bsky.app/xrpc/app.bsky.feed.getPostThread?uri=at://did:plc:777yavg663dyqac5dozgdcjh/app.bsky.feed.post/3n4l6cmn6xs2r&depth=2", "2026-12-13", "week", 1049.09, 1161.77,
        "'I used my entire weekly Fable allowance (50% of my $200/month Claude plan's weekly limit) overnight' (tokens 5,836 input, 3.66M output, 9.39M cache writes, 1.421B cache reads; stated $563.43 for the half week, repriced $524.55-$580.89 at list; full-week equivalent x2 tabulated). Tier inferred from the $200 price, so provisional: listed, never one of two admitting reports. Discordant with Apprehensive under O86.",
        _arch(f"{P}/anthropic/stage1/archive/bsky-orwamahmoud-fable-thread.json", "https://api.bsky.app/xrpc/app.bsky.feed.getPostThread?uri=at://did:plc:777yavg663dyqac5dozgdcjh/app.bsky.feed.post/3n4l6cmn6xs2r&depth=2",
              "084364105a6696246aef4f7bd5e280073a909f4babf8849e94e9a04c76a3a51a", "2026-12-17T05:09:09Z"),
        window_start=None, window_end="2026-12-13", window_stated=False,
        why="tier inferred from price (provisional); pair discordant under O86", eligible=False, provisional=True, tierUnstated=True,
        sources=[f"{P}/anthropic/reports.json"]))
    rows.append(_row(
        "apprehensive-ultra-opus55-wk-2026-12-02", "Anthropic", "Claude Max 20x", "claude-opus-5-5", "S2", "Apprehensive_Sky5123 (Reddit)",
        "https://www.reddit.com/r/ClaudeCode/comments/1yb0jdd/", "2026-12-02", "week", 2480.0, 2480.0,
        "4-week fit over about 22 meter readings: 'A full week (100%) of my limit bought roughly: Opus: $2,480 of API-price usage'. Exact span dates not stated (overlaps the window). Concordant with the admitted O218 pair advisers (WuM1ha1nho $2,000-2,800; gianfrugo $2,600-2,617.60) under the 1.20 test, but admits nothing new: the O218 pair is out of window and kept by O127, and O235's Wokey route outranks the controlled measurement in any case. One observer.",
        _arch(f"{P}/anthropic/stage2/archive/arctic-author-Apprehensive_Sky5123.json", "https://www.reddit.com/r/ClaudeCode/comments/1yb0jdd/",
              "96b9f21e28ccd2bedd88ebf436fe506583300c872c319877ad1f77b1f8cd1e49", "2026-12-17T05:11:16Z"),
        window_start=None, window_end="2026-12-02", window_stated=False,
        why="one observer in window; O218 pair kept by O127 and outranked by O235 Wokey; admits nothing new", eligible=True,
        sources=[f"{P}/anthropic/reports.json"]))
    # --- Google: no new reports tabulated (lanes' candidates are all 5h/mixed/tier-unstated/anomaly; the
    # admitted Neon Pro pair members and Huryn Ultra 5x single report are already in the table). ---
    return [r for r in rows if r["id"] not in existing_ids or True]


def _replace_by_id(items, new_items):
    ids = {i["id"] for i in new_items}
    return [i for i in items if i["id"] not in ids] + new_items


def main():
    routes = json.loads(ROUTES_PATH.read_text())
    ep = routes["evidencePolicy"]
    log = ep["searchLog"]
    def has_entry(key):
        return any(e.get("searchedOn") == key[0] and e.get("targetedCells") == key[1] and not e.get("singleProvider") for e in log)
    if not any(e.get("searchedOn") == CUTOFF and not e.get("targetedCells") and not e.get("singleProvider") for e in log):
        log.append(copy.deepcopy(ALL_PROVIDER_ENTRY))
    if not any(e.get("searchedOn") == "2026-12-12" and e.get("targetedCells") for e in log):
        log.append(copy.deepcopy(MUSE_CODE_ENTRY))
    ep["reportingWindow"] = {"start": "2026-11-17", "end": CUTOFF}
    ep["searchCutoff"] = CUTOFF
    routes["asOf"] = CUTOFF
    # Announced-change status roll: the Anthropic credit expiry is now in force (typed record below).
    for item in (ep.get("announcedChanges") or {}).get("items", []):
        if item.get("provider") == "Anthropic" and "purchased" in (item.get("change") or ""):
            item["status"] = "in force from 2026-12-07; typed as a credit record in reportEligibilityProfile.partitionSplits at v3.13.0 (E4c)"
    splits = ep["reportEligibilityProfile"]["partitionSplits"]
    def split_key(s):
        return (s["provider"], s["date"], s["type"], tuple(s.get("modelIds") or ()), tuple(s.get("plans") or (s.get("meterFamily"),)))
    have = {split_key(s) for s in splits}
    added_records = 0
    for rec in CHANGE_RECORDS:
        if split_key(rec) not in have:
            splits.append(copy.deepcopy(rec)); added_records += 1
    # SemiAnalysis re-read (O130): the Anthropic lane re-read the selected article 2026-12-17.
    semi = routes["sourceEvidence"]["semianalysis"]
    rereads = semi.setdefault("rereads", [])
    if not any(r.get("readOn") == CUTOFF for r in rereads):
        f = PLAN / "anthropic" / "stage1" / "archive" / "semianalysis-anthropic-subscriptions.html"
        digest = hashlib.sha256(f.read_bytes()).hexdigest() if f.exists() else ""
        rereads.append({"readOn": CUTOFF,
                        "result": "the selected SemiAnalysis article page was fetched again (public part) in the E3 Anthropic lane for the v3.13.0 re-capture; no revision to the transcribed figures was found (the GPT-6.3 Astra figures in SemiAnalysis's 2026-12-14 X post are a different, unselected source and change nothing, O40; see the watch item below). Within 30 days of the cutoff (O130).",
                        "file": "research/2026-12-17-ember-1-1-admission/plan/anthropic/stage1/archive/semianalysis-anthropic-subscriptions.html",
                        "sha256": digest, "fetchedAt": "2026-12-17T05:05:42Z"})
    # Watch item (O40): SemiAnalysis's 2026-12-14 X post on GPT-6.3 Astra is not the selected article.
    watch = semi.setdefault("watchItems", [])
    if not any(w.get("date") == "2026-12-14" for w in watch):
        watch.append({"date": "2026-12-14", "provider": "OpenAI", "model": "GPT-6.3 Astra",
                      "change": "SemiAnalysis X post: ChatGPT Pro 200 carries $10,474/month of GPT-6.3 Astra at API prices (52x the $200 fee; GPT-6.2 Astra $3,538 for comparison), archived plan/openai/stage4 (E3 OpenAI lane).",
                      "status": "watch item only (O40): the post is not the owner-selected SemiAnalysis article (2026-10-07), so it changes nothing: no GPT-6.3 Astra route rests on it, and the O45 lower-of routes stand. Counter-evidence in the E3 OpenAI lane (openai/codex #67942, about 1.06x per token on Pro) is likewise not admitted."})
    # GPT-6.3 Astra O45 routes (clone the GPT-6.1 Terra lower-of template per plan).
    # E4f (O209 M2): the O234 route note still carried its pre-admission wording ("after the 2026-12-03 cutoff /
    # moves no ranking / Muse Ember 1.1 is not in the cohort"). At v3.13.0 Ember 1.1 is admitted, so the route
    # prices Muse Ember 1.1 (max)'s Plan rows (AGENTS.md O234 amendment). Rewrite that sentence idempotently.
    for r in routes["routes"]:
        if r["id"] == "muse-code-power-muse-ember-1-1-owner-reading" and "moves no ValueRank ranking" in (r.get("notes") or ""):
            r["notes"] = r["notes"].replace(
                "Dated 2026-12-17, after the 2026-12-03 release cutoff: it ages as fresh and moves no ValueRank ranking (Muse Ember 1.1 is not in the cohort; O233 for Muse Ember 1.0 is unchanged).",
                "Dated 2026-12-17, on the v3.13.0 cutoff day: it ages as fresh. It moved no ValueRank ranking while Muse Ember 1.1 was outside the cohort; since the 2026-12-17 admission (v3.13.0) it prices Muse Ember 1.1 (max)'s Plan rows in the ValueRank and Frontier Leaders rankings (O233 for Muse Ember 1.0 is unchanged and still on hold).")
    by_id = {r["id"]: r for r in routes["routes"]}
    template = {r["plan"]: r for r in routes["routes"] if r["modelIds"] == ["gpt-6.1-terra"]}
    added_routes = 0
    for cid in GPT63_IDS:
        for plan, slug in CHATGPT_PLANS.items():
            rid = f"chatgpt-{slug}-{cid}-common-gpt-assumption"
            if rid in by_id:
                continue
            t = template[plan]
            r = copy.deepcopy(t)
            r["id"] = rid
            r["modelIds"] = [cid]
            r["checkedOn"] = CUTOFF
            r["notes"] = (
                f"Common GPT user assumption for {cid} on {plan}: the lower of the two SemiAnalysis model-conditional figures "
                f"({t['sourceModel']}'s {t['valueMultiple']}x, donor {t['donorRouteId']}; the other donor's figure is higher). "
                "The owner authorises the same ChatGPT plan multiples for every GPT model; the lower-of selection applies only to GPT rows "
                "without their own figure (owner decision O45, 2026-10-23). It does not measure GPT-6.3 Astra. GPT-6.3 Astra joined the cohort "
                "with the 2026-12-17 re-capture and is offered on paid ChatGPT plans since its 2026-12-11 launch (typed limit/availability "
                "record, factor 3.0 vs GPT-6.2 Astra, in reportEligibilityProfile.partitionSplits); every effort including persistent takes "
                "this route (an allowance is effort-invariant, O87). SemiAnalysis's 2026-12-14 X post on GPT-6.3 Astra (Pro 200, 52x) is not "
                "the selected article and changes nothing (O40, watch item in sourceEvidence.semianalysis.watchItems). Original figures and "
                "workload are retained in sourceEvidence.semianalysis.")
            routes["routes"].append(r)
            by_id[rid] = r
            added_routes += 1
    ROUTES_PATH.write_text(json.dumps(routes, indent=2, ensure_ascii=False) + "\n")

    reports_doc = json.loads(REPORTS_PATH.read_text())
    listed = reports_doc["listedPlans"]
    listed.update({"Token Plan Personal Lite": 7, "Token Plan Personal Standard": 17,
                   "Token Plan Personal Pro": 51, "Token Plan Personal Max": 103})
    # China CNY plans are not listed: the build lists no non-USD plan elsewhere (all listedPlans are USD fees).
    rows = new_reports({r["id"] for r in reports_doc["reports"]})
    reports_doc["reports"] = _replace_by_id(reports_doc["reports"], rows)
    REPORTS_PATH.write_text(json.dumps(reports_doc, indent=2, ensure_ascii=False) + "\n")

    # E4f (O209 M6/M7): price_records.json review/effectiveFromBasis are maintained in the data file itself
    # (the earlier E4c suffix claiming thirteen unverified rows was superseded by E366 and removed there);
    # this script no longer appends to `review`, so re-running it cannot re-add the stale text.
    prices = json.loads(PRICES_PATH.read_text())
    _stale = " E4c (v3.13.0): the E4b review stands"
    if _stale in (prices.get("review") or ""):
        prices["review"] = prices["review"].split(_stale)[0].rstrip()
        PRICES_PATH.write_text(json.dumps(prices, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"addedRecords": added_records, "addedRoutes": added_routes,
                      "reports": len(reports_doc["reports"]), "splits": len(splits)}, indent=1))


if __name__ == "__main__":
    main()
