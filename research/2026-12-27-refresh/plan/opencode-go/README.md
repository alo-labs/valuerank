# OpenCode Go four-stage plan-allowance search (WBS 4.1, E375) — 2026-12-27

Owed O222 four-stage search for **OpenCode Go** (provider label "OpenCode Go (O198)"), as-of **2026-12-27**. Window for end-user reports: **2026-11-27..2026-12-27** (later readings queued). Owned folder only; `data/` untouched (registry read-only). Machine records: `reports.json`, `search-log-entry.json`. Stages: `stage1/` (plain web search), `stage2/` (Claude Deep Research by hand), `stage3/` (Silver Bullet deep), `stage4/` (HyperResearch 16-step by hand). Checker: `check_deliverables.py`.

**Headline: 0 eligible end-user reports in every cell among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable in every stage, see `not-reached.tsv`; absence there is not established); no route changes from reports.** OpenCode Go's basis is published per-model dollar limits (O198 Part A terms), not measurements. Part A found (since 2026-12-17): Argon's limit halved (adverse, non-cohort), Ember 1.1 added at $60 (2026-12-16, cohort), DeepSeek relabelled to 1214 (supersession note), Kimi's $60 carried over (benign, non-cohort), and the **Hy4.1-flash O8 disposition (no route)**. No cohort model's dollar limit changed since 2026-12-17.

## Cohort mapping (41 ids → OpenCode Go)

Cohort (`aa/cohort.json`, 41 configurations) intersected with the archived Go model-list API (`plan/freshness/archive/opencode-go-v1-models.json`, SHA-256 `9dc48a5eecb8b390812eeb168187479278c040de25feb2f22d3025a8fbc810cd`, fetched 2026-12-26; re-read 2026-12-27 in stage 1, SHA-256 `62f9857bc2f6e828ff1b4ef13f4f74d916e43e342e64b6b6372048bbe8ae1aff`):

| Cohort model | Go API id | Go / Go Plus / Go Teams monthly $ | Token $/1M in/out (cache-read) | Registry Go route today |
|---|---|---|---|---|
| GPT-6 Luna (`gpt-6-luna`; cohort efforts low/medium/high) | `gpt-6-luna` | **$15 / $60 / $20** | $0.10 / $0.50 ($0.01) | 5 routes at $15, 1.5×, captured 2026-11-11 — **confirmed unchanged** |
| Muse Ember 1.1 (`muse-ember-1-1`, `-high/-xhigh`) | `muse-ember-1.1` (added 2026-12-16) | **$60 / $240 / $65** | $0.07 / $0.35 ($0.002) | **none** — E378 proposes 3 routes (4.3) |
| Tencent Hy4 Flash (`tencent-hy4-flash`) | `hy4-flash` = **"Hy4.1 flash"** (2026-11-30) | $100 / $200 / $105 | $0.07 / $0.281 ($0.003) | **none — O8 disposition (below)** |

All other 41-3-3-1 = 34 cohort configurations (Claude Opus/Sonnet 5.6, Fable 5.2, GPT-6.1/6.2/6.3 Sol/Astra/Terra, Gemini 4 Neon) have no Go API row. Plans: **OpenCode Go $10/month, Go Plus $40/month, Go Teams $20/member/month** (docs.md). Meters: 5-hour = 20% of monthly allowance, weekly = 50% (Monday 00:00 UTC reset), one shared allowance across models. Efforts pool (O87), so cells are per model-family × plan = **9 cells**.

### Hy4.1-flash disposition (O8) — recorded per brief

The archived API's `hy4-flash` row is named **"Hy4.1 flash"**, released **2026-11-30**, with token prices ($0.07/$0.281) identical to AA's Tencent Hy4 Flash of 2026-11-16. Name and date indicate a different version, so **it gets no route (O8)** and is not credited as serving cohort `tencent-hy4-flash`. An independent Bluesky post (2026-12-26, `stage2/archive/bsky2-3.json`) records the rename "Hy4 flash → Hy4.1 flash". Alternative (owner's): an E378-style `provider_dollar_limit` route at $100/10.0×. Part B searched the disputed cells under protest; 0 eligible reports among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable) either way.

## Part A — changes since 2026-12-17 (typed records in `reports.json` only)

E375 scoping (provider `OpenCode`; `applies()` narrows only by `modelIds`): Argon `plans: [OpenCode Go]`, `modelIds: [gemini-4-argon]`; Kimi `modelIds: [kimi-k3-1-pro]`; Ember `modelIds: [muse-ember-1-1]`. The DeepSeek and Hy4.1 records are notes/disposition-only and must not be added to `partitionSplits` in 4.3. The Plus/Teams figures in the rows below are recorded for completeness only (not Plan-basis, O203).

| Date | Plans | Type / direction | Change | Archived source (SHA-256) |
|---|---|---|---|---|
| 2026-12-26 (first seen; undated) | Go/Plus/Teams | limit, **adverse** (non-cohort) | Gemini 4 Argon $30→$15 (Plus $120→$60, Teams $35→$20); price now $4/$20 | freshness API `9dc48a5e…`; stage1 API `62f9857b…` |
| 2026-12-26 (first seen; logged 2026-11-26) | Go/Plus/Teams | limit, benign (non-cohort) | Kimi K3.1 Pro $15→$60 (Plus $120, Teams $65) — registry route still $15 | stage1 API `62f9857b…` |
| 2026-12-16 | Go/Plus/Teams | availability, benign (cohort) | Muse Ember 1.1 added $60/$240/$65 (flag-only, O105); `limited_regions` (Meta Geographic Use Policy) | stage1 API + docs.md `bade7986…` |
| 2026-12-14 | Go/Plus/Teams | relabel, notes-only supersession (non-cohort; direction `unclear`, not a partitionSplit) | DeepSeek V4.1 Flash → "…1214" at same $100; 1017 gone; +1214 Fast $20 (2026-12-15) | stage1 API `62f9857b…` |
| 2026-11-30 | Go/Plus/Teams | availability, **disputed** (cohort-adjacent; disposition-only, direction `unclear`, not a partitionSplit) | Hy4.1 flash row $100/$200/$105 — **no route (O8)** | stage1 API; AA page `1fec3984…`; Bluesky rename `7689b67d…` |
| unchanged | all | — | GPT-6 Luna $15/$60/$20 and every other row stable across 2026-11-26 / 12-26 / 12-27 reads (stage-4 re-read: 42/42 rows identical except `created`); fees $10/$40/$20 and 20%/50% windows unchanged; sst/opencode releases announce no Go-limit change (limits are server-side API values) | stage4 fresh API `2a2e7ba9…`, docs `bade7986…` |

Registry-vs-API gaps for 4.3/E375 (this lane edits nothing in `data/`): Argon route $30 stale → $15; Kimi route $15 stale → $60; DeepSeek-1017 route superseded; Haiku ×5 / GPT-6 Luna ×5 / MiMo-V2.6-Pro $15 confirmed (re-capture); Ember Go routes absent (E378).

## Part B — per-cell verdict table (eligible reports, O86 pair test, verdict)

Eligible = dated in-window, one named cohort model × one named Go tier, meter tied to API-priced dollars/tokens same span, archived SHA-256 (O165). Five-hour never converts (O80/O82); weekly→monthly ×52/12; concordant iff largest lower ≤ 1.20 × smallest upper (O86); efforts pool (O87); reset-spanning excluded (O112); post-limit-change readings sit in a new partition (O83/O84). **No eligible report exists in any cell among reached venues, so O86 is n/a throughout and no global-reset question arises** (no reset was found). Only the Argon and Kimi limit records would partition readings, and only for those non-cohort models; Ember availability does not split (O105 flag-only), and the DeepSeek and Hy4.1 records are notes/disposition only, not partitionSplits. There are no readings to partition.

| Cell | Eligible reports (among reached venues; Reddit/X/LINUX DO unreachable) | O86 pair test | Verdict |
|---|---|---|---|
| Go × GPT-6 Luna | 0 | n/a | No report-based change; published $15/1.5× routes stand (E375 re-capture) |
| Go Plus × GPT-6 Luna | 0 | n/a | No report; $60 term recorded; not Plan-basis |
| Go Teams × GPT-6 Luna | 0 | n/a | No report; $20 term recorded; not Plan-basis |
| Go × Muse Ember 1.1 | 0 | n/a | No report; $60 term → E378 routes in 4.3 |
| Go Plus × Muse Ember 1.1 | 0 | n/a | No report; $240 term; not Plan-basis |
| Go Teams × Muse Ember 1.1 | 0 | n/a | No report; $65 term; not Plan-basis |
| Go × Tencent Hy4 Flash (disputed) | 0 | n/a | No report; O8 no route (alternative E378-style) |
| Go Plus × Tencent Hy4 Flash (disputed) | 0 | n/a | No report; O8 no route |
| Go Teams × Tencent Hy4 Flash (disputed) | 0 | n/a | No report; O8 no route |

Screened-out candidates (full records in `reports.json` → `excludedCandidates`, each archived + hashed): t3code #44647 pace-tick PR (tracker tooling, Neon verification, unpriced); OpenUsage/agent-orchestrator/CLIProxyAPI/smooth endpoint readers (tooling, mixed); jcode #2754 catalogue bug (no meter); HN 2026-12-17 Ember relative-pricing remark (unpriced, Go+MuseCode mixed); Bluesky 2026-12-03 DeepSeek weekly anecdote (unpriced, non-cohort); Bluesky 2026-12-26 Hy4.1 rename (announcement). Provider-published quotas never counted as measurements.

## Stages (all four completed; each fed the previous)

1. **Plain web search** (`stage1/`): fresh docs/API/AA fetches + Bing/HN/Bluesky/GitHub sweeps → Part A table established; 0 eligible among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable). (No WebSearch tool in this Pi session — disclosed substitution, template route.)
2. **Claude Deep Research by hand** (`stage2/`): three lanes; six GitHub candidates opened and screened; sst/opencode releases scanned (no Go-limit announcement); Hy4.1 rename corroborated; 0 eligible among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable).
3. **Silver Bullet Deep Research (deep)** (`stage3/`): 6 sources, 11 quotes verified (10/11 raw-exact; the Bluesky rename quote is JSON-escaped in the raw bytes and matches the parsed post text, see `stage3/README.md`), 11 claims supported 11/11, `validate_report` PASSED (1 warning); triangulates 1–2; 0 eligible among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable).
4. **HyperResearch 16-step by hand** (`stage4/`): full-tier run `plan-allowance-opencode-go-16590c`, verify PASSED + finish done, browser-fetcher skipped (no real browser); fresh sweeps 0 hits, Arctic retry HTTP 500, fresh API re-read unchanged; 0 eligible among reached venues (Reddit via Arctic Shift HTTP 500, X, LINUX DO HTTP 403 unreachable). No `claude -p`, no logins.

Unreachable in all stages, so every zero verdict above is bounded to reached venues (attempt instants in each stage's `not-reached.tsv`; stage 3 re-lists the stage-2 retries and carries no new attempt): Arctic Shift Reddit (HTTP 500), LINUX DO (403), X search (no tool), reddit.com direct (not attempted). `searchedOn` = **2026-12-27** (UTC day the last query ran).

## Acceptance

```
python3 -I research/2026-12-27-refresh/plan/opencode-go/check_deliverables.py
```
(its output is recorded in the lane report; every cited figure traces to an archived file whose SHA-256 matches its MANIFEST row — stage 1: 18 rows, stage 2: 17 rows, stage 3: 6 rows, stage 4: 53 rows (94 manifest rows total across stages 1-4)).
