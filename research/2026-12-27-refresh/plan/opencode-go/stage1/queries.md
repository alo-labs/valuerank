# Stage 1 queries (2026-12-27, plain web search + APIs)

Plain web search tool was not available in this Pi session; stage 1 therefore used (a) direct fetches of official pages, (b) Bing HTML search, (c) HN Algolia `search_by_date`, (d) Bluesky `api.bsky.app` searchPosts, (e) GitHub API issue search, (f) Arctic Shift attempts (failed), LINUX DO attempt (403). Every query string is logged below; official-page fetches are in `MANIFEST.tsv`. Window: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000); readings dated after 2026-12-27 queued.

## Official pages fetched (raw bytes in archive/, hashes in MANIFEST.tsv)
- https://opencode.ai/docs/console/go/ · https://opencode.ai/docs/console/go.md · https://opencode.ai/inference/go/v1/models (model list API, `go.monthly_usage`)
- https://artificialanalysis.ai/models/tencent-hy4-flash (AA page for the cohort model whose OpenCode Go row is disputed, O8)

## Bing (plain web search stand-in)
- "OpenCode Go usage limit percent dollars tokens" (bing-opencode-go-usage.html)
- "\"OpenCode Go\" \"GPT-6 Luna\" limit" (bing-opencode-go-luna.html)
- "\"OpenCode Go\" Muse Ember weekly limit" (bing-opencode-go-ember.html)
Bing top results were generic; no finding rests on Bing (same limitation as the freshness lane).

## HN Algolia (created in window)
- "OpenCode Go weekly limit" (3 hits: Show HN server posts), "OpenCode Go usage limit dollars" (0), "opencode-go GPT-6 Luna" (0), "OpenCode Go Muse Ember" (3 comment hits), "OpenCode Go allowance percent tokens" (0). Archived hn-0..hn-4.json. No priced meter-tied reading.

## Bluesky (api.bsky.app searchPosts, since 2026-11-27)
- "OpenCode Go weekly limit" (1 post: DeepSeek weekly exhaustion anecdote, unpriced, non-cohort model), "opencode-go usage percent tokens" (0), "GPT-6 Luna OpenCode Go" (0). Archived bsky-0..bsky-2.json.

## GitHub (public API search, created in window)
- `"OpenCode Go" limit created:2026-11-27..2026-12-27` (total 17710; top hits are usage-tracker tools), `"OpenCode Go" weekly created:2026-11-27..2026-12-27` (total 2580). Archived gh-opencode-go-limit.json, gh-opencode-go-weekly.json.
- `repo:sst/opencode "OpenCode Go" created:...` → HTTP 422 (not-reached.tsv; qualifier syntax rejected).
- https://api.github.com/repos/sst/opencode/releases?per_page=30 (gh-sst-releases.json; release bodies scanned for Go-limit mentions in stage 2).

## Arctic Shift (Reddit) / LINUX DO
- r/opencode × "OpenCode Go" and r/ClaudeAI × "OpenCode Go" → HTTP 500 both. LINUX DO search → HTTP 403. Logged in not-reached.tsv. reddit.com direct not attempted (no login/bypass).
