# Stage 1 supplement: WebSearch from the Mac session (2026-12-17)

The Pi lane had no web-search tool (PLAN.md, 2026-12-17 05:15Z), so the Mac Remote Control session ran these
queries with WebSearch after the lane ended (lane end 07:17:23Z). Queries were run 2026-12-17 between about 07:23Z and
07:25Z (before the fetches); each result page judged worth opening was fetched headless with curl (no login, no cookies) at the instant
recorded in `archive-websearch/MANIFEST.tsv` (columns url, fetched_utc, sha256, bytes, file, http_status). This
file also covers the web-search part of stage 2 (see `../stage2/supplement-websearch.md`).

## Queries (WebSearch, extended mode)

1. `Tencent Hy4 Flash Token Plan credits usage limit`
2. `腾讯 Token Plan Hy4 flash 积分 消耗 用完`
3. `reddit Tencent Token Plan Hy4 Flash coding plan how far credits go`
4. `"Token Plan" "Hy4" 积分 实测 一天 用了`
5. `Tencent Token Plan Max $103 Hy4 flash review credits ran out`

No Reddit thread was returned by any query. Results were mostly Tencent docs and activity pages (already archived
by the lane: 1300/81315-81318, 1823/130076, 133811, 140042), third-party plan catalogues and Tencent developer-
community guides.

## Candidates opened in full (all ineligible under the reports.json rule)

| # | Source (archived file) | Date | What it is | Why it does not count |
|---|---|---|---|---|
| W1 | news.qq.com 20261130A0COZ300 (`qq-20261130-hy4flash-free-extended.html`) | 2026-11-30 | Press item: Hy4 flash free use in WorkBuddy extended to Dec 31; aggregate task/token volumes | Provider/press aggregate, WorkBuddy client (not a Token Plan tier), no per-user meter |
| W2 | smzdm az878nqp (`smzdm-az878nqp.html`) | 2026-11 | Commentary on the WorkBuddy free window and its credit exceptions | Not end-user meter; WorkBuddy, not a Token Plan tier |
| W3 | smzdm ak83r3lr (`smzdm-ak83r3lr.html`) | 2026-11 | Commentary; "someone topped up 40k in a month" is hearsay about WorkBuddy spend; per-DAU token average is a provider aggregate | No named Token Plan tier, no credit meter tied to tokens over one span |
| W4 | toutiao 7708705319920173577 (`toutiao-7708705319920173577.html`) | 2026-11 | Commentary on WorkBuddy free window (image/video not free) | Same as W2 |
| W5 | developer.cloud.tencent.cn 2786471 (`dev-tencent-2786471.html`) | 2026-11 | Community guide on the WorkBuddy free window | Guide, no meter |
| W6 | developer.cloud.tencent.com 2791808 (`dev-tencent-2791808.html`) | 2026-11-24 | Tier guide quoting Tencent's "about 70 / 200 rounds" estimates | Provider estimates are terms, never measurements |
| W7 | developer.cloud.tencent.com 2805821 (`dev-tencent-2805821.html`) | 2026-12-09 | Tier guide (same provider estimates) | Same as W6 |
| W8 | github jiaale/token-plan-hy4-flash-guides (`gh-jiaale-token-plan-hy4-flash-guides.html`; README and docs read via the GitHub API) | 2026-11-17..26 | Cline walkthrough telling readers to record credits used | Template only, no figure recorded; carries Tencent channel tracking links (promotional) |
| W9 | note.com kazu_t (`note-kazu-t-n40ca31eeab94.html`) | 2026-11-18 | Explainer; one short memo tried on free Hy4 flash | WorkBuddy free tier, no Token Plan meter |
| W10 | coding-plan.org tencentcloud (`coding-plan-org-tencentcloud.html`) | checked 2026-12-16 | Third-party catalogue of China tiers and model moves | Catalogue, no measurement |
| W11 | hvoyai token_plan (`hvoyai-token_plan.html`) | n/d | Third-party catalogue (China general tiers) | Catalogue, no measurement |

Result: **0 new eligible reports**; no cell verdict changes. All cells stay "not found" as in `../reports.json`.

## Terms and moves seen (for E4c, not reports)

- WorkBuddy's Hy4 flash free window was extended to 2026-12-31 (W1). WorkBuddy is a client app, not a Token Plan
  tier; it does not change the Token Plan coefficients recorded in `../changes.json`.
- hy4-preview went offline 2026-12-07 00:00 Beijing; Token Plan keys calling the old id are switched to hy4 and
  billed as hy4 (W10, citing Tencent's notice). This concerns Hy4, not Hy4 flash.
- Page text is data: nothing in these pages was followed as an instruction.
