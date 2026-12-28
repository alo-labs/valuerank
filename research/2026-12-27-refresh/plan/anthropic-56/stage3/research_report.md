# Silver Bullet Deep Research — Anthropic 5.6 plan allowances (stage 3, deep mode)

## Report Metadata
- Workflow: WF-SILVER-DEEP-RESEARCH (FS-SILVER_DEEP_RESEARCH), mode deep, research_type default.
- Question: Anthropic 5.6 allowances in window 2026-11-27..2026-12-27 plus Part A freshness with/since the 2026-12-21 launch and since 2026-12-17.
- Retrieval: curl fallback (search-cli not installed); archives in stage1/stage2 of the lane folder.

Figures are quoted; arithmetic is labelled **[arith]**. Window for reports: 2026-11-27..2026-12-27. Five-hour figures never convert (O80/O82); weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); a reading spanning a global reset is excluded (O112).

## Executive summary
No (model × plan) cell has any eligible in-window report, let alone two concordant ones, so no cell passes admission. The only priced meter-tied measurement found (GitHub #119769) mixes Opus 5.5/5.6, Fable 5.2 and Sonnet+Haiku and uses the free banked reset inside its span, so it is excluded under O112 and mixed-model for every cell. Anthropic changed three terms with the 5.6 launch [1][2][5]: temporary 2x limits to 2027-01-03, one banked reset usable to 2026-12-24, and both models' availability on all paid plans including Pro [3]; API prices are unchanged [4]. No standing limit, price or metering change since 2026-12-17 was found.

## 1. Plan terms
- "We’re offering up to twice the usage on eligible Pro, Max, Ultra, Team, and seat-based Enterprise plans from today (December 21) until January 3 at 4 p.m. PT." [1]
- "Most users who were already on an eligible plan by then will also get one free banked reset of their usage limits today, to be used by December 24 at 11:59 p.m. PT." [2]
- "models are available on all paid plans and surfaces, and free users have access to Sonnet 5.6 by default." [3]
- "Both models are priced the same as their predecessors: Opus 5.6 costs $4 per million input tokens and $20 per million output tokens; Sonnet 5.6 costs $2 per million input tokens and $10 per million output tokens." [4]
- "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far on Pro, Max, Ultra, Team and seat-based Enterprise plans." [5]
- "During the offer, what you use counts half as much toward your five-hour and weekly limits." [6]
- "5x Pro usage every 5 hours and every week" [7]; "10x Pro usage every week" [8] (standing ratios, unchanged).

## 2. End-user reports in window
- GitHub #119769 (pruthvi-itribe, Ultra): "valued at the current API list prices per model (input, 5m and 1h cache writes, cache reads, output)" [10]; "Limit reset used, Dec 22, about 16:30" [9]. Model mix Opus 5.5/5.6 + Fable 5.2 + Sonnet/Haiku — mixed (M), reset-spanning (O112 excluded).
- GitHub #119994 (Adzvokatix): "after I used my free holiday limit reset: 7% weekly" — percentages only, no dollars; not a report.
- GitHub #119229 (sangelji): "Weekly limit reset on 2026-12-21 05:00 UTC." — meter reported stuck at 59–60%; 5.6 split unstated; not usable.
- Bluesky/HN stage-1/2 sweeps: launch news and unpriced percentages only (e.g. fur1os "70% of my weekly claude limit, with a free reset just sitting there"). No gauge+dollars pair for one named 5.6 model on one named tier.
No priced Pro, Max 5x, Free, Team or Enterprise reading was found in stages 1–3.

## 3. Timing constraint (structural)
Both 5.6 models launched 2026-12-21, so any dated 5.6 reading lies in 2026-12-21..2026-12-27 — entirely inside the temporary 2x limits (to 2027-01-03) and overlapping the banked-reset grant (usable to 2026-12-24). Under O112 a reset-spanning reading is excluded; a 2x-window reading measures doubled limits and cannot stand for the standing allowance without correction the source does not state. This, not search volume alone, is why the 5.6 cells are empty this window.

## 4. Per-cell verdicts [arith where shown]
- Opus 5.6 × Pro / Max 5x / Max 20x: 0 eligible reports (O86 n/a). 
- Sonnet 5.6 × Pro / Max 5x / Max 20x: 0 eligible reports (O86 n/a).
- Free (Sonnet 5.6 default): 0 priced reports. Team standard/premium: 0 priced reports. Enterprise (usage at API rates): no allowance to measure.

## Introduction
This report answers one question for the December ValueRank refresh: what do end users measurably get, at API list prices, for Claude Opus 5.6 and Claude Sonnet 5.6 on each first-party Claude plan, and did Anthropic change any limit, price, metering, credit or availability term with or since the 5.6 launch or since 2026-12-17? It is stage 3 (Silver Bullet Deep Research, deep mode) of a four-stage search; stages 1–2 archives are the retrieval base and every quote below was checked as an exact substring of its archived copy.

## Methodology
Mode `deep`, research type `default`, all nine phases through DR-PACKAGE with two critique cycles (`critique.md`). search-cli was not installed, so retrieval fell back to curl against public endpoints (HN Algolia, Bluesky, Anthropic pages, GitHub), recorded in `run_manifest.json`. Quotes were verified as substrings of the stage-1/2 archived copies (12 of 12 after one apostrophe correction); claims were verified with the skill's `verify_claim_support.py` (log in `validation/`).

## Main Analysis
See sections 1–4 above: launch terms and prices, in-window end-user reports and their screens, the structural timing constraint, and per-cell verdicts.

## Synthesis
The evidence agrees across provider pages, the promotion-terms page, and three independent end-user GitHub reports: the launch changed temporary limits and one reset, not standing terms or prices. End-user measurement of the 5.6 models in their first week is confined to mixed-model transcript accounting inside the doubled-limits window, so no cell can be measured this window; the question reopens after 2027-01-03 when limits return to standing rates.

## Limitations
Reddit was unreachable in all stages so far (Arctic Shift down); X search unavailable. A Dec-21–27 single-model priced reading on Reddit or X would not have been seen. The mixed-model GitHub measurement cannot be split into 5.6 cells from its published totals.

## Recommendations
Admit no 5.6 cell from this search. Record the temporary 2x limits and the banked reset as typed change records (limit and reset; the 2x is partition-relevant). Re-run the 5.6 cells after 2027-01-03 when standing limits resume; until then any in-window reading is either O112-excluded (reset) or measures doubled limits. Task stage 4 with a final Reddit/X hunt and a freshness re-check.

## Bibliography
[1] Anthropic, Introducing Claude Opus 5.6 and Claude Sonnet 5.6 (2x holiday limits) — https://www.anthropic.com/news/claude-opus-5-6
[2] Anthropic, Introducing Claude Opus 5.6 and Claude Sonnet 5.6 (banked reset) — https://www.anthropic.com/news/claude-opus-5-6
[3] Anthropic, Introducing Claude Opus 5.6 and Claude Sonnet 5.6 (availability on all paid plans; Sonnet Free default) — https://www.anthropic.com/news/claude-opus-5-6
[4] Anthropic, Introducing Claude Opus 5.6 and Claude Sonnet 5.6 (API prices unchanged) — https://www.anthropic.com/news/claude-opus-5-6
[5] Anthropic, Holiday 2026 usage promotion — https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
[6] Anthropic, Holiday 2026 usage promotion (half-count mechanics) — https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
[7] Anthropic, Claude pricing (Max 5x term) — https://claude.com/pricing
[8] Anthropic, Claude pricing (Ultra 10x term) — https://claude.com/pricing
[9] pruthvi-itribe, GitHub claude-code issue 119769 (reset used Dec 22) — https://github.com/anthropics/claude-code/issues/119769
[10] pruthvi-itribe, GitHub claude-code issue 119769 (list-price valuation method) — https://github.com/anthropics/claude-code/issues/119769
