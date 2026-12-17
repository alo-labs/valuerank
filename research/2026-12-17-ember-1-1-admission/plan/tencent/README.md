# E3 plan search, Tencent (2026-12-17): four stages, per-cell verdicts

Lane: E3 Tencent (Executor, Haiku 5.5 at Max, Claude ladder "medium" rung 2). Brief: `brief.md` (owned by this lane). Shared brief: `planning/ember-1-1-admission/E3-PLAN-SEARCH-BRIEF.md`. Cohort model: Tencent Hy4 Flash (`tencent-hy4-flash`, AA frontier, released 2026-11-16, effort high; allowances are effort-invariant, O87). Report window: 2026-11-17 to 2026-12-17 (E213). Freshness (O167): since 2026-11-26. Readings dated after 2026-12-17 are queued, not admitted.

## Verdict

**Zero eligible end-user reports, in any cell.** Plan terms are verified on Tencent's own archived pages for every Token Plan tier. The per-cell verdicts below name each (model, plan) cell. Nothing is admitted to the Plan ranking: O86 is vacuous (no pair to test), and O124 needs a report from the staged search, which this lane did not find.

Stage 4 changed one earlier finding: stage 2 said the China documents were unreadable JS shells, and stage 4 said the China Hy4 flash coefficients were not found. Both were wrong. The China pages are gzip-compressed, and the China Token Plan deduction-rules page (`1823/133811`) gives the Hy4 flash credit prices. This lane fetched that page and archived it in `stage4/archive/`.

## The four stages (in order; each has its own README, archive and MANIFEST)

| # | Stage | Record | Outcome |
|---|---|---|---|
| 1 | Plain web search (WebSearch-equivalent Bing queries, HN, GitHub, Bluesky, Arctic Shift; O167 freshness) | `stage1/` | 40 archived files (39 from the Pi lane, plus workbuddy-act-pro-30163.html added on resume); no eligible report; no Tencent limit, price, metering or availability announcement since 2026-11-26 found on Tencent's own pages |
| 2 | Claude's Deep Research (`anthropic-skills:deep-research` method, researcher loop by hand) | `stage2/` | 13 archived files; intl docs 81315 to 81318 read in full; promo coefficients recorded as typed metering changes; no eligible report |
| 3 | Silver Bullet's Deep Research (`silver-deep-research`, deep mode, all nine phases) | `stage3/` | 5 archived files; validate_report PASS (warnings: short report, 5 unique sources); verify_claim_support strict PASS (5 claims, 0 unsupported); no eligible report |
| 4 | HyperResearch 0.13.3 (PyPI, own venv and vault outside the repo, full tier, 16 steps by hand) | `stage4/` | 28 archived files (24 from the nested run, plus 4 added on resume: 1823/133811, 1823/136601, 1823/140042 and the LabMed image); run verify PASSED (15 checks), run finish done; no eligible report |

Stage 4 rerun: the first nested run used a bare model name and got `404 model_not_found` (`omniroute/claude/ember-1.1-free`). Those files are in `stage4/failed-try1/`. The rerun used the full id `omniroute/ember-1.1-free`, and its first assistant reply came back within 0.1 s. Transient 502 and 503 responses were retried and recovered.

## Cell verdicts (model = Tencent Hy4 Flash)

| Cell | Plan terms (archived) | Independent eligible reports | Verdict |
|---|---|---|---|
| Intl Lite | USD 7/month, 1000 credits; Hy4 flash listed (doc 81315) | 0 | not found |
| Intl Standard | USD 17/month, 2600 credits | 0 | not found |
| Intl Pro | USD 51/month, 7900 credits | 0 | not found |
| Intl Max | USD 103/month, 15900 credits | 0 | not found; the 2026-09-01 "$103" post is outside the window and names DeepSeek and GLM |
| China Hy Lite | CNY 28/month, 560 credits (1823/130060) | 0 | not found |
| China Hy Standard | CNY 78/month, 1560 credits | 0 | not found |
| China Hy Pro | CNY 238/month, 4760 credits | 0 | not found |
| China Hy Max | CNY 468/month, 9360 credits | 0 | not found |
| China 通用 Lite | CNY 39/month, 780 credits | 0 | not found |
| China 通用 Standard | CNY 99/month, 1980 credits | 0 | not found |
| China 通用 Pro | CNY 299/month, 5980 credits | 0 | not found |
| China 通用 Max | CNY 599/month, 11980 credits | 0 | not found |
| WorkBuddy/CodeBuddy credits | a shared credit pool, not a Token Plan meter | 0 | evidence only |
| Yuanbao membership | no Hy4 flash or credit terms in the archive | 0 | evidence only |
| TokenHub pay-as-you-go | not a plan | 0 | not a plan (list prices are provider figures) |

The brief named "Hy Token Plan" and "通用 Token Plan" as separate series. Both are on the archived pages with Hy4 flash listed (`1823/130060`: "四个档位套餐均支持以下模型 ... Hy4 flash hy4-flash"), and each has four tiers.

## Part A: plan terms and changes since 2026-11-26

Full records are in `changes.json`. Summary:

- **Hy4 flash coefficients, international (doc 1300/81316, updated 2026-12-16).** List 10.938 / 43.906 / 0.469 credits per 1M (non-cached input / output / cached input). A 50% promotion ran 2026-11-16 to 2026-12-03 22:59:59 Beijing (5.469 / 21.953 / 0.234). Promotion 1 ran 2026-12-04 00:00 to 2026-12-16 12:00 Beijing (9.625 / 38.638 / 0.413). After that, list applies.
- **Hy4 flash coefficients, China (doc 1823/133811, updated 2026-12-15).** List 10 / 40 / 0.4 credits per 1M (刊例价, 10 credits = CNY 0.5). The limited-time prices come from the activity page `1823/140042`: 5 折 (50%) for 2026-11-16 to 2026-12-03 22:59:59 (5 / 20 / 0.2), and 8.8 折 for 2026-12-04 00:00 to 2026-12-16 12:00 (8.8 / 35.2 / 0.352).
- **Unit.** Credits are 20 per CNY 1 (doc 1823/133811). The 2026-08-31 move to credit deduction predates the window.
- **Changes since 2026-11-26.** These are metering (coefficient) moves on Hy4 flash only. No allotment, plan price, or model-availability change for Hy4 flash was found. Other-model changes are logged separately and are not Hy4 flash: Hy4-preview discontinued 2026-12-07, DeepSeek-V4-Flash vendor-direct discontinued 2026-12-10, Hy3 discontinued 2026-12-30, Kimi K3 cache-write counted from 2026-11-20.
- **Typed records proposed** (O99/O105/O111, for E4 to type and factor): eight records in `changes.json`. None splits a report partition: they are metering or availability moves, and no bundled credit grant was found (O111).
- **Forfeit and refresh.** Credits not used in the monthly period are forfeited (doc 81315, intl: "Credits not used during the applicable monthly billing period are forfeited at the end of that period"). The China page says the remaining Token quota does not carry over to the next month (doc 130060: "剩余 Token 量不支持结转到下个月"). The intl page says a quota exhausted in the current period is not reset until the next subscription month (doc 81315: "renewal will not reset the quota for the current subscription month").

## Part B: end-user reports in the window

No eligible report. The in-window candidates, each ruled out:

| Observer / venue | Date | Plan / model | Figures | Why not eligible |
|---|---|---|---|---|
| chriddyp, Hacker News (item 50540077) | 2026-11-18 | OpenRouter (third-party API); Hy4 flash | "Only cost $0.13 to answer 43 data analytics questions" | wrong plan (not a Token Plan); no meter tie |
| HN commenters on item 50538184 (thesurlydev 2026-11-18; ketzu 2026-11-18) | OpenRouter / OpenCode; Hy4 flash | "I've been using this model via openrouter" | wrong plan |
| LabMed Discovery, Bluesky | 2026-12-12 | none | the post caption reads "共消耗 0 0.68 Hy4 flash", on an image | the image is an albumin and reference-change-value flowchart; no meter |
| OpenCode / HF Router posters, Bluesky | 2026-11-30 to 2026-12-06 | OpenCode Go, HF Router; Hy4 flash | "Pricing: $0.07 / $0.28 per 1M tokens" | third-party routes; list prices only |
| GitHub, openvibely #1678 and related | 2026-11-17 to 2026-12-16 | client configuration | "Use the exact TokenHub model ID `hy4-flash`" | configuration text; no meter |
| nafnlaus, Bluesky | 2026-08-22 and 2026-09-01 | DeepSeek V4 Flash, GLM (not Hy4 flash) | credits for one query; "pool of models" | outside window; wrong model |

Reached but with no meter: Arctic Shift r/LocalLLaMA sweep (one successful sweep archived), V2EX topic `v2ex.com/t/1250000`, and the HN item in full.

Not reached: reddit.com directly (403); Arctic Shift other-subreddit queries (400/422); pullpush.io (403); X search (login); LINUX DO and Zhihu (Cloudflare or login; not attempted); CSDN search (JS shell); Tencent Cloud developer search (no Hy4 results). No login, cookie or Cloudflare bypass was used.

## Arithmetic (labelled, provider-derived; not reports)

- [provider-derived, not a report] Intl Max: 15,900 credits / 43.906 credits per 1M output tokens ≈ 362 million output tokens a month if every credit were spent on output.
- [provider-derived, not a report] China Hy Max: 9,360 credits / 40 credits per 1M output tokens = 234 million output tokens a month.
- No weekly or five-hour reading exists, so no unit conversion was done (O80, O82; weekly to monthly x52/12 not applied).

## Checks

`checks/verify_tencent.py` runs seven light tests (structure, manifests, JSON shapes and stage order, concordance and unit rules, cell coverage, no out-of-folder edits, and a redacted secret scan). Results are in `TDD-LOG.md` at the lane root. Concordance is vacuous: no pair of eligible reports exists.

## Scope and what was not done

- Owner measurements (O234): none exists for Tencent in the repo or this lane. If one existed it would count as two concordant reports.
- No data/, valuerank/ or other-lane file was edited. `git status` shows only the untracked owned folder.
- Work limit 3 hours: the stages and this resume were run within it.
