# Coverage check — after wave 1 (2026-12-02 ~15:20Z); wave 2 in flight

Vault: 173 notes tagged (172 draft, 1 deprecated); archive MANIFEST 268 rows.

## Atomic items → status

| Item | Sources | Status |
|---|---|---|
| Part A — OpenAI plan changes (limits/price/credits/metering/models) since 11-05 | help 9793128, 11369540, 20001516, 20001275, 20001498, 20001625, 12642688; launch post; Codex changelog; ChatGPT release notes; Tibo X 11-08, 11-26; ghacks, notebookcheck ×2, modelpeers | Well-covered |
| Part A — OpenAI numerators | pricing/rate card (credits per 1M), Plus 5h message estimates (conflict: 20001516 lacks 6.2 rows) | Adequate — reconciliation in wave 2 (batch 15) |
| Part A — Google plan changes since 11-05 | Carbon blog 11-10, Neon blog 11-18, Mohan X 11-23 ×2, Mohan X 11-25, antigravity-cli #1890 staff replies 11-27/11-30, plans/models docs, Gemini help, Google One plans; many secondary | Well-covered; Dec-1 "3x weekly" + 11-21/11-24 primaries pending (batch 13); changelog digest pending |
| Part A — Google numerators | none numeric; ratios only (Gemini app Pro 4x standard; Ultra 5x/20x of Pro; Antigravity blog 2026-05-19 "5X/20X worth of tokens") | Audited absence (adequate) |
| Part A — Meta plan changes since 11-05 | Meta blog (Ember in all plans), subscriptions doc, models page, changelog; press (TestingCatalog, Fello, Unite, CASRAI); limitdigest, onehuman | Adequate; conflicts pending (batch 16) |
| Part A — Meta numerators | Everyday "10-50 prompts every 5 hours", 5x/20x/80x | Adequate |
| Part B — GPT-6.2 Sol × Plus | haowang (linux.do), Tenriffa (community 1422616), aungaung99 (#64580) | Adequate (3) |
| Part B — GPT-6.2 Sol × Pro 100/200/500 | none eligible (#64609 meter bug, #65228 mixed) | THIN/uncovered → batch 15 |
| Part B — GPT-6.2 Astra × any | none eligible (#64983 context only, #65194 % only) | UNCOVERED → batch 15 |
| Part B — Gemini 4 Neon × Pro | 12HCL (206181), Kevin13 (206231) — verification pending | Adequate (2, flags pending) |
| Part B — Neon × Ultra 5x | Zydr114 (202481, conditional) | Thin |
| Part B — Neon × Ultra 20x | ferghost1 (#2086 comment) | Thin |
| Part B — Gemini 4 Carbon × any | none eligible | UNCOVERED → batch 14 |
| Part B — Gemini app surface (Neon/Carbon) | none | UNCOVERED → batch 14 (JP on X) |
| Part B — Muse Ember × any | none (t3code = Wonder Full, pre-Ember) | UNCOVERED → batch 16; likely audited absence |
| Method / reached / not reached | MANIFEST + escalation queue + batch reports | Covered |

## Venues reached / not reached (wave 1)

- Reached: HN (Algolia), OpenAI developer community (Discourse JSON), Google AI developer forum (Discourse JSON), GitHub (search API + crawled issue pages), V2EX (sov2ex + API), YouTube results page (titles only), blogs/trackers (Wokey, inventivehq, finopsllm, Atlas ADE, goremy, belreos...), X posts (individual status pages fetched without login in several cases).
- NOT reached (blocked → escalated, never bypassed): Reddit (all search endpoints 403), Bluesky public search (403), LINUX DO (Cloudflare challenge for raw archive & search; topic text via crawler only), Zhihu (403 login wall), ppc.land, towardsai, fourweekmba (Cloudflare/403).
- Archive limitation: session egress proxy denies plain GET to github.com / api.github.com per-issue endpoints (policy 403) → GitHub pages are crawler-text only, NOT byte-exact.

## Final status after wave 2 (2026-12-02 ~15:30Z)

Wave 2: batches 13 (Google Part A primaries), 14 (Google Part B forum), 15 (OpenAI gaps), 16 (Meta), plus source-analysis of the Antigravity changelog. Vault ≈ 230 notes; graph ranked 217.

| Part B cell | Eligible (independent) | Status |
|---|---|---|
| GPT-6.2 Sol × Plus | 4 — haowang (LINUX DO 11-19), masik19772097-ux (#63912, 11-25), aungaung99 (#64580, 11-29), Tenriffa (community 1422616, 11-29) | Well-covered |
| GPT-6.2 Sol × Pro 100/200/500 | 0 | Genuine gap (audited absence) |
| GPT-6.2 Astra × any tier | 0 | Genuine gap (audited absence) |
| Gemini 4 Neon × Pro (Antigravity) | 2 — 12HCL (206181), Kevin13 (206231); both student-discount Pro; $ poster-priced from tokens | Adequate (flagged) |
| Neon × Ultra 5x | 1 conditional — Zydr114 (202481) (tokens only, cache-eviction anomaly) | Thin |
| Neon × Ultra 20x | 1 — ferghost1 (#2086 comment, tokens only) | Thin |
| Gemini 4 Carbon × any | 0 (Jiarong_Van mixed) | Genuine gap |
| Gemini app (Neon/Carbon) × any | 0 | Genuine gap |
| Muse Ember × any Muse Code plan | 0 | Genuine gap (audited absence) |

Browser lane (step 2.8): Claude-in-Chrome unavailable in this session → 9 items remain queued (#19 linux.do topic — load-bearing, text via crawler only; Reddit #9–#13; Bluesky #14–#15; linux.do search #16) plus #3, #5, #8, #17, #20 bot/login walls. Not bypassed. These venues are UNAUDITED; absence there is not evidence of absence.

## Retractions

`sources score` not yet run (step 2.7). No scholarly DOIs expected.
