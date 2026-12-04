---
title: 'Muse Code Pricing: $5 vs $15 vs $50 vs $200 Plans'
id: muse-code-pricing-5-vs-15-vs-50-vs-200-plans
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:13:38.963060Z'
updated: '2026-12-02T16:36:00.656683Z'
source: https://www.toolcolumn.com/learn/muse-code-pricing-and-plans
source_domain: www.toolcolumn.com
fetched_at: '2026-12-02T15:13:38.710777Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Compare Muse Code's $5, $15, $50 and $200 CLI subscriptions, 5-hour and weekly
  quotas, Muse Wonder Full access on Pow...
utility_score: 9.0
---

Plans & pricing
# Muse Code Pricing and Plans: Everyday ($5) vs High ($15) vs Power ($50) vs Maximum ($200)
Compare Muse Code's $5, $15, $50 and $200 CLI subscriptions, 5-hour and weekly quotas, Muse Wonder Full access on Power and Maximum, default Contributor mode, and when Meta Model API pay-as-you-go wins.
UpdatedNovember 22, 2026
## The short answer
**Muse Code** —Meta's terminal and CI coding agent—sells four flat-rate monthly subscriptions separately from the consumer Meta Muse app: **Everyday Usage (**`**$5/month**`**)** , **High Usage (**`**$15/month**`**,**`**5×**`**Everyday)** , **Power Usage (**`**$50/month**`**,**`**20×**`**Everyday)** and **Maximum Usage (**`**$200/month**`**,**`**80×**`**Everyday)**. Every plan enforces both a **5-hour rolling allowance** and a **weekly allowance** (`muse usage`) shared across coding, image generation and 3D assets. **Power Usage (**`**$50/month**`**)** is the structural inflection point: it lowers the cost per relative usage unit to `$2.50` (**ToolColumn arithmetic**) and unlocks **Muse Wonder Full**. Subscriptions default to **Contributor mode** (training opt-in for extra quota) and work only via browser sign-in in the CLI; CI pipelines and extra API keys bill pay-as-you-go on Meta Model API (rates on the [Meta Muse profile](https://www.toolcolumn.com/tools/meta-muse)).
On this page4
## Everyday ($5) vs High ($15) vs Power ($50) vs Maximum ($200)
Dividing each monthly price by Meta's published multiplier shows where per-unit pricing flattens (**ToolColumn arithmetic** from `dev.meta.ai/products/muse-code` and `dev.meta.ai/docs/muse-code/subscriptions`, checked November 22, 2026):  
|  Plan   |  Monthly price   |  Usage multiplier   |  Cost per 1× unit (ToolColumn arithmetic)   |  Models & key unlocks   |  3D asset creation   |  
| --- | --- | --- | --- | --- | --- |  
|  Everyday Usage   |  $5.00   |  1× (10–50 prompts / 5h)   |  $5.00   |  Muse Ember, Muse Spark, Muse Wonder, Muse Image; voice mode & web search   |  Nano   |  
|  High Usage   |  $15.00   |  5× Everyday   |  $3.00   |  Everything in Everyday + more multimodal inputs   |  Nano & Pro   |  
|  Power Usage   |  $50.00   |  20× Everyday   |  $2.50   |  Adds **Muse Wonder Full** , early access & higher file uploads   |  Nano & Pro   |  
|  Maximum Usage   |  $200.00   |  80× Everyday   |  $2.50   |  Full **Muse Wonder Full** access at 4× Power capacity (no higher tier)   |  Nano & Pro   |  
Read the fourth column before oversizing: stepping from Everyday (`$5`) to High (`$15`) cuts the cost per relative unit by `40%` while unlocking **Pro** 3D assets, and stepping to Power (`$50`) cuts another about `16.7%` while adding **Muse Wonder Full** (compared against Spark in [Muse Wonder vs Muse Spark](https://www.toolcolumn.com/learn/muse-wonder-vs-muse-spark)). Moving from Power (`$50`) to Maximum (`$200`) gives `4×` the capacity for `4×` the price—zero unit discount—so buy Maximum only when you hit Power's 5-hour or weekly wall during all-day multi-agent runs. Consumer app quotas are completely separate and covered in [Meta Muse usage limits by plan](https://www.toolcolumn.com/learn/meta-muse-usage-limits-by-plan).
## Contributor mode defaults on for subscriptions—and saves per machine
Muse Code's biggest non-price catch is **Contributor mode** , which is **turned on by default** across all four subscription tiers. With Contributor mode enabled, Meta grants more included usage from your plan in exchange for permission to train future Meta models on your prompts, code, files and responses.
Turning it off reduces your effective allowance, and the setting is stored **locally on each computer** rather than synced across your account: on a new machine, your first interactive session turns Contributor mode back on with a notice. Toggle it in `/settings` under `Model -> Contributor mode`, or override any individual command without changing your saved config using `muse exec --contributor-mode off` or `MUSE_CONTRIBUTOR_MODE=0` (the CLI flag wins if both are set). Contributor mode is automatically hidden and kept off on pay-as-you-go API accounts, **Zero Data Retention (ZDR)** accounts and organization-managed configurations.
## Flat-rate CLI subscription vs pay-as-you-go Meta Model API
A Muse Code subscription attaches strictly to the browser-authenticated CLI session; any extra API keys you generate, any headless CI pipeline using `META_API_KEY`, and any **Meta Managed Account (MMA)** business login must pay per token through **Meta Model API** (which also excludes 3D asset creation):  
|  Model on Meta Model API   |  Context   |  Input (per 1M tokens)   |  Cached input   |  Output (per 1M tokens)   |  Data training rule   |  
| --- | --- | --- | --- | --- | --- |  
|  `muse-spark-1.3-contributor`  |  1M   |  $0.10   |  $0.002   |  $0.20   |  Used to improve Meta products   |  
|  `muse-spark-1.3` (Standard)   |  1M   |  $1.25   |  $0.15   |  $4.25   |  Not used to improve products   |  
|  `muse-ember-1.0` (`<200k` context)   |  1M   |  $0.10   |  $0.004   |  $0.50   |  Standard API route   |  
|  `muse-ember-1.0` (`>200k` context)   |  1M   |  $0.30   |  $0.012   |  $1.50   |  Standard API route   |  
Look at the spread between contributor and non-contributor `muse-spark-1.3`: opting out of training on the API costs `**12.5×**`**more on input (**`**$1.25**`**vs**`**$0.10**`**) and**`**21.25×**`**more on output (**`**$4.25**`**vs**`**$0.20**`**)** (**ToolColumn arithmetic**). Teams running automated CI agents or proprietary repos that require non-training billing should benchmark pay-as-you-go token spend against terminal subscriptions on [Codex CLI cost](https://www.toolcolumn.com/learn/codex-cli-cost) and [Claude Code subscription vs API pricing](https://www.toolcolumn.com/learn/claude-code-subscription-vs-api-pricing).
## Upgrades, platform gaps on Windows and choosing the right tier
Plan upgrades in Meta Accounts Center (`/upgrade`) take effect immediately on a prorated charge, downgrades apply at the next billing cycle, and cancellations must be completed at least `24` hours before renewal. Note two platform differences before subscribing on Windows: Muse Code runs natively on macOS, Linux and Windows, but **voice input and session messaging are unavailable on Windows** (macOS and Linux only), and PowerShell replaces Bash inside the sandbox. Start on **High (**`**$15**`**)** if you work in a single repository without needing Muse Wonder Full, move to **Power (**`**$50**`**)** as soon as complex refactors need Wonder Full or heavier weekly headroom, and use pay-as-you-go `META_API_KEY` solely for CI pipelines and ZDR repositories.
Edited by[Rick Finch](https://www.toolcolumn.com/about#editor)
## Official sources
Editorial guidance grounded in official product sources.
  * [Muse Code product and pricing (Meta)](https://dev.meta.ai/products/muse-code)
  * [Muse Code overview (Meta Model API Docs)](https://dev.meta.ai/docs/muse-code)
  * [Muse Code subscriptions (Meta Model API Docs)](https://dev.meta.ai/docs/muse-code/subscriptions)
  * [Muse Code authentication and billing (Meta Model API Docs)](https://dev.meta.ai/docs/muse-code/auth)


FAQ
## Common questions
Which Muse Code plan unlocks Muse Wonder Full?
Power Usage ($50 a month, 20x Everyday usage) is the lowest tier that unlocks Muse Wonder Full alongside early access to new features and higher file uploads. Everyday ($5) and High ($15) include Muse Ember, Muse Spark, Muse Wonder and Muse Image.
Does a Meta Muse Power or Maximum subscription include Muse Code?
No. Muse Code is billed separately through a Meta Model API account on dev.meta.ai rather than the consumer Meta Muse app subscription ($20 Power / $100 Maximum).
Does Muse Code train on my code by default?
Yes on subscriptions. Muse Code subscriptions default to Contributor mode, which trades permission for Meta to train on prompts, code, files and responses for higher included usage. You can turn Contributor mode off per computer via /settings or per run via --contributor-mode off or MUSE_CONTRIBUTOR_MODE=0; pay-as-you-go API keys, Zero Data Retention (ZDR) accounts and org-managed configs keep Contributor mode off.
Can I use my Muse Code subscription in GitHub Actions or with META_API_KEY?
No. Flat-rate subscriptions apply only to the browser-authenticated Muse Code CLI credential. Extra API keys, CI runs using META_API_KEY and Meta Managed Accounts (MMA) bill pay-as-you-go per token on Meta Model API and do not include 3D asset creation.
How do Muse Code upgrades, downgrades and cancellations bill?
Upgrades take effect immediately with a prorated charge for the rest of the current billing cycle. Downgrades apply at the start of the next cycle, and cancellations must be submitted at least 24 hours before the next billing date in Accounts Center.
Next steps
## Take the next buying step
  * [Tool profileOpen Meta Muse profileReview Meta Muse's full product profile, consumer plans, Muse Code tiers and API rates.](https://www.toolcolumn.com/tools/meta-muse)
  * [GuideCheck Meta Muse limits by planCompare consumer Meta Muse weekly token quotas alongside Muse Code prompt windows.](https://www.toolcolumn.com/learn/meta-muse-usage-limits-by-plan)
  * [GuideCompare AI personal agents by planCompare Meta Muse and other AI personal agents across subscription bundles and limits.](https://www.toolcolumn.com/learn/ai-personal-agents-by-plan)


