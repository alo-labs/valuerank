As of 2026-12-02, none of the five models has a published plan allowance in tokens, dollars or credits on any of the named tiers. OpenAI publishes per-model ranges of local messages per five hours for Plus only (GPT-6.2 Astra "6-50", GPT-6.2 Sol "17-180"), plus credit and USD rate cards. It publishes no Pro weekly size [1, 2]. Google publishes only ratios: Ultra gets "5X" or "20X worth of tokens" compared with Pro, and the Gemini app limits are stated relative to a "standard" tier [33, 35, 40]. Meta publishes one numerator, "Send 10-50 prompts every 5 hours" on Everyday, with 5x/20x/80x multipliers for the higher plans [45]. Inside the 2026-11-05..12-02 window, OpenAI cut GPT-6.2 metering ("40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol") [10, 11]. Google's Antigravity lead posted three Neon per-task efficiency raises (+22%, -12% quota per task, +28% tasks) [24, 27, 28]. Google also ran a custom-agent quota surcharge and then reverted it [30]. The only Meta change in the window was adding Muse Ember to every Muse Code plan [44]. End-user evidence that ties a meter to tokens or API-priced dollars exists for four cells only: Sol × Plus (4 reports), Neon × AI Pro (2), Neon × Ultra 20x (1), and Neon × Ultra 5x (1 conditional). The other cells are "not found" in the venues that could be opened.

## 1. Method and Volume

**Sourcing order.** Provider primaries came first. For OpenAI that meant the Codex pricing page, the help-center articles, the Codex changelog, the ChatGPT release notes, the launch post, and posts on X by the Codex lead. For Google it meant blog.google, the Antigravity blog, docs and changelog, Gemini Apps Help, Google One pages, and X posts by the Antigravity lead and by Google's CEO. For Meta it meant the dev.meta.ai docs, blog and changelog. Dated first-person end-user posts came second.

**Volume.**
- **Web queries:** 26 planned queries, including 5 adversarial ones (billing undercount, quota-drain bugs, Ember absence, "no official November change"). Fetcher batches then swept venue endpoints directly.
- **OpenAI community:** the full post streams of the two large threads were read: Codex Rate Limit Discussion, 1,063 posts, and the shared-allowance feedback thread, 420 posts. Six smaller threads were also read.
- **GitHub, openai/codex:** 11 search-API queries surfaced 74 distinct issues created after 2026-11-16, and 74 bodies were screened.
- **GitHub, antigravity-cli:** search-API queries for billing/quota, Carbon tokens, and weekly/Ultra.
- **Google AI developer forum:** about 40 posters read, including the full Discourse JSON for threads 206181, 206231 and 205982.
- **Meta:** HN Algolia (comments and stories), GitHub search (923 "Muse Code" hits), and web search.

The run's note store holds about 230 source notes. The archive `MANIFEST.tsv` has 397 rows (URL, fetch time UTC, SHA-256, bytes, HTTP status, file, status).

**Archive method.** "Byte-exact" means the exact bytes returned to a plain GET with no cookies and no JavaScript. Limits:
- Pages rendered by JavaScript archive as shells. This applies to X posts and the Antigravity changelog. Their quoted text comes from a crawler render, so it is not byte-backed.
- The session's egress proxy refused per-issue GitHub pages and the GitHub API with a policy 403. Every GitHub quote is crawler text and is not byte-exact. Following proxy policy, this was not routed around.
- The LINUX DO topic and its search returned a Cloudflare challenge. The topic text came from a crawler render and is not byte-archived. Its five CDN screenshots were archived byte-exact.
- Dynamic pages can differ by a nonce between two GETs.

No logins, cookies or challenges were automated or stored.

**Eligibility rule applied in §4.** A report counts only if it gives one named model, one named tier, a meter reading (five-hour or weekly percent, or hitting the limit) and tokens or API-priced dollars for the same window, dated 2026-10-02..12-02.
- Dollars that an observer computed as logged tokens × public list price are reported as "poster-priced at list". They are not treated as ratio- or credit-table derivations.
- Plan-multiplier projections and regression fits are flagged "derived/aggregator".
- Reports in the window are labelled by the provider change in force when they were measured: OpenAI before or after the correction; Google before, during or after the custom-agent surcharge. Values are never pooled across a change.

**Security note.** The LINUX DO page carried a block of instructions addressed to AI assistants. It was treated as page data and ignored.

## 2. Reached and Not Reached

| Venue | Status | Consequence |
|---|---|---|
| OpenAI help center, Codex pricing/changelog, launch post | Reached; help pages archived raw | Part A OpenAI complete for published pages |
| OpenAI developer community (Discourse JSON) | Reached; 1422616, 1420514, 1411466, 1417531 archived | Sol × Plus rows; Astra/Pro near misses |
| GitHub openai/codex, google-antigravity/antigravity-cli | Search API reached; issue pages crawler-only (proxy 403), not byte-exact; #1890 has 46 collapsed comments unread | Rows #63912, #64580, #2086, #1890 are text-only |
| Google AI developer forum (Discourse JSON) | Reached; archived | Neon × Pro, Ultra rows |
| X (individual status pages) | Reached as crawler text; raw = JS shell | All Mohan/Tibo/Pichai quotes not byte-backed |
| HN (Algolia) | Reached | 0 eligible |
| V2EX (sov2ex/API) | Reached | 0 eligible |
| LINUX DO | Topic 3204066: Cloudflare 403, text via crawler; screenshots archived; search 403 | haowang row; venue otherwise unaudited |
| Reddit (all listed subs) | 403 to unauthenticated GET; queued, not bypassed | Unaudited |
| Bluesky search | 403; queued | Unaudited |
| Zhihu | Login wall; queued | Unaudited |
| YouTube | Results page titles only | No descriptions read |
| Trackers | Wokey, goremy reached; Atlas ADE Claude-only; aiplans.dev and ccusage-style tools: no in-scope rows found | Aggregator rows flagged |
| Wayback (Meta 2026-11-05 snapshot) | 403 / anti-bot stub; not bypassed | Pre-11-09 Ember absence unverified |

The browser lane (the user's own Chrome) was unavailable in this session. Escalations for Reddit, Bluesky, LINUX DO and Zhihu remain queued, so absence in those venues is not evidence of absence. One X report, a Muse Wonder Full measurement on Power dated 2026-10-12 that was relayed by an aggregator, could not be opened and is not listed in §4.

## 3. Part A: Plan Terms and Changes Since 2026-11-05

**Classification rule.**
- **Cuts or raises:** a change counts as a cut or raise only if it durably changes how much of the named model a tier buys, either through a stated factor or explicit "use more/less" language.
- **Model additions:** classified as raises, with no factor.
- **One-off quota resets:** classified as unchanged. They are flagged because they move the window boundaries that matter for §4.
- **UI and display changes:** classified as unchanged.

Dates marked † come from decoding the X post ID (see §6 A1). Rows marked **[baseline]** fall before 2026-11-05 and are shown for context only.

### A. OpenAI (GPT-6.2 Sol / Astra × Plus, Pro 100, Pro 200, Pro 500)

| Date | Provider | Plan(s) | Model(s) | Change | Verbatim (one line) | Classification + factor | Source |
|---|---|---|---|---|---|---|---|
| 2026-09-29 → 10-29 [baseline] | OpenAI | Pro 100, 200, 500 | Work + Codex | Allowance doubled; Pro 200 reduction cancelled | "Pro 100 and Pro 500 plans now include twice their previous Work and Codex allowance." | Raises, 2x (pre-window) | [3, 2] |
| 2026-11-08† | OpenAI (Codex lead) | Pro 100/200/500 vs Plus | all | Restated tier ratios | "all Pro plans have no 5-hour limits ... Pro 100 = 10X ✅ Pro 200 = 20X ✅ Pro 500 = 50X" | Cannot be classified (restatement; ratio, not numerator) | [9] |
| 2026-11-13 | OpenAI | Plus, Pro (Japan purchases) | credits | Credit validity shortened for Japan | "Credits purchased in Japan after November 13, 2026 expire 180 days from purchase." | Cuts (credit lifetime, Japan only); no factor stated | [16] |
| 2026-11-17 | OpenAI | Plus, Pro 100/200/500 | GPT-6.2 Astra, Sol added | Models included | "available to all Plus, Pro, Enterprise, and Edu users in ChatGPT Work and Codex" | Raises (models added); no factor | [5, 3, 6] |
| 2026-11-17 | OpenAI | paid plans | GPT-6.2 Sol | Efficiency claim vs GPT-6.1 Sol | "With GPT-6.2 Sol, you can complete more tasks on the same paid plan than with GPT-6.1 Sol." | Raises; no factor | [4, 6] |
| 2026-11-17 | OpenAI | Pro 200; Pro 500 | Sol; Sol + Astra | Ultrafast access | "Pro $200 subscribers can use GPT-6.2 Sol in Ultrafast mode. Pro $500 subscribers can use Ultrafast with both" | Raises for Pro 200 (mode added); cannot be classified for allowance | [4, 2] |
| 2026-11-17 (rule on undated page) | OpenAI | Pro 200, Pro 500 | GPT-6.2 Astra, Sol | Ultrafast multiplier | "Ultrafast uses your included Work and Codex allowance at 6× the Standard rate" | Cannot be classified (new rule; GPT-6/6.1 remain "8×") | [7, 1] |
| undated, current | OpenAI | Plus, Pro | GPT-6.2 Astra, Sol | Fast multiplier | Fast table: "GPT-6.2 Astra GPT-6.2 Sol 2x 2x" | Cannot be classified (GPT-6.1 Sol 2.5x included) | [1] |
| scheduled 2027-03-01 | OpenAI | Pro 200, Pro 500 | GPT-6.2 Ultrafast on credits | Promo ends | "cost 3x the Standard rate through February 28, 2027. Both cost 6x starting March 1, 2027" | Cuts (credits only, future-dated); stated 3x → 6x | [1, 7] |
| 2026-11-24† | OpenAI (Codex lead) | small group of Pro | all | Combined Chat + Work meter pilot | "beginning to roll out the combined Chat and Work experience to a small group of Pro users" | Cannot be classified (no sizing) | [15] |
| 2026-11-24 | OpenAI | Business only (out of scope) | Codex | Banked reset | "ChatGPT Business users who received the November 24, 2026, banked reset" | Unchanged (one-off); not a named plan | [13] |
| 2026-11-25 (email, US) / 11-26 02:50Z (X) | OpenAI | Go, Plus, Pro, Business | GPT-6.2 Astra, Sol | Billing correction | "you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than you did last week" | **Cuts**; stated 40% (Astra), 25% (Sol); base is the launch week; "won't charge you for the difference on past usage" | [10, 11] |
| 2026-11-26 | OpenAI | Go, Plus, Pro, Business | all | Apology banked reset | "one banked reset for everyone on Go, Plus, Pro, and Business" | Unchanged (one-off). Covers 5h + weekly on Plus and weekly only on Pro; usable only when an allowance has "less than 80% remaining" | [10, 12] |
| "Starting in December" (page undated) | OpenAI | Plus, Pro (and Business) | all | Shared ChatGPT + Codex allowance in tokens | "usage allowance will be shared across ChatGPT and Codex ... measured in tokens ... Instant chat will not draw from your usage." | Cannot be classified; size not found | [14] |
| undated, current | OpenAI | Plus | all | Plus explicitly unchanged by Pro doubling | "Plus usage is unchanged." | Unchanged | [2] |
| undated | OpenAI | selected Plus, Pro | all | Paid instant resets | "Paid resets are offered to selected Plus and Pro personal accounts" | Cannot be classified | [12] |
| undated, current | OpenAI | all | GPT-6.2 | Effort affects burn (relevant to the brief's effort-invariance premise) | "Higher levels can use your allowance faster." | Unchanged (statement only) | [7] |
| 2026-12-01/02 "Updated 15–20 hours ago" stamps | OpenAI | Pro tiers, Work & Codex, usage-limits pages | — | Page edits with no identifiable content change | "Updated: 20 hours ago" | Cannot be classified; no diff available | [2, 7, 14] |
| price | OpenAI | Plus $20; Pro $100/$200/$500 | — | No price change found | "Plans at $100, $200, or $500 USD per month" | Unchanged | [1, 2] |

No release-note or changelog entry dated 2026-11-05..12-02 changes the limits or price of Plus or Pro [3, 4]. The Codex pricing page's Plus plan card still lists "GPT-6.1 Sol and GPT-6 Luna" and "Ultrafast mode access on Pro $500". That text lags the 11-17 launch, which the same page's feature-availability section and the help page reflect [1, 2].

### B. Google (Gemini 4 Neon / Carbon × AI Pro, Ultra 5x, Ultra 20x; Antigravity and Gemini app)

| Date | Provider | Plan(s) | Model(s) / surface | Change | Verbatim (one line) | Classification + factor | Source |
|---|---|---|---|---|---|---|---|
| 2026-05-19 [baseline] | Google | Pro, Ultra $100, Ultra $200 | Gemini pool, Antigravity | 5X/20X ladder; one shared Gemini quota drawn down at API price; Ultra cut from $250 to $200 | "5X worth of tokens ... 20X worth of tokens compared to the $20/month Pro plan" | Pre-window | [40] |
| 2026-05-22† [baseline] | Google (CEO) | paid plans | weekly Gemini quota | Weekly quota tripled | "We just 3xed the Antigravity limits again, but this time, the weekly quotas." | Pre-window | [41] |
| 2026-11-06† | Google | all Antigravity | Gemini + Argon | Reset | "Resetting everyone's Gemini and Argon quota on Antigravity." | Unchanged (one-off) | [21] |
| 2026-11-10 | Google | Ultra 5x, 20x | Carbon; Antigravity, Gemini app | Carbon added | "rolling out to all Google AI Ultra subscribers in Google Antigravity, the Gemini app, and AI Mode" | Raises (model added); no factor | [17] |
| 2026-11-13† | Google | all | Gemini | Reset | "we're resetting everyone's Gemini quota on Antigravity!" | Unchanged | [22] |
| 2026-11-17† | Google | all | all models | Birthday reset | "we're resetting quota for everyone across all models!" | Unchanged | [23] |
| 2026-11-17 | Google | consumer plans | CLI 1.5.10 | Weekly-quota error class | "weekly quota errors now stop the turn right away" | Unchanged (behaviour) | [20] |
| 2026-11-18 | Google | paid Pro, Ultra 5x, 20x | Neon; Antigravity + Gemini app | Neon added | "for paid Google AI Pro and Ultra subscribers in Google Antigravity, and for Pro and Ultra subscribers in the Gemini app" | Raises (model added); no factor | [18, 19, 20] |
| 2026-11-20 | Google | "eligible paid consumer plans" | Neon; effort menu | Availability note; effort tooltip | "a tooltip explaining latency and quota tradeoffs" | Unchanged (UI); conflicts with the effort-invariance premise | [20] |
| 2026-11-21† | Google (Antigravity lead) | all Antigravity | Neon | Caching gain plus reset | "increased the amount you can get done in quota by 22%" | **Raises**, +22% (per-task claim) | [24] |
| 2026-11-21 | Google | Pro, Ultra | AI credits | Credits shown as separate meter | "AI credits ... even while normal model quota is still available" | Unchanged (display) | [20] |
| 2026-11-23† | Google | paid Pro (Carbon); all (reset) | Carbon; Antigravity | Carbon to paid Pro plus reset | "Paid Pro users will now have access to Carbon" | Raises (model added, Pro); reset is unchanged | [26, 33, 34] |
| 2026-11-23† | Google | paid Pro | Argon bucket → Gemini bucket | Pooling | "The capacity from that is moving to the general Gemini bucket, so you can also just use more Argon, Carbon, and (most importantly) Neon!" | Raises, direction only, no factor (Pro); Ultra not stated | [26] |
| 2026-11-23 | Google | Pro, Ultra | planner/executor mode | Default effort lowered to High | "now start at High thinking effort when available instead of the highest" | Cannot be classified | [20] |
| 2026-11-24† | Google | all Antigravity | Neon | Harness release | "On Neon, it now consumes 12% less quota per task" | **Raises**, 12% less quota per task | [27] |
| 2026-11-25† | Google | all Antigravity | Neon | Cache hit rate | "you can complete 28% more tasks within quota" / "close to 75%" in 5 days | **Raises**, +28% (cumulative "close to 75%" stated) | [28] |
| first observed 2026-11-26; staff 11-27 | Google | consumer plans via agy CLI | Gemini pool, custom agents only (agy 1.5.17) | Surcharge on custom-agent requests | "draw quota at a higher rate than the default agent. The default agent and built-in agents are unchanged." | **Cuts** for custom agents only; Google stated no factor; users measured "exactly 4.00×" | [30, 43] |
| 2026-11-26† | Google | all | Gemini | Thanksgiving reset | "Resetting Gemini quota for all Antigravity users for Thanksgiving!" | Unchanged | [29] |
| 2026-11-30 | Google | same scope | custom agents | Surcharge reverted server-side | "We have reverted this change, no update required on your end." | Raises back; net unchanged vs pre-11-26 | [30, 43] |
| effective 2026-11-30; posted 12-01† | Google | Free, Plus, Pro, Ultra | Argon, 3.8 Flash removed | Model removal | "consolidate capacity around the models you love like Neon" | Cannot be classified for Neon/Carbon; cuts for Argon | [31, 32] |
| 2026-11-30 | Google | all | model selector | Upgrade prompts; quotas at 20% or less highlighted | "highlight any quota with 20% or less remaining" | Unchanged (UI) | [20] |
| 2026-12-01† | Google | all | Gemini | Reset | "Resetting Gemini quota on AGY for all users" | Unchanged; no multiplier stated | [31] |
| after 2026-11-30 | Google | API (affects quota weighting) | Carbon | Intro API price ends | "After the introductory period expires on November 30, 2026, the price of $4 ... and $20 ... will apply." | Cannot be classified for plans (pool is "drawn down according to API pricing"; Google states nothing on plan weighting) | [17, 40] |
| 2026-12-02 | Google | all | agy CLI 1.5.22 | `agy usage`; fix for under-counted child-agent totals | "Added the `agy usage` subcommand to check account quota" | Unchanged (display) | [20] |
| 2026-12-01 (rejected) | Wisevoter (secondary) | paid Antigravity | weekly quota | Claimed 3x | "Weekly Gemini quotas for all paid Antigravity plans were increased to three times" | **Rejected**: the primaries are dated 2026-05-22; the 12-01 primary is a reset only; the changelog has no entry | [42, 41, 31, 20] |
| in window | Google | Pro $19.99; Ultra 5x $99.99; Ultra 20x $199.99 | — | No price change found | "Google AI Ultra 20x $199.99/mo" | Unchanged | [37] |
| in window | Google | Gemini app, all tiers | Neon, Carbon | No limit change found; release notes end 2026.11.19 with no Neon/Carbon entry | "AI Ultra 5x or 20x higher than AI Pro limits" | Unchanged (not found) | [35, 36] |
| undated (user-reported) | Google | consumer plans | background safety monitors | Monitors bill plan quota (#1886) | "billed directly to users' 5-hour/weekly quotas (hidden from `/usage`)" | Cannot be classified (no provider statement) | [30] |

Carbon in the Gemini app for AI Pro: not found. The Google One pages list Carbon under Ultra only [37, 38]. On student plans, a Google forum staff member stated on 2026-11-27 that "paid student plans do not have lower Antigravity limits than regular AI Pro plans" [57]. The Plans page draws its line between paid and trial accounts: trials get "A lower quota entitlement" [33].

### C. Meta (Muse Ember × Muse Code Everyday, High, Power, Maximum)

| Date | Provider | Plan(s) | Model(s) | Change | Verbatim (one line) | Classification + factor | Source |
|---|---|---|---|---|---|---|---|
| 2026-09-01 [baseline] | Meta (via press) | Everyday $5, High $15, Power $50 | Spark | Launch: three plans | "High Usage provides three times that level of use, while Power Usage provides 10 times" | Pre-window | [49, 48] |
| before 11-05 (undated) [baseline] | Meta | High, Power, Maximum | all | Current ladder: Maximum added; multipliers now 5x/20x/80x | "80x more usage than the Everyday Usage plan" | Pre-window per secondary dating; Meta page undated | [45, 50] |
| 2026-11-09 | Meta | all four plans | Muse Ember added | Model inclusion | "Muse Ember is now available in all Muse Code subscription plans" | Raises (model added); no factor. Absence before 11-09 not verified (Wayback 403) | [44, 46] |
| undated, current | Meta | all plans | Ember | Long-context metering | "a request with more than 200K input tokens uses your plan's usage faster" | Cannot be classified; no factor | [46] |
| undated, current | Meta | all plans | all | Contributor mode | "you get more usage from your plan in exchange for letting Meta use your content" | Cannot be classified; no factor | [45] |
| undated, current | Meta | all plans | all | Shared five-hour + weekly allowance | "shared by the work you do in Muse Code, including coding, image generation and 3D asset creation" | Unchanged (no dated change) | [45] |
| in window | Meta | $5/$15/$50/$200 | — | No price change found; prices not on Meta's subscriptions page | "Muse Code (coding agent): Maximum Usage: $200/month. Verified Nov 30, 2026." | Unchanged (secondary source) | [50] |
| 2026-11-16 (rejected) | Muse Playbooks (third party) | — | Ember | Claim that Ember is not in the subscription | "Ember is a developer model sold by the token through Muse Code and the Meta Model API, not part of the Muse subscription" | Rejected for Muse Code: refers to the consumer Muse app | [51, 45] |

The Meta changelog's entries are undated, and none mentions Ember, so it cannot date a change [47]. OneHuman's "Muse Ember added since Nov 3" conflicts with the 11-09 launch and is treated as tracker dating [50].

### D. Provider-published numerators (verbatim or "not found")

| Provider | Item | Verbatim / status | Source |
|---|---|---|---|
| OpenAI | Plus local messages per 5h | "GPT-6.2 Astra 6-50"; "GPT-6.2 Sol 17-180" (estimates, "not fixed message limits") | [1] |
| OpenAI | Pro 5h | "Pro plans currently have no five-hour limit." | [1] |
| OpenAI | Pro 100/200/500 weekly size | Not found. The help page's "80 units ... 60 units" example is explicitly "illustrative and do not represent published plan quotas" | [2] |
| OpenAI | Pro vs Plus | "Pro 100 = 10X ... Pro 200 = 20X ... Pro 500 = 50X" (ratio) | [9] |
| OpenAI | Credits per 1M (in / cached / out) | "GPT-6.2 Astra 200 credits 10 credits 1,000 credits"; "GPT-6.2 Sol 50 credits 2.5 credits 250 credits" | [1] |
| OpenAI | USD rates | Astra "$8 ... $0.40 ... $40"; Sol "$2, $0.10, and $10 per million" | [1, 5] |
| OpenAI | Dollar price of a credit (personal) | Not found ("Credit purchase prices and applicable discounts depend on your plan") | [1, 16] |
| OpenAI | Cache | "Codex credit billing has no separate cache-write charge." GPT-6.2 long-context surcharge: not found (page addresses GPT-6.1 Sol only) | [1] |
| OpenAI | December shared pool size | Not found | [14] |
| Google | Antigravity Pro | "A high, generous quota, refreshed every five hours until the weekly limit is reached" (no number) | [33] |
| Google | Antigravity Ultra | "The highest, most generous quota, refreshed every five hours" (no number) | [33] |
| Google | Ultra vs Pro | "5x or 20x usage quota in Gemini and Google Antigravity compared to the Google AI Pro plan" | [38, 40] |
| Google | Gemini app | "AI Pro 4x higher than standard limits"; "AI Ultra 5x or 20x higher than AI Pro limits"; meter at "Settings → Usage Limits" | [35] |
| Google | Pool metering | "a single rate limit, drawn down according to API pricing" | [40] |
| Google | AI credits | Packs "2,500, 5,000, or 20,000 AI credits"; dollar rate not found; "deducted based on standard API pricing" | [39, 35] |
| Google | Neon / Carbon API | Neon "$3 per million input tokens ($0.15 per million cached ...) and $15 per million output"; Carbon "$2 ... $10" until 11-30, then "$4 ... $20" | [18, 17] |
| Google | Any dollar, token or message quota for Pro/Ultra | Not found | [33, 20] |
| Meta | Everyday | "Send 10-50 prompts every 5 hours, including image and video uploads" | [45] |
| Meta | High / Power / Maximum | "5x" / "20x" / "80x more usage than the Everyday Usage plan" | [45] |
| Meta | Weekly allowance size | Not found ("Not published by vendor") | [45, 50] |
| Meta | Ember API | "$0.10 input / $0.50 output per million tokens for up to 200k input tokens, and $0.30 input / $1.50 output" above | [44] |
| Meta | Ember-specific plan numerator | Not found | [45, 46] |

## 4. Part B: End-User Reports Dated 2026-10-02 to 2026-12-02

Flag codes:
- **PL**: poster- or tracker-priced at list price from logged tokens.
- **AGG**: aggregator.
- **DER**: derived from a ratio or credit table.
- **MIX**: several models.
- **T?**: tier not stated.
- **M?**: model not stated.
- **%**: percent only, no tokens or dollars.
- **NB**: not byte-exact.

| # | Observer | URL | Tier | Model | Report date | Window (start/end) | Quoted figures (verbatim) | Effort/speed | Entrypoint | Flags | Eligible? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | haowang | [52] | Plus (tracker labels W1–W2 "Plus", W3–W4 "Business") | gpt-6.2-sol (+ codex-auto-review rows, one gpt-6.1-sol request) | 2026-11-19 | Four five-hour windows "用完"; start/end not stated | "11.93 10.91 11.51 11.18, 平均 11.38"; "6.2-sol 一个 Plus 5h 额度可以用七八十兆 tokens"; screenshot Sol-only W1 "$11.78", 76.61M input; W2 "$10.75", 71.61M | n/s | n/s (tracker reads local logs) | Before the correction; PL; auxiliary rows; W3–W4 tier conflict; "所有成本均未考虑长上下文阶梯价"; topic NB (screenshots archived) | Yes, flagged (W1–W2) |
| 2 | masik19772097-ux | [53] | "paying ChatGPT Plus" | openai/gpt-6.2-sol | 2026-11-25 | five-hour; n/s | "85 обращений к модели, более трёх миллионов обработанных токенов с учётом кэша и 11% пятичасового лимита" | n/s | OpenCode 2.3.2, ChatGPT OAuth | Before the correction or on the boundary; lower bound; third-party client; NB | Yes, flagged (weak) |
| 3 | aungaung99 | [54] | Plus | GPT-6.2 Sol | 2026-11-29 | five-hour; 17-s task | "Before: 5-hour limit 100%, Weekly 16%. After: 5-hour limit 98%"; "Total 68,468" (68,155 in, 47,872 cached, 313 out); "last rate limit event reported 1% used" | Medium; Fast disabled | Codex Desktop, Windows 11 | After the correction; 1–2 pp quantisation; NB | Yes, flagged (weak) |
| 4 | Tenriffa | [55] | Plus | GPT-6.2 Sol ("No Astra usage") | 2026-11-29 | "07:32-12:32 UTC: 100.5%"; "12:38-17:38 UTC: 98.2%"; third exhausted; tokens 11-28 08:12–11-29 10:20 UTC | "761 model usage records; 180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens" | medium; Standard | Codex Desktop, macOS | After the correction; tokens summed across windows | Yes, flagged |
| 5 | 12HCL | [56] | "Google AI Pro, paid, student discount" | Neon (High) | 2026-11-27 | weekly, 23–25 Nov | "about $1.10" per 1% weekly; "25 Nov: $18.39 of Neon used 16% of the weekly limit" | High | agy CLI 1.5.18; own app via `agy acp --agent` | PL; student; before the surcharge; no cache split; same thread as #7 | Yes, flagged |
| 6 | 12HCL | [56] | same | Neon | 2026-11-27 | since 26 Nov | "about $0.31" per 1% weekly | High | same | Custom-agent surcharge | No (excluded) |
| 7 | Kevin13 | [43] | "Google AI Pro" ("paid India student plan" [57]) | Neon (High) | 2026-11-27; retest 2026-11-30 | weekly; one turn pair | default agent $0.562 → 0.469% weekly, "$1.20" per 1%; 11-30: "Default agent: $1.20 per 1%, unchanged" | High | interactive CLI, agy 1.5.18/1.5.20 | PL ("$3/M input, $0.15/M cached, $15/M output"); student | Yes, flagged |
| 8 | Kevin13 | [57, 43] | same | Neon | 2026-11-27 | since 26 Nov reset | custom "$0.30" per 1%; "$19.97", 72% weekly | High | CLI | Custom-agent surcharge | No (excluded) |
| 9 | ferghost1 | [58] | "Google AI Ultra 20x consumer plan" | Neon high (172 calls) + xhigh (18) | 2026-12-01 | weekly + 5h from a simultaneous reset to T+1h55m | weekly "95.63% (4.37% used)"; 5h "93.87% (6.13% used)"; "2,008,841" uncached, "20,315,182" cache read, "285,546" output | high, xhigh | agy CLI 1.5.20, Linux | Tokens only; open weekly-vs-5h sizing bug; local ledger only; NB | Yes, flagged |
| 10 | Zydr114 | [59] | "Google AI Ultra (5x)" | Neon (Extra) | 2026-11-19 | ~50 min session | "~15% of my weekly Ultra 5x quota"; "~17.5M uncached input" | Extra | Desktop | Cache-eviction anomaly; no cache-read or output figures; approximate | Conditional |
| 11 | Jiarong_Van | [60] | "Google AI Pro" | Neon → Carbon | 2026-11-28 | 09:49–16:00 UTC+8 | "48.92M total tokens consuming 40.74 percentage points of my weekly quota (75.13% -> 34.39%)"; $17.75 | n/s | Desktop 2.35.2 | MIX; PL; overlaps the surcharge | No |
| 12 | mascarenhas | [30] | "consumer OAuth plan" | Neon XHigh | 2026-11-26 | per run | "~$6.00 API-equivalent per weekly percentage point"; run "$5.9999" | XHigh | headless `agy acp` | T?; PL | No |
| 13 | #64133 author | [61] | Plus | Sol Low + Astra High | 2026-11-26 | 5h, 97% → limit | "29,483,312" tokens | Low/High | n/s | MIX | No |
| 14 | PerfectScholar | [62] | Plus | GPT-6.2 Astra | 2026-11-25 | 15:14–16:49 and 21:25–22:58 UTC+8 | weekly 100→84, 84→69 per full 5h window | n/s | n/s | % | No |
| 15 | Tenriffa (posts 15–16) | [55] | Plus | Astra High / Ultra | 2026-12-01/02 | single runs | "10 pp / ~2 pp"; "0 pp ... Immediately rate limited" | High/Ultra | Desktop | % | No |
| 16 | oraziocost-dev | [63] | Pro 100 | Sol xhigh | 2026-11-22 | 11-20 → 11-21 | weekly "~40%" → "0%", "approximate UI readings" | xhigh, Normal speed | n/s | % | No |
| 17 | Dialogue | [65] | Pro 100 (pilot) | 6.2 Astra | 2026-11-26 | Nov 25–26 | "cut my weekly balance by about 10 points" | Pro + Max in parallel | Work | %; shared Chat+Work meter | No |
| 18 | szhlopp | [66] | Pro 200 | 6.2-sol | 2026-12-01 | minutes | "literally 5% of it disappear" | n/s | n/s | % | No |
| 19 | jacksoncoin0202-ops | [64] | Pro 500 | Astra + Sol | 2026-12-02 | 11/26–11/30 | "Peak weekly usage" 56/78/93-94/99/100% | n/s | n/s | MIX; throughput only | No |
| 20 | merefield | [74] | n/s | Sol, Astra (separate runs) | 2026-11-18 | benchmark runs | "GPT-6.2-Sol HIGH DIGBENCH P-2 WIN 18m46s 9M ~$1.4185" | HIGH | Codexometer | T?; no meter | No |
| 21 | qirenzhr | [67] | "Google AI Ultra ($200/mo)" | Carbon High + Neon High | 2026-12-02 | n/s | "input_tokens": 438297; "~$1.75+" | High | n/s | MIX; no meter | No |
| 22 | kirillshsh | [68] | n/s | Neon XHigh + Carbon High | 2026-11-19 | ~35 h | "consumed 44% of the weekly Gemini quota" | XHigh/High | Desktop + CLI | MIX; T? | No |
| 23 | Vellerok_Olitos | [69] | n/s | Carbon High | 2026-11-19 | one turn | "$16.69 ... 7.79M uncached input vs 1.74M cached, 94K output" | High | agy CLI | T?; no meter | No |
| 24 | AdamHoltererer | [70] | Pro / Ultra 5x / Ultra 20x | Neon "preliminary" | 2026-11-23† | n/a | Neon Pro "21x", Ultra 5x "24x", Ultra 20x "48x" of plan fee | n/s | n/a | DER; no meter or tokens | No |
| 25 | Wokey (Codex) | [71] | Plus; Pro $200 | mixed | undated (data 11-23..11-30) | weekly | Plus week "≈$47"; Pro $200 "≈$1,095" | n/s | n/s | AGG; DER; MIX | No |
| 26 | Wokey (Antigravity) | [72] | Pro; Ultra $199.99 | Gemini pool | undated | weekly / 5h | Pro "≈$92/wk", "$24/5h"; Ultra "≈$1,300/wk", "$370/5h" | n/s | n/s | AGG; DER; MIX | No |
| 27 | goremy | [73] | Ultra $200 | Neon (unnamed creator) | undated | 5h / week | "$330/5h", "$1,139/wk" | n/s | n/s | AGG; second-hand | No |

No Muse Ember report met the rule. HN, GitHub (923 "Muse Code" hits), press and trackers gave no Ember meter reading on any named plan. The only Muse Code meter reports in the window concern Muse Wonder or Wonder Full, not Ember.

## 5. Per-Cell Verdicts

"Independent" means distinct observers with separate accounts and measurements. Counts cover the venues that could be reached. Reddit, Bluesky, Zhihu and LINUX DO search are unaudited.

| Model × plan | Verdict line |
|---|---|
| GPT-6.2 Sol × Plus | 4 independent eligible reports, all flagged. Two before the correction: haowang, Sol-only W1 "$11.78" / 76.61M input and W2 "$10.75" / 71.61M per exhausted 5h window at list price [52]; masik, "более трёх миллионов" tokens incl. cache for "11%" of 5h [53]. Two after: aungaung99, 68,468 tokens for 100% → 98% of 5h [54]; Tenriffa, 180.73M processed tokens across windows at 100.5%, 98.2% and a third exhausted [55]. |
| GPT-6.2 Sol × Pro 100 | 0 (not found); closest is #63097, percent only [63]. |
| GPT-6.2 Sol × Pro 200 | 0 (not found); szhlopp, percent only [66]. |
| GPT-6.2 Sol × Pro 500 | 0 (not found); #65228 mixes Astra and Sol [64]. |
| GPT-6.2 Astra × Plus | 0 (not found); #63954 and Tenriffa posts 15–16 are percent only; #64133 mixes models [62, 55, 61]. |
| GPT-6.2 Astra × Pro 100 | 0 (not found); Dialogue, percent only [65]. |
| GPT-6.2 Astra × Pro 200 | 0 (not found). |
| GPT-6.2 Astra × Pro 500 | 0 (not found); #65228 mixes models [64]. |
| Gemini 4 Neon × AI Pro (Antigravity) | 2 independent eligible reports, both student-discount paid Pro, poster-priced at list, from one forum thread. 12HCL "about $1.10" per 1% weekly (23–25 Nov) [56]; Kevin13 "$1.20" per 1% weekly, default agent, on 11-27 and again on 11-30 after the revert [43]. The surcharge-window values "$0.31" and "$0.30" are excluded. |
| Gemini 4 Neon × Ultra 5x (Antigravity) | 0 clean; 1 conditional: Zydr114, "~15%" weekly for "~17.5M uncached input", with a cache anomaly [59]. |
| Gemini 4 Neon × Ultra 20x (Antigravity) | 1 independent eligible report: ferghost1, 4.37% weekly and 6.13% 5h for 2,008,841 uncached + 20,315,182 cache-read + 285,546 output tokens (tokens only; Dec-1 reset window) [58]. |
| Gemini 4 Neon × Pro / Ultra 5x / Ultra 20x (Gemini app) | 0 each (not found). The app exposes "Settings → Usage Limits" [35], but no in-window report ties it to tokens or dollars. |
| Gemini 4 Carbon × Pro / Ultra 5x / Ultra 20x (Antigravity) | 0 each (not found). The pooled "Gemini Models" meter means Carbon reports are mixed or percent-only [60, 68, 69, 67]. |
| Gemini 4 Carbon × Ultra 5x / Ultra 20x (Gemini app); × Pro (Gemini app) | 0 each (not found). Carbon on Pro in the app is itself not found [37]. |
| Muse Ember × Everyday / High / Power / Maximum | 0 each (not found). |

## 6. Labelled Arithmetic

All items below are the researcher's arithmetic, not source figures. None of them is used in §§1–5.

**A1. X post-ID dates.** Formula: UTC ms = (id >> 22) + 1288834974657.

| Post ID | UTC | Source |
|---|---|---|
| 2119296267545419987 | 2026-11-08T05:09:39Z | [9] |
| 2125284868414394550 | 2026-11-24T17:46:13Z | [15] |
| 2125784147889393806 | 2026-11-26T02:50:10Z (matches the page's "2:50 AM · Nov 26, 2026") | [10] |
| 2124931049327083971 | 2026-11-23T18:20:16Z | [70] |
| 2118855362518675720 | 2026-11-06T23:57:39Z | [21] |
| 2121380918355234957 | 2026-11-13T23:13:18Z | [22] |
| 2122836883877347836 | 2026-11-17T23:38:48Z | [23] |
| 2124070033534161407 | 2026-11-21T09:18:53Z | [24] |
| 2124960419429458207 | 2026-11-23T20:16:58Z | [25] |
| 2124971131312734707 | 2026-11-23T20:59:32Z | [26] |
| 2125337132021780867 | 2026-11-24T21:13:53Z | [27] |
| 2125641696377712968 | 2026-11-25T17:24:07Z | [28] |
| 2125851902009311306 | 2026-11-26T07:19:24Z | [29] |
| 2127648858826223888 | 2026-12-01T06:19:52Z | [31] |
| 2057658091831996593 | 2026-05-22T03:01:33Z | [41] |

**A2. haowang dollars reproduce as tokens × list price** [52, 1]. In W1 the Sol-only uncached input is 76.61M − 75.70M = 0.91M. Then 0.91 × $2 + 75.70 × $0.10 + 0.2386 × $10 = $11.78, which equals the tracker figure. Plus-labelled windows only: mean Sol-only input (76.61 + 71.61) / 2 = 74.11M; mean dollars (11.78 + 10.75) / 2 = $11.27.

**A3. Tenriffa tokens per full window** [55]. 180.73M / (1.005 + 0.982 + 1.00) = 60.5M, assuming the third window ended at 100% and all logged tokens fall inside the three windows. Comparison with haowang's all-model mean of 80.9M: 60.5 / 80.9 = 0.75, against 1 / 1.25 = 0.80 implied by "25% faster". This is a sanity check on direction only, not a measurement of the factor.

**A4. Implied full-meter tokens for the weak Plus rows.** masik: 3.0M / 0.11 = 27.3M (lower bound) [53]. aungaung99: 68,468 / 0.02 = 3.42M, or 6.85M if the "1% used" event is right [54]. Both diverge from A2 and A3 by an order of magnitude, which is consistent with meter quantisation on small tasks.

**A5. Kevin13 checks** [57, 43, 18]. 2.0 × $3 + 41.3 × $0.15 + 0.52 × $15 = $19.995, against the stated "$19.97". Per 1%: $0.562 / 0.469 = $1.198.

**A6. Neon × Pro implied full week** (extrapolation the brief forbids in findings) [56, 43]: $1.10 × 100 = $110; $1.20 × 100 = $120.

**A7. ferghost1 at Neon list price** [58, 18]. 2,008,841 × $3/M = $6.03; 20,315,182 × $0.15/M = $3.05; 285,546 × $15/M = $4.28. Total $13.36. That gives $13.36 / 4.37 = $3.06 per weekly pp and $13.36 / 6.13 = $2.18 per 5h pp.

**A8. Zydr114 lower bound** [59, 18]. 17.5M × $3/M = $52.5, and $52.5 / 15 = at least $3.50 per weekly pp (cache-read and output tokens not given).

**A9. Jiarong_Van** (mixed models; illustrative only) [60]: $17.75 / 40.74 = $0.436 per weekly pp.

**A10. Google efficiency claims compounded** [24, 27, 28]: 1.22 × (1 / 0.88) × 1.28 = 1.774, i.e. +77%, against Mohan's stated "close to 75%". Whether the claims are meant to compound is not stated. If quota is drawn "according to API pricing" [40], per-task gains need not change dollars per meter-percent.

## Sources

[1] Pricing | ChatGPT Learn (Codex pricing) — https://developers.openai.com/codex/pricing — undated; captured 2026-12-02 (raw archived)
[2] About ChatGPT Pro tiers — https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers — undated ("Updated: 20 hours ago"); captured 2026-12-02 (raw archived)
[3] ChatGPT release notes — https://help.openai.com/en/articles/6825453-chatgpt-release-notes — entries 2026-10-29, 2026-11-17; captured 2026-12-02 (raw archived)
[4] ChatGPT & Codex changelog — https://developers.openai.com/codex/changelog — entry 2026-11-17; captured 2026-12-02 (raw archived)
[5] Introducing GPT-6.2 Astra and Sol — https://openai.com/index/introducing-gpt-6-2-astra-sol/ — 2026-11-17; captured 2026-12-02 (raw archived)
[6] GPT-6.2 | ChatGPT Learn — https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol — 2026-11-17; captured 2026-12-02 (raw archived)
[7] ChatGPT Work and Codex — https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex — undated; captured 2026-12-02 (raw archived)
[8] Fast and Ultrafast modes — https://learn.chatgpt.com/docs/agent-configuration/speed — undated; captured 2026-12-02 (raw archived)
[9] Tibo on X, Pro tiers 10X/20X/50X — https://x.com/thsottiaux/status/2119296267545419987 — 2026-11-08 (ID-decoded); captured 2026-12-02 (raw is JS shell)
[10] Tibo on X, GPT-6.2 billing mistake — https://x.com/thsottiaux/status/2125784147889393806 — 2026-11-26; captured 2026-12-02 (raw is JS shell)
[11] OpenAI Developer Community, Codex Rate Limit Discussion Thread, post 1062 (correction email) — https://community.openai.com/t/1409401/1062 — 2026-11-26; captured 2026-12-02 (thread JSON archived)
[12] How resets work in Codex — https://help.openai.com/en/articles/20001498-how-banked-codex-resets-work — undated; captured 2026-12-02 (raw archived)
[13] Using Codex with your ChatGPT plan — https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan — undated; captured 2026-12-02 (raw archived)
[14] Understanding ChatGPT and Codex usage limits — https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits — undated; captured 2026-12-02 (raw archived)
[15] Tibo on X, combined Chat and Work pilot — https://x.com/thsottiaux/status/2125284868414394550 — 2026-11-24 (ID-decoded); captured 2026-12-02 (raw is JS shell)
[16] Using Credits for Flexible Usage in ChatGPT (Personal plans) — https://help.openai.com/en/articles/12642688 — undated; captured 2026-12-02 (raw archived)
[17] Gemini 4 Carbon is now available — https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ — 2026-11-10; captured 2026-12-02 (raw archived)
[18] Introducing Gemini 4 Neon — https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ — 2026-11-18 (updated 2026-11-23); captured 2026-12-02 (raw archived)
[19] Gemini 4 Neon in Google Antigravity — https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/ — 2026-11-18; captured 2026-12-02 (raw archived)
[20] Changelog | Google Antigravity Docs — https://antigravity.google/docs/changelog — entries 2026-11-10..12-02; captured 2026-12-02 (raw is JS shell; text from crawler render)
[21] Varun Mohan on X, reset — https://x.com/_mohansolo/status/2118855362518675720 — 2026-11-06 (ID-decoded); captured 2026-12-02 (JS shell)
[22] Varun Mohan on X, reset — https://x.com/_mohansolo/status/2121380918355234957 — 2026-11-13 (ID-decoded); captured 2026-12-02 (JS shell)
[23] Varun Mohan on X, birthday reset — https://x.com/_mohansolo/status/2122836883877347836 — 2026-11-17 (ID-decoded); captured 2026-12-02 (JS shell)
[24] Varun Mohan on X, +22% — https://x.com/_mohansolo/status/2124070033534161407 — 2026-11-21 (ID-decoded); captured 2026-12-02 (JS shell)
[25] Varun Mohan on X, Carbon for paid Pro and reset — https://x.com/_mohansolo/status/2124960419429458207 — 2026-11-23 (ID-decoded); captured 2026-12-02 (JS shell)
[26] Varun Mohan on X, Argon bucket merged — https://x.com/_mohansolo/status/2124971131312734707 — 2026-11-23 (ID-decoded); captured 2026-12-02 (JS shell)
[27] Varun Mohan on X, 12% less quota per task — https://x.com/_mohansolo/status/2125337132021780867 — 2026-11-24 (ID-decoded); captured 2026-12-02 (JS shell)
[28] Varun Mohan on X, 28% more tasks — https://x.com/_mohansolo/status/2125641696377712968 — 2026-11-25 (ID-decoded); captured 2026-12-02 (JS shell)
[29] Varun Mohan on X, Thanksgiving reset — https://x.com/_mohansolo/status/2125851902009311306 — 2026-11-26 (ID-decoded); captured 2026-12-02 (JS shell)
[30] antigravity-cli issue #1890, custom-agent 4x quota (staff replies 11-27, 11-30) — https://github.com/google-antigravity/antigravity-cli/issues/1890 — 2026-11-26..11-30; captured 2026-12-02 (not byte-exact; proxy 403)
[31] Varun Mohan on X, reset; Argon and 3.8 Flash leaving — https://x.com/_mohansolo/status/2127648858826223888 — 2026-12-01 (ID-decoded); captured 2026-12-02 (JS shell)
[32] 9to5Google, Argon and 3.8 Flash leave Antigravity — https://9to5google.com/2026/12/01/google-antigravity-argon-flash/ — 2026-12-01; captured 2026-12-02 (raw archived)
[33] Plans | Google Antigravity Docs — https://antigravity.google/docs/plans/ — undated; captured 2026-12-02 (raw archived)
[34] Choose a model | Google Antigravity Docs — https://antigravity.google/docs/models/ — undated; captured 2026-12-02 (raw archived)
[35] Gemini Apps limits & feature availability — https://support.google.com/gemini/answer/16275805?hl=en — undated; captured 2026-12-02 (raw archived)
[36] Gemini Apps release notes — https://gemini.google/release-notes/ — latest entry 2026-11-19; captured 2026-12-02 (raw archived)
[37] Google AI plans (Google One) — https://one.google.com/about/google-ai-plans/ — undated; captured 2026-12-02 (raw archived)
[38] Use Google AI Ultra benefits — https://support.google.com/googleone/answer/16286513?hl=en — undated; captured 2026-12-02 (raw archived)
[39] Purchase Google AI credits — https://support.google.com/googleone/answer/17103110 — undated; captured 2026-12-02 (raw archived)
[40] Changes to Antigravity plans — https://antigravity.google/blog/changes-to-antigravity-plans — 2026-05-19; captured 2026-12-02 (raw archived)
[41] Sundar Pichai on X, weekly quotas 3x — https://x.com/sundarpichai/status/2057658091831996593 — 2026-05-22 (ID-decoded); captured 2026-12-02 (JS shell)
[42] Wisevoter, Google Triples Antigravity Gemini Quotas (rejected) — https://wisevoter.com/world/us/2026/12/01/google-triples-antigravity-gemini-quotas-paid-plans — 2026-12-01; captured 2026-12-02 (raw archived)
[43] Google AI Developer Forum 206231 (Kevin13; staff revert confirmation) — https://discuss.ai.google.dev/t/206231 — 2026-11-27..12-02; captured 2026-12-02 (JSON archived)
[44] Start building with Muse Ember — https://dev.meta.ai/resources/blog/build-with-muse-ember — 2026-11-09; captured 2026-12-02 (raw archived)
[45] Subscriptions, Muse Code docs — https://dev.meta.ai/docs/muse-code/subscriptions — undated; captured 2026-12-02 (raw archived)
[46] Muse Ember, Meta Model API docs — https://dev.meta.ai/docs/muse-ember — undated; captured 2026-12-02 (raw archived)
[47] Muse Code changelog — https://dev.meta.ai/docs/muse-code/changelog — undated entries; captured 2026-12-02 (raw archived)
[48] Muse Code: New plans and features — https://dev.meta.ai/resources/blog/muse-code-new-plans-and-features — undated; captured 2026-12-02 (raw archived)
[49] Subscription Insider, Meta Adds Monthly Plans as Muse Code Exits Beta — https://www.subscriptioninsider.com/blog/meta-adds-monthly-plans-as-muse-code-exits-beta — 2026-09-01; captured 2026-12-02 (raw archived)
[50] OneHuman, Muse limits and pricing — https://onehuman.io/tools/muse — verified 2026-11-30; captured 2026-12-02 (raw archived)
[51] Muse Playbooks, Muse News — https://museplaybooks.com/news/ — updated 2026-11-30; captured 2026-12-02 (raw archived)
[52] haowang, LINUX DO topic 3204066 (GPT-6.2 Sol Plus windows) — https://linux.do/t/topic/3204066 — 2026-11-19; captured 2026-12-02 (topic NOT byte-archived, Cloudflare 403; five cdn3.ldstatic.com screenshots archived byte-exact)
[53] masik19772097-ux, openai/codex #63912 — https://github.com/openai/codex/issues/63912 — 2026-11-25; captured 2026-12-02 (not byte-exact)
[54] aungaung99, openai/codex #64580 — https://github.com/openai/codex/issues/64580 — 2026-11-29; captured 2026-12-02 (not byte-exact)
[55] Tenriffa, OpenAI Developer Community 1422616 (posts 1, 3, 15, 16) — https://community.openai.com/t/1422616 — 2026-11-29 (posts 15–16: 2026-12-01/02); captured 2026-12-02 (JSON archived)
[56] 12HCL, Google AI Developer Forum 206181 — https://discuss.ai.google.dev/t/206181 — 2026-11-27; captured 2026-12-02 (JSON archived)
[57] Kevin13, Google AI Developer Forum 205982 (staff note on student plans) — https://discuss.ai.google.dev/t/205982 — 2026-11-27; captured 2026-12-02 (JSON archived)
[58] ferghost1 comment, antigravity-cli #2086 — https://github.com/google-antigravity/antigravity-cli/issues/2086 — 2026-12-01; captured 2026-12-02 (not byte-exact; proxy 403)
[59] Zydr114, Google AI Developer Forum 202481 — https://discuss.ai.google.dev/t/202481 — 2026-11-19; captured 2026-12-02 (JSON archived)
[60] Jiarong_Van, Google AI Developer Forum 206490 — https://discuss.ai.google.dev/t/206490/1 — 2026-11-28; captured 2026-12-02 (JSON archived)
[61] openai/codex #64133 — https://github.com/openai/codex/issues/64133 — 2026-11-26; captured 2026-12-02 (not byte-exact)
[62] PerfectScholar, openai/codex #63954 — https://github.com/openai/codex/issues/63954 — 2026-11-25; captured 2026-12-02 (not byte-exact)
[63] oraziocost-dev, openai/codex #63097 — https://github.com/openai/codex/issues/63097 — 2026-11-22; captured 2026-12-02 (not byte-exact)
[64] jacksoncoin0202-ops, openai/codex #65228 — https://github.com/openai/codex/issues/65228 — 2026-12-02; captured 2026-12-02 (not byte-exact)
[65] Dialogue, OpenAI Developer Community 1411466 post 350 — https://community.openai.com/t/1411466 — 2026-11-26; captured 2026-12-02 (JSON archived)
[66] szhlopp, OpenAI Developer Community 1409401 post 1077 — https://community.openai.com/t/1409401/1077 — 2026-12-01; captured 2026-12-02 (thread JSON archived)
[67] qirenzhr, Google AI Developer Forum 208340 — https://discuss.ai.google.dev/t/208340 — 2026-12-02; captured 2026-12-02 (JSON archived)
[68] kirillshsh, antigravity-cli #1665 — https://github.com/google-antigravity/antigravity-cli/issues/1665 — 2026-11-19; captured 2026-12-02 (search-API text; not byte-exact)
[69] Vellerok_Olitos, Google AI Developer Forum 202768 — https://discuss.ai.google.dev/t/202768/1 — 2026-11-19; captured 2026-12-02 (JSON archived)
[70] Adam Holter on X, subsidy-by-tier infographic — https://x.com/AdamHoltererer/status/2124931049327083971 — 2026-11-23 (ID-decoded); captured 2026-12-02 (raw archived)
[71] Wokey, Codex usage limits (aggregator) — https://wokey.ai/codex-usage-limits — undated; captured 2026-12-02 (raw archived)
[72] Wokey, Antigravity limits (aggregator) — https://wokey.ai/antigravity-limits — undated; captured 2026-12-02 (raw archived)
[73] goremy, Gemini 4 Neon on Anti-Gravity: Pricing and Usage Limits — https://goremy.ai/blog/articles/gemini-4-neon-antigravity-pricing-usage-limits — undated; captured 2026-12-02 (raw archived)
[74] merefield, OpenAI Developer Community 1417531 post 32 — https://community.openai.com/t/1417531 — 2026-11-18; captured 2026-12-02 (JSON archived)
