# Stage 4: HyperResearch 0.13.3 (profile full) — OpenCode Go plan allowances (2026-12-27)

Vault `stage4/hr-vault` (inside the owned lane folder), tag `plan-allowance-opencode-go-16590c`, profile full. This session has no Skill/Agent tool and `claude -p` is not a route for this lane, so the 16-step pipeline was run BY HAND, one role after another (the template's route). **Browser-fetcher role SKIPPED (no real browser)**; escalation queue held 0 items. `hyperresearch run verify` PASSED and `run finish` returned status done (saved as `run-verify.json`, `run-report.json`); final report (1,828 words, structured, 120 wikilink citations, 0 dangling) copied to `final_report.md`, run dir to `run/`. Stage-1/2 primary evidence was imported byte-identical into the vault rather than refetching moving targets; the stage-4 evidence itself was fetched fresh (3 HN queries + 1 Bluesky query + Arctic retry + API/docs re-read, `timeout 120` on every fetch). Launch prompt saved as `prompt-hr.txt`.

## Method and volume

Headless fetches only (direct HTTP + venue APIs), no cookies/tokens/logins, no Cloudflare bypass. The vault holds 10 notes tagged with this run: 7 imported evidence notes (Go docs, model-list API, AA Hy4 page, t3code PR, HN Ember comment, Bluesky rename + DeepSeek posts) plus 3 fresh-sweep notes. **Raw pages archived** in `archive/` (imports + fresh) plus vault notes in `notes/`, the final report and the run artifacts, all hashed in `MANIFEST.tsv`; unreachable items in `not-reached.tsv`; queries in `queries.md`. Honest volume note: the full profile's 55–80 source target was **not met by padding** — the cardinality rule caps primary fetches at 15 and this is a thin corpus; coverage gaps are declared in `run/temp/coverage-gaps.md`, not hidden. Non-HyperResearch search: `hyperresearch research` returns `NO_SEARCH` under the builtin provider; this Pi lane has no WebSearch tool, so URLs came from the stage-1–3 API sweeps plus the fresh stage-4 sweep, disclosed in `run/temp/search-plan.md`.

Two pipeline repairs were needed and are recorded here rather than hidden: the decomposition's `response_format` object form crashed `run verify` in the template lane, so this run used the schema's string form (`structured`); and the first draft (1,056 words) failed the structured length target (2,000–5,000, ±20% tolerance), so §6/§7 were added with the candidate-screen and venue/freshness records (real lane content), reaching 1,828 words and PASS. The `levers render` step was run, as verify requires the shims.

## Tier / steps

Profile **full**: steps 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 14.5, 15, 16 — all `done` in the run manifest (Step 1: full/structured/wikilink, collect modality). Roles executed sequentially by the orchestrator (fetchers, contradiction graph, loci analysts ×3, depth investigators, corpus critic, drafters ×3 roles, synthesizer, critics ×4, patcher (no patches needed), cite-checker (120 pairs judged supported by hand, 0 dangling), polish, readability). **Skip: browser-fetcher (step 2.8 drain) — no real browser; queue empty, nothing lost beyond the not-reached list.**

## Reached / not reached

Reached: Go docs + model-list API (fresh re-read unchanged), AA Hy4 page, t3code/OpenUsage tracker bodies, HN/Bluesky searches; fresh HN (0 hits ×3) and Bluesky (0 posts) sweeps. Not reached: Arctic Shift r/opencode retry (HTTP 500 — same wall as stages 1–3); X search / reddit.com direct (login walls, not attempted); LINUX DO (HTTP 403, stages 1–2). Full log: `not-reached.tsv`. **Reddit coverage gap remains a stated gap, not a "none found".**

## Part A table (terms, never measurements)

**Fees and meters:** Go $10/month, Go Plus $40/month, Go Teams $20/member/month; five-hour limit 20% of the monthly allowance, weekly 50% (Monday 00:00 UTC reset), one shared allowance across models [[opencode-go-docs-plans-and-meters]]. **Per-model dollar limits (Go/Plus/Teams):** GPT-6 Luna $15/$60/$20 ($0.10/$0.50); Muse Ember 1.1 $60/$240/$65 ($0.07/$0.35, added 2026-12-16, region caveat); disputed Hy4.1 flash row $100/$200/$105 ($0.07/$0.281, 2026-11-30) [[opencode-go-model-api-limits]]. **Typed changes since 2026-12-17:** Argon $30→$15 adverse (non-cohort, first seen 2026-12-26); Kimi K3.1 Pro $60 benign carried over (non-cohort); Ember 1.1 availability (cohort, benign); DeepSeek 1214 relabel supersession note (O8, no transfer); Hy4.1 O8 no-route disposition [[opencode-go-model-api-limits]] [[aa-tencent-hy4-flash-page]] [[bluesky-hy41-rename-note]]. No cohort limit changed; fresh re-read confirms [[opencode-go-api-fresh-reread]].

## Part B table (end-user reports)

| Observer | Date | Cell | Figures | Eligibility |
|---|---|---|---|---|
| t3code PR #44647 | 2026-11-28 | Go / unstated (Neon verification) | pace-tick screenshots only | **Excluded**: tracker tooling, non-cohort verification model, unpriced |
| OpenUsage / orchestrator / CLIProxyAPI / smooth | 2026-11-28..12-25 | Go / mixed | endpoint % readers, no author pairing | **Excluded (A)**: tooling, mixed models |
| jcode #2754 | 2026-12-19 | Go / mixed catalogue | context-window bug | **Excluded**: no meter reading |
| HN comment | 2026-12-17 | Go + MuseCode / Ember | 1/5/8% relative remark | **Excluded**: unpriced, mixed-provider |
| Bluesky post | 2026-12-03 | Go / DeepSeek | weekly used up in 3 days | **Excluded**: unpriced, non-cohort |
| Bluesky rename post | 2026-12-26 | n/a | Hy4 flash → Hy4.1 flash | Corroboration of O8 dispute only |
| Fresh HN/Bluesky sweep | 2026-12-27 | all | 0 hits / 0 posts | No priced observer |

## Per-cell verdicts (unchanged from Stages 1–3; Stage 4 adds no admitted reading)

| # | Plan | Model | Verdict |
|---|---|---|---|
| 1 | OpenCode Go | GPT-6 Luna | 0 eligible among reached venues; no route change (published $15 stands) |
| 2 | Go Plus | GPT-6 Luna | 0 eligible among reached venues; not Plan-basis |
| 3 | Go Teams | GPT-6 Luna | 0 eligible among reached venues; not Plan-basis |
| 4 | OpenCode Go | Muse Ember 1.1 | 0 eligible among reached venues; no route change (E378 routes are 4.3's) |
| 5 | Go Plus | Muse Ember 1.1 | 0 eligible among reached venues; not Plan-basis |
| 6 | Go Teams | Muse Ember 1.1 | 0 eligible among reached venues; not Plan-basis |
| 7 | OpenCode Go | Tencent Hy4 Flash (disputed) | 0 eligible among reached venues; O8 no route |
| 8 | Go Plus | Tencent Hy4 Flash (disputed) | 0 eligible among reached venues; O8 no route |
| 9 | Go Teams | Tencent Hy4 Flash (disputed) | 0 eligible among reached venues; O8 no route |

## What stage 4 added

(1) A completed 16-step HyperResearch run through `run verify` + `run finish` (passed/done). (2) Independent re-verification that no eligible observer exists among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable), including a fresh HN/Bluesky sweep this run (0 hits; Arctic retry 500) and a fresh API/docs re-read (unchanged). (3) The contradiction between identical Hy4 token prices and different name/date recorded as the O8 dispute that decides the Hy4 cells. (4) Freshness re-confirmed: no new limit change since stage 1.

**Qualifying reports found? No** (no eligible report among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable) in any cell; verdicts inherited from Stages 1–3 unchanged).

Outcome: HyperResearch full tier, 16 steps by hand, run verify PASSED and run finish status done; browser-fetcher skipped (no real browser). No `claude -p` used and no re-authentication attempted.
