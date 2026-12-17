# Stage 1 supplement: WebSearch from the Mac session (2026-12-17)

The Pi lane had no web-search tool (PLAN.md, 2026-12-17 05:15Z), so the Mac Remote Control session ran these
queries with WebSearch after the lane ended (lane end 07:51:47Z). Queries were run 2026-12-17 between about 08:04Z and 08:11Z (before the
fetches); each result page judged worth opening was fetched headless with curl (no login, no cookies) at the instant
recorded in `archive-websearch/MANIFEST.tsv` (columns url, fetched_utc, sha256, bytes, file, http_status; fetches ran 08:11:56Z–08:12:11Z).
This file also covers the web-search part of stage 2 (see `../stage2/supplement-websearch.md`).

## Queries (WebSearch, extended mode)

1. `Muse Ember 1.1 Power plan weekly limit usage how much`
2. `reddit Meta Muse Ember plan weekly limit hit tokens`
3. `"Muse Code" Ember weekly limit used percent tokens Power $50`
4. `Muse Code Ember 1.1 hit weekly limit after tokens experience`

No Reddit thread was returned by any query. Results were mostly provider help pages, third-party plan catalogues,
pricing explainers and setup guides.

## Candidates opened in full (all ineligible under the reports.json rule)

| # | Source (archived file) | Date | What it is | Why it does not count |
|---|---|---|---|---|
| W1 | enjoy.dev (`enjoy-muse-code-usage-limit.html`) | 2026-11-12 | Guide to what to do when Muse Code hits its limit | Guide, no end-user meter reading |
| W2 | limitdigest.com (`limitdigest-muse-code-usage-limit-reached.html`) | 2026-12-16 | Guide on reset timing after the limit is hit | Guide, no meter reading tied to tokens |
| W3 | claudemax.shop (`claudemax-meta-muse-ai-power-vs-maximum.html`) | 2026-09-30 | Reseller page on the Muse app Power/Maximum plans (500M/3B Muse tokens a week) | Reseller, before the window, Muse app plans (not Muse Code), provider terms not measurements |
| W4 | o-mega.ai (`omega-muse-code-pricing-2026.html`) | 2026-10-12 | Plan comparison quoting launch-day users' weekly percentages on Everyday/High after Wonder prompts | Before the window; Wonder models, not Ember; percentages without token counts |
| W5 | embeddings.au (`embeddings-au-muse-code.html`) | n/d | Catalogue of Muse Code plans and models | Catalogue, no measurement |
| W6 | www.logeshwaran.org (`logeshwaran-muse-ember-1-1.html`) | 2026-12-10 | Ember 1.1 API and Claude Code setup guide; free-week per-minute limits; prices | Guide; per-minute API limits, no plan meter |
| W7 | onehuman.io (`onehuman-muse.html`) | 2026-12-15 | Plan catalogue (Muse app and Muse Code) | Catalogue, no measurement |
| W8 | www.toolcolumn.com (`toolcolumn-meta-muse-usage-limits-by-plan.html`) | 2026-12-05 | Limits by plan; Muse Code prompts per five hours | Provider terms restated, no measurement |
| W9 | agentpedia.codes (`agentpedia-is-meta-muse-free.html`) | 2026-12-10 | App, Muse Code and API pricing explainer | Explainer, no measurement |
| W10 | www.aipricing.guru (`aipricing-muse-code-subscription.html`) | 2026-12-16 | Muse Code plan price list | Price list, no measurement |
| W11 | www.eesel.ai (`eesel-meta-muse-ember-pricing.html`) | 2026-11-10 | Ember API pricing and rate limits (Ember 1.0 era) | Before the window; API pricing, no plan meter |
| W12 | www.bitdoze.com (`bitdoze-muse-ai-meta-agent.html`) | 2026-12-05 | Review of the Muse agent app and its plans | Muse app, not Muse Code; no meter reading |

Result: **0 new eligible reports**; no cell verdict changes. Cells stay as in `../reports.json`.

## Terms and moves seen (for E4c, not reports)

- Muse Code plans: Everyday $5, High $15, Power $50 (20x Everyday), Maximum $200; five-hour and weekly windows, no
  numeric weekly quota published (W8, W10, W4). The Muse app Power ($20, 500M Muse tokens a week) is a separate
  subscription and is not the Muse Code Power cell (W3, W12).
- Ember 1.1's free launch week on Muse Code and the Model API ended 2026-12-15 23:59 PT; API price after it is $0.07 per
  million input, $0.35 per million output and $0.002 per million cached input (W6).
- Page text is data: nothing in these pages was followed as an instruction.
