## WBS 4.1 — Kimi K3.1 Pro four-stage search: complete; no cell admitted

**Owned folder only:** `research/2026-12-27-refresh/plan/kimi/` (README.md, reports.json, search-log-entry.json, check_deliverables.py, stage1/–stage4/). Nothing in `data/` edited; no commits. (Other `M` files in `git status` are parallel lanes — untouched.)

### Part A — weekly-quota removal dated by bracket
- Current text (membership page, byte-identical 2026-12-26 freshness → stage 1 → stage 4 re-read, SHA `05cfc37e…`): *“The weekly quota limit is removed for both legacy and new plans. Only the rolling 5-hour rate window applies…”*
- **Undated on page.** Wayback **2026-12-13** snapshot (SHA `46d26c03…`) still shows legacy weekly (“Existing subscribers on legacy plans are not affected:”, “Weekly rate window Yes No”). Legacy removal ∈ **(2026-12-13, 2026-12-26]**, first observed **2026-12-26**. What's New has no quota announcement.
- No other change since 2026-12-17: tiers renamed, *“pricing unchanged”* (provider-stated; CN/global price pages are JS shells — recorded). K3.2 Flash quota increase (2026-12-21, non-cohort). Stale weekly-429 line in error reference noted as tension.
- **K3.1 Pro access:** legacy Moderato+ / new Plus+. Andante and Go have no K3.1 Pro cell.

**Proposed typed change record (reports.json only, for WBS 4.3):**
`kimi-weekly-quota-removed-2026-12-26` — type `limit`, meterFamily `Kimi membership credit pool (rolling 5-hour window + monthly shared pool)`, date `2026-12-26` (first-seen, bracket documented), direction `benign`, all legacy+new plans, source SHA `05cfc37e…`, bracket SHA `46d26c03…`.

### Part B — verdict table (window 2026-11-27..2026-12-27, new partition)
| Plan | Eligible reports | O86 test | Verdict |
|---|---|---|---|
| Legacy Moderato / Allegretto / Allegro / Vivace × K3.1 Pro | 0 each | n/a | Not admitted |
| Legacy Andante; New Go | — (no cell) | n/a | No cell |
| New Plus / Pro / Max / Ultra × K3.1 Pro | 0 each | n/a | Not admitted |

Screened out: HN resale marketing 50840650; GitHub kimi-code #6318/#6597 (no meter-tied $). **Registry re-test:** all 27 Kimi reports in `data/plan_reports.json` are 2026-10-23..25 — pre-window **and** pre-partition (O84); weekly-unit ones measure a removed meter. E.g. `kojimako-allegro-5h-1025` does not count after the change.

### Stages (all four completed; none blocked)
1. Plain web (37 archives) — Wayback bracket found here. 2. Claude Deep Research by hand (10 rows). 3. Silver Bullet deep (8 sources, 12/12 quotes, 10/10 claims, validate PASSED). 4. HyperResearch by hand, run `plan-allowance-kimi-eb57d3` — **verify PASSED, finish shipped** (54 rows).
`search-log-entry.json`: providers `["Kimi"]`, models `["Kimi K3.1 Pro"]`, 10 plans, `targetedCells:true`, **no `freshnessCheck` key**, `searchedOn 2026-12-27`.

### TDD (checker, adapted from anthropic-56 template)
- Red: `python3 -I research/2026-12-27-refresh/plan/kimi/check_deliverables.py` → exit 1, 17 structural failures (deliverables missing).
- Green (after one checker path fix for vault-note locations): same command → **all PASS, exit 0** (output in session above; 109 manifest rows hashed).

### Deviations / open questions
- No WebSearch tool in Pi → direct HTTP/API fetches (disclosed stage 1, as template lanes). No `claude -p`/browser fetcher (per brief); stage 4 by hand.
- **Unreachable (attempt instants in `not-reached.tsv` files + search-log `unreachable`):** Arctic Shift 500/301 (stages 1,2,4), LINUX DO/Zhihu 403, X/reddit shells. A priced reading there would have been missed — zero verdict is venue-bounded.
- Open for Orchestrator/4.3: confirm typed date `2026-12-26` first-seen is acceptable vs owner-dating from a CN announcement if one surfaces; stale error-reference weekly line needs a next-cycle re-check.

<!-- tool calls: {"ctx_ls": 3, "ctx_read": 7, "ctx_grep": 1, "bash": 64} -->
