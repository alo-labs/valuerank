# Plan Allowances for Five No-Route Models: Provider Terms and End-User Meter Evidence, as of 2026-12-02

As of 2026-12-02 no provider publishes a dollar, token or credit allowance for GPT-6.2 Sol, GPT-6.2 Astra, Gemini 4 Neon, Gemini 4 Carbon or Muse Ember on any named tier. Published numerators are limited to Plus message ranges per five hours (OpenAI) [1], tier ratios and qualitative quota descriptions (Google) [2, 3], and an Everyday prompt range plus multipliers (Meta) [4]. Metering changed while users were measuring: after OpenAI's 2026-11-26 correction, limits are reached "40% faster" on Astra and "25% faster" on Sol [5, 6]; Google made three Neon efficiency claims [7, 8, 9] and reverted a custom-agent surcharge on 2026-11-30 [10]; Meta added Ember to all Muse Code plans [11]. Eligible end-user reports exist for four cells only, all flagged: Sol × Plus (4), Neon × AI Pro in Antigravity (2), Neon × Ultra 20x (1); Neon × Ultra 5x has 1 conditional report, excluded. All other cells: not found in reached venues. Reddit, Bluesky, Zhihu, X search and LINUX DO search were not reached.

**Scope.** Cells covered, as named in the brief for ValueRank: GPT-6.2 Sol and GPT-6.2 Astra on ChatGPT Plus ($20), ChatGPT Pro 100, ChatGPT Pro 200 and ChatGPT Pro 500; Gemini 4 Neon and Gemini 4 Carbon on Google AI Pro, Google AI Ultra 5x ($99.99) and Google AI Ultra 20x ($199.99), in Antigravity and the Gemini app; Muse Ember on Muse Code Everyday ($5), Muse Code High ($15), Muse Code Power ($50) and Muse Code Maximum ($200). Source venues to sweep are listed in §2.

## 1. Method and Volume

Part A used provider primary documents (pricing pages, help centres, release notes, changelogs, blogs and staff X posts; listed in §2). Part B used dated first-person posts. Each page was fetched with a plain HTTP GET (no cookies, no JavaScript) and its raw bytes saved under `archive/`. A `MANIFEST.tsv` row records URL, fetch time UTC, SHA-256, bytes, HTTP status and file. No login was automated, no Cloudflare or bot challenge was solved, and no cookie, token or credential was printed or stored.

| Item | Volume |
|---|---|
| Web queries | 26 planned (5 adversarial: billing undercount, quota-drain bugs, Ember absence, no official change); 16 fetch batches; two gap-fill passes |
| OpenAI Developer Community | Threads 1409401 (1,063 posts) and 1411466 (420 posts) read in full; six smaller threads |
| GitHub | openai/codex: 11 search-API queries, 74 issues created after 2026-11-16 screened; antigravity-cli: 270 quota hits, up to 50 inspected per query; "Muse Code": 923 hits screened |
| Google AI developer forum | About 30 threads as Discourse JSON; about 40 posters checked for model mixing |
| Sources recorded / archive | About 230 sources; 397 manifest rows (316 HTTP 200 archived, 73 HTTP 403, 3 HTTP 404, 2 HTTP 422, 1 HTTP 503, 2 connection errors) |

**Eligibility.** A Part B report is eligible only if it:

1. is dated 2026-10-02 to 2026-12-02 and was opened;
2. names one model, with the observer's ledger showing that model drew all or nearly all metered usage — necessary because Antigravity's "GEMINI MODELS" meter pools Neon, Carbon and other models [12] and Codex meters are shared across models [1];
3. names one tier; and
4. ties a meter reading to tokens or API-priced dollars for the same span.

**Flags.**

- **PL** = poster-priced at list (observer or tracker multiplied logged tokens by list price; stays eligible, as the brief's "derived" category covers ratio, credit-table and regression figures).
- **DER / AGG** = derived / aggregator, never counted.
- **MIX** = several models drew the meter.
- **T? / M?** = tier / model not stated.
- **%** = percentage only.
- **NB** = page not byte-exact.

Each row also carries its metering regime: OpenAI PRE or POST the 2026-11-26 correction [5, 6]; Google before, during or after the 2026-11-26 to 11-30 custom-agent surcharge [10]. Values are never pooled across regimes. Independent means separate accounts and measurements; a shared thread is noted as correlation. Dates marked † were decoded from X post IDs (§6). Sections 1 to 5 contain no arithmetic by the researcher.

**Archive limitations.** The session's egress proxy refused github.com issue pages and api.github.com with HTTP 403 (a policy denial, not routed around), so GitHub quotes are crawler text and NB; search-API JSON was archived. LINUX DO topic 3204066 returned a Cloudflare challenge, so its text is a crawler render [13]. X posts and the Antigravity changelog archive as JavaScript shells, so their quoted text comes from a rendered crawl [14].

## 2. Reached and Not Reached

| Venue | Status (as of 2026-12-02) | Archive | Cells most exposed to the gap |
|---|---|---|---|
| OpenAI help centre, Codex pricing and changelog, launch post [1, 15, 16, 17] | Reached | Byte-exact | — |
| OpenAI Developer Community | Reached: threads 1409401, 1411466, 1417531, 1420514, 1422616 | Key threads byte-exact; some mid-thread chunks not saved | — |
| GitHub openai/codex | Partial: search API; issue pages via crawler | NB (proxy 403) | Sol/Astra × Pro tiers |
| GitHub google-antigravity/antigravity-cli | Partial: #1890, #2086 via crawler; 46 collapsed comments on #1890 unread | NB | Neon × Ultra tiers |
| GitHub google-gemini org | No separate sweep recorded | — | Google cells |
| Google AI developer forum | Reached (Discourse JSON) | Byte-exact | — |
| Antigravity docs/blog/changelog; Gemini Apps Help; Gemini release notes; Google One [2, 14, 18, 19, 20] | Reached | Byte-exact except changelog (JS shell) | — |
| Meta docs, blog and changelog [4, 11, 21, 22] | Reached; Wayback snapshot nearest 2026-11-05 returned 403, not bypassed | Byte-exact | Ember baseline |
| X | Partial: status pages only; search requires login | JS shells | All |
| Reddit (all nine listed subreddits) | **Not reached**: 403; escalated, still queued | — | All, especially OpenAI Pro tiers and Ember |
| Bluesky; Zhihu | **Not reached**: 403 / login wall; queued | — | All |
| LINUX DO | Partial: topic text only; search behind Cloudflare; queued | Screenshots only | Sol cells |
| Hacker News [23]; V2EX | Reached; 0 eligible | HN JSON byte-exact | — |
| YouTube | Partial: result titles only | — | All |
| Trackers: Wokey [24, 25], tokscale [26], LimitDigest, OneHuman, Codexometer; Atlas ADE (Claude only, discarded); aiplans.dev and ccusage-style tools (no in-scope rows) | Partial | Byte-exact where captured | — |

The browser lane was unavailable, so queued escalations were not drained; every 0 in §5 covers reached venues only.

## 3. Part A: Plan Terms and Changes Since 2026-11-05

### A. Classification rule and pre-window baseline

**Raises** or **cuts** means the provider states a change in how much of the named model a tier buys, as a factor or explicit more-or-less language; a model added to a plan counts as raises with no factor. One-off resets and display changes are **unchanged** (resets still move Part B window boundaries). **Cannot be classified** means the provider states no size or direction for the named model.

Baseline terms before 2026-11-05, for context only:

- **OpenAI**, 2026-10-29: "Pro 100 and Pro 500 plans now include twice their previous Work and Codex allowance." [27], with "Plus usage is unchanged." [15].
- **Google**, 2026-05-19: Ultra $100 gets "5X worth of tokens" and Ultra $200 "20X worth of tokens" compared with Pro, from one pool "drawn down according to API pricing" [3]; 2026-05-22†: "We just 3xed the Antigravity limits again, but this time, the weekly quotas." [28].
- **Meta**, current page (undated): the ladder includes Maximum at "80x more usage than the Everyday Usage plan" [4, 29].

### B. OpenAI: GPT-6.2 Sol and Astra × Plus $20, Pro 100, Pro 200, Pro 500

| Date | Plan(s) | Model(s) | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 2026-11-08† | Pro 100/200/500 vs Plus | all | [30] | "all Pro plans have no 5-hour limits, and give the following usage compared to Plus. ✅ Pro 100 = 10X ✅ Pro 200 = 20X ✅ Pro 500 = 50X" | Cannot be classified (restates a ratio) |
| 2026-11-13 | Plus, Pro (Japan purchases) | credits | [31] | "Credits purchased in Japan after November 13, 2026 expire 180 days from purchase." | Cuts credit lifetime (Japan only; no factor) |
| 2026-11-17 | Plus, Pro 100/200/500 | Sol, Astra added | [27, 17] | "available to all Plus, Pro, Enterprise, and Edu users in ChatGPT Work and Codex" | Raises (models added; no factor) |
| 2026-11-17 | paid plans | Sol | [16] | "With GPT-6.2 Sol, you can complete more tasks on the same paid plan than with GPT-6.1 Sol." | Raises (no factor) |
| 2026-11-17 | Pro 200 | Sol Ultrafast | [15, 16] | "On Pro 200, Ultrafast is available only for GPT-6.2 Sol in Codex, using your existing plan limits." | Raises mode access; allowance effect cannot be classified |
| 2026-11-17 rule (page undated) | Pro 200, Pro 500 | Sol, Astra Ultrafast | [32, 1] | Paraphrase: Ultrafast draws included Work and Codex allowance at 6x the Standard rate for the selected model | Metering rule (6x on included usage). Credits "cost 3x the Standard rate through February 28, 2027. Both cost 6x starting March 1, 2027" (scheduled cut, credits only) |
| standing (page undated) | Plus, Pro | Sol, Astra | [1] | Fast multiplier table: "GPT-6.2 Astra GPT-6.2 Sol 2x 2x" | Metering rule; GPT-6 and GPT-6.1 stay at 2.5x Fast and 8x Ultrafast [15] |
| 2026-11-26† (X; forum-quoted email) | Go, Plus, Pro, Business | Astra, Sol | [5, 6] | "Starting now, you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than you did last week." | **Cuts:** Astra 40%, Sol 25%, against a launch week OpenAI calls "incorrectly discounted"; "won't charge you for the difference on past usage" |
| 2026-11-26 | Go, Plus, Pro, Business | all | [5] | "one banked reset for everyone on Go, Plus, Pro, and Business" | Unchanged (one-off) |
| 2026-11-24 (TechCrunch: X post "on Tuesday") | Pro (small group) | all | [60, 61] | "We're beginning to roll out the combined Chat and Work experience to a small group of Pro users" | Cannot be classified (pilot shared meter; no size) |
| "Starting in December" (page undated) | Plus, Pro, Business | all | [33] | Paraphrase: the usage allowance will be shared across ChatGPT and Codex and measured in tokens; Instant chat will not draw from it | Cannot be classified (pool size not published) |
| in window | Plus $20; Pro $100/$200/$500 | — | [1, 15] | "Plans at $100, $200, or $500 USD per month" | Unchanged (no price change found) |

No other release-note or changelog entry in the window changes Plus or Pro limits or prices [27, 16]. The Pro tiers, Work-and-Codex and usage-limits pages carried "Updated: 20 hours ago" stamps on 2026-12-02; with no diff available these edits cannot be classified [15, 32, 33]. The Codex pricing page's Plus card still lists "GPT-6.1 Sol and GPT-6 Luna" and "Ultrafast mode access on Pro $500", lagging the 2026-11-17 launch that the same page's feature section reflects [1].

### C. Google: Gemini 4 Neon and Carbon × AI Pro, Ultra 5x $99.99, Ultra 20x $199.99 (Antigravity and Gemini app)

| Date (UTC) | Plan(s) | Model(s) / surface | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 11-06†, 11-13†, 11-17†, 11-26†, 12-01† | all Antigravity | Gemini quota (11-17: "all models") | [62, 63, 64, 34, 35] | "Resetting Gemini quota for all Antigravity users for Thanksgiving!" (11-26) | Unchanged (resets; no multiplier) |
| 2026-11-10 | Ultra 5x, 20x | Carbon added; Antigravity, Gemini app | [36] | "It is also rolling out to all Google AI Ultra subscribers in Google Antigravity, the Gemini app, and AI Mode in Search." | Raises (model added; no factor) |
| 2026-11-17 → 12-02 | consumer plans | agy CLI, model selector | [14] | 11-17: "weekly quota errors now stop the turn right away"; 11-30: "highlight any quota with 20% or less remaining"; 12-02: a new `agy usage` subcommand for checking account quota (paraphrase) | Unchanged (behaviour or display) |
| 2026-11-18 | paid Pro, Ultra 5x, 20x | Neon added; Antigravity, Gemini app | [37] | "for paid Google AI Pro and Ultra subscribers in Google Antigravity, and for Pro and Ultra subscribers in the Gemini app" | Raises (model added; no factor) |
| 2026-11-21† | all Antigravity | Neon | [7] | "The caching improvements have increased the amount you can get done in quota by 22%." | Raises, +22% |
| 2026-11-23† | paid Pro | Carbon added; Antigravity | [38, 2, 12] | "Paid Pro users will now have access to Carbon" | Raises (model added; same-post reset unchanged) |
| 2026-11-23† | paid Pro | Argon bucket merged into Gemini bucket | [39] | "The capacity from that is moving to the general Gemini bucket, so you can also just use more Argon, Carbon, and (most importantly) Neon!" | Raises, direction only; Ultra not stated |
| 2026-11-23 | Pro, Ultra | planner/executor mode | [14] | "now start at High thinking effort when available instead of the highest" | Cannot be classified |
| 2026-11-24† | all Antigravity | Neon | [8] | "On Neon, it now consumes 12% less quota per task" | Raises, 12% less quota per task |
| 2026-11-25† | all Antigravity | Neon | [9] | "you can complete 28% more tasks within quota" | Raises, +28% tasks; post also says "close to 75%" over five days |
| 2026-11-26 → 11-30 | consumer plans via agy CLI 1.5.17 | Gemini pool, custom agents only | [10, 40] | 11-27: "This is intentional, not a regression." 11-30: "We have reverted this change, no update required on your end." | **Cuts** for custom agents only (Google: "a higher rate"; users measured "exactly 4.00×"; "The default agent and built-in agents are unchanged"); reverted, net unchanged |
| effective 11-30; posted 12-01† | Free, Plus, Pro, Ultra | Argon, 3.8 Flash removed | [35] | "consolidate capacity around the models you love like Neon" | Cannot be classified for Neon or Carbon |
| after 2026-11-30 | API price (pool weighted by API price) | Carbon | [36, 3] | Introductory "$2 per million input tokens and $10 per million output tokens", then $4 / $20 (paraphrase) | Cannot be classified for plans |
| in window | Pro $19.99; Ultra 5x $99.99; Ultra 20x $199.99 | — | [20] | Plan page lists Ultra 20x at $199.99 per month (paraphrase) | Unchanged (no price change found) |
| in window | Gemini app, all tiers | Neon, Carbon | [18, 19] | "AI Ultra 5x or 20x higher than AI Pro limits" | Unchanged; release notes end at 2026.11.19 with no limits entry |
| 2026-12-01 (Wisevoter, secondary) | paid Antigravity | weekly quota | [41, 28, 35] | "Weekly Gemini quotas for all paid Antigravity plans were increased to three times" | **Rejected:** the 3x primary dates to 2026-05-22; the 2026-12-01 primary announces only a reset; no changelog entry [14] |

No Google source says whether paid student-discount AI Pro has the same Antigravity limits as standard AI Pro. A non-staff forum poster (Rebbanpalli_Naveen, 2026-11-27; archived forum JSON: staff false, title "Regular") said "paid student plans do not have lower Antigravity limits than regular AI Pro plans", restating the reporter's own reading of the Plans page [42]; that page distinguishes only paid plans from "standard free and promotional trials", which get "A lower quota entitlement" [2]. Carbon on AI Pro in the Gemini app: not found; Google's plan page lists Carbon under Ultra only [20].

### D. Meta: Muse Ember × Muse Code Everyday $5, High $15, Power $50, Maximum $200

| Date | Plan(s) | Model(s) | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 2026-11-09 (brief) | all four | Ember added | [11, 21] | "Muse Ember is now available in all Muse Code subscription plans" | Raises (model added; no factor); earlier absence unverified (Wayback 403) |
| standing (undated) | all | Ember | [21] | "On a Muse Code subscription, a request with more than 200K input tokens uses your plan's usage faster." | Cannot be classified (no factor) |
| standing (undated) | all | all | [4] | "In Contributor mode, you get more usage from your plan in exchange for letting Meta use your content"; "Your plan has a five-hour allowance and a weekly allowance." | Cannot be classified / unchanged |
| in window | $5/$15/$50/$200 | — | [29, 43] | "No new Meta post on Muse Code usage since Oct 16 (checked 2026-12-02)." | First-party change not found; secondary sources only |

The Meta changelog's entries are undated and none mentions Ember [22]; OneHuman's "Muse Ember added since Nov 3" conflicts with the brief's 2026-11-09 launch date [29].

### E. Provider-published numerators

| Provider | Item | Verbatim, or not found | Source |
|---|---|---|---|
| OpenAI | Plus local messages per five hours | "GPT-6.2 Astra 6-50"; "GPT-6.2 Sol 17-180" (estimates, "not fixed message limits") | [1] |
| OpenAI | Pro five-hour limit | "Pro plans currently have no five-hour limit." | [1] |
| OpenAI | Pro 100/200/500 weekly size | Not found; the page's unit example is "illustrative and do not represent published plan quotas" | [15] |
| OpenAI | Credits per 1M input / cached / output | Astra "200 credits 10 credits 1,000 credits"; Sol "50 credits 2.5 credits 250 credits" | [1] |
| OpenAI | USD per 1M input / cached / output | Astra $8 / $0.40 / $40 (paraphrase); Sol "$2, $0.10, and $10 per million" | [1, 17] |
| OpenAI | Dollar price of a personal-plan credit | Not found ("Credit purchase prices and applicable discounts depend on your plan") | [1, 31] |
| OpenAI | Cache; long context | "Codex credit billing has no separate cache-write charge."; GPT-6.2 long-context surcharge not found | [1] |
| OpenAI | December shared pool size | Not found | [33] |
| Google | Antigravity paid Pro / Ultra | "A high, generous quota, refreshed every five hours until the weekly limit is reached" / "The highest, most generous quota, refreshed every five hours" | [2] |
| Google | Gemini app | "AI Pro 4x higher than standard limits"; "AI Ultra 5x or 20x higher than AI Pro limits"; meter at "Settings → Usage Limits" | [18] |
| Google | AI credits | "2,500, 5,000, or 20,000 AI credits", "deducted based on standard API pricing"; dollar rate per credit not found | [44, 18] |
| Google | Neon API | $3 input, $0.15 cached input and $15 output per million tokens (paraphrase) | [37] |
| Google | Any dollar, token or message quota for Pro or Ultra | Not found | [2, 14] |
| Meta | Everyday | "Send 10-50 prompts every 5 hours, including image and video uploads" | [4] |
| Meta | High / Power / Maximum | "5x" / "20x" / "80x more usage than the Everyday Usage plan" | [4] |
| Meta | Weekly size; Ember-specific numerator | Not found | [4, 29, 21] |
| Meta | Ember API | "$0.10 input / $0.50 output per million tokens for up to 200k input tokens, and $0.30 input / $1.50 output" above | [11] |

## 4. Part B: End-User Reports Dated 2026-10-02 to 2026-12-02

### A. Eligible reports, with flags

| # | Observer | URL | Tier | Model | Report date | Window (start/end) | Quoted figures (verbatim) | Effort / speed | Entrypoint | Regime | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | haowang | [13] | Plus (post text, all four windows) | GPT-6.2 Sol | 2026-11-19 | four exhausted five-hour windows; times n/s | "11.93 10.91 11.51 11.18, 平均 11.38"; "6.2-sol 一个 Plus 5h 额度可以用七八十兆 tokens"; "所有成本均未考虑长上下文阶梯价"; average input about 80.89M (paraphrase) | n/s | tracker of local Codex logs | PRE | PL; NB; per archived screenshot images (not in page text): codex-auto-review rows, W3–W4 labelled "Business" |
| 2 | masik19772097-ux | [45] | "paying ChatGPT Plus" | openai/gpt-6.2-sol | 2026-11-25 13:06 UTC | five-hour; n/s | "85 обращений к модели, более трёх миллионов обработанных токенов с учётом кэша и 11% пятичасового лимита" | n/s | OpenCode 2.3.2 via ChatGPT OAuth | PRE / boundary | lower bound; no cache split; third-party client; NB; weak |
| 3 | aungaung99 | [46] | Plus | GPT-6.2 Sol | 2026-11-29 | five-hour; one 17-second task | "Before: 5-hour limit 100%, Weekly 16%. After: 5-hour limit 98%"; "Total tokens: 68,468" (68,155 input incl. 47,872 cached; 313 output); "the last rate limit event reported 1% used" | Medium; Fast off | Codex Desktop, Windows 11 | POST | meter resolution; 2% vs 1% conflict; NB; weak |
| 4 | Tenriffa | [47] | Plus | GPT-6.2 Sol ("No Astra usage") | 2026-11-29 | 2026-11-28 "07:32-12:32 UTC: 100.5%"; "12:38-17:38 UTC: 98.2%"; a third window exhausted; tokens logged 11-28 08:12 to 11-29 10:20 UTC | "761 model usage records; 180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens" | medium; Standard | Codex Desktop, macOS | POST | tokens not split per window |
| 5 | 12HCL | [48] | "Google AI Pro, paid, student discount" | Gemini 4 Neon (High) | 2026-11-27 | weekly; data 23–25 Nov | "per 1% of the weekly limit about $1.10"; "25 Nov: $18.39 of Neon used 16% of the weekly limit" | High | agy CLI via `agy acp --agent` | before surcharge; spans 11-23/24/25 changes | PL ("cached input at 5%"); no cache split; student-discount Pro; same thread as #6; weak |
| 6 | Kevin13 | [40] | "Google AI Pro" ("paid India student plan" [42]) | Gemini 4 Neon (High) | 2026-11-27; re-test 2026-11-30 | weekly; one A/B turn pair via `/usage` | default agent "$0.562" for "0.469%" weekly; stated cost per 1% of weekly limit about $1.20 (paraphrase); 11-30: "Default agent: $1.20 per 1%, unchanged" | High | agy CLI 1.5.18 / 1.5.20 | default agent (unaffected); re-tested after revert | PL ("$3/M input, $0.15/M cached, $15/M output"); student-discount Pro; small sample |
| 7 | ferghost1 | [49] | "Google AI Ultra 20x consumer plan" | Gemini 4 Neon (high 172 calls, xhigh 18) | 2026-12-01 | weekly and five-hour, from a simultaneous reset to T+1h55m | weekly "95.63% (4.37% used)"; five-hour "93.87% (6.13% used)"; "2,008,841" uncached input, "20,315,182" cache read, "285,546" output | high, xhigh | agy CLI 1.5.20, Linux | first window after 12-01 reset | tokens only; single model on CLI ledger only; sizing-bug thread; NB |
| 8 | Zydr114 | [50] | "Google AI Ultra (5x)" | Gemini 4 Neon (Extra) | 2026-11-19 | one ~50-minute session | "~15% of my weekly Ultra 5x quota"; "~17.5M uncached input" | Extra | Antigravity Desktop 2.33.0 | after 11-17T23:38Z reset [64] | **conditional:** uncached input only; cache-eviction anomaly; approximate |

### B. Ineligible near-misses (handle — disqualifier)

- **#64133** — Plus, Sol Low plus Astra High, "29,483,312" tokens; MIX [51].
- **Tenriffa posts 15–16** — Plus, Astra High and "Astra Ultra"; percentage-point readings only [47].
- **oraziocost-dev #63097** — Pro 100, Sol xhigh, weekly "Approximately 40%" to exhausted; % [52].
- **#65228** — Pro 500, Astra plus Sol, "Peak weekly usage" 56% to 100%; MIX, throughput [53].
- **#64609** — Pro 200, Sol; limit hit while the meter showed full remaining; meter bug [54].
- **HN ariwilson, asadm** — Sol/Astra cost-per-task figures such as "$1.11 per fix"; T?, no plan meter [23].
- **Kevin13 thread 205982 and 12HCL after 26 Nov** — Pro, Neon; "$19.97" and "about $0.31" per 1%; custom-agent surcharge window [42, 48].
- **#1890 OP** — "consumer OAuth plan", Neon XHigh, "~$6.00 API-equivalent per weekly percentage point"; T? [10].
- **#2086 OP** — Neon plus Hydrogen, "3.92%" five-hour, "2.39%" weekly; T?, MIX [49].
- **kirillshsh #1665** — Neon plus Carbon, "consumed 44% of the weekly Gemini quota"; T?, MIX [55].
- **Jiarong_Van** — Pro, Carbon after Neon plus subagents, "48.92M total tokens consuming 40.74 percentage points of my weekly quota", "$17.02–$17.75" poster-priced; MIX, PL [65].
- **qirenzhr** — Carbon, "input_tokens": 438297, "~$1.75+"; MIX, no meter [56].
- **Adam Holter** — Pro "21x", Ultra 5x "24x", Ultra 20x "48x", "Neon preliminary"; DER (ratio chart) [57].
- **Wokey Codex** — Plus "≈ $47 of API use a week", Pro $200 "≈ $1,095"; AGG, DER, MIX [24].
- **Wokey Antigravity** — Pro "≈ $92" per week, Ultra "≈ $1,300"; AGG, regression, MIX [25].
- **t3code #27096 and tokscale** — Muse Wonder Full "20%" five-hour and "45%" weekly; Ember "617.2M" tokens; not Ember / AGG with no tier or meter [58, 26].

No Muse Ember report met the rule; in-window Muse Code meter reports concern only Muse Wonder or Wonder Full.

### C. Boundary conditions on the eligible rows

**Sol × Plus spans the correction.** The PRE rows measured a meter OpenAI later said "incorrectly discounted" Sol, and the correction email gives no effective time beyond "Starting now" [5, 6]. Post-correction reports: 2, of which 1 covers a full window.

**Neon × AI Pro sits on a moving baseline.** 12HCL's window begins on the day of the Argon-bucket merge and spans the 11-24 and 11-25 efficiency claims [39, 8, 9]. Kevin13's default-agent test follows those claims and was repeated after the revert. He quotes the CLI's `/usage` text: "Quota is consumed proportionally to the cost of the tokens" [40]. Google states its gains as work done per quota [7, 8, 9]. Inference, not stated by Google: if the CLI text is accurate, the efficiency claims reduce tokens per task rather than raise dollars bought per meter-percent.

**Neon × Ultra tiers rest on uncertain sizing.** ferghost1 posted in #2086, which reports the weekly pool as only "~1.64x" the five-hour pool [49]. Between 2026-11-19 and 11-24 LAN-TIAN documented an Ultra 20x account whose meter behaved as if on a 5x Pro-sized bucket while the client logged a `SetUserTier` call with an empty `userTier` value [59], so a tier label alone is weak evidence of the entitlement applied. Row 8 is excluded from the Ultra 5x count for the reasons flagged in §4A [50].

## 5. Per-Cell Verdicts

A weak report carries a flag limiting its value as a measurement (lower bound, one- or two-point meter steps, missing token components, bug-state window, or correlated observer).

| Cell | Verdict line |
|---|---|
| GPT-6.2 Sol × Plus | **4 independent eligible reports; values:** PRE, haowang $11.93, $10.91, $11.51, $11.18 per exhausted five-hour window (average $11.38) [13]; PRE/boundary, masik "более трёх миллионов" tokens for 11% of five-hour [45]; POST, aungaung99 68,468 tokens for five-hour 100% to 98% [46]; POST, Tenriffa "180.73 million processed tokens" across windows at 100.5%, 98.2% and a third exhausted [47]. Flags as in §4A. Strict current-regime count: 2 (1 weak). |
| GPT-6.2 Sol × Pro 100 | 0 independent eligible reports; values not found. Closest: #63097, percent only [52]. |
| GPT-6.2 Sol × Pro 200 | 0 independent eligible reports; values not found. Closest: #64609, meter bug [54]. |
| GPT-6.2 Sol × Pro 500 | 0 independent eligible reports; values not found. Closest: #65228, mixed [53]. |
| GPT-6.2 Astra × Plus | 0 independent eligible reports; values not found. Closest: Tenriffa posts 15–16, percent only; #64133, mixed [47, 51]. |
| GPT-6.2 Astra × Pro 100 | 0 independent eligible reports; values not found. |
| GPT-6.2 Astra × Pro 200 | 0 independent eligible reports; values not found. |
| GPT-6.2 Astra × Pro 500 | 0 independent eligible reports; values not found. Closest: #65228, mixed [53]. |
| Gemini 4 Neon × AI Pro (Antigravity) | **2 independent eligible reports; values:** "about $1.10" per 1% weekly, 23–25 Nov (12HCL) [48]; "$1.20" per 1% weekly with the default agent, 11-27 and again 11-30 (Kevin13) [40]. Flags: PL; student-discount Pro, equivalence to standard Pro not confirmed by Google; correlated (same thread). Strict same-thread reading: 1. Surcharge-window values excluded [48, 42]. |
| Gemini 4 Neon × Ultra 5x (Antigravity) | 0 independent eligible reports; values not found (1 conditional, excluded: "~15%" weekly for "~17.5M uncached input" [50]). |
| Gemini 4 Neon × Ultra 20x (Antigravity) | 1 independent eligible report; values: "4.37%" weekly and "6.13%" five-hour for "2,008,841" uncached, "20,315,182" cache-read and "285,546" output tokens [49]. Strict reading (sizing-bug thread, §4C): 0. |
| Neon × AI Pro (Gemini app) | 0 independent eligible reports; values not found. |
| Neon × Ultra 5x (Gemini app) | 0 independent eligible reports; values not found. |
| Neon × Ultra 20x (Gemini app) | 0 independent eligible reports; values not found. |
| Carbon × AI Pro (Antigravity) | 0 independent eligible reports; values not found. Closest: Jiarong_Van, mixed [65]. |
| Carbon × Ultra 5x (Antigravity) | 0 independent eligible reports; values not found. |
| Carbon × Ultra 20x (Antigravity) | 0 independent eligible reports; values not found. |
| Carbon × AI Pro (Gemini app) | 0 independent eligible reports; values not found (Carbon on Pro in the app itself not found [20]). |
| Carbon × Ultra 5x (Gemini app) | 0 independent eligible reports; values not found. |
| Carbon × Ultra 20x (Gemini app) | 0 independent eligible reports; values not found. |
| Ember × Everyday | 0 independent eligible reports; values not found [58, 26]. |
| Ember × High | 0 independent eligible reports; values not found. |
| Ember × Power | 0 independent eligible reports; values not found. |
| Ember × Maximum | 0 independent eligible reports; values not found. |

Gemini app: no in-window post ties the "Settings → Usage Limits" view [18] to tokens or dollars. Carbon in Antigravity draws on the pooled Gemini meter; Carbon reports are mixed [55, 56, 65] or give a percentage without tokens or dollars (Erdemozkan, AI Pro, "60% of my weekly limit was consumed" [66]).

## 6. Labelled Arithmetic

Everything here is the researcher's arithmetic, not a source figure; only item 1 (the † dates) feeds §§1–5.

1. **X post-ID dates.** UTC ms = (id >> 22) + 1288834974657, applied to the ID in each source URL. Worked example: [5] → 2026-11-26T02:50:10Z, matching the page's displayed 02:50, 26 Nov. Others: [30] 2026-11-08T05:09:39Z; [7] 2026-11-21T09:18:53Z; [38] 2026-11-23T20:16:58Z; [39] 2026-11-23T20:59:32Z; [8] 2026-11-24T21:13:53Z; [9] 2026-11-25T17:24:07Z; [34] 2026-11-26T07:19:24Z; [35] 2026-12-01T06:19:52Z; [28] 2026-05-22T03:01:33Z; [57] 2026-11-23T18:20:16Z; [62] 2026-11-06T23:57:39Z; [63] 2026-11-13T23:13:18Z; [64] 2026-11-17T23:38:48Z.
2. **Kevin13 reproduction** [40, 42, 37]. Per 1% weekly: $0.562 ÷ 0.469 = $1.198, consistent with the stated $1.20. Custom-agent check: 2.0 × $3 + 41.3 × $0.15 + 0.52 × $15 = $19.995, against the stated "$19.97".

## Sources

[1] Pricing, Codex — https://developers.openai.com/codex/pricing — 2026-12-02 (captured; undated)

[2] Plans, Google Antigravity Docs — https://antigravity.google/docs/plans/ — 2026-12-02 (captured; undated)

[3] Changes to Antigravity plans, Antigravity Blog — https://antigravity.google/blog/changes-to-antigravity-plans — 2026-05-19

[4] Subscriptions, Muse Code docs — https://dev.meta.ai/docs/muse-code/subscriptions — 2026-12-02 (captured; undated)

[5] Tibo on X, GPT-6.2 billing correction — https://x.com/thsottiaux/status/2125784147889393806 — 2026-11-26

[6] OpenAI Developer Community 1409401 post 1062 (quotes correction email) — https://community.openai.com/t/1409401/1062 — 2026-11-26

[7] Varun Mohan on X, caching +22% — https://x.com/_mohansolo/status/2124070033534161407 — 2026-11-21

[8] Varun Mohan on X, 12% less quota per task — https://x.com/_mohansolo/status/2125337132021780867 — 2026-11-24

[9] Varun Mohan on X, 28% more tasks — https://x.com/_mohansolo/status/2125641696377712968 — 2026-11-25

[10] antigravity-cli #1890, custom-agent 4x quota — https://github.com/google-antigravity/antigravity-cli/issues/1890 — 2026-11-26

[11] Start building with Muse Ember, Meta blog — https://dev.meta.ai/resources/blog/build-with-muse-ember — 2026-11-09

[12] Choose a model, Antigravity Docs — https://antigravity.google/docs/models/ — 2026-12-02 (captured; undated)

[13] haowang, LINUX DO topic 3204066 — https://linux.do/t/topic/3204066 — 2026-11-19

[14] Changelog, Antigravity Docs — https://antigravity.google/changelog — 2026-11-10 to 2026-12-02

[15] About ChatGPT Pro tiers, OpenAI Help — https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers — 2026-12-02 (captured; undated)

[16] ChatGPT & Codex changelog — https://developers.openai.com/codex/changelog — 2026-11-17

[17] Introducing GPT-6.2 Astra and Sol — https://openai.com/index/introducing-gpt-6-2-astra-sol/ — 2026-11-17

[18] Gemini Apps limits & feature availability — https://support.google.com/gemini/answer/16275805?hl=en — 2026-12-02 (captured; undated)

[19] Gemini Apps release updates — https://gemini.google/release-notes/?hl=en — 2026-11-19 (newest entry)

[20] Google AI plans, Google One — https://one.google.com/about/google-ai-plans/ — 2026-12-02 (captured; undated)

[21] Muse Ember, Meta Model API docs — https://dev.meta.ai/docs/muse-ember — 2026-12-02 (captured; undated)

[22] Muse Code changelog — https://dev.meta.ai/docs/muse-code/changelog — 2026-12-02 (captured; undated)

[23] Hacker News comments via Algolia (ariwilson, asadm) — https://hn.algolia.com/api/v1/search_by_date?query=GPT-6.2%20Codex%20limit&tags=comment — 2026-11-18 / 2026-11-20

[24] Wokey, Codex Usage Limits — https://wokey.ai/codex-usage-limits — 2026-11-30

[25] Wokey, Antigravity Limits — https://wokey.ai/antigravity-limits — 2026-12-02 (captured; undated)

[26] Tokscale, Muse Ember 1.0 usage — https://tokscale.ai/models/muse-ember-1.0 — 2026-12-02

[27] ChatGPT release notes, OpenAI Help — https://help.openai.com/en/articles/6825453-chatgpt-release-notes — 2026-10-29 / 2026-11-17

[28] Sundar Pichai on X, weekly quotas 3x — https://x.com/sundarpichai/status/2057658091831996593 — 2026-05-22

[29] OneHuman, Muse limits and pricing — https://onehuman.io/tools/muse — 2026-11-30

[30] Tibo on X, Pro tiers 10X/20X/50X — https://x.com/thsottiaux/status/2119296267545419987 — 2026-11-08

[31] Using Credits for Flexible Usage in ChatGPT, OpenAI Help — https://help.openai.com/en/articles/12642688 — 2026-12-02 (captured; undated)

[32] ChatGPT Work and Codex, OpenAI Help — https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex — 2026-12-02 (captured; undated)

[33] Understanding ChatGPT and Codex usage limits, OpenAI Help — https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits — 2026-12-02 (captured; undated)

[34] Varun Mohan on X, Thanksgiving reset — https://x.com/_mohansolo/status/2125851902009311306 — 2026-11-26

[35] Varun Mohan on X, reset; Argon and 3.8 Flash leaving — https://x.com/_mohansolo/status/2127648858826223888 — 2026-12-01

[36] Gemini 4 Carbon is now available, blog.google — https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ — 2026-11-10

[37] Introducing Gemini 4 Neon, blog.google — https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ — 2026-11-18

[38] Varun Mohan on X, Carbon for paid Pro — https://x.com/_mohansolo/status/2124960419429458207 — 2026-11-23

[39] Varun Mohan on X, Argon bucket merged — https://x.com/_mohansolo/status/2124971131312734707 — 2026-11-23

[40] Kevin13, Google AI Developers Forum 206231 — https://discuss.ai.google.dev/t/206231 — 2026-11-27

[41] Wisevoter, Google Triples Antigravity Gemini Quotas (rejected) — https://wisevoter.com/world/us/2026/12/01/google-triples-antigravity-gemini-quotas-paid-plans — 2026-12-01

[42] Kevin13, Google AI Developers Forum 205982 — https://discuss.ai.google.dev/t/205982 — 2026-11-27

[43] LimitDigest, Muse Code usage draining fast? — https://limitdigest.com/guides/muse-code-usage-draining-fast/ — 2026-12-02

[44] Purchase Google AI credits, Google One Help — https://support.google.com/googleone/answer/17103110 — 2026-12-02 (captured; undated)

[45] masik19772097-ux, openai/codex #63912 — https://github.com/openai/codex/issues/63912 — 2026-11-25

[46] aungaung99, openai/codex #64580 — https://github.com/openai/codex/issues/64580 — 2026-11-29

[47] Tenriffa, OpenAI Developer Community 1422616 — https://community.openai.com/t/1422616 — 2026-11-29

[48] 12HCL, Google AI Developers Forum 206181 — https://discuss.ai.google.dev/t/206181 — 2026-11-27

[49] antigravity-cli #2086 (ferghost1) — https://github.com/google-antigravity/antigravity-cli/issues/2086 — 2026-12-01

[50] Zydr114, Google AI Developers Forum 202481 — https://discuss.ai.google.dev/t/202481 — 2026-11-19

[51] openai/codex #64133 — https://github.com/openai/codex/issues/64133 — 2026-11-26

[52] oraziocost-dev, openai/codex #63097 — https://github.com/openai/codex/issues/63097 — 2026-11-22

[53] jacksoncoin0202-ops, openai/codex #65228 — https://github.com/openai/codex/issues/65228 — 2026-12-02

[54] menyifang, openai/codex #64609 — https://github.com/openai/codex/issues/64609 — 2026-11-29

[55] kirillshsh, antigravity-cli #1665 — https://github.com/google-antigravity/antigravity-cli/issues/1665 — 2026-11-19

[56] qirenzhr, Google AI Developers Forum 208340 — https://discuss.ai.google.dev/t/208340 — 2026-12-02

[57] Adam Holter on X, subsidy-by-tier infographic — https://x.com/AdamHoltererer/status/2124931049327083971 — 2026-11-23

[58] pingdotgg/t3code #27096 — https://github.com/pingdotgg/t3code/issues/27096 — 2026-10-29

[59] LAN-TIAN, Google AI Developers Forum 202548 — https://discuss.ai.google.dev/t/202548 — 2026-11-19

[60] Tibo on X, combined Chat and Work pilot — https://x.com/thsottiaux/status/2125284868414394550 — 2026-11-24

[61] TechCrunch, OpenAI merges Chat and Work — https://techcrunch.com/2026/11/25/openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work/ — 2026-11-25

[62] Varun Mohan on X, Gemini and Argon reset — https://x.com/_mohansolo/status/2118855362518675720 — 2026-11-06

[63] Varun Mohan on X, Gemini reset — https://x.com/_mohansolo/status/2121380918355234957 — 2026-11-13

[64] Varun Mohan on X, all-models reset — https://x.com/_mohansolo/status/2122836883877347836 — 2026-11-17

[65] Jiarong_Van, Google AI Developers Forum 206490 — https://discuss.ai.google.dev/t/206490 — 2026-11-28

[66] Erdemozkan, Google AI Developers Forum 208159 — https://discuss.ai.google.dev/t/bug-abnormal-60-weekly-quota-drain-in-a-few-hours-on-gemini-carbon-google-ai-pro/208159 — 2026-12-02

---

## Appendix: Stage Folder Contents

This README is a copy of the shipped report (`research/notes/final_report_plan-allowance-model-evidence-e73309.md`, ship gate passed 2026-12-02) plus this appendix.

- `archive/` holds raw bytes of every fetched page and `archive/MANIFEST.tsv` (columns: url, fetch_time_utc, sha256, bytes, http_status, file, note_id, status).
- MANIFEST rows: 397 in total (363 unique URLs); 316 archived (raw bytes as received by a plain GET, no JavaScript, no cookies), 81 not archived (status column states why: challenge page, login wall, HTTP error, or session proxy policy for github.com / api.github.com). Where a page could not be saved byte-exact, the report marks it NB.
- Byte-exact means the exact bytes a plain GET received at the logged time; dynamic pages can differ between requests, and JavaScript-rendered pages (X, some docs) archive as shells whose text came from a headless render.
- No cookies, tokens or credentials were sent, printed or stored. No login, CAPTCHA or Cloudflare challenge was attempted.

Blocked sources queued for a human-operated browser and not reached in this run:

| Queue id(s) | Reason | Target |
|---|---|---|
| 19 | bot_block | https://linux.do/t/topic/3204066 |
| 9-13 | bot_block | Reddit search endpoints (r/codex, r/ChatGPTPro, r/google_antigravity, r/MetaAI, site-wide Muse Ember) |
| 14-15 | bot_block | Bluesky public searchPosts endpoints |
| 16 | bot_block | LINUX DO search endpoint |
| 17 | login_wall | Zhihu search |
| 3, 5, 8, 20, 23, 24 | bot_block | ppc.land, pub.towardsai.net, fourweekmba.com, thenewstack.io, alternativeto.net, aicoder.com articles |

Run working files (search plan, batch extraction logs, critic findings, patch and cite-check logs) are under `temp/` and the run root of this folder.
