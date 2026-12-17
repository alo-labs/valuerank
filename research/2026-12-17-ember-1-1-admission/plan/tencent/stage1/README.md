# Stage 1: plain web search + O167 freshness check — Tencent Hy4 Flash (2026-12-17)

Brief: `../brief.md`. Report window: 2026-11-17 to 2026-12-17 (30 days ending 2026-12-17, E213). Freshness window: since 2026-11-26 (O167). Cohort cell: Tencent Hy4 Flash (`tencent-hy4-flash`, AA frontier, released 2026-11-16, effort high; efforts pool, O87). Queries logged in `queries.md`; results in `search-results.json`; 39 archived files, hashes in `archive/MANIFEST.tsv` (url, fetched_utc, sha256, bytes, file, http_status).

## Method and volume

Plain HTTP fetches (no login, no cookies stored) of Tencent Cloud / TokenHub / Hugging Face / OpenRouter / AA pages; Bing web search (7 queries, EN + ZH); Hacker News Algolia (`"Hy4 flash"`, story 50538184 in full); GitHub search API (3 queries, follow-ups by id); Bluesky `app.bsky.app` searchPosts (3 queries, threads by uri); Arctic Shift Reddit mirror (r/LocalLLaMA `query=Hy4`, 10 posts). Reached: Tencent Cloud product/pricing pages, HF, OpenRouter, HN, GitHub API, Bluesky API, Arctic Shift (intermittent 422 timeouts). Not reached: reddit.com directly, pullpush.io (403), X search (login), LINUX DO/Zhihu (not attempted — Cloudflare/login), V2EX search API (404), Arctic Shift other-subreddit queries (400/422 — API needs subreddit+query and rate-limits; one successful sweep archived).

## Part A: plan terms and O167 freshness (since 2026-11-26)

Tencent sells the **大模型 Token Plan** (Token Plan) on Tencent Cloud. The product page (`tencent-cloud-model-pricing.html`, fetched 2026-12-17) lists, verbatim in substance:

- Personal **Hy Token Plan** （混元套餐， "集成混元模型"): Lite 28.00 CNY/month — 560 credits （积分）, "可执行约 70 轮问答"; Standard 78.00 CNY/month — 1560 credits, "约 200 轮问答"; Pro 238.00 CNY/month — 4760 credits; Max 468.00 CNY/month — 9360 credits. I.e. 20 credits per CNY on every tier.
- Personal **通用 Token Plan** ("集成主流国产模型"): Lite 39 / Standard 99 / Pro 299 / Max 599 CNY/month — 780 / 1980 / 5980 / 11980 credits (also 20/CNY).
- Enterprise tiers (100 CNY/50M tokens; 1000 CNY/100k credits) — evidence only, not personal Plan-basis candidates.
- Pay-as-you-go TokenHub pricing on the same page: **Hy4 flash — input 0.5 CNY / output 2 CNY / cache-hit 0.02 CNY per 1M tokens** (Guangzhou region shown); Hy4 (full): 6 / 18 / 0.3 CNY. New users get 1M free tokens.

What Stage 1 did **not** find on Tencent's own pages: a per-model credit-consumption table for Hy4 flash (how many credits 1M Hy4-flash tokens draw on a Token Plan), the Token Plan launch date, or any limit/price/metering announcement dated 2026-11-26 to 2026-12-17. The cached pricing docs fetched (`tencent-cloud-hunyuan-pricing.html`, `tencent-tokenhub-pricing.html`) were JS shells / unreadable in plain fetch — recorded as not byte-exact-readable, not as absence. Model launch: Hy4 Flash announced 2026-11-16 (Bing result for hy.tencent.ai/research/hy4-flash; HF repo created 2026-11-17T03:44:46Z; OpenRouter "Released Nov 16, 2026" for Hy4 is 2026-11-04 — different model, do not conflate). **O167 verdict for Tencent: no limit, price, metering or availability announcement since 2026-11-26 found in Stage 1; no typed change proposed from Stage 1.** (Stages 2–4 re-check.)

Provider-published ≠ numerator (AGENTS.md): the credit allotments and "约70/200轮" figures above are Tencent marketing/terms, never counted as allowance evidence. They only establish that a personal first-party subscription tier plausibly offering Hy4 Flash exists — inclusion/units/per-model credit rates must be settled by later stages before any cell is even named as (model × listed plan).

## Part B: end-user reports in window (2026-11-17–2026-12-17)

| # | Observer | Plan | Model | Date | Quoted figures | Flags |
|---|---|---|---|---|---|---|
| 1 | nafnlaus (Bluesky) | Tencent Token Plan "$103" (tier unstated) | DeepSeek V4 Flash (NOT Hy4 Flash) | 2026-08-22 | "Cache Miss = 62.857 credits/1M … Billed: 15,921.804 credits" for one query; "consumed my entire monthly budget in a single query" | Outside window; wrong model; mixed/aggregator n/a — evidence that a credit meter exists, zero Hy4 Flash tie |
| 2 | nafnlaus (Bluesky) | same "$103 token plan" | GLM-5.2 / GLM 5.3 Flash (NOT Hy4 Flash) | 2026-09-01 | "the pool of models they let you pick from is dated. Cheaper … full-price GLM 5.3 Flash than the discounted GLM-5.2" | Outside window; wrong model; no meter figure |
| 3 | HN commenters (thesurlydev, chriddyp, yasindce1998, others) | OpenRouter / OpenCode (not Tencent Token Plan) | Hy4 Flash | 2026-11-17+ | e.g. "using this model via openrouter"; "$0.13 to answer 43 questions" | Wrong plan (third-party API, not first-party subscription); no Token Plan meter |
| 4 | r/LocalLLaMA posters (10-post sweep) | OpenRouter / self-host (titles) | Hy4-Flash | 2026-11-16+ | benchmark comparisons, eval costs | No Token Plan tier/meter tie in titles; bodies archived for later stages |

No report tying a Tencent Token Plan credit meter to Hy4 Flash tokens/dollars on a named tier was found in Stage 1.

## Per-cell verdicts (Stage 1)

- **Tencent Hy4 Flash × Hy Token Plan Lite/Standard/Pro/Max (personal)**: 0 independent eligible reports in window. Candidate plans exist (28–468 CNY/month, credits at 20/CNY); Hy4-Flash inclusion and per-model credit rates unverified on Tencent's own readable pages.
- **Tencent Hy4 Flash × 通用 Token Plan Lite/Standard/Pro/Max**: 0 reports; inclusion unverified.
- **Tencent Hy4 Flash × any other first-party plan (Yuanbao membership, CodeBuddy/WorkBuddy)**: no meter tie found; cells named for completeness, 0 reports.

## What this stage added

Identified the candidate first-party plans (personal Token Plan tiers in CNY) the brief assumed might not exist; priced Hy4 Flash pay-as-you-go (0.5/2/0.02 CNY per 1M) for later re-pricing; found the only Token Plan meter anecdote (nafnlaus, Aug–Sep, DeepSeek/GLM — ineligible). O167: no Tencent change found since 2026-11-26.

Outcome: no eligible Tencent Hy4 Flash meter report in the 2026-11-17..2026-12-17 window on any Tencent first-party plan; O167 freshness since 2026-11-26 found no limit, price, metering or availability announcement (the Dec 4 promo coefficient change is recorded from stage 2). Records 40 archived files (39 from the Pi lane; workbuddy-act-pro-30163.html added on resume with its MANIFEST row).
