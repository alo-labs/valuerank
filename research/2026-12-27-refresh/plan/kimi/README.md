# WBS 4.1 four-stage search, Kimi K3.1 Pro (2026-12-27)

Lane: ValueRank v3.14.0 WBS 4.1 owed search for **Kimi K3.1 Pro** (efforts pool, O87) x every Kimi plan. As-of 2026-12-27. Window **2026-11-27..2026-12-27** (readings after 2026-12-27 queued, none used). Owned folder `research/2026-12-27-refresh/plan/kimi/`. No cell is admitted. Stage 4 completed by hand (HyperResearch run verify PASSED, finish shipped).

## Part A — quota change, prices, availability

**The weekly-quota removal (limit change, splits every Kimi plan, O84).** Current membership page (byte-identical freshness 2026-12-26 → stage 1 → stage 4 fresh re-read, SHA-256 `05cfc37e…`):
- Heading: "Quota updates for legacy and new plans / 1. Weekly quota limit removed for legacy plans … We have decided to remove the weekly quota limit for legacy plans."
- Quota section: "The weekly quota limit is removed for both legacy and new plans. Only the rolling 5-hour rate window applies: too many requests in a short time trigger rate limiting, which recovers automatically once the window rolls over. All members share the Kimi membership monthly total quota…"

**Date:** undated on page. Bracketed by Wayback: the **2026-12-13** snapshot (`stage1/archive/wayback-membership-2026-12-13-dec.html`, SHA `46d26c03…`) still says "Existing subscribers on legacy plans are not affected:" with table row "Weekly rate window Yes No" and "Existing members on legacy plans: rules are unchanged — quota refreshes automatically every 7 days". So the legacy removal took effect in **(2026-12-13, 2026-12-26]**, first observed 2026-12-26. What's New carries no quota announcement (K3.2 Flash 2026-12-21; features 12-10/12-23). Typed date proposal: **2026-12-26** first-seen (E375 style), bracket documented — see change record in `reports.json`.

**Prices/metering/credits since 2026-12-17:** No price change found. Provider states "Kimi membership tiers have been renamed, with pricing unchanged." (membership page). K3.2 Flash quota "increased … several times" (non-cohort model, 2026-12-21). Help page meter: shared monthly credit pool, refreshes on subscription cycle, no rollover; "Kimi Code has a rolling 5-hour usage limit and no weekly limit." One stale line: error reference still lists a weekly (7-day) 429 — treated as stale catalogue against the normative pages. CN/global membership pricing pages are JS shells in plain fetch (prices not independently re-read; recorded, not hidden).

**K3.1 Pro on each plan** (membership table + What's New 2026-10-23 "available on Plus / Moderato and above"):
- Legacy: Kimi Code Andante+; **K3.1 Pro Moderato+** (Moderato, Allegretto, Allegro, Vivace). Andante: no K3.1 Pro cell.
- New: Kimi Code Plus+; **K3.1 Pro Plus+** (Plus, Pro, Max, Ultra). Go: no coding quota, no cell.

**Plans searched** (from `data/plan_reports.json` Kimi plans + pricing pages): legacy Andante, Moderato, Allegretto, Allegro, Vivace; new Go, Plus, Pro, Max, Ultra. (Registry Oct plan labels: Allegretto/Allegro legacy CN, Plus/Pro/Max/Ultra new CN, Plus global, ¥199/untiered variants — all pre-partition, see below.)

## Part B — per-cell verdicts

Rules: meter (5h/weekly/monthly %) tied to API-priced $/tokens, ONE named model/tier; end-user measurements only; 5h stays 5h; weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20× smallest upper (O86); archived SHA-256 required (O165); post-change = new partition (O83/O84).

| # | Plan | Model | Eligible in-window reports | O86 pair test | Verdict |
|---|---|---|---|---|---|
| 1 | Legacy Moderato | K3.1 Pro | none | n/a | 0 eligible; no route change |
| 2 | Legacy Allegretto | K3.1 Pro | none (Oct fcten/Astralyn pre-window/pre-partition) | n/a | 0 eligible; no route change |
| 3 | Legacy Allegro | K3.1 Pro | none (kojimako Oct pre-partition) | n/a | 0 eligible; no route change |
| 4 | Legacy Vivace | K3.1 Pro | none | n/a | 0 eligible; no route change |
| 5 | Legacy Andante | K3.1 Pro | — (below threshold) | n/a | No cell |
| 6 | New Go | K3.1 Pro | — (no coding quota) | n/a | No cell |
| 7 | New Plus | K3.1 Pro | none (waximabbax Oct pre-window) | n/a | 0 eligible; no route change |
| 8 | New Pro | K3.1 Pro | none | n/a | 0 eligible; no route change |
| 9 | New Max | K3.1 Pro | none (okarin/weibo Oct pre-partition) | n/a | 0 eligible; no route change |
| 10 | New Ultra | K3.1 Pro | none (weibo Oct pre-partition) | n/a | 0 eligible; no route change |

**0 eligible in reached venues; Reddit/X/LINUX DO/Zhihu unreached (see Stages).**

Reached candidates screened out: HN resale marketing 50840650 (2026-12-10); GitHub kimi-code #6318 access bug (2026-12-13) and #6597 key confusion (2026-12-18), each a structured `excludedCandidates` entry in `reports.json` — no meter-tied K3.1 Pro dollars. Registry re-test: all 27 Kimi reports in `data/plan_reports.json` are dated 2026-10-23..25 — outside the window and before the partition; weekly-unit ones measure a removed meter. E.g. **kojimako-allegro-5h-1025** ($33.5/5h, 2026-10-25): does not count after the change (O84).

## Change-record proposals (reports.json only; WBS 4.3 writes the registry)

One typed record, **provider-only** (the shape of the existing Kimi 2026-10-24 split; `plan_admission.applies()` then covers every Kimi plan label and `profile_records()` needs no meter family): `{provider: "Kimi", type: "limit", direction: "benign", date: "2026-12-26"}` plus a `basis` text. No `plans` list and no `meterFamily` (the registry's `meterFamilies` holds only `Claude`; a grouped-string `plans` entry would never match an exact plan label). The first-seen date, the bracket (2026-12-13, 2026-12-26], O84 (splits every Kimi plan), source SHA `05cfc37e…` (current membership page) and bracket SHA `46d26c03…` (Wayback 2026-12-13) are folded into `basis`. WBS 4.3 copies only `provider/type/direction/date/basis` into `partitionSplits`; the lane-only keys (`id`, `change`, `effect`, `source*`, `status`) stay in `reports.json`. The record loads through `plan_admission.profile_records()`, `splitting()`, `check_directions()` and `applies()` for all 10 Kimi plan labels (checked in `check_deliverables.py`). **Basis attribution WBS 4.3 must keep:** "pricing unchanged" rests on the provider's statement (CN/global price pages are JS shells, not re-read) and the Go-tier no-cell on the 2026-12-13 snapshot text; Vivace's K3.1 Pro access is inferred from the Moderato+ table (the current page does not name Vivace), so its cell is conservative. The K3.2 Flash quota increase (2026-12-21) is read as Flash-only (non-cohort model); no separate typed record is proposed, and the Orchestrator should confirm none is owed in 4.3's notes. No other typed record proposed.

## Stages

1. Plain web search — `stage1/` (37 MANIFEST rows): official re-reads + Wayback bracket; HN/Bluesky/GitHub/Bing/V2EX/Bilibili sweeps; Arctic 500/301, LINUX DO/Zhihu 403, X shell.
2. Claude's Deep Research by hand — `stage2/` (10 rows): official/social/code lanes; GitHub bodies read; 0 eligible.
3. Silver Bullet Deep Research (deep) — `stage3/` (8 rows): 12/12 quotes verified, 10/10 claims supported, validate_report PASSED (1 warning).
4. HyperResearch by hand — `stage4/` (54 rows): run `plan-allowance-kimi-eb57d3`, verify PASSED, finish shipped; fresh sweeps 0; membership re-read byte-identical.

`TDD-LOG.md` records the checker red/green runs for the Verifier fixes (H1/M1/M2/L1/L4/L5); `stage3/validation/` holds the `validate_report` log and `verify_claim_support.json`.

`search-log-entry.json`: providers `["Kimi"]`, models `["Kimi K3.1 Pro"]`, all 10 plans, `targetedCells: true`, **no** `freshnessCheck` key, four stages, `searchedOn 2026-12-27`. Unreachable venues are listed there and in each stage's `not-reached.tsv` with attempt instants.

## Files

`README.md` (this), `reports.json`, `search-log-entry.json`, `check_deliverables.py`, `TDD-LOG.md`, `stage1/` … `stage4/` (each: README, MANIFEST.tsv, queries.md, not-reached.tsv, archive/).
