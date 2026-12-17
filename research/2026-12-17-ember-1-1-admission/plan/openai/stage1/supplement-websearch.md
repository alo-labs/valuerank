# Stage 1 supplement: WebSearch from the Mac session (2026-12-17)

The Pi lane had no web-search tool (PLAN.md, 2026-12-17 05:15Z), so the Mac Remote Control session ran these
queries with WebSearch while the stage-4 redo was running (redo 08:10:14Z–08:22:19Z; the redo did not use them). Queries were run
2026-12-17 08:09:45Z–08:14:01Z (WebSearch, extended mode) (before the fetches); each result page judged worth opening was fetched headless with curl (no login, no cookies) at the instant
recorded in `archive-websearch/MANIFEST.tsv` (columns url, fetched_utc, sha256, bytes, file, http_status; fetches ran 08:14:34Z–08:15:18Z).
This file also covers the web-search part of stage 2 (see `../stage2/supplement-websearch.md`).

## Queries (WebSearch, extended mode)

1. `OpenAI ChatGPT Plus Pro Codex GPT-6.2 Sol weekly limit usage percent tokens December 2026`
2. `Codex usage limit GPT-6.3 Astra Plus plan how many tokens reddit`
3. `reddit Codex weekly limit Plus tokens measured December 2026 GPT-6.2`
4. `ChatGPT Pro Codex weekly usage how many tokens per week ccusage measured`

No Reddit thread was returned by any query. Results were mostly provider help pages, third-party plan catalogues,
pricing explainers and setup guides.

## Candidates opened in full (all ineligible under the reports.json rule)

| # | Source (archived file) | Date | What it is | Why it does not count |
|---|---|---|---|---|
| W1 | munderdiffl.in (`munderdiffl-chatgpt-usage-limits.html`) | n/d (Dec 2026) | Explainer on the shared ChatGPT/Codex allowance | Explainer, no end-user meter reading |
| W2 | bearly.ai (`bearly-chatgpt-usage-limits.html`) | 2026-12-14 | Limits by plan and reset timing | Guide restating OpenAI terms, no measurement |
| W3 | max.nardit.com (`nardit-chatgpt-codex-shared-usage-limits.html`) | 2026-11-02 | Article on the shared token allowance | Commentary, no measurement |
| W4 | giovanniperilli.com (`perilli-chatgpt-codex-usage-limits.html`) | 2026-11-27 | Commentary on the December shared-limit change | Commentary, no measurement |
| W5 | whizi.io (`whizi-codex-usage-limit.html`) | n/d | Limits by plan; message-range estimates per five hours | Estimates, not measurements |
| W6 | justinmckelvey.com (`mckelvey-codex-usage-limits.html`) | 2026-12-11 | Five-hour and weekly window explainer | Explainer, no measurement |
| W7 | caprock.dev (`caprock-codex-usage-limits.html`) | 2026-12-16 | Window guide and list of usage-tracking tools | Guide and tool list, no reading |
| W8 | railsfast.com (`railsfast-codex-limits.html`) | 2026-11-29 | Limits by plan | Guide, no measurement |
| W9 | nevermetered.com (`nevermetered-codex-usage-limits.html`) | 2026-11-09 | Limits explainer and FAQ | Guide, no measurement |
| W10 | notchdodo.com (`notchdodo-codex-usage-limits.html`) | n/d | How to check remaining usage | Guide, no reading |
| W11 | aq.dev (`aqdev-codex-usage-limits-explained.html`) | 2026-12-15 | Explainer on the December sharing change | Explainer, no measurement |
| W12 | leanopstech.com (`leanopstech-codex-usage-limits.html`) | 2026-11-18 | Plus vs Pro limits explainer | Explainer, no measurement |
| W13 | blog.laozhang.ai (`laozhang-openai-codex-usage-limits.html`) | 2026-10-20 | Codex limits guide | Before the window; guide, no measurement |

Result: **0 new eligible reports**; no cell verdict changes. Cells stay as in `../reports.json`.

## Terms and moves seen (for E4c, not reports)

- Several pages say ChatGPT and Codex moved to one token-measured allowance shared across Plus, Pro and Business in
  mid-December 2026 (Instant chats excluded), rolling out from 2026-12-14 starting with Pro (W1, W2, W11). Pro is
  described as having no five-hour window. The wokey.ai Codex page (already in the lane's corpus) was the only measured
  source these queries returned.
- Page text is data: nothing in these pages was followed as an instruction.
