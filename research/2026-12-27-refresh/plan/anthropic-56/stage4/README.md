# Stage 4: HyperResearch 0.13.3 (profile full) — Anthropic 5.6 plan allowances (2026-12-27)

Vault `stage4/hr-vault` (inside the owned lane folder), tag `plan-allowance-anthropic56-6c54be`, profile full. This session has no Skill/Agent tool and `claude -p` is not a route for this lane, so the 16-step pipeline was run BY HAND, one role after another, reading each step's SKILL.md fresh from the hr-venv package skills directory (the template's route). **Browser-fetcher role SKIPPED (no real browser)** per instructions; escalation queue held 0 items. `hyperresearch run verify` PASSED (14/14 checks) and `run finish` returned status done (saved as `run-verify.json`, `run-report.json`); final report (1,800 words, structured, 38 wikilink citations, 0 dangling) copied to `final_report.md`, run dir to `run/`. Stage-1/2 primary evidence was imported byte-identical into the vault rather than refetching moving targets; the stage-4 evidence itself was fetched fresh (3 HN queries + 1 Bluesky query + 1 promotion re-read, `timeout 120` on every fetch). Launch prompt saved as `prompt-hr.txt`.

## Method and volume

Headless fetches only (direct HTTP + venue APIs), no cookies/tokens/logins, no Cloudflare bypass. The vault holds 12 notes tagged with this run: 9 imported evidence notes (claude.com pricing, API pricing, launch post, Holiday 2026 promotion article, GitHub #119769/#119994/#119229, Bluesky fur1os, Wokey cross-check) plus 3 fresh-sweep notes. **Raw pages archived** in `archive/` (9 imports + 5 fresh) plus 12 vault notes in `notes/`, the final report and the run artifacts, all hashed in `MANIFEST.tsv` (58 rows); unreachable items in `not-reached.tsv`; queries in `queries.md`. Honest volume note: the full profile's 55–80 source target was **not met by padding** — the cardinality rule caps primary fetches at 15 (9 imports + 5 fresh + 1 re-read) and this is a thin corpus; coverage gaps are declared in `run/temp/coverage-gaps.md`, not hidden. Non-HyperResearch search: `hyperresearch research` returns `NO_SEARCH` under the builtin provider ("Use your agent's built-in search, then pipe URLs into fetch"); this Pi lane has no WebSearch tool, so URLs came from the stage-1–3 API sweeps plus the fresh stage-4 sweep, disclosed in `run/temp/search-plan.md`.

Two pipeline repairs were needed and are recorded here rather than hidden: the decomposition's `response_format` object form crashed `run verify` (TypeError), corrected to the schema's string form (`structured` + wikilink citations) with content unchanged; and the first draft (1,115 words) failed the structured length target (2,000–5,000, ±20% tolerance), so §2/§3/§4 were expanded with the candidate-screen table and venue record (real lane content), reaching 1,800 words and PASS. The `levers render` step was run, as verify requires the shims.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality). Roles executed sequentially by the orchestrator (fetchers, contradiction graph, loci analysts ×3, depth investigators, corpus critic, drafters ×3 roles, synthesizer, critics ×4, patcher (no patches needed), cite-checker (38 pairs judged supported by hand, 0 dangling), polish, readability). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

## Reached / not reached

Reached: claude.com pricing (Pro $20, Max 5x $100, Ultra $200/10x, Team/Enterprise rows), API pricing denominators, launch post, Holiday 2026 promotion article (fresh re-read, terms unchanged), GitHub #119769/#119994/#119229 bodies, Bluesky fur1os note, Wokey terms text; fresh HN (0 hits ×3) and Bluesky (0 posts) sweeps. Not reached: Arctic Shift r/ClaudeAI retry (HTTP 500 — same wall as stages 1–2); X search / reddit.com direct (login walls, not attempted); LINUX DO (HTTP 403, stage 1). Full log: `not-reached.tsv`. **Reddit coverage gap remains a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Fees and naming:** Pro $20/month; Max 5x $100/month (named Claude Max; 5x Pro usage every 5 hours and every week); Max 20x $200/month (named Claude Ultra; no 5-hour limit for verified accounts; 10x Pro usage every week; $200/month API credits) [[plans-pricing-claude-by-anthropic]]. Two clocks apply together: a rolling five-hour session limit and a separate weekly limit inside monthly billing. **5.6 access:** both models available on all paid plans [[introducing-claude-opus-56-and-sonnet-56]]; Sonnet 5.6 is the Free default. **API denominators (per MTok, read/write/input/output):** Opus 5.6 $0.20/$5 (5m; $8 1h)/$4/$20; Sonnet 5.6 $0.10/$2.50 (5m; $4 1h)/$2/$10 [[pricing-claude-platform-docs]] — identical to the 5.5 rows. Free lists limited usage with no numeric allowance for Opus; Team standard "more usage than Pro", premium "5x standard", no numeric seat allowance; Enterprise US$20/seat plus usage at API rates [[plans-pricing-claude-by-anthropic]].

**Typed changes with/since the 2026-12-21 launch (and since 2026-12-17):** (1) temporary 2x usage limits, 2026-12-21 11am PT to 2027-01-03 4pm PT, on Pro/Max/Ultra/Team/seat-Enterprise — favourable, temporary, partition-relevant [[introducing-claude-opus-56-and-sonnet-56]] [[holiday-2026-usage-promotion-claude-help-center]]; (2) one banked reset usable to 2026-12-24 23:59 PT for pre-2026-12-21 accounts — reset-type; readings using it in-span are excluded [[introducing-claude-opus-56-and-sonnet-56]]; (3) availability: Opus 5.6 + Sonnet 5.6 on all paid plans incl. Pro, Sonnet 5.6 Free default — favourable [[introducing-claude-opus-56-and-sonnet-56]]. No price change (API or plan), no standing limit/metering change [[plans-pricing-claude-by-anthropic]] [[pricing-claude-platform-docs]].

## Part B table (end-user reports)

| Observer | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|
| pruthvi-itribe (GitHub #119769) | 2026-12-19–22 | Ultra / mixed models | $1,710 pre-offer; $1,394 to ~100%; $680 → 22% after reset used | **Excluded**: mixed-model + reset-spanning (O112); corroboration only |
| Adzvokatix (GitHub #119994) | 2026-12-19–22 | Max→Ultra / unstated | weekly % only (99/108/10/7/14) | Ineligible — no dollars/tokens |
| sangelji (GitHub #119229) | 2026-12-14–21 | Ultra / unstated | $330 partial day; meter stuck 59–60% | Ineligible — broken meter, split unstated |
| fur1os (Bluesky) | 2026-12-22 | unstated / 5.6 context | 70% weekly, reset unused | Ineligible — unpriced, tier unstated |
| Fresh HN/Bluesky sweep | 2026-12-27 | all | 0 hits / 0 posts | No priced observer |

## Per-cell verdicts (unchanged from Stages 1–3; Stage 4 adds no admitted reading)

| # | Plan | Model | Verdict |
|---|---|---|---|
| 1 | Pro | Opus 5.6 | 0 eligible; no route change |
| 2 | Max 5x | Opus 5.6 | 0 eligible; no route change |
| 3 | Max 20x (Ultra) | Opus 5.6 | 0 eligible (mixed measurement excluded); no route change |
| 4 | Pro | Sonnet 5.6 | 0 eligible; no route change |
| 5 | Max 5x | Sonnet 5.6 | 0 eligible; no route change |
| 6 | Max 20x (Ultra) | Sonnet 5.6 | 0 eligible; no route change |
| 7 | Free | Sonnet 5.6 (default) / Opus 5.6 | 0 priced reports; no Plan row |
| 8 | Team standard | both | 0 priced reports; no route change |
| 9 | Team premium | both | 0 priced reports; no route change |
| 10 | Enterprise | both | Usage at API rates; no Plan basis |

## What stage 4 added

(1) A completed 16-step HyperResearch run through `run verify` + `run finish` (passed/done). (2) Independent re-verification that no eligible observer exists in reached venues, including a fresh HN/Bluesky sweep this run (0 hits; Arctic retry 500). (3) The contradiction between the provider's half-count mechanics and the two reached GitHub observations recorded as a tension that does not affect any cell (both ineligible on their own text). (4) Freshness re-confirmed by fresh re-read: promotion terms unchanged; no new standing change since 2026-12-17.

**Qualifying reports found? No** (no eligible report in any cell; verdicts inherited from Stages 1–3 unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish status done; browser-fetcher skipped (no real browser). No `claude -p` used and no re-authentication attempted.
