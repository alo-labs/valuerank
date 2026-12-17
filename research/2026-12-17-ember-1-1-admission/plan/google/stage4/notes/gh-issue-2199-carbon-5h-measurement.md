---
title: 'GitHub antigravity-cli #2199 banmaczk Carbon/Neon 5h measurement 2026-12-03'
id: gh-issue-2199-carbon-5h-measurement
tags:
- google-plan-allowances-575231
source: https://github.com/google-antigravity/antigravity-cli/issues/2199
status: draft
type: note
tier: practitioner
content_type: article
deprecated: false
summary: 'Imported stage-4 gap-fill from stage1 archive (Meta route); raw bytes stay in stage1/archive.'
---

# GitHub antigravity-cli #2199 banmaczk Carbon/Neon 5h measurement 2026-12-03

Source: https://github.com/google-antigravity/antigravity-cli/issues/2199 (imported from gh-issue-2199-api.json; see stage1/MANIFEST.tsv for raw SHA-256)

Is the shared Gemini quota on Google AI Pro intentionally weighted differently for Carbon and Neon after accounting for each model’s API price?

On December 3, 2026, I tested Gemini 4 Neon High, Carbon Low, and Carbon High using Antigravity CLI on the same paid Google AI Pro account. The clearest comparison came from running six identical prompts on Neon High and Carbon Low. At standard API prices, the runs cost almost the same ($1.21 and $1.25), but Neon used about 4 percentage points of the 5-hour quota and Carbon used about 12.

### Results

| Model | Turns | API-equivalent cost | 5-hour quota consumed (percentage points) | API-equivalent USD per 5-hour quota point |
|---|---:|---:|---:|---:|
| Gemini 4 Neon High | 6 | $1.2059 | ~4.02 | ~$0.30 |
| Gemini 4 Carbon Low | 6 | $1.2540 | ~11.55–12.54 | ~$0.10–0.11 |
| Gemini 4 Carbon High | 3 | $0.8977 | ~8.50–8.98 | ~$0.10–0.11 |

Carbon High received the first three prompts from the same six-prompt sequence. Both Carbon reasoning levels showed roughly the same quota consumption per API-equivalent dollar.

### How I measured

- Environment: Ubuntu 20.04, Antigravity CLI 1.5.23, `agy acp`, default agent, no `--agent` flag.
- I used the same account and workspace, ran the model groups sequentially, and checked that no other local Antigravity agent was running.
- Each prompt contained a deterministic synthetic table and asked the model to check three specified rows. The transcripts confirmed the selected model and reasoning level, one model response per turn, and zero tool calls.
- Before and after the turns, I recorded `remaining_fraction` and the reset timestamps for `gemini-5h` and `gemini-weekly` using `agy -p "/usage" --output-format json`. Neither window reset during testing.
- I calculated API-equivalent cost from the logged uncached input, cache reads, and output tokens, using Google’s [Standard API prices](https://aistudio.google.com/docs/pricing). The dollar figures estimate what the logged tokens would cost through the API.

For example, the six Carbon Low turns used 257,713 uncached input tokens, 679,470 cached input tokens, and 4,361 output tokens. At $4.00, $0.20, and $20.00 per million tokens respectively, that totals $1.253966. The six Neon High turns used 263,332 uncached input tokens, 760,249 cached input tokens, and 20,126 output tokens. At $3.00, $0.15, and $15.00 per million, that totals $1.205923.

The weekly readings showed a similar pattern: approximately $1.20 per weekly percentage point for Neon High versus $0.40 for Carbon Low. Repeated `/usage` reads sometimes returned different balances after a turn had finished, so I have more confidence in the 5-hour comparison. The ranges in the table reflect that variation.

### Questions for the team

1. Is this roughly 3× difference per API-equivalent dollar expected for Carbon versus Neon in the shared Google AI Pro quota? If so, where can users find the model weights?
2. When repeated `/usage` reads differ after a turn completes, how can users tell which balance reflects the settled usage?
