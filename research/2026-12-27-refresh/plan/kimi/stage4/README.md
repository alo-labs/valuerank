# Stage 4: HyperResearch 0.13.3 (profile full) — Kimi K3.1 Pro plan allowances (2026-12-27)

Vault `stage4/hr-vault` (inside the owned lane folder), tag `plan-allowance-kimi-eb57d3`, profile full. This session has no Skill/Agent tool and `claude -p` is not a route for this lane, so the 16-step pipeline was run BY HAND, one role after another, reading each step's SKILL.md fresh from the hr-venv package skills directory (the template's route). **Browser-fetcher role SKIPPED (no real browser)** per instructions; escalation queue held 0 items. `hyperresearch run verify` PASSED and `run finish` returned SHIPPED/done (saved as `run-verify.json`, `run-report.json`); final report (1,870 words, structured, 38 wikilink citations, 0 dangling) copied to `final_report.md`, run dir to `run/`. Stage-1/2 primary evidence was imported byte-identical into the vault rather than refetching moving targets; the stage-4 evidence itself was fetched fresh (3 HN queries + 1 Bluesky query + 1 membership re-read, `timeout 120` on every fetch). Launch prompt saved as `prompt-hr.txt`.

## Method and volume

Headless fetches only (direct HTTP + venue APIs), no cookies/tokens/logins, no Cloudflare bypass. The vault holds 11 notes tagged with this run: 8 imported evidence notes (membership current, Wayback 2026-12-13, help credit rules, What's New, error reference, GitHub #6318, HN resale comment, FAQ) plus 3 fresh-sweep notes. **Raw pages archived** in `archive/` (9 imports incl. fresh re-read + fresh sweep JSONs) plus 11 vault notes in `hr-vault/research/notes/`, the final report and the run artifacts, all hashed in `MANIFEST.tsv` (54 rows); unreachable items in `not-reached.tsv`; queries in `queries.md`. Honest volume note: the full profile's 55–80 source target was **not met by padding** — the cardinality rule caps primary fetches at 15 (8 imports + 5 fresh + membership re-read) and this is a thin corpus; coverage gaps are declared in `run/temp/coverage-gaps.md`, not hidden. Non-HyperResearch search: `hyperresearch research` returns `NO_SEARCH` under the builtin provider ("Use your agent's built-in search, then pipe URLs into fetch"); this Pi lane has no WebSearch tool, so URLs came from the stage-1–3 API sweeps plus the fresh stage-4 sweep, disclosed in `run/temp/search-plan.md`.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality). Roles executed sequentially by the orchestrator (fetchers, contradiction graph, loci analysts ×3, depth investigators, corpus critic, drafters ×3 roles, synthesizer, critics ×4, patcher (no patches needed), cite-checker (38 pairs judged supported by hand, 0 dangling), polish, readability). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

## Reached / not reached

Reached: membership page (current + fresh re-read, byte-identical), Wayback 2026-12-13 snapshot (bracket), help credit-rules page, What's New, error reference, FAQ, GitHub #6318, HN resale comment; fresh HN (0 hits ×3) and Bluesky (0 posts) sweeps. Not reached: Arctic Shift r/kimi retry (HTTP 500 — same wall as stages 1–2); X search / reddit.com direct (shells, stage 1); LINUX DO (HTTP 403, stages 1–2); Zhihu (HTTP 403, stage 1). Full log: `not-reached.tsv`. **Reddit/CN coverage gap remains a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Weekly removal:** "The weekly quota limit is removed for both legacy and new plans. Only the rolling 5-hour rate window applies" [[kimi-membership-benefits-current]]; help page: "Kimi Code has a rolling 5-hour usage limit and no weekly limit" [[kimi-help-credit-rules]]. **Bracket:** 2026-12-13 snapshot — legacy subscribers unaffected, weekly Yes/No [[kimi-membership-wayback-2026-12-13]] — so legacy removal ∈ (2026-12-13, 2026-12-26], observed 2026-12-26; fresh re-read unchanged [[kimi-membership-fresh-reread]]. **Prices:** "tiers have been renamed, with pricing unchanged" (provider-stated; price pages are JS shells, not re-read). **Access:** K3.1 Pro legacy Moderato+ / new Plus+ [[kimi-membership-benefits-current]] [[kimi-whats-new]]. **Tension:** error reference still lists weekly 429 [[kimi-error-reference]] — stale catalogue.

## Part B table (end-user reports)

| Observer | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|
| valliveeti (HN 50840650) | 2026-12-10 | resale gateway, no named Kimi tier | "triple the included usage" marketing | **Ineligible** — not a plan measurement [[hn-resale-wideband]] |
| MoonshotAI/kimi-code #6318 | 2026-12-13 | International Pro (access bug) | 403, no usage data | **Ineligible** — no meter-tied dollars/tokens [[github-kimi-code-6318]] |
| Fresh HN/Bluesky sweep | 2026-12-27 | all | 0 hits / 0 posts | No priced observer [[stage4-fresh-hn-sweeps]] [[stage4-fresh-bluesky-sweep]] |
| Registry Oct reports (27) | 2026-10-23..25 | various | weekly/5h/month fits | Pre-window + pre-partition (O84); do not count after removal |

## Per-cell verdicts (unchanged from Stages 1–3; Stage 4 adds no admitted reading)

| # | Plan | K3.1 Pro? | Verdict |
|---|---|---|---|
| 1 | Legacy Moderato | Yes (threshold) | 0 eligible; no route change |
| 2 | Legacy Allegretto | Yes | 0 eligible; no route change |
| 3 | Legacy Allegro | Yes | 0 eligible; no route change |
| 4 | Legacy Vivace | Yes | 0 eligible; no route change |
| 5 | Legacy Andante | No (below threshold) | No cell |
| 6 | New Go | No Kimi Code quota | No cell |
| 7 | New Plus | Yes (threshold) | 0 eligible; no route change |
| 8 | New Pro | Yes | 0 eligible; no route change |
| 9 | New Max | Yes | 0 eligible; no route change |
| 10 | New Ultra | Yes | 0 eligible; no route change |

## What stage 4 added

(1) A completed 16-step HyperResearch run through `run verify` + `run finish` (passed/shipped). (2) Independent re-verification that no eligible observer exists in reached venues, including a fresh HN/Bluesky sweep this run (0 hits; Arctic retry 500) and a fresh membership re-read byte-identical to stage 1. (3) The stale weekly-429 catalogue line recorded as a tension that does not affect any cell. (4) Freshness re-confirmed: no new change since stages 1–3.

**Qualifying reports found? No** (no eligible report in any cell; verdicts inherited from Stages 1–3 unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish shipped; browser-fetcher skipped (no real browser). No `claude -p` used and no re-authentication attempted.
