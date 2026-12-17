---
title: 'Antigravity Limits (Dec 2026): Pro $121 Neon / $40 Carbon | Wokey'
id: antigravity-limits-dec-2026-pro-121-neon-40-carbon-wokey
tags:
- e3-google-s4
- google-plan-allowances-575231
- e3-google-test
created: '2026-12-17T06:59:00.072555Z'
source: https://wokey.ai/antigravity-limits
source_domain: wokey.ai
fetched_at: '2026-12-17T06:58:59.913005Z'
fetch_provider: crawl4ai
status: draft
type: note
deprecated: false
summary: AI Pro · week (Neon / Hydrogen)
---

AI Pro · week (Neon / Hydrogen)
    ≈ $121     at list price, unchanged on Dec 1; ≈ $30 / 5h (middle half $112–$127) AI Pro · week (all Carbon)
    ≈ $40     halved on Dec 1 (was ≈ $80); ≈ $10 / 5h, billed at 3× list price Ultra ($199.99) · week
    ≈ $2,190     Neon/Hydrogen, ≈ 18.1× Pro ($600 / 5h = 20×); ≈ $730 on Carbon AI Pro tokens per week
    200M     on Neon at 87.1% cache; Carbon gets 49M (1/4)
## Tokens per 5 hours and per week (Gemini pool)
All three Gemini models draw from one shared quota, but not at the same rate: Neon and Hydrogen charge at 1× API list price, while Carbon has charged at 3× list price since 2026-12-01 (effectively $12 / $60 per 1M tokens inside Antigravity). For the same tokens, Carbon burns 4× as much quota as Neon and 8× as much as Hydrogen. The table uses the post-Dec-1 AI Pro traffic mix: 12.1% uncached input, 87.1% cache hits, 0.8% output.  
| Model  | List price (in / out per 1M)  | Quota weight  | AI Pro · 5h  | AI Pro · week  | Ultra · 5h  | Ultra · week  |  
| --- | --- | --- | --- | --- | --- | --- |  
| Gemini 4 Carbon  |  List price (in / out per 1M): $4 / $20  |  Quota weight: 3× list price  |  AI Pro · 5h: 12M  |  AI Pro · week: 49M  |  Ultra · 5h: 240M  |  Ultra · week: 890M  |  
| Gemini 4 Neon  |  List price (in / out per 1M): $3 / $15  |  Quota weight: 1× list price  |  AI Pro · 5h: 49M  |  AI Pro · week: 200M  |  Ultra · 5h: 980M  |  Ultra · week: 3.6B  |  
| Gemini 4 Hydrogen  |  List price (in / out per 1M): $1.5 / $7.5  |  Quota weight: 1× list price  |  AI Pro · 5h: 98M  |  AI Pro · week: 390M  |  Ultra · 5h: 2B  |  Ultra · week: 7.1B  |  
Argon and Gemini 3.8 Flash left personal Antigravity plans on 2026-12-01 (last gateway requests seen at 02:53–02:57 UTC); only Enterprise still lists them. A lower cache share means fewer tokens: uncached input costs 20× a cache read. At the post-Dec-1 AI Pro average of about 179K tokens per request, a week of Neon is about 1,100 requests.
## What the Gemini quota is worth in API dollars
The weekly and 5-hour Gemini quotas valued at Gemini API list prices and compared against the monthly fee (4.35 weeks per month, assuming every week is used up), shown separately for Neon/Hydrogen and all-Carbon use.  
| Plan & model mix  | Per month  | Per 5 hours  | Per week (middle half)  | Full windows per week  | Per month, at list price  | Multiple of the fee  |  
| --- | --- | --- | --- | --- | --- | --- |  
| Google AI Pro (Neon / Hydrogen)  |  Per month: $19.99  |  Per 5 hours: $30  |  Per week (middle half): $121 ($112–$127)  |  Full windows per week: 4.0  |  Per month, at list price: $526  |  Multiple of the fee: 26.3×  |  
| Google AI Pro (all Carbon)  |  Per month: $19.99  |  Per 5 hours: $10  |  Per week (middle half): $40 ($37–$42)  |  Full windows per week: 4.0  |  Per month, at list price: $175  |  Multiple of the fee: 8.8×  |  
| Google AI Ultra $199.99 (Neon / Hydrogen)  |  Per month: $199.99  |  Per 5 hours: $600  |  Per week (middle half): $2,190 ($1,990–$2,430)  |  Full windows per week: 3.6  |  Per month, at list price: $9,527  |  Multiple of the fee: 47.6×  |  
| Google AI Ultra $199.99 (all Carbon)  |  Per month: $199.99  |  Per 5 hours: $200  |  Per week (middle half): $730 ($663–$810)  |  Full windows per week: 3.6  |  Per month, at list price: $3,175  |  Multiple of the fee: 15.9×  |  
Past the quota, Gemini 4 Carbon through Wokey costs 30% of Google’s list price, Neon 15% and Hydrogen 20%: an AI Pro week of Neon comes to about $18 on Wokey, and a full AI Pro week of Carbon comes to about $12. Heavy Carbon sessions hit the ≈ $10 5-hour cap quickly.
[Get a Wokey API keyarrow_forward](https://wokey.ai/api)
## Antigravity plans (official)
Google’s plans page describes quotas only as “high” and “highest”. The Google AI plans page lists Ultra at “5x” and “20x higher usage limits vs. AI Pro”. Once Carbon’s higher quota weight is accounted for, Ultra ($199.99) measures right around 20× Pro on the 5-hour window.  
| Plan  | Per month  | Gemini models  | What Google says about the quota  | Measured here (per week, post-Dec-1)  |  
| --- | --- | --- | --- | --- |  
| Free / AI Plus  |  Per month: $0 / $4.99  |  Gemini models: Gemini 4 Hydrogen  |  What Google says about the quota: Refreshed weekly, with a weekly limit  |  Measured here (per week, post-Dec-1): Not measured  |  
| Google AI Pro (paid)  |  Per month: $19.99  |  Gemini models: Neon (default), Carbon, Hydrogen, Orchestrator  |  What Google says about the quota: Refreshed every 5 hours until the weekly limit; a higher weekly limit  |  Measured here (per week, post-Dec-1): Gemini ≈ $121 Neon / $40 Carbon  |  
| Google AI Ultra (5x)  |  Per month: $99.99  |  Gemini models: All  |  What Google says about the quota: “5x higher usage limits vs. AI Pro”  |  Measured here (per week, post-Dec-1): Gemini: too few accounts; Claude Opus 5.5 ≈ $24–$26 (1-account test)  |  
| Google AI Ultra (20x)  |  Per month: $199.99  |  Gemini models: All  |  What Google says about the quota: “20x higher usage limits vs. AI Pro”; the highest quota in Antigravity  |  Measured here (per week, post-Dec-1): Gemini ≈ $2,190 Neon / $730 Carbon  |  
Standard free and promotional AI Pro trials get a lower quota and default to Gemini 4 Hydrogen only; only Pro trials bundled with eligible premium devices match paid Pro. Argon, Gemini 3.8/3.7/3.6 Flash and 3.1 Pro are Enterprise only. Third-party models (Claude Opus 5.5 and Sonnet 5.5 as of Dec 5) have a separate quota pool, detailed below.
## Before vs after December 1, 2026: what actually changed
Comparison of per-model regressions and per-account fits across two clean windows: 2026-11-23 to 12-01 12:00 UTC vs 2026-12-01 13:30 UTC to 12-05 16:00 UTC (excluding the 90-minute cutover window).  
| Plan & model  | Before Dec 1 (11-23 to 12-01 12:00 UTC)  | After Dec 1 (12-01 13:30 to 12-05)  | Measured change  |  
| --- | --- | --- | --- |  
| AI Pro · Gemini 4 Carbon  |  Before Dec 1 (11-23 to 12-01 12:00 UTC): ≈ $80/wk · ≈ $20/5h (1.5× list price)  |  After Dec 1 (12-01 13:30 to 12-05): ≈ $40/wk · ≈ $10/5h (3× list price)  |  Measured change: Halved (-50%); weight doubled  |  
| AI Pro · Gemini 4 Neon  |  Before Dec 1 (11-23 to 12-01 12:00 UTC): ≈ $119/wk · ≈ $31/5h (1× list price)  |  After Dec 1 (12-01 13:30 to 12-05): ≈ $121/wk · ≈ $30/5h (1× list price)  |  Measured change: Unchanged  |  
| AI Pro · Gemini 4 Hydrogen  |  Before Dec 1 (11-23 to 12-01 12:00 UTC): ≈ $81–$104/wk · ≈ $26/5h (1× list price)  |  After Dec 1 (12-01 13:30 to 12-05): ≈ $109/wk · ≈ $26–$29/5h (1× list price)  |  Measured change: Unchanged  |  
| Ultra ($199.99) · Carbon  |  Before Dec 1 (11-23 to 12-01 12:00 UTC): ≈ $1,230/wk · ≈ $355/5h (1.5× list price)  |  After Dec 1 (12-01 13:30 to 12-05): ≈ $730/wk · ≈ $200/5h (3× list price)  |  Measured change: Roughly halved (-45% to -50%)  |  
| Ultra ($199.99) · Neon  |  Before Dec 1 (11-23 to 12-01 12:00 UTC): ≈ $1,850/wk · ≈ $530/5h (1× list price)  |  After Dec 1 (12-01 13:30 to 12-05): ≈ $2,190/wk · ≈ $600/5h (1× list price)  |  Measured change: Unchanged (5h ≈ 20× Pro)  |  
| Argon / Gemini 3.8 Flash  |  Before Dec 1 (11-23 to 12-01 12:00 UTC): Available on personal plans through Nov 30  |  After Dec 1 (12-01 13:30 to 12-05): Stopped ~02:55 UTC Dec 1; Enterprise only  |  Measured change: Removed from personal plans  |  
On an unweighted mixed-model average, AI Pro fell from ≈ $94/wk to ≈ $61/wk (-35%), explaining why developers reported a “silent ~40% cut” on Dec 1: anyone running mostly Carbon lost half their quota, while anyone running Neon or Hydrogen kept their full pre-Dec-1 limit.
## Third-party model quota, measured: Claude Opus 5.5 (separate pool)
Antigravity puts Gemini and partner models in two independent quota pools (as of 2026-12-05 the third-party group lists Claude Opus 5.5 and Claude Sonnet 5.5; GPT-OSS 120B was dropped after Dec 1). Unlike Gemini’s ~3.7–4.0 full 5-hour windows per week, Wokey’s gateway telemetry shows the third-party pool’s 5-hour-to-weekly burn ratio is exactly 2.000× on both Pro and Ultra — meaning a week holds exactly 2 full 5-hour windows. The table below reports a controlled single-account measurement taken on 2026-12-05 on Google AI Ultra 5x ($99.99/mo), starting at 100% weekly remaining and running Claude Opus 5.5 (High) until one full 5-hour window was exhausted (leaving exactly 50% weekly remaining).  
| Metric  | Measured (Claude Opus 5.5 High · 1 Ultra 5x account)  | Details  |  
| --- | --- | --- |  
| Per full 5-hour window (3p-5h)  |  Measured (Claude Opus 5.5 High · 1 Ultra 5x account): ≈ $11.9–$12.8 (≈ 25M tokens)  |  Details: 5 sessions, 205 calls; 867,442 uncached input, 23,618,435 cache read (95.7% cache hit), 186,849 output; without caching, the same tokens list at $101.68  |  
| Per weekly cap (3p-weekly)  |  Measured (Claude Opus 5.5 High · 1 Ultra 5x account): ≈ $24–$26 (≈ 49M tokens)  |  Details: Exactly 2.0 full 5-hour windows (one full 5h window uses 50% of the week, matching gateway telemetry)  |  
| Per month (4.35 full weeks)  |  Measured (Claude Opus 5.5 High · 1 Ultra 5x account): ≈ $104–$111  |  Details: At Anthropic API list prices, about 1.0×–1.1× the $99.99 Ultra 5x monthly fee  |  
| List-price breakdown (5h)  |  Measured (Claude Opus 5.5 High · 1 Ultra 5x account): $11.93 (at $4 input) / $12.80 (at $5 cache write)  |  Details: Opus 5.5 list price: $4 input, $5 5m cache write, $0.20 cache read, $20 output per 1M; cache read $4.72 + output $3.74 + uncached input $3.47/$4.34  |  
Single-account local measurement (Claude Opus 5.5 (High) on Ultra 5x only — do not extrapolate directly to AI Pro, Ultra 20x or Claude Sonnet 5.5). Two caveats: (1) local usage logs record 0 for cache writes even though subsequent calls hit cache for prior input + output, so we report both $4 plain input and $5 5-minute cache write — the upper bound ($12.80/5h, $26/wk) is closer to real API billing; (2) Claude’s local records have no separate thinking-token field (Anthropic bills thinking inside output tokens, so it is likely included, though output would be understated if the client omitted it), and 2 interrupted empty-usage calls in the 5th session were excluded.
## Limit rules
  * scheduleAntigravity has two separate quota pools: Gemini models (Neon, Carbon, Hydrogen, Orchestrator) and third-party partner models (Claude Opus 5.5 and Claude Sonnet 5.5 as of 2026-12-05). Each pool has its own 5-hour and weekly limits.
  * scheduleThe weekly-to-5-hour ratio differs sharply between the two pools: Gemini gives ~3.7–4.0 full 5-hour windows per week, while the third-party Claude pool gives exactly 2.0 full 5-hour windows per week on both Pro and Ultra — two full 5-hour sessions exhaust the entire week.
  * scheduleSince 2026-12-01, the Gemini pool is not charged uniformly at 1× list price: Neon and Hydrogen charge at 1× list price, while Carbon charges at 3× list price. For the same tokens, Carbon burns 4× as much quota as Neon and 8× as much as Hydrogen.
  * scheduleCarbon’s 3× weight applies across uncached input, cache reads and output, and shows the same ~3× rate both below and above 200K context.
  * scheduleOn Pro and Ultra you can keep going on purchased AI credits, charged at Gemini Enterprise consumption prices, or set Overages to Never and wait for the refresh.


## How to stretch the quota after Dec 1
  * savingsKeep Gemini 4 Neon as your default and use Hydrogen for routine edits: since Dec 1, the same tokens burn 4× the quota on Carbon vs Neon and 8× vs Hydrogen. Reserve Carbon for hard planning or debugging steps.
  * savingsSave Claude Opus 5.5 for high-value tasks: the third-party pool only holds 2 full 5-hour windows per week (≈ $24–$26/wk on Ultra 5x), and getting ≈ 25M tokens per window depends on keeping cache hit rates above 95%.
  * savingsLet Orchestrator plan with Neon and execute with Hydrogen instead of running Carbon throughout.
  * savingsUse /swarm selectively: a coordinator spawns parallel workers and verifiers in separate contexts that all draw from the same plan pool. Reserve Carbon for coordinator or verifier roles and assign routine workers to Neon or Hydrogen.
  * savingsKeep the cache: uncached input costs 20× a cache read. Switch models rarely, avoid editing system prompts and rule files mid-session, and watch both the Gemini and Claude meters in Settings.


## Method and limits
  * fact_checkHeadline Gemini figures use raw quota readings and matching per-minute gateway traffic on real Google AI Pro and Ultra accounts from 2026-12-01 (after the 2026-12-01 13:30 UTC cutover) to 2026-12-05. Pure-Carbon AI Pro 5-hour stretches pinpoint the cutover: $19.6 at 12:56–13:11 UTC on Dec 1, $14.7 during 13:11–13:26 UTC, and $10.0 from 13:48 UTC onward.
  * fact_checkA pooled 3-model regression with per-account off-gateway intercepts first verified the model weights: on post-Dec-1 AI Pro 5-hour windows, R² jumps from 0.77 (single list-price weight) to 0.92, with Carbon burning 2.80× Neon per list-price dollar (2.91× weekly; 2.87× on Ultra 5h). Each account is then fitted on weighted dollars (Carbon 3×, Neon and Hydrogen 1×) to recover the Neon-equivalent quota.
  * fact_checkEach account is fitted independently as meter rise = weighted list-price dollars ÷ quota + a steady hourly use elsewhere, so off-Wokey use does not pull the quota down. Post-Dec-1 sample: AI Pro 23 accounts (7 owners, 1.17B tokens); Ultra 33 accounts weekly (4 owners, 11.2B tokens) and 38 accounts on the 5-hour meter.
  * fact_checkCross-check: pooling the full 2026-11-23 to 12-05 window with piecewise Carbon weights (1.5× before Dec 1, 3× after) gives AI Pro $120/week ($114–$125) and $31/5h across 54 accounts (13 owners, 5.01B tokens), within $1 of the post-Dec-1 window.
  * fact_checkPost-Dec-1 includes 13 Ultra accounts with minimal off-gateway use (≤ 0.2 pt/h), whose median is $2,120/week (the cleanest single account, R² = 0.98, measures $2,390/week on Neon and $795/week on Carbon), tightening Ultra far beyond our Nov 30 check; the middle half of accounts is 16–20× Pro.
  * fact_checkThe third-party Claude pool figure comes from a single Google AI Ultra 5x ($99.99/mo) account on Antigravity Desktop on 2026-12-05, summing Vertex-returned Anthropic usage rows (req_vrtx_* request IDs) across 5 Claude Opus 5.5 (High) sessions (205 calls; 2 empty interrupted calls excluded) that ran from 100% weekly remaining to a full 5-hour cap and exactly 50% weekly remaining. Wokey gateway telemetry independently confirms an exact 2.000× ratio between 3p-5h and 3p-weekly across Pro and Ultra accounts.
  * fact_checkFor the Gemini pool, the $99.99 (5x) tier has only 4 fittable gateway accounts across the whole history (pre-Dec-1 5h median ≈ $151, right at 5× Pro; none meeting the point floor post-Dec-1) and is not published as a Gemini main-table row. Google can change quotas or model weights at any time; the date on this page is the last re-measurement.


## FAQ
Did Google cut Antigravity limits in December 2026?expand_more
Yes for Gemini 4 Carbon, no for Neon and Hydrogen. Measured on real accounts behind the Wokey gateway, around 13:30 UTC on 2026-12-01 (the day Carbon ended its $2 / $10 intro pricing and moved to $4 / $20), Google doubled Carbon’s Antigravity quota weight from 1.5× to 3× its list price — cutting Carbon’s effective quota in half: AI Pro dropped from ≈ $80 to ≈ $40 a week ($20 → $10 per 5 hours), and Ultra 5-hour Carbon dropped from ≈ $355 to ≈ $200. Gemini 4 Neon and Hydrogen stayed at 1× list price (Pro ≈ $121/week, $30/5h). Heavy Carbon users saw a 35%–50% drop; switching everyday work to Neon or Hydrogen restores the full pre-Dec-1 quota.
How much Claude Opus 5.5 (third-party) quota do you get in Antigravity?expand_more
Claude uses a separate third-party quota pool from Gemini, and its weekly cap is exactly 2.0 full 5-hour windows (one full 5-hour window consumes 50% of the week). In our 2026-12-05 single-account local measurement on Google AI Ultra 5x ($99.99/mo), Claude Opus 5.5 (High) gave ≈ $11.9–$12.8 at Anthropic API list prices per 5 hours (205 calls, ≈ 25M tokens at 95.7% cache hit rate) and ≈ $24–$26 per week (≈ 49M tokens) — roughly $104–$111/month (1.0×–1.1× the Ultra 5x fee). AI Pro, Ultra 20x and Claude Sonnet 5.5 have not been measured separately yet.
What are the Antigravity limits?expand_more
Google does not publish numbers. Measured on real accounts as of 2026-12-05, Google AI Pro’s shared Gemini quota is worth about $121 a week ($30 per 5 hours) at API list prices on Gemini 4 Neon or Hydrogen, or about $40 a week ($10 per 5 hours) on Gemini 4 Carbon because Carbon charges at 3× list price. Ultra ($199.99) is about $2,190 a week ($600 per 5 hours) on Neon/Hydrogen, or $730 a week ($200 per 5 hours) on Carbon. On the separate third-party pool, Claude Opus 5.5 on Ultra 5x ($99.99) measured ≈ $24–$26 per week.
How much Gemini 4 Carbon does Google AI Pro get in Antigravity?expand_more
After 2026-12-01, about half as much as before: at the real traffic mix we observe (87.1% cache), Carbon alone is about 49M tokens a week (≈ $40 at list price) and about 12M per 5 hours (≈ $10). The same quota covers about 200M of Neon (4×) or 390M of Hydrogen (8×).
How many times Pro is Google AI Ultra? Is it really 20×?expand_more
The Google AI plans page says the $199.99 Ultra has “20x higher usage limits vs. AI Pro”. Once Carbon’s higher quota weight is modeled instead of averaging Carbon-heavy Ultra accounts with Neon-heavy Pro accounts, Ultra’s Gemini pool measures about 18.1× Pro per week ($2,190 vs $121; 16–20× for the middle half) and 20.0× per 5 hours ($600 vs $30) — closely matching Google’s 20× claim. Our earlier Nov 30 unweighted figure (14×) was pulled down by Ultra’s heavier Carbon mix. The $99.99 tier still has too few Gemini gateway accounts to publish.
Do Carbon, Neon and Hydrogen use the quota at the same rate?expand_more
No, and the gap doubled on 2026-12-01. Neon ($3 / $15) and Hydrogen ($1.50 / $7.50) charge at 1× API list price, while Carbon ($4 / $20) charges at 3× list price (effectively $12 / $60). For the same tokens, Carbon burns 4× as much quota as Neon and 8× as much as Hydrogen.
When do Antigravity limits reset?expand_more
Paid Pro and Ultra refresh every 5 hours until the weekly cap; the week runs from your own period start, not a fixed weekday. On the Gemini pool, an AI Pro week is about 4.0 full 5-hour windows and an Ultra week about 3.6; on the third-party Claude pool, a week is exactly 2.0 full 5-hour windows. Free and AI Plus refresh weekly only.
What can I do when the Antigravity quota runs out?expand_more
Wait for the 5-hour refresh, or for the period reset if you hit the weekly cap. Pro and Ultra can enable AI credits at Gemini Enterprise consumption rates. Or switch to a per-token API: Gemini 4 Carbon through Wokey costs 30% of Google’s list price, Neon 15% and Hydrogen 20% (a full AI Pro week of Carbon is about $12 on Wokey), and Wokey also serves Claude Opus 5.5 pay-as-you-go with no 5-hour or weekly caps, usable in Claude Code, Codex, opencode and other clients.
Are Google AI Pro and Ultra still worth it after the December 2026 change?expand_more
On AI Pro ($19.99/mo), if you mainly use Neon or Hydrogen and use every week in full, the Gemini quota is still worth about $526 at list prices (about 26× the fee); heavy Carbon use dropped to about $175/month with a tight ≈ $10 5-hour cap. If you are eyeing Ultra 5x ($99.99/mo) specifically for Claude Opus 5.5, the Claude pool alone measured only ≈ $24–$26/week (≈ $104–$111/month), so Ultra makes the most sense when Gemini is your primary workload.
How fast does Antigravity /swarm mode burn quota?expand_more
Antigravity’s /swarm multi-agent mode spins up a coordinator, parallel workers (each with its own git worktree and context), and verifiers that all draw from the same plan quota simultaneously — burning through limits several times faster than a single chat. On our measured numbers, an AI Pro 5-hour Gemini window is worth about $30 on Neon/Hydrogen and only ≈ $10 on Carbon at its 3× weight (Ultra 20x: ≈ $600 / $200), so running multiple Carbon or Claude workers in parallel can exhaust a 5-hour block in one complex run. Save /swarm for large decoupled tasks, assign lighter models (Neon or Hydrogen) to routine workers, or offload parallel coding agents (Claude Code, Codex, opencode) to pay-per-token Wokey API (Gemini 4 Neon at 15% of list price, Carbon at 30%) with no 5-hour or weekly locks.
## Sources
  * [Antigravity plansopen_in_new](https://antigravity.google/docs/plans)
  * [Antigravity modelsopen_in_new](https://antigravity.google/docs/models)
  * [Gemini API pricingopen_in_new](https://aistudio.google.com/docs/pricing)
  * [Claude Opus 5.5 pricingopen_in_new](https://www.anthropic.com/claude-opus-5-5)
  * [Google AI plansopen_in_new](https://one.google.com/about/plans)


support_agent
