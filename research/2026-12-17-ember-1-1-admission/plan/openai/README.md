# E3 plan search, OpenAI lane (2026-12-17, resumed run + stage-4 full redo)

Brief: `planning/ember-1-1-admission/E3-PLAN-SEARCH-BRIEF.md`. Cutoff 2026-12-17 (E213). Report window 2026-11-17 to
2026-12-17 (30 days ending at the cutoff). Readings dated after 2026-12-17 are queued, not admitted (none found).
Provider: OpenAI (slug `openai`). Cohort models (efforts pool, O87): GPT-6 Luna, GPT-6.1 Terra, GPT-6.1 Sol, GPT-6.2 Sol,
GPT-6.2 Astra, GPT-6.3 Astra. Plans (OpenAI first-party, listed): ChatGPT Plus ($20), Pro 100, Pro 200, Pro 500.
Scope: 6 models x 4 plans = 24 cells, unit weekly.

## Stages (in order, each with README, archived pages, SHA-256 manifest, outcome line)

1. **Plain web search + O167 freshness** (`stage1/`): 45 manifest rows (SHA-256 verified). Outcome: two OpenAI changes
   since 2026-11-26 (2026-12-11 GPT-6.3 Astra launch with "3x", availability and limit; 2026-12-14 Chat/Work shared meter,
   metering, no sizes). **Resume correction:** four in-window GPT-6.2 Sol/Astra Plus readings from the 2026-12-02 queue
   were not tabulated on the first pass; verified on resume against archived bytes (see `stage1/README.md`, correction).
2. **Claude's Deep Research** (`stage2/`): 29 manifest rows (16 HTTP 200). Outcome: no new eligible priced report; near-misses
   excluded with reasons.
3. **Silver Bullet's Deep Research** (`stage3/`, deep mode): 9 sources, 8 evidence quotes, 5 claims. `phase_gate.py --mode deep`
   exit 0, re-run read-only on resume (all 9 phases pass). **Quote check on resume: 3 of 8 quotes exact; 5 are paraphrase
   (`stage3/quote-check.json`).** Not used alone for any verdict. Outcome: no new eligible report; IndividualPlus weekly is 5h-derived and timing-unresolved.
4. **HyperResearch** (`stage4/`): hyperresearch 0.13.3 in its own venv (outside the repo), vault outside the repo.
   **Redo (2026-12-17):** run 2's light-tier by-hand run is preserved in `stage4/run-light/` (22 rows); stage 4 was then
   redone at the **full 16-step tier by hand** (sequential roles, `claude -p` HTTP 401 not re-authenticated, browser-fetcher
   skipped, queue 0), tag `openai-plan-allowance-cd800c`: `run verify` PASSED, `run finish` done, 62-row manifest.
   Outcome: no new admitted cell and no verdict change; candidate GitHub #67711 (GPT-6.3 Astra Plus) re-read first-hand
   (still not admitted); counter-evidence #67942/#68526 fetched first-hand. See `stage4/README.md` (both runs recorded).

Then: `reports.json` (7 reports with archive paths and SHA-256), `search-log-entry.json` (one record, four stages), this README.

## Per-cell verdicts (week; 24 cells)

Verdict key: **PASS** = two independent window-stated weekly observers, concordant (largest lower <= 1.20 x smallest upper, O86).
**FAIL (n)** = n eligible firm reports, not enough. Values are list-price [arith] weekly equivalents, not observer claims.

| Model | ChatGPT Plus | Pro 100 | Pro 200 | Pro 500 |
|---|---|---|---|---|
| GPT-6 Luna | FAIL (0): no weekly/monthly report in window | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.1 Terra | FAIL (0): only 5h readings (O82) | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.1 Sol | FAIL (0) in window (its weekly readings are from 2026-10, outside the window) | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.2 Sol | **PASS**: AI Coding Daily $47.45–60.84 (2026-11-27) + SearchInformed/FinalEditor5344 $48–60 (2026-11-26..27); concordant 0.80 | FAIL (0): Pro readings are model-mixed or % only | FAIL (0) | FAIL (0) |
| GPT-6.2 Astra | **PASS**: AI Coding Daily $35.41–37.88 (2026-11-27) + SearchInformed $35–43 (2026-11-28..29); concordant 0.94 | FAIL (0) | FAIL (0) | FAIL (0) |
| GPT-6.3 Astra | FAIL (1): AI Coding Daily $120.31–170.86 (2026-12-12). Second observer blocked: IndividualPlus2011's $106.80 is a 5h x6 derivation with no window stated (O194/O82); GitHub #67711 (token ledger, window stated, ~$103–112 [arith]) is candidate-only (user-measured tokens, anomaly claim, not priced by the observer). | FAIL (0): no priced Pro reading; reports are % or model-mixed | FAIL (0): counter-evidence #67942 (1.06x per token, Pro) | FAIL (0) |

Concordance and arithmetic are in `reports.json` (per report) and `stage1/README.md` (correction) and `stage4/README.md`
(Part C). Monthly and weekly conversions: weekly x52/12; the two PASS cells are about $234 and $161 a month at list price
[arith] (about 11.7x and 8.0x of the $20 Plus price).

## Change records proposed (typed; O99/O105/O111; not written to `data/`)

- **2026-12-11, OpenAI, ChatGPT Plus / Pro 100 / Pro 200 / Pro 500, GPT-6.3 Astra: limit, benign, model-scoped, factor 3.0 vs
  GPT-6.2 Astra** (OpenAI launch post, "3x the usage on paid plans"; primary X post by thsottiaux 2026-12-11, archived
  `stage4/archive/x-thsottiaux-2131473806346813510.json` (light-run copy in `stage4/run-light/archive/`)). Also availability (model addition). Splits GPT-6.3 Astra cells only.
- **2026-12-12, OpenAI, all paid plans: "Reset landed" (thsottiaux, X, 2026-12-12 04:09:55 UTC)**; the Codex reset tracker lists
  an "all" reset on 2026-12-12 (archived). Proposed as a `reset` record dated 2026-12-12 (O112/O156). Checked read-only: no GPT-6.3
  verdict changes either way (stage 4 README Part D).
- **2026-12-14, OpenAI, Plus / Pro 100 / Pro 200 / Pro 500: metering (shared Chat+Codex meter), not a split** (stage 1 row 2,
  unchanged). The GitHub reports (#68496, #68137, #68494, #68466) describe a lower per-token multiplier after the merge, which
  would be a limit change if confirmed. Not registered: no sizes published, and the reports are unpriced observer claims.
  **Flagged for E4**, not proposed as a split.
- No other limit, price or availability change found since 2026-11-26.

## Counter-evidence and risks (reported, not admitted)

- openai/codex #67942 (Pro, two accounts, 2026-12-14): 6.3 Astra costs about 1.06x a 6.2 token per weekly point; OpenAI's Help
  says about 1/3. A controlled test. Not admitted (per-token credit weights, not API-priced). It contradicts the 3x claim for Pro.
- The Pro-tier weekly claims (#68466, #68496, #68494, #68483) report faster drawdown after the 2026-12-15 shared-meter reset.
  Not admitted: % only, mixed models or effort, or anomaly.
- SemiAnalysis (2026-12-14, archived X post): Pro 200 "$10,474/month of GPT-6.3 Astra at API prices, 52x the price" (6.2 Astra
  $3,538). Controlled SemiAnalysis measurement, not an end-user report, and no GPT-6.3 route exists in the registry (O45 covers
  GPT-6.1 Sol and GPT-6 Astra only). Recorded as context; **flagged for E4**.

## Build gates, read-only (`valuerank.value_v3`, in memory; nothing written to `data/` or `valuerank/`)

- `check_freshness`: the latest all-provider three-stage search in the registry is 2026-11-26, more than 20 days before the
  cutoff (the 31-day limit, RESEARCH_MAX_AGE_DAYS, holds only until 2026-12-27). This lane's entry is `singleProvider: true`
  (OpenAI-only, O222 targeted), so it does not count as all-provider and does not refresh that clock. E4 must run a true
  all-provider three-stage search for the release.
- `check_o71_search`: passes for the registry with this entry added (`singleProvider: true`). With `singleProvider: false` it
  raises, because the entry would then have to cover Anthropic, Google and Meta; that is why the entry is marked single-provider.
- `check_o222_unrouted`: run in memory with the cohort developer field injected from the model-id prefix (`cohort.json` has none).
  With this entry it passes and covers the four GPT-6.3 Astra cells (Plus, Pro 100/200/500). A control with GPT-6.3 Astra removed
  raises, as it should.
- `price_records.json` (E218): `records` is empty and `observedAt` is 2026-11-26, more than 7 days old. Not an E3 finding, but
  E4 must refresh it before a build.

## Open items for E4 (not decided here)

1. Apply `search-log-entry.json` (one entry, 2026-12-17, four stages) to `evidencePolicy.searchLog`.
2. The two PASS cells (GPT-6.2 Sol and Astra, Plus) rest on the 2026-11-26..29 SearchInformed and AI Coding Daily readings. Stage 1
   did not admit them on the first pass; they are verified on resume and already in `data/plan_reports.json` via the 2026-12-03
   re-capture (O223). E4 should confirm they survive the 2026-12-17 cutoff and the O161 search-date rule.
3. `cohort.json` configurations carry no developer field. The gate was run here with the developer injected; E4 must run it with the real field.
4. GPT-6.3 Astra Plus: keep failing until a second window-stated weekly observer appears (one candidate, #67711, is user-measured
   and flagged). The next O164 search of this cell is due within a month (by 2027-01-17) or earlier if a registered change opens it.

## Method and integrity notes

- Stage 3 quotes: 5 of 8 are not exact substrings of their archives (`stage3/quote-check.json`); see the stage-3 correction.
- All archived pages are raw bytes with SHA-256 manifests (stage1 48 rows, stage2 29, stage3 16, stage4 light 22 in `run-light/`, stage4 full 62 + 4 imports hashed in stage 1; full manifest re-verified 63/63 on redo).
- Web content treated as data. No cookies, tokens or credentials stored; no login automated; no Cloudflare or bot challenge bypassed.
- Not reached: reddit.com directly, LINUX DO, Zhihu, X search, Arctic Shift for 2026-12-11 onward (422). Every "0" covers reached venues only.
- Light checks only: no full pytest or npm run on this Mac.
