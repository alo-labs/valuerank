# Stage 2 queries (2026-12-27, Claude's Deep Research method by hand)

Method: `anthropic-skills:deep-research` researcher loop run by hand (no Agent tool in this session — recorded, as in the templates' stage 2). Three lanes (official / social / code); archives in `archive/` with `MANIFEST.tsv` hashes. Stage 1's Part A terms are taken as given; this stage hunts second observers and screens candidates against the window and the 2026-12-21 partition split.

## Official lane
- article 15424964 (Fable on plan) and article 19096155 (Holiday 2026 promotion) re-fetched fresh (byte-identical sizes to stage 1).
- SemiAnalysis article https://newsletter.semianalysis.com/p/anthropic-subscriptions-offer-5x (O130 re-read): dated Oct 05, 2026; body figures $2,485 (Fable 5.1 on the $200 ANT plan) and $2,897 (Astra) unchanged; no Fable 5.2 / Haiku 5.5 model added after selection.

## Social lane
- HN Algolia (window): "Fable 5.2 weekly limit API dollars" (0), "Haiku 5.5 Pro weekly usage" (0), "Claude Fable Max weekly tokens cost" (1 hit: a mixed subscription comparison, no measurement), "Haiku 5.5 usage limit percent dollars" (0). Archived hn2-0..hn2-3.json.
- Bluesky searchPosts (since 2026-11-27): "Fable 5.2 weekly limit dollars tokens" (0), "Haiku 5.5 weekly usage percent" (0), "Claude Max Fable weekly allowance tokens" (0), "Fable tokens weekly limit Claude Code" (0). Archived bsky2-0..bsky2-3.json.
- Arctic Shift retries: r/ClaudeAI × "Fable 5.2" (HTTP 500), r/ClaudeCode × "Haiku 5.5 weekly" (HTTP 500), author Apprehensive_Sky5123 (HTTP 301 loop). Logged in not-reached.tsv.

## Code lane
- GitHub API issue searches in anthropics/claude-code (created 2026-11-27..2026-12-27): `"Fable 5.2"` (total_count 129), `"Haiku 5.5" limit` (19), `weekly limit Fable` (63). Archived gh-cc-fable52.json, gh-cc-haiku55-limit.json, gh-cc-weekly-fable.json.
- Full bodies opened for the meter-tied candidates: #114796 (Max, Fable 5.2 98% + Haiku 2%, $81.86, 5-hour 100% / weekly 15% / Fable-weekly 28%), #119320 (runaway Fable subagents, ~98–99% of weekly Fable allowance, token volumes but no API pricing), #114399 (Ultra Fable 100% in a day, unpriced), #116550 (fast-consumption complaint, unpriced), and #119769 (pruthvi-itribe mixed-model weekly measurement, Fable column $125 pre-promo / $204 promo / $155 post-reset; reset used in-span Dec 22).
