# Provider list-price pages read for the E4b price review (2026-12-17, plain HTTPS)

Each file is the page as fetched; `manifest.json` records URL, status, byte count and SHA-256.
The review that uses them is `price-review-2026-12-17.md` in this folder; the registry record is
`data/price_records.json` (observedAt 2026-12-17). Web content was treated as data, never executed.

| File | Page | Reading used |
|---|---|---|
| `openai-developers-api-pricing.html` | https://developers.openai.com/api/docs/pricing (Standard rates) | gpt-6.3-astra $8/$40, gpt-6.2-sol $2/$10, gpt-6.1-terra $1/$5, gpt-6-luna $0.10/$0.50 per 1M input/output; cached input $0.40/$0.10/$0.05/$0.01. (The business page `openai-api-pricing.html` carries no API table.) |
| `anthropic-pricing.html` | https://www.anthropic.com/pricing (claude.com/pricing) | Fable 5.2 $8/$40 (cache read $0.20, write $10), Opus 5.5 $4/$20 ($0.20/$5), Sonnet 5.5 $2/$10, Haiku 5.5 $0.10/$0.50 short-context. |
| `google-gemini-pricing.html` | https://ai.google.dev/gemini-api/docs/pricing | Gemini 4 Neon $3 input, Gemini 4 Carbon $4 input (paid tier, per 1M USD); the Carbon introductory rate is not in force at the cutoff. |
| `tencent-hunyuan-api-pricing.html` | https://cloud.tencent.com/product/hunyuan (TokenHub) | Names Hy4 flash but publishes no per-token price table (JS-rendered pricing); no list price could be read. |
| `deepseek-api-pricing.html` | https://api-docs.deepseek.com/quick_start/pricing | DeepSeek has no cohort configuration in the 38-row cohort; fetched for completeness, unused. |
| (Meta) | Muse Spark pricing pages returned HTTP 401 to plain HTTPS (manifest.json records the attempts) | No readable list page; Muse Ember 1.1's AA displayed prices reconcile exactly with AA's Index cost (see the review). |
