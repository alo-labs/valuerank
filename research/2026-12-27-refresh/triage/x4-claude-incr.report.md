# WBS 4.1 — Anthropic Fable 5.2 / Haiku 5.5 four-stage search: complete, no cell admitted

All four O222 stages completed (none blocked). Owned folder only: `research/2026-12-27-refresh/plan/anthropic-fable-haiku/` (220 files; nothing outside it touched, no `data/` edits, no commits).

## Per-cell verdicts (10 rows)

| # | Plan | Model | In-window eligible reports | O86 pair test | Verdict |
|---|---|---|---|---|---|
| 1 | Claude Pro | Fable 5.2 | none possible (usage credits only, no included allowance) | n/a | No cell; no Plan route (O224) |
| 2 | Claude Max 5x | Fable 5.2 | none (Huryn month reading measured 2026-11-19/20, **pre-window**) | n/a | 0 eligible; route unchanged |
| 3 | Claude Max 20x (Ultra) | Fable 5.2 | Apprehensive ($712/wk fit, partly in-window); orwamahmoud (provisional tier, $1,049–$1,162 full-week equiv.) | **Discordant**: 1,049.09 > 1.20 × 712 = 854.40 | 0 admitting pairs; not admitted; route unchanged |
| 4 | Claude Pro | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 5 | Claude Max 5x | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 6 | Claude Max 20x (Ultra) | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 7 | Claude Free | Haiku 5.5 (listed, limited usage) | none priced | n/a | 0 priced reports; no Plan row |
| 8 | Team standard seat ($20) | Fable 5.2 (credits only), Haiku 5.5 | none priced | n/a | 0 priced reports; no Plan route |
| 9 | Team premium seat ($100) | Fable 5.2, Haiku 5.5 | none priced | n/a | 0 priced reports; no route change |
| 10 | Enterprise seat (usage at API rates) | both | not an allowance | n/a | No Plan basis; no Plan row |

Carried readings re-tested against the new window + the 2026-12-21 split (O83): all three are **pre-split partition**; Huryn drops out as pre-window; the Ultra pair stays discordant (its Apprehensive archive was carried byte-identical from the template lane since Arctic Shift is down — SHA-256 `96b9f21e…` verified; orwamahmoud re-fetched fresh). New candidates screened out: GitHub #114796 (tier unstated, Fable 98%/Haiku 2% mix, five-hour 100%), #119769 Fable column (mixed + reset-spanning, O112), #119320/#114399/#116550 (unpriced), Wokey (aggregator).

## Change-record proposals (`reports.json`, not written to `data/`)

- **One confirmation record** (`anthropic-fable-pro-credits-only-confirmed-2026-12-27`, availability, neutral): Fable 5.2 on Pro remains usage-credits only; Haiku 5.5 included on all listed plans; API prices unchanged (Fable 5.2 $8/$40, Haiku 5.5 tiered $0.10/$0.50 input per MTok). **No new typed record** — no Fable/Haiku-specific limit, price, metering, credit or availability change since 2026-12-17.
- **Carried, not re-proposed:** the 5.6 lane's Dec-21 records (2× limits to 2027-01-03; banked reset to 2026-12-24) — partition-relevant for these cells; the post-split partition is empty, so these cells should be re-run for post-2027-01-03 readings next refresh.

## Stages

1. Plain web search — done (32 archives; `fetch_stage1.py`/`fetch_extra.py`; Fable launch-offers page found via sitemap after a guessed URL 404'd).
2. Claude's Deep Research by hand — done (20 archives; carried-reading re-test; SemiAnalysis O130 re-read unchanged; 5 GitHub bodies screened).
3. Silver Bullet Deep Research (deep) — done (15/15 quotes substring-verified; 11/11 claims supported; `validate_report` PASSED, 2 warnings).
4. HyperResearch 16-step by hand — done (run `plan-allowance-anthropic-fable-haiku-334a6a`; `run verify` PASSED 14/14, `run finish` done; browser-fetcher skipped, no real browser; no `claude -p`).

Declared gaps: Reddit (Arctic Shift HTTP 500/301 in all four stages), X search unavailable, LINUX DO 403 — a pre-Dec-21 priced Haiku reading or second firm Fable observer there would have been missed.

## TDD / verification

- **Red:** wrote `check_deliverables.py` first (adapted from the 5.6 lane, plus the mandated staged-entry shape check). `python3 -I research/2026-12-27-refresh/plan/anthropic-fable-haiku/check_deliverables.py` → exit 1, **17 structural + 2 substantive FAILs** (all deliverables missing — behavioural, not import/syntax).
- **Green:** after building all deliverables → exit 0, all PASS (133 MANIFEST rows hash-verified; 8 `reports.json` archives hash-verified; 10 cells; four stages in order; `targetedCells: true`, **no `freshnessCheck` key**, providers/models/plans exact, `searchedOn: 2026-12-27`; stage-4 run-verify passed). Two mid-course repairs are recorded in the stage READMEs (stage-3 builder evidence-index fix; HyperResearch quote-integrity note fix → verify PASS).

## Deviations from the plan

- Stage 1 ran on direct HTTP/API fetches (no WebSearch tool / built-in browser in this Pi session) and stage 4 by hand without `claude -p` or the browser fetcher, per the brief's explicit instruction and as both template lanes did; the substitution and every unreachable venue are disclosed in `unreachable` fields and stage READMEs. (PLAN.md 4.1 prefers real search tools/headless pipeline — unavailable here.)
- The Apprehensive archive is a byte-identical carried copy (original fetch 2026-12-17) rather than a fresh fetch, because Arctic Shift is down; noted in `reports.json`.

## Open questions for the Orchestrator

1. Confirm 4.3 types the Dec-21 limit split as applying to the Fable/Haiku cells' partitions (carried assumption in `reports.json`).
2. Pre-existing note carried from the template: `claude-pro-claude-fable-5-common-opus55-assumption` names `claude-fable-5`, not 5.2 — untouched here.
3. Schedule the post-2027-01-03 re-run for the new (post-split) partition.

<!-- tool calls: {"ctx_ls": 3, "ctx_read": 20, "ctx_grep": 1, "bash": 54, "write": 27, "edit": 5} -->
