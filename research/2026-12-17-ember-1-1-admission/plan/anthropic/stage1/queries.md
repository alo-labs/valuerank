# Stage 1 queries (2026-12-17, plain web search + APIs)

Plain web search is not available as a separate tool in this Pi session; stage 1 therefore used (a) direct fetches of official pages, (b) HN Algolia `search_by_date`, (c) Arctic Shift Reddit search, (d) Bluesky `api.bsky.app` searchPosts, (e) GitHub search via `gh`. Every API query string is logged below; official-page fetches are in `MANIFEST.tsv`.

## HN Algolia (created 2026-11-17..2026-12-17 unless "freshness")
- "Claude Max weekly limit" (2 hits), "Claude Pro usage limit" (9), "Claude Ultra weekly" (9), "Opus 5.5 weekly limit" (6), "Fable 5.2 weekly limit" (0), "Haiku 5.5 usage limit" (0), "Claude Code weekly limit dollars" (0), "Claude subscription limit change December" (0). Archived: `hn-0.json`..`hn-7.json`; items fetched individually (`hn-item-*.json`, 22 unique).
- Freshness (created 2026-11-26..2026-12-17): "Claude Pro Max usage limits change December 2026", "Anthropic Claude plan price change December 2026", "Claude subscription limit increase decrease December 2026", "Claude usage credits expire December 7 2026", "Claude weekly limit change November December 2026", "Anthropic API pricing change December 2026 Fable Opus Haiku" — all 0 hits (`fresh-hn-0..5.json`).

## Arctic Shift (after=2026-11-17, before=2026-12-18)
- r/ClaudeAI × "usage limit" → 100 posts (`arctic-posts-ClaudeAI-1.json`, newest-100 truncated); r/ClaudeAI × "Fable 5.2" → 100 posts (`arctic-posts-ClaudeAI-3.json`).
- All other planned subreddit×term queries (r/ClaudeAI, r/ClaudeCode, r/claude × weekly limit / Opus 5.5 / Haiku 5.5 / API equivalent / per 1% / quota, plus comment searches) failed with HTTP 422 (timeout/query shape) or 429 (rate limit) and are logged in `not-reached.tsv`. Thread-level fetches for 12 candidate posts followed (posts/comments by id; failures in `not-reached.tsv`).

## Bluesky (api.bsky.app, since 2026-11-17)
- "Claude Max weekly limit", "Claude Pro usage", "Opus weekly quota", "Fable weekly limit" (`bsky-0..3.json`); Fable post thread fetched (`bsky-orwamahmoud-fable-thread.json`).

## GitHub (gh search / gh api, public)
- `gh search issues "Claude weekly limit"`; bodies fetched for aadityad12/Holt #35 and manaflow-ai/cmux #70104 (quoted in README; JSON not separately archived — see not-reached note).

Official pages fetched: claude.com/pricing, platform.claude.com API pricing, SemiAnalysis article, support articles 12429409 (usage credits), 15424964 (Fable on plan), 11145838 (usage limits), 12138966 (changelog), 9797557 (best practices), 11647753 (how limits work). URLs, instants, SHA-256 in `MANIFEST.tsv`.
