As of 2026-12-02, none of the five models has a provider-published plan numerator that could replace API-cost fallback. OpenAI publishes per-five-hour message estimates for ChatGPT Plus only. Google publishes ratios between tiers but no absolute quota. Meta publishes a prompt range for its cheapest Muse Code plan and multipliers for the others. End-user measurements that tie a meter to tokens or API-priced dollars for one model on one tier exist for four cells: GPT-6.2 Sol on Plus (4 reports), Gemini 4 Neon on Google AI Pro in Antigravity (2), Neon on Ultra 20x (1) and Neon on Ultra 5x (1, conditional). Every other cell is "not found" in the venues that could be opened. In every populated cell the provider changed its metering during the period the users measured. Each value below is therefore tied to its date and metering regime and is not presented as a plan constant.

## 1. Method and Volume

**Approach.** Provider primary documents came first for Part A: help centres, pricing pages, changelogs, launch posts and staff posts on X. Dated first-person posts came next for Part B. Each page was fetched with a plain HTTP GET, with no cookies and no JavaScript, and the raw bytes were saved under `archive/` with a `MANIFEST.tsv` row. The manifest has 397 rows: 316 HTTP 200, 73 HTTP 403, 3 HTTP 404, 2 HTTP 422, 1 HTTP 503 and 2 connection errors. No login was automated and no Cloudflare or bot challenge was solved.

**Volume.** Read in full: the two main OpenAI Developer Community limit threads (1,063 and 420 posts) plus six smaller threads; 74 openai/codex issues created after 2026-11-16 screened via the search API (about 15 read in full); about 40 posters in the Google AI developer forum's Antigravity quota threads (Discourse JSON); Meta's docs, blog and changelog, with HN (Algolia), V2EX, tokscale and LimitDigest checked for Muse Ember. Twelve X status IDs were decoded to UTC and cross-checked against 9to5Google and agyresets.

**Eligibility rule applied throughout.** A report counts when it ties a plan meter (five-hour, weekly or "limit reached") to tokens or API-priced dollars for one named model on one named tier, dated 2026-10-02 to 2026-12-02.
- **Poster-priced dollars.** Dollars an observer computed as logged tokens × public list price are kept as eligible and flagged "poster-priced at list". The brief's "derived" flag is reserved for ratio, credit-table and aggregator figures.
- **Tokens-only reports** are listed with their tokens only. Any pricing of them appears only in §6.
- **Metering regime.** Each row carries the regime it was measured under: before or after OpenAI's 11-25/26 correction, and before, during or after Google's 11-26 to 11-30 custom-agent weighting.

**Archive caveats.**
- **GitHub:** the session's egress proxy refused plain GETs to github.com and api.github.com issue pages (HTTP 403, a policy denial). GitHub evidence is therefore crawler text, not byte-exact. Search-API JSON was archived.
- **LINUX DO:** the topic page returned a Cloudflare challenge and is not byte-archived. Its five screenshots on cdn3.ldstatic.com were archived byte-exact.
- **X and the Antigravity changelog:** these archive as JavaScript shells, so their quoted text comes from a rendered crawl.
- **Embedded instructions:** the LINUX DO page contained a block of instructions addressed to AI assistants. It was treated as page data and ignored.

## 2. Reached and Not Reached

| Venue | Reached? | How | Blocked / escalation status | Cells most exposed to the gap |
|---|---|---|---|---|
| OpenAI help centre, Codex pricing, release notes | Yes | Plain GET, archived byte-exact (headless crawl hit a JS challenge, not solved) | — | — |
| OpenAI Developer Community | Yes | Discourse JSON; key threads archived; some `posts.json` chunk pulls not byte-saved | — | — |
| GitHub openai/codex | Partial | Search API (archived); issue pages via crawler | Per-issue pages and comments blocked by proxy policy; not escalated (policy denial, not a bot wall) | Sol/Astra × Pro tiers (issue comments unread) |
| GitHub google-antigravity/antigravity-cli | Partial | Search API (archived); #1890, #2086 via crawler | Same proxy denial; the 46 collapsed #1890 comments are unread | Neon × Ultra 5x (#1890's "$6.00 per weekly pp" tier unknown) |
| GitHub google-gemini org | No separate sweep recorded | — | — | Google cells |
| Google AI developer forum | Yes | Discourse JSON, archived byte-exact | — | — |
| Antigravity docs, blog, changelog; Gemini Apps Help; Gemini release notes | Yes | Plain GET; changelog is a JS shell (rendered text only) | — | — |
| Google One plans page | Yes | Plain GET | — | — |
| Meta docs, blog, product page | Yes | Plain GET, archived | Wayback snapshot of 2026-11-05 returned HTTP 403; not bypassed | Ember Part A baseline |
| X | Partial | Individual status pages without login (JS shell; text via crawler) | X search not available without login | All cells |
| Reddit (r/codex, r/ChatGPTPro, r/OpenAI, r/google_antigravity, r/Bard, r/GeminiAI, r/singularity, r/LocalLLaMA, r/MetaAI) | **No** | `search.json` endpoints | HTTP 403; escalated (items 9–13), still queued; no browser session was available | All cells, especially Pro-tier OpenAI and Ember |
| Bluesky | **No** | Public search API | HTTP 403; escalated (items 14–15), queued | All |
| Hacker News | Yes | Algolia API | — (0 eligible) | — |
| V2EX | Yes | sov2ex + V2EX API | — (0 eligible) | — |
| LINUX DO | Partial | Topic text via crawler; screenshots archived | Topic page and search are behind a Cloudflare challenge; escalated (topic item 19, search item 16), queued | Sol cells (Chinese tracker users) |
| Zhihu | **No** | Search | HTTP 403 login wall; escalated (item 17), queued | All |
| YouTube | Partial | Results page titles only | Descriptions not mined | All |
| Usage trackers | Partial | Wokey (both pages), Atlas ADE (Claude-only, discarded), tokscale, LimitDigest, OneHuman | aiplans.dev: no sweep recorded | — |

Absence in the unreached rows is not evidence of absence. Every "not found" in §5 means not found in the reached venues.

## 3. Part A: Plan Terms and Changes Since 2026-11-05

### A. OpenAI (GPT-6.2 Sol, GPT-6.2 Astra; Plus $20, Pro 100, Pro 200, Pro 500)

| Date | Plan(s) | Model(s) | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 2026-11-08 | Pro 100/200/500 vs Plus | all | [1] | "all Pro plans have no 5-hour limits, and give the following usage compared to Plus. ✅ Pro 100 = 10X ✅ Pro 200 = 20X ✅ Pro 500 = 50X" | Cannot be classified: a restatement giving ratios, not a numerator. The baseline is the 2026-10-29 doubling ("Pro 100 and Pro 500 plans now include twice their previous Work and Codex allowance"), which falls before the window [2, 3] |
| 2026-11-17 | Plus, Pro 100/200/500 | Sol, Astra added | [4] | "Compared with GPT‑6.1 Sol, GPT‑6.2 Sol is smarter, more efficient, and lets you complete more tasks on the same paid plan." | Raises (models added; Sol per-task claim, no factor) |
| 2026-11-17 | Pro 200 | Sol (Ultrafast) | [3, 5] | "On Pro 200, Ultrafast is available only for GPT-6.2 Sol in Codex, using your existing plan limits." | Raises (mode access); draws "at 6× the Standard rate" [6] |
| 2026-11-17 | Pro 500 | Sol, Astra (Ultrafast) | [6] | "Ultrafast uses your included Work and Codex allowance at 6× the Standard rate for the selected model." | Metering rule: 6x included; credits "promotional 3× Standard rate through February 28, 2027" |
| standing (page undated) | all | Sol, Astra | [7] | Fast: "2x" included and credits, for GPT-6.2 Astra and Sol | Metering rule (GPT-6/6.1 are 2.5x; not a conflict) |
| 2026-11-24 | small Pro group | all | [8, 9] | "We're beginning to roll out the combined Chat and Work experience to a small group of Pro users" | Cannot be classified (shared meter, no size) |
| 2026-11-25 (US) / 2026-11-26 (UTC) | Go, Plus, Pro, Business | Astra, Sol | [10, 11] | "Starting now, you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than you did last week." | **Cuts**: Astra "40% faster", Sol "25% faster". The base is a launch week OpenAI says was "incorrectly discounted". One banked reset granted [10, 12] |
| "Starting in December" | Plus, Pro, Business | all | [13, 14] | "usage allowance will be shared across ChatGPT and Codex"; "Instant chat will not draw from your usage" | Cannot be classified; no pool size published |

**OpenAI numerators.**
- **Plus five-hour estimates.** "local messages per five-hour period": GPT-6.2 Astra "6-50", GPT-6.2 Sol "17-180". These were still unchanged on the page on 2026-12-02, after the correction [7].
- **Pro.** "Pro plans currently have no five-hour limit" [7]. No Pro weekly numerator was found.
- **Credits per 1M tokens (input / cached / output).** Astra "200 / 10 / 1,000"; Sol "50 / 2.5 / 250" [7].
- **USD usage billing per 1M tokens.** Astra "$8 / $0.40 / $40"; Sol "$2, $0.10, and $10" [7].
- **Cache accounting.** "Codex credit billing has no separate cache-write charge" [7].
- **Prices.** Plus is $20 and Pro is "$100, $200, or $500 USD per month" [7, 3]. No in-window price change was found.

### B. Google (Gemini 4 Neon, Gemini 4 Carbon; AI Pro, Ultra 5x $99.99, Ultra 20x $199.99; Antigravity and Gemini app)

| Date (UTC) | Plan(s) | Model(s) / surface | Source | Verbatim (one line) | Classification (factor) |
|---|---|---|---|---|---|
| 2026-11-06, 11-13, 11-17, 11-26 | all Antigravity | Gemini quota | [15, 16, 17, 18] | e.g. "Resetting Gemini quota for all Antigravity users for Thanksgiving!" | Unchanged (one-off resets; these move Part B window boundaries) |
| 2026-11-10 | Ultra (5x, 20x) | Carbon; Antigravity, Gemini app | [19] | "It is also rolling out to all Google AI Ultra subscribers in Google Antigravity, the Gemini app, and AI Mode in Search." | Raises (model added; no factor) |
| 2026-11-18 | Paid Pro, Ultra | Neon; Antigravity, Gemini app | [20] | "for paid Google AI Pro and Ultra subscribers in Google Antigravity, and for Pro and Ultra subscribers in the Gemini app" | Raises (model added; no factor) |
| 2026-11-21 | all Antigravity | Neon | [21] | "The caching improvements have increased the amount you can get done in quota by 22%." | Raises, +22% (per-task claim) |
| 2026-11-23 | Paid Pro | Carbon; Antigravity | [22] | "Paid Pro users will now have access to Carbon" | Raises (model added; plus a reset, unchanged) |
| 2026-11-23 | Paid Pro | Argon/Carbon/Neon bucket | [23] | "The capacity from that is moving to the general Gemini bucket, so you can also just use more Argon, Carbon, and (most importantly) Neon!" | Raises, direction only, no factor; Ultra not stated |
| 2026-11-24 | all Antigravity | Neon | [24] | "On Neon, it now consumes 12% less quota per task" | Raises, 12% (per-task claim) |
| 2026-11-25 | all Antigravity | Neon | [25] | "you can complete 28% more tasks within quota… close to 75%" in five days | Raises, +28% (per-task claim) |
| 2026-11-26 → 11-30 | consumer plans via agy CLI | Neon via custom agents | [26] | Staff, 11-27: "This is intentional, not a regression… draw quota at a higher rate than the default agent." 11-30: "We have reverted this change" | **Cut** for custom agents only. The 4.00x factor is user-measured; Google confirmed only the direction. Reverted, so net unchanged |
| 2026-11-30 / 12-01 | all | Argon, 3.8 Flash removed | [27, 28] | "consolidate capacity around the models you love like Neon" | Cannot be classified for Neon/Carbon |
| 2026-12-02 | all | agy CLI 1.5.22 | [29] | adds `agy usage`; fixes under-counted child-agent usage totals | Display only |
| 2026-12-01 (rejected) | paid Antigravity | — | [30] | "Weekly Gemini quotas… increased to three times" | **Rejected**: the 3x posts are dated 2026-05-22; the 12-01 primary announces only a reset [27]; no changelog entry [29] |

**Google numerators.** No absolute figure was found for any tier.
- **Antigravity Pro.** "A high, generous quota, refreshed every five hours until the weekly limit is reached" [31].
- **Antigravity Ultra.** "The highest, most generous quota" [31].
- **Tier ratios.** Ultra $100 gets "5X worth of tokens" and Ultra $200 "20X worth of tokens" compared with Pro. The shared pool is "drawn down according to API pricing" [32].
- **Gemini app.** AI Pro is "4x higher than standard limits" and Ultra "5x or 20x higher than AI Pro" [33].
- **Prices.** $19.99 / $99.99 / $199.99, with no in-window change [34]. The Ultra price cut and the $100 tier date to 2026-05-19 [32].
- **Gemini app release notes.** The newest entry is 2026.11.19, and there is no limits entry [35].

### C. Meta (Muse Ember; Muse Code Everyday $5, High $15, Power $50, Maximum $200)

| Date | Plan(s) | Source | Verbatim | Classification |
|---|---|---|---|---|
| 2026-11-09 | all four | [36, 37] | "Muse Ember is now available in all Muse Code subscription plans" | Raises (model added; no factor). The pre-launch snapshot could not be fetched (403), so the earlier plan list is not proven |
| standing (undated) | all | [38] | "On a Muse Code subscription, a request with more than 200K input tokens uses your plan's usage faster." | Metering rule; no factor |
| standing (undated) | all | [39] | "In Contributor mode, you get more usage from your plan in exchange for letting Meta use your content" | Metering rule; no factor |

**Meta numerators.**
- **Everyday.** "Send 10-50 prompts every 5 hours" [39].
- **Higher plans.** High, Power and Maximum get "5x", "20x" and "80x more usage than the Everyday Usage plan" [39].
- **Weekly allowance.** "Your plan has a five-hour allowance and a weekly allowance", shared across coding, image and 3D work, with no weekly size published [39].
- **Prices.** $5 / $15 / $50 / $200 [37]. No dated Meta change since 2026-11-05 other than adding Ember was found. LimitDigest records "No new Meta post on Muse Code usage since Oct 16 (checked 2026-12-02)" [40].
- **Conflicts.** The developer.meta.com plan card still omits Ember [41]. OneHuman's "Muse Ember added since Nov 3" conflicts with the 11-09 launch [42].

## 4. Part B: End-User Reports Dated 2026-10-02 to 2026-12-02

### A. Eligible reports (one model, one tier, meter tied to tokens or dollars)

| # | Handle | URL | Tier | Model | Date | Window (start/end) | Quoted figures | Effort / speed | Entrypoint | Regime | Flags |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | haowang | [43] | Plus (W1–W2; tracker labels W3–W4 "Business") | GPT-6.2 Sol | 2026-11-19 | Four full five-hour windows; times not stated | Post: "11.93 10.91 11.51 11.18, 平均 11.38"; "6.2-sol 一个 Plus 5h 额度可以用七八十兆 tokens". Screenshot Sol-only: W1 $11.78 / 76.61M input; W2 $10.75 / 71.61M | n/s | Codex (tracker reads local logs) | Before correction | Poster-/tracker-priced at list; W3–W4 tier-conflicted; codex-auto-review rows in totals; long-context pricing excluded; page not byte-archived |
| 2 | masik19772097-ux | [44] | Plus | GPT-6.2 Sol | 2026-11-25 | five-hour; n/s | "85 обращений к модели, более трёх миллионов обработанных токенов с учётом кэша и 11% пятичасового лимита" | n/s | OpenCode 2.3.2 via ChatGPT OAuth (third party) | Before / boundary | Lower bound; cache split absent; third-party client |
| 3 | aungaung99 | [45] | Plus | GPT-6.2 Sol | 2026-11-29 | five-hour; 17-second task | "5-hour limit: 100%… After: 5-hour limit: 98%"; "Total tokens: 68,468" (68,155 input incl. 47,872 cached; 313 output) | Medium; Fast off | Codex Desktop, Windows | After | Whole-percent meter; log says "1% used" |
| 4 | Tenriffa | [46] | Plus | GPT-6.2 Sol (all 761 records) | 2026-11-29 | 11-28 07:32–12:32 UTC "100.5%"; 12:38–17:38 UTC "98.2%"; third window exhausted. Tokens span 11-28 08:12 to 11-29 10:20 UTC | "180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens" | Medium; Standard | Codex Desktop, macOS | After | Multi-window aggregate; not split per window |
| 5 | 12HCL | [47] | AI Pro (paid, student discount) | Gemini 4 Neon (High) | 2026-11-27 | weekly; data 23–25 Nov | "per 1% of the weekly limit about $1.10"; "25 Nov: $18.39 of Neon used 16% of the weekly limit" | High | agy CLI 1.5.18 (`agy acp --agent`, before 1.5.17) | Before 4x; spans the 11-24/25 Neon raises | Poster-priced at list; no cache split; student; same thread as #6 |
| 6 | Kevin13 | [48] | AI Pro (paid student plan [49]) | Gemini 4 Neon (High) | 2026-11-27; re-test 2026-11-30 | weekly + five-hour, one turn | Default agent "$0.562", weekly "0.469%", "Cost per 1% of weekly limit… $1.20"; after revert: "$1.20 per 1%" | High | agy CLI 1.5.18 / 1.5.20, interactive | Default agent (unaffected by 4x); after revert | Poster-priced at list; student; short test |
| 7 | Zydr114 | [50] | Ultra (5x) | Gemini 4 Neon (Extra) | 2026-11-19 | weekly; ~50-min session | "~15% of my weekly Ultra 5x quota"; "~17.5M uncached input" | Extra | Antigravity Desktop | Day after 11-18 reset | **Conditional**: cache-eviction anomaly; no cache-read or output tokens |
| 8 | ferghost1 | [51] | Ultra 20x | Gemini 4 Neon (high + xhigh) | 2026-12-01 | reset to T+1h55m | weekly "4.37% used"; five-hour "6.13% used"; 2,008,841 uncached, 20,315,182 cache read, 285,546 output | high, xhigh | agy 1.5.20 CLI | Window after the Dec-1 reset; open sizing bug | Tokens only; single model per local CLI ledger; not byte-exact |

### B. Flagged and not eligible

| Handle / source | Tier / model | Date | Figure | Reason |
|---|---|---|---|---|
| mascarenhas, #1890 [26] | Tier not stated ("consumer OAuth plan"); Neon XHigh | 2026-11-26 | "~$6.00 API-equivalent per weekly percentage point" | Tier not stated |
| Jiarong_Van [52] | AI Pro; Neon then Carbon | 2026-11-28 | "48.92M total tokens consuming 40.74 percentage points" | Several models mixed |
| #64133 [53] | Plus; Sol Low + Astra High | 2026-11-26 | 29,483,312 tokens | Several models mixed |
| PerfectScholar #63954 [54] | Plus; Astra | 2026-11-25 | five-hour 100%→0% moved weekly 16 pp / 15 pp | Meter only, no tokens |
| Tenriffa posts 15–16 [46] | Plus; Astra High/Ultra | 2026-12-01/02 | e.g. Astra High "10 pp" five-hour | Percentage points only |
| oraziocost-dev #63097 [55] | Pro 100; Sol xhigh | 2026-11-22 | weekly ~40%→0% | Percent only, approximate |
| szhlopp [56] | Pro 200; Sol | 2026-12-01 | "5% of it disappear on a 6.2-sol task" | Percent only |
| Dialogue [57] | Pro 100 pilot; Astra | 2026-11-26 | "about 10 points" weekly | Percent only; shared Chat+Work meter |
| jacksoncoin0202-ops #65228 [58] | Pro 500; Astra + Sol | 2026-12-02 | peak weekly 56→100% | Mixed; throughput, not tokens |
| qirenzhr [59] | Ultra $200; Carbon + Neon | 2026-12-02 | 438,297 input tokens | Mixed; no meter |
| Wokey Codex [60] | Plus; Pro $200; mixed | 2026-11-23 to 11-30 | Plus "≈ $47 of API use a week"; Pro $200 "≈ $1,095" | Aggregator; mixed models |
| Wokey Antigravity [61] | Pro; Ultra 20x; mixed | undated | AI Pro "≈ $92"/week; Ultra "≈ $1,300" | Aggregator; regression |
| Adam Holter [62] | Pro, Ultra 5x, 20x; Neon | 2026-11-23 | Infographic: Neon Pro 21x, Ultra 5x 24x, Ultra 20x 48x | Ratio-derived; no meter or tokens |

## 5. Per-Cell Verdicts

### A. Master verdict table

| Model | Plan | Surface | Verdict line |
|---|---|---|---|
| GPT-6.2 Sol | Plus | Codex/Work | **4 independent eligible reports; values** (before correction) haowang W1 $11.78 / 76.61M input and W2 $10.75 / 71.61M input per full five-hour window, Sol-only, tracker-priced at list; masik ">3M tokens incl. cache = 11% of five-hour" (lower bound, OpenCode); (after correction) aungaung99 68,468 tokens = 2 pp of five-hour; Tenriffa 180.73M processed tokens across three exhausted five-hour windows (100.5%, 98.2%, third) [43, 44, 45, 46] |
| GPT-6.2 Sol | Pro 100 | Codex/Work | 0 independent eligible reports; values not found (percent-only near-miss #63097) [55] |
| GPT-6.2 Sol | Pro 200 | Codex/Work | 0 independent eligible reports; values not found (percent-only near-miss) [56] |
| GPT-6.2 Sol | Pro 500 | Codex/Work | 0 independent eligible reports; values not found (#65228 mixed) [58] |
| GPT-6.2 Astra | Plus | Codex/Work | 0 independent eligible reports; values not found (#63954, Tenriffa posts 15–16 percent-only) [54, 46] |
| GPT-6.2 Astra | Pro 100 | Codex/Work | 0 independent eligible reports; values not found [57] |
| GPT-6.2 Astra | Pro 200 | Codex/Work | 0 independent eligible reports; values not found |
| GPT-6.2 Astra | Pro 500 | Codex/Work | 0 independent eligible reports; values not found (#65228 mixed) [58] |
| Gemini 4 Neon | AI Pro | Antigravity | **2 independent eligible reports; values** "about $1.10" per 1% weekly (12HCL, 23–25 Nov) and "$1.20" per 1% weekly (Kevin13, default agent, 11-27 and again 11-30); both poster-priced at list, both student-discount Pro, same forum thread [47, 48] |
| Gemini 4 Neon | Ultra 5x | Antigravity | 0 independent eligible reports clean; 1 conditional: "~15%" weekly for "~17.5M uncached input" (cache-eviction anomaly) [50] |
| Gemini 4 Neon | Ultra 20x | Antigravity | **1 independent eligible report; values** 4.37% weekly / 6.13% five-hour for 2,008,841 uncached + 20,315,182 cache-read + 285,546 output tokens (tokens only) [51] |
| Gemini 4 Neon | Pro / Ultra 5x / Ultra 20x | Gemini app | 0 independent eligible reports; values not found |
| Gemini 4 Carbon | AI Pro (since 11-23) | Antigravity | 0 independent eligible reports; values not found (Jiarong_Van mixed) [52] |
| Gemini 4 Carbon | Ultra 5x / Ultra 20x | Antigravity | 0 independent eligible reports; values not found (qirenzhr mixed, no meter) [59] |
| Gemini 4 Carbon | Ultra 5x / 20x (Pro: not offered) | Gemini app | 0 independent eligible reports; values not found |
| Muse Ember | Everyday / High / Power / Maximum | Muse Code | 0 independent eligible reports on each tier; values not found |

### B. GPT-6.2 Sol × Plus: the only cell with a time series

- **What OpenAI publishes.**
  - Sol "17-180" local messages per five hours on Plus [7].
  - Sol credit and USD rates [7].
  - Fast mode at "2x" [7].
- **What changed relative to the measurements.**
  - **11-17:** launch, with a qualitative raise [4].
  - **11-25/26:** the correction ("25% faster on GPT-6.2 Sol") [10, 11]. haowang (11-19) measured before it. masik (11-25 13:06Z) sits on the boundary, because OpenAI gave no effective timestamp beyond "Starting now". Tenriffa and aungaung99 measured after it.
  - **11-26:** the banked reset restarts windows, so window start times differ by user [12].
  - **December:** the announced shared ChatGPT+Codex meter [13]. This is not yet sized, and it would put Chat traffic inside the same meter.
- **Boundary conditions.**
  - Two of haowang's four screenshot windows carry a "Business" chip.
  - masik's figure comes through a third-party client that draws the plan meter through ChatGPT OAuth.
  - aungaung99's 2-point reading is at the meter's resolution floor.
  - Tenriffa's tokens are not split per window.
- **Could the evidence support a route?** The cell contains direct token-to-meter observations under both regimes, so it is the only cell where a route could be built from user measurement rather than from provider ratios. Every value, however, is either tracker-priced or tokens-only, and the before and after reports measure different windows.
- **Reached / not reached.** Reddit r/codex and LINUX DO search are queued, and these are where tracker users post.

### C. GPT-6.2 Sol × Pro 100/200/500 and GPT-6.2 Astra × all tiers: audited absence

- **What OpenAI publishes.**
  - No Pro numerator; "Pro plans currently have no five-hour limit" [7].
  - Ratios against Plus: "Pro 100 = 10X… Pro 200 = 20X… Pro 500 = 50X" [1].
  - For Astra on Plus, "6-50" messages per five hours [7].
- **What changed.**
  - The correction hits Astra harder ("40% faster") than Sol [10].
  - A Pro pilot group has been on the shared Chat+Work meter since 11-24 [8, 9]. Any Pro report after 11-24 may therefore include Chat traffic.
  - Pro 200 Sol Ultrafast and Pro 500 Ultrafast draw at 6x [6]. A Pro report that does not state its speed mode cannot be attributed to one rate.
- **What users measured.** Across 1,483 posts in the two OpenAI threads and 74 GitHub issues, Pro and Astra users reported percentages, credits or throughput, and never tokens against a meter. The closest are listed in §4B [55, 56, 57, 58, 54].
- **Leads (not findings).**
  - Tenriffa says "All four original logs have been preserved" for the Astra tests [46].
  - The author of #65228 holds local logs [58].
- **Verdict.** 0 in reached venues for 7 of the 8 OpenAI cells. Reddit (r/ChatGPTPro, r/codex) is the largest unreached venue for these cells.

### D. Gemini 4 Neon × Google AI Pro (Antigravity): two reports, one documented boundary

- **What Google publishes.**
  - No numerator. The Pro quota is "high, generous" [31], drawn "according to API pricing" [32].
  - Neon's API list price is "$3 per million input tokens ($0.15 per million cached input tokens…) and $15 per million output tokens" [20]. This is the basis both observers used.
- **What changed, set against each measurement.**

| Event | Date | 12HCL ($1.10, data 23–25 Nov) | Kevin13 ($1.20, 11-27 and 11-30) |
|---|---|---|---|
| +22% per quota | 11-21 [21] | before | before |
| Carbon added to Pro; Argon bucket merged | 11-23 [22, 23] | inside window | before |
| −12% quota per task | 11-24 [24] | inside window | before |
| +28% tasks | 11-25 [25] | inside window | before |
| Custom-agent weighting | 11-26 → 11-30 [26] | after (excluded "$0.31" figures) | default agent unaffected; re-tested after revert |
| Resets | 11-21, 11-23, 11-26, 12-01 [21, 22, 18, 27] | shift window starts | shift window starts |

- **Do the efficiency claims change the per-percent values?** Kevin13 quotes the CLI's `/usage` text: "Quota is consumed proportionally to the cost of the tokens" [48]. If that holds, Google's per-task gains reduce the tokens each task uses, not the dollars each meter-percent buys. This is an inference from a user-quoted string; Google has not stated it.
- **Student-discount tier.**
  - Both observers are on student-discount paid Pro.
  - Google's plans page separates "Paid Google AI Pro" from "Google AI Pro trial subscribers (standard free and promotional trials)", which get "A lower quota entitlement" [31]. It says nothing about students.
  - A Google forum staff member replied that paid student plans do not have lower limits [49].
- **Independence.** The two observers use separate accounts and separate logs, but they are linked through one thread. Kevin13 diagnosed 12HCL's 4x issue there [47].
- **Could the evidence support a route?** Yes in shape: there are two default-agent figures within a few cents of each other. They rest on poster pricing and student accounts.

### E. Gemini 4 Neon × Ultra 5x / Ultra 20x (Antigravity): single reports with sizing caveats

- **What Google publishes.** Ultra 5x and 20x get "5X worth of tokens" and "20X worth of tokens" compared with Pro [32]. The plan pages publish no absolute quota [31].
- **Boundary conditions.**
  - **Tier labels.** LAN-TIAN documented an Ultra 20x account whose Gemini meter behaved like an untiered one ("SetUserTier called with userTier: \"\"") [63]. A tier label alone is therefore weak evidence of the entitlement actually applied.
  - **ferghost1 (Ultra 20x).** This report sits in the first window after the 12-01 reset [27], in an issue thread titled as a weekly-versus-five-hour sizing bug [51].
  - **Zydr114 (Ultra 5x).** This report comes the day after a forced reset, and the poster reports abnormal cache eviction [50].
- **Verdict.** Ultra 20x: 1 report. Ultra 5x: 1 report, conditional. Neither gives dollars.

### F. Gemini 4 Carbon × all tiers, and both models in the Gemini app

- **Why Antigravity reports cannot be attributed to Carbon.** Antigravity meters Neon, Carbon and Hydrogen in one shared Gemini quota [31, 64]. A Carbon report counts only if the observer's ledger shows no other pool model, and none does.
- **Timeline.**
  - Carbon reached Pro only on 11-23 [22].
  - Carbon's API price was introductory at "$2 per million input tokens and $10 per million output tokens" [19].
  - A tracker lists $4 / $20 after 11-30 [61]. No Google statement says whether Carbon's weight in the plan meter changed with its price.
- **Gemini app.**
  - The app has a "Settings → Usage Limits" view [65], so a reportable meter exists.
  - Carbon in the app is Ultra-only [19]. Neon is available on Pro and Ultra [20].
  - No dated user post ties that view to tokens or dollars. The app's release notes stop at 2026.11.19 [35].
- **Verdict.** 0 everywhere. These are audited absences in reached venues, not evidence that nobody uses Carbon.

### G. Muse Ember × Everyday / High / Power / Maximum

- **What Meta publishes.** The only anchor is "10-50 prompts every 5 hours" on Everyday, with 5x, 20x and 80x above it [39].
- **Metering modifiers.** Requests over 200K input tokens use the plan faster [38]. Contributor mode gives "more usage" [39]. Neither has a stated factor.
- **Shared allowance.** The plan allowance is shared across coding, image and 3D work [39]. A Muse Code session that pairs Ember with Wonder or Spark, as Meta's own launch post suggests [36], would mix models on one meter.
- **Usage history.** Meta's last usage-related post predates the window. The October drain concerned Wonder, not Ember [40].
- **Verdict.** 0 on each tier. Reddit r/MetaAI and X are unaudited.

## 6. Labelled Arithmetic

Everything in this section is the author's arithmetic. Nothing here is a source figure, and nothing here should be used as a plan constant.

1. **haowang W1 reproduces from list prices.** Inputs: Sol-only 76.61M input of which 75.70M cache read; 238.6K output [43]; Sol rates $2 / $0.10 / $10 per 1M [7]. 0.91 × 2 + 75.70 × 0.10 + 0.2386 × 10 = 1.82 + 7.57 + 2.386 = **$11.78**, which matches the tracker. Conclusion: the dollars are tokens × list price.
2. **Kevin13 per-percent check.** $0.562 ÷ 0.469 = **$1.198** per 1% weekly, consistent with the stated $1.20 [48].
3. **12HCL single-day check.** $18.39 ÷ 16 = **$1.149** per 1% weekly on 25 Nov, against the stated "about $1.10" across 23–25 Nov [47].
4. **ferghost1 priced at Neon list.** Inputs: tokens [51]; $3 / $0.15 / $15 per 1M [20].
   - Uncached input: 2.008841 × 3 = 6.027.
   - Cache read: 20.315182 × 0.15 = 3.047.
   - Output: 0.285546 × 15 = 4.283.
   - Sum: **$13.36**.
   - Per weekly percent: ÷ 4.37 = **$3.06**. Per five-hour percent: ÷ 6.13 = **$2.18**.
5. **Zydr114 lower bound.** 17.5M × $3 = $52.50; ÷ 15 = **≥ $3.50** per weekly percent. This uses uncached input only [50, 20].
6. **Tenriffa tokens per window.** Inputs: 180.73M processed tokens [46]. Assume the third window ended at 100% and all logged tokens fall inside the three windows: 180.73 ÷ (1.005 + 0.982 + 1.00) = **60.5M** per 100%. Priced at Sol list [7]: 2.02 × 2 + 178.36 × 0.10 + 0.342 × 10 = **$25.30** across the three windows.
7. **What the correction factors imply.** "25% faster" corresponds to 1 ÷ 1.25 = 0.80 of launch-week work per window for Sol; "40% faster" corresponds to 1 ÷ 1.40 = 0.71 for Astra [10]. Compare haowang's Plus W1–W2 Sol input mean, (76.61 + 71.61) ÷ 2 = 74.1M, with item 6's 60.5M processed: 60.5 ÷ 74.1 = 0.82. This is not like-for-like (different users, cache mix, tasks and token definitions). It agrees in direction only.
8. **Google's Neon efficiency claims compounded.** 1.22 × (1 ÷ 0.88) × 1.28 = **1.775**, against Mohan's "close to 75%" [21, 24, 25]. Whether the claims are cumulative is not stated, and they are per-task, not per-meter.

## Sources

[1] Tibo (@thsottiaux) on X: 'Saw some confusions, but all Pro plans have no 5-hour limits…' — https://x.com/thsottiaux/status/2119296267545419987 — source date 2026-11-08; captured 2026-12-02
[2] ChatGPT release notes (OpenAI Help Center), entry 'October 29, 2026' — https://help.openai.com/en/articles/6825453-chatgpt-release-notes — source date 2026-10-29; captured 2026-12-02
[3] About ChatGPT Pro tiers (OpenAI Help Center 9793128) — https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers — source date undated (page shows 'Updated: 20 hours ago'); captured 2026-12-02
[4] Introducing GPT-6.2 Astra and Sol (OpenAI) — https://openai.com/index/introducing-gpt-6-2-astra-sol/ — source date 2026-11-17; captured 2026-12-02
[5] OpenAI Developer Community GPT-6.2 launch thread 1417531 — https://community.openai.com/t/1417531 — source date 2026-11-17; captured 2026-12-02
[6] ChatGPT Work and Codex (OpenAI Help Center 20001275) — https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex — source date undated; captured 2026-12-02
[7] Pricing – Codex (OpenAI developer docs / ChatGPT Learn) — https://developers.openai.com/codex/pricing — source date undated; captured 2026-12-02
[8] Tibo (@thsottiaux) on X: 'We're beginning to roll out the combined Chat and Work experience to a small group of Pro users' — https://x.com/thsottiaux/status/2125284868414394550 — source date 2026-11-24 (per TechCrunch); captured 2026-12-02
[9] TechCrunch: OpenAI says heavy ChatGPT users may hit limits sooner as it merges Chat and Work — https://techcrunch.com/2026/11/25/openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work/ — source date 2026-11-25; captured 2026-12-02
[10] Tibo (@thsottiaux) on X: 'We made a billing mistake at launch of GPT-6.2…' — https://x.com/thsottiaux/status/2125784147889393806 — source date 2026-11-26; captured 2026-12-02
[11] robban, OpenAI Developer Community thread 1409401 post 1062 (quotes OpenAI correction email) — https://community.openai.com/t/1409401/1062 — source date 2026-11-26; captured 2026-12-02
[12] How resets work in Codex (OpenAI Help Center 20001498) — https://help.openai.com/en/articles/20001498-how-banked-codex-resets-work — source date undated; captured 2026-12-02
[13] Understanding ChatGPT and Codex usage limits (OpenAI Help Center 20001625) — https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits — source date undated; captured 2026-12-02
[14] Notebookcheck: ChatGPT and Codex will share one usage limit starting in December — https://www.notebookcheck.net/ChatGPT-and-Codex-will-share-one-usage-limit-starting-in-December.1440897.0.html — source date undated; captured 2026-12-02
[15] Varun Mohan on X: 'Resetting everyone's Gemini and Argon quota on Antigravity…' — https://x.com/_mohansolo/status/2118855362518675720 — source date 2026-11-06; captured 2026-12-02
[16] Varun Mohan on X: '…we're resetting everyone's Gemini quota on Antigravity!' — https://x.com/_mohansolo/status/2121380918355234957 — source date 2026-11-13; captured 2026-12-02
[17] Varun Mohan on X: 'In honor of Antigravity turning 1, we're resetting quota…' — https://x.com/_mohansolo/status/2122836883877347836 — source date 2026-11-17; captured 2026-12-02
[18] Varun Mohan on X: 'Resetting Gemini quota for all Antigravity users for Thanksgiving!' — https://x.com/_mohansolo/status/2125851902009311306 — source date 2026-11-26; captured 2026-12-02
[19] Gemini 4 Carbon is now available (blog.google) — https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ — source date 2026-11-10; captured 2026-12-02
[20] Introducing Gemini 4 Neon (blog.google) — https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ — source date 2026-11-18 (last updated 2026-11-23); captured 2026-12-02
[21] Varun Mohan on X: caching improvements '+22%' and reset — https://x.com/_mohansolo/status/2124070033534161407 — source date 2026-11-21; captured 2026-12-02
[22] Varun Mohan on X: 'Resetting Gemini quotas for everyone… Paid Pro users will now have access to Carbon' — https://x.com/_mohansolo/status/2124960419429458207 — source date 2026-11-23; captured 2026-12-02
[23] Varun Mohan on X: 'One more thing… getting rid of the separate Argon bucket for paid Pro users' — https://x.com/_mohansolo/status/2124971131312734707 — source date 2026-11-23; captured 2026-12-02
[24] Varun Mohan on X: 'On Neon, it now consumes 12% less quota per task' — https://x.com/_mohansolo/status/2125337132021780867 — source date 2026-11-24; captured 2026-12-02
[25] Varun Mohan on X: 'We've increased the cache hit rate for Neon in Antigravity again…' — https://x.com/_mohansolo/status/2125641696377712968 — source date 2026-11-25; captured 2026-12-02
[26] GitHub google-antigravity/antigravity-cli #1890: agy acp --agent consumes 4x Gemini quota (staff replies) — https://github.com/google-antigravity/antigravity-cli/issues/1890 — source date 2026-11-26 (staff 2026-11-27, 2026-11-30); captured 2026-12-02
[27] Varun Mohan on X: 'Resetting Gemini quota on AGY for all users. Some of the models…are leaving AGY' — https://x.com/_mohansolo/status/2127648858826223888 — source date 2026-12-01; captured 2026-12-02
[28] 9to5Google: Antigravity quota reset as Argon and 3.8 Flash leave — https://9to5google.com/2026/12/01/google-antigravity-argon-flash/ — source date 2026-12-01; captured 2026-12-02
[29] Changelog – Google Antigravity Docs (rendered text) — https://antigravity.google/docs/changelog — source date entries through 2026-12-02; captured 2026-12-02
[30] Wisevoter: Google Triples Antigravity Gemini Quotas for Paid Plans — https://wisevoter.com/world/us/2026/12/01/google-triples-antigravity-gemini-quotas-paid-plans — source date 2026-12-01; captured 2026-12-02
[31] Plans – Google Antigravity Docs — https://antigravity.google/docs/plans/ — source date undated; captured 2026-12-02
[32] Changes to Antigravity plans (Google Antigravity Blog) — https://antigravity.google/blog/changes-to-antigravity-plans — source date 2026-05-19; captured 2026-12-02
[33] Changes to Gemini model access and limits (Gemini Apps Help 17004136) — https://support.google.com/gemini/answer/17004136?hl=en — source date undated; captured 2026-12-02
[34] Google AI plans (Google One) — https://one.google.com/about/google-ai-plans/ — source date undated; captured 2026-12-02
[35] Gemini Apps release updates & improvements — https://gemini.google/release-notes/?hl=en — source date newest entry 2026-11-19; captured 2026-12-02
[36] Start building with Muse Ember, our smallest, most efficient model (Meta developer blog) — https://dev.meta.ai/resources/blog/build-with-muse-ember — source date 2026-11-09; captured 2026-12-02
[37] LimitDigest: Meta Muse Code pricing and usage limits — https://limitdigest.com/tools/muse-code/ — source date checked 2026-12-02; captured 2026-12-02
[38] Muse Ember – Meta Model API docs — https://dev.meta.ai/docs/muse-ember — source date undated; captured 2026-12-02
[39] Subscriptions – Muse Code (Meta Model API docs) — https://dev.meta.ai/docs/muse-code/subscriptions — source date undated; captured 2026-12-02
[40] LimitDigest: Muse Code usage draining fast? Meta's fixes and resets — https://limitdigest.com/guides/muse-code-usage-draining-fast/ — source date updated 2026-12-02; captured 2026-12-02
[41] Muse Code product page (Meta) — https://developer.meta.com/ai/products/muse-code/ — source date undated; captured 2026-12-02
[42] OneHuman: Muse limits and pricing (Nov 2026) — https://onehuman.io/tools/muse — source date last verified 2026-11-30; captured 2026-12-02
[43] haowang, LINUX DO topic 3204066: gpt-6.2-sol 模型价格不变，但 Codex 额度有所增加 — https://linux.do/t/topic/3204066 — source date 2026-11-19; captured 2026-12-02
[44] masik19772097-ux, openai/codex issue #63912 — https://github.com/openai/codex/issues/63912 — source date 2026-11-25; captured 2026-12-02
[45] aungaung99, openai/codex issue #64580: GPT-6.2 Sol uses too much of the usage limit for simple Git operations — https://github.com/openai/codex/issues/64580 — source date 2026-11-29; captured 2026-12-02
[46] Tenriffa, OpenAI Developer Community 1422616: Codex quota consumption since Nov 26 (761 model calls on Plus) — https://community.openai.com/t/1422616 — source date 2026-11-29 (later posts to 2026-12-02); captured 2026-12-02
[47] 12HCL, Google AI developer forum 206181: Paid Google AI Pro (student discount) quota about 3.6x smaller since 26 Nov — https://discuss.ai.google.dev/t/206181 — source date 2026-11-27; captured 2026-12-02
[48] Kevin13, Google AI developer forum 206231: custom agents use 4x the Gemini quota of the default agent — https://discuss.ai.google.dev/t/206231 — source date 2026-11-27 (re-test 2026-11-30); captured 2026-12-02
[49] Kevin13, Google AI developer forum 205982: Google AI Pro (paid student plan) Neon quota (with staff reply) — https://discuss.ai.google.dev/t/205982 — source date 2026-11-27; captured 2026-12-02
[50] Zydr114, Google AI developer forum 202481 (Ultra 5x, Neon, cache eviction) — https://discuss.ai.google.dev/t/202481 — source date 2026-11-19; captured 2026-12-02
[51] ferghost1 comment on antigravity-cli issue #2086: weekly limit only 1.64x the 5-hour limit — https://github.com/google-antigravity/antigravity-cli/issues/2086 — source date 2026-12-01; captured 2026-12-02
[52] Jiarong_Van, Google AI developer forum 206490 — https://discuss.ai.google.dev/t/206490 — source date 2026-11-28; captured 2026-12-02
[53] openai/codex issue #64133 (Plus, Sol + Astra mixed) — https://github.com/openai/codex/issues/64133 — source date 2026-11-26; captured 2026-12-02
[54] PerfectScholar, openai/codex issue #63954 (Plus, Astra) — https://github.com/openai/codex/issues/63954 — source date 2026-11-25; captured 2026-12-02
[55] oraziocost-dev, openai/codex issue #63097 (Pro 100, Sol xhigh) — https://github.com/openai/codex/issues/63097 — source date 2026-11-22; captured 2026-12-02
[56] szhlopp, OpenAI Developer Community thread 1409401 post 1077 (Pro 200) — https://community.openai.com/t/1409401/1077 — source date 2026-12-01; captured 2026-12-02
[57] Dialogue, OpenAI Developer Community thread 1411466 post 350 (Pro 100 pilot) — https://community.openai.com/t/1411466/350 — source date 2026-11-26; captured 2026-12-02
[58] jacksoncoin0202-ops, openai/codex issue #65228 (Pro 500) — https://github.com/openai/codex/issues/65228 — source date 2026-12-02; captured 2026-12-02
[59] qirenzhr, Google AI developer forum 208340 (Ultra $200, mixed) — https://discuss.ai.google.dev/t/208340 — source date 2026-12-02; captured 2026-12-02
[60] Wokey: Codex Usage Limits (November 2026), Measured — https://wokey.ai/codex-usage-limits — source date data 2026-11-23 to 2026-11-30; captured 2026-12-02
[61] Wokey: Antigravity Limits, Measured — https://wokey.ai/antigravity-limits — source date undated; captured 2026-12-02
[62] Adam Holter on X: 'How subsidized are the different tiers for different subscriptions?' — https://x.com/AdamHoltererer/status/2124931049327083971 — source date 2026-11-23; captured 2026-12-02
[63] LAN-TIAN, Google AI developer forum 202548 (Ultra 20x tier-resolution bug) — https://discuss.ai.google.dev/t/202548 — source date 2026-11-19 to 2026-11-24; captured 2026-12-02
[64] Choose a model – Google Antigravity Docs — https://antigravity.google/docs/models/ — source date undated; captured 2026-12-02
[65] Gemini Apps limits & feature availability (Gemini Apps Help 16275805) — https://support.google.com/gemini/answer/16275805?hl=en — source date undated; captured 2026-12-02
