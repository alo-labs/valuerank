# Stage 1 queries (2026-12-26/27, plain web search + APIs)

Plain web search is not available as a separate tool in this Pi session; stage 1 therefore used (a) direct fetches of official pages, (b) HN Algolia `search_by_date`, (c) Arctic Shift Reddit search (failed, see not-reached), (d) Bluesky `api.bsky.app` searchPosts, (e) GitHub API issue search, (f) tracker homepages (Wokey, AI Coding Daily), V2EX search. Every API query string is logged below; official-page fetches are in `MANIFEST.tsv`. Window: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000); readings dated after 2026-12-27 queued.

## Official pages fetched (raw bytes in archive/, hashes in MANIFEST.tsv)
- https://claude.com/pricing · https://platform.claude.com/docs/en/about-claude/pricing · https://claude.com/changelog · https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan · .../12429409-manage-usage-credits-for-paid-claude-plans · .../11647753-how-do-usage-and-length-limits-work · .../15424964-claude-fable-models-on-your-plan · https://www.anthropic.com/news · https://status.anthropic.com/ · https://support.claude.com/sitemap.xml (5,208 URLs scanned for 5.6/limit/reset slugs).
- Launch-post slug probes: `https://www.anthropic.com/news/claude-opus-5-6` → HTTP 200, canonical title "Introducing Claude Opus 5.6 and Claude Sonnet 5.6" (archived as anthropic-news-opus56-probe1.html); the Sonnet slug returns the same page (anthropic-news-sonnet56-probe1.html); the `introducing-…` variants returned HTTP 404 (not-reached.tsv).

## HN Algolia (created in window)
- "Opus 5.6 weekly limit" (0 hits), "Sonnet 5.6 weekly limit" (0), "Claude Opus 5.6 Pro usage limit" (0), "Claude Sonnet 5.6 Max weekly" (0), "Claude 5.6 plan limit dollars" (0), "Opus 5.6 API equivalent" (2 irrelevant bits). Archived hn-0..hn-5.json.
- Freshness since 2026-12-17: "Claude plan limit change December 2026" (0), "Anthropic Claude price change December 2026" (0), "Claude usage limit reset December 2026" (1 hit: HN comment 50997753, carlsenares, 2026-12-21, restating the holiday 2x + reset). Archived fresh-hn-0..2.json.

## Arctic Shift (Reddit)
- r/ClaudeAI × "Opus 5.6", r/ClaudeAI × "Sonnet 5.6", r/ClaudeCode × "5.6", r/ClaudeAI × "weekly limit" — all HTTP 500 "Technical difficulties"; host now 301-loops to itself. Logged in not-reached.tsv. Reddit coverage via Arctic is therefore absent in stage 1 (retried in stages 2 and 4).

## Bluesky (api.bsky.app searchPosts, since 2026-11-27)
- "Opus 5.6 weekly limit" (3 posts), "Sonnet 5.6 usage" (63), "Claude 5.6 weekly limit dollars" (0), "Claude Pro Opus 5.6" (48). Archived bsky-0..bsky-3.json. No priced meter-tied reading found (see README).

## GitHub (public API search, created in window)
- `"Opus 5.6" weekly limit` (total_count 1722; top hits are routing/docs PRs, no meter reading), `"Sonnet 5.6"` (total_count 33274; eval-registration noise). Archived gh-search-opus56.json, gh-search-sonnet56.json.

## Trackers / forums
- Wokey https://wokey.ai/claude-usage-limits (aggregator; cross-check only). AI Coding Daily homepage (no 5.6 allowance content). V2EX search page (0 "5.6" hits). LINUX DO search → HTTP 403 (not-reached.tsv).
