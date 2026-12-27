# Stage 2 queries (Claude Deep Research method by hand; three lanes)

Method: `anthropic-skills:deep-research` researcher loop run by hand (no Agent tool in this session — recorded, as in the template's stage 2). Three lanes (official / social / code); archives in `archive/` with `MANIFEST.tsv` hashes. Window 2026-11-27..2026-12-27.

## Official lane
- Launch post re-fetch: https://www.anthropic.com/news/claude-opus-5-6 (anthropic-news-opus56-launch.html).
- "Models, usage and limits in Claude Code" https://support.claude.com/en/articles/14552983 (anthropic-models-on-your-plan.html) — generic guidance, no 5.6-specific plan table.
- "What is a limit reset?" https://support.claude.com/en/articles/17007452 (anthropic-limit-reset.html) — does **not** mention the Dec-21 banked reset or holiday promotion (0 hits for December/banked/holiday).
- "Holiday 2026 usage promotion" https://support.claude.com/en/articles/19096155 (anthropic-holiday-promo-19096155.html, fetched after the GitHub reporter cited it) — the dedicated promotion terms page.

## Social lane
- HN Algolia: "Opus 5.6 weekly limit API dollars" (0), "Sonnet 5.6 Pro weekly usage" (0), "Claude 5.6 Max weekly tokens cost" (0), "Opus 5.6 usage limit percent" (0). Archived hn2-0..hn2-3.json.
- Bluesky searchPosts: "Opus 5.6 weekly limit dollars tokens" (0), "Sonnet 5.6 weekly usage percent" (0), "Claude Max 5.6 weekly limit" (1 post, restatement), "5.6 tokens weekly limit Claude Code" (0). Archived bsky2-0..bsky2-3.json.
- Arctic Shift retries: r/ClaudeAI × "Opus 5.6" (HTTP 500), r/ClaudeCode × "Sonnet 5.6 weekly" (HTTP 301 loop), author history Apprehensive_Sky5123 (HTTP 301 loop). Logged in not-reached.tsv. Reddit still unreachable.

## Code lane (GitHub API, anthropics/claude-code)
- `"Opus 5.6"` created 2026-12-21..27 (total 203), `"Sonnet 5.6" limit` (total 7), `weekly limit` created 2026-12-21..27 (total 18). Archived gh-cc-opus56.json, gh-cc-sonnet56-limit.json, gh-cc-weekly-56.json.
- Full bodies fetched for the three meter-tied candidates: #119769 (holiday-promo weekly-meter measurement, mixed models), #119994 (stale meter after upgrade + free reset used), #119229 (Ultra meter anomaly, priced transcript method). Archived gh-cc-issue-119769.json, gh-cc-issue-119994.json, gh-cc-issue-119229.json.
