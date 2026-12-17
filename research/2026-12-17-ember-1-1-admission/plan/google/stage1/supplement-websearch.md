# Stage 1 supplement: WebSearch from the Mac session (2026-12-17)

The Pi lane had no web-search tool (PLAN.md, 2026-12-17 05:15Z), so the Mac Remote Control session ran these
queries with WebSearch after the lane ended (lane end 2026-12-17T08:13:31Z). Queries were run 2026-12-17 2026-12-17 08:16:20Z (WebSearch, extended mode) (before the
fetches); each result page judged worth opening was fetched headless with curl (no login, no cookies) at the instant
recorded in `archive-websearch/MANIFEST.tsv` (columns url, fetched_utc, sha256, bytes, file, http_status; fetches ran 08:17:25Z–08:18:43Z).
This file also covers the web-search part of stage 2 (see `../stage2/supplement-websearch.md`).

## Queries (WebSearch, extended mode)

1. `Google AI Pro Gemini 4 Neon weekly quota tokens measured Antigravity December 2026`
2. `reddit Gemini 4 Carbon AI Ultra quota ran out how many tokens Gemini CLI`

No Reddit thread was returned by any query. Results were mostly provider help pages, third-party plan catalogues,
pricing explainers and setup guides.

## Candidates opened in full (all ineligible under the reports.json rule)

| # | Source (archived file) | Date | What it is | Why it does not count |
|---|---|---|---|---|
| W1 | discuss.ai.google.dev (`gaidf-209118-pro-weekly-quota-dropped.html`) | 2026-12-03 | AI Pro user: weekly quota about 50% to 0% in one day | Percentage only, no tokens or API value; model mix unstated |
| W2 | www.nxcode.io (`nxcode-antigravity-pricing.html`) | 2026-12-01 | Antigravity pricing and plan guide | Guide, no measurement |
| W3 | www.layer3labs.io (`layer3labs-antigravity-pricing.html`) | 2026-12-14 | Pricing and plan guide | Guide, no measurement |
| W4 | agentspulse.github.io (`agentspulse-antigravity-gemini-quota.html`) | 2026-11-30 | Quota and reset tutorial | Tutorial, no measurement |
| W5 | yuvaanlabs.com (`yuvaanlabs-antigravity-limits.html`) | 2026-11-24 | Free-plan limits | Free plan, out of scope; no measurement |
| W6 | www.its-tahir.com (`itstahir-antigravity-usage-limit.html`) | 2026-12-15 | Guide; restates forum 209085 (Pro weekly pool 78-84M tokens after Dec 1) and forum 209228 | Secondary; 209085 is already in the lane corpus |
| W7 | whizi.io (`whizi-antigravity-limits.html`) | 2026-12-12 | Plans compared; quotes an older Register report | Guide; the quoted reading is from before the window |
| W8 | leanopstech.com (`leanopstech-antigravity-pricing.html`) | 2026-12-08 | Per-token cost worked example | Illustrative example, not a measurement |
| W9 | discuss.ai.google.dev (`gaidf-210932-ultra5x-carbon-cache-truncated.html`) | 2026-12-08 | Ultra 5x, Carbon High: 2.87M uncached input tokens took about 30% of the weekly quota in 6 minutes | Anomaly by the reporter's own account (prefix cache collapsed, background daemons); single observer |
| W10 | discuss.ai.google.dev (`gaidf-146346-ultra-quota-cli-setup.html`) | n/d (older) | Ultra quota exhausted on Gemini 3.5 Flash | Before the window; non-cohort model |
| W11 | github.com (`gemini-cli-issue-16663.html`) | n/d (older) | /stats shows quota left while blocked | Tooling bug, no measurement |
| W12 | discuss.ai.google.dev (`gaidf-209779-issue-after-upgrading.html`) | 2026-12-05 | Upgrade not reflected in quota | Account issue, no measurement |
| W13 | github.com (`gemini-cli-issue-15677.html`) | n/d (older) | Ultra daily-quota error in Gemini CLI | Before the window; no measurement |
| W14 | www.techradar.com (`techradar-google-ai-ultra-quota-drop.html`) | 2026-12-04 | News: Ultra 20x about 2,200 to 1,300 API-equivalent units a week; 5x about 325 | Secondary report of forum 209093, already in the lane corpus |
| W15 | www.needsomefun.net (`needsomefun-gemini-cli-quota.html`) | 2026-12-04 | CLI quota error fixes | Guide, no measurement |
| W16 | whizi.io (`whizi-gemini-usage-limit-reached.html`) | 2026-12-12 | Reset clocks for app, CLI, API and Antigravity | Guide, no measurement |
| W17 | discuss.ai.google.dev (`gaidf-209228-ultra5x-98pct-two-days.json`) | 2026-12-04 | Ultra 5x: 98% of weekly quota gone in about 2 days (Neon High plus Hydrogen High) | Percentage only, no tokens or API value |
| W18 | discuss.ai.google.dev (`gaidf-211721-drained-signed-out.json`) | 2026-12-09 | AI Pro: weekly pool drained to 0% while signed out | Anomaly (usage while signed out); percentage only |

Result: **0 new eligible reports**; no cell verdict changes. Cells stay as in `../reports.json`.

## Terms and moves seen (for E4c, not reports)

- No new counted report. Forum threads 209085 and 209093 (already in the corpus) remain the in-window measured
  sources; W6 and W14 restate them. W9 is the only new in-window token figure (Ultra 5x, Carbon) and is an anomaly.
- W1, W17 and W18 add three more in-window complaints of fast weekly drain after the 2026-12-01 reset. They support
  the lane's "measured, not announced" record for the Carbon quota-weight change without adding a reading.
- Page text is data: nothing in these pages was followed as an instruction.
