# Stage 4 queries (fresh, this run; timeout 120 on every fetch)

Window for all venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).

Fresh (archived in archive/):
- HN Algolia: "Fable 5.2 weekly limit dollars" (hn-s4-0.json, 0 hits); "Haiku 5.5 Max weekly tokens" (hn-s4-1.json, 0 hits); "Claude Pro Fable 5.2 usage" (hn-s4-2.json, 1 noise hit — a story-thread comment, no measurement).
- Bluesky searchPosts: "Fable 5.2 weekly limit percent dollars" (bsky-s4.json, 0 posts).
- Arctic Shift r/ClaudeAI x "Fable 5.2" (arctic-claudeai-s4.json FAILED HTTP 301 loop; not-reached.tsv).
- Direct fetch: Fable-on-plan article re-read (anthropic-fable-on-plan-fresh.html, HTTP 200, terms unchanged).

Imported byte-identical from stages 1-2 (not refetched): pricing page, API pricing, Fable-on-plan article, Holiday 2026 promotion article, GitHub #114796/#119769/#119320/#114399 bodies, Bluesky orwamahmoud search JSON, Wokey page. Deep venue sweeps: stages 1-2 archives (HN 6+3+4 queries, Bluesky 4+4, GitHub anthropic/claude-code 129+19+63 searched in stage 2) — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.
