# Stage 1 queries (2026-12-17, plain web search)

Direct fetches (archive/, MANIFEST.tsv): Tencent Cloud Hunyuan/TokenHub pricing pages, Hy4-flash HF model card + LICENSE, official Hy research pages (JS shells — noted), OpenRouter Hy4, AA Hy4 Flash page, GitHub Tencent-Hunyuan/Hy4-flash, Yuanbao, CodeBuddy, TokenHub intl.

Search-API sweeps:
- Bing web search: `"Hy4 flash" Tencent Token Plan`; `腾讯混元 Hy Token Plan 套餐 积分 价格`; `腾讯云 大模型 Token Plan 个人版 积分消耗 Hy4`; `"Token Plan" 腾讯云 混元 积分 换算 模型`; `腾讯混元 Hy4 Flash 发布 2026年11月`; `Hy4 flash 实测 积分 用量 Token Plan`; `腾讯混元 Token Plan 限额 变更 公告 2026` (results in search-results.json; Chinese queries returned no relevant hits in this.locale — recorded, not treated as absence proof).
- Hacker News Algolia: `"Hy4 flash"` stories + items; story 50538184 read in full (models discussed via OpenRouter/price, no Token Plan meter).
- GitHub search API: `"Hy4-flash"` issues; `"Token Plan" Tencent created:>2026-11-17`; `"Hy4 flash" "Token Plan"`. Follow-ups fetched: yetone/magpie #8169/#9496, anomalyco/models.dev PR 16898, arcships/zdr-monitor #1792, openvibely #1678.
- Bluesky app.bsky.app searchPosts: `Hy4 flash`; `"Token Plan" Tencent`; `Hunyuan subscription`. Lead nafnlaus 2026-08-22 (DeepSeek credits bug) + 2026-09-01 ($103 plan, GLM models) fetched as threads.
- Arctic Shift (Reddit mirror): `subreddit=LocalLLaMA&query=Hy4` after retries (10 posts; benchmark/price discussion, no Token Plan meter readings spotted in titles — full bodies in archive). Other subreddit/title queries without subreddit+query returned 400/422 (API requires author or subreddit with query); rate-limit timeouts logged as not reached where they persisted.
- pullpush.io search: HTTP 403 (not reached).

Not reached: reddit.com directly (not attempted via mirror beyond Arctic), X search (login), LINUX DO / Zhihu (Cloudflare/login; not attempted), V2EX search API (404 endpoint).
