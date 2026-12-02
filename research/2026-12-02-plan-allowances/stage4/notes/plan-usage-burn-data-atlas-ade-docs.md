---
title: Plan usage burn data · Atlas ADE docs
id: plan-usage-burn-data-atlas-ade-docs
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:10:04.431487Z'
updated: '2026-12-02T16:35:58.868884Z'
source: https://atlas-ade.dev/docs/plan-usage-burn-data/
source_domain: atlas-ade.dev
fetched_at: '2026-12-02T15:10:04.039608Z'
fetch_provider: crawl4ai
status: deprecated
type: note
tier: ground_truth
content_type: docs
deprecated: false
summary: Docs / Field guide / Plan usage burn dataVIEW .MDCOPY AS MARKDOWN
utility_score: 13.0
---

[Skip to content](https://atlas-ade.dev/docs/plan-usage-burn-data/#main)
Docs / Field guide / **Plan usage burn data**[VIEW .MD](https://atlas-ade.dev/docs/plan-usage-burn-data/index.md)COPY AS MARKDOWN
# Plan usage burn data
Generated from model a5v3 · Last checked against a live meter 29/10/2026
Claude Code plans don't give you a token allowance. They give you two meters that run from 0 to 100%. This page shows what moves those meters, and what the same usage would cost at API prices. Every reading here was taken in interactive Claude Code sessions on an Ultra plan (formerly Max 20x); the other plans are derived from it.
Measured by the team behind [Atlas ADE](https://atlas-ade.dev/), the meta-harness for your agentic workflows. It's free and open source under the MIT licence.
> Model a5v3 · last checked against a live meter on 29/10/2026 · measured on an Ultra plan (formerly Max 20x)
## What a week holds, by plan[#](https://atlas-ade.dev/docs/plan-usage-burn-data/#what-a-week-holds-by-plan)  
| Plan  | Price a month  | Opus cache-read tokens a week  | In one five-hour window  | Source  |  
| --- | --- | --- | --- | --- |  
| Pro  | $20  | 1.2B  | 150M  | derived from Ultra  |  
| Max (formerly Max 5x)  | $100  | 6B  | 760M  | derived from Ultra  |  
| Ultra (formerly Max 20x)  | $200  | 12B  | no limit  | measured  |  
Cache reads are the figure the model pins down best; output figures are the least certain part of the fit.
Only Ultra is measured. Pro and Max are derived from it using the plan-size ratios in u/flobernd's subscription cost model ([phoebis](https://github.com/phoebis-project/phoebis), MIT), so treat them as estimates. Earlier versions of this page used the limits [shellac](https://she-llac.com/claude-limits) published on 25/01/2026. Note the shape: Ultra's week is about twice Max's, and before 31/10/2026 its five-hour window was about four times Max's. Plan prices checked 31/10/2026.
## The two meters[#](https://atlas-ade.dev/docs/plan-usage-burn-data/#the-two-meters)
  * **Weekly** : the budget. 100% is one week's allowance, and it resets once a week.
  * **Five-hour** : a speed limit inside the week on Pro and Max. Ultra has had no five-hour limit since 31/10/2026 (verified accounts). Measured on Ultra before that change, the same work moved it about 3.96× as far as the weekly meter, so a full five-hour window is about 25% of a week.


## Interactive and headless use[#](https://atlas-ade.dev/docs/plan-usage-burn-data/#interactive-and-headless-use)
u/flobernd found why: Claude meters a request by where it came from, so an interactive session and a headless `claude -p` run of the same work move the five-hour window by different amounts.
Headless runs (`claude -p`, or the Agent SDK) are metered differently from interactive sessions. On Pro and Max, they use up the five-hour window faster for the same work, while the weekly meter moves much less. One public measurement over three Ultra (formerly Max 20x) accounts, measured before the change, found headless work moved the five-hour meter about 1.5 times as far ([claude-usage-tracker](https://github.com/jonathanavis96/claude-usage-tracker/blob/main/docs/findings/2026-10-05-headless-repro/PROOF.md)). In our own data, interactive work showed no weekday peak-hours effect. Our weekly figures include some headless use, so for purely interactive work they may read slightly low.
## What 1% of an Ultra week buys[#](https://atlas-ade.dev/docs/plan-usage-burn-data/#what-1-of-an-ultra-week-buys)
Every request spends four kinds of token, and the meter weighs them very differently. Each row is how many tokens of that kind alone would move the weekly meter by 1%.  
| What you spend  | Opus tokens per 1%  | Sonnet tokens per 1%  | Fable 5.1 tokens per 1% (estimate)  | Those Opus tokens at API prices  |  
| --- | --- | --- | --- | --- |  
| Output  | 460k  | 760k  | 180k  | about $9  |  
| Input  | 2M  | 3.4M  | 790k  | about $8  |  
| Cache read  | 120M  | 200M  | 46M  | about $24  |  
| Cache write  | 3.2M  | 5.3M  | 1.2M  | about $26 at the one-hour price, $16 at the five-minute price  |  
Fable 5.2 (released 9 Nov 2026) is 20% cheaper than 5.1 at API prices. Its plan weight isn't measured yet, so this column is for 5.1.
On a plan, Claude Code keeps the main conversation's cache for an hour, but subagents get five minutes unless you [set their TTL](https://atlas-ade.dev/docs/prompt-cache-ttl/). On an API key it uses five minutes unless you change it, and five-minute writes cost less, so we show both prices.
Two things stand out. Output is the dearest token: 1% of a week buys only 460k of them. And the plan is most generous on cache: 1% spent on cache reads would cost about $24 at API prices, against $9 spent on output. A full Ultra week is worth roughly $820 to $2,600 of Opus 5.5 at API list prices, depending on what you spend it on.
## What a turn costs[#](https://atlas-ade.dev/docs/plan-usage-burn-data/#what-a-turn-costs)  
| One Opus turn, 2,000 tokens out  | Share of a week  | Turns like it in a week  |  
| --- | --- | --- |  
| 200k context, warm cache  | 0.006%  | about 17,000  |  
| 200k context, cold cache (rewritten)  | 0.067%  | about 1,500  |  
| 800k context, warm cache  | 0.011%  | about 9,000  |  
| 800k context, cold cache (rewritten)  | 0.255%  | about 390  |  
A warm turn reads the conversation from cache. A cold turn has to write it all again, after a long pause, a compaction or a model switch. At 800k context that one turn costs about 23× a warm one. [What a cold cache costs](https://atlas-ade.dev/docs/claude-code-cache-cost/) explains why, and [setting the cache TTL](https://atlas-ade.dev/docs/prompt-cache-ttl/) how to have fewer of them.
## Try it[#](https://atlas-ade.dev/docs/plan-usage-burn-data/#try-it)
ModelOpus Sonnet Haiku Fable Context, thousands of tokens Cachewarm (read from cache) cold (rewritten) Output tokens per turn Turns Share of a week
    0.30 to 0.61% Share of a five-hour window
    no limit on Ultra Turns like this in a full week
    16,524
Ultra. Where two figures show, the model can't yet tell which of two readings of cache writes is right.
## Where these numbers come from[#](https://atlas-ade.dev/docs/plan-usage-burn-data/#where-these-numbers-come-from)
We cross-analysed our own OpenTelemetry records of every request against the usage Claude Code reported, and fitted a model that turns token counts into meter points. It is checked against the live meter, and weekly totals land within about 2 points. It isn't exact: it comes from one account's long agentic coding, the Sonnet weight is an estimate, and whether small cache writes count is still open. The per-token rates the fit starts from are the ones [u/flobernd](https://www.reddit.com/r/ClaudeCode/comments/1wjsb04/i_measured_what_prompt_caching_actually_costs/) measured; our fit to the live meter adjusts them. API prices are list prices, checked 03/11/2026. We also checked the token side against a real API bill: three Claude Code runs on a dedicated key, priced from their own logs, matched the bill line by line.
Codex numbers will follow once we have a clean measured week.
[PREVIOUSWhy do subagents use so much of my Claude plan?](https://atlas-ade.dev/docs/hidden-costs-of-subagents/)[NEXTWhat you can configure](https://atlas-ade.dev/docs/configure/)
