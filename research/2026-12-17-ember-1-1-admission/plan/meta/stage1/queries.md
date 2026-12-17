# Stage 1 queries (2026-12-17, Meta lane)

Plain web/API search (this environment has no WebSearch tool; curl against public APIs and fetches are the equivalent, as in prior staged runs). All fetches 2026-12-17T05:05Z-05:09Z. Window: readings 2026-10-02..2026-12-17 (freshness since 2026-11-26); readings dated after 2026-12-17 queued.

## Official / tracker fetches
1. https://dev.meta.ai/docs/muse-code/subscriptions
2. https://dev.meta.ai/docs/pricing-rate-limits
3. https://dev.meta.ai/docs/muse-ember
4. https://dev.meta.ai/resources/blog/build-with-muse-ember-1-1
5. https://dev.meta.ai/resources/blog/build-with-muse-ember
6. https://aiusagelimits.com/meta-muse-usage-limits/
7. https://musecodes.io/pricing/
8. https://enjoy.dev/blog/muse-code-usage-limit/

## Hacker News Algolia (search_by_date, after 2026-10-02, 50/query)
9. `muse code ember` (47 hits)
10. `muse ember 1.1` (13 hits)
11. `muse code weekly` (10 hits)
12. `muse code limit` (50 hits)
13. `muse usage ember` (4 hits)

## GitHub issue search (per_page=30)
14. `muse code ember weekly` (472 total)
15. `muse usage weekly percent` (760 total)
16. `"muse-ember-1.1" usage` (2441 total)
17. `"muse usage" "used_percent"` (see gh-search-muse-usage-json.json)
18. `repo:NavHur/slopsubs created:2026-12-12..2026-12-17` (30 total; no new gauge reading)
GitHub API: NavHur/slopsubs pulls 172 + 84, commits (latest 2026-12-17), raw research/plans.md at main.

## Bluesky (api.bsky.app searchPosts, 2026-10-02..2026-12-18)
19. `muse code ember` (50 posts)
20. `muse-ember-1.1 weekly` (1 post)
21. `muse code usage` (35 posts)

## Reddit mirrors (attempted, not reached)
22. PullPush submissions+comments x4 queries — HTTP 403 Cloudflare (not bypassed).
23. Arctic Shift posts x8 (MetaAI/LocalLLaMA/MuseAgent/singularity × ember/muse code) — HTTP 429 (retried singly, still 429). Prior 2026-12-12 Arctic archives in research/2026-12-12-muse-code-four-stage/stage1/archive are the Reddit record to 2026-12-12; 2026-12-13..17 Reddit is a stated gap (Stages 2-4 try again).

## Freshness (O167, since 2026-11-26)
Queries 1-8 + 14-18 re-read Meta's subscription, pricing and model pages and trackers for limit/price/metering/availability changes. See README Part A.
