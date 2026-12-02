---
title: “muse ember” in posts
id: muse-ember-in-posts
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:21:53.848925Z'
updated: '2026-12-02T16:36:00.821230Z'
source: https://simonwillison.net/search/?q=muse+ember
source_domain: simonwillison.net
fetched_at: '2026-12-02T15:21:53.717489Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'Sponsored by: Greptile — Review code faster with Greptile’s new PR inbox.
  It puts everything you need to understand a...'
utility_score: 10.0
---

# [Simon Willison’s Weblog](https://simonwillison.net/)
[Newsletter](https://simonwillison.net/newsletters/)
**Sponsored by:** Greptile — Review code faster with Greptile’s new PR inbox. It puts everything you need to understand a change and merge it on one screen. [Try it for free](https://10xn.link/sw-greptile)
## “muse ember” in posts
Sorted by **relevance** · [date](https://simonwillison.net/search/?q=muse+ember&sort=date)
**1 result**
**[Introducing Our Smallest, Most Efficient Model: Muse Ember](https://research.meta.ai/blog/muse-ember)**. Meta AI just launched their entry in the Claude Haiku/GPT Luna category: Muse Ember, which they describe as:
> [...] our smallest and most efficient model designed for complex reasoning execution and the work agents repeat all day: tool calls, coding subtasks, routing, extraction, and long document parsing.
For shorter prompts it's priced the same as GPT-6 Luna and Claude Haiku 5.5 - both are $0.10/million input tokens and $0.50/million output. Today's other big model release, Claude Fable 5.2, is _80x that price_ at $8/$40.
The pricing is a little less straightforward as prompts get longer, though. Luna, Ember, and Haiku all support up to a million input tokens, but they also all have a threshold after which the price goes up. Taking _that_ threshold into account Ember is priced between the two others:  
| Model  | Prompt size  | Input ($/M)  | Cached input  | Output  |  
| --- | --- | --- | --- | --- |  
| GPT-6 Luna  | ≤272k  | $0.10  | $0.01  | $0.50  |  
| >272k  | $0.20  | $0.02  | $0.75  |  
| Muse Ember 1.0  | ≤200k  | $0.10  | $0.004  | $0.50  |  
| >200k  | $0.30  | $0.012  | $1.50  |  
| Claude Haiku 5.5  | ≤100k  | $0.10  | $0.01  | $0.50  |  
| >100k  | $0.50  | $0.05  | $2.50  |  
But comparing price-per-token doesn't really make sense these days, when reasoning tokens mean that different models might use dramatically different numbers of tokens to solve the same problem.
For that, one measure that's useful is the Artificial Analysis. 
And even more useful than that is their Intelligence Index vs. Cost per Task chart, which shows the following for those three models:
The Muse Ember models sit right on that Pareto line - the line at which you can only improve one dimension by giving up another. Meta call this out in their announcement:
> It also sits on the efficiency frontier of the full Artificial Analysis leaderboard: no model scores higher for less per task.
(That grey dot on the Pareto line in the middle of the green area is GPT-6.1 Terra (low) - clearly I should be paying more attention to the Terra family!)
Muse Ember has six reasoning levels - minimal, low, medium, high, xhigh, and max - so I [rendered six pelicans riding bicycles](https://tools.simonwillison.net/markdown-svg-renderer?url=https%3A%2F%2Fgist.github.com%2Fsimonw%2Fc7666e8a54d84f724ac8121f9fa6cc4d). The "high" reasoning level failed to return a full SVG, and the other SVGs were surprising in that the reasoning level didn't cleanly map to the visual quality of the response.
Here's the "max" one, but the others are worth a look too:
The Ember pelicans are comparable in quality to those [I got from Muse Wonder](https://tools.simonwillison.net/markdown-svg-renderer?url=https://gist.github.com/simonw/185cff7ff0b11379725abf7f78d5d2b2), which is [40x the price](https://www.llm-prices.com/#sel=muse-ember-1.0%2Cmuse-ember-1.0-200k%2Cmuse-wonder-1.0) of Muse Ember.
[#](https://simonwillison.net/2026/Nov/10/muse-ember/) [10th November 2026](https://simonwillison.net/2026/Nov/10/), [7:28 am](https://simonwillison.net/2026/Nov/10/muse-ember/) / [ai](https://simonwillison.net/tags/ai/), [generative-ai](https://simonwillison.net/tags/generative-ai/), [llms](https://simonwillison.net/tags/llms/), [meta](https://simonwillison.net/tags/meta/), [llm-pricing](https://simonwillison.net/tags/llm-pricing/), [llm-release](https://simonwillison.net/tags/llm-release/), [artificial-analysis](https://simonwillison.net/tags/artificial-analysis/), [muse](https://simonwillison.net/tags/muse/)
### Types


### Years


### Tags
  * [artificial-analysis](https://simonwillison.net/search/?q=muse+ember&tag=artificial-analysis) 1


  * ©


