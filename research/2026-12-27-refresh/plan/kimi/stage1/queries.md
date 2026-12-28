# Stage 1 queries (2026-12-27, direct HTTP/API; no WebSearch tool in this Pi session)

Window for venue queries: 2026-11-27..2026-12-27 (created_at_i 1795737600..1798416000).

Official (fresh re-reads, hashed in MANIFEST.tsv):
- Kimi Code membership docs (EN), What's New (EN), kimi.com/en/membership, kimi.com/membership (CN; JS shell, ~30 visible chars), help.membership-update-rules (EN readable; ZH shell).
- API pricing docs (platform.kimi.com + platform.moonshot.cn, same SPA bytes).
- Wayback CDX + snapshots of the membership page: 2026-10-23, 2026-10-28, 2026-12-13 (gzip-decoded), to bracket the weekly-quota change.

Plain web search (Bing, raw HTML archived; no finding rests on snippets):
- "Kimi Code weekly quota removed 5-hour" (bing-kimi-weekly-quota.html)
- "\"K3.1 Pro\" Kimi Code plan limit dollars 5-hour" (bing-kimi-k31pro-plan.html)
- "Kimi 会员 周额度 取消 5小时" (bing-kimi-cn-weekly.html)

Hacker News Algolia (search_by_date, window-filtered):
- "Kimi Code weekly quota" 0; "Kimi K3.1 Pro limit" 1 (ShowHN resale comment 50840650, screened out); "Kimi membership 5-hour" 0; "Kimi Code Allegro" 0; "Kimi Code quota dollars tokens" 0.

Bluesky searchPosts (window): "Kimi Code weekly quota" 0; "Kimi K3.1 Pro usage limit" 0; "Kimi membership 5-hour limit" 0.

Reddit via Arctic Shift (r/kimi x2, r/LocalLLaMA x2): FAILED HTTP 500/301 (not-reached.tsv). reddit.com direct fetch returned a 6-char shell (bot wall); not relied on, no bypass.

GitHub code search API (no token): "Kimi Code weekly quota" / "K3.1 Pro limit" / "kimi-cli quota" (50+50+50 items; noise, screened); MoonshotAI org searches (quota in kimi-cli/kimi-code: 41 + 307 + 15 totals; in-window items are code fixes, no priced measurement).

CN venues (direct attempts logged): V2EX search 200 (no quota-measurement hit in visible text); LINUX DO search + topic 3070992 HTTP 403; Zhihu search HTTP 403; Bilibili search 200 (video titles only, no metered measurement); X search 15,301-byte shell (not readable).
