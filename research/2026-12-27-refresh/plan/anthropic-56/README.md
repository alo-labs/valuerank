# v3.14.0 plan search, Anthropic 5.6 (2026-12-27)

Lane: v3.14.0 refresh, provider Anthropic (slug `anthropic`), new cohort models **Claude Opus 5.6** and **Claude Sonnet 5.6**. As-of 2026-12-27. Window 2026-11-27..2026-12-27 (30 days ending at the as-of date; readings dated after 2026-12-27 queued, none used). Scope: both models (all efforts pooled, O87) on Claude Pro, Max 5x and Max 20x = 6 cells, plus the plan-scope rows Free, Team standard/premium seats and Enterprise for these two models. Template: `research/2026-12-17-ember-1-1-admission/plan/anthropic/` (method, layout, evidence rules and verdict table copied).

**Status: stages 1–4 done. No cell is admitted — every cell has 0 eligible reports.** The reason is structural, not a search failure: both models launched **2026-12-21**, so the only possible dated 5.6 readings (Dec 21–27) fall entirely inside the temporary doubled holiday limits (to 2027-01-03) and overlap the banked-reset grant (usable to 2026-12-24). The one real priced measurement reached is mixed-model and reset-spanning (O112-excluded).

## Stage outcomes (in order)

1. **Plain web search + O167 freshness**: done (`stage1/README.md`). 31 archives SHA-256 verified. Launch post found by slug probe; HN/Bluesky/GitHub sweeps; Arctic Shift (Reddit) down, LINUX DO 403. 0 eligible reports.
2. **Claude's Deep Research** (method by hand): done (`stage2/README.md`). Promotion-terms primary page archived; three GitHub meter observations opened and screened (#119769 mixed+reset → excluded; #119994 unpriced; #119229 broken meter). 0 eligible reports.
3. **Silver Bullet's Deep Research** (deep mode): done (`stage3/README.md`). 12/12 quotes substring-verified; 10/10 claims supported; `validate_report` PASS with 1 warning. 0 eligible reports.
4. **HyperResearch**: done (`stage4/README.md`). Full-tier 16-step run by hand (run `plan-allowance-anthropic56-6c54be`); `run verify` PASSED (14/14), `run finish` done; browser-fetcher skipped (no real browser). Fresh sweep 0 hits; Arctic retry 500. No qualifying report added; verdicts unchanged.

## Per-cell verdicts (10 rows: 6 cells + 4 plan-scope rows)

| # | Plan | Model | In-window eligible reports | Pair test (O86) | Verdict |
|---|---|---|---|---|---|
| 1 | Claude Pro | Opus 5.6 | none | n/a | 0 eligible; route unchanged (new model; E371 fallback at build) |
| 2 | Claude Max 5x | Opus 5.6 | none | n/a | 0 eligible; route unchanged |
| 3 | Claude Max 20x (Ultra) | Opus 5.6 | none (mixed-model #119769 measurement excluded: mixed + reset-spanning, O112) | n/a | 0 eligible; route unchanged |
| 4 | Claude Pro | Sonnet 5.6 | none | n/a | 0 eligible; route unchanged |
| 5 | Claude Max 5x | Sonnet 5.6 | none | n/a | 0 eligible; route unchanged |
| 6 | Claude Max 20x (Ultra) | Sonnet 5.6 | none | n/a | 0 eligible; route unchanged |
| 7 | Claude Free | Sonnet 5.6 (Free default); Opus 5.6 (not stated) | none priced | n/a | 0 priced reports; no Plan row (O224) |
| 8 | Team standard seat ($20) | Opus 5.6, Sonnet 5.6 | none priced | n/a | 0 priced reports; no Plan route (O224) |
| 9 | Team premium seat ($100) | Opus 5.6, Sonnet 5.6 | none priced | n/a | 0 priced reports; no route change |
| 10 | Enterprise seat (usage at API rates) | both | not an allowance: priced at US$20/seat plus API usage | n/a | No Plan basis; no Plan row |

Ten rows named (six Pro/Max cells and four plan-scope rows). No cell is admitted. Both 5.6 models **are available on Pro** (launch post: "models are available on all paid plans and surfaces") — the cells exist but are unmeasured this window.

## Part A findings (typed change records proposed in `reports.json`; not written to `data/`)

- **Temporary 2x limits, 2026-12-21 → 2027-01-03 16:00 PT** (limit, favourable): "usage counts half as much toward your five-hour and weekly limits" on Pro/Max/Ultra/Team/seat-Enterprise (accounts created before Dec 21, 10 a.m. PT). Partition-relevant: any reading spanning the window measures doubled limits.
- **One banked reset, usable to 2026-12-24 23:59 PT** (reset): for plans started/seats added before Dec 21, 10 a.m. PT. Readings using it in-span are excluded (O112); spanning-without-stated-use stays flagged (O111). In-window use corroborated (GitHub #119769, #119994).
- **Availability, 2026-12-21** (availability, favourable): Opus 5.6 + Sonnet 5.6 on all paid plans incl. Pro; Sonnet 5.6 is the Free default; Opus 5.6 not stated for Free.
- **No price change**: API Opus 5.6 $4/$20, Sonnet 5.6 $2/$10 per MTok (identical to 5.5 rows, cache rates identical); plan prices unchanged (Pro $20/$17 annual, Max 5x $100, Ultra $200, Team $20/$100 per seat annual, Enterprise $20/seat + API-rate usage). No other limit, metering, credit or availability change with/since the launch or since 2026-12-17.

## Excluded candidates (detail in `reports.json`)

- **pruthvi-itribe, GitHub claude-code #119769** (Ultra, 2026-12-19–22): priced transcript measurement ($1,710 pre-offer → $1,394 to ~100% → reset used Dec 22 → $680 = 22%) but **mixed-model** (Opus 5.5+5.6 one column, plus Fable, plus Sonnet+Haiku) and **reset-spanning** → excluded under O112 for every cell; corroboration only.
- **Adzvokatix #119994**: percentages only, tier changes mid-span. **sangelji #119229**: meter stuck at 59–60%, split unstated. **fur1os (Bluesky)**: unpriced 70% anecdote. **Wokey**: aggregator cross-check (confirms offer terms; medians model-mixed, pre-5.6).

## Gaps and notes for the build (not changed here)

- **Reddit unreachable in all four stages** (Arctic Shift HTTP 500 / 301 loop); X search unavailable; LINUX DO 403. A Dec-21–27 single-model priced Reddit/X reading would have been missed — declared, venue-bounded.
- **Re-run these cells after 2027-01-03** (standing limits resume) in the next refresh; until then any 5.6 reading is either O112-excluded or measures doubled limits. E371's Wokey-median fallback is therefore the v3.14.0 route for uncovered 5.6 cells unless the build finds a post-window reading under its own rules.
- No WebSearch tool in this Pi session; stage 1 used direct HTTP/API fetches (same substitution as the template lane). Stage-4 `claude -p` not used; no re-authentication.
- Numerators for future repricing are in `reports.json` notes (archived API pricing page, SHA-256 verified).

## Files

`stage1/` (README, MANIFEST.tsv, queries.md, not-reached.tsv, archive), `stage2/`, `stage3/` (README, MANIFEST.tsv, sources/evidence/claims JSONL, research_report, triangulation/critique/decision/handoff, run_manifest, vloop-rollup), `stage4/` (README, MANIFEST.tsv, archive, notes, final_report, run, run-verify/report, hr-vault), `reports.json`, `search-log-entry.json`, `check_deliverables.py`, this README.
