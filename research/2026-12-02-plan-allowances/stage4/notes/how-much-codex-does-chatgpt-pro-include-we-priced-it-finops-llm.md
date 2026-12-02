---
title: How Much Codex Does ChatGPT Pro Include? We Priced It · FinOps LLM
id: how-much-codex-does-chatgpt-pro-include-we-priced-it-finops-llm
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:09:57.448125Z'
updated: '2026-12-02T16:36:00.385693Z'
source: https://finopsllm.com/research/codex-usage-limits-chatgpt-pro
source_domain: finopsllm.com
fetched_at: '2026-12-02T15:09:57.317002Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'FinOps LLM (updated 2026-10-10): Plus weekly Codex window median $67 API-priced
  (27 windows, GPT-5.6/6 era); Pro 5x/20x figures are Plus x multiplier projections,
  not measured. Pre-6.2.'
utility_score: 14.0
---

[Skip to content](https://finopsllm.com/research/codex-usage-limits-chatgpt-pro#main-content)
# How much Codex does ChatGPT Pro include? We priced the weekly limit in dollars
Updated October 10, 2026 · first published September 27, 2026
**Quick answer:** A full weekly Codex window on ChatGPT Plus has been worth a median $67 of API-priced usage since August 2026. OpenAI sells Pro as 5x and 20x the Plus allowance, which projects to about $335 a week on... 
**A full weekly Codex window on ChatGPT Plus has been worth a median $67 of API-priced usage since August 2026.** OpenAI sells Pro as 5x and 20x the Plus allowance, which projects to about $335 a week on Pro 5x ($100) and about $1,340 a week on Pro 20x ($200). Those Pro figures hold only if the weekly window scales as far as the 5-hour one, and there is a simple way to check that yourself.
This page answers one question from our [full 60-day study of ChatGPT Pro and Codex against Claude Max](https://finopsllm.com/research/claude-max-vs-chatgpt-pro-codex-200): how much Codex a ChatGPT plan really gives you. The numbers come from 27 measured weekly Codex windows, priced at the OpenAI API list price in force on the day of each request.
## How do Codex usage limits work?
**Two rolling windows, one of 5 hours and one of a week, spent in tokens rather than messages.** Codex shows each window as a percentage used, and a run stops when either one reaches 100%. How fast you use it depends on the model, how much context the session holds, how hard the model reasons and how many tools it calls. A long session in a large repository costs more per turn than a fresh one.
Because Codex logs the percentage alongside every request, you can price a window in dollars. Divide the API cost of the requests by the percentage points they used, then multiply by 100.
## When do Codex usage limits reset?
**The 5-hour window resets 5 hours after it opens, and the weekly window about 7 days after its first request, not on a fixed calendar day.** A new weekly period starts with your first Codex request after the last one ended, so two users on the same plan reset on different days. The two windows are checked separately: a fresh 5-hour window does not help if the weekly gauge is at 100%.
  * **Check your reset time** in the ChatGPT usage dashboard, or run `/status` in Codex CLI.
  * **Hit the limit early?** Plus and Pro users can buy extra credits instead of waiting for the reset.
  * **“Will Codex reset early?”** OpenAI has granted one-off weekly resets to paid users, but they are occasional and announced by OpenAI, not something you can schedule around. See our [Codex reset log](https://finopsllm.com/research/codex-reset-history) for every recent one and how banked resets work.


## How much is a week of Codex on ChatGPT Plus worth?
**$67 at API prices since August 2026, and $115 before that.** The last seven weekly windows we measured all fell between $61 and $81.
Codex Plus weekly window value over time $0$40$80$120$160$200$240MarAprMayJunJulAugSepGPT-5.4 / 5.5 era: median $115GPT-5.6 / 6 era: median $67ChatGPT Plus (Codex): API-equivalent $ held by one full weekly windowEach dot is one weekly window. Value = 100 × API-dollars spent ÷ percentage points of the weekly gauge consumed; dot size is how much of the window was used (windows under 30pp excluded). The August drop tracks the price list more than the quota: GPT-5.6 Sol lists at $2/$10 against $5/$30 for GPT-5.5.  
| Month  | Codex API-equivalent $ (Plus, $20)  | Multiple of the fee  |  
| --- | --- | --- |  
| Jun 2026  | $302  | 15x  |  
| Jul 2026  | $736  | 37x  |  
| Aug 2026  | $640  | 32x  |  
## Did Codex limits get smaller in August?
**Probably not. The tokens got cheaper.** In August the default Codex model moved from GPT-5.5, listed at $5 input and $30 output per million tokens, to Sol at $2 and $10. If the weekly quota tracks compute, cheaper tokens mean fewer dollars per window for the same amount of work.
## ChatGPT Plus vs Pro: how much more Codex do Pro 5x and Pro 20x include?
**About $335 a week on Pro 5x and about $1,340 a week on Pro 20x, projected.** We haven’t run the Pro plans. These are the measured $67 Plus week multiplied by OpenAI’s published 5x and 20x.  
| Plan  | Price / month  | Codex API $ per week  | Basis  |  
| --- | --- | --- | --- |  
| ChatGPT Plus  | $20  | $67  | Measured  |  
| ChatGPT Pro 5x  | $100  | ~$335  | Plus × 5, projected  |  
| ChatGPT Pro 20x  | $200  | ~$1,340  | Plus × 20, projected  |  
One caution comes from the other side of the market. Anthropic also labels its $200 plan 20x, and there the weekly limit turned out to be only about [1.5 to 2 times the $100 plan’s](https://finopsllm.com/research/claude-max-20x-vs-5x-weekly-limit). OpenAI’s weekly window may scale fully, or it may not.
## How can you check whether Pro 20x really gives 20x per week?
**Watch the weekly gauge during your first week.** A full Plus week is one twentieth of a full Pro 20x week, or 5 percentage points. A full, Plus-sized day of work should therefore move the Pro 20x weekly gauge by about 1 point. If it moves by 3 or 4, your real weekly multiplier is closer to 5x than 20x.
## Is Codex on ChatGPT Pro better value than Claude Max?
**At $200, yes, by about 2.4x on finished coding tasks, provided the weekly multiplier holds above about 7x.** Claude Max 20x holds more API value per week, at about $1.86k. But GPT-6 Sol needed 3.3 times (DataCamp) to 4.2 times (codeongrass) fewer dollars than Claude to finish the same job. At $100, Claude Max 5x and ChatGPT Pro 5x come out close to even. The [full study](https://finopsllm.com/research/claude-max-vs-chatgpt-pro-codex-200) has the tasks-per-week table and the break-even chart.
Availability varies, too. buildthisnow reports that new sign-ups to the $200 Pro tier have been paused since 10 September 2026.
## New: 12 days of real Codex Pro $100 logs
We logged every token of a heavy Codex fortnight and published the data. A full Pro $100 week was worth $175 at API prices, so the [real multiplier is 2.6x Plus, not 5x](https://finopsllm.com/research/chatgpt-pro-100-real-codex-multiplier). Using global and banked resets we got [8 weekly windows in 12 days](https://finopsllm.com/research/codex-pro-100-heavy-user-resets-log), worth [$1,211 of API usage](https://finopsllm.com/research/codex-resets-value-12-days). We also worked out [when to redeem a banked reset](https://finopsllm.com/research/codex-banked-reset-when-to-redeem) and why [98% of the input was cached](https://finopsllm.com/research/codex-prompt-caching-cost). Every article ships its CSV.
## Sources
  * [OpenAI Help: Paid weekly Work and Codex rate limit resets](https://help.openai.com/en/articles/20001507-paid-weekly-work-and-codex-rate-limit-resets)
  * [OpenAI: Codex plans and usage limits](https://learn.chatgpt.com/docs/pricing)
  * [OpenAI API pricing](https://developers.openai.com/api/docs/pricing)
  * [DataCamp: GPT-6 Sol vs Claude Opus 5.5](https://www.datacamp.com/blog/gpt-6-sol-vs-claude-opus-5-5)
  * [codeongrass: Claude Code vs Codex for heavy users](https://codeongrass.com/blog/claude-code-vs-codex-heavy-users-limits-costs-switching/)
  * [buildthisnow: Codex vs Claude Code usage limits](https://www.buildthisnow.com/blog/guide/development/codex-vs-claude-code-usage-limits)


## Frequently asked questions
### How much Codex usage does ChatGPT Plus include per week?
A full weekly Codex window on Plus was worth a median $67 at API list prices from August 2026, after the default model moved to cheaper GPT-6 Sol tokens. Before that it was about $115.
### How much Codex does ChatGPT Pro 20x include?
About $1,340 of API-priced usage a week, projected as 20 times a measured $67 Plus week. Pro 5x projects to about $335. Both assume the weekly window scales like the 5-hour one.
### Is ChatGPT Pro worth it for Codex?
Only if you run out of the Plus weekly window most weeks. A full Plus week of Codex was worth a median $67 at API prices; Pro 5x projects to about $335 a week and Pro 20x to about $1,340, if the weekly window scales like the 5-hour one. If Plus rarely runs out, Pro buys headroom you will not use.
### When do Codex usage limits reset?
Codex has two separate windows. The 5-hour window resets 5 hours after it opens; the weekly window resets about 7 days after its first request, not on a fixed day. The ChatGPT usage dashboard and /status in Codex CLI show the exact reset time, and Plus and Pro users can buy extra credits if they run out first.
## Related
  * [Claude vs Codex in October 2026: which wins at $100](https://finopsllm.com/research/claude-vs-codex-october-2026)
  * [Fable 5.1 vs Opus 5.5: is 2.5x worth it?](https://finopsllm.com/research/claude-fable-5-1-vs-opus-5-5-cost)
  * [ChatGPT Pro $100 is really 2.6x Plus, not 5x](https://finopsllm.com/research/chatgpt-pro-100-real-codex-multiplier)
  * [8 Codex weekly windows in 12 days on Pro $100](https://finopsllm.com/research/codex-pro-100-heavy-user-resets-log)
  * [How resets turned a $40 plan into $1,211 of usage](https://finopsllm.com/research/codex-resets-value-12-days)
  * [When to redeem a Codex banked reset](https://finopsllm.com/research/codex-banked-reset-when-to-redeem)
  * [98% of our Codex input was cached: the bill](https://finopsllm.com/research/codex-prompt-caching-cost)
  * [Codex usage limit resets: how they work, and a dated log](https://finopsllm.com/research/codex-reset-history)
  * [Claude Max vs ChatGPT Pro: the full 60-day study](https://finopsllm.com/research/claude-max-vs-chatgpt-pro-codex-200)
  * [Claude Max 20x vs 5x: the weekly limit, measured](https://finopsllm.com/research/claude-max-20x-vs-5x-weekly-limit)
  * [How many tokens Claude Pro and Max give you](https://finopsllm.com/research/claude-pro-max-tokens-limit)


**Want this applied to your stack?** Bring the provider bills, gateway logs, and top workflows; we will map the cost drivers and savings path. [Book a free audit →](https://finopsllm.com/book?utm_source=direct&utm_medium=none&utm_campaign=book)
**Just want live token cost tracking?** [Start free with Tidal Telemetry →](https://telemetry.llmcfo.com)
[Back to finopsllm.com](https://finopsllm.com/research)
