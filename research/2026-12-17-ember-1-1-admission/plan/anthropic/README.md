# E3 plan search, Anthropic (2026-12-17)

Lane: E3, provider Anthropic (slug `anthropic`). Cutoff 2026-12-17. Window 2026-11-17..2026-12-17 (E213; readings dated after 2026-12-17 queued, none used). Scope: all nine cells of Claude Fable 5.2, Claude Haiku 5.5 and Claude Opus 5.5 on Claude Pro, Max 5x and Max 20x (named Claude Max and Claude Ultra since 2026-10-30). Anthropic sells no other first-party plan in this scope: Free has no Opus, Fable or Haiku allowance in the sense of this study (Free lists Sonnet and Haiku with limited usage), and Team and Enterprise seats have no priced in-window reading (HN search only; Bluesky search returned HTTP 403).

**Status: stages 1-4 done (stage 4 completed by hand in run 3, verify passed). No cell is admitted. Stage 1 WebSearch supplement still pending (see Gaps).**

## Stage outcomes (in order)

1. **Plain web search + O167 freshness**: done (`stage1/README.md`, with `stage1/supplement/`). 67 archives SHA-256 verified. Freshness negative except the purchased-credit expiry in force from 2026-12-07. Correction: two in-window Max 5x readings by Pawel Huryn were already in the registry and were missed by the sweep; both are now counted (one observer each).
2. **Claude's Deep Research** (method by hand): done (`stage2/README.md`). 13 archives verified. The Apprehensive_Sky5123 figures are one 4-week fit (one observer).
3. **Silver Bullet's Deep Research** (deep mode): done (`stage3/README.md`). 9 of 9 factual claims supported; `validate_report` PASS with 2 warnings. 13 of 14 quotes verbatim (note in README).
4. **HyperResearch**: done (`stage4/README.md`). Full-tier 16-step run by hand (run 3; `claude -p` not used — 401 in run 2 not retried, no re-authentication); `run verify` PASSED, `run finish` done; browser-fetcher skipped (no real browser). No qualifying report added; verdicts unchanged.

Run 2's blocked record is superseded: stage 4 no longer blocks the lane under O222, but no verdict changed because stage 4 added no admitted reading.

## Per-cell verdicts (9 cells)

| # | Plan | Model | In-window eligible reports | Pair test (O86) | Verdict |
|---|---|---|---|---|---|
| 1 | Claude Pro | Opus 5.5 | none | n/a | 0 eligible; route unchanged |
| 2 | Claude Max 5x | Opus 5.5 | Huryn, month, 45.2-47.6x | no pair | 1 report; not admitted |
| 3 | Claude Max 20x (Ultra) | Opus 5.5 | Apprehensive, week, $2,480 (fit) | no pair | 1 report; not admitted. O218 pair (54.21x) is outside the window; O127 keeps it; unchanged |
| 4 | Claude Pro | Fable 5.2 | none (usage credits only, no included allowance) | n/a | No cell; no Plan route (O224) |
| 5 | Claude Max 5x | Fable 5.2 | Huryn, month, whole-week 25.6-29.0x (cap 13.6x) | no pair | 1 report; not admitted |
| 6 | Claude Max 20x (Ultra) | Fable 5.2 | orwamahmoud (provisional tier, $1,049-1,162 full-week); Apprehensive ($712 full-week fit) | **discordant**: 1,049.09 > 1.20 x 712 = 854.40 (also on cap and doubled bases) | 0 admitting pairs; not admitted |
| 7 | Claude Pro | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 8 | Claude Max 5x | Haiku 5.5 | none (hhspiny 5-hour reading is outside the window) | n/a | 0 eligible; route unchanged |
| 9 | Claude Max 20x (Ultra) | Haiku 5.5 | none | n/a | 0 eligible; route unchanged |
| 10 | Claude Free | Haiku 5.5 | none (Free lists Haiku with limited usage, no numeric allowance) | n/a | 0 priced reports; no Plan row (O224) |
| 11 | Team standard seat ($20) | Opus 5.5, Fable 5.2, Haiku 5.5 | none (Team HN searches 0 hits; 2026-12-02 Team post is an unpriced anecdote) | n/a | 0 priced reports; no Plan route (O224) |
| 12 | Team premium seat ($100) | Opus 5.5, Fable 5.2, Haiku 5.5 | none (leo114119 Team Premium row, 2026-10-06, is outside the window) | n/a | 0 priced reports; no route change |
| 13 | Enterprise seat (usage at API rates) | all | not an allowance: priced at US$20/seat plus API usage | n/a | No Plan basis; no Plan row |

Thirteen cells named (nine Pro/Max cells and four plan-scope rows). No cell is admitted. Every existing route stays as it is. Stage 4 is now complete and added no admitting pair, so these verdicts stand (run 3).

## Change records (proposed in `reports.json`; not written to `data/`)

- **Typed credit record, in force 2026-12-07** (announced 2026-11-26): purchased usage credits expire 12 months after purchase for credits bought on or after 2026-12-07. Adverse for purchased credits only. Flags and blocks routes resting on credits (Fable 5.2 on Pro); no partition split for included allowances (O99, O111).
- **Flag only, not typed**: a free full reset on 2026-11-10 (usable until 2026-12-10). User-reported only; not on Anthropic's official reset page. If verified, it flags readings that span it (O111). The Huryn readings from 2026-11-19/20 fall inside the grant period, so they stay flagged.
- No other limit, price or metering change for these plans since 2026-11-26. The Fable launch offers and the 10x Ultra ratio were already in the 2026-11-26 record.

## Corrections made on resume

- Huryn's two in-window Max 5x readings (registry, archived 2026-11-26, SHA-256 `1d71ce…` and chart `c6e5ca…`) re-fetched live on 2026-12-17 and counted as one observer per cell.
- Window start corrected to 2026-11-17 (end minus 30 days, as the registry does). No archived item is dated 2026-11-17, so no verdict changes.
- Stage 3 quote check: 13 of 14 verbatim (the 14th is a table quote with markup removed), recorded in `stage3/README.md`.

## Gaps and notes for E4 (not changed here)

- **Stage 4 done (run 3).** Completed by hand without `claude -p`; no re-authentication needed.
- **No WebSearch tool in Pi.** Stage 1 used direct HTTP and API fetches. The Mac WebSearch supplement (per PLAN.md, 2026-12-17 05:15Z) is still to run.
- Arctic Shift grid partly 422/429; X search unavailable; Bluesky search API 403. No Team or Enterprise priced reading found.
- The existing O218 pair (`claude-max20x-opus55-user-reports`, 54.21x) rests on readings that end before this window. O127 keeps it counting. Its Apprehensive cross-check passes the 1.20 test.
- `claude-pro-claude-fable-5-common-opus55-assumption` names model `claude-fable-5`, not 5.2, although O217 excludes Pro for 5.2. E4 should check.
- `data/price_records.json` observedAt is 2026-11-26; E218 requires at most 7 days at build. Outside this lane.

## Files

`stage1/` (README, MANIFEST.tsv with supplement rows, queries.md, sweep and not-reached logs, archive, supplement), `stage2/`, `stage3/`, `stage4/` (README, MANIFEST with 29 rows, archive, notes, final_report, run, run-verify/report), `reports.json`, `search-log-entry.json`, this README.
