# fetch-batch-16 (wave 2, Muse Ember) — 2026-12-02

All archive lines printed ARCHIVED (raw bytes, plain GET, no JS). Archive dir: /home/user/hr-vault/research/runs/plan-allowance-model-evidence-e73309/archive/ ; SHA-256 in MANIFEST.tsv.

## Per-URL status

| URL | note id | archive | verdict |
|---|---|---|---|
| https://museplaybooks.com/news/ | muse-news-weekly-news-ban-tracker-field-discoveries-muse-playbooks | ARCHIVED sha 226ddb8bbf64... | fetched; third-party community site, "not affiliated with or endorsed by Meta"; the per-token claim is secondhand (cites museexplained.com) |
| https://onehuman.io/tools/muse | muse-limits-and-pricing-nov-2026-onehuman (already in vault, re-read) | ARCHIVED 2026-12-02T15:12:44Z sha 90ebf8dd... | resolved, see below |
| https://tokscale.ai/models/muse-ember-1.0 | muse-ember-10-usage-active-users-est-cost-tokscale | ARCHIVED sha c8bd6180... | aggregator, no per-plan meter data; ineligible |
| https://www.i-scoop.eu/muse-ember/ | muse-ember-matches-haiku-55-at-a-third-of-the-cost-per-task-and-european-teams-s | ARCHIVED sha 8432a3b8... | secondary; says Ember included in all Muse Code plans |
| https://the-decoder.com/meta-launches-muse-ember-... | meta-launches-muse-ember-a-small-ai-model-built-for-the-repetitive-work-agents-a | ARCHIVED sha c665958b... | secondary, launch news only, nothing on plans |
| https://thenewstack.io/meta-muse-ember-launch/ | none (JUNK_ESCALATED, bot-detection page; escalation #20 queued) | ARCHIVED sha d48771cb... (1,249,589 bytes; likely the challenge page, not article text) | not read; no bypass attempted |
| https://artificialanalysis.ai/models/muse-ember | muse-ember-models-intelligence-performance-price-comparison-artificial-analysis | ARCHIVED sha cd702c4f... | benchmark/price page, no plan data |
| https://simonwillison.net/search/?q=muse+ember | muse-ember-in-posts | ARCHIVED sha 5a47683e... | one post (2026-11-10, https://simonwillison.net/2026/Nov/10/muse-ember/): API pricing and pelican tests only; no plan usage |
| HN algolia Ember comments | search_by_date | ARCHIVED sha b5f40251... | 7 hits, no plan meter data |
| HN algolia Ember stories | search_by_date-2 | ARCHIVED sha 0b72a542... | 5 stories, main thread 50429024 (334 pts, 140 comments) |

Extra pages fetched (suggested-by chain), all ARCHIVED:
- https://museexplained.com/guide/what-does-muse-ember-actually-cost/ -> what-does-muse-ember-actually-cost-settling-the-010-030-and-050-pricing-fight-on (sha 6193104a...)
- https://hn.algolia.com/api/v1/items/50429024 -> 50429024 (full HN Ember launch thread, sha d5a6abc7...)
- https://opencode.ai/data/meta/muse-ember-1-0.md -> muse-ember-1-0md (aggregator, sha 3283cce6...)

## Conflict 1: is Ember in the Muse Code subscription or per-token only?

RESOLVED in favour of "included in subscription", and it is ALSO available pay-as-you-go. The two are not exclusive.

First-party (Meta), vault note subscriptions-meta-model-api, source https://dev.meta.ai/docs/muse-code/subscriptions, fetched 2026-12-02T15:15:14Z:
- Everyday plan list: "Access to Muse Ember, Muse Spark, Muse Wonder and Muse Image"
- "With a Muse Code subscription, you pay a flat monthly rate for usage of Muse Code, instead of paying per token."
- High is "Everything from the Everyday Usage plan"; Power/Maximum build on that (so Ember is in all four).
- Wave 1 also recorded Meta's Ember page as "now available in all Muse Code subscription plans" (dev.meta.ai/models/muse-ember, note muse-ember-meta-devmetaai-model-page, line 250: "Get started with our Muse Code subscription plans.").
- Third-party concurring: i-scoop.eu (undated body, fetched 2026-12-02): "Ember is included in all Muse Code subscription plans." OneHuman (last verified 2026-11-30): "Access to Muse Ember, Muse Spark, Muse Wonder* and Muse Image** (Muse Ember added since Nov 3)" (the "since Nov 3" wording is OneHuman's; Ember launched 2026-11-09, so that date is inconsistent; flag).

The dissenting claim, third-party:
- museplaybooks.com/news/, entry dated November 16, 2026 (page "Last updated: Monday, November 30, 2026"), verbatim: "Ember is a developer model sold by the token through Muse Code and the Meta Model API, not part of the Muse subscription." Cites Muse Explained, not Meta. Page states "Muse Playbooks is not affiliated with or endorsed by Meta." Its companion entry (Nov 10) says "Ember is an API and Muse Code model", "everyday use of the Muse app itself does not change".
- Source of that claim: museexplained.com (third-party), read 2026-12-02, text: "Ember is a developer model, sold by the token on Muse Code and the Meta Model API. Its price is not the Muse subscription. The consumer plans this site covers ... Free, Power at $20 a month, and Maximum at $100 a month, are a separate record". Its FAQ: "No connection is stated anywhere checked." Its Meta citation is dev.meta.ai/docs/pricing-rate-limits (read 2026-11-16, "No date shown on the page"; "Contributor mode not available for Muse Ember").
- Diagnosis: "not part of the Muse subscription" refers to the CONSUMER Muse app subscription (Power $20/Maximum $100). The Meta API pricing page is a per-token price list; it does not contradict inclusion in Muse Code flat plans. The Muse Explained page apparently never read the Muse Code subscriptions page. Also, Meta's subscriptions page says flat subscriptions apply only to the browser-authenticated Muse Code CLI credential; extra API keys, CI with META_API_KEY and MMA accounts bill pay-as-you-go per token (toolcolumn wording quoted in vault search; the dev.meta.ai page line 33 says additional API keys are billed pay-as-you-go).

Classification for the brief: Ember has a plan route on all four Muse Code plans (first-party). Per-token list price is $0.10/M input, $0.50/M output, $0.004/M cached (<=200K input), $0.30/$1.50/$0.012 above (Simon Willison 2026-11-10 table; Muse Explained citing Meta pricing page). Meta publishes NO numerator for Ember (no tokens or dollars) in the plans: only "10-50 prompts every 5 hours" for Everyday and 5x/20x/80x multipliers. I found no first-party statement of how Ember counts against the meter relative to Wonder/Spark.

## Conflict 2: OneHuman 500M/3B weekly token caps — Muse Code or consumer Muse app?

RESOLVED: CONSUMER Muse app, not Muse Code. Source https://onehuman.io/tools/muse, archived 2026-12-02T15:12:44Z, page "Last verified November 30, 2026"; "Plan values checked Nov 28, 2026"; third-party independent tracker reading www.meta.com and dev.meta.ai.
- Verbatim table rows: "Power / $20/month / 500M Muse tokens per week; 10 phone calls per day / Muse Spark (agent, consumer app)" and "Maximum / $100/month / 3B Muse tokens per week; 20 phone calls per day / Muse Spark (agent, consumer app)".
- Muse Code rows on the same page carry no weekly numbers: Everyday "Send 10-50 prompts every 5 hours"; High "5x more usage than the Everyday Usage plan"; Power "20x more usage"; Maximum "80x more usage"; context window and weekly size "Not published by vendor".
- Corroboration: web search 2026-12-02 returned toolcolumn/ToolNavs pages saying the 500M/3B figures are for Muse app consumer plans; the Muse Explained page says consumer Power $20 / Maximum $100. Do NOT use 500M or 3B as Muse Code numerators. The names "Power" and "Maximum" collide across the two products ($20/$100 consumer vs $50/$200 Muse Code).

## Part B: Muse Ember on a named Muse Code plan, 2026-11-09..2026-12-02

Eligible reports: NONE FOUND. Zero.

Venues checked (wave 2 plus wave 1 recorded):
- HN Algolia, query "Muse Ember": 7 comments, 5 stories (archived). Reviewed full main thread 50429024 (140 comments; grep for Muse Code, subscription, plan, limit, 5-hour, $50, $200 found nothing plan-related). Related thread 50652527 comment by seizethecheese (2026-11-26) is API-rate Pareto data, not a plan meter.
- Simon Willison search "muse ember": one post, 2026-11-10; API pricing only.
- Tokscale model page (aggregator): 991 accounts, 10 active users Ember, 617.2M tokens 2026-11-04..2026-12-03, estimated cost $2 at list prices; agents: Oh My Pi 63%, Muse Code 36% (5 active users), OpenCode 0.9%, Hermes Agent 0.3%, Codebuff <0.1%. Top public profile @larkinwc 386.7M tokens, 14 active days. No plan tier, no meter percentage: INELIGIBLE (aggregator; tier not stated; Muse Code not separable per user). Note: a token count per user from a tracker is a lead only; profile pages https://tokscale.ai/u/larkinwc etc. were not opened (not required, no plan data expected).
- OpenCode Data (aggregator): Ember 2.2T tokens, 41K unique users, last two months; no plan data: INELIGIBLE.
- Artificial Analysis, the-decoder, i-scoop, thenewstack (blocked, escalation #20): launch/benchmark coverage, no end-user plan meters.
- Web searches 2026-12-02 (extended + 3 standard): returned no Reddit/X/GitHub/forum threads with Ember plan-meter figures; engines returned only blogs/aggregators (enjoy.dev, aiusagelimits, toolcolumn, aipricing.guru, myclaw.ai, activepieces, ToolNavs, layer3labs, o-mega). One search summary stated "I found no weekly-percent figure" for Ember. Not reached directly: Reddit (r/MetaAI, r/LocalLLaMA), X, Bluesky, V2EX, LINUX DO, Zhihu, YouTube, GitHub issues beyond t3code #27096 (wave 1) were only covered through general web search, not site-native search; treat as "not found via search engine", not as proven absent.
- Known wave-1 near-misses (already in vault): enjoy.dev muse usage-limit post, aiusagelimits, limitdigest, musecodes.io, t3code #27096, phuryn/experiments: none tied Ember to a tier meter %.

Part B verdict line: Muse Ember on Muse Code Everyday/High/Power/Maximum: 0 independent eligible reports; values: none. Part A support: Ember is included in all four Muse Code plans (first-party, dev.meta.ai subscriptions page fetched 2026-12-02); no provider numerator in tokens or dollars; allowance published only as 10-50 prompts per 5 hours (Everyday) and 5x/20x/80x multipliers.

## Leads not fetched
- tokscale per-user profile pages (https://tokscale.ai/u/larkinwc, /u/shinzonboop, /u/Gerry9000): token totals only, no plan.
- https://dev.meta.ai/docs/pricing-rate-limits (first-party Ember price page; the Muse Explained note quotes it; check if already in vault under pricing-and-rate-limits-meta-model-api: yes, that note exists).
- https://www.meta.com/help/subscriptions/1021145227643680/ (Meta "About Muse subscriptions" help page, surfaced by search; consumer plans, may state weekly token caps first-party; not fetched).
- https://developer.meta.com/ai/resources/blog/muse-code-new-plans-and-features/ (first-party blog, surfaced by search; not fetched).
- Muse Wonder bug note: search summary says Alexandr Wang reportedly said Meta was fixing a bug in how Wonder / Wonder Full count against Muse Code limits (source not opened; secondary).
