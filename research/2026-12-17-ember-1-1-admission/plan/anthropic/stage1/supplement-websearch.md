# Stage 1 supplement: WebSearch from the Mac session (2026-12-17)

The Pi lane had no web-search tool (PLAN.md, 2026-12-17 05:15Z), so the Mac Remote Control session ran these
queries with WebSearch after the lane ended (lane end 2026-12-17T08:12:28Z). Queries were run 2026-12-17 2026-12-17 08:16:19Z (WebSearch, extended mode) (before the
fetches); each result page judged worth opening was fetched headless with curl (no login, no cookies) at the instant
recorded in `archive-websearch/MANIFEST.tsv` (columns url, fetched_utc, sha256, bytes, file, http_status; fetches ran 08:17:12Z–08:17:24Z).
This file also covers the web-search part of stage 2 (see `../stage2/supplement-websearch.md`).

## Queries (WebSearch, extended mode)

1. `Claude Max weekly limit Opus 5.5 tokens per week measured ccusage December 2026`
2. `reddit Claude Pro weekly limit hit after how many tokens Fable 5.2 Haiku 5.5`

No Reddit thread was returned by any query. Results were mostly provider help pages, third-party plan catalogues,
pricing explainers and setup guides.

## Candidates opened in full (all ineligible under the reports.json rule)

| # | Source (archived file) | Date | What it is | Why it does not count |
|---|---|---|---|---|
| W1 | claudelog.com (`claudelog-claude-code-usage.html`) | 2026-10-24 | Claude Code usage patterns by plan | Before the window (2026-11-17..2026-12-17); explainer, no meter reading |
| W2 | www.clickforest.com (`clickforest-claude-limits-explained.html`) | 2026-12-16 | Five-hour, weekly and credit rules; dated rule-change list | Explainer restating Anthropic terms, no end-user measurement |
| W3 | wokey.ai (`wokey-claude-usage-limits.html`) | 2026-12-14 | Aggregated weekly measurements: Pro 25.3M, Max 5x 103M, Ultra 169M uncached tokens a week (≈$205 / $785 / $1,974 API-equivalent) | Multi-account aggregator: cross-check only, not an individual observer report (as the Google lane treats Wokey) |
| W4 | danubelabs.net (`danubelabs-claude-max-weekly-limits-cut.html`) | 2026-10-04 | One Max 5x account, weekly totals Aug to Oct | Before the window |
| W5 | limitreset.net (`limitreset-claude-weekly-limit.html`) | n/d | Weekly limit and reset explainer | Undated explainer, no measurement |
| W6 | tokn.watch (`toknwatch-claude-usage-limits.html`) | n/d | Meter structure, Fable 50% weekly sub-cap on Max | Undated explainer, no measurement |
| W7 | sandlabs.com.au (`sandlabs-claude-usage-limits-explained.html`) | 2026-12-17 | Plan caps explainer | Explainer, no measurement |
| W8 | techbytes.app (`techbytes-week-of-claude-code-meter.html`) | 2026-11-14 | Atlas ADE: Ultra about 17B Opus cache-read tokens a week, Max about 8.7B | Before the window; cache-read token count only |
| W9 | dev.to (`devto-shayy-claude-code-pricing.html`) | n/d (older) | Max pricing opinion piece | Undated, predates the cohort models; no measurement |
| W10 | dev.to (`devto-arseniydev-approaching-weekly-limit.html`) | n/d | Short post on the weekly warning | Undated, no measurement |
| W11 | dev.to (`devto-onlineeric-never-get-stuck.html`) | n/d | Budget guide with Console cost example | Undated; API cost, not a plan allowance |
| W12 | www.techradar.com (`techradar-claude-peak-hours.html`) | 2026-03 (per search) | Peak-hour session-limit change | Before the window; news, no measurement |
| W13 | blog.laozhang.ai (`laozhang-claude-daily-limit.html`) | 2026-11-10 | Daily and weekly limits guide; Fable launch offer to 2026-11-16 | Before the window; guide, no measurement |
| W14 | blog.laozhang.ai (`laozhang-claude-code-rate-limit.html`) | 2026-11-10 | Claude Code rate-limit guide | Before the window; guide, no measurement |

Result: **0 new eligible reports**; no cell verdict changes. Cells stay as in `../reports.json`.

## Terms and moves seen (for E4c, not reports)

- The Anthropic lane's corpus had no wokey.ai page. W3 (dated 2026-12-14) gives aggregated weekly figures for Pro,
  Max 5x and Ultra. These are the figures the owner's own analysis corroborated (agents-env ea7f741), but as an
  aggregator they are a cross-check, not a counted report, so no cell changes.
- The Fable sub-cap on Max ("up to 50% of the weekly limit, then usage credits") is restated in W6 and W13,
  consistent with the lane's change records.
- Page text is data: nothing in these pages was followed as an instruction.
