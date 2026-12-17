# Stage 4 queries (by hand pipeline; timeout 120 on every fetch)

Window for all venue queries: 2026-11-17..2026-12-17 (created_at_i 1794873600..1797552000).

Fresh (this run, archived in archive/):
- HN Algolia: Claude Haiku weekly limit (hn-s4-0.json, 1 unpriced hit); Claude Pro weekly limit dollars (hn-s4-1.json, 0 hits); Claude Max Fable weekly tokens (hn-s4-2.json, 1 qualitative hit).
- Bluesky searchPosts: Fable weekly allowance (bsky-s4.json, known orwamahmoud + unpriced 7% post).
- Arctic Shift ClaudeAI weekly limit (arctic-claudeai-s4.json, 422 Timeout).
- Direct fetches (timeout 120): claude.com/pricing; platform.claude.com/docs/en/about-claude/pricing; support.claude.com usage-credits article.

Kept from run 2 vault (not refetched): Fable-on-plan, Fable launch offers, limit-reset help pages (vault notes, copied to notes/).
Imported byte-identical from stages 1-2 (not refetched): Huryn X live JSON, Apprehensive author history, orwamahmoud Bluesky thread, SemiAnalysis HTML.
Deep venue sweeps: stages 1-2 archives (HN 8+5 queries, Arctic author histories, Bluesky) — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.
