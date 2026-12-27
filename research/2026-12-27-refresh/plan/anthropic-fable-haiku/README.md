# v3.14.0 plan search, Anthropic Fable 5.2 / Haiku 5.5 (2026-12-27)

Lane: v3.14.0 refresh, provider Anthropic (slug `anthropic`), incremental cohort **Claude Fable 5.2** and **Claude Haiku 5.5** (O167/O164). As-of 2026-12-27. Window 2026-11-27..2026-12-27 (30 days ending at the as-of date; readings dated after 2026-12-27 queued, none used). Scope: both models (all efforts pooled, O87) on Claude Pro, Max 5x and Max 20x = 6 cells, plus the plan-scope rows Free, Team standard/premium seats and Enterprise for these two models. Templates: `research/2026-12-17-ember-1-1-admission/plan/anthropic/` (which searched these models then) and `../anthropic-56/` (layout, verdict table and Part A holiday terms copied/borrowed).

**Status: stages 1–4 done. No cell is admitted.** Fable 5.2 × Pro has no included allowance (usage credits only); Fable 5.2 × Max 5x has zero in-window reports (its one firm reading predates the window); Fable 5.2 × Max 20x has two in-window readings that are **discordant** under O86 (and one is provisional); every Haiku 5.5 cell has zero priced reports. No Fable/Haiku-specific change since 2026-12-17; the plan-wide Dec-21 holiday terms (typed by the 5.6 lane) split the partition for these cells.

## Stage outcomes (in order)

1. **Plain web search**: done (`stage1/README.md`). 32 archives SHA-256 verified (plus the carried Huryn archive copied in under `stage1/supplement/`, see `stage1/README.md`). Part A confirmed unchanged for these models; HN/Bluesky/GitHub sweeps re-found the carried orwamahmoud candidate, no new eligible report; Arctic Shift (Reddit) down, LINUX DO 403.
2. **Claude's Deep Research** (method by hand): done (`stage2/README.md`). Carried readings re-tested against the new window and the Dec-21 split (Huryn pre-window; Apprehensive partly in window; orwamahmoud provisional; Ultra pair discordant); SemiAnalysis O130 re-read (figures unchanged); five GitHub candidates screened. 0 admitting pairs.
3. **Silver Bullet's Deep Research** (deep mode): done (`stage3/README.md`). 15/15 quotes substring-verified; 11/11 claims supported; `validate_report` PASSED with 2 warnings. 0 admitting pairs.
4. **HyperResearch**: done (`stage4/README.md`). Full-tier 16-step run by hand (run `plan-allowance-anthropic-fable-haiku-334a6a`); `run verify` PASSED (14/14), `run finish` done; browser-fetcher skipped (no real browser). Fresh sweep 0 priced hits; Arctic retry 301 loop. No qualifying report added; verdicts unchanged.

## Per-cell verdicts (10 rows: 6 cells + 4 plan-scope rows)

| # | Plan | Model | In-window eligible reports | Pair test (O86) | Verdict |
|---|---|---|---|---|---|
| 1 | Claude Pro | Fable 5.2 | none possible (usage credits only, no included allowance) | n/a | No cell; no Plan route (O224) |
| 2 | Claude Max 5x | Fable 5.2 | none (Huryn month reading measured 2026-11-19/20, pre-window) | n/a | 0 eligible; route unchanged |
| 3 | Claude Max 20x (Ultra) | Fable 5.2 | Apprehensive (week, $712, partly in window); orwamahmoud (provisional tier, $1,049–$1,162 full-week equiv.) | **discordant**: 1,049.09 > 1.20 × 712 = 854.40 | 0 admitting pairs; not admitted; route unchanged |
| 4 | Claude Pro | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 5 | Claude Max 5x | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 6 | Claude Max 20x (Ultra) | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 7 | Claude Free | Haiku 5.5 (listed, limited usage) | none priced | n/a | 0 priced reports; no Plan row (O224) |
| 8 | Team standard seat ($20) | Fable 5.2 (credits only), Haiku 5.5 | none priced | n/a | 0 priced reports; no Plan route (O224) |
| 9 | Team premium seat ($100) | Fable 5.2, Haiku 5.5 | none priced | n/a | 0 priced reports; no route change |
| 10 | Enterprise seat (usage at API rates) | both | not an allowance: priced at US$20/seat plus API usage | n/a | No Plan basis; no Plan row |

Ten rows named (six Pro/Max cells and four plan-scope rows). No cell is admitted. Existing routes stand unchanged (Fable 5.2/Haiku 5.5 common-Opus-5.5 assumption routes).

## Part A findings (change-record entry in `reports.json`; confirmation only, `proposeToRegistry: false`; not written to `data/`)

- **No Fable-5.2- or Haiku-5.5-specific change since 2026-12-17.** Fable 5.2 on Pro remains usage-credits only (Max/Ultra/premium seats: included up to 50% of weekly limits); Haiku 5.5 listed included on Free/Pro/Max/Ultra with no numeric allowance. API prices unchanged (Fable 5.2 $8/$40, Haiku 5.5 tiered $0.10/$0.50 input per MTok, cache rates identical); plan prices unchanged (Pro $20/$17 annual, Max 5x $100, Ultra $200, Team $20/$100 per seat annual, Enterprise $20/seat + API-rate usage). One **confirmation-only** entry is recorded (`proposeToRegistry: false`, no change; WBS 4.3 must not ingest it as a change record; its `plans` list covers only the Fable-credits scope, Pro / Team standard / Enterprise standard-legacy; `modelIds: [claude-fable-5-2]`, so applies() reaches Pro, Team standard and Enterprise standard-legacy x Fable 5.2 only) so the build does not re-propose it.
- **Carried (typed by the 5.6 lane, re-fetched here): temporary 2x limits 2026-12-21 → 2027-01-03 16:00 PT** (limit, favourable): "usage counts half as much toward your five-hour and weekly limits" on Pro/Max/Ultra/Team/seat-Enterprise. Partition-relevant here too (O83): a reading measured after 2026-12-21 sits in the post-split partition (doubled limits) and cannot pair with pre-split readings. All carried Fable readings in this window are pre-split.
- **Carried: one banked reset, usable to 2026-12-24 23:59 PT** (reset): readings using it in-span are excluded (O112); spanning-without-stated-use stays flagged (O111).

## Excluded / carried candidates (detail in `reports.json`)

- **Huryn, Max 5x × Fable 5.2** (measured 2026-11-19/20, month $2,560–$2,900 whole-week): firm, pre-split, but **before this window** — counted in the template window, not re-counted here (`carriedOutsideWindow`).
- **Apprehensive_Sky5123, Ultra × Fable 5.2** ($712/week fit, ending 2026-12-02): partly in-window, pre-split, firm — counted; pairs discordantly with orwamahmoud.
- **orwamahmoud, Ultra × Fable 5.2** ($563.43 half-week → $1,049–$1,162 full-week): provisional tier (inferred from the $200 price) — counted in the range test, never an admitting report.
- **GitHub #114796** (Claude Max, tier unstated): $81.86 with five-hour 100% / weekly 15% / Fable-weekly 28%, model mix Fable 98% + Haiku 2% — excluded (T/M/5H).
- **GitHub #119769 Fable column** ($125/$204/$155 in a mixed total, reset used Dec 22): mixed-model + reset-spanning → O112-excluded; corroboration only. **#119320/#114399/#116550**: unpriced. **Wokey**: aggregator cross-check.

## Gaps and notes for the build (not changed here)

- **Reddit unreachable in all four stages** (Arctic Shift HTTP 500 / 301 loop); X search not attempted (no tool, no login); LINUX DO 403. A pre-Dec-21 priced Haiku reading or a second firm Fable observer on Reddit/X would have been missed — declared, venue-bounded.
- **Post-split partition is empty**: re-run these cells after 2027-01-03 (standing limits resume) in the next refresh. Until then, existing assumption routes stand; no new route is proposed by this lane.
- No WebSearch tool in this Pi session; stage 1 used direct HTTP/API fetches (same substitution as the template lanes). Stage-4 `claude -p` not used; no re-authentication.
- Numerators for future repricing are in `reports.json` notes (archived API pricing page, SHA-256 verified).

## Files

`stage1/` (README, MANIFEST.tsv, queries.md, not-reached.tsv, archive, fetch/inspect scripts), `stage2/`, `stage3/` (README, MANIFEST.tsv, sources/evidence/claims JSONL, research_report, triangulation/critique/decision/handoff, run_manifest, vloop-rollup), `stage4/` (README, MANIFEST.tsv, archive, notes, final_report, run, run-verify/report, hr-vault, prompt-hr.txt), `reports.json`, `search-log-entry.json`, `check_deliverables.py`, this README.
