# Stage 4: HyperResearch 0.13.3 (profile full) — Anthropic Claude plan allowances (2026-12-17)

Vault `/Users/shafqat/projects/valuerank-ember11/e3-anthropic/hr-vault`, tag `plan-allowance-anthropic-9c48d3`, profile full. This session has no Skill/Agent tool and `claude -p` is not a route for this lane (401 in run 2; sign-in not usable here; not re-authenticated, no credential read or minted), so the 16-step pipeline was run BY HAND, one role after another, reading each step's SKILL.md fresh from the hr-venv package skills directory (the Tencent/Meta lane route). **Browser-fetcher role SKIPPED (no real browser)** per instructions; escalation queue held 0 items. `hyperresearch run verify` PASSED and `run finish` returned `passed/done` (saved as `run-verify.json`, `run-report.json`); final report (2,037 words, structured, 67 wikilink citations) copied to `final_report.md`, run dir to `run/`. The 3 vault notes fetched in run 2 were kept and not refetched; stage-4 evidence was fetched fresh (3 `hyperresearch fetch` calls + HN/Bluesky/Arctic sweep, `timeout 120` on every fetch) and stage-1/2 primary evidence (Huryn, Apprehensive, orwamahmoud, SemiAnalysis) was imported byte-identical into the vault rather than refetching moving targets. Launch prompt saved as `prompt-hr.txt`, log as `hr-launch.log`. This supersedes run 2's blocked stage-4 record (`run block --on claude-sign-in-expired`); no re-authentication was attempted.

## Method and volume

Headless fetches only (`hyperresearch fetch` + curl/import from byte-identical Stage 1/2 archives), no cookies/tokens/logins, no Cloudflare bypass. The vault holds 16 notes: the 3 kept from run 2 (Fable-on-plan, Fable launch offers, limit reset) plus 3 fresh fetches (claude.com pricing, API pricing, usage credits), the SemiAnalysis O130 page, and imported evidence notes (Huryn X, Apprehensive author history, orwamahmoud Bluesky thread, fresh stage-4 HN sweeps), plus 4 interim notes. **12 raw pages archived** in `archive/` plus 16 vault notes in `notes/`, all hashed in `MANIFEST.tsv` (canonical columns file, url, fetchedAt, sha256, bytes, http); unreachable items in `not-reached.tsv`; queries in `queries.md`. Honest volume note: the full profile's 55–80 source target was not met by padding — this is a thin corpus with ~12 relied raw pages; coverage gaps are declared in `run/temp/coverage-gaps.md`, not hidden. Non-HyperResearch search: `hyperresearch research` returns `NO_SEARCH` under the builtin provider ("Use your agent's built-in search, then pipe URLs into fetch"); the Pi lane has no WebSearch tool, so URLs came from the Stage 1–3 API sweeps plus the fresh stage-4 HN/Bluesky sweep, disclosed in `run/temp/search-plan.md`.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality). Roles executed sequentially by the orchestrator (fetchers, contradiction graph, loci analysts ×2, depth investigators ×4, corpus critic, drafters ×3, synthesizer, critics ×4, patcher, cite-checker (62 sampled pairs judged supported by hand, 0 dangling), polish, readability). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

## Reached / not reached

Reached: claude.com pricing (Pro $20, Max $100, Ultra $200/10x/$200 credits), API pricing denominators, usage-credits help (2026-12-07 expiry), Fable-on-plan, launch offers, limit-reset pages; Huryn X record; Apprehensive author history; orwamahmoud thread; SemiAnalysis; fresh HN (Haiku 1 unpriced hit, Pro 0 hits, Fable 1 qualitative) and Bluesky (known post + unpriced 7% post) sweeps. Not reached: Arctic Shift ClaudeAI weekly-limit retry (422 Timeout on 2026-12-17 — same wall as stage 1); stage-1 Arctic grid partly 422/429; X search / reddit.com direct (login walls, not attempted). Full log: `not-reached.tsv`. **Reddit coverage gaps remain a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Fees and naming:** Pro $20/month; Max 5x $100/month (named Claude Max); Max 20x $200/month (named Claude Ultra since 2026-10-30; 10x Pro usage every week; $200/month API credits up from $100 on Max) [[plans-pricing-claude-by-anthropic]]. Two clocks apply together: five-hour session limit and separate weekly limit inside monthly billing. **Fable access:** included on Max/Ultra/premium Team/premium legacy Enterprise; usage-credits only on Pro and standard Team [[claude-fable-models-on-your-plan-claude-help-center]]. **API denominators (per MTok, read/write/input/output):** Fable 5.2 $0.20/$10 (5m; $16 1h)/$8/$40; Opus 5.5 $0.20/$5/$4/$20; Haiku 5.5 $0.01–0.05/$0.125–0.625/$0.10 (≤100K)/$10-band [[plans-pricing-claude-by-anthropic]] [[pricing-claude-platform-docs]]. Free lists Haiku limited usage, no numeric allowance; Team standard "more usage than Pro", premium "5x standard", no numeric seat allowance; Enterprise US$20/seat plus usage at API rates [[plans-pricing-claude-by-anthropic]].

**Typed changes since 2026-11-26:** (1) purchased usage credits bought on/after 2026-12-07 expire 12 months after purchase (announced 2026-11-26, in force 2026-12-07) — adverse for purchased credits only, blocks credit-resting routes (Fable on Pro), no split for included allowances [[manage-usage-credits-for-paid-claude-plans-claude-help-center]]. Flag only: user-reported free full reset 2026-11-10 (usable to 2026-12-10) is absent from the official limit-reset page — not typed; Huryn 2026-11-19/20 readings stay flagged [[what-is-a-limit-reset-claude-help-center]]. No other limit, price or metering change found. Fable launch offers and the 10x Ultra ratio predate the 2026-11-26 record [[claude-fable-52-launch-offers-claude-help-center]].

## Part B table (end-user reports)

| Observer | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|
| Pawel Huryn (X/chart) | 2026-11-19/20 | Max 5x Opus 5.5, month | 45.2–47.6x ($4,520–4,760), stated 46.4x | Counted, single observer — not a pair |
| Pawel Huryn (X/chart) | 2026-11-19/20 | Max 5x Fable 5.2, month | whole-week 25.6–29.0x ($2,560–2,900); cap 13.6x (~$1,360) | Counted, single observer; basis labelled |
| Apprehensive_Sky5123 (Reddit fit) | 2026-11-30..12-02 | Ultra Opus 5.5, week | $2,480 full-week fit (one 4-wk fit, ~22 readings) | Counted, single observer — not a pair |
| Apprehensive_Sky5123 (same fit) | 2026-11-30..12-02 | Ultra Fable 5.2, week | $712 full-week fit (fewest points) [[apprehensive-sky5123-author-history]] | Tested vs orwamahmoud: discordant |
| orwamahmoud (Bluesky) | 2026-12-13 | Ultra Fable 5.2, week (50% cap) | $563.43 stated half-week ($524.55–580.89 repriced) → $1,049.09–1,161.77 full-week | Provisional tier; pair discordant on all bases |
| HN Haiku anecdote; Bsky "7%" post | 2026-11-20; 2026-11-24 | Pro/Haiku; Fable | unpriced session/percent mentions | Ineligible — no gauge+tokens pairing |

## Per-cell verdicts (unchanged from Stages 1–3; Stage 4 adds no admitted reading)

| # | Plan | Model | Verdict |
|---|---|---|---|
| 1 | Pro | Opus 5.5 | 0 eligible; route unchanged |
| 2 | Max 5x | Opus 5.5 | 1 report (Huryn); not admitted |
| 3 | Max 20x (Ultra) | Opus 5.5 | 1 in-window report (Apprehensive fit); not admitted. O218 pair outside window, O127 keeps it |
| 4 | Pro | Fable 5.2 | No included cell (credits only); no Plan route |
| 5 | Max 5x | Fable 5.2 | 1 report (Huryn, both bases); not admitted |
| 6 | Max 20x (Ultra) | Fable 5.2 | **Discordant pair** (1,049.09 > 854.40; cap 524.55 > 427.20); not admitted |
| 7 | Pro | Haiku 5.5 | 0 eligible; route unchanged |
| 8 | Max 5x | Haiku 5.5 | 0 eligible; route unchanged |
| 9 | Max 20x (Ultra) | Haiku 5.5 | 0 eligible; route unchanged |
| 10 | Free | Haiku 5.5 | 0 priced reports; no Plan row |
| 11 | Team standard | all three | 0 priced reports; no route change |
| 12 | Team premium | all three | 0 priced reports; no route change |
| 13 | Enterprise | all three | Usage at API rates; no Plan basis |

## What stage 4 added

(1) A completed 16-step HyperResearch run through `run verify` + `run finish` (passed), superseding run 2's blocked record — the lane is no longer partial under O222. (2) Independent re-verification that no second concordant observer exists in reached venues, including a fresh HN/Bluesky sweep this run (Haiku 1 unpriced hit; Pro 0 hits; Arctic retry 422). (3) Exact Ultra-Fable discordance confirmed on all three matched bases, plus the provisional-tier bar stated separately. (4) Huryn basis/flag stacking re-derived in-vault. (5) Freshness re-confirmed: credit-expiry typed, free reset flag-only (absent from official page).

**Qualifying reports found? No** (no new concordant pair; verdicts inherited from Stages 1–3 unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish status done; browser-fetcher skipped (no real browser). Run 2's `claude -p` 401 route was not retried and no re-authentication was attempted.
