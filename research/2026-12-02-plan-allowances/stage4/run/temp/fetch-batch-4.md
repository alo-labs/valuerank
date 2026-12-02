# Fetch batch 4 report (Codex trackers, measured blogs, LINUX DO) -- fetched 2026-12-02

Archive dir: /home/user/hr-vault/research/runs/plan-allowance-model-evidence-e73309/archive/ (rows in MANIFEST.tsv). All archives are plain-GET raw bytes (no JS). Exception: linux.do (see below).

## Headline for Part B
Exactly ONE qualifying measured per-model, per-tier report in this batch: haowang (LINUX DO, 2026-11-19), GPT-6.2 Sol on Plus, 5-hour window. No Astra report, no Pro tier report on 6.2, no Gemini/Meta in this batch. All trackers/blogs are aggregators or pre-6.2 (GPT-6 / 5.6 era) and are flagged.

---
## 1. https://linux.do/t/topic/3204066  (note: gpt-62-sol-模型价格不变但-codex-额度有所增加-搞七捻三-linux-do)
- Archive: NOT_ARCHIVED. Plain GET returned HTTP 403 Cloudflare challenge page (6985 bytes kept for audit, not bypassed). Same for https://linux.do/t/3204066.json (403, 6982 bytes). The note text came from the hyperresearch crawl4ai fetch (rendered by browser, succeeded); it is NOT byte-exact-archived. The post images (cdn3.ldstatic.com) were not fetched, so the per-window numbers below come from the post text only (screenshots unseen). No escalation queued because the text was obtained; orchestrator may wish to queue a human/browser byte-save.
- Topic date: Nov 19 (2026); page shows "13d ago" (fetch day 2026-12-02). 2 posts: post 1 by haowang (content below); post 2 by lll9p "Reply" with no body visible in the fetched text. Views 176.
- Title: "gpt-6.2-sol 模型价格不变，但 Codex 额度有所增加" (translation: "gpt-6.2-sol model price unchanged, but Codex allowance has increased").

### Part B row
- Observer: haowang (LINUX DO). URL: https://linux.do/t/topic/3204066 (post anchor p-24974690). Report date: 2026-11-19.
- Plan tier: ChatGPT Plus ("Plus 5 小时限额" = Plus 5-hour limit). Model: GPT-6.2 Sol ("纯用 6.2-sol", purely 6.2-sol). Comparison arm: GPT-6.1 Sol on Plus.
- Window: 5-hour, 4 full windows per model. Start/end timestamps: not found (only in unseen screenshots).
- Verbatim (Chinese): "4 次 Plus 5 小时限额实测中，GPT-6.2-sol 平均消耗 $11.38，输入约 80.89M tokens；GPT-6.1-sol 平均消耗 $7.87，输入约 54.87M tokens，前者单窗口输入量提升约 47.4%。"
  Translation (mine): "In 4 measured Plus 5-hour limits, GPT-6.2-sol consumed on average $11.38, input about 80.89M tokens; GPT-6.1-sol averaged $7.87, input about 54.87M tokens; per-window input volume up about 47.4%."
- Verbatim: "下面是 4 个纯用 6.2-sol 用完的 Plus 5 小时限额 金额分别是 11.93 10.91 11.51 11.18，平均 11.38" (Translation: four Plus 5-hour limits used up purely on 6.2-sol; amounts 11.93, 10.91, 11.51, 11.18, avg 11.38.)
- Verbatim 6.1 arm: "金额分别是 7.72 7.87 7.49 8.38，平均 7.87" (translation: 7.72, 7.87, 7.49, 8.38, avg 7.87).
- Verbatim caveat: "注意：所有成本均未考虑长上下文阶梯价" (translation: all costs ignore long-context tier pricing).
- Verbatim: "6.2-sol 一个 Plus 5h 额度可以用七八十兆 tokens，而 6.1-sol 只有四五十兆 tokens" (translation: one Plus 5h allowance on 6.2-sol can use 70-80M tokens vs 40-50M on 6.1-sol).
- Also quotes "官方说法": "6.2-sol 基础额度比 6.1-sol 高约 13%，且 fast 模式下的额度消耗倍率更低" (translation: official line -- 6.2-sol base allowance about 13% higher than 6.1-sol, and lower Fast-mode multiplier). This is in a screenshot caption area; the 13% figure was not found in the OpenAI pages I read (BetterClaw/LeanOps/AI Catchup cite only 17-180 vs 15-160 ranges). Treat as unverified.
- Effort / speed mode: not stated. Entrypoint: not stated. Cost basis: API-priced dollars (price basis, cache treatment not stated); "$" amounts presumably at API rates.
- Flags: measured (not derived); tier stated; model stated and single-model per window ("纯用"); effort/speed not stated; entrypoint not stated; windows' dates not stated; images unseen; archive not byte-exact.

---
## 2. https://wokey.ai/codex-usage-limits  (note: codex-usage-limits-november-2026-chatgpt-plus-pro-weekly-limits-measured)
- Archive: ARCHIVED (wokey.ai_codex-usage-limits__3269e1a23d5d.raw, 85,794 bytes; contains "1,095"). Source date: "Data updated 2026-11-30"; measured window "2026 11/23 – 11/30". Page says "updated every Monday".
- AGGREGATOR flag; measured on real subscription accounts behind the Wokey gateway; MIXED models (page says most value comes from "Sol-class models"); not per GPT-6.2 Sol/Astra. Pooled across accounts.
- Methodology (verbatim): "The data comes from limit changes on real subscription accounts behind the Wokey gateway, together with the traffic they served. When an account's weekly usage rises by at least 10 percentage points, the requests in that span, divided by the rise, give a full week of traffic." Also: "Each span needs at least 10 requests, with no more than 5% failed or boundary-crossing requests." "Spans are first reduced to a median per account, then to a median across accounts, so every account counts once." "Traffic is priced at each model's official API rates, including cache reads and 5-minute and 1-hour cache writes." "A plan is published once at least 5 accounts are measured." "These are measured estimates, not figures published by the vendors." Also: "The limit is worth more or less depending on the model mix". Note: a paragraph on fitting weights per token type and a fixed traffic split is written for Claude; whether the same fixed-split normalisation applies to Codex figures is NOT stated (flag).
- Figures (verbatim): "Measured over 2026 11/23 – 11/30, a ChatGPT Plus week of Codex is worth about $47 of official API usage, 10× its price, about 6.0M tokens excluding cache reads." Plus: 41 accounts, "$47 / $19–$61 (middle half) / ≈ $203/mo", 6.0M non-cached tokens (294K output), "5-hour window $7.3", "≈ 6.4 a week", 91% cache reads, 76.3M total tokens/week. Pro $200: 14 accounts, "$1,095 / $1,011–$1,119 / ≈ $4,745/mo", 157M non-cached (9.8M output), 94% cache reads, 2.68B tokens/week, 5-hour window "—". Pro $100: "Collecting (0 accounts; published at 5)". Pro $500: not listed.
- Week-over-week: Plus 2026-11-16..11-23 "$44", 11-23..11-30 "$47" ("No change"; tokens "6.1M → 6.0M/wk (−2%)").
- Part A item (as stated by Wokey, secondary): "2026-09-29 · OpenAI halved the ChatGPT Pro $200 allowance (from 20× Plus to 10×) and added a $500 tier; existing subscribers keep the old limits until Oct 29" -- out of window; and contradicted/superseded by OpenAI help (Oct 29 cancellation, see item 8). Wokey page does NOT mention the Oct 29 reversal => stale on that point (flag). Pro $200 weekly $1,095 is measured after the reversal? Not determinable.
- Wokey quotes SemiAnalysis (2026-10-05): Plus ≈ $162/mo, Pro $200 ≈ $2,897/mo, Pro $500 ≈ $6,955/mo "GPT-6 Astra only" (GPT-6 not 6.2; secondary relay).
- Dates the "Wokey measured" Plus figure covers the 6.2 launch week only partly (11/17-11/30 window overlaps 6.2 launch 11/17). Model mix not given per week => cannot attribute to 6.2 Sol or Astra.
- Derived arithmetic (labelled, mine): none performed.

---
## 3. https://inventivehq.com/blog/codex-subscription-usage-measured  (note: how-much-codex-does-a-chatgpt-plan-buy-i-measured-it)
- Archive: ARCHIVED (inventivehq.com_blog_codex-subscription-usage-measured__acc72720f302.raw, 197,103 bytes). Source date: "By Sean·2026-10-04". Author handle: "Sean" (Inventive HQ). Single-account personal measurement (one ChatGPT account, three machines), from Codex session files (`rate_limits.primary.used_percent`, window_minutes 10080).
- Models: GPT-6 Sol / Astra / Luna (pre-6.2; also GPT-5.6 Sol/Luna for August). NOT 6.2. Mixed-model windows; per-model not separated.
- Part B rows (all weekly window, CLI/session-file, 3 machines; effort/speed not stated; plan tier stated). Window labels are "Reset <date>" only; start/end not given except Oct 2-4 partial.
  | Window | Plan | Verbatim usage | $ per 1% |
  | Reset Sep 30 | Pro $100 | "Sol $343, Astra $29" | $3.77 (CV 0.11) |
  | Reset Oct 3 | Pro $100 | "Sol $261, Astra $70" | $3.31 (CV 0.07) |
  | Reset Oct 6 | Pro $200 | "Sol $425, Astra $217" | $6.70 (CV 0.04) |
  | Reset Oct 9 (Oct 2–4 so far) | Pro $200 | "Sol $210, Astra $1, Luna ~$0" | $6.41 (CV 0.08) |
  Oct 2–4 window detail: "33 % of the bar", "Total for 33 % of the weekly bar ≈ $214" (Sol $212.21, Luna $0.34, Astra $1.01); tokens: Sol 681.4M input (656.0M cached, 25.4M uncached), 3.0M output; "about $650 for a full week" (derived by author: $214/0.33).
- Verbatim headline: "The usage bar is a dollar meter, not a token counter. Priced at API list rates, every 1 % of the bar costs about the same. Confirmed for GPT-6 Sol and GPT-6 Astra". Also "Astra counts at about its API price too." Also the author's own Pro $100 table: "$3.31–$3.77" per 1%, "~$330–380" per week; Pro $200 "$6.41–$6.70" per 1%, "~$640–670"/week.
- Projected (NOT measured, flag derived from multiplier): Plus "~$0.66 per 1%, ~$66/week" ("Projected (one near-clean window: $0.62)"); Pro $500 "~$16.40 per 1%" ("Projected"); grandfathered Pro $200 20x "~$13".
- Flags: observer measured (author-run), mixed models per window, pre-6.2 so ineligible for 6.2 Sol/Astra cells, pre-Oct-29 Pro $200 allowance (reversal later raised allowances; figures are stale for current plan sizes), blog/aggregator-of-self; tool link https://inventivehq.com/tools/developer/codex-usage-tracker (browser-side analyzer, not fetched).
- Also says models' API prices used: "GPT-6 Sol $2.00/$0.20/$10.00, Luna $0.10/$0.01/$0.50, Astra $10/$1/$50" per M (input/cached/output) -- note Astra $10/$50 here is GPT-6 Astra; GPT-6.2 Astra is $8/$40 per AI Catchup.

---
## 4. https://finopsllm.com/research/codex-usage-limits-chatgpt-pro  (note: how-much-codex-does-chatgpt-pro-include-we-priced-it-finops-llm)
- Archive: ARCHIVED (…8a45424e5b1a.raw, 32,330 bytes). Source date: "Updated October 10, 2026 · first published September 27, 2026". Aggregator/analyst (FinOps LLM); measured from own Codex logs: "27 measured weekly Codex windows, priced at the OpenAI API list price in force on the day of each request".
- Verbatim: "A full weekly Codex window on ChatGPT Plus has been worth a median $67 of API-priced usage since August 2026." "The last seven weekly windows we measured all fell between $61 and $81." Eras: GPT-5.4/5.5 median $115; GPT-5.6/6 median $67. Month table: "Jun 2026 $302 15x; Jul 2026 $736 37x; Aug 2026 $640 32x" (these are per-month API-equivalents, per page).
- Pro 5x/20x: "We haven't run the Pro plans. These are the measured $67 Plus week multiplied by OpenAI's published 5x and 20x." => ~$335 and ~$1,340 are DERIVED (flag). Page is stale vs Sep 29 cut and Oct 29 reversal.
- Plus windows are mixed-model (GPT-5.6/6 era), pre-6.2. Plan: Plus. Window: weekly (windows under 30pp excluded). Entrypoint: Codex (logs; CLI/app not stated). Effort/speed: not stated.
- Cites OpenAI help "Paid weekly Work and Codex rate limit resets" https://help.openai.com/en/articles/20001507-paid-weekly-work-and-codex-rate-limit-resets (not fetched; unfetched lead).

### 4b. https://finopsllm.com/research/chatgpt-pro-100-real-codex-multiplier (Phase 2; note: chatgpt-pro-100-is-really-26x-plus-not-5x-finops-llm)
- Archive: ARCHIVED (…98cf98cff0aa.raw, 30,649 bytes). Date: "Updated October 9, 2026 · first published October 9, 2026".
- Verbatim: "We drained 6 full Pro $100 weekly windows between September 27 and October 8, 2026, and priced every one of them from Codex's own logs. The median window held $175 of API-priced Codex." "Measured: $100 to $234 per full window, median $175." "Luna was 49% of our tokens but only 8% of the dollars." Plan: Pro $100. Models: mixed (GPT-6 Sol dominant, Luna, Astra); pre-6.2. Weekly window.
- Raw CSV https://finopsllm.com/assets/data/codex-pro-100-windows.csv ARCHIVED (603 bytes, sha256 0f77f5f968f8348501c58f3f84af3c74a9504f85fe55a296e6c2d3b2de470977; hyperresearch fetch gave JUNK_CONTENT/download, no note made). Rows (verbatim columns window,start_utc,end_utc,hours,used_pct,api_usd,usd_per_full_window,multiple_of_plus_67):
  1,2026-09-27T13:26,2026-09-27T20:40,7.2,100.0,197.78,197.78,2.95
  2,2026-09-27T20:43,2026-09-28T14:45,18.0,100.0,159.37,159.37,2.38
  3,2026-09-28T15:06,2026-09-29T23:40,32.6,100.0,172.2,172.2,2.57
  4,2026-09-30T00:16,2026-10-02T08:48,56.5,100.0,99.8,99.8,1.49
  5,2026-10-02T08:49,2026-10-02T21:12,12.4,14.0,32.24,230.3,3.44
  6,2026-10-02T21:10,2026-10-06T18:59,93.8,98.0,175.14,178.71,2.67
  7,2026-10-07T05:59,2026-10-07T23:17,17.3,100.0,234.45,234.45,3.5
  8,2026-10-08T06:30,2026-10-08T23:04,16.6,63.0,140.15,222.45,3.32
  Windows 5-8 fall in the Part B date range (Oct 2 onward) but all pre-6.2, mixed models, Pro $100, same-observer (FinOps LLM). usd_per_full_window = api_usd / used_pct x 100 (their normalisation; derived).
- Related finopsllm pages linked but not fetched: codex-resets-value-12-days, codex-pro-100-30-days-14-resets, chatgpt-pro-200-codex-cut-10x, codex-banked-reset-when-to-redeem, codex-prompt-caching-cost, codex-reset-history.

---
## 5. https://atlas-ade.dev/docs/plan-usage-burn-data/  (note: plan-usage-burn-data-atlas-ade-docs) -- DEPRECATED (off-topic)
- Archive: ARCHIVED (…4253ed8ad203.raw, 19,512 bytes). Date: "Last checked against a live meter 29/10/2026"; prices checked 31/10/2026.
- Claude Code (Opus/Sonnet/Fable) meters only; Ultra (formerly Max 20x) measured; "Codex numbers will follow once we have a clean measured week." => Codex data: NOT FOUND. Zero relevance to the 5 target models. Not a Part B source.

---
## 6. https://aicatchup.com/tracker/codex  (note: openai-codex-pricing-plans-and-usage-limits-ai-catchup)
- Archive: ARCHIVED (…a8c003e0e668.raw, 309,061 bytes; contains "17-180"). Source date: "Checked Dec 2, 2026" on every row. AGGREGATOR of OpenAI primary pages; method statement: "Every row quotes one of Codex's own pages … We re-read each source and match the quote word for word".
- Part A items (quoted, with the primary the tracker cites; primary pages themselves not re-read by me except help Pro tiers):
  1. 2026-11-17, OpenAI, Plus/Pro/Business, GPT-6.2 Astra+Sol launch in ChatGPT Work/Codex/API. Tracker quote: "November 17, 2026 GPT-6.2 Astra and Sol launch in ChatGPT Work, Codex, and the API." Plus local messages per 5h (quoted table "Model Plus Standard Business … GPT-6.2 Astra 6-50 6-50 GPT-6.2 Sol 17-180 17-180 GPT-6 Astra 5-45 5-45 GPT-6.1 Sol 15-160 15-160 GPT-6.1 Terra 35-285 …GPT-6 Luna 350-3,000"). Classification: model addition; vs GPT-6.1 Sol 15-160 -> 17-180 on Plus is a raise on the stated range (low end 15->17, high end 160->180; no single factor stated). Source: https://learn.chatgpt.com/docs/pricing , https://developers.openai.com/codex/changelog.
  2. 2026-11-17 speed multipliers (included usage): "Fast Model Included usage Credits / PAYG ... GPT-6.2 Astra GPT-6.2 Sol 2x 2x GPT-6.1 Sol GPT-6.1 Terra 2.5x 2x GPT-6 Astra GPT-6 Sol GPT-6 Luna 2.5x 2x" and "Ultrafast ... GPT-6.2 Astra GPT-6.2 Sol 6x 3x* / 6x GPT-6 Astra 8x 6x GPT-6.1 Sol 8x 6x". Overage footnote: "eligible overages paid with purchased credits ... cost 3x the Standard rate through February 28, 2027. Both cost 6x starting March 1, 2027 (Pacific time). Included usage stays at 6x throughout." Classification: Fast on 6.2 2.5x->2x = raise for Fast-mode users (factor 2.5/2 is mine; stated factors 2x vs 2.5x only).
  3. Pro 200 Ultrafast: "Pro $200 subscribers can use Ultrafast with Sol. Pro $500 subscribers can use it with either model" (whats-new/gpt-62-astra-sol). Classification: model/feature access raise (Pro 200 gains Ultrafast on 6.2 Sol only).
  4. Credit rates (Standard): "GPT-6.2 Astra 200 credits 10 credits 1,000 credits"; "GPT-6.2 Sol 50 credits 2.5 credits 250 credits" per 1M input/cached/output tokens; USD basis "GPT-6.2 Astra at Standard speed costs $8 per million input tokens, $0.40 per million cached input tokens, and $40 per million output tokens"; "GPT-6.2 Sol costs $2, $0.10, and $10". (Provider-published numerators; arithmetic: Sol credits = 25 credits per $ of input price; I did not compute further.)
  5. Shared pool (unchanged): "ChatGPT Work and Codex share pricing, credits, and usage limits." "Local messages and cloud chats share your plan's usage allowance. Weekly limits may also apply." "Pro plans currently have no five-hour limit."
  6. 2026-10-29 (BEFORE the 2026-11-05 cutoff; context only): "OpenAI canceled the Pro 200 reduction it announced on September 29 ... Pro 100 and Pro 500 include twice their previous allowance". Quote (help.openai.com 9793128): "Pro 100 and Pro 500 now include twice their previous Work and Codex allowance. On Pro 200, only the lower allowance doubled." Classification: raise, stated factor "twice". Price unchanged: "Your subscription price stays at $200/month." NOTE: no dollar/credit numerator published.
  7. 2026-09-29 (context): Pro 500 added at $500, "25 times the ChatGPT Plus allowance" (devday-2026-recap).
- Anomaly flagged: tracker "Plus" row lists "GPT-6.1 Sol and GPT-6 Luna" as Plus models, while the model table says GPT-6.2 Sol/Astra on Plus -- treat as stale pricing-page card text, not a contradiction of availability.
- Part B: none (no user reports). Per-cell Part A items for Gemini/Meta: not covered.

---
## 7. https://www.betterclaw.io/blog/chatgpt-codex-shared-usage-limit  (note: codex-usage-limits-by-plan-2026-5-hour-weekly-reset)
- Archive: ARCHIVED (…75d114d1849f.raw, 128,758 bytes). Date: "Updated November 20, 2026" (published November 6, 2026); facts "checked on 19–20 November 2026". Secondary blog (BetterClaw, vendor of agent hosting).
- Part A items:
  - 2026-11-18 (OpenAI help 20001516, updated 18 Nov): "Pro 100, Pro 200 and Pro 500 currently have no five-hour usage limit in Work and Codex". Classification: unchanged vs earlier "currently no five-hour limit" on Pro (reported since Sept 29); not a new change.
  - Announced change, effective "Starting in December": "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex as we bring the agentic capabilities of Work into the main ChatGPT experience." (OpenAI help article "Understanding ChatGPT and Codex usage limits", quoted by BetterClaw; URL not given). BetterClaw: "What it still doesn't say, as of 19 November: the start date, the size of the new allowance on each plan, whether the five-hour and weekly windows change". Classification: cannot be classified (no size stated). ACTION: orchestrator should verify whether this took effect Dec 1-2 (Pro tiers help page showed "Updated: 20 hours ago" at fetch on 2026-12-02).
  - Credits: "(The API credits that Pro and Business subscribers can claim since 28 October are for building with the API; OpenAI states they 'do not cover Codex usage through API keys' and don't increase Codex limits.)" Classification: unchanged for Codex limits (2026-10-28, pre-window).
  - Purchased instant reset (new, date not stated): "restores both windows immediately, even if you have usage left; ... pulls your normal weekly allowance forward rather than adding a separate usage entitlement". Classification: unchanged in plan size.
  - Limits: "There are no published numbers for Go, any Pro tier, Business Premium, Enterprise or Edu." (confirms no Pro numerator published by OpenAI.)
  - Cache accounting: "Cached input is a tenth to a twentieth of the price (GPT-6.2 Astra: 10 credits per million cached vs 200 uncached)". Speed: Fast "2× on GPT-6.2 Astra/Sol; 2.5× on GPT-6.1 and GPT-6 models"; Ultrafast included "6× on GPT-6.2 models".
  - Derived by BetterClaw (their arithmetic, flagged): "one GPT-6.2 Astra message costs about the same allowance as 3.5 GPT-6.2 Sol messages" from range midpoints.
- Part B: none.

---
## 8. https://www.developersdigest.tech/blog/codex-usage-limits-pricing-2026  (note: codex-usage-limits-and-pricing-in-2026-pro-100-pro-200-pro-500-resets-and-model)
- Archive: ARCHIVED (…0eb04f222e98.raw, 371,721 bytes). Date: "Last updated: September 29, 2026" -- STALE (pre-window; before Oct 29 reversal and before 6.2). Not usable for Part A within window.
- Context quotes: Tibo Sottiaux (OpenAI Codex lead) on X 2026-09-29 https://x.com/thsottiaux/status/2104823812042940713 -- change will "net out at half the dollar in API spend" (as relayed by DevelopersDigest; X post not opened by me). HN threads: https://news.ycombinator.com/item?id=49896975 (ChatGPT Pro 500, 132 pts), https://news.ycombinator.com/item?id=49889306 (73 pts); Reddit r/codex 1wthcyb "Codex for developers changed forever today"; r/LocalLLaMA 1wt5f4e. These are pre-Oct-2 (Sept 29-30) -> outside Part B window. GitHub issues openai/codex #41790, #43738 ("Selected model is at capacity"), not plan-meter reports.
- Part B: none (no measured figures).

---
## 9. https://www.getplus.ai/gpt-6-2-sol  (note: gpt-62-sol-是什么怎么用额度价格与-61-sol-区别-getplus)
- Archive: ARCHIVED (…3e69222644c4.raw, 109,896 bytes). Date: "信息来源（2026 年 11 月 18 日核对）" (translation: sources checked 18 Nov 2026). Chinese reseller of ChatGPT Pro top-ups (commercial; low reliability for anything beyond restating OpenAI).
- Verbatim (zh): "Plus 每 5 小时的本地消息估算从 15～160 条提到 17～180 条。" (translation: Plus local-message estimate per 5 hours raised from 15-160 to 17-180.) "6.2 Sol 每百万输入 Token 记 50 credits、输出记 250 credits；6.2 Astra 分别是 200 和 1,000。" (translation: 6.2 Sol 50 credits per 1M input, 250 output; 6.2 Astra 200 and 1,000.) "Pro 目前没有 5 小时限制" (Pro currently has no 5-hour limit). "Pro 200 美元档可以让 6.2 Sol 跑 Ultrafast 模式；Pro 500 美元档 6.2 Sol 和 6.2 Astra 都能开。"
- Table: Plus per 5h local messages: GPT-6.2 Astra 6～50, GPT-6.2 Sol 17～180, GPT-6 Astra 5～45, GPT-6.1 Sol 15～160. Matches OpenAI pricing page as quoted by AI Catchup/LeanOps.
- Reseller listing (marketing, not a measurement): "ChatGPT Pro 10x（原5x） 官方 $100/月 ... Codex 周额度约 $1,100" (translation: Pro 10x (formerly 5x), official $100/month, Codex weekly allowance about $1,100). Unsourced, undated, tier-model mismatched with Wokey ($1,095 is for Pro $200); FLAG: unreliable, aggregator/reseller, do not use as measurement. Also "ChatGPT Pro 20x $200: 新版额度以账号 Usage 页面显示为准，不固定承诺倍数或消息数" (translation: new allowance per account Usage page, no fixed multiple or message count promised). "10-30 起额度翻倍到 10x" (translation: from 10-30 allowance doubled to 10x) -- consistent with doubling around Oct 29/30.
- Part A: Fast/Ultrafast not detailed. Nothing dated after Nov 18.
- Part B: none.

---
## 10. https://leanopstech.com/blog/codex-usage-limits/  (note: codex-usage-limits-nov-2026-5-hour-weekly-plus-vs-pro-leanops)
- Archive: ARCHIVED (…b7edd106ce6e.raw, 38,339 bytes). Date: "As of November 18, 2026"; related posts to Dec 1, 2026. Secondary blog; reads OpenAI Codex pricing page.
- Verbatim: "As of November 18, 2026, Plus and Standard Business get an estimated 17 to 180 local messages per 5 hours on GPT-6.2 Sol and 6 to 50 on GPT-6.2 Astra, and a weekly limit may apply too. Pro ($100, $200 or $500 a month) currently has no 5-hour limit, only a weekly one. Fast mode doubles what each message uses on GPT-6.2, and Ultrafast uses 6 times as much."
- "Pro plans currently have no five-hour limit." "How much more each Pro tier gives than Plus isn't on the Codex pricing page." (No Pro numerators.)
- Changelog list (dates as stated by LeanOps): June 11 reset banking; Sep 3 CLI 0.153.0 early warning; Sep 9 CLI 0.154.0 Luna Reserve; Oct 8 Ultrafast GPT-6.1 Sol (Pro $500); Oct 14 GPT-5.5 retires; Nov 17 6.2 launch "Fast drops to 2 times on these models, Ultrafast is 6 times, and Pro $200 gets Ultrafast with Sol."
- Arithmetic by LeanOps (their own, "plain arithmetic"): Fast on, Sol Plus "17 to 180 ... roughly 8 to 90" -- derived, not provider-published.
- Part B: none.

---
## Phase 2 (chased primaries/leads) -- 4 new notes + 3 duplicates + 1 dataset
New notes (all archived): 
- anthropic-subscriptions-offer-5x-more-value-than-openai (SemiAnalysis, 2026-10-05, https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x). ARCHIVED 388,130 bytes. Paywalled after "Third party plans are worse than first party" so paid data tables are NOT visible. Methodology (verbatim): "We compute the subscription-rate of each (plan, model, token type) triple by running experiments that isolate one token type at a time and watching how far the model provider's meter moves." Visible text: "the equivalent OAI plan would be fully exhausted after $2,897 of Astra" (GPT-6 Astra on Pro $200 after cut -- I take $2,897 as the same number Wokey relays as monthly); "OpenAI specifically halved the number of tokens you get for each model tier"; "The new $500 plan only offers 21% more Astra than the old $200 plan"; "With last week's cut, Pro 100, 200, and 500 all offer the same tokens per dollar for every model. Plus is also comparable for Sol but offers a relatively worse deal on Astra." Controlled test, not end-user; GPT-6/6.1 era; paywalled charts unseen (image-only). Aggregator/analyst. Wokey's numerators ($162/$2,897/$6,955) cannot be verified from the visible text except $2,897.
- chatgpt-pro-100-is-really-26x-plus-not-5x-finops-llm (see 4b).
- about-chatgpt-pro-tiers-openai-help-center-2 (https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers) ARCHIVED 78,764 bytes. Date: page says "Updated: 20 hours ago" at fetch 2026-12-02 15:12Z, i.e. last edited about 2026-12-01 (exact date not given; UNRESOLVED what changed). Verbatim: "Pro 100 and Pro 500 now include twice their previous Work and Codex allowance. On Pro 200, only the lower allowance doubled. New subscriptions include the updated allowance, and existing subscribers receive it automatically without waiting for renewal.Plus usage is unchanged." and "The reduction announced in our September 29 email is canceled." and Ultrafast table "Pro 200 | $200 | GPT-6.2 Sol in Codex only". Also: "Compared with Standard mode for the same model, Fast mode uses your included allowance at 2.5 times the rate, and Ultrafast for GPT-6 Astra and GPT-6.1 Sol uses it at 8 times the rate" (not updated for 6.2 multipliers on this page). "Plus usage is unchanged" is the provider's own statement. No dollar/credit numerator.
- pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on (OpenAI community, https://community.openai.com/t/.../1403104). ARCHIVED 54,553 bytes. Part B (out of model scope):
  - Observer: horton.william88. Date: 2026-10-03. Tier: Pro 200 (new, upgraded from Pro 100 on 2026-09-29). Model: "All 42 runs used gpt-5.6-sol" (Pro 200 window). Window: weekly; "September 29 at approximately 3:47 PM through September 30 at approximately 7:00 AM" (Central). Figures: "42 Codex runs; Approximately 5.9 million total reported tokens; ... My weekly meter showed 57% remaining, meaning approximately 43% had been consumed"; Pro 100 Sep 17-24: "164 Codex runs, Approximately 24.8 million total reported tokens, I reached my usage limit on September 24". Entrypoint: VS Code/Codex ("local VS Code/Codex logs"). Effort/speed: not stated. Flags: token counts only (no dollars); model gpt-5.6-sol not 6.2; Pro 100 window model not stated; "tokens used" is uncached input + output (per inventivehq) -- the thread does not define it; ratio computed by poster (5.9M/0.43 ~ 13.7M is poster arithmetic). Replies by merefield, martin85, jb510 present but bodies not visible in the fetched text.
Duplicates already in vault (backlinks added, not re-archived by me): learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol (gpt-62-chatgpt-learn), learn.chatgpt.com/docs/pricing (pricing-chatgpt-learn-2), help.openai.com/.../20001516 (managing-usage-with-gpt-6-astra-in-work-and-codex-openai-help-center), developers.openai.com/codex/changelog (chatgpt-codex-changelog-chatgpt-learn). I assume other batches archived these; verify MANIFEST.

## Unfetched leads (exceeded scope or low yield)
- OpenAI help "Understanding ChatGPT and Codex usage limits" (December shared allowance) -- URL not given in any source; high priority for Part A (possible change effective ~Dec 1).
- https://help.openai.com/en/articles/20001507-paid-weekly-work-and-codex-rate-limit-resets ; .../20001498-how-resets-work-in-codex ; .../12642688 (credits) ; .../20001275 (ChatGPT Work and Codex).
- https://learn.chatgpt.com/docs/agent-configuration/speed ; https://openai.com/index/devday-2026-recap/ ; https://x.com/thsottiaux/status/2104823812042940713 and other X threads (2104951965184925941, 2105173168281506088, 2103637477760311522).
- LINUX DO related topics: https://linux.do/t/topic/2961527 , /3124305 (GPT-6.2 Astra and Sol on Google Cloud), /2968985 -- Cloudflare-fronted (note post 3204066 was obtainable only via browser fetch); likely further Part B candidates (haowang follow-ups); not fetched (batch closed).
- finopsllm: codex-resets-value-12-days, codex-pro-100-heavy-user-resets-log, codex-pro-100-30-days-14-resets, chatgpt-pro-200-codex-cut-10x, claude-max-vs-chatgpt-pro-codex-200 (60-day study) -- pre-6.2.
- inventivehq Codex Usage Tracker tool https://inventivehq.com/tools/developer/codex-usage-tracker and companion posts codex-cli-usage-rate-limits.
- Tracker not in scope but cited: leanopstech.com/blog/codex-pricing (2026-12-01), /codex-fast-mode-cost.
- getplus.ai/chatgpt-pro, /codex pages (reseller).
- tokenomics.semianalysis.com/subscriptions (paid dashboard).
- Atlas ADE page: Codex numbers "will follow" -- re-check later; currently none.

## Counts
- Assigned URLs: 10 fetched OK via hyperresearch (all 10 notes created). Archive: 9 ARCHIVED, 1 NOT_ARCHIVED (linux.do: Cloudflare 403 to plain GET; text captured via crawl4ai browser fetch; no bypass attempted, no escalation queued because content was obtained).
- Quality: good = wokey, linux.do, inventivehq (pre-6.2), finopsllm (pre-6.2), aicatchup, betterclaw, leanops; weak/stale = developersdigest (2026-09-29), getplus (reseller); off-topic = atlas-ade (deprecated).
- Phase 2: 4 new notes (semianalysis, finopsllm pro100, help Pro tiers, OpenAI community) + 1 archived dataset (CSV, no note) + 4 duplicates (backlinks only) = 5 new primary/near-primary sources fetched.
- Total notes added to vault by this batch: 14 (10 assigned + 4 Phase 2).
- No long (>5000 words) sources requiring source-analyst: aicatchup (5,096 words) and developersdigest (5,451) slightly over but mostly boilerplate/tables; already summarised here.
- Not found in this batch: any Gemini 4 Neon/Carbon or Muse Ember plan evidence; any measured GPT-6.2 Astra per-tier report; any 6.2 Pro-tier measured report; any provider dollar/credit numerator for Plus/Pro weekly quotas (OpenAI publishes only message ranges per 5h for Plus and credit rates per model).
