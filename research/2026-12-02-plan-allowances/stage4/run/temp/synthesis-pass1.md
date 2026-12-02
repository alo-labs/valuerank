# Plan Allowances for Five No-Route Models: Provider Terms and End-User Meter Evidence, as of 2026-12-02

As of 2026-12-02 no provider publishes a dollar, token or credit allowance for GPT-6.2 Sol, GPT-6.2 Astra, Gemini 4 Neon, Gemini 4 Carbon or Muse Ember on any named tier. OpenAI publishes local-message ranges per five hours for Plus only [1]; Google publishes tier ratios and qualitative quota descriptions [2, 3]; Meta publishes a prompt range for its Everyday plan and multipliers for the others [4]. Each provider changed metering or model inclusion inside the period users were measuring: OpenAI's 2026-11-25/26 correction (limits reached "40% faster" on Astra and "25% faster" on Sol) [5, 6]; Google's three Neon per-task efficiency claims [7, 8, 9] and a custom-agent surcharge that was reverted on 2026-11-30 [10]; and Meta's addition of Ember to every Muse Code plan on 2026-11-09 [11]. End-user reports that tie a meter to tokens or API-priced dollars for one model on one tier exist for four cells only: Sol × Plus (4 reports), Neon × AI Pro in Antigravity (2), Neon × Ultra 20x (1) and Neon × Ultra 5x (1 conditional). Every one carries flags. All other cells are not found in the venues that could be opened; Reddit, Bluesky, Zhihu, X search and LINUX DO search were not reached.

## 1. Method and Volume

### A. Sourcing order and fetch method

Part A drew on provider primary documents first: for OpenAI, the Codex pricing page, help-centre articles, the ChatGPT release notes, the Codex changelog, the launch post and X posts by the Codex lead; for Google, blog.google, the Antigravity blog, docs and changelog, Gemini Apps Help, Google One pages and X posts by the Antigravity lead and Google's CEO; for Meta, the dev.meta.ai docs, blog and changelog. Part B drew on dated first-person posts. Each page was fetched with a plain HTTP GET (no cookies, no JavaScript) and the raw bytes were saved under `archive/` with a `MANIFEST.tsv` row (URL, fetch time UTC, SHA-256, bytes, HTTP status, file, status). "Byte-exact" in this report means exactly those bytes. No login was automated, no Cloudflare or bot challenge was solved, and no cookie, token or credential was printed or stored.

### B. Volume

| Item | Count |
|---|---|
| Planned web queries | 26 (including 5 adversarial: billing undercount, quota-drain bugs, Ember absence, no-official-change) |
| Fetch batches | 16, plus two gap-fill passes |
| OpenAI Developer Community | threads 1409401 (1,063 posts) and 1411466 (420 posts) read in full; six smaller threads |
| GitHub openai/codex | 11 search-API queries; 74 issues created after 2026-11-16 screened |
| GitHub antigravity-cli | quota/billing/Ultra searches; 270 quota hits, up to 50 inspected per query |
| GitHub "Muse Code" | 923 hits screened; none with a measured Ember figure |
| Google AI developer forum | about 30 threads as Discourse JSON; about 40 posters checked for model mixing |
| Other | Hacker News (Algolia), V2EX (sov2ex and API), YouTube result titles, trackers |
| Source notes | about 230 |
| Archive manifest | 397 rows: 316 HTTP 200 (archived), 73 HTTP 403, 3 HTTP 404, 2 HTTP 422, 1 HTTP 503, 2 connection errors |

### C. Eligibility and flag rules

A Part B report is eligible when all four hold: it is dated 2026-10-02 to 2026-12-02 and was opened; it names one model, and the observer's own ledger shows that model drew all or nearly all of the metered usage; it names one plan tier; and it ties a meter reading (five-hour or weekly percentage, or hitting the limit) to tokens or API-priced dollars for the same span. The single-model test matters because Antigravity's "GEMINI MODELS" meter pools Neon, Carbon and other models [12] and Codex meters are shared across models [1].

Flags applied:
- **PL (poster-priced at list):** the observer or the observer's tracker multiplied logged tokens by public list price. These rows stay eligible; the brief's derived flag is reserved for figures from ratios, credit tables or regressions.
- **DER / AGG:** derived from a ratio, credit table or regression; aggregator. Never counted.
- **MIX, T?, M?:** several models; tier not stated; model not stated.
- **%:** percentage only, no tokens or dollars.
- **NB:** page not byte-exact.
- **Regime:** OpenAI rows are labelled PRE or POST the 2026-11-25/26 correction [5, 6]; Google rows by position relative to the custom-agent surcharge (first reported 2026-11-26, called intentional 2026-11-27, reverted 2026-11-30) [10]. Values are never pooled across a regime change.

Independence means separate accounts with separate measurements; posting in the same thread is noted as correlation. Sections 1 to 5 contain no researcher arithmetic; dates marked † were decoded from X post IDs (§6, item 1).

### D. Archive limitations

- **GitHub:** the session's egress proxy refused plain GETs to github.com issue pages and api.github.com with HTTP 403 (a policy denial, not routed around). GitHub quotes are crawler text and not byte-exact; search-API JSON was archived.
- **LINUX DO:** topic 3204066 returned a Cloudflare challenge and is not byte-archived; its text came from a crawler render, and its five screenshots on cdn3.ldstatic.com were archived byte-exact [13]. The page carried a block of instructions addressed to AI assistants; it was treated as page data and ignored.
- **X and the Antigravity changelog:** these archive as JavaScript shells; quoted text comes from a rendered crawl [14].
- **Dynamic pages** can differ by a nonce between two GETs.

## 2. Reached and Not Reached

| Venue | Status (2026-12-02) | Archive | Cells most exposed to any gap |
|---|---|---|---|
| OpenAI help centre, Codex pricing and changelog, launch post [1, 15, 16, 17] | Reached | Byte-exact | — |
| OpenAI Developer Community | Reached (threads 1409401, 1411466, 1417531, 1420514, 1422616) | Key threads byte-exact; some mid-thread `posts.json` chunks not byte-saved | — |
| GitHub openai/codex | Partial: search API; issue pages via crawler | NB (proxy 403, policy) | Sol/Astra × Pro (comments unread) |
| GitHub google-antigravity/antigravity-cli | Partial: search API; #1890, #2086 via crawler; 46 collapsed comments on #1890 unread | NB | Neon × Ultra tiers |
| GitHub google-gemini org | No separate sweep recorded | — | Google cells |
| Google AI developer forum | Reached (Discourse JSON) | Byte-exact | — |
| Antigravity docs, blog, changelog; Gemini Apps Help; Gemini release notes; Google One [2, 14, 18, 19, 20] | Reached | Byte-exact except changelog (JS shell) | — |
| Meta docs, blog, changelog [4, 11, 21, 22] | Reached | Byte-exact; Wayback snapshot nearest 2026-11-05 returned 403, not bypassed | Ember baseline |
| X | Partial: individual status pages via crawler; search needs login | JS shells | All cells |
| Reddit (r/codex, r/ChatGPTPro, r/OpenAI, r/google_antigravity, r/Bard, r/GeminiAI, r/singularity, r/LocalLLaMA, r/MetaAI) | **Not reached**: HTTP 403; escalated, still queued | — | All, especially OpenAI Pro tiers and Ember |
| Bluesky | **Not reached**: 403; queued | — | All |
| Zhihu | **Not reached**: login wall; queued | — | All |
| LINUX DO | Partial: topic text via crawler; site search blocked by Cloudflare; queued | Screenshots only | Sol cells |
| Hacker News [23]; V2EX | Reached; 0 eligible | HN JSON byte-exact | — |
| YouTube | Partial: result titles only; descriptions not mined | — | All |
| Trackers: Wokey [24, 25], tokscale [26], LimitDigest, OneHuman, Codexometer; Atlas ADE (Claude only, discarded); aiplans.dev and ccusage-style tools (no in-scope rows captured) | Partial | Byte-exact where captured | — |

The browser lane (the user's own Chrome) was unavailable, so the queued escalations were not drained. Absence in unreached venues is not evidence of absence: every 0 in §5 is an audited absence in reached venues only. One X report relayed by an aggregator (a Muse Wonder Full measurement on Power, 2026-10-12) could not be opened and is not listed in §4.

## 3. Part A: Plan Terms and Changes Since 2026-11-05

### A. Classification rule and baseline

A change is classified as **raises** or **cuts** only when the provider states a change in how much of the named model a tier buys, by a factor or by explicit more/less language. A model added to a plan is a raise with no factor. One-off quota resets are **unchanged**, though they move Part B window boundaries. Changes with no stated size or direction for the named model are **cannot be classified**.

Baseline terms dated before 2026-11-05 (context only, not in-window changes):
- OpenAI, 2026-10-29: "Pro 100 and Pro 500 plans now include twice their previous Work and Codex allowance." [27]; the Pro tiers page adds "Plus usage is unchanged." [15]
- Google, 2026-05-19: Ultra $100 gets "5X worth of tokens" and Ultra $200 "20X worth of tokens" compared with Pro, from one pool "drawn down according to API pricing" [3]; 2026-05-22†: "We just 3xed the Antigravity limits again, but this time, the weekly quotas." [28]
- Meta, 2026-09-01: three plans at launch, "High Usage provides three times that level of use, while Power Usage provides 10 times" [29, 30]; the current, undated ladder adds Maximum at "80x more usage than the Everyday Usage plan" [4, 31].

### B. OpenAI (GPT-6.2 Sol, GPT-6.2 Astra × Plus $20, Pro 100, Pro 200, Pro 500)

Provider for every row: OpenAI.

| Date | Plan(s) | Model(s) | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 2026-11-08† | Pro 100/200/500 vs Plus | all | [32] | "all Pro plans have no 5-hour limits, and give the following usage compared to Plus. ✅ Pro 100 = 10X ✅ Pro 200 = 20X ✅ Pro 500 = 50X" | Cannot be classified (restated ratio, not a numerator) |
| 2026-11-13 | Plus, Pro (Japan purchases) | credits | [33] | "Credits purchased in Japan after November 13, 2026 expire 180 days from purchase." | Cuts (credit lifetime, Japan only; no factor) |
| 2026-11-17 | Plus, Pro 100/200/500 | Sol, Astra added | [27, 17, 34] | "available to all Plus, Pro, Enterprise, and Edu users in ChatGPT Work and Codex" | Raises (models added; no factor) |
| 2026-11-17 | paid plans | Sol | [16] | "With GPT-6.2 Sol, you can complete more tasks on the same paid plan than with GPT-6.1 Sol." | Raises (no factor) |
| 2026-11-17 | Pro 200 | Sol Ultrafast | [15, 16] | "On Pro 200, Ultrafast is available only for GPT-6.2 Sol in Codex, using your existing plan limits." | Raises (mode access); allowance effect cannot be classified |
| 2026-11-17 (rule on undated page) | Pro 200, Pro 500 | Sol, Astra Ultrafast | [35, 1] | "Ultrafast uses your included Work and Codex allowance at 6x the Standard rate for the selected model." | Metering rule: 6x included; credits "3x the Standard rate through February 28, 2027. Both cost 6x starting March 1, 2027" (scheduled cut, credits only) |
| standing (page undated) | Plus, Pro | Sol, Astra | [1] | Fast: "2x" on included usage and credits for GPT-6.2 Astra and Sol | Metering rule (GPT-6 and GPT-6.1 remain 2.5x Fast, 8x Ultrafast [15]) |
| 2026-11-24† | small Pro group | all | [36, 37] | "We're beginning to roll out the combined Chat and Work experience to a small group of Pro users" | Cannot be classified (shared meter, no size) |
| 2026-11-25 (US email) / 2026-11-26 02:50 UTC (X) | Go, Plus, Pro, Business | Astra, Sol | [5, 6] | "Starting now, you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than you did last week." | **Cuts**: Astra 40%, Sol 25%, against a launch week OpenAI says was "incorrectly discounted"; "won't charge you for the difference on past usage" |
| 2026-11-26 | Go, Plus, Pro, Business | all | [5, 38] | "one banked reset for everyone on Go, Plus, Pro, and Business" | Unchanged (one-off; usable at "less than 80% remaining") |
| "Starting in December" (page undated) | Plus, Pro, Business | all | [39, 40] | "usage allowance will be shared across ChatGPT and Codex ... measured in tokens ... Instant chat will not draw from your usage." | Cannot be classified (no pool size) |
| standing | all | GPT-6.2 | [35] | "Higher levels can use your allowance faster." | Unchanged (statement on effort burn) |
| standing | selected Plus, Pro | all | [38] | "Paid resets are offered to selected Plus and Pro personal accounts" | Cannot be classified |
| 2026-12-01/02 page stamps | Pro tiers, Work and Codex, usage-limits pages | — | [15, 35, 39] | "Updated: 20 hours ago" | Cannot be classified (no diff available) |
| in window | Plus $20; Pro $100/$200/$500 | — | [1, 15] | "Plans at $100, $200, or $500 USD per month" | Unchanged (no price change found) |

No release-note or changelog entry dated 2026-11-05 to 2026-12-02 changes the limits or price of Plus or Pro [27, 16]. The Codex pricing page's Plus card still lists "GPT-6.1 Sol and GPT-6 Luna" and "Ultrafast mode access on Pro $500", lagging the 2026-11-17 launch that the same page's feature section reflects [1].

### C. Google (Gemini 4 Neon, Gemini 4 Carbon × AI Pro, Ultra 5x $99.99, Ultra 20x $199.99; Antigravity and Gemini app)

Provider for every row: Google (except the rejected Wisevoter row).

| Date (UTC) | Plan(s) | Model(s) / surface | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 2026-11-06†, 11-13†, 11-17† | all Antigravity | Gemini (and Argon) quota | [41, 42, 43] | "Resetting everyone's Gemini and Argon quota on Antigravity." | Unchanged (resets) |
| 2026-11-10 | Ultra 5x, 20x | Carbon; Antigravity, Gemini app | [44, 45] | "It is also rolling out to all Google AI Ultra subscribers in Google Antigravity, the Gemini app, and AI Mode in Search." | Raises (model added; no factor) |
| 2026-11-17 | consumer plans | agy CLI 1.5.10 | [14] | "weekly quota errors now stop the turn right away" | Unchanged (behaviour) |
| 2026-11-18 | paid Pro, Ultra 5x, 20x | Neon; Antigravity, Gemini app | [46, 47] | "for paid Google AI Pro and Ultra subscribers in Google Antigravity, and for Pro and Ultra subscribers in the Gemini app" | Raises (model added; no factor) |
| 2026-11-20 | eligible paid consumer plans | Neon effort menu | [14] | "a tooltip explaining latency and quota tradeoffs" | Unchanged (UI) |
| 2026-11-21† | all Antigravity | Neon | [7] | "The caching improvements have increased the amount you can get done in quota by 22%." | Raises, +22% (per-task claim) |
| 2026-11-21 | Pro, Ultra | AI credits | [14] | "AI credits ... even while normal model quota is still available" | Unchanged (display) |
| 2026-11-23† | paid Pro | Carbon; Antigravity | [48, 2, 12] | "Paid Pro users will now have access to Carbon" | Raises (model added; reset in same post unchanged) |
| 2026-11-23† | paid Pro | Argon bucket into Gemini bucket | [49] | "The capacity from that is moving to the general Gemini bucket, so you can also just use more Argon, Carbon, and (most importantly) Neon!" | Raises, direction only, no factor; Ultra not stated |
| 2026-11-23 | Pro, Ultra | planner/executor mode | [14] | "now start at High thinking effort when available instead of the highest" | Cannot be classified |
| 2026-11-24† | all Antigravity | Neon | [8] | "On Neon, it now consumes 12% less quota per task" | Raises, 12% less quota per task |
| 2026-11-25† | all Antigravity | Neon | [9] | "you can complete 28% more tasks within quota" | Raises, +28% tasks (post also says "close to 75%" over five days) |
| 2026-11-26 → 11-30 | consumer plans via agy CLI | Gemini pool via custom agents (agy 1.5.17) | [10, 50] | 11-27: "This is intentional, not a regression." 11-30: "We have reverted this change, no update required on your end." | **Cuts** for custom agents only (Google stated "a higher rate", no factor; users measured "exactly 4.00×"); "The default agent and built-in agents are unchanged"; reverted, net unchanged |
| 2026-11-26† | all | Gemini | [51] | "Resetting Gemini quota for all Antigravity users for Thanksgiving!" | Unchanged |
| effective 2026-11-30; posted 2026-12-01† | Free, Plus, Pro, Ultra | Argon, 3.8 Flash removed | [52, 53] | "consolidate capacity around the models you love like Neon" | Cannot be classified for Neon/Carbon; cuts for Argon |
| 2026-11-30 | all | model selector | [14] | "highlight any quota with 20% or less remaining" | Unchanged (UI) |
| 2026-12-01† | all | Gemini | [52] | "Resetting Gemini quota on AGY for all users" | Unchanged (no multiplier stated) |
| after 2026-11-30 | API (pool weighting) | Carbon | [44, 3] | "$2 per million input tokens and $10 per million output tokens" introductory, then "$4 ... $20" | Cannot be classified for plans (pool drawn "according to API pricing"; nothing stated on plan weighting) |
| 2026-12-02 | all | agy CLI 1.5.22 | [14] | "Added the `agy usage` subcommand to check account quota" (also fixes under-counted child-agent totals) | Unchanged (display) |
| in window | Pro $19.99; Ultra 5x $99.99; Ultra 20x $199.99 | — | [20] | "Google AI Ultra 20x $199.99/mo" | Unchanged (no price change found) |
| in window | Gemini app, all tiers | Neon, Carbon | [18, 19] | "AI Ultra 5x or 20x higher than AI Pro limits" | Unchanged (no limit change found; release notes end 2026.11.19 with no limits entry) |
| 2026-12-01 (rejected) | Wisevoter (secondary) | paid Antigravity | [54, 28, 52] | "Weekly Gemini quotas for all paid Antigravity plans were increased to three times" | **Rejected**: the 3x primaries date to 2026-05-22; the 2026-12-01 primary announces only a reset; the changelog has no such entry [14] |

Two scope notes. Carbon in the Gemini app for AI Pro is not found: Google One lists Carbon under Ultra only [20, 56 — see Sources]. On student-discount plans, no Google source states whether paid student AI Pro has the same Antigravity limits as standard AI Pro. The forum statement that "paid student plans do not have lower Antigravity limits than regular AI Pro plans" was posted on 2026-11-27 by Rebbanpalli_Naveen, an account marked staff false, moderator false, title "Regular", restating the reporter's own conclusion "per the Plans page" [55]. The Plans page itself distinguishes only paid plans from "standard free and promotional trials", which get "A lower quota entitlement" [2].

### D. Meta (Muse Ember × Muse Code Everyday $5, High $15, Power $50, Maximum $200)

Provider for every row: Meta (except the rejected third-party row).

| Date | Plan(s) | Model(s) | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 2026-11-09 | all four | Ember added | [11, 21] | "Muse Ember is now available in all Muse Code subscription plans" | Raises (model added; no factor); prior absence unverified (Wayback 403) |
| standing (undated) | all | Ember | [21] | "On a Muse Code subscription, a request with more than 200K input tokens uses your plan's usage faster." | Cannot be classified (no factor) |
| standing (undated) | all | all | [4] | "In Contributor mode, you get more usage from your plan in exchange for letting Meta use your content" | Cannot be classified (no factor) |
| standing (undated) | all | all | [4] | "Your plan has a five-hour allowance and a weekly allowance." Shared "by the work you do in Muse Code, including coding, image generation and 3D asset creation" | Unchanged (no dated change) |
| in window | $5/$15/$50/$200 | — | [31, 57] | "Muse Code (coding agent): Maximum Usage: $200/month. Verified Nov 30, 2026." | Unchanged (secondary sources) |
| as of 2026-12-02 | all | — | [58] | "No new Meta post on Muse Code usage since Oct 16 (checked 2026-12-02)." | Unchanged (secondary) |
| 2026-11-16 (rejected) | Muse Playbooks (third party) | Ember | [60] | "Ember is a developer model sold by the token through Muse Code and the Meta Model API, not part of the Muse subscription" | Rejected for Muse Code: refers to the consumer Muse app [4] |

The Meta changelog's entries are undated and none mentions Ember [22]. The developer.meta.com plan card still omits Ember [59], and OneHuman's "Muse Ember added since Nov 3" conflicts with the 2026-11-09 launch date [31].

### E. Provider-published numerators

| Provider | Item | Verbatim, or not found | Source |
|---|---|---|---|
| OpenAI | Plus local messages per 5h | "GPT-6.2 Astra 6-50"; "GPT-6.2 Sol 17-180" (estimates, "not fixed message limits") | [1] |
| OpenAI | Pro five-hour | "Pro plans currently have no five-hour limit." | [1] |
| OpenAI | Pro 100/200/500 weekly size | Not found; the help page's "80 units ... 60 units" example is "illustrative and do not represent published plan quotas" | [15] |
| OpenAI | Pro vs Plus | "Pro 100 = 10X ... Pro 200 = 20X ... Pro 500 = 50X" (ratio) | [32] |
| OpenAI | Credits per 1M input / cached / output | Astra "200 credits 10 credits 1,000 credits"; Sol "50 credits 2.5 credits 250 credits" | [1] |
| OpenAI | USD per 1M | Astra "$8 ... $0.40 ... $40"; Sol "$2, $0.10, and $10 per million" | [1, 17] |
| OpenAI | Dollar price of a personal-plan credit | Not found ("Credit purchase prices and applicable discounts depend on your plan") | [1, 33] |
| OpenAI | Cache | "Codex credit billing has no separate cache-write charge." GPT-6.2 long-context surcharge: not found | [1] |
| OpenAI | December shared pool size | Not found | [39] |
| Google | Antigravity paid Pro | "A high, generous quota, refreshed every five hours until the weekly limit is reached" | [2] |
| Google | Antigravity Ultra | "The highest, most generous quota, refreshed every five hours" | [2] |
| Google | Ultra vs Pro | "5x or 20x usage quota in Gemini and Google Antigravity compared to the Google AI Pro plan" | [56, 3] |
| Google | Gemini app | "AI Pro 4x higher than standard limits"; "AI Ultra 5x or 20x higher than AI Pro limits"; meter at "Settings → Usage Limits" | [18] |
| Google | AI credits | packs of "2,500, 5,000, or 20,000 AI credits", "deducted based on standard API pricing"; dollar rate per credit not found | [61, 18] |
| Google | Neon / Carbon API | Neon "$3 per million input tokens ($0.15 per million cached input tokens) and $15 per million output tokens"; Carbon "$2 ... $10" to 2026-11-30, then "$4 ... $20" | [46, 44] |
| Google | Any dollar, token or message quota for Pro or Ultra | Not found | [2, 14] |
| Meta | Everyday | "Send 10-50 prompts every 5 hours, including image and video uploads" | [4] |
| Meta | High / Power / Maximum | "5x" / "20x" / "80x more usage than the Everyday Usage plan" | [4] |
| Meta | Weekly allowance size | Not found | [4, 31] |
| Meta | Ember API | "$0.10 input / $0.50 output per million tokens for up to 200k input tokens, and $0.30 input / $1.50 output" above | [11] |
| Meta | Ember-specific plan numerator | Not found | [4, 21] |

## 4. Part B: End-User Reports Dated 2026-10-02 to 2026-12-02

### A. Eligible reports, with flags

| # | Observer | URL | Tier | Model | Report date | Window (start/end) | Quoted figures (verbatim) | Effort / speed | Entrypoint | Regime | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | haowang | [13] | Plus (tracker labels W1–W2 Plus, W3–W4 "Business") | GPT-6.2 Sol (plus codex-auto-review rows) | 2026-11-19 | four exhausted five-hour windows; times not stated | "11.93 10.91 11.51 11.18, 平均 11.38"; "6.2-sol 一个 Plus 5h 额度可以用七八十兆 tokens"; screenshots, Sol only: W1 "76.61M" input, "$11.78"; W2 "71.61M", "$10.75"; "所有成本均未考虑长上下文阶梯价" | n/s | tracker reading local Codex logs | PRE | PL; auxiliary rows; W3–W4 tier conflict; NB (screenshots byte-exact) |
| 2 | masik19772097-ux | [62] | "paying ChatGPT Plus" | openai/gpt-6.2-sol | 2026-11-25 13:06 UTC | five-hour; n/s | "85 обращений к модели, более трёх миллионов обработанных токенов с учётом кэша и 11% пятичасового лимита" | n/s | OpenCode 2.3.2 via ChatGPT OAuth | PRE / boundary | lower bound; no cache split; third-party client; NB; weak |
| 3 | aungaung99 | [63] | Plus | GPT-6.2 Sol | 2026-11-29 | five-hour; one 17-second task | "Before: 5-hour limit 100%, Weekly 16%. After: 5-hour limit 98%"; "Total tokens: 68,468" (68,155 input incl. 47,872 cached; 313 output); "the last rate limit event reported 1% used" | Medium; Fast off | Codex Desktop, Windows 11 | POST | meter resolution; 2% vs 1% self-conflict; NB; weak |
| 4 | Tenriffa | [64] | Plus | GPT-6.2 Sol ("No Astra usage") | 2026-11-29 | 2026-11-28 "07:32-12:32 UTC: 100.5%"; "12:38-17:38 UTC: 98.2%"; third window exhausted; tokens 11-28 08:12 to 11-29 10:20 UTC | "761 model usage records; 180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens" | medium; Standard | Codex Desktop, macOS | POST | tokens not split per window |
| 5 | 12HCL | [65] | "Google AI Pro, paid, student discount" | Gemini 4 Neon (High) | 2026-11-27 | weekly; data 23–25 Nov | "per 1% of the weekly limit about $1.10"; "25 Nov: $18.39 of Neon used 16% of the weekly limit" | High | agy CLI via `agy acp --agent` | before surcharge; spans 11-23/24/25 changes | PL ("cached input at 5%"); no cache split; student-discount Pro, equivalence to standard Pro not confirmed by Google; same thread as #6; weak |
| 6 | Kevin13 | [50] | "Google AI Pro" ("paid India student plan" [55]) | Gemini 4 Neon (High) | 2026-11-27; re-test 2026-11-30 | weekly; one A/B turn pair via `/usage` | default agent "$0.562" for "0.469%" weekly; "Cost per 1% of weekly limit ... $1.20"; 11-30: "Default agent: $1.20 per 1%, unchanged" | High | agy CLI 1.5.18 / 1.5.20, interactive | default agent (unaffected); re-tested after revert | PL ("$3/M input, $0.15/M cached, $15/M output"); student-discount Pro, equivalence not confirmed by Google; small sample |
| 7 | ferghost1 | [66] | "Google AI Ultra 20x consumer plan" | Gemini 4 Neon (high 172 calls, xhigh 18) | 2026-12-01 | weekly and five-hour from a simultaneous reset to T+1h55m | weekly "95.63% (4.37% used)"; five-hour "93.87% (6.13% used)"; "2,008,841" uncached input, "20,315,182" cache read, "285,546" output | high, xhigh | agy CLI 1.5.20, Linux | first window after 12-01 reset | tokens only; single-model on CLI ledger only; posted in a weekly-vs-five-hour sizing-bug thread; NB |
| 8 | Zydr114 | [67] | "Google AI Ultra (5x)" | Gemini 4 Neon (Extra) | 2026-11-19 | one ~50-minute session | "~15% of my weekly Ultra 5x quota"; "~17.5M uncached input" | Extra | Antigravity Desktop 2.33.0 | day after 11-18 reset | **conditional**: uncached input only; cache-eviction anomaly; approximate |

### B. Ineligible near-misses

| Observer [ref] | Date | Tier / model | Figure (verbatim) | Disqualifier |
|---|---|---|---|---|
| haowang W3–W4 [13] | 11-19 | "Business" / Sol | "11.51", "11.18" | tier conflict |
| #64133 [68] | 11-26 | Plus / Sol Low + Astra High | "29,483,312" tokens | MIX |
| pateus #64301 [69] | 11-27 | Plus / Sol | "100% of the five-hour usage allowance" | no tokens in public body |
| Tenriffa posts 15–16 [64] | 12-01/02 | Plus / Astra High, Ultra | "10 pp"; "0 pp ... Immediately rate limited" | % (best Astra lead) |
| PerfectScholar #63954 [70] | 11-25 | Plus / Astra | weekly "100% -> 84%" | % |
| oraziocost-dev #63097 [71] | 11-22 | Pro 100 / Sol xhigh | weekly "Approximately 40%" to "0% / exhausted" | % |
| Dialogue [72] | 11-26 | Pro 100 pilot / Astra | "about 10 points" weekly | %; shared Chat+Work meter |
| szhlopp [73] | 12-01 | Pro 200 / Sol | "literally 5% of it disappear" | % |
| #65228 [74] | 12-02 | Pro 500 / Astra + Sol | "Peak weekly usage" 56% to 100% | MIX; throughput |
| #64609 [75] | 11-29 | Pro 200 / Sol | limit hit at "100% ... remaining" | meter bug |
| #65194 [76] | 12-02 | Pro (sub-tier unstated) / Astra | "9% used" | T? ; no tokens |
| #64983 [77] | 12-01 | Plus / Astra | "90k / 258k tokens (35% used)" | context occupancy, not consumption |
| #65233 [78] | 12-02 | Plus / Sol | "5 minutes and 58 seconds" | no tokens |
| #63138 [79] | 11-22 | Plus / Astra | "at least approximately 5 times faster" | rough estimate |
| merefield [80] | 11-18 | n/s / Sol, Astra | "GPT-6.2-Sol HIGH DIGBENCH P-2 WIN 18m46s 9M ~$1.4185" | T?; no meter |
| HN ariwilson, asadm [23] | 11-18/20 | n/s / Astra, Sol | "$1.11 per fix" | no plan meter |
| Kevin13 205982 [55] | 11-27 | Pro / Neon | "$19.97", "72%" weekly | custom-agent surcharge window |
| 12HCL after 26 Nov [65] | 11-27 | Pro / Neon | "about $0.31" per 1% | custom-agent surcharge window |
| mascarenhas #1890 [10] | 11-26 | "consumer OAuth plan" / Neon XHigh | "~$6.00 API-equivalent per weekly percentage point" | T? |
| williamnie #2086 [66] | 12-01 | n/s / Neon + Hydrogen | "3.92%" five-hour, "2.39%" weekly | T?; MIX |
| Jiarong_Van [81] | 11-28 | Pro / Neon then Carbon | "48.92M total tokens consuming 40.74 percentage points of my weekly quota (75.13% -> 34.39%)" | MIX; PL |
| Vellerok_Olitos [82] | 11-19 | n/s / Carbon High | "$16.69 ... 7.79M uncached input vs 1.74M cached, 94K output" | T?; no meter |
| kirillshsh #1665 [83] | 11-19 | n/s / Neon + Carbon | "consumed 44% of the weekly Gemini quota" | MIX; T? |
| qirenzhr [84] | 12-02 | "Google AI Ultra ($200/mo)" / Carbon + Neon | "input_tokens": 438297; "~$1.75+" | MIX; no meter |
| Erdemozkan, ozzyglenn [85] | 12-01/02 | Pro or n/s / Carbon (± Neon) | "60% of my weekly limit" | MIX or %; T? |
| Speer_Albert [86] | 12-02 | Pro / Neon + Carbon | "64% burned" | MIX |
| BryanORourke [87] | 11-20 | Ultra $199.99 / Neon | "0.00%" | % |
| Adam Holter [88] | 11-23† | Pro, Ultra 5x, 20x / Neon | Pro "21x", Ultra 5x "24x", Ultra 20x "48x"; "Neon preliminary" | DER (ratio chart) |
| Wokey Codex [24] | data 11-23 to 11-30 | Plus; Pro $200 / mixed | Plus "≈ $47 of API use a week"; Pro $200 "≈ $1,095" | AGG; DER; MIX |
| Wokey Antigravity [25] | undated | Pro; Ultra $199.99 / pool | Pro "≈ $92" per week, "$24" per 5h; Ultra "≈ $1,300", "$370" | AGG; regression; MIX |
| goremy [89] | 11-28 | Ultra $200 / Neon (unnamed creator) | "$330/5h", "$1,139/wk" | AGG; second-hand |
| t3code #27096 [90] | 10-29 | n/s / Muse Wonder Full | "20%" five-hour, "45%" weekly | not Ember |
| tokscale [26] | to 12-02 | — / Ember | "617.2M" tokens | AGG; no tier, no meter |

No Muse Ember report met the rule. HN, GitHub, press and trackers gave no Ember meter reading on any named plan; the only Muse Code meter reports in the window concern Muse Wonder or Wonder Full.

### C. Boundary conditions on the eligible rows

Sol × Plus spans the correction. haowang measured a meter OpenAI later said "incorrectly discounted" Sol, and half his tracker windows carry a Business label [5, 13]. masik posted at 13:06 UTC on 2026-11-25 through a third-party client; OpenAI's email gives no effective timestamp beyond "Starting now", so the row sits on the boundary [6, 62]. aungaung99's two-point drop conflicts with the client's own "1% used" event [63]. Tenriffa's tokens span about 26 hours and are not split by window [64]. Counting post-correction reports only gives 2; counting post-correction reports that cover a full window gives 1.

Neon × AI Pro sits on a moving floor. 12HCL's window begins on the day of the Argon-bucket merge and spans the 11-24 and 11-25 efficiency claims [49, 8, 9]; Kevin13's default-agent test postdates them and was repeated after the revert [50]. Kevin13 quotes the CLI's `/usage` text, "Quota is consumed proportionally to the cost of the tokens" [50]. If that string holds, sourced claims A (quota tracks token cost) and B (Google's gains are stated per task [7, 8, 9]) jointly imply that the efficiency claims reduce tokens per task rather than change dollars per meter-percent; Google has not stated this. Both observers are on student-discount Pro, and Kevin13 diagnosed 12HCL's problem in the same thread [65], so a same-thread rule gives 1.

Neon × Ultra tiers rest on uncertain sizing. ferghost1 posted in issue #2086, which reports the weekly pool as only "~1.64x" the five-hour pool [66]. Separately, LAN-TIAN documented an Ultra 20x account whose meter behaved as untiered while the client logged "SetUserTier called with userTier: \"\"" (2026-11-19 to 11-24) [91], so a tier label alone is weak evidence of the entitlement applied. Zydr114 gives no cache-read or output totals and documents an eviction anomaly [67]. Under strict readings both Ultra cells fall to 0.

## 5. Per-Cell Verdicts

"Weak" marks a flag that limits a report's value as a measurement (lower bound, one- or two-point meter resolution, missing token components, bug-state window, correlated observer). Every count covers reached venues only; Reddit, Bluesky, Zhihu, X search and LINUX DO search are unaudited.

| Cell | Verdict line |
|---|---|
| GPT-6.2 Sol × Plus | **4 independent eligible reports; values:** PRE, haowang Sol-only "$11.78" with "76.61M" input and "$10.75" with "71.61M" per exhausted five-hour window, tracker-priced at list [13]; PRE/boundary, masik "более трёх миллионов" tokens incl. cache for "11%" of five-hour (lower bound) [62]; POST, aungaung99 "68,468" tokens for five-hour "100%" to "98%" (weak) [63]; POST, Tenriffa "180.73 million processed tokens" across windows at "100.5%", "98.2%" and a third exhausted [64]. Strict current-regime count: 2 (1 weak). |
| GPT-6.2 Sol × Pro 100 | 0 independent eligible reports; values not found (percent-only near-miss #63097) [71]. |
| GPT-6.2 Sol × Pro 200 | 0 independent eligible reports; values not found (szhlopp percent-only; #64609 meter bug) [73, 75]. |
| GPT-6.2 Sol × Pro 500 | 0 independent eligible reports; values not found (#65228 mixes Astra and Sol) [74]. |
| GPT-6.2 Astra × Plus | 0 independent eligible reports; values not found (#63954 and Tenriffa posts 15–16 percent-only; #64133 mixed) [70, 64, 68]. |
| GPT-6.2 Astra × Pro 100 | 0 independent eligible reports; values not found (Dialogue percent-only) [72]. |
| GPT-6.2 Astra × Pro 200 | 0 independent eligible reports; values not found. |
| GPT-6.2 Astra × Pro 500 | 0 independent eligible reports; values not found (#65228 mixed) [74]. |
| Gemini 4 Neon × AI Pro (Antigravity) | **2 independent eligible reports; values:** "about $1.10" per 1% weekly, 23–25 Nov (12HCL) [65]; "$1.20" per 1% weekly, default agent, 11-27 and again 11-30 (Kevin13) [50]. Both poster-priced at list, both student-discount Pro (equivalence to standard Pro not confirmed by Google), same thread; strict count 1. Surcharge-window values "$0.31" and "$0.30" excluded. |
| Gemini 4 Neon × Ultra 5x (Antigravity) | 0 clean; 1 conditional report (flags: uncached input only, cache-eviction anomaly): "~15%" weekly for "~17.5M uncached input" [67]. Strict reading 0. |
| Gemini 4 Neon × Ultra 20x (Antigravity) | 1 independent eligible report (flags: tokens only, single-model on CLI ledger only, posted in a thread reporting a weekly-vs-five-hour sizing bug): "4.37%" weekly and "6.13%" five-hour for "2,008,841" uncached, "20,315,182" cache-read and "285,546" output tokens [66]. Strict reading 0. |
| Gemini 4 Neon × Pro / Ultra 5x / Ultra 20x (Gemini app) | 0 independent eligible reports each; values not found. The app exposes "Settings → Usage Limits" [18], but no in-window post ties it to tokens or dollars. |
| Gemini 4 Carbon × AI Pro (since 11-23) / Ultra 5x / Ultra 20x (Antigravity) | 0 independent eligible reports each; values not found. Carbon draws the pooled Gemini meter, and every Carbon report is mixed or lacks a meter [81, 83, 84]. |
| Gemini 4 Carbon × Ultra 5x / Ultra 20x (Gemini app); × Pro (Gemini app) | 0 each; values not found. Carbon on Pro in the app is itself not found [20]. |
| Muse Ember × Everyday / High / Power / Maximum | 0 independent eligible reports each; values not found [90, 26]. |

Looking ahead, three provider moves would change these verdicts. OpenAI's December shared ChatGPT and Codex token allowance [39] will put Chat traffic inside the same meter and supersede the Sol rows as a description of the current regime. If Google confirms the #2086 sizing bug, the Ultra 20x reading becomes a bug-state reading [66]. Leads that could convert near-misses: Tenriffa says "All four original logs have been preserved" for the Astra tests [64]; the #65228 author holds Pro 500 local logs [74]; and the 46 unread comments on #1890 [10]. The queued Reddit, Zhihu and LINUX DO search endpoints are where tracker users most often post.

## 6. Labelled Arithmetic

Everything here is the researcher's arithmetic, not a source figure, and none of it is used in §§1–5.

1. **X post-ID dates.** Formula: UTC ms = (id >> 22) + 1288834974657. Results: 2119296267545419987 → 2026-11-08T05:09:39Z [32]; 2125284868414394550 → 2026-11-24T17:46:13Z [36]; 2125784147889393806 → 2026-11-26T02:50:10Z, matching the page's "2:50 AM · Nov 26, 2026" [5]; 2118855362518675720 → 2026-11-06T23:57:39Z [41]; 2121380918355234957 → 2026-11-13T23:13:18Z [42]; 2122836883877347836 → 2026-11-17T23:38:48Z [43]; 2124070033534161407 → 2026-11-21T09:18:53Z [7]; 2124960419429458207 → 2026-11-23T20:16:58Z [48]; 2124971131312734707 → 2026-11-23T20:59:32Z [49]; 2125337132021780867 → 2026-11-24T21:13:53Z [8]; 2125641696377712968 → 2026-11-25T17:24:07Z [9]; 2125851902009311306 → 2026-11-26T07:19:24Z [51]; 2127648858826223888 → 2026-12-01T06:19:52Z [52]; 2124931049327083971 → 2026-11-23T18:20:16Z [88]; 2057658091831996593 → 2026-05-22T03:01:33Z [28].
2. **haowang W1 reproduces from list prices** [13, 1]. Uncached input = 76.61M − 75.70M cache read = 0.91M. 0.91 × $2 + 75.70 × $0.10 + 0.2386 × $10 = 1.82 + 7.57 + 2.386 = $11.776, matching "$11.78"; the tracker's dollars are tokens × list price. Plus-labelled mean: ($11.78 + $10.75) ÷ 2 = $11.265 per window; Sol-only input (76.61 + 71.61) ÷ 2 = 74.11M.
3. **Tenriffa per window** [64, 1]. Assuming the third window ended at 100% and all tokens fall inside the three windows: 180.73M ÷ (1.005 + 0.982 + 1.00) = 60.5M per 100%. At Sol list: 2.02 × 2 + 178.36 × 0.10 + 0.342 × 10 = $25.296, or $8.47 per 100%.
4. **Cross-regime comparison (direction only)** [5, 6]. Dollars: 8.47 ÷ 11.265 = 0.75. Tokens: 60.5 ÷ 74.11 = 0.82. "25% faster" read as 1 ÷ 1.25 = 0.80 (or 0.75); Astra's "40%" as 1 ÷ 1.40 = 0.714 (or 0.60). Different users, tasks and cache mixes; this settles nothing.
5. **aungaung99** [63]. Uncached input 68,155 − 47,872 = 20,283. 20,283 × $2/M + 47,872 × $0.10/M + 313 × $10/M = $0.0485; $0.0242 per point if the drop was 2 points, $0.0485 if 1.
6. **masik** [62]. Cache split unknown: 3.0M tokens cost $0.30 if all cached, $6.00 if all uncached, for 11% of five-hour; 3.0M ÷ 0.11 = 27.3M implied per full window (lower bound).
7. **Kevin13** [50, 55, 46]. $0.562 ÷ 0.469 = $1.198 per 1% weekly. Custom-agent check: 2.0 × $3 + 41.3 × $0.15 + 0.52 × $15 = $19.995, against the stated "$19.97".
8. **12HCL** [65]. $18.39 ÷ 16 = $1.149 per 1% weekly on 25 Nov, against "about $1.10" over 23–25 Nov. His approximate A/B readings (default 0.48 ÷ 1.0; custom 0.37 ÷ 5.5) give a 7.1x ratio against the reported ~4x, so they are imprecise.
9. **ferghost1 at Neon list** [66, 46]. 2.008841 × 3 = 6.027; 20.315182 × 0.15 = 3.047; 0.285546 × 15 = 4.283; total $13.357; $3.06 per weekly point, $2.18 per five-hour point.
10. **Zydr114 lower bound** [67, 46]. 17.5M × $3/M = $52.50; ÷ 15 = at least $3.50 per weekly point (uncached input only).
11. **Implied tier ratios** [3, 10]. Ultra 20x vs Pro: 3.06 ÷ 1.20 = 2.55x; Ultra 5x vs Pro: 3.50 ÷ 1.20 = at least 2.9x; neither matches Google's 5X or 20X. #1890's "$6.00" ÷ 1.20 = 5.0x Pro, but its tier is unstated and it is assigned to no cell.
12. **Jiarong_Van (mixed models, illustrative)** [81]. $17.75 ÷ 40.74 = $0.436 per weekly point.
13. **Google's Neon claims compounded** [7, 8, 9]. 1.22 × (1 ÷ 0.88) × 1.28 = 1.774, against "close to 75%"; whether the claims compound is not stated.
14. **Muse Code ladder** [4]. 5x, 20x and 80x of "10-50 prompts every 5 hours" give 50–250, 200–1,000 and 800–4,000 prompts per five hours across all models; Meta states neither these figures nor an Ember weight.

## Sources
(see pass 2)
