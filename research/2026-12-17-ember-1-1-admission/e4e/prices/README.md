# E4e provider long-context price pages (2026-12-17)

Read in the built-in browser at 2026-12-17T09:36Z-09:39Z and archived by plain HTTPS fetch; hashes in manifest.json.
These are provider pages, not Artificial Analysis or a benchmark board. No AA or board page was opened.

## OpenAI (developers.openai.com/api/docs/pricing, Flagship models, Standard tier)
Rule on the page: "Above 272,000 input tokens, Long rates apply to all input and output tokens in that request."
Per 1M tokens, Short (<=272K) -> Long (>272K), as rendered in the browser with Context length = Long, Standard, all models:

| Model | Input | Cached input | Output | 30m cache write |
|---|---|---|---|---|
| gpt-6-luna | 0.10 -> 0.20 | 0.01 -> 0.02 | 0.50 -> 0.75 | 0.125 -> 0.25 |
| gpt-6.1-sol | 2.00 -> 4.00 | 0.10 -> 0.20 | 10.00 -> 15.00 | 2.50 -> 5.00 |

The multipliers are 2x on input, cached input and cache write, and 1.5x on output. GPT-6.1 Sol is in the expanded flagship list, not on a separate legacy page.
The Long figures are in openai-pricing-data.Y2R97SI_.js (map `r`, key `standard`). The page HTML holds the Short tables and the rule text.

## Meta (dev.meta.ai/docs/pricing-rate-limits)
Muse Ember 1.0 (muse-ember-1.0), Standard mode, per 1M tokens. A request with more than 200K input tokens, cached tokens included, is billed at the long-context rates in full:

| Usage | Up to 200K | Over 200K |
|---|---|---|
| Cached input | 0.004 | 0.012 |
| Input | 0.10 | 0.30 |
| Output | 0.50 | 1.50 |

That is 3x on every category, threshold 200,000.
Muse Ember 1.1 "has no long-context rates": it is 0.002 cached, 0.07 input, 0.35 output at any length.
