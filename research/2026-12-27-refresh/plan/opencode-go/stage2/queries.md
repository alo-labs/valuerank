# Stage 2 queries (Claude Deep Research method by hand; three lanes)

Method: `anthropic-skills:deep-research` researcher loop run by hand (no Agent tool in this session — recorded, as in the template's stage 2). Three lanes (official / social / code); archives in `archive/` with `MANIFEST.tsv` hashes. Window 2026-11-27..2026-12-27. Stage 1's Part A terms are taken as given; this stage hunts second observers and screens the GitHub candidates stage 1 reached.

## Social lane
- HN Algolia: "OpenCode Go GPT-6 Luna weekly limit dollars" (0), "Muse Ember OpenCode Go limit" (1 comment hit, harness anecdote), "Hy4 flash OpenCode Go" (3 hits incl. a Dec-17 comment on Ember 1.1 pricing vs Spark — screened below), "OpenCode Go monthly allowance tokens spent" (0). Archived hn2-0..hn2-3.json.
- Bluesky searchPosts: "OpenCode Go GPT-6 Luna limit" (0), "Muse Ember OpenCode Go weekly" (0), "OpenCode Go monthly limit percent dollars" (0), "Hy4.1 flash OpenCode Go" (1 post, 2026-12-26: model-id rename note — corroborates the O8 naming dispute). Archived bsky2-0..bsky2-3.json.
- Arctic Shift retries: r/opencode × "OpenCode Go" (HTTP 500). LINUX DO retry (HTTP 403). Logged in not-reached.tsv. Reddit still unreachable.

## Code lane (GitHub API, public)
- Searches: `"GPT-6 Luna" "OpenCode Go" created:2026-11-27..2026-12-27` (total 2837), `"Muse Ember" "OpenCode" created:...` (total 8677), `"monthly_usage" OR "go limit" opencode created:...` (total 428659). Top hits screened; no priced single-model Go reading among them. Archived gh2-luna.json, gh2-ember.json, gh2-sst.json.
- Full bodies opened for the six strongest stage-1 candidates: pingdotgg/t3code#44647 (Go monthly pace tick), jabreeflor/OpenUsage#5 (live Go limits display), OrchestratorInc/agent-orchestrator#11076 (Usage → Limits adapter), esauvisky/CLIProxyAPI-OpenCode-Go-Plugin#6 (account usage fetch), fursonek/smooth#114 (AI limits reader), 1jehuang/jcode#2754 (context-window catalogue bug). Archived gh-*.json. All six are tracker/catalogue tooling — see README screens.
- sst/opencode releases (stage1/archive/gh-sst-releases.json, 30 releases 2026-12-09..26) scanned for Go-limit/allowance/`monthly_usage` mentions: no release body announces a Go limit, price or allowance change. The Go limits live server-side in the model-list API (stage 1), not in client releases.

## Official lane
- No new official fetch in stage 2: stage 1's fresh docs/API re-read stands (docs.md byte-identical to the 2026-12-26 freshness read; API identical except `created` epochs). Stage 4 re-reads the API once more as its gap-fetch.
