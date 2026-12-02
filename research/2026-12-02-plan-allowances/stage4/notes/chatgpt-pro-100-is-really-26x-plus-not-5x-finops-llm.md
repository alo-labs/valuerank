---
title: ChatGPT Pro $100 Is Really 2.6x Plus, Not 5x · FinOps LLM
id: chatgpt-pro-100-is-really-26x-plus-not-5x-finops-llm
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:12:12.034125Z'
updated: '2026-12-02T16:36:00.528665Z'
source: https://finopsllm.com/research/chatgpt-pro-100-real-codex-multiplier
source_domain: finopsllm.com
fetched_at: '2026-12-02T15:12:11.470494Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'FinOps LLM 2026-10-09: 6 Pro 100 weekly windows 2026-09-27 to 10-08, median
  $175 API-priced (range $100-$234) vs Plus $67 = 2.6x; CSV of 8 windows archived.
  Mixed GPT-6 Sol/Luna/Astra; pre-6.2.'
---

*Suggested by [[how-much-codex-does-chatgpt-pro-include-we-priced-it-finops-llm]] — Pro 100 measured 12-day Codex logs with CSV*

[Skip to content](https://finopsllm.com/research/chatgpt-pro-100-real-codex-multiplier#main-content)
# ChatGPT Pro $100 promises 5x Plus for Codex. We measured 2.6x
Updated October 9, 2026 · first published October 9, 2026
**Quick answer:** OpenAI sells ChatGPT Pro $100 as 5x the Codex usage of Plus. We drained 6 full Pro $100 weekly windows between September 27 and October 8, 2026, and priced every one of them from Codex's own logs. The... 
OpenAI sells ChatGPT Pro $100 as **5x the Codex usage of Plus**. We drained 6 full Pro $100 weekly windows between September 27 and October 8, 2026, and priced every one of them from Codex's own logs. The median window held **$175 of API-priced Codex**. A Plus week holds about $67. That is **2.6x** , roughly half of what the label says.
  * **Label:** 5x Plus, about $335 of API value a week.
  * **Measured:** $100 to $234 per full window, median $175.
  * **Best window:** 3.5x. **Worst:** 1.5x. Not one window reached 4x.

API value of each full Pro $100 weekly window, normalized to 100% used $0$100$200$300$400$198Sep 27 a$159Sep 27 b$172Sep 28$100Sep 30$179Oct 2$234Oct 75x Plus label: $335Measured median: $175Plus week: $67API value of each full Pro $100 weekly window, normalized to 100% used
## The math
The unit we use is API-equivalent dollars: every request's input, cached input and output tokens, priced at OpenAI's API list price for the model that served it. Plus is the baseline. Across 27 Plus weekly windows since August, a full Plus week priced at a median $67 (the full series is on [our Codex usage limits page](https://finopsllm.com/research/codex-usage-limits-chatgpt-pro)).  
| API value per week  | Multiple of Plus  |  
| --- | --- |  
| Plus ($20)  | $67  | 1.0x  |  
| Pro $100, as advertised  | $335  | 5.0x  |  
| Pro $100, measured median  | $175  | 2.6x  |  
| Pro $200 after Oct 30, at the label (10x)  | $670  | 10x  |  
| Pro $200 after Oct 30, at our measured ratio  | about $351  | about 5.2x  |  
Per dollar of monthly price, a Plus week holds $3.35 of Codex. A Pro $100 week at our measured median holds $1.75. You pay 5x for 2.6x: the upgrade buys throughput, not a better unit price.
Each Pro $100 window as a multiple of a $67 Plus week 0x1x2x3x4x5x6x3.0xSep 27 a2.4xSep 27 b2.6xSep 281.5xSep 302.7xOct 23.5xOct 7Advertised: 5xEach Pro $100 window as a multiple of a $67 Plus week
## Why the gap?
Three things could explain it, and we cannot fully separate them from the outside.
  * **The gauge does not track API prices.** OpenAI meters Codex in its own units. If a cheap model like Luna draws on the gauge at a higher rate than its API price, dollars understate the quota used. Luna was 49% of our tokens but only 8% of the dollars.
  * **Heavier sessions.** Our Pro windows ran longer, more cache-heavy agent loops than our Plus weeks. Window 4 (Sep 30) was the cheapest at $100, almost entirely long GPT-6 Sol sessions.
  * **The label is a ceiling, not a promise.** OpenAI describes limits as approximate and dependent on task size. Others see the same ratio: one forum user who moved up from Pro $100 reported [roughly half the effective usage](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104) they expected.


## Measure your own multiplier in five minutes
Codex writes a JSONL log of every session under `~/.codex/sessions/`. Each request records cumulative input, cached input and output tokens, plus the weekly gauge (`used_percent`) and its `resets_at` time. We priced every request's token delta at the API list price of the model it ran on and grouped requests by weekly window. Dollar figures are API-equivalent value, not money we paid.
  1. Pick a weekly window you used to 100%.
  2. Sum the API value of every request inside it. That is your dollars per full window.
  3. Do the same for a Plus week, or use our $67.
  4. Divide. If your gauge stopped at, say, 80%, divide the dollars by 0.8 first.


The raw numbers for all eight of our Pro $100 windows are in [codex-pro-100-windows.csv](https://finopsllm.com/assets/data/codex-pro-100-windows.csv): start, end, hours, percent used, API value, value per full window and multiple of Plus.
## Is Pro $100 still worth it?
For heavy Codex users, yes, but because of resets more than the multiplier. In 12 days we got eight windows instead of two, and [the resets were worth about 4x the plan itself](https://finopsllm.com/research/codex-resets-value-12-days). On the multiplier alone, Pro $100 is 2.6x Plus for 5x the price. And from October 30, [Pro $200 drops to 10x](https://finopsllm.com/research/chatgpt-pro-200-codex-cut-10x), which at our measured ratio is about $351 a week.
## Sources
  * [OpenAI: Codex plans and usage limits](https://learn.chatgpt.com/docs/pricing)
  * [VentureBeat: ChatGPT Pro $100 tier with 5x Codex limits](https://venturebeat.com/orchestration/openai-introduces-chatgpt-pro-usd100-tier-with-5x-usage-limits-for-codex)
  * [OpenAI Community: Pro $200 giving roughly half the effective usage of Pro $100](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104)
  * [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)


## Frequently asked questions
### Is ChatGPT Pro $100 really 5x Plus for Codex?
Not in our logs. Six full Pro $100 weekly windows priced at a median $175 of API-equivalent Codex usage, versus $67 for a Plus week. That is 2.6x, not 5x.
### How much Codex does a ChatGPT Pro $100 week include?
Between $100 and $234 of API-priced usage per full weekly window in our measurements, median $175.
### How do I calculate my own Codex plan multiplier?
Sum the API value of every request in a weekly window you used to 100%, using the token counts in ~/.codex/sessions, and divide by the value of a full Plus week.
### What will ChatGPT Pro $200 give after October 30?
OpenAI says 10x Plus. If it scales like our measured Pro $100, that is about $351 of API value a week instead of $670.
## Related
  * [Codex resets turned $40 into $1,211](https://finopsllm.com/research/codex-resets-value-12-days)
  * [8 Codex weekly windows in 12 days](https://finopsllm.com/research/codex-pro-100-heavy-user-resets-log)
  * [We used Codex Pro $100 for 30 days: 14 resets](https://finopsllm.com/research/codex-pro-100-30-days-14-resets)
  * [OpenAI halved ChatGPT Pro $200](https://finopsllm.com/research/chatgpt-pro-200-codex-cut-10x)
  * [How much Codex ChatGPT Pro includes](https://finopsllm.com/research/codex-usage-limits-chatgpt-pro)
  * [When to redeem a Codex banked reset](https://finopsllm.com/research/codex-banked-reset-when-to-redeem)
  * [Claude Max 20x vs ChatGPT Pro](https://finopsllm.com/research/claude-max-vs-chatgpt-pro-codex-200)


**Want this applied to your stack?** Bring the provider bills, gateway logs, and top workflows; we will map the cost drivers and savings path. [Book a free audit →](https://finopsllm.com/book?utm_source=direct&utm_medium=none&utm_campaign=book)
**Just want live token cost tracking?** [Start free with Tidal Telemetry →](https://telemetry.llmcfo.com)
[Back to finopsllm.com](https://finopsllm.com/research)
