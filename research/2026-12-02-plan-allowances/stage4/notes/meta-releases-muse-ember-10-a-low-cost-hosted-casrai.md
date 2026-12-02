---
title: Meta Releases Muse Ember 1.0, a Low-Cost Hosted… — CASRAI
id: meta-releases-muse-ember-10-a-low-cost-hosted-casrai
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:13:30.281450Z'
updated: '2026-12-02T16:36:00.641842Z'
source: https://casrai.org/news/meta-muse-ember-model-release-2026
source_domain: casrai.org
fetched_at: '2026-12-02T15:13:30.138231Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Editorial · CASRAI · AI and ML research outputs
utility_score: 8.0
---

[Skip to main content](https://casrai.org/news/meta-muse-ember-model-release-2026#main-content)
Editorial · CASRAI · AI and ML research outputs
# Meta Releases Muse Ember 1.0, a Low-Cost Hosted Model: What Researchers Should Know
Meta has released Muse Ember 1.0, its smallest model, via its Model API at $0.10/$0.50 per million tokens. Weights are not stated as released; benchmarks are Meta’s own.
By
Edited by[Gabriel Nieves Castro](https://casrai.org/about/gabriel-nieves-castro)
Published 12 Nov 2026· Last updated 27 Nov 2026· 3 minute read
Photo: LPS.1 / Wikimedia Commons, CC0 (cropped). [Source](https://commons.wikimedia.org/wiki/File:Meta_Platforms_Headquarters_Menlo_Park_California.jpg) · [Licence](http://creativecommons.org/publicdomain/zero/1.0/deed.en)
Meta has released Muse Ember 1.0, which it describes as its smallest and most efficient model. Press and model trackers date the launch to 9 November 2026. Meta’s own developer post, “Start building with Muse Ember, our smallest, most efficient model”, is undated on the page, so that date rests on reporting rather than on Meta’s page. For research offices, the practical points are that access is through a paid, hosted service, and that Meta’s page does not say the weights are released.
## What Meta says it released
According to [Meta’s developer post](https://dev.meta.ai/resources/blog/build-with-muse-ember/), Muse Ember is built for high-volume execution: coding subtasks, tool calls, and document summarisation and extraction. It accepts text, image, audio and video inputs. It is available in all Muse Code subscription plans and through the Meta Model API, which exposes an OpenAI-compatible endpoint under the model ID `muse-ember-1.0`.
## Cost
Meta lists API pricing per million tokens as follows.  
| Input size  | Input  | Output  |  
| --- | --- | --- |  
| Up to 200k input tokens  | $0.10  | $0.50  |  
| Above 200k input tokens  | $0.30  | $1.50  |  
Meta describes the pricing as “optimized for low price-per-task”. Prices can change, so check Meta’s current rate card before budgeting a project.
## Openness and licence
Meta’s developer post does not state whether model weights are released or under what licence. One trade report says the weights remain private, but that is a secondary account. Until Meta publishes licence terms, treat Muse Ember as a hosted, closed-access model. That differs from the open-weight approach associated with Meta’s earlier Llama releases. A hosted model also means the terms of the Meta Model API and Muse Code plans, not an open licence, govern academic use.
## Benchmark claims (reported by Meta)
The following figures are Meta’s own, drawn from its developer post, and we have not independently reproduced them.
  * Artificial Analysis Intelligence Index score of 36.
  * AutomationBench-AA: 37.8, against 13.9 for Claude Haiku 5.5 and 20.2 for GPT-6 Luna (both at max reasoning).
  * Terminal-Bench 4.0: 40.9, against 39.2 for Claude Haiku 5.5 and 16.4 for GPT-6 Luna.
  * Coding Agent Index-AA: 46, against 37 and 31.
  * FrontierCode 2.0-AA: 27.2, below Claude Haiku 5.5 at 34.9; GPT-6 Luna scored 25.2.


Meta calls the model “competitive in its class”, and the results above show it does not lead every benchmark.
## What it means for researchers and research offices
  * **Cost:** low per-token prices make bulk tasks such as extraction from large document sets cheaper to run, though costs depend on volume and any long-context surcharge.
  * **Reproducibility:** a hosted model without released weights can change or be retired, so record the exact model ID (`muse-ember-1.0`), access date and settings in methods sections. See our guidance on [reproducibility](https://casrai.org/dictionary/domain/reproducibility).
  * **Data governance:** sending research or participant data to a hosted API needs review under institutional data-handling and ethics rules before use.
  * **Disclosure:** use of generative AI in research work should be disclosed according to journal and funder policies.


## Sources
  * [Meta, “Start building with Muse Ember, our smallest, most efficient model”](https://dev.meta.ai/resources/blog/build-with-muse-ember/)
  * [The New Stack, Meta Muse Ember launch](https://thenewstack.io/meta-muse-ember-launch/)
  * [Interesting Engineering, Meta Muse Ember](https://interestingengineering.com/ai-robotics/meta-muse-ember-smallest-model-ai-agents)


Ask CASRAI · full access
## Ask about this story
Full access is $15 a month: large monthly usage, up to 10 source passages behind each answer, and MCP and API access for Claude Code, Codex and other CLIs. Cancel any time.
An AI assistant for research: funder rules, compliance, methods and publishing. It links the sources behind its answers and labels answers that come from a web search.
Answers draw on CASRAI's guides and dictionary plus the federal and funder documents we index: Federal Register, Grants.gov, Regulations.gov and UKRI.
Works on this site and inside [Claude, Cursor and the AI tools you already use](https://casrai.org/implement/mcp).
[Subscribe — $15/month](https://casrai.org/regulatory-radar/checkout?utm_source=casrai-house-ad&utm_medium=display&utm_campaign=regulatory-radar&utm_term=ask-panel&from=%2Fnews%2Fmeta-muse-ember-model-release-2026)[See what it covers →](https://casrai.org/regulatory-radar)[Already subscribed? Sign in](https://casrai.org/sign-in?next=/regulatory-radar)
Everything CASRAI publishes — this page, the dictionary, the guides and the news — stays open to read, with no account and no card.
Related editorial in this domain
## More on AI and ML research outputs
[2 Dec 2026 Google Infrastructure Chief Defends Selling TPU AI Chips to Rivals, Citing Frontier Research Focus At Reuters NEXT on December 1, 2026, Google AI infrastructure chief Amin Vahdat said external TPU chip sales have not slowed its frontier AI research. ](https://casrai.org/news/google-defends-selling-ai-chips-tpu-rivals-research-leadership-2026)[2 Dec 2026 Washington State Employment Security Report Finds 25% of Jobs Face AI Exposure Led by Seattle A Washington Employment Security Department brief finds 25% of state jobs (874,600 roles) face AI task exposure, led by 30% in Seattle-King County. ](https://casrai.org/news/washington-state-esd-report-ai-25-percent-jobs-exposed-2026)[2 Dec 2026 Tencent, Alibaba and ByteDance Shift 2027 AI Chip Budgets to Domestic Silicon Under US Export Curbs Tencent, Alibaba, and ByteDance are shifting part of their 2027 Nvidia AI chip budgets to domestic Chinese suppliers after U.S. remote-access curbs. ](https://casrai.org/news/china-tech-giants-domestic-ai-chips-us-nvidia-export-curbs-2026)
Referenced across the research world
[View CASRAI adoption →](https://casrai.org/credit/adoption)
