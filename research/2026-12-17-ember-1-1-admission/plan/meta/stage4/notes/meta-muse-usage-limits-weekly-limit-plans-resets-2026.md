---
title: 'Meta Muse Usage Limits: Weekly Limit, Plans & Resets (2026)'
id: meta-muse-usage-limits-weekly-limit-plans-resets-2026
tags:
- muse-ember-allowance-8ed42b
created: '2026-12-17T05:16:20.389330Z'
source: https://aiusagelimits.com/meta-muse-usage-limits/
source_domain: aiusagelimits.com
fetched_at: '2026-12-17T05:16:12.927197Z'
fetch_provider: crawl4ai
status: draft
type: note
tier: unknown
content_type: unknown
deprecated: false
---

[Skip to content](https://aiusagelimits.com/meta-muse-usage-limits/#main)
Last checked against official sources: 2026-12-16
Independent site; not affiliated with any vendor.
# Meta Muse: usage limits and pricing, explained
**Short answer:** Muse (Meta's personal Ai agent at muse.ai and in the mobile app) is **free with a usage limit**. Paid plans raise a **weekly** allowance: **Power ($20/mo) gives 500M Muse tokens per week** and **Maximum ($100/mo) gives 3B Muse tokens per week**. **Muse Code** , Meta's coding agent, is a **separate subscription** ($5 to $200/mo) with **5-hour and weekly resets**. [1][3][4]
## How much usage do Muse app plans include?
These are the plans for muse.ai and the mobile app.  
| Free  | Power  | Maximum  |  
| --- | --- | --- |  
| Price  | $0  | $20/mo  | $100/mo  |  
| Weekly allowance  | Not published  | 500M Muse tokens/week  | 3B Muse tokens/week  |  
| Renewal  | —  | Monthly, on your purchase date  | Monthly, on your purchase date  |  
Sources: [1][2]
  * When you hit the free limit, you can **upgrade or wait until it refreshes**. [1]
  * Muse and its subscriptions are in **limited testing** and not available everywhere; benefits can vary by region and account. [1][2]
  * You must be 18 (or the age of majority) and sign in with a Meta account. [1]


> **Not published:** the size of the **free** allowance, the **day and time the weekly allowance resets** , and how many messages a "Muse token" works out to. [1]
## What are the Muse Code plans and limits?
Muse Code is Meta's coding agent.  
| Everyday  | High  | Power  | Maximum  |  
| --- | --- | --- | --- |  
| Price  | $5/mo  | $15/mo  | $50/mo  | $200/mo  |  
| Usage  | 10–50 prompts every 5 hours  | 5x Everyday  | 20x Everyday  | 80x Everyday  |  
| Muse Wonder Full  | No  | No  | Yes  | Yes  |  
Sources: [3][4][5]
  * Plans have **five-hour and weekly resets**. [5]
  * Hit the limit? **Upgrade or wait** for the refresh. On Maximum, you can only wait. [4]
  * Subscriptions **default to Contributor mode** : more usage in exchange for letting Meta train on your content. You can turn it off. [4]
  * **Upgrades take effect immediately** (prorated); downgrades start next billing cycle. [4]
  * The subscription only works in the **Muse Code CLI**. Other API keys are billed pay-as-you-go (e.g. Muse Wonder at $4 input / $20 output per million tokens). [4][5]
  * **Muse Ember** is a new, cheaper model on Meta's Model API (`muse-ember-1.0`): $0.10 input, $0.004 cached input and $0.50 output per million tokens for requests up to 200K input tokens, and $0.30 / $0.012 / $1.50 above 200K. Meta's Muse Code subscriptions page now lists access to Muse Ember, Muse Spark, Muse Wonder and Muse Image. [3][4]
  * **Muse Ember 1.1** (`muse-ember-1.1`) is a newer version: it was free on Model API from December 8 through 11:59pm Pacific Time on December 15, 2026, and Meta's page no longer shows the free period. It costs $0.07 input, $0.002 cached input and $0.35 output per million tokens, with no long-context premium. Meta's rate-limit table now lists it at 3,000 RPM and 4,000,000 TPM (it was 150 RPM and 3,000,000 TPM while free). See [Ai API rate limits and pricing](https://aiusagelimits.com/api-rate-limits-pricing/). [8]
  * **Contributor-mode API models are being removed.** Meta says that on **December 16, 2026 at 8am PT** , `muse-spark-1.3-contributor` and `muse-spark-1.2-contributor` will be removed from Model API and Muse Code pay-as-you-go, and requests to them will fail. Meta says to switch to `muse-spark-1.3` or `muse-spark-1.2` (Standard mode, at Standard mode prices), or try Muse Ember 1.1. **Contributor mode on a Muse Code subscription isn't affected.** [8]
  * **Muse Code's allowance is shared across the work you do in it** , including coding, image generation and 3D asset creation. 3D asset creation is included in every Muse Code plan and counts toward the allowance (the Nano variant is on every plan; Pro is on High, Power and Maximum). Run `muse usage` in the CLI to see your usage and reset times without starting a model turn. [4]
  * **Muse Wonder is also in[Cursor](https://aiusagelimits.com/cursor-pro-usage-limits/)**, at $4 input, $0.20 cached input and $20 output per million tokens, with up to 1M tokens of context in Max Mode and no long-context surcharge. Cursor's model price list now also includes **Muse Ember 1.1** , listed as Free, with free promotional pricing through December 15, 2026 at 4:00 PM PST; after that, $0.07 input, $0.002 cache read and $0.35 output per 1M tokens. [7]


> **Not published:** the size of Muse Code's weekly limit, and the exact reset times.
## Is Muse included in Meta One?
Meta's help pages describe Muse subscriptions and Meta One (Ai usage across Meta Ai, Facebook, Messenger and Instagram) as separate plans. Meta doesn't say a Meta One plan adds Muse usage. [1][6]
## Sources
  1. https://www.meta.com/help/subscriptions/1021145227643680/
  2. https://www.meta.com/help/subscriptions/1627861775532967/
  3. https://dev.meta.ai/products/muse-code
  4. https://dev.meta.ai/docs/muse-code/subscriptions
  5. https://dev.meta.ai/resources/blog/build-with-muse-wonder
  6. https://www.meta.com/help/artificial-intelligence/1831790234178989/
  7. https://cursor.com/docs/models-and-pricing
  8. https://llama.developer.meta.com/docs/pricing-rate-limits


