---
title: 'Codex Usage Limits (November 2026): ChatGPT Plus & Pro Weekly Limits, Measured'
id: codex-usage-limits-november-2026-chatgpt-plus-pro-weekly-limits-measured
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:09:30.607996Z'
updated: '2026-12-02T16:36:00.348267Z'
source: https://wokey.ai/codex-usage-limits
source_domain: wokey.ai
fetched_at: '2026-12-02T15:09:30.381747Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'Wokey gateway aggregator (data updated 2026-11-30): measured Plus week of
  Codex = about $47 API-priced (41 accounts, 6.0M uncached tokens, 5-hour window $7.3);
  Pro $200 = about $1,095/week (14 accounts, 157M uncached); Pro $100 and $500 still
  collecting. Mixed model mix (mostly Sol-class), not per-model; derived from limit-change
  spans on accounts behind gateway. Aggregator.'
utility_score: 16.0
---

Measured plan limits · updated every Monday
# Codex Usage Limits (November 2026): ChatGPT Plus & Pro Weekly Limits, Measured
Measured over 2026 11/23 – 11/30, a ChatGPT Plus week of Codex is worth about $47 of official API usage, 10× its price, about 6.0M tokens excluding cache reads. OpenAI changed its limits on 2026-09-29; only data after that change is used. ChatGPT Pro $100 (Codex) (0 accounts) is still collecting; published at 5 accounts.
Data updated 2026-11-30
## How much Codex do ChatGPT Plus and Pro give per week?
Codex on ChatGPT plans also has a 5-hour limit and a weekly limit. A full week, measured on real accounts (data after the 2026-09-29 change):
  * ChatGPT Plus (Codex) ($20/mo)
≈ $47 of API use a week (≈ $203/month)
    * 6.0M uncached tokens
    * ≈ 6.4 full 5-hour windows
  * ChatGPT Pro $200 (Codex) ($200/mo)
≈ $1,095 of API use a week (≈ $4,745/month)
    * 157M uncached tokens
    * 23× ChatGPT Plus (Codex)


Create an API key[Codex setup guide](https://wokey.ai/docs/codex)
Hit your Codex limit? Point Codex at Wokey and keep going on the same GPT models: pay per token, no 5-hour or weekly cap.
## Measured weekly limit by plan
  * $20/mo · 41 accounts
ChatGPT Plus (Codex)
$47Weekly value × price
    10× Non-cached tokens / wk
    6.0M 5-hour window
    $7.3
  * $200/mo · 14 accounts
ChatGPT Pro $200 (Codex)
$1,095Weekly value × price
    24× Non-cached tokens / wk
    157M 5-hour window
    —
  * ChatGPT Pro $100 (Codex) · $100/moCollecting (0 accounts; published at 5)

  
Weekly value: a full week of traffic at official API prices; small print shows the middle half of accounts and the monthly equivalent. Non-cached tokens exclude cache reads. 5-hour window: the value of one full window.  
| Plan  | Price  | Weekly value  | × price  | Non-cached tokens / wk  | 5-hour window  |  
| --- | --- | --- | --- | --- | --- |  
|  ChatGPT Plus (Codex)41 accounts  | $20/mo  |  $47$19–$61≈ $203/mo  | 10×  |  6.0M294K output  |  $7.3≈ 6.4 a week  |  
|  ChatGPT Pro $200 (Codex)14 accounts  | $200/mo  |  $1,095$1,011–$1,119≈ $4,745/mo  | 24×  |  157M9.8M output  | —  |  
| ChatGPT Pro $100 (Codex)  | $100/mo  | Collecting (0 accounts; published at 5)  |  
Accounts on the same plan differ too: the middle half of ChatGPT Plus (Codex) accounts sits between $19–$61 (±60%); the middle half of ChatGPT Pro $200 (Codex) accounts sits between $1,011–$1,119 (±8%). Vendors A/B-test limits on a few accounts (SemiAnalysis found one of three identical accounts about 20% lower); we measure dozens to hundreds of accounts per plan, so a single outlier does not move the median.
## Did OpenAI reduce Codex limits?
No cut measured.
In the week of 2026 11/23 – 11/30, a full week on ChatGPT Plus (Codex) held about the same as in the week of 2026 11/16 – 11/23.
The last official change was on 2026-09-29: OpenAI halved the ChatGPT Pro $200 allowance (from 20× Plus to 10×) and added a $500 tier; existing subscribers keep the old limits until Oct 29.
  * **ChatGPT Plus (Codex)** No change
    * uncached tokens 6.1M → 6.0M/wk (−2%)
    * API value $44 → $47 (+6%)


## Compared with SemiAnalysis
SemiAnalysis measures with controlled tests what one model on a fixed workload can be worth at most; we measure what a plan is worth in real use. The two agree on scale; the FAQ below explains the gap.  
| SemiAnalysis: ChatGPT Plus, GPT-6 Astra only  | $162/mo  |  
| --- | --- |  
| SemiAnalysis: ChatGPT Pro $200, GPT-6 Astra only  | $2,897/mo  |  
| SemiAnalysis: ChatGPT Pro $500, GPT-6 Astra only  | $6,955/mo  |  
| Wokey measured: ChatGPT Plus, real traffic (41 accounts)  | $203/mo  |  
[SemiAnalysis report (2026-10-05)open_in_new](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x)
## Why "how many tokens per week" has no single answer
Most tokens in a long session are cache reads, and cache reads barely count against a plan. The same weekly limit can carry several times more total tokens for someone with a high cache hit rate. Compare plans by tokens excluding cache reads, or by API value, never by total tokens.
Cache readsOther tokens (count against the limit)
  * ChatGPT Plus (Codex)
ChatGPT Plus (Codex): 91% cache reads, 76.3M tokens a week, of which only 6.0M are not cache reads
  * ChatGPT Pro $200 (Codex)
ChatGPT Pro $200 (Codex): 94% cache reads, 2.68B tokens a week, of which only 157M are not cache reads


## Week over week
Remeasured every Monday. When a vendor changes its limits, these lines move; changes under about 10% in a single week are mostly sampling noise.
ChatGPT Plus (Codex)2026-11-30 · $4710-0811-30
41 accountsNo change
ChatGPT Pro $200 (Codex)2026-11-23 · $1,09511-0211-23
14 accounts
### Limit changes
  1. 2026-09-29 · OpenAI halved the ChatGPT Pro $200 allowance (from 20× Plus to 10×) and added a $500 tier; existing subscribers keep the old limits until Oct 29 [SemiAnalysis](https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x)


## "You've hit your usage limit"
Codex prints this when the plan's 5-hour or weekly limit is used up. The rest of the line says what you can do:
  * `Try again at …`: Wait until the time shown; the limit resets on its own.
  * `Visit https://chatgpt.com/codex/settings/usage to purchase more credits`: Your plan can buy credits to keep going before the reset.
  * `Upgrade to Plus to continue using Codex`: You are on the free plan.
  * `To get more access now, send a request to your admin`: A Business, Enterprise or Edu workspace: credits are managed by your admin.
  * `You've hit your usage limit for <model>. Switch to another model now`: Only that model's limit is used up; other models still work.


Other clients show the raw response instead: {"error":{"type":"usage_limit_reached","message":"The usage limit has been reached","plan_type":"plus","resets_at":…,"limit_window_minutes":300,"resets_in_seconds":…}}. resets_in_seconds is the time left until the reset (12499 is about 3.5 hours), resets_at is the same moment as a Unix timestamp, and limit_window_minutes 300 means the 5-hour window ran out.
## {"detail":"Rate limit exceeded"}
A 429 for sending too many requests in a short time, often from several Codex sessions or subagents running at once. It is not the plan limit: there is no reset time and your remaining usage is untouched. Codex retries on its own and, when every retry fails, prints "exceeded retry limit, last status: 429 Too Many Requests". Wait a minute and run fewer sessions in parallel.
["Selected model is at capacity" is a third, different errorarrow_forward](https://wokey.ai/selected-model-is-at-capacity)
## Which plan fits you
Find your weekly API-equivalent spend in ccusage (Claude Code) or your Codex usage stats and enter it here.
Recommended: ChatGPT Pro $200 (Codex)
  * [ChatGPT Plus (Codex)](https://wokey.ai/codex-usage-limits)Over the weekly limit
  * [ChatGPT Pro $200 (Codex)](https://wokey.ai/codex-usage-limits)9% of the weekly limit


The same usage pay-as-you-go on Wokey: about $7.8/week ($34/month)
## Subscription or pay-as-you-go
A plan is the best deal when you use all of it. Most people do not: below the share shown here, paying per token costs less than the subscription. When you hit the weekly limit, you can keep using the same model on Wokey.
  * savingsChatGPT Plus (Codex): if you use less than 100% of its weekly limit, Wokey pay-as-you-go costs less
  * savingsChatGPT Pro $200 (Codex): if you use less than 54% of its weekly limit, Wokey pay-as-you-go costs less


Create an API key[See model prices](https://wokey.ai/models)
## How we measure
  * chevron_rightThe data comes from limit changes on real subscription accounts behind the Wokey gateway, together with the traffic they served. When an account’s weekly usage rises by at least 10 percentage points, the requests in that span, divided by the rise, give a full week of traffic.
  * chevron_rightEach span needs at least 10 requests, with no more than 5% failed or boundary-crossing requests. A span is left out when its gateway traffic accounts for less than 70% of the limit it used, compared with the plan’s highest-reading accounts (the 90th percentile): that account was mostly used outside the gateway, and use outside the gateway only ever lowers a reading. Spans are first reduced to a median per account, then to a median across accounts, so every account counts once.
  * chevron_rightTraffic is priced at each model’s official API rates, including cache reads and 5-minute and 1-hour cache writes. Cache reads barely count against the limit while uncached input and output weigh heavily, so the same limit converts to more dollars in a cache-heavy week. To keep weeks comparable, for Claude we fit each week how much of the limit each token type uses, then value every plan at one fixed traffic split: Claude Code traffic on Wokey in the week to 2026-11-02, about 92% of tokens cache reads. The dollar figure means "what a full week of that traffic would cost on the official API"; it is not the unit the vendor meters in. Claude Fable 5.2 uses noticeably more of the limit per official-price dollar than other models, so its weight is fitted separately and its traffic is converted to the dollars the same share of the limit buys at the fixed traffic split.
  * chevron_rightEvery Monday after 04:00 UTC the past 7 days are remeasured. A plan is published once at least 5 accounts are measured. If a value moves more than 15% from the previous week, it is checked by hand before the page updates.
  * chevron_rightThe limit is worth more or less depending on the model mix: the same limit spent on a different main model converts to a different API value. Each plan lists its model mix.


These are measured estimates, not figures published by the vendors. Vendors can change limits at any time, and use outside the gateway or delayed metering can shift the results.
What is the ChatGPT Plus weekly Codex limit?expand_more
Measured, a ChatGPT Plus week of Codex is worth about $47 of official API usage (41 accounts, 2026 11/23 – 11/30), 10× its price and about 6.0M tokens excluding cache reads. OpenAI changed its plan limits on 2026-09-29; only data after that change is used.
Did OpenAI reduce Codex limits?expand_more
No cut measured. In the week of 2026 11/23 – 11/30, a full week on ChatGPT Plus (Codex) held about the same as in the week of 2026 11/16 – 11/23. The last official change was on 2026-09-29: OpenAI halved the ChatGPT Pro $200 allowance (from 20× Plus to 10×) and added a $500 tier; existing subscribers keep the old limits until Oct 29.
How much Codex does ChatGPT Pro give?expand_more
ChatGPT Pro $200 (Codex): about $1,095 of official API usage a week (14 accounts). ChatGPT Pro $100 (Codex) (0 accounts) has too few measured accounts so far; published here at 5. OpenAI changed the Pro plan limits on 2026-09-29.
Why does my Codex limit drain so fast?expand_more
Codex meters by tokens, not messages: larger context, longer outputs and heavier models (such as GPT-6 Astra) all drain it faster. Plus is capped by both a 5-hour window and a weekly limit.
How do the weekly limit and the 5-hour limit interact?expand_more
Both apply at once: the 5-hour window caps bursts and the weekly limit caps the 7-day total, and whichever runs out first stops you. Higher tiers have large 5-hour windows, so the weekly limit is usually the one you hit.
Why do these Codex numbers differ from SemiAnalysis?expand_more
SemiAnalysis (2026-10-05) measured an agentic workload entirely on GPT-6 Astra: ChatGPT Plus about $162 a month, Pro $200 about $2,897 and Pro $500 about $6,955; since Sep 29 the three Pro tiers give the same value per dollar. We measure ChatGPT Plus at about $47 a week (≈ $203 a month), higher than their Astra figure because most of the value in real traffic comes from Sol-class models, and SemiAnalysis finds Plus gives more value per dollar on Sol than on Astra.
Where does the data come from, and how often is it updated?expand_more
From limit changes on real subscription accounts behind the Wokey gateway and the traffic they served, remeasured every Monday. Plans with too few accounts are marked as collecting and show no numbers.
support_agent
