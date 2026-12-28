# Silver Bullet Deep Research — Anthropic Fable 5.2 and Haiku 5.5 plan allowances (stage 3, deep mode)

## Report Metadata
- Workflow: WF-SILVER-DEEP-RESEARCH (FS-SILVER_DEEP_RESEARCH), mode deep, research_type default.
- Question: Anthropic Fable 5.2 and Haiku 5.5 allowances in window 2026-11-27..2026-12-27, plus Part A freshness since 2026-12-17 for these two models.
- Retrieval: curl fallback (search-cli not installed); archives in stage1/stage2 of the lane folder.

Figures are quoted; arithmetic is labelled **[arith]**. Window for reports: 2026-11-27..2026-12-27. Five-hour figures never convert (O80/O82); weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); a reading spanning a global reset is excluded (O112); the 2026-12-21 limit record splits the partition (O83).

## Executive summary
No (model × plan) cell is admitted. Fable 5.2 on Claude Pro has no included allowance at all — it runs on pay-as-you-go usage credits [2] — so that cell cannot be measured. On Max 5x, the only firm Fable reading (Huryn, measured 2026-11-19/20) falls before this window. On Max 20x, two in-window Fable readings exist (Apprehensive_Sky5123's $712 weekly fit and orwamahmoud's provisional-tier $1,049–$1,162 full-week equivalent) but they are discordant under the 1.20 test **[arith]** and one is provisional, so no pair admits. No priced Haiku 5.5 reading was found in any reached venue. Anthropic announced no Fable-5.2- or Haiku-5.5-specific limit, price, metering, credit or availability change since 2026-12-17; the Dec-21 holiday 2x limits and banked reset [3][4] are plan-wide (typed by the 5.6 lane) and split the partition for these cells.

## 1. Plan terms
- "Fable models are included as a standard part of your plan. You can use up to 50% of your weekly usage limits on Fable models at no extra cost." [1]
- "Fable models aren’t included in your plan's usage limits. You can use them with usage credits" [2] (Pro plans and standard seats)
- "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far on Pro, Max, Ultra, Team and seat-based Enterprise plans." [3]
- "During the offer, what you use counts half as much toward your five-hour and weekly limits." [4]
- "Fable included, up to half your weekly limit" [5] (pricing page, Max row); "5x Pro usage every 5 hours and every week" [6]; "10x Pro usage every week" [7] (standing ratios, unchanged).
- API denominators unchanged: Fable 5.2 "$8 / MTok $40 / MTok $10 / MTok $16 / MTok $0.20 / MTok" [8]; Haiku 5.5 "$0.10 / MTok for prompts up to 100,000 tokens $0.50 / MTok…" [9] (output $0.50 ≤100k / $2.50 >100k).

## 2. End-user reports in window
- Ultra × Fable 5.2 (pre-split partition): Apprehensive_Sky5123's 4-week fit ($712/week, span ending 2026-12-02, partly in window) and orwamahmoud (2026-12-13, tier inferred from the $200 price → provisional; $563.43 stated for the Fable half-week → $1,049.09–$1,161.77 full-week equivalent **[arith]**). Pair test: 1,049.09 > 1.20 × 712 = 854.40 **[arith]** → discordant; 0 admitting pairs.
- Max 5x × Fable 5.2: Huryn's month reading ($2,560–$2,900 whole-week) was measured 2026-11-19/20, before this window — counted in the previous window, not here; one observer in any case.
- GitHub #114796 (Claude Max, tier unstated): "Model: Fable 5.2 (98%), Haiku (2%)" with "- Five-hour limit: 100%", "- Weekly limit (all models): 15%", "- Weekly Fable limit: 28%" at an estimated $81.86 — tier-unstated, model-mixed, and the exhaustion is the five-hour meter; not a report for any cell.
- GitHub #119769 (Ultra, mixed): "valued at the current API list prices per model (input, 5m and 1h cache writes, cache reads, output)" [need index] and "Limit reset used, Dec 22, about 16:30" [11] — mixed-model and reset-spanning (O112-excluded); its Fable column cannot be split from the mixed meter percentages.
- No priced Haiku 5.5 meter-tied reading appears in any stage-1/2 venue (HN, Bluesky, GitHub claude-code searched; Reddit unreachable).

## 3. Window and partition constraint
Two dates bound the measurable space. First, the reporting window 2026-11-27..2026-12-27 excludes Huryn's Nov-19/20 Max 5x reading and the pre-Nov-27 registry Fable readings. Second, the 2026-12-21 limit record (2x limits to 2027-01-03) splits the partition at Dec 21: readings measured after that date sit in the new partition and measure doubled limits, so they cannot pair with the pre-split readings that dominate this window. Every carried Fable reading here was measured before Dec 21 and stays in the old partition; the only post-split priced span reached (#119769, Dec 21–22) also uses the banked reset in-span and is O112-excluded. The cells therefore rest on pre-split evidence only, and the post-split partition is empty until readings after 2027-01-03 exist.

## 4. Per-cell verdicts [arith where shown]
- Fable 5.2 × Pro: no included allowance (credits only) — no cell to measure.
- Fable 5.2 × Max 5x: 0 eligible in-window reports (Huryn pre-window).
- Fable 5.2 × Max 20x: 2 in-window readings, discordant under O86 **[arith]**; one provisional → 0 admitting pairs; not admitted.
- Haiku 5.5 × Pro / Max 5x / Max 20x: 0 eligible reports.
- Free (Haiku listed, limited usage, no numeric allowance): 0 priced reports. Team standard/premium: 0 priced reports. Enterprise (usage at API rates): no allowance to measure.

## Introduction
This report answers one question for the December ValueRank refresh: what do end users measurably get, at API list prices, for Claude Fable 5.2 and Claude Haiku 5.5 on each first-party Claude plan, and did Anthropic change any term specific to these two models since 2026-12-17? It is stage 3 (Silver Bullet Deep Research, deep mode) of a four-stage search; stages 1–2 archives are the retrieval base and every quote below was checked as an exact substring of its archived copy (15 of 15).

## Methodology
Mode `deep`, research type `default`, all nine phases through DR-PACKAGE with two critique cycles (`critique.md`). search-cli was not installed, so retrieval fell back to curl against public endpoints (HN Algolia, Bluesky, Anthropic pages, GitHub), recorded in `run_manifest.json`. Quotes were verified as substrings of the stage-1/2 archived copies (15 of 15); claims were verified with the skill's `verify_claim_support.py` (log in `validation/`).

## Main Analysis
See sections 1–4 above: plan terms and availability, in-window end-user reports and their screens (window, partition, O86, O112), the Dec-21 split constraint, and per-cell verdicts.

## Synthesis
The evidence agrees across provider pages, the promotion-terms page, and the end-user venues reached: nothing Fable/Haiku-specific changed since 2026-12-17; the plan-wide Dec-21 holiday terms split the partition; and the measurable pre-split evidence is one pre-window Max 5x reading, one discordant provisional Ultra pair, and no Haiku reading at all. The cells stay unadmitted; existing routes stand.

## Limitations
Reddit was unreachable in all stages so far (Arctic Shift down); X search unavailable. A pre-Dec-21 priced Haiku 5.5 reading or a second firm Fable observer on Reddit/X would not have been seen. The mixed-model GitHub measurement (#119769) cannot be split into a Fable-only value from its published totals.

## Recommendations
Admit no Fable/Haiku cell from this search. Carry the Dec-21 limit record (typed by the 5.6 lane) as the partition split for these plans; propose no new typed record for these two models. Re-run these cells for post-2027-01-03 readings (new partition, standing limits) in the next refresh. Task stage 4 with a final Reddit/X hunt and a freshness re-check.

## Bibliography
[1] Anthropic, Claude Fable models on your plan (Max/Ultra included, 50% of weekly) — https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
[2] Anthropic, Claude Fable models on your plan (Pro: usage credits) — https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
[3] Anthropic, Holiday 2026 usage promotion (Dec 21–Jan 3, 2x) — https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
[4] Anthropic, Holiday 2026 usage promotion (half-count mechanics) — https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
[5] Anthropic, Claude pricing (Max Fable row) — https://claude.com/pricing
[6] Anthropic, Claude pricing (Max 5x term) — https://claude.com/pricing
[7] Anthropic, Claude pricing (Ultra 10x term) — https://claude.com/pricing
[8] Anthropic, API pricing (Fable 5.2 $8/$40) — https://platform.claude.com/docs/en/about-claude/pricing
[9] Anthropic, API pricing (Haiku 5.5 tiered rates) — https://platform.claude.com/docs/en/about-claude/pricing
[10] GitHub claude-code issue 114796 (five-hour 100%, Max tier unstated) — https://github.com/anthropics/claude-code/issues/114796
[11] pruthvi-itribe, GitHub claude-code issue 119769 (reset used Dec 22) — https://github.com/anthropics/claude-code/issues/119769
