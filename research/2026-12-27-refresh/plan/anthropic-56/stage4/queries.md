# Stage 4 queries (fresh, this run; timeout 120 on every fetch)

Window for all venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).

Fresh (archived in archive/):
- HN Algolia: "Opus 5.6 weekly limit dollars" (hn-s4-0.json, 0 hits); "Sonnet 5.6 Max weekly tokens" (hn-s4-1.json, 0 hits); "Claude Pro Opus 5.6 usage" (hn-s4-2.json, 0 hits).
- Bluesky searchPosts: "Opus 5.6 weekly limit percent dollars" (bsky-s4.json, 0 posts).
- Arctic Shift r/ClaudeAI x "Opus 5.6" (arctic-claudeai-s4.json FAILED HTTP 500; not-reached.tsv).
- Direct fetch: Holiday 2026 promotion article re-read (anthropic-holiday-promo-fresh.html, HTTP 200, terms unchanged).

Imported byte-identical from stages 1-2 (not refetched): pricing page, API pricing, launch post, promotion article, GitHub #119769/#119994/#119229 bodies, Bluesky fur1os search JSON, Wokey page. Deep venue sweeps: stages 1-2 archives (HN 6+3+4 queries, Bluesky 4+4, GitHub claude-code 203+7+18 searched) — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.
