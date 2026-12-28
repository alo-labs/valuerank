# Stage 1 queries (2026-12-27, plain web search + APIs)

Plain web search tool was not available in this session; stage 1 therefore used (a) direct fetches of official pages, (b) HN Algolia `search_by_date`, (c) Arctic Shift Reddit search (failed, see not-reached), (d) Bluesky `api.bsky.app` searchPosts, (e) GitHub API issue search, (f) tracker homepages (Wokey, AI Coding Daily), V2EX search. Every API query string is logged below; official-page fetches are in `MANIFEST.tsv`. Window: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000); readings dated after 2026-12-27 queued.

## Official pages fetched (raw bytes in archive/, hashes in MANIFEST.tsv)
- https://claude.com/pricing · https://platform.claude.com/docs/en/about-claude/pricing · https://claude.com/changelog · https://support.claude.com/en/articles/11145838-use-claude-code-with-your-pro-max-or-ultra-plan · .../12429409-manage-usage-credits-for-paid-claude-plans · .../11647753-how-do-usage-and-length-limits-work · .../15424964-claude-fable-models-on-your-plan · .../17007452-what-is-a-limit-reset · .../19096155-holiday-2026-usage-promotion · .../14552983-models-usage-and-limits-in-claude-code · https://www.anthropic.com/news · https://status.anthropic.com/ · https://support.claude.com/sitemap.xml (scanned for fable/haiku/limit/reset/launch/offer slugs).
- `anthropic-fable-launch-offers.html` first probed at a guessed URL (articles/15980113-...) → HTTP 404 (not-reached.tsv), then fetched at the sitemap URL articles/17506494-claude-fable-5-2-launch-offers (HTTP 200).
- `anthropic-news-index-archive.json` (https://www.anthropic.com/news/index.json) → HTTP 404 (not-reached.tsv).

## HN Algolia (created in window)
- "Fable 5.2 weekly limit" (1 hit, noise), "Haiku 5.5 weekly limit" (0), "Claude Fable 5.2 Pro usage limit" (0), "Claude Haiku 5.5 Max weekly" (0), "Claude Fable plan limit dollars" (1 hit, noise), "Haiku 5.5 API equivalent weekly" (0). Archived hn-0..hn-5.json.
- Freshness since 2026-12-17: "Claude Fable 5.2 limit change December 2026" (0), "Claude Haiku 5.5 price change December 2026" (0), "Claude Fable Haiku availability plan December 2026" (0). Archived fresh-hn-0..2.json.

## Arctic Shift (Reddit)
- r/ClaudeAI × "Fable 5.2", r/ClaudeAI × "Haiku 5.5", r/ClaudeCode × "Fable weekly", r/ClaudeAI × "weekly limit" — HTTP 500 (×3) / HTTP 301 loop (×1). Logged in not-reached.tsv with attempt instants. Reddit coverage via Arctic is therefore absent in stage 1 (retried in stages 2 and 4).

## Bluesky (api.bsky.app searchPosts, since 2026-11-27)
- "Fable 5.2 weekly limit" (2 posts: orwamahmoud's carried reading + a Fable-reset explainer), "Haiku 5.5 usage limit" (0), "Claude Fable weekly limit dollars" (0), "Claude Pro Fable 5.2 usage" (5 posts, news). Archived bsky-0..bsky-3.json.

## GitHub (public API search, created in window)
- `"Fable 5.2" weekly limit` (total_count 1,200; meter-tied candidates screened in README), `"Haiku 5.5"` (total_count 54,839; first fetch HTTP 403 rate-limit, retry HTTP 200 — top hits are model-swap PRs, no meter reading). Archived gh-search-fable52.json, gh-search-haiku55.json.

## Trackers / forums
- Wokey https://wokey.ai/claude-usage-limits (aggregator; cross-check only). AI Coding Daily homepage (no Fable/Haiku allowance content). V2EX search page (0 relevant hits). LINUX DO search → HTTP 403 (not-reached.tsv).
