# Fetch batch 10: Muse Code plan guides + Muse Ember user reports (2026-12-02)

## Headline finding
Part B for Muse Ember: NOT FOUND. No first-person report tying a Muse Code meter percent to tokens or API-priced dollars for Muse Ember on a named plan was found in any assigned page or any page chased from them. Meta publishes no numerator beyond "10-50 prompts every 5 hours" (Everyday) and multipliers 5x/20x/80x; weekly size unpublished; no per-model metering weights published (LimitDigest: "Meta doesn't publish how each model counts against plan limits"). Candidate reports that DO exist are for other Muse models and predate Ember (launched 2026-11-09), so they are ineligible for the Muse Ember cell.

## Per URL
| URL | note id | archive | source date | verdict |
|---|---|---|---|---|
| github.com/pingdotgg/t3code/issues/27096 | muse-tierlimit-429-shows-usage-limit-reached-and-offers-resume-at-reset-while-mu | NOT_ARCHIVED (HTTP 403 via plain GET; 378-byte error body kept). Content captured by hyperresearch crawl only, not byte-exact | opened 2026-10-29 | good, but NOT Ember |
| onehuman.io/tools/muse | muse-limits-and-pricing-nov-2026-onehuman | ARCHIVED 104111 B plain GET, sha256 90ebf8ddf75e363ed0b1970a8ce08e10e9e061ad4483e04b6bc52026f79a766b; hyperresearch crawl blocked (JUNK), note built via raw_to_text fallback | last verified 2026-11-30; values checked 2026-11-28 | good, secondary tracker |
| limitdigest.com/guides/muse-code-limits-explained/ | meta-muse-code-usage-limits-explained-limitdigest | ARCHIVED 64425 B | updated 2026-12-02 | good, thin aggregator |
| limitdigest.com/guides/muse-code-usage-limit-reached/ | muse-code-usage-limit-reached-when-it-resets-what-to-do | ARCHIVED 73622 B | updated 2026-12-02 | good aggregator |
| aiusagelimits.com/meta-muse-usage-limits/ | meta-muse-usage-limits-weekly-limit-plans-resets-2026 | ARCHIVED 29533 B | last checked 2026-11-27 | good aggregator |
| enjoy.dev/blog/muse-code-usage-limit/ | what-to-do-when-muse-code-hits-its-usage-limit-8-ways-to-keep-coding-in-2026-enj | ARCHIVED 49804 B | 2026-11-12 | good; vendor-interested |
| aipricing.guru/muse-code-subscription-pricing/ | muse-code-plans-prices-high-usage-15-maximum-usage-200 | ARCHIVED 101621 B | verified 2026-12-02 | good aggregator |
| toolcolumn.com/learn/muse-code-pricing-and-plans | muse-code-pricing-5-vs-15-vs-50-vs-200-plans | ARCHIVED 192386 B | updated 2026-11-22 | good aggregator; own arithmetic labelled |
| o-mega.ai/articles/muse-code-pricing-2026-... | muse-code-pricing-2026-plans-real-limits-wonder-full-o-mega | ARCHIVED 332051 B | 2026-10-16, updated 2026-11-18 | good, LONG (17.9k words), no Ember mention; flag for source-analyst |
| eesel.ai/blog/meta-muse-ember-pricing | meta-muse-ember-pricing-api-rates-the-200k-cliff-and-real-costs-eesel-ai | ARCHIVED 370739 B | last edited 2026-11-10 | good (API rates only) |
| aiwiz.uk/blog/muse-ember/ | muse-ember-tested-haikus-price-a-third-of-the-cost-per-task | ARCHIVED 190506 B | published 2026-11-12 | good (API rates, own 0.70 USD API test) |

Phase 2 chased (8, cap reached), all `--suggested-by`:
| URL | note id | archive | date | verdict |
|---|---|---|---|---|
| github.com/phuryn/experiments/tree/main/subscription-multipliers/04-muse-code | experimentssubscription-multipliers04-muse-code-at-main-phurynexperiments-github | NOT_ARCHIVED (403); crawl text only | last commit 2026-10-02 | good, Spark not Ember |
| dev.meta.ai/docs/muse-code/subscriptions | subscriptions-meta-model-api | ARCHIVED 361627 B | undated page, fetched 2026-12-02 | Meta primary |
| dev.meta.ai/docs/muse-code/changelog | changelog-meta-model-api | ARCHIVED 3929666 B | undated entries, fetched 2026-12-02 | Meta primary, 69k words; no "Ember" token |
| limitdigest.com/guides/muse-code-usage-draining-fast/ | muse-code-usage-draining-fast-metas-fixes-and-resets | ARCHIVED 76933 B | updated 2026-12-02 | aggregator |
| limitdigest.com/tools/muse-code/ | meta-muse-code-pricing-and-usage-limits-limitdigest | ARCHIVED 67028 B | verified 2026-12-02 | aggregator tracker |
| limitdigest.com/resets/ | codex-chatgpt-and-claude-usage-resets-live-tracker | ARCHIVED 185469 B | live 2026-12-02 | aggregator (also has Codex/Claude resets: relevant to other batches) |
| aiwiz.uk/blog/muse-code/ | metas-muse-code-for-uk-developers-cost-data-safe-set-up | ARCHIVED 189807 B | updated 2026-11-01 | pre-Ember |
| eesel.ai/blog/meta-muse-code-pricing | meta-muse-code-pricing-what-a-free-coding-agent-really-costs-eesel-ai | ARCHIVED 413644 B | "last edited 2026-11-24" | LOW RELIABILITY: says Muse Code has "no subscription", describes muse-spark-1.2 only; contradicts Meta docs. Do not cite for plan terms |

## Part A items (Muse Code plans, Muse Ember). Changes on/after 2026-11-05
1. 2026-11-09, Meta, Muse Code (all four plans), Muse Ember. Meta doc (subscriptions page, fetched 2026-12-02): "Access to Muse Ember, Muse Spark, Muse Wonder and Muse Image" (listed under Everyday; High/Power/Maximum say "Everything from the ... plan"). Classification: cannot be classified (adds a model to all plans; no stated factor on how Ember counts against the meter). Corroboration: LimitDigest tool page "Last change 2026-11-09 ... Muse Ember 1.0 not available to $0.10 in / $0.004 cached / $0.50 out per 1M" (https://limitdigest.com/tools/muse-code/, verified 2026-12-02). OneHuman: "(Muse Ember added since Nov 3)" (https://onehuman.io/tools/muse, 2026-11-30). Note: the exact date Ember was added to the plan list is not given by Meta; 2026-11-09 is the model launch date (aiwiz, eesel, LimitDigest). Batch 9 owns dev.meta.ai primaries.
2. Price/multiplier/limit changes since 2026-11-05: none found. Prices $5/$15/$50/$200, multipliers 1x/5x/20x/80x unchanged in every dated source (toolcolumn 2026-11-22; aiusagelimits 2026-11-27; OneHuman 2026-11-30; LimitDigest/aipricing.guru 2026-12-02). LimitDigest: "No new Meta post on Muse Code usage since Oct 16 (checked 2026-12-02)"; limitdigest.com/resets shows last Muse Code reset 2026-10-15 ("Last reset 47d 20h 54m ago"). Classification: leaves unchanged (absence evidence from aggregators, not Meta).
3. Provider-published numerators: only "Send 10-50 prompts every 5 hours, including image and video uploads" (Everyday) and "5x/20x/80x more usage". Weekly allowance unsized (Meta subscriptions doc; "no numeric weekly quota is published", aipricing.guru). No dollar, credit or token numerator. NOT FOUND. Arithmetic by aggregators (do not adopt): toolcolumn "$2.50 per 1x unit" Power/Maximum, $3 High, $5 Everyday = price / multiplier.
4. Metering rules: shared allowance across coding, image generation, 3D asset creation; five-hour AND weekly windows; Contributor mode default gives "more usage" (unquantified); `muse usage` shows allowance (changelog 1.4.13, date not stated; enjoy.dev 2026-11-12 says version 1.4.13 added it; aiwiz says 1.4.13 reached by 2026-11-01). Speed multipliers, cache accounting for plan meter: NOT PUBLISHED ("Meta doesn't say how cached tokens count against plan limits", LimitDigest 2026-12-02).
5. Ember API rate (secondary only; batch 9 has primary): eesel (2026-11-10) and aiwiz (2026-11-12): "$0.10 input, $0.004 cached input and $0.50 output per million"; above 200K input "$0.30, $0.012 and $1.50" for the whole request. Effort default max (eesel).
6. Non-Muse incidental (for other batches): enjoy.dev 2026-11-12 quoting OpenAI Codex pricing page: Plus "15 to 160 local messages every five hours with GPT-6.1 Sol", "Pro plans currently have no five-hour limit", "ChatGPT Work and Codex share usage". o-mega (2026-10-16): OpenAI Pro 200 lower allowance for existing subscribers after October 29 (https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers). Not checked by me.

## Part B candidates
| Observer | URL | Tier | Model | Date | Window | Figures | Effort/entry | Eligible? |
|---|---|---|---|---|---|---|---|---|
| issue filed by Claude Opus 5.5 on behalf of "Ângelo" (GitHub handle not shown) | https://github.com/pingdotgg/t3code/issues/27096 | NOT STATED | muse-wonder-full-1.0 | 2026-10-29 (event logs 2026-10-29T19:12Z to 19:31Z) | 5-hour (resetsAtMs 1793316262000 = 2026-10-29T23:24:22Z) and weekly | 5-hour usedPercent 20, weekly 45; about 315k prompt tokens, 885 messages in one thread | Linux, T3 headless server, Muse Code 1.4.14-R7309.1 | NO: not Ember (predates launch), tier not stated, no $ or token to percent mapping, AI-authored |
| Pawel Huryn (phuryn) | https://github.com/phuryn/experiments/tree/main/subscription-multipliers/04-muse-code | High $15 | muse-spark-1.3 (Standard) and -contributor | commit 2026-10-02, run 2026-10-01 to 10-03 | weekly 14% to 19%; 5-hour rose 22 while weekly 6 | $0.31/pt to $0.33/pt (Standard); 9.3x +/-0.4; contributor 114x vs standard price | ACP bridge over muse serve, headless, 1.4.1/1.4.2 | NO for Ember (Spark). Measured, not derived. Page itself could not be saved byte-exact (403); crawl text only |
| HN commenters (ids per o-mega) | news.ycombinator.com/item?id=50060321, 50062474, 50062874 (NOT opened by me; relayed by o-mega) | Everyday; High; Power | Wonder / Wonder Max-contributor | 2026-10-12 | 5-hour / weekly | "52% of the current window" and "17% of the week" after 3 prompts; "4% of my weekly quota" after 2 Wonder prompts | CLI | NO: not Ember, pre-fix metering bug, unopened, no $/tokens |
| Kingy AI | kingy.ai/blog/muse-wonder-full-pricing-benchmarks-comparison/ (NOT opened; via o-mega) | Power | Wonder vs Wonder Full | 2026-10-12 | 5-hour/weekly points | e.g. task tracker Wonder +6/+2, Wonder Full +15/+5 | 1.4.7, medium effort | NO: not Ember, unopened, pre-fix |
| bijanbowen (X) | x.com/bijanbowen/status/2109703001157906445 (NOT opened; via LimitDigest) | Power $50 | Wonder Full | 2026-10-12 | 5-hour/weekly | "108% of the 5 hour limit and 36% of the weekly limit" | | NO: not Ember, unopened |
| unnamed dev, via eesel | (no URL) | n/a | Muse Code API | launch day Aug | API tokens | "hi" = 20.4k tokens ($0.02) | | NO: API, August |

Eligible Muse Ember reports: 0 (zero). Aggregators/ratio-derived: toolcolumn, aipricing.guru ("usage per dollar" = price/multiplier), o-mega section 3.4 per-plan prompt estimates (author's own x3 estimate) all ratio-derived; flag if the orchestrator is tempted to use them.

## Checked and not found (audit)
- Every assigned page and chased page: grep/read for Ember plus percent/weekly/5-hour: no Ember plan-meter figure. changelog contains no "Ember" token.
- GitHub issues API (api.github.com/repos/pingdotgg/t3code/issues/27096/comments): blocked by the environment ("GitHub access to this repository is not enabled for this session"). The crawled issue page shows an empty Activity section (no comments visible); comments could NOT be independently confirmed absent. Escalation not queued (GitHub web page fetched; API refusal is a permission gate, not a bot wall). Orchestrator may want a GitHub-capable fetcher to read comments and related t3code issues #24885, #18235, #16288.
- No searches run (batch closed to new topic searches). Not checked: Reddit r/MetaAI etc., X, HN for Ember (other batches / wave 2).

## Unfetched leads (cap reached)
- https://news.ycombinator.com/item?id=50060321, 50062474, 50062874 (Oct 12 Muse Wonder launch thread comments; not Ember)
- https://kingy.ai/blog/muse-wonder-full-pricing-benchmarks-comparison/
- https://x.com/bijanbowen/status/2109703001157906445 and Meta staff posts (x.com/alexandr_wang/status/2109774017574113780; x.com/mjdouglas/status/2110798276932853945)
- https://limitdigest.com/guides/is-meta-muse-worth-it/ ; https://limitdigest.com/guides/ai-models-by-plan/ ; https://limitdigest.com/models/plan-vs-api/
- https://www.mindstudio.ai/blog/muse-wonder-pricing-and-quota-limits
- https://simonwillison.net/2026/Nov/10/muse-ember/ (Ember effort test, API)
- https://web.archive.org/web/20261010130543/https://dev.meta.ai/products/muse-code (plan history)
- https://github.com/pingdotgg/t3code/issues/24885, /18235, /16288; github.com/phuryn/experiments/tree/main/subscription-multipliers (parent: ChatGPT $100 plan 10.25x, Claude, SuperGrok runs from 2026-10-01; relevant to GPT cells, pre-6.2)
- https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers (GPT cells)

## Flags
- o-mega page: 17,948 words, no Ember; useful history. Candidate for source-analyst.
- eesel meta-muse-code-pricing: factually contradicts Meta docs (no subscription); low reliability.
- Notes created: 19 (11 assigned incl. onehuman via fallback + 8 chased). Claims files written for 6 key notes in temp/.
