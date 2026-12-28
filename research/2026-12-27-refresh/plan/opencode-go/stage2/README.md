# Stage 2: Claude's Deep Research — OpenCode Go (2026-12-27)

Method: `anthropic-skills:deep-research` researcher loop run by hand (no Agent tool in this session — recorded, as in the template's stage 2). Three lanes (official / social / code); archives in `archive/` with `MANIFEST.tsv` hashes. Queries in `queries.md`. Stage 1's Part A terms are taken as given; this stage opens the candidates stage 1 reached and screens each against the brief's report definition (one named cohort model × one named Go tier, meter tied to API-priced dollars/tokens same span, dated in window, archived).

Volume: HN 4 targeted queries (5 hits, none priced); Bluesky 4 queries (1 post, a rename note); GitHub searches 2837 / 8677 / 428659 totals with the 6 strongest candidates opened in full; sst/opencode 30 release bodies scanned (no Go-limit announcement); Arctic retry HTTP 500, LINUX DO 403.

## Candidates screened (stage 2)

| # | Observer (venue) | Plan / model | Span | Figures | Disposition |
|---|---|---|---|---|---|
| 1 | t3code #44647 (pingdotgg) | OpenCode Go (own subscription) / unstated, verified with Gemini 4 Neon | 2026-11-28 | Monthly pace-tick fix; verification screenshots only, no meter % tied to dollars | **Not a report**: tooling fix, model mix/verification model non-cohort, no priced pairing. Corroborates only that Go/Go Plus/Go Teams share the monthly meter shape. |
| 2 | OpenUsage #5, agent-orchestrator #11076, CLIProxyAPI plugin #6, smooth #114 | OpenCode Go / mixed | 2026-11-28..12-25 | Readers of the documented usage endpoint (5-hour/weekly/monthly % + reset times); no observer's own %→$ pairing | **Not reports (A)**: third-party tracker tooling. They confirm the meter exists and is readable; none states its author's spend for one cohort model. |
| 3 | jcode #2754 (1jehuang) | OpenCode Go via `openai-compatible:opencode-go` / mixed catalogue | 2026-12-19 | Context-window parsing bug (200k fallback vs catalogue `limit.context`) | **Not a report**: catalogue bug, no meter reading. Useful only as evidence the catalogue API is the live source. |
| 4 | HN comment 2026-12-17 (hn2-2) | OpenCode Go + MuseCode Everyday / Muse Ember 1.1 vs Spark 1.3 | 2026-12-17 | "priced at 1/5/8% of the standard Muse Spark 1.3 cached-read/input/output pricing"; "unlimited Muse Ember this month" | **Not a report**: relative-price remark + "unlimited" anecdote, no meter %, no dollars/tokens, two providers mixed. Corroborates Ember 1.1's cheap Go row only. |
| 5 | Bluesky 2026-12-03 (stage1 bsky-0) | OpenCode Go / DeepSeek | 2026-12-03 | Weekly limit used up in 3 days | **Not a report**: unpriced, non-cohort model. |
| 6 | Bluesky 2026-12-26 (bsky2-3) | n/a (announcement) | 2026-12-26 | "opencode-go/hy4-flash: "Hy4 flash" → "Hy4.1 flash"" | **Corroboration of the O8 dispute**: an independent observer records the rename to Hy4.1. Not a measurement. |

## Per-cell verdicts (stage 2, cumulative with stage 1)
All nine cells (GPT-6 Luna, Muse Ember 1.1, disputed Hy4.1/Tencent Hy4 Flash × Go, Go Plus, Go Teams): **0 eligible reports among reached venues** (Reddit/X/LINUX DO unreachable; see `not-reached.tsv`). Every reached candidate is tracker tooling, an unpriced anecdote, a mixed-provider remark, or a non-cohort model. No second observer exists to screen for concordance (O86 n/a everywhere).

Outcome line: Stage 2 (Deep Research method) found no new limit/price change beyond stage 1's Part A table (sst/opencode releases carry no Go-limit announcement; limits are server-side API values), corroborated the Hy4.1 rename dispute from an independent post, and found no eligible end-user report among reached venues (Reddit/X/LINUX DO unreachable) in any cell. Ladder continues to stages 3–4 as briefed (all four stages run regardless).
