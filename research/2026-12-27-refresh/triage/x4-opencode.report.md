## WBS 4.1 OpenCode Go (E375) — complete, 4/4 stages

**Owned folder only:** `research/2026-12-27-refresh/plan/opencode-go/` (`README.md`, `reports.json`, `search-log-entry.json`, `check_deliverables.py`, `stage1–4/` with `archive/`+`MANIFEST.tsv`+`queries.md`/`README.md`, stage3 Silver-Bullet artifacts, stage4 HyperResearch vault/run). No `data/` edits (`git diff data/plan_cost_routes.json` empty); no commits.

**Mapping (41 cohort ids → Go API):** GPT-6 Luna efforts → `gpt-6-luna` ($15/$60/$20); Muse Ember 1.1 efforts → `muse-ember-1.1` ($60/$240/$65, added 2026-12-16); Tencent Hy4 Flash → disputed `hy4-flash` row. Plans: Go $10, Go Plus $40, Go Teams $20/member. Cells = 3 plans × 3 families (efforts pooled, O87) = **9**.

### Verdict table (Part B, window 2026-11-27..2026-12-27)

| Cell | Eligible | O86 | Verdict |
|---|---|---|---|
| Go × GPT-6 Luna | 0 | n/a | No change; published $15/1.5× routes confirmed |
| Go Plus × GPT-6 Luna | 0 | n/a | No report; $60 term; not Plan-basis |
| Go Teams × GPT-6 Luna | 0 | n/a | No report; $20 term; not Plan-basis |
| Go × Muse Ember 1.1 | 0 | n/a | No report; $60 term → E378 in 4.3 |
| Go Plus × Muse Ember 1.1 | 0 | n/a | No report; $240; not Plan-basis |
| Go Teams × Muse Ember 1.1 | 0 | n/a | No report; $65; not Plan-basis |
| Go × Tencent Hy4 Flash (disputed) | 0 | n/a | **O8: no route** (see below) |
| Go Plus × Tencent Hy4 Flash (disputed) | 0 | n/a | O8: no route |
| Go Teams × Tencent Hy4 Flash (disputed) | 0 | n/a | O8: no route |

Screened out (archived+hashed in `reports.json`): t3code #44647, OpenUsage/agent-orchestrator/CLIProxyAPI/smooth tracker readers, jcode #2754, HN 2026-12-17 Ember remark, Bluesky DeepSeek anecdote, Bluesky Hy4.1 rename note. Published quotas never counted as measurements; no O112 reset question arises (none found, none eligible).

### Part A change-record proposals (`reports.json` only)

1. `opencode-go-gemini-4-argon-limit-15` — limit, **adverse**, non-cohort, 2026-12-26 first-seen: $30→$15 ($120→$60 Plus, $35→$20 Teams). Source freshness API `9dc48a5e…810cd`.
2. `opencode-go-kimi-k3-1-pro-limit-60` — limit, benign, non-cohort, 2026-12-26: $15→$60 carried over (logged 2026-11-26, never applied).
3. `opencode-go-muse-ember-1-1-availability-2026-12-16` — availability, benign, cohort: $60/$240/$65, region caveat.
4. `opencode-go-deepseek-flash-1214-relabel` — availability/supersession, 2026-12-14: 1214 at same $100; 1017 route superseded, no O8 transfer.
5. `opencode-go-hy41-flash-o8-disposition` — **disputed, no route**: API `hy4-flash` = “Hy4.1 flash”, 2026-11-30, $100/$200/$105, prices identical to AA Tencent Hy4 Flash but name/date indicate a different version (O8); corroborated by Bluesky rename post. Alternative: E378-style route if owner credits it.

No cohort limit changed since 2026-12-17 (three API reads agree; stage-4 re-read 42/42 rows identical except `created` epochs). Registry gaps flagged for 4.3/E375: Argon $30 stale, Kimi $15 stale, DeepSeek-1017 superseded, Luna/Haiku/MiMo $15 confirmed, Ember routes absent.

### TDD evidence

- **Red:** `python3 -I research/2026-12-27-refresh/plan/opencode-go/check_deliverables.py` → exit 1, 20 structural + 2 substantive FAILs (all deliverables missing).
- **Green:** same command → exit 0, `structural failures: 0; substantive failures: 0` (94 MANIFEST rows verified; 9 cells; targetedCells, no `freshnessCheck` key, providers/plans/models; stage-4 verify passed).

### Stages / deviations

All four O222 stages **completed** in order, each fed the previous: 1 plain web, 2 Claude Deep Research by hand, 3 Silver Bullet deep (11/11 quotes, 11/11 claims, validate PASSED 1 warning), 4 HyperResearch 16-step by hand (`plan-allowance-opencode-go-16590c`, verify PASSED, finish done, 1,828 words). Deviations (honest, template route): no WebSearch/Skill/Agent tool in this Pi session (HTTP/API fetches stand in, disclosed); no `claude -p`; browser-fetcher skipped (no real browser). **Could not reach:** Arctic Shift Reddit (HTTP 500 all stages incl. retries), LINUX DO (403), X search (unavailable) — logged with instants in each `not-reached.tsv`; `searchedOn=2026-12-27`.

### Open questions for Orchestrator

1. Hy4.1: confirm O8 no-route vs E378-style $100 route (owner decision; recorded in README/reports).
2. Go Plus/Go Teams cells included per brief (3 plans) though not Plan-basis (O203) — confirm cell coding for 4.3.
3. E375 applications (Argon/Kimi route updates, re-captures, Ember routes) remain 4.3's; this lane only proposed records.

<!-- tool calls: {"ctx_ls": 1, "bash": 61, "write": 21} -->
