# Stage 4 queries (fresh, this run; timeout 120 on every fetch)

Window for all venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).

Fresh (archived in archive/):
- HN Algolia: "Kimi Code weekly quota removed dollars" (hn-s4-0.json, 0 hits); "Kimi K3.1 Pro monthly pool" (hn-s4-1.json, 0 hits); "Kimi membership quota exhausted" (hn-s4-2.json, 0 hits).
- Bluesky searchPosts: "Kimi Code quota limit percent" (bsky-s4.json, 0 posts).
- Arctic Shift r/kimi x "Kimi Code quota" (arctic-kimi-s4.json FAILED HTTP 500; not-reached.tsv).
- Direct fetch: membership page re-read (kimi-membership-fresh.html, HTTP 200, byte-identical to stage-1 capture).

Imported byte-identical from stages 1-2 (not refetched): membership page, Wayback 2026-12-13 snapshot, help page, What's New, error reference, GitHub kimi-code #6318, HN resale comment, FAQ. Deep venue sweeps: stages 1-2 archives — relied on via imported vault notes; see ../stage1/queries.md and ../stage2/queries.md.
