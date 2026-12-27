# Silver Bullet Deep Research — OpenCode Go plan allowances (stage 3, deep mode)

## Report Metadata
- Workflow: WF-SILVER-DEEP-RESEARCH (FS-SILVER_DEEP_RESEARCH), mode deep, research_type default.
- Question: OpenCode Go cohort-model allowances in window 2026-11-27..2026-12-27 (GPT-6 Luna, Muse Ember 1.1, disputed Tencent Hy4 Flash × Go / Go Plus / Go Teams) plus Part A freshness since 2026-12-17.
- Retrieval: curl fallback (search-cli not installed); archives in stage1/stage2 of the lane folder.

Figures are quoted; arithmetic is labelled **[arith]**. Window for reports: 2026-11-27..2026-12-27. Five-hour figures never convert (O80/O82); weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); a reading spanning a global reset is excluded (O112); efforts pool (O87).

## Executive summary
No (model × Go plan) cell has any eligible in-window report, let alone two concordant ones, so no cell passes admission from end-user reports. OpenCode Go publishes per-model dollar limits instead: GPT-6 Luna $15/$60/$20 and Muse Ember 1.1 $60/$240/$65 (Go/Go Plus/Go Teams) in the model-list API [5][6], while the API row `hy4-flash` is named "Hy4.1 flash" [6] — a different name and release date from the AA cohort model "Tencent Hy4 Flash" [8], so it gets no route (O8) [11]. The meter is one shared allowance: "The **5-hour limit** is 20% of your monthly allowance." [1] and "The **weekly limit** is 50% of your monthly allowance." [2], and "Switching models draws from the same allowance." [4]. Since 2026-12-17 the only cohort-relevant changes are Ember 1.1's addition (2026-12-16) and the non-cohort Argon limit cut; no cohort model's limit changed.

## 1. Plan terms
- "The **5-hour limit** is 20% of your monthly allowance." [1]
- "The **weekly limit** is 50% of your monthly allowance." [2]
- "Availability is limited to regions permitted by Meta" [3] (Muse Ember 1.1 caveat).
- "Switching models draws from the same allowance." [4]
- The API lists `"id":"hy4-flash"` [5] named Hy4.1 flash [6] with `"monthly_usage":{"go":100` [7]; the AA cohort page is titled "Tencent Hy4 Flash" [8]. Same token prices, different version name/date — O8 dispute.
- Tracker tooling confirms the meter shape without measuring one model: "OpenCode Go monthly bars are missing the pace tick" [9].
- An HN observer on OpenCode Go gives only a relative-price remark: "I use OpenCode Go and a MuseCode Everyday subscription" [10] — unpriced, mixed-provider; screened out in stage 2.
- An independent rename note records: "\"Hy4 flash\" → \"Hy4.1 flash\"" [11].

## 2. End-user reports in window
- GitHub tracker candidates (t3code #44647, OpenUsage #5, agent-orchestrator #11076, CLIProxyAPI plugin, smooth #114): readers of the usage endpoint; none ties its author's meter move to API dollars for one named cohort model on one named tier. Aggregator/tooling (A) — excluded.
- jcode #2754: catalogue parsing bug, no meter reading — excluded.
- HN 2026-12-17 comment: relative pricing + "unlimited" anecdote, two providers — excluded (unpriced, mixed).
- Bluesky 2026-12-03: DeepSeek weekly exhaustion, unpriced, non-cohort — excluded.
No gauge+dollars pair for one named cohort model on one named Go tier exists in stages 1–3. Provider-published quotas (the $15/$60 limits) are terms, never measurements.

## 3. Per-cell verdicts [arith where shown]
- GPT-6 Luna × Go / Go Plus / Go Teams: 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable) (O86 n/a). Published limits $15/$60/$20 stand as Part A terms.
- Muse Ember 1.1 × Go / Go Plus / Go Teams: 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable) (O86 n/a). Model added 2026-12-16; published limits $60/$240/$65.
- Disputed Hy4.1 flash row × Go / Go Plus / Go Teams: 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable); row not credited to cohort Tencent Hy4 Flash (O8).

## Introduction
This report answers one question for the December ValueRank refresh: what do end users measurably get, at API list prices, for the cohort models OpenCode Go serves on each Go plan, and did OpenCode Go change any limit, price, metering or availability term since 2026-12-17? It is stage 3 (Silver Bullet Deep Research, deep mode) of a four-stage search; stages 1–2 archives are the retrieval base and every quote below was checked against its archived copy (10/11 raw-exact; the 11th, the Bluesky rename quote, is JSON-escaped in the raw bytes and exact against the parsed post text, see README.md).

## Methodology
Mode `deep`, research type `default`, all nine phases through DR-PACKAGE with two critique cycles (`critique.md`). search-cli was not installed, so retrieval fell back to curl against public endpoints (HN Algolia, Bluesky, OpenCode Go docs/API, GitHub), recorded in `run_manifest.json`. Quotes were verified against the stage-1/2 archived copies (10/11 raw-exact after one correction to the archived bytes; the 11th exact against the parsed text after JSON unescaping, see README.md); claims were verified with the skill's `verify_claim_support.py` (log in `validation/`).

## Main Analysis
See sections 1–3 above: plan terms and the O8 dispute, in-window candidates and their screens, and per-cell verdicts.

## Synthesis
The evidence agrees across the provider docs, the model-list API, and independent tracker tooling: OpenCode Go's allowance is a published per-model dollar cap on a shared meter, and end users in reached venues measured the meter's existence (tracker tools) but never priced one cohort model's share of it. The Hy4-flash naming dispute is corroborated independently (API name + Bluesky rename note vs AA title). The question reopens next window only if a single-model priced reading appears; the published limits are handled by Part A routes (O198/E375/E378), not by this search.

## Limitations
Reddit was unreachable in all stages so far (Arctic Shift down); X search unavailable. A priced single-model Go reading on Reddit or X would not have been seen. GitHub search totals are large (millions); screening covered the top-ranked hits and targeted model-named queries, stated in stage 2 queries.

## Recommendations
Admit no cell from this search. Record the typed Part A changes in reports.json (Argon adverse limit; Kimi benign limit carried over; Ember 1.1 availability; DeepSeek 1214 relabel/supersession note; Hy4.1 O8 disposition). Keep the published-limit routes as the Go basis (O198). Task stage 4 with a final Reddit/X hunt, a fresh API re-read, and independent re-screening.

## Bibliography
[1] OpenCode, Go docs (5-hour limit 20%) — https://opencode.ai/docs/console/go.md
[2] OpenCode, Go docs (weekly limit 50%) — https://opencode.ai/docs/console/go.md
[3] OpenCode, Go docs (Muse Ember 1.1 region caveat) — https://opencode.ai/docs/console/go.md
[4] OpenCode, Go docs (shared allowance) — https://opencode.ai/docs/console/go.md
[5] OpenCode, Go model-list API (hy4-flash id) — https://opencode.ai/inference/go/v1/models
[6] OpenCode, Go model-list API (Hy4.1 flash name) — https://opencode.ai/inference/go/v1/models
[7] OpenCode, Go model-list API (hy4-flash monthly_usage go 100) — https://opencode.ai/inference/go/v1/models
[8] Artificial Analysis, Tencent Hy4 Flash — https://artificialanalysis.ai/models/tencent-hy4-flash
[9] pingdotgg, t3code PR 44647 (monthly pace tick) — https://github.com/pingdotgg/t3code/pull/44647
[10] HN comment 2026-12-17 (OpenCode Go + MuseCode use) — https://hn.algolia.com/api/v1/search_by_date?query=Hy4+flash+OpenCode+Go
[11] Bluesky post 2026-12-26 (hy4-flash rename) — https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=Hy4.1+flash+OpenCode+Go
