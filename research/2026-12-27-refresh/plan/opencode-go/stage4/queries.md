# Stage 4 queries (fresh, this run; timeout 120 on every fetch)

Window for all venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).

Fresh (archived in archive/):
- HN Algolia: "OpenCode Go weekly limit dollars tokens" (hn-s4-0.json, 0 hits); "GPT-6 Luna OpenCode Go usage" (hn-s4-1.json, 0 hits); "Muse Ember OpenCode Go limit percent" (hn-s4-2.json, 0 hits).
- Bluesky searchPosts: "OpenCode Go limit percent dollars tokens" (bsky-s4.json, 0 posts).
- Arctic Shift r/opencode x "OpenCode Go" (arctic-opencode-s4.json FAILED HTTP 500; not-reached.tsv).
- Direct fetches: Go model-list API re-read (opencode-go-v1-models-fresh.json, all 42 rows identical to stage 1 except created epochs) + docs markdown re-read (byte-identical).

Imported byte-identical from stages 1-2 (not refetched): Go docs.md, model-list API, AA Tencent Hy4 Flash page, t3code PR body, HN Ember comment search, Bluesky rename post, Bluesky DeepSeek anecdote. Deep venue sweeps: stages 1-2 archives — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.
