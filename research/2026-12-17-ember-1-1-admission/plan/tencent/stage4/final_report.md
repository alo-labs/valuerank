# Tencent Hy4 Flash on Token Plan Personal: terms verified, eligible meter reports absent (as of 2026-12-17)

## Executive summary

Tencent Cloud sells Token Plan Personal subscriptions that list Hy4 flash on every personal tier, in both its international (USD) and China (CNY) programmes. This stage verified those terms independently from live fetches archived byte-exact with SHA-256 manifests: international tiers cost 7, 17, 51, and 103 USD per month for 1,000, 2,600, 7,900, and 15,900 credits [1]; China Hy tiers cost 28, 78, 238, and 468 CNY per month for 560, 1,560, 4,760, and 9,360 credits [2]. Hy4 flash list credit coefficients are 10.938 (non-cached input), 43.906 (output), and 0.469 (cached input) credits per million tokens [3], with a 50 percent promotion from 2026-11-16 to 2026-12-03 and a reduced Promotion 1 from 2026-12-04 to 2026-12-16 12:00 Beijing time, after which list prices were restored [3]. China credit coefficients were not found despite a targeted hunt and are reported as not found, never borrowed from the international table.

No eligible end-user report was found. Across Hacker News, Bluesky, GitHub, Reddit via the Arctic Shift mirror, and V2EX, no dated post in 2026-11-17 to 2026-12-17 ties a Token Plan credit meter to tokens or API-priced dollars for Hy4 Flash alone on one named tier [4][5][6]. Provider coefficients and allotments are subscription terms, not measurements, and are never counted as eligible reports. Every per-cell verdict below is therefore zero independent eligible reports, with terms reported separately in Part A.

## 1. Part A: Token Plan Personal Tiers, Coefficients, and Changes Since 2026-11-26

### International Personal tiers (USD, Singapore region)

The international overview page, last updated 2026-12-16, states verbatim in substance: Lite Plan USD 7/month, Standard Plan USD 17/month, Pro Plan USD 51/month, Max Plan USD 103/month, with usage limits per subscription month of 1000, 2600, 7900, and 15900 credits respectively [1]. It then states: "All four tiers support the following models," and lists Hy4 flash (model ID hy4-flash) first [1]. Credits obey a strict monthly rule: "Credits not used during the applicable monthly billing period are forfeited at the end of that period and may not be carried forward, transferred, or redeemed in any subsequent period" [1]. On exhaustion, "it will be automatically restored in the next cycle" and no other balance is consumed [1]; the FAQ adds that after exhaustion "subsequent calls will fail and return an error" and will not switch to pay-as-you-go [7]. Each root account may hold only one Token Plan at a time and must share quota across sub-accounts [1][7]. The model library is explicitly dynamic: models "may be added, replaced, upgraded, adjusted in availability, or gradually discontinued" with advance notice for discontinuations [1].

### International Hy4 flash credit coefficients and promotions

Credits consumed per request equal cached-input tokens times the cached coefficient, plus non-cached input tokens times the non-cached coefficient, plus output tokens times the output coefficient, plus cache-write tokens times the cache-write coefficient, all divided by 1,000,000 [3]. For Hy4 flash the standing list table gives 10.938, 43.906, and 0.469 credits per million tokens for non-cached input, output, and cached input, with no cache-write coefficient [3]. Two promotions modified those prices inside the report window. From November 16, 2026 to December 3, 2026, 22:59:59 Beijing Time, Hy4 flash invocation fees were "settled at 50% (50% off) of the list price," giving 5.469, 21.953, and 0.234 [3]. Promotion 1 then ran "00:00:00 December 4, 2026 to 12:00:00 December 16, 2026 (Beijing time)" at 9.625, 38.638, and 0.413 [3]. The same page states the revert rule: "After the promotion ends, the credit prices of applicable models will revert to the list prices" [3]. Because the page was updated on 2026-12-16 after the promotion end time and still presents list prices as standing, with no Hy4 flash extension row, the committed reading is that Hy4 flash reverted to list coefficients on 2026-12-16 at 12:00 Beijing time [3]. This is an inference from the update timestamp plus the stated revert rule, held at medium-high confidence; a post-December-16 extension announcement would overturn it.

[Arith — provider-derived ceiling, not a measurement and not an eligible report] At list output coefficient 43.906 credits per million tokens, a Max plan's 15,900 credits could buy at most about 362 million output tokens in a month if every credit were spent on output (15,900 / 43.906 × 1,000,000); at the 50 percent promotional output coefficient of 21.953 the same allotment implies about 724 million. Equivalent ceilings follow mechanically for every tier and column. These ceilings describe what the published terms could deliver; they say nothing about what any user observed.

### China Hy and General tiers (CNY)

The China TokenHub Token Plan personal page, last updated 2026-12-15, lists Hy Token Plan tiers at 28 CNY/month for 560 credits (Lite), 78 CNY/month for 1,560 credits (Standard), 238 CNY/month for 4,760 credits (Pro), and 468 CNY/month for 9,360 credits (Max), and states that all four tiers support Hy4 flash among the Hy models [2]. The General (通用) Token Plan on the same page lists 39, 99, 299, and 599 CNY per month for 780, 1,980, 5,980, and 11,980 credits, also including Hy4 flash [2]. Both programmes switched to credit deduction from 2026-08-31 17:00 Beijing time [2]. The China FAQ confirms the operational rules mirror the international ones: quota refreshes in the next subscription month or on upgrade, exhaustion fails rather than converting to pay-as-you-go, and one API key serves both programmes with deduction from whichever package supports the called model [8]. China pay-as-you-go TokenHub pricing for Hy4 flash is 0.5 CNY per million input tokens, 2 CNY per million output tokens, and 0.02 CNY per million cache-hit tokens, with a launch promotion at 50 percent until 2026-11-30 12:00 Beijing time [9]. Artificial Analysis independently lists Tencent API pricing at 0.07 USD per million input tokens and 0.28 USD per million output tokens [10], consistent with the brief denominator of 0.07, 0.281, and 0.003 USD.

China Hy4 flash credit coefficients were not found. The China documentation navigation names a dedicated deduction-rules page, and the China FAQ cross-references it [2][8], but a targeted hunt across neighbouring document IDs and titles did not locate a readable coefficient table in this stage. The correct entry is therefore "not found," and international coefficients must not be presented as China values: the allotments themselves differ (for example Max 15,900 credits internationally versus 9,360 on China Hy), so numeric transfer is unjustified.

### Typed changes since 2026-11-26

| ID | Date / effective (Beijing) | Plans | Models | Type | Direction and factor | Verbatim anchor |
|---|---|---|---|---|---|---|
| tencent-hy4flash-promo50-end-2026-12-03 | Promotional use ends 2026-12-03 22:59:59 | Intl Personal Lite/Standard/Pro/Max | Hy4 flash | metering | Adverse vs promo (coefficients ×2 to list); unchanged vs standing list | "settled at 50% (50% off) of the list price" [3] |
| tencent-hy4flash-promo1-start-2026-12-04 | 2026-12-04 00:00:00 | Intl Personal all tiers | Hy4 flash | metering | Benign vs list (input factor 9.625/10.938 = 0.880) | "00:00:00 December 4, 2026 to 12:00:00 December 16, 2026 (Beijing time)" [3] |
| tencent-hy4flash-promo1-revert-2026-12-16 | 2026-12-16 12:00:00 | Intl Personal all tiers | Hy4 flash | metering | Adverse vs Promo1 (factor 1/0.880 relative); unchanged vs list | "will revert to the list prices" [3] |
| tencent-china-hy4flash-payg-promo-end-2026-11-30 | Promotional use ends 2026-11-30 12:00:00 | China TokenHub PAYG (denominator only) | Hy4 flash | metering (payg) | Adverse vs promo; unchanged vs catalogue | "按目录价格的 50% 结算" until 2026-11-30 12:00 [9] |

No Hy4 flash limit (five-hour figures are never converted in this programme, and no such limit was found), tier-price, credit-allotment, or availability change since 2026-11-26 was found on either the international or the reachable China pages. The three international metering events above are the complete Hy4-flash-specific list inside the freshness window.

### Other-model changes (not Hy4 Flash)

Three dated changes in the same documents belong to other models and must not be filed as Hy4 flash changes. The international model list marks "DeepSeek-V4-Flash Official Release (Vendor Direct) (to be discontinued on December 10, 2026)" [1]. The deduction-rules page states that "Kimi K3 now supports cache writes, which will be counted toward plan credit deduction starting from 00:00:00 Beijing Time on November 20, 2026" [3]. The China Hy model list marks Hy3 as to be discontinued on 2026-12-30 and notes that Hy3 preview requests auto-route to Hy3 [2]. Typing these correctly matters: each is an availability or metering change for its own model only.

## 2. Part B: End-User Meter Reports, 2026-11-17 to 2026-12-17

An eligible report must be dated 2026-11-17 to 2026-12-17, opened in full, concern one model (Hy4 Flash), name one Token Plan tier, and tie a credit meter (credits used, balance, or percent) to tokens or API-priced dollars over the same span. Provider-published coefficients are terms and are never presented as eligible reports. Five-hour figures never convert; weekly figures convert to monthly only by multiplying by 52/12, declared separately.

This stage swept Hacker News via Algolia (including the full 2026-11-17 Hy4 Flash thread), Bluesky via searchPosts, GitHub issue search, Reddit via the Arctic Shift mirror, and V2EX. The strongest candidates each fail exactly one eligibility leg. On Hacker News, users report using Hy4 Flash via OpenRouter and quote dollar task costs, with no Token Plan meter and no named Token Plan tier [4]. On Bluesky, the only Token Plan meter anecdotes remain the nafnlaus posts about a 103 USD plan running DeepSeek and GLM models in August and September 2026 — wrong models and outside the window [5]. In-window Bluesky Hy4 flash posts quote third-party pay-as-you-go or free-route prices, not Token Plan credits [6]. GitHub results for Hy4 flash plus Token Plan are provider-catalogue and inference-infrastructure items, with no user meter-versus-tokens report in the opened hits [11]. Arctic Shift returned HTTP 422 timeouts on retry this stage, so the Reddit verdict rests on the stage 1 LocalLLaMA sweep plus the absence of any Reddit candidate in the other venue sweeps; X, LINUX DO, and Zhihu were not reached (login or bot walls, never bypassed).

| Observer / venue | Date | Plan and model as stated | Quoted figures | Eligibility |
|---|---|---|---|---|
| HN commenters, thread 50538184 [4] | 2026-11-17 to 2026-11-19 | OpenRouter / OpenCode; Hy4 Flash | "using this model via openrouter"; 0.13 USD for 43 questions | Ineligible: wrong plan, no Token Plan meter |
| nafnlaus, Bluesky [5] | 2026-08-22 and 2026-09-01 | 103 USD Token Plan (tier not named as Max in post); DeepSeek V4 Flash, then GLM | Thousands of credits for a single query; monthly budget consumed | Ineligible: wrong model, outside window |
| Bluesky Hy4 flash posters [6] | 2026-12-05 to 2026-12-16 | HF Router, BeatAPI free, OpenCode Go; Hy4 Flash | Per-million USD prices on third-party routes | Ineligible: no Token Plan meter |
| GitHub issue authors [11] | 2026-11-17 to 2026-12-16 | Provider catalogues and engines; Hy4 Flash | No credit-meter figure opened | Ineligible: no meter tie |

## 3. Per-Cell Verdicts and Eligible Report Counts

| Cell | Independent eligible reports | Verdict |
|---|---|---|
| Hy4 Flash × Intl Personal Lite (7 USD, 1,000 credits) | 0 | Not found; terms verified [1][3] |
| Hy4 Flash × Intl Personal Standard (17 USD, 2,600 credits) | 0 | Not found; terms verified [1][3] |
| Hy4 Flash × Intl Personal Pro (51 USD, 7,900 credits) | 0 | Not found; terms verified [1][3] |
| Hy4 Flash × Intl Personal Max (103 USD, 15,900 credits) | 0 | Not found; terms verified [1][3] |
| Hy4 Flash × China Hy Lite (28 CNY, 560 credits) | 0 | Not found; tiers/models verified, coefficients not found [2] |
| Hy4 Flash × China Hy Standard (78 CNY, 1,560 credits) | 0 | Not found; tiers/models verified, coefficients not found [2] |
| Hy4 Flash × China Hy Pro (238 CNY, 4,760 credits) | 0 | Not found; tiers/models verified, coefficients not found [2] |
| Hy4 Flash × China Hy Max (468 CNY, 9,360 credits) | 0 | Not found; tiers/models verified, coefficients not found [2] |

The single piece of evidence that would change every zero is one dated, opened post naming a Token Plan tier and Hy4 Flash alone, with a credit figure tied to tokens or dollars over the same span. Until such a report appears — most plausibly via the China deduction-rules page, a Reddit thread the mirror could not serve this stage, or a Chinese forum post behind a login wall — no route should be added on provider terms alone.

## Sources

[1] Token Plan Overview. https://intl.cloud.tencent.com/document/product/1300/81315 — fetched 2026-12-17 UTC (page last updated 2026-12-16).
[2] 大模型服务平台 TokenHub Token Plan 个人版套餐概览 (China). https://cloud.tencent.com/document/product/1823/130060 — fetched 2026-12-17 UTC (page last updated 2026-12-15 23:02:01).
[3] Personal Token Plan Credit Deduction Rules. https://intl.cloud.tencent.com/document/product/1300/81316 — fetched 2026-12-17 UTC (page last updated 2026-12-16 16:47:26).
[4] Hacker News item 50538184 (Tencent Hy4 Flash). https://hn.algolia.com/api/v1/items/50538184 — fetched 2026-12-17 UTC.
[5] Bluesky searchPosts: Token Plan Tencent (nafnlaus hits). https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=%22Token+Plan%22+Tencent&limit=25 — fetched 2026-12-17 UTC.
[6] Bluesky searchPosts: Hy4 flash. https://api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=Hy4+flash&limit=25 — fetched 2026-12-17 UTC.
[7] Token Plan FAQs. https://intl.cloud.tencent.com/document/product/1300/81318 — fetched 2026-12-17 UTC.
[8] Token Plan 个人版常见问题 (China). https://cloud.tencent.com/document/product/1823/130076 — fetched 2026-12-17 UTC.
[9] 大模型服务平台 TokenHub 模型价格 (China PAYG). https://cloud.tencent.com/document/product/1823/130055 — fetched 2026-12-17 UTC.
[10] Tencent Hy4 Flash — Artificial Analysis. https://artificialanalysis.ai/models/tencent-hy4-flash — fetched 2026-12-17 UTC.
[11] GitHub issue search: hy4-flash token plan created after 2026-11-17. https://api.github.com/search/issues?q=%22hy4-flash%22+%22token+plan%22+created:%3E2026-11-17&per_page=20 — fetched 2026-12-17 UTC.
