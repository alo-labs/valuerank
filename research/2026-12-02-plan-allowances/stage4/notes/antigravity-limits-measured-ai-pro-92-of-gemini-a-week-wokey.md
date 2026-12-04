---
title: 'Antigravity Limits, Measured: AI Pro ≈ $92 of Gemini a Week | Wokey'
id: antigravity-limits-measured-ai-pro-92-of-gemini-a-week-wokey
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:35.538368Z'
updated: '2026-12-02T16:36:00.484706Z'
source: https://wokey.ai/antigravity-limits
source_domain: wokey.ai
fetched_at: '2026-12-02T15:11:35.124926Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: AGGREGATOR (Wokey gateway; undated page). Claims AI Pro Gemini weekly quota
  worth ~$92 at API list price (middle half $81-$106; 28 accounts, 2.32B tokens),
  ~$24 per 5h; Ultra 20x ~$1,300/wk, $370/5h (59 accounts, 11.5B tokens, mostly used
  elsewhere too); Ultra 5x not published (3 accounts). Neon AI Pro ~99M tokens/wk
  at 79.7% cache; Carbon ~74M. Fitted per-account regression; derived, not single-user
  measured.
utility_score: 16.0
---

AI Pro · per week
    ≈ $92     at Gemini API list prices; middle half of accounts $81–$106 AI Pro · per 5 hours
    ≈ $24     about 3.8 full windows a week Ultra · per week
    ≈ $1,300     about 14.1× Pro; 15.4× per 5 hours AI Pro tokens per week
    99M     on Gemini 4 Neon at 79.7% cache; about 74M on Carbon
## Tokens per 5 hours and per week, by model
The quota is charged at the tokens’ list price, so the same tokens cost the most on Carbon and the least on Hydrogen. The table uses the mix we see in AI Pro traffic: 18.6% uncached input, 79.7% cache hits, 1.7% output. All models draw on the same quota, so a mixed week adds up in proportion.  
| Model  | List price (input / output per 1M)  | AI Pro · 5 hours  | AI Pro · week  | Ultra · 5 hours  | Ultra · week  |  
| --- | --- | --- | --- | --- | --- |  
| Gemini 4 Carbon (Argon same price)  |  List price (input / output per 1M): $4 / $20  |  AI Pro · 5 hours: 19M  |  AI Pro · week: 74M  |  Ultra · 5 hours: 300M  |  Ultra · week: 1B  |  
| Gemini 4 Neon  |  List price (input / output per 1M): $3 / $15  |  AI Pro · 5 hours: 26M  |  AI Pro · week: 99M  |  Ultra · 5 hours: 400M  |  Ultra · week: 1.4B  |  
| Gemini 4 Hydrogen  |  List price (input / output per 1M): $1.5 / $7.5  |  AI Pro · 5 hours: 51M  |  AI Pro · week: 200M  |  Ultra · 5 hours: 790M  |  Ultra · week: 2.8B  |  
Argon costs the same as Carbon, but Antigravity removes Argon and Gemini 3.8 Flash on 2026-11-30. A lower cache share means fewer tokens: uncached input costs 20× a cache read. At the average AI Pro request of about 93K tokens, a week of Neon is about 1,100 requests.
## What the quota is worth in API dollars
The weekly and 5-hour quotas priced at Gemini API list prices and compared with the subscription fee. A month is 4.35 weeks, assuming every week is used up.  
| Plan  | Per month  | Per 5 hours  | Per week (middle half)  | Full windows per week  | Per month, at list price  | Multiple of the fee  |  
| --- | --- | --- | --- | --- | --- | --- |  
| Google AI Pro  |  Per month: $19.99  |  Per 5 hours: $24  |  Per week (middle half): $92 ($81–$106)  |  Full windows per week: 3.8  |  Per month, at list price: $400  |  Multiple of the fee: 20.0×  |  
| Google AI Ultra ($199.99 tier)  |  Per month: $199.99  |  Per 5 hours: $370  |  Per week (middle half): $1,300 ($1,070–$1,610)  |  Full windows per week: 3.5  |  Per month, at list price: $5,655  |  Multiple of the fee: 28.3×  |  
Past the quota, Gemini 4 Carbon and Neon through Wokey cost 30% of Google’s list price and Hydrogen 20%: an AI Pro week of Neon comes to about $28 on Wokey. If you use every week in full, the subscription is cheaper than paying per token.
[Get a Wokey API keyarrow_forward](https://wokey.ai/api)
## Antigravity plans (official)
Google’s plans page describes the quotas only as “high” and “highest”. The Google AI plans page lists Ultra at “5x” and “20x higher usage limits vs. AI Pro”; the Antigravity docs give no multiples.  
| Plan  | Per month  | Gemini models  | What Google says about the quota  | Measured here (per week)  |  
| --- | --- | --- | --- | --- |  
| Free / AI Plus  |  Per month: $0 / $4.99  |  Gemini models: Gemini 4 Hydrogen (3.8 Flash until 11-30)  |  What Google says about the quota: Refreshed weekly, with a weekly limit  |  Measured here (per week): Not measured  |  
| Google AI Pro  |  Per month: $19.99  |  Gemini models: Carbon, Neon, Hydrogen (Argon until 11-30)  |  What Google says about the quota: Refreshed every 5 hours until the weekly limit; a higher weekly limit  |  Measured here (per week): ≈ $92  |  
| Google AI Ultra (5x)  |  Per month: $99.99  |  Gemini models: All  |  What Google says about the quota: “5x higher usage limits vs. AI Pro”  |  Measured here (per week): Too few accounts  |  
| Google AI Ultra (20x)  |  Per month: $199.99  |  Gemini models: All  |  What Google says about the quota: “20x higher usage limits vs. AI Pro”; the highest quota in Antigravity  |  Measured here (per week): ≈ $1,300  |  
AI Pro trials (standard and promotional) get a lower quota and fewer models; only Pro trials bundled with eligible premium devices match paid Pro. Claude and GPT models have a separate quota in Antigravity, not covered here.
## Limit rules
  * scheduleGemini models share one quota with two limits: a quota refreshed every 5 hours and a weekly cap. Once the weekly cap is reached, 5-hour refreshes no longer help until the period resets.
  * scheduleUsage is charged by the work done, and we measured it in proportion to the tokens’ API list price: Carbon is charged at its full $4 / $20, about 2.7× Hydrogen for the same tokens.
  * scheduleClaude and GPT models have a separate quota, with their own weekly and 5-hour limits.
  * scheduleOn Pro and Ultra you can keep going on purchased AI credits, charged at Gemini Enterprise prices, or choose to wait for the refresh.
  * schedulePaid Pro got Carbon on 2026-11-23, and Pro’s separate Argon quota was merged into the shared Gemini quota.


## How to stretch the quota
  * savingsUse Hydrogen for routine edits: the same tokens cost about 2.7× the quota on Carbon and about 2× on Neon.
  * savingsKeep the cache: uncached input costs 20× a cache read. Switch models rarely, avoid editing system prompts and rule files mid-session, and do not restart long sessions needlessly.
  * savingsLet Orchestrator plan with Neon and execute with Hydrogen instead of running Carbon throughout.
  * savingsWatch the Weekly Limit Remaining and Five Hour Limit Remaining meters in Settings; near the weekly cap, save hard problems for the next period.


## Method and limits
  * fact_checkData comes from real Google AI Pro and Ultra subscription accounts behind the Wokey gateway, including accounts no longer connected: Ultra from 2026-11-09 to 2026-11-30, AI Pro only from 2026-11-23, after its separate Argon quota was merged. For each rise of an account’s weekly and 5-hour meters, the Gemini requests through the gateway in the same stretch are priced at Gemini API list prices.
  * fact_checkAccount owners may also use an account elsewhere at the same time, which moves the meter more than the gateway traffic explains. Each account is fitted on its own as meter rise = gateway traffic at list price ÷ quota + a steady hourly use elsewhere, so use elsewhere does not pull the quota down. On AI Pro accounts with little use elsewhere, the fit matches a plain division.
  * fact_checkAI Pro: 28 accounts, 2.32B tokens; Ultra: 59 accounts, 11.5B tokens. Figures are the median account, with the middle half in brackets.
  * fact_checkMost Ultra accounts come from one source and are widely used elsewhere too, so Ultra is less certain than AI Pro: the middle half of accounts is 12–18× Pro. The 4 Ultra accounts used almost only on Wokey come to $1,460–$1,770 a week, at the top of that range or above.
  * fact_checkA regression by model puts Carbon, Neon and Hydrogen within about 12% of each other in list-price dollars per 100%, so the quota can be read as charged at list price.
  * fact_checkGoogle reports the two Ultra tiers with different tier IDs; the one measured here is taken to be the $199.99 tier from its size. The $99.99 tier has 3 accounts so far and is not published.
  * fact_checkGoogle can change the quotas at any time; the date on this page is the last check.


## FAQ
What are the Antigravity limits?expand_more
Google does not publish numbers. Measured on real accounts, Google AI Pro’s Gemini quota is worth about $92 of Gemini API usage a week at list prices and about $24 per 5 hours; Ultra ($199.99) is about $1,300 a week and $370 per 5 hours. In tokens, an AI Pro week is about 99M of Neon, 74M of Carbon or 200M of Hydrogen.
How much Gemini 4 Carbon does Google AI Pro get in Antigravity?expand_more
At the mix we see in real traffic (79.7% cache), Carbon alone is about 74M tokens a week and 19M per 5 hours. Carbon is charged at its full $4 / $20, the most expensive of the three; the same quota covers about 99M of Neon.
How many times Pro is Google AI Ultra? Is it really 20×?expand_more
The Google AI plans page says the $199.99 Ultra has “20x higher usage limits vs. AI Pro”. In Antigravity we measured about 14.1× Pro per week (about $1,300 vs $92; 12–18× for the middle half of accounts) and 15.4× per 5 hours. The Antigravity docs give no multiple. The $99.99 tier has too few accounts to publish.
When do Antigravity limits reset?expand_more
Pro and Ultra refresh every 5 hours until the weekly cap; the week runs from your own period start, not a fixed weekday. An AI Pro week is about 3.8 full 5-hour windows and an Ultra week about 3.5. Free and AI Plus refresh weekly only.
Do Carbon, Neon and Hydrogen use the quota at the same rate?expand_more
No, they are charged at list price. For the same tokens, Carbon ($4 / $20) costs the most, Neon ($3 / $15) about 3/4 of that and Hydrogen ($1.50 / $7.50) about 3/8. They share one quota, so an AI Pro week is about 74M of Carbon or 200M of Hydrogen.
What can I do when the Antigravity quota runs out?expand_more
Wait for the 5-hour refresh, or for the period reset if you hit the weekly cap. Pro and Ultra can continue on purchased AI credits. Or switch to a per-token API: Gemini 4 Carbon and Neon through Wokey cost 30% of Google’s list price and Hydrogen 20%, and work in Claude Code, Codex, opencode and other clients.
Is Google AI Pro worth it?expand_more
At $19.99 a month, using every week in full, the Gemini quota is worth about $400 of API usage, about 20× the fee. The limit is the window: about $24 per 5 hours, so heavy use hits the 5-hour and weekly caps first. For occasional use, paying per token is cheaper.
## Sources
  * [Antigravity plansopen_in_new](https://antigravity.google/docs/plans)
  * [Antigravity modelsopen_in_new](https://antigravity.google/docs/models)
  * [Gemini API pricingopen_in_new](https://aistudio.google.com/docs/pricing)
  * [Google AI plansopen_in_new](https://one.google.com/about/plans)


support_agent
