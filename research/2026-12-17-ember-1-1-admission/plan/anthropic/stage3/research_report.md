# Silver Bullet Deep Research — Anthropic plan allowances (stage 3, deep mode)

## Report Metadata
- Workflow: WF-SILVER-DEEP-RESEARCH (FS-SILVER_DEEP_RESEARCH), mode deep, research_type default.
- Question: Anthropic allowances in window 2026-11-18..2026-12-17 plus O167 freshness since 2026-11-26.
- Retrieval: curl fallback (search-cli not installed); archives in stage1/stage2 of the lane folder.


Figures are quoted; arithmetic is labelled **[arith]**. Window for reports: 2026-11-18..2026-12-17 (E213). Five-hour figures never convert (O80/O82); weekly→monthly ×52/12.

## Executive summary
No (model × plan) cell has two independent concordant in-window weekly/monthly reports, so no cell passes admission from this search alone. One single-observer Ultra Opus weekly point exists ($2,480/week). The two Ultra Fable candidates are discordant under O86 **[arith]** (see §4). No Anthropic limit, price or metering change since 2026-11-26 other than purchased usage credits expiring from 2026-12-07 [6], which does not touch included allowances.

## 1. Plan terms
- "5x Pro usage every 5 hours and every week" [1]; "10x Pro usage every week" [1].
- "Fable, paid with usage credits" [2] on Pro; "Fable included, up to half your weekly limit" [3] on Max.
- "On Pro plans, standard seats on Team plans, and standard seats on legacy seat-based Enterprise plans, all three models run on pay-as-you-go usage credits." [4]
- "Claude Fable 5.2 For demanding reasoning and long-horizon agentic work $8 / MTok $40 / MTok $10 / MTok $16 / MTok $0.20 / MTok" [S-APIPRICE]
- "usage credits purchased on or after December 7, 2026 expire 12 months after the purchase date" [S-CREDITS]

## 2. End-user reports in window
- Ultra Opus: "4 weeks of my $200 Ultra usage. Every time the weekly meter went up (about 22 readings)" [7]; "Opus: $2,480 of API-price usage" [7] for a full week.
- Ultra Fable (same observer): "Fable: $712" [8].
- Ultra Fable (second observer): "used my entire weekly Fable allowance (50% of my $200/month Claude plan" [9]; "1.43B Fable 5.2 tokens" [9] ≈ $563.43 stated for the half-week.
- Ultra Fable exhaustion (third observer, lower-bound component): "my separate weekly Fable limit went to 99%" [10]; "341M cache-read tokens on Fable from subagents alone" [10].
No priced Haiku 5.5, Pro or Max 5x reading was found in stages 1–3.

## 3. SemiAnalysis (controlled, not end-user)
The selected article was re-read 2026-12-17; stripped text matches the 2026-12-03 pin except subscriber count. Its Opus 5.5 figures (58.9x Pro, 57.25x Max 5x, 58.63x Max 20x) remain the controlled-measurement basis for standing routes; they are not counted as end-user reports here.

## 4. Per-cell verdicts [arith where shown]
- Fable 5.2 × Pro: no included allowance (credits only) — no cell report possible.
- Fable 5.2 × Max 5x: 0 reports.
- Fable 5.2 × Max 20x: Apprehensive $712/week (full-week fit) vs Mahmoud half-week $563.43 → full-week equivalent $1,126.86; repriced band $1,049.09–$1,161.77. Largest lower $1,049.09 > 1.20 × $712 = $854.40 → **discordant (O86 fails)**; also meter definitions differ. No admission.
- Haiku 5.5 × Pro/Max 5x/Max 20x: 0 priced reports.
- Opus 5.5 × Pro: 0 in-window priced reports. × Max 5x: 0. × Max 20x: 1 point $2,480/week (monthly equivalent $10,746.67 **[arith]** ×52/12), no second observer → no pair.

## Introduction
This report answers one question for the December ValueRank re-capture: what do end users measurably get, at API list prices, for each Claude model on each first-party Claude plan, and did Anthropic change any limit, price or metering rule after 2026-11-26? It is stage 3 (Silver Bullet Deep Research, deep mode) of a four-stage search; stages 1–2 archives are the retrieval base and every quote below was checked as an exact substring of its archived copy.

## Methodology
Mode `deep`, research type `default`, all nine phases through DR-PACKAGE with two critique cycles (`critique.md`). search-cli was not installed, so retrieval fell back to curl against public endpoints (HN Algolia, Arctic Shift, Bluesky, Anthropic pages, GitHub), recorded in `run_manifest.json`. Claims were verified with the skill's `verify_claim_support.py` (9 factual claims supported, 0 unsupported after one synthesis sentence was retyped; log in `validation/`).

## Main Analysis
See sections 1–4 above: plan terms and prices, in-window end-user reports, the SemiAnalysis controlled re-read, and per-cell O86 verdicts with labelled arithmetic.

## Synthesis
The evidence agrees: Anthropic changed no included-allowance limit or price in the window; the only in-force change is purchased-credit expiry. End-user measurement in the window is thin — one observer's Ultra fit and one overnight Fable exhaustion — and the two Ultra Fable values contradict each other under the 1.20× rule, so measurement definitions (separate Fable meter vs whole weekly meter) matter more than sampling noise here.

## Limitations
Arctic Shift grid partial (HTTP 422/429 on most subreddit×term cells); comment trees for the key posts timed out; LINUX DO, Zhihu, X search and YouTube were not reached in stages 1–3; Mahmoud's tier is inferred from the $200 price; Apprehensive's Fable fit rests on the fewest points by the observer's own caveat.

## Recommendations
Admit no new cell from this search alone. Keep standing SemiAnalysis-based routes unless E4's recorder finds an in-window concordant pair in the full report table. Record the 2026-12-07 credit expiry as a typed credit change (no partition split). Task stage 4 and E4 with the Max 5x and Haiku gaps and with a second Ultra observer.

## Bibliography
[1] Anthropic, Claude pricing (Max 5x / Ultra terms) — https://claude.com/pricing
[2] Anthropic, Claude pricing (Pro Fable credits line) — https://claude.com/pricing
[3] Anthropic, Claude pricing (Max Fable inclusion) — https://claude.com/pricing
[4] Anthropic, Claude Fable models on your plan — https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
[5] Anthropic, API pricing — https://platform.claude.com/docs/en/about-claude/pricing
[6] Anthropic, Manage usage credits for paid Claude plans — https://support.claude.com/en/articles/12429409-manage-usage-credits-for-paid-claude-plans
[7] Apprehensive_Sky5123, Ultra weekly fit (Reddit r/Anthropic 1yazhu4, via Arctic Shift author history)
[8] Apprehensive_Sky5123, Ultra Fable fit (same measurement, via Arctic Shift)
[9] orwamahmoud, Fable exhaustion (Bluesky, 2026-12-13)
[10] ExplanationFull1531, Ultra Fable exhaustion (Reddit r/ClaudeAI 1yloga6, via Arctic Shift)
[11] SemiAnalysis, Anthropic Subscriptions Offer 5x+ (selected article, re-read 2026-12-17) — https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x
