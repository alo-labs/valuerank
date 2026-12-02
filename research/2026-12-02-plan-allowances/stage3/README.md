# Stage 3: Silver Bullet Deep Research (deep mode), 2026-12-02

Plan allowances for GPT-6.2 Sol / Astra (ChatGPT Plus, Pro 100, Pro 200, Pro 500), Gemini 4 Neon / Carbon (Google AI Pro, Ultra 5x, Ultra 20x) and Muse Ember (Muse Code Everyday, High, Power, Maximum). Brief: `../brief.md`.

Figures are quoted. Our arithmetic is marked **[arith]** and uses only quoted numbers. "5h" is a five-hour window.

## Method and volume

- Workflow: `/home/user/silver-bullet/skills/silver-deep-research/SKILL.md`, mode `deep`, research type `default`, all nine phases, two critique cycles. `SB_RESEARCH_OUT_DIR` = this folder. No SB hooks, `/sb:init` or enforcement state were used.
- search-cli: not installed. The fallback is recorded in `run_manifest.json`. We used WebSearch (about 20 queries), WebFetch (2 pages) and curl against public JSON endpoints.
- Reddit: through the Arctic Shift mirror (reddit.com returns 403 here). We ran author sweeps of IndividualPlus2011, ubelai and Yiji_Kong, fetched 12 threads with their full comment trees, and ran keyword searches in r/codex. Full-text search kept timing out, so we paged through every post in r/google_antigravity and r/AntigravityGoogle from 2026-11-16; r/MetaAI, r/MuseCode and r/MetaMuse from 2026-11-09; and r/ChatGPTPro, r/GeminiAI and r/codex from 2026-11-23. That is about 3,000 posts, filtered for dollar and token figures.
- Hacker News (Algolia): 6 queries. Bluesky public search: 9 queries. X via fxtwitter: 8 posts and conversations.
- Discourse forums: discuss.ai.google.dev (17 queries, 22 topics read in full) and community.openai.com (7 queries, 2 topics read).
- Trackers: Wokey, AI Coding Daily and mypriors.
- Artifacts: `sources.jsonl` (43 sources), `evidence.jsonl` (103 quotes), `claims.jsonl` (47 claims), `research_report.md`, `triangulation.md`, `critique.md`, `decision-record.md`, `handoff.md`, `vloop-rollup.json`, `validation/`.
- Claim verification: every evidence quote was checked as an exact substring of its archived copy (0 misses). `verify_claim_support.py` rated 0 claims unsupported (20 supported, 27 partial on lexical overlap). `validation/figure_check.log` confirms that every dollar, percentage and token figure in a claim matches its quote; the only numbers it could not match are dates, handles and model names, which it adjudicates line by line.
- Archive: `archive/`, with `archive/MANIFEST.tsv` listing URL, UTC fetch time, SHA-256, bytes, HTTP status and file. Reddit pages are archived as Arctic Shift API JSON, and X posts as fxtwitter API JSON (not the x.com HTML). Two chart images are archived as JPEGs; their text in `evidence.jsonl` is our manual transcription.

## Reached / not reached

- Reached: Arctic Shift (slow, with frequent timeouts), HN, Bluesky (api.bsky.app; public.api.bsky.app returned 403), fxtwitter, both Discourse forums, and the OpenAI, Google and Meta official pages.
- **Not reached:**
  - GitHub issues and API: blocked by the session's repository policy, and the request for access was denied. Issue #2086 was read through WebFetch only and could not be archived byte-exact.
  - LINUX DO: 403 behind Cloudflare. Not pursued, per the rules.
  - V2EX: web search found nothing relevant.
  - Zhihu and YouTube descriptions: not searched.
  - The OpenAI emails themselves: their content comes from user transcriptions.
  - The current, edited version of IndividualPlus2011's allowance table: the mirror holds only the 2026-10-28 text.
  - A first-party Google post for the 2026-11-23 Carbon-to-Pro change and the 22% caching gain: both come via 9to5Google.

## Part A: plan terms and changes since 2026-11-05

| Date | Provider | Plan(s) | Model(s) | Verbatim quote | Effect | URL |
|---|---|---|---|---|---|---|
| 2026-11-09 | Meta | Muse Code, all four | Muse Ember | "Muse Ember is now available in all Muse Code subscription plans" | Raises: model added. No factor. | https://dev.meta.ai/resources/blog/build-with-muse-ember |
| 2026-11-10 | Google | Ultra 5x, Ultra 20x | Carbon | "Starting today, Google AI Ultra subscribers can build with Gemini 4 Carbon in the Antigravity App" | Raises: model added. | https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity |
| 2026-11-17 (launch; page current) | OpenAI | Plus | Sol, Astra | Local messages per 5h on Plus: "GPT-6.2 Astra 6-50 ... GPT-6.2 Sol 17-180". Also: "Pro plans currently have no five-hour limit." | Provider numerator (message estimates). | https://developers.openai.com/codex/pricing |
| current page | OpenAI | Pro 200, Pro 500 | Sol (Ultrafast) | "On Pro 200, Ultrafast is available only for GPT-6.2 Sol in Codex, using your existing plan limits." For Ultrafast, "Included usage stays at 6x throughout." | Speed-mode multiplier: 6x of included usage. | https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans |
| 2026-11-18 | Google | Pro, Ultra 5x, Ultra 20x | Neon | "Starting today, Gemini 4 Neon is rolling out across paid Google AI Pro and Google AI Ultra subscribers" | Raises: model added. | https://antigravity.google/blog/gemini-4-neon-in-google-antigravity |
| about 2026-11-21 ("Saturday") | Google | Antigravity, paid plans | Gemini models | Caching improvements "increased the amount you can get done in quota by 22%" (with a quota reset) | Raises, 22%. Google statement reported by a secondary source. | https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/ |
| 2026-11-23 | Google | Pro | Carbon | Paid AI Pro users "now have access to Carbon" after previously requiring AI Ultra. Wokey: "Pro's separate Argon quota was merged into the shared Gemini quota." | Raises: model added. Metering: one shared pool. | same 9to5Google URL; https://wokey.ai/antigravity-limits |
| 2026-11-24/25 | OpenAI | Plus, Pro (Codex) | Sol, Astra | First email (user transcription): "some GPT-6.2 Astra and Sol requests in Codex used less of the allowance than intended" | Notice of a cut. | https://community.openai.com/t/codex-used-less-of-your-allowance-than-intended/1420514 |
| 2026-11-24 | OpenAI | Business | all | "Eligible ChatGPT Business users who received the November 24, 2026, banked reset have seven days from the grant to use it." | One-time reset. Terms unchanged. | https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan |
| 2026-11-25 | Google (staff, X) | Antigravity | Neon | "This means you can complete 28% more tasks within quota." Also: "increased Neon usage on the subscription by close to 75%" | Raises: 28%, about 75% (staff claim; from harness and caching changes). | https://x.com/_mohansolo/status/2125641696377712968 |
| 2026-11-26 | OpenAI (staff, X, and email) | Go, Plus, Pro, Business | Sol, Astra | "you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on Sol." Plus "one banked reset" | **Cuts:** Astra limits reached 40% faster, Sol 25% faster. | https://x.com/thsottiaux/status/2125784147889393806 |
| about 2026-11-27/28, reverted 2026-11-30 | Google | Pro, Ultra (custom-agent routes) | Gemini models | An engineer on GitHub #1890 (quoted by Kevin13): "This is intentional, not a regression." Then: "On Nov 30 the Antigravity team posted on #1890 that they've reverted the change" | Cut 4x for custom agents ($0.30 vs $1.20 per 1% of the weekly limit), then reverted. Net: unchanged. | https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231 |
| 2026-11-30 | Google | consumer plans | Argon, 3.8 Flash | "Gemini 4 Argon and 3.8 Flash are set to leave Antigravity on November 30." | Models removed (not cell models). | 9to5Google URL above |
| 2026-12-01 | Google | quota is drawn at API pricing | Carbon | Gemini API, Carbon Standard: "$4.00 ... $20.00 ... $0.20" (the launch price was $2/$10). | Cannot classify. If the quota tracks list price, the same tokens use 2x the quota. No Google statement on quota. | https://ai.google.dev/gemini-api/docs/pricing |
| December (announced early November; pilot users earlier) | OpenAI | Plus, Pro, Business | all | "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex" | Cannot classify: a shared meter, with no numbers. | https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits |
| standing (2026-05-19) | Google | Pro, Ultra 5x, Ultra 20x | Gemini models | "a single rate limit, drawn down according to API pricing". The Ultra plans have "5X" and "20X worth of tokens compared to the $20/month Pro plan". | Metering rule (context). | https://antigravity.google/blog/changes-to-antigravity-plans |
| standing | Meta | Everyday to Maximum | all, including Ember | "Send 10-50 prompts every 5 hours". Maximum: "80x more usage than the Everyday Usage plan". | Provider numerator. No change found in the window. | https://dev.meta.ai/docs/muse-code/subscriptions |

Context from before the window: "Pro 100 and Pro 500 now include twice their previous Work and Codex allowance" (OpenAI Pro tiers page). Third parties date this to 2026-10-29.

API rates used in our arithmetic:
- GPT-6.2 Sol: $2 / $0.10 / $10 per 1M tokens. Astra: $8 / $0.40 / $40.
- Gemini 4 Neon: $3.00 / $15.00 / $0.15 (cache). Carbon: $4.00 / $20.00 / $0.20 from 2026-12-01; $2 / $10 / $0.10 at launch, per observers.
- Muse Ember: $0.10 / $0.50 / $0.004 up to 200K input tokens.

## Part B: end-user reports (2026-10-02 to 2026-12-02)

Flags: **T** = plan tier not stated; **M** = model not stated or several mixed; **R** = derived from a ratio or credit table, not measured; **A** = aggregator or tracker; **B** = controlled benchmark site, not an individual user; **X** = page not archived byte-exact; **S** = same observer as another row.

| # | Observer | Plan | Model | Report date | Window (start/end) | Quoted figures | Effort / entry | URL | Flags |
|---|---|---|---|---|---|---|---|---|---|
| 1 | IndividualPlus2011 | Plus | GPT-6.2 Sol | 2026-11-24 | 5h | "At launch, Sol 6.2 had a $11.75 allowance per 5-hour window ... decreased to $9.75" | n/s; Codex | https://www.reddit.com/r/codex/comments/1y4fuap/ | Title says "17%", body "15%" |
| 2 | IndividualPlus2011 | Plus | GPT-6.2 Sol | 2026-11-26 | 5h | "reduced from $11.75 to $9.40 (-17%) to $7.80 (another -17%) per 5-hour window" | n/s | https://www.reddit.com/r/codex/comments/1y62rne/ | S; $9.40 contradicts row 1's $9.75 |
| 3 | FinalEditor5344 | Plus | GPT-6.2 Sol | 2026-11-27 | weekly (runs in launch week, then Nov 26-27) | "a week of Plus covered about $71 of 6.2 Sol work at launch and about $53 now" | medium; Codex | https://www.reddit.com/r/codex/comments/1y753sp/ | Whole-percent meter; 2+2 runs |
| 4 | egomarker | Plus (five accounts) | Sol (from thread context) | 2026-11-26 | 5h, over 2 days | "The lowest i got for 5hr is $9.23 and the highest is $13.33." | n/s | comment on row 2's thread | M (model implicit) |
| 5 | sukazu | not stated | GPT-6.2 Sol | 2026-11-24 (reading on Thu 2026-11-19) | 5h (implied) | "ended up at 11.70 for sol 6.2" | n/s | comment on row 1's thread | T |
| 6 | Tenriffa | Plus | GPT-6.2 Sol | 2026-11-29 | 2026-11-28 08:12 to 11-29 10:20 UTC; 5h windows 07:32-12:32 and 12:38-17:38, plus a third | "2.02 million uncached input tokens", "178.36 million cached input tokens", "Approximately 342,000 output tokens"; windows at "100.5%" and "98.2%", third exhausted | medium, Standard speed; Codex Desktop | https://community.openai.com/t/codex-quota-consumption-since-nov-26-a-documented-analysis-of-761-model-calls-on-plus/1422616 | Token span does not align exactly with the windows |
| 7 | AI Coding Daily | Plus ($20) | GPT-6.2 Sol | page dated 2026-11-27 (run "5 days ago"; previous run "14 days ago") | 5h and weekly | Low "31% ... 5% ... $2.61"; Medium "48% ... 8% ... $4.12"; High "64% ... 10% ... $5.78". Previous run: Low 23%/4% for $2.66, Medium 39%/6% for $4.37, High 50%/8% for $6.01 | Low/Med/High; Codex | https://aicodingdaily.com/subscription-usage | B |
| 8 | AppropriateRanger401 | Plus | not stated | 2026-11-29 | weekly | "worth ~$190" before the patch; "the current $110" | n/s | https://www.reddit.com/r/codex/comments/1y8njch/ | M |
| 9 | egomarker | Plus | not stated | 2026-11-30 | 5h and weekly | "$12 per 15% of weekly limit (5hr). Which is like $80 per week." | n/s | comment on row 8's thread | M; S (row 4) |
| 10 | IndividualPlus2011 | Plus | GPT-6.2 Astra | 2026-11-26 | 5h | "Astra is only $5.80 per 5 hours." | n/s | row 2's URL | S |
| 11 | daichiyukine | Plus | GPT-6.2 Astra | 2026-11-30 (edited) | two full 5h windows; weekly extrapolated | "Run 1: $5.88 * Run 2: $5.55 * Average 5-hour allowance: $5.72 * Weekly allowance (extrapolated): $36.89" | medium; Codex | https://www.reddit.com/r/codex/comments/1y9cp9c/ | Priced by the observer at short-context rates |
| 12 | AI Coding Daily | Plus ($20) | GPT-6.2 Astra | about 2026-11-27 | 5h and weekly | Medium "120% 20% ... $7.26"; High "225% 35% ... $13.07" | Med/High | AI Coding Daily URL | B; 5h readings over 100% span resets |
| 13 | AI Coding Daily | Pro 100 | GPT-6.2 Astra | about 2026-11-18 (before the fix) | weekly | Medium "2% ... $9.58"; High "3% ... $14.36" | Med/High | AI Coding Daily URL | B; coarse whole-percent readings |
| 14 | areasofsimplex | "$200 plan", but also "I use an enterprise subscription" | GPT-6.2 Astra (max) | 2026-11-28 | weekly | "about 87 agent-hours (Astra 6.2, about 1.35B tokens)" on 11-21; "5 agent-hours of Astra 6.2 max used 18%" | max | https://www.reddit.com/r/codex/comments/1y77vza/ | T (tier ambiguous); tokens approximate |
| 15 | Pawel Huryn | Ultra 5x ($99.99) | Gemini 4 Neon | 2026-11-20 | monthly, scaled from weekly 1% ticks measured Nov 19-20 | "Google AI Ultra ($99.99): 25.8x on Gemini 4 Neon". Chart: "25.3–26.3×", "≈ $2,580 of API usage a month", "Likely 28–41×: the CLI's token counts read 10–38% low" | default settings; Antigravity CLI | https://x.com/PawelHuryn/status/2123650574373605874 | Self-flagged undercount; monthly figure extrapolated |
| 16 | Zydr114 | Ultra 5x | Gemini 4 Neon (Extra) | 2026-11-19 | weekly (a 50-minute session) | "consumed ~15% of my weekly Ultra 5x quota"; "~17.5M uncached input" | Extra; desktop app | https://discuss.ai.google.dev/t/bug-report-severe-server-side-implicit-cache-eviction-on-gemini-4-neon-64-5-miss-rate-at-400k-500k-context-95-redundant-uncached-input/202481 | Cache-read and output totals not given |
| 17 | soupslurprdev | Ultra 5x | "Gemini pool" | 2026-11-24 | weekly | "$565/wk, ~24× Gemini pool" | n/s | https://x.com/AdamHoltererer/status/2124931049327083971 (reply) | M |
| 18 | ferghost1 | Ultra 20x | gemini-4-neon (high and xhigh) | 2026-12-01 | 5h and weekly, at T+1h55m after a reset | weekly "4.37% used"; 5h "6.13% used"; tokens "2,008,841" uncached, "20,315,182" cache read, "285,546" output | high/xhigh; agy 1.5.20 | https://github.com/google-antigravity/antigravity-cli/issues/2086 | X |
| 19 | Kevin13 | Pro (paid student) | Gemini 4 Neon (High) | 2026-11-27 to 11-30 | weekly and 5h | Default agent: "$0.562", weekly "0.469%", 5h "1.87%". After the revert: "$1.20 of usage per 1% of the weekly limit". Custom agent: "~$20 used 72% of my weekly Gemini limit" | High; Antigravity CLI | https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231 (and topic 205982) | The 72% reading was taken during the 4x custom-agent episode |
| 20 | AI Coding Daily | Pro ($20) | Gemini 4 Neon | about 2026-11-26 | 5h and weekly | Medium "34% 8% ... $11.68"; High "64% 16% ... $19.10"; Xhigh "92% 21% ... $33.03" | Med/High/Xhigh | AI Coding Daily URL | B |
| 21 | Wokey | Pro; Ultra ($199.99 inferred) | Gemini models | current at 2026-12-02 | weekly and 5h | "AI Pro · per week≈ $92", "per 5 hours≈ $24"; "Ultra · per week≈ $1,300" | gateway accounts | https://wokey.ai/antigravity-limits | A; M; commercial |
| 22 | AdamHoltererer (mypriors) | Pro / Ultra 5x / Ultra 20x | Gemini 4 Neon | 2026-11-23 | monthly multiple | "21x $20 Pro 24x $100 Ultra 5x 48x $200 Ultra 20x"; "Neon preliminary" | n/s | https://x.com/AdamHoltererer/status/2124931049327083971 | A; method not published |
| 23 | crwddy | not stated | Gemini 4 Neon (High) | 2026-11-22 | 5h and weekly (about 3 h) | "48.7M uncached input, 39.6M cache read"; "the 5-hour quota plus ~58% of the weekly quota gone in about 3 hours" | High; desktop app | https://discuss.ai.google.dev/t/gemini-4-neon-high-cache-misses-on-unchanged-prefix-still-burn-quota-after-nov-21-fix-data-from-nov-22/203824 | T |
| 24 | ubelai | Ultra 20x | Gemini 4 Carbon (Low) | 2026-11-11 | 5h (a 158-second delta) | "+0.28242%" of the 5h meter; "@ `$2 / $10 / $0.10` (Launch): `$0.58`"; the observer's bucket model: "`$600` 5h capacity" | Low; desktop | https://www.reddit.com/r/google_antigravity/comments/1xt8owo/ | Bucket size is the observer's own derivation |
| 25 | ubelai | Ultra 20x | Carbon + Flash (5h); Carbon + Argon + Flash (week) | 2026-11-11 | 5h; weekly | "`$12.24` burned" vs "`5.78%` burned"; "`$392.20 / $2,400`" vs "`47.99%` burned" | Low, mixed | row 24's URL | M; S |
| 26 | Yiji_Kong | Ultra 5x ($100) | Gemini 4 Carbon (High) | 2026-11-13 | 5h and weekly | "Gemini 4 Carbon (High) 3.00x" of the published price, relative to Flash and Hydrogen at 1.00x | High | https://discuss.ai.google.dev/t/gemini-4-argon-draws-antigravity-quota-at-3x-gemini-3-8-flash-per-published-dollar-clean-a-b-same-bucket/196351/10 | R (a ratio, no dollar allowance) |
| 27 | Jane_FK | Pro | gemini-4-carbon | 2026-11-26 | weekly | "approximately 14 million tokens", "less than $12", "~27%" | app | https://discuss.ai.google.dev/t/google-ai-pro-gemini-4-carbon-14m-tokens-consumed-27-of-weekly-quota-api-equivalent-12-abnormal-metering/205746 | Price basis not stated |
| 28 | Jiarong_Van | Pro | Neon, switching to Carbon on Nov 28 | 2026-11-28 | weekly (one day) | "48.92M total tokens" consuming "40.74 percentage points"; "$17.02–$17.75"; implied cap "~$43.5–$45.7" | desktop app | https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490 | M |

Excluded as ineligible (no dollar or token figure tied to the meter):
- Percentage-only posts: BryanORourke (Ultra 20x, Neon), MrHangOut, Glittering-Neck-2505, Erdemozkan, and others.
- AI Coding Daily's Pro 100 Sol rows (meter at "<1%" or "1%") and its Carbon Pro row ("N/A" dollars).
- williamnie's #2086 body: plan tier not stated, and Neon and Hydrogen mixed.

**[arith]** Implied rates from the quoted figures:
- Row 7, per 5h: $8.42, $8.58 and $9.03 now; $11.57, $11.21 and $12.02 in the previous run.
- Rows 1-2 on the observer's 1/6 rule: $11.75 x 6 = $70.50 a week; $7.80 x 6 = $46.80.
- Row 6, priced at Sol API rates: $25.30 across about three windows, about $8.4 per window.
- Row 12, weekly: $36.3 and $37.3. Row 13, weekly: $479.
- Row 15: 25.8 x $99.99 = $2,579.74 a month.
- Row 16: at least $350 a week (counting uncached input only).
- Row 18, at Neon API rates: $13.36 in total, which is $217.9 per 5h and $305.7 per week.
- Row 19: $30.05 per 5h; $119.8 per week.
- Row 20: $29.8-$35.9 per 5h; $119-$157 per week.
- Row 24: $205.4 per 5h at the launch price. Row 25: $211.8 per 5h; $817.3 per week.
- Row 27: under $44.4 per week.

## Verification of the known reports

- **IndividualPlus2011** (Plus, Sol, $9.75 per 5h, 2026-11-24): verified verbatim. His 2026-11-26 follow-up gives $9.40 for the same step and $7.80 after the second email. Treat the two as conflicting readings by one observer.
- **Pawel Huryn** (Ultra 5x, Neon, ~$2,580 a month, self-flagged undercount): verified. The chart prints "≈ $2,580 of API usage a month" and "Likely 28–41×: the CLI's token counts read 10–38% low". The rate basis is $3/$15 ("It listed no promo when I measured (Nov 18)").
- **ubelai** (Ultra 20x, Carbon, $204-$212 per 5h, $816 a week): the post does not print these numbers. They are reproducible only as our arithmetic: $205.4-$211.8 and $817.3. The weekly figure mixes Carbon with Argon and Flash.
- **Yiji_Kong** ("Carbon metered at 3.00x Argon"): misstated. The post gives Carbon (High) at 3.00x **relative to Flash and Hydrogen**, with Argon also at 3.00x. That makes Carbon equal to Argon. It is a ratio, not an allowance.

## Per-cell verdicts

| Cell | Verdict |
|---|---|
| GPT-6.2 Sol x Plus | 5 independent eligible reports (IndividualPlus2011, FinalEditor5344, Tenriffa, egomarker [M], AI Coding Daily [B]), plus sukazu [T] and AppropriateRanger401 [M]. Values: launch $11.75 per 5h, 11.70, about $71 a week; after 2026-11-26, $9.75 / $9.40 / $7.80 per 5h, $9.23-$13.33 per 5h, about $53 a week, and ACD $4.12 at 48% of a 5h window. |
| GPT-6.2 Sol x Pro 100 | 0 eligible. ACD's rows only show "<1%" / "1%". |
| GPT-6.2 Sol x Pro 200 | 0. |
| GPT-6.2 Sol x Pro 500 | 0. |
| GPT-6.2 Astra x Plus | 3 independent eligible reports. Values: $5.80 per 5h (IndividualPlus2011); $5.88 and $5.55 per 5h, $36.89 a week extrapolated (daichiyukine); $7.26 at 20% and $13.07 at 35% of a week (ACD [B]). |
| GPT-6.2 Astra x Pro 100 | 1 report (ACD [B], before the fix): $9.58 at 2% and $14.36 at 3% of a week. |
| GPT-6.2 Astra x Pro 200 | 1 flagged report (areasofsimplex [T]): about 1.35B tokens per weekly limit; 18% used in 5 agent-hours. |
| GPT-6.2 Astra x Pro 500 | 0. |
| Gemini 4 Neon x Pro | 2 independent eligible reports (Kevin13; ACD [B]), plus aggregators. Values: $1.20 per 1% of the weekly limit; $0.562 for 1.87% of a 5h window; ACD $11.68 at 34% / 8%, $19.10 at 64% / 16%, $33.03 at 92% / 21%. Aggregators: Wokey $92 a week; Holtererer 21x. |
| Gemini 4 Neon x Ultra 5x | 2 independent eligible reports (Huryn; Zydr114, partial). Values: 25.8x, about $2,580 a month (self-flagged low); about 15% of a week for about 17.5M uncached input. Also soupslurprdev [M] at $565 a week, and Holtererer 24x [A]. |
| Gemini 4 Neon x Ultra 20x | 1 eligible report (ferghost1 [X]): 6.13% of a 5h window and 4.37% of a week for 2.0M uncached, 20.3M cache-read and 0.29M output tokens. Aggregators: Wokey $1,300 a week; Holtererer 48x. These disagree with ferghost1 by about 4x. |
| Gemini 4 Carbon x Pro | 2 flagged reports (Jane_FK; Jiarong_Van [M]). Values: under $12 for about 27% of a week; implied cap about $43.5-$45.7 a week. |
| Gemini 4 Carbon x Ultra 5x | 0 in dollars. Yiji_Kong [R] gives only the 3.00x ratio. |
| Gemini 4 Carbon x Ultra 20x | 1 report (ubelai), no second observer. Values: $0.58 at launch price for 0.28242% of a 5h window; $12.24 for 5.78% [M]; $392.20 for 47.99% of a week [M]. |
| Muse Ember x Everyday / High / Power / Maximum | 0 (not found). Huryn's Muse Code High figure is for Muse Spark 1.3, measured Oct 1. |

The ladder report for this stage is `research_report.md`. Decision and gaps are in `decision-record.md` and `handoff.md`.
