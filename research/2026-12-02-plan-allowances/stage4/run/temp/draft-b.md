# Plan-Allowance Evidence for Five No-Route Models (as of 2026-12-02): Eligibility-Ruled Part B

Only three cells have any end-user report that ties a plan meter to tokens or API-priced dollars for one named model on one named tier: GPT-6.2 Sol on ChatGPT Plus, Gemini 4 Neon on Google AI Pro, and Neon on Google AI Ultra 20x (both Google cells in Antigravity). A fourth cell, Neon on Ultra 5x, has one conditional report. Every surviving report carries at least one material flag. Under strict readings, the counts shrink:
- Sol on Plus: from 4 to 2 current-regime reports.
- Neon on Pro: from 2 to 1.
- Neon on Ultra 20x: the one report was taken while a quota-sizing bug report was open.

GPT-6.2 Astra on every tier, Sol on Pro, Gemini 4 Carbon, every Gemini-app cell and Muse Ember have no eligible report in the venues that could be reached. On the provider side:
- OpenAI cut its limits on 2026-11-25/26: limits are now reached "40% faster" on Astra and "25% faster" on Sol.
- Google claimed several per-task efficiency raises for Neon. It also added a custom-agent quota surcharge, which it then reverted on 2026-11-30.
- Several models were added to plans (Carbon, Neon and Ember).
- No provider publishes a dollar or token numerator for any of these plans.

## 1. Method and Volume

**Volume.** The sweep covered:
- 26 planned web queries across every model × plan cell (breadth, period-pinned and adversarial), 16 fetch batches and two gap-fill passes.
- OpenAI Developer Community: the complete post streams of threads 1409401 (1,063 posts) and 1411466 (420 posts), plus six smaller threads.
- GitHub: 11 search-API queries on openai/codex that screened 74 issues created after 2026-11-16; 270 antigravity-cli quota hits, of which 50 were inspected per query; 923 Muse Code hits, none with a measured figure.
- Google AI developer forum: about 30 threads read as Discourse JSON, covering about 40 posters who were checked for model mixing.
- Other venues: Hacker News via Algolia, V2EX via sov2ex, and YouTube search titles.

The archive manifest (`archive/MANIFEST.tsv`) has 397 rows: 316 ARCHIVED (raw bytes from a plain GET) and 81 NOT_ARCHIVED (the error or challenge body is kept).

**Eligibility.** A report is eligible only if all four of these hold:
1. It is dated 2026-10-02 to 2026-12-02 and was actually opened.
2. It names one model, and the observer's ledger shows that model drew all or nearly all of the metered usage. Antigravity's "GEMINI MODELS" meter pools Neon, Carbon, Hydrogen and the planner/executor combinations [1], and Codex meters are shared across models [2].
3. It names one tier.
4. It ties a meter reading (a percentage, or hitting the limit) to tokens or API-priced dollars for the same span.

**Flags.**
- **PRE/POST:** whether the report predates OpenAI's correction (email dated 2026-11-25 US; X post dated 2026-11-26) [3, 4].
- **Agent/4x:** which agent ran the work, and whether the report falls before, during or after Google's custom-agent surcharge (first reported 2026-11-26, called "intentional" 2026-11-27, reverted 2026-11-30) [5, 6].
- **List-priced by poster:** the observer multiplied measured tokens by list prices. Such rows stay eligible but are flagged.
- **Aggregator.**
- **Derived:** the figure comes from a ratio, a credit table or a regression. Such rows are ineligible.
- **Tier/model not stated.**
- **Mixed:** more than one model drew the meter.

**Independence.** Reports from separate accounts with separate measurements count separately. Interaction within the same thread is noted as correlation.

The LINUX DO page carried an embedded block of instructions addressed to AI assistants. It was treated as data and ignored [7]. Sections 1 to 5 contain no researcher arithmetic.

## 2. Reached and Not Reached

| Venue | Status (2026-12-02) | Archive |
|---|---|---|
| OpenAI pricing, help, changelog, launch [2, 8, 9, 10] | Reached | Byte-exact |
| OpenAI Developer Community | Reached (threads 1409401, 1411466, 1420514, 1421128, 1422616) | 1422616, and 1409401 first page + tail: byte-exact. The posts.json chunks from mid-thread: not byte-exact |
| GitHub (openai/codex, antigravity-cli, t3code) | Reached as crawler text | **Not byte-exact**: the session proxy returned 403 (policy block, not bypassed). The bodies of #63912 and #64580 are byte-exact only inside archived search JSON. The 46 collapsed comments on #1890 were not read |
| Google AI developer forum | Reached (Discourse JSON) | Byte-exact |
| Antigravity docs and blog, blog.google, Google One, Gemini Apps Help, Gemini release notes [11, 12, 13] | Reached | Byte-exact, except the changelog (a JavaScript shell; the text is a rendered copy) [14] |
| X posts | Reached via crawler | The raw files are JavaScript shells, so the text is not byte-backed. The Adam Holter image is byte-exact [15] |
| LINUX DO | Topic 3204066 text reached | **Topic page not archived** (Cloudflare challenge, not bypassed). Its 5 screenshots are byte-exact. Site search: not reached |
| Reddit (all 9 listed subreddits), Bluesky, Zhihu | **Not reached** (403 or login wall; queued as escalations; browser lane unavailable) | n/a |
| V2EX, Hacker News, YouTube titles [16] | Reached; nothing eligible | HN JSON byte-exact |
| Trackers: Wokey, tokscale, Codexometer, Atlas ADE (covers Claude only); aiplans.dev not captured [17, 18, 19] | Reached | Byte-exact |
| Meta docs and blog [20, 21, 22] | Reached | Byte-exact. The Wayback snapshot nearest 2026-11-05 returned 403, so there is no pre-launch baseline |

Every "0" below is therefore an absence audited in the reached venues. It does not cover Reddit, Bluesky, Zhihu, LINUX DO search or X search.

## 3. Part A: Plan Terms and Changes Since 2026-11-05

Classification rules:
- **Raises** or **cuts**: a provider-stated change in how much of the named model a tier buys.
- **Unchanged**: a one-off reset. These still move Part B window boundaries.
- **Cannot be classified**: no size or direction is stated for the named model.

### 3.1 Change table

| Date (UTC) | Provider | Plan(s) | Model(s) | Source | Verbatim | Class (factor) |
|---|---|---|---|---|---|---|
| 2026-11-17 | OpenAI | Plus, Pro 100/200/500 | Sol, Astra added | [10, 9] | "With GPT-6.2 Sol, you can complete more tasks on the same paid plan than with GPT-6.1 Sol." | Raises (no factor) |
| 2026-11-17 | OpenAI | Pro 200; Pro 500 | Ultrafast: Sol; Sol + Astra | [9, 8] | "On Pro 200, Ultrafast is available only for GPT-6.2 Sol in Codex, using your existing plan limits." | Cannot be classified (6x included draw [2]) |
| 2026-11-25/26 | OpenAI | Go, Plus, Pro, Business | Astra, Sol | [3, 4] | "Starting now, you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than you did last week." | **Cuts**: 40% (Astra) and 25% (Sol), measured against the discounted launch week |
| 2026-11-26 | OpenAI | Go, Plus, Pro, Business | all | [3] | "we'll be adding one banked reset for everyone" | Unchanged |
| 2026-11-24 (date per TechCrunch) | OpenAI | small Pro group | all | [23, 24] | "beginning to roll out the combined Chat and Work experience to a small group of Pro users" | Cannot be classified |
| "Starting in December" | OpenAI | Plus, Pro, Business | all | [25] | "usage allowance will be shared across ChatGPT and Codex" | Cannot be classified (no size published) |
| 2026-11-08 | OpenAI | Pro tiers | all | [26] | "✅ Pro 100 = 10X ✅ Pro 200 = 20X ✅ Pro 500 = 50X" (compared with Plus) | Cannot be classified (a ratio) |
| 2026-11-10 | Google | Ultra 5x, 20x | Carbon added (Antigravity, Gemini app) | [27] | "rolling out to all Google AI Ultra subscribers in Google Antigravity, the Gemini app" | Raises (no factor) |
| 2026-11-18 | Google | paid Pro, Ultra | Neon added (Antigravity, Gemini app) | [28] | "for paid Google AI Pro and Ultra subscribers in Google Antigravity, and for Pro and Ultra subscribers in the Gemini app" | Raises (no factor) |
| 2026-11-21T09:18Z | Google | Antigravity | Neon | [29] | "increased the amount you can get done in quota by 22%" | Raises, +22% per task |
| 2026-11-23T20:16Z | Google | paid Pro | Carbon added (Antigravity) | [30] | "Paid Pro users will now have access to Carbon" | Raises (no factor) |
| 2026-11-23T20:59Z | Google | paid Pro | Neon, Carbon | [31] | "The capacity from that is moving to the general Gemini bucket" | Raises, direction only |
| 2026-11-24T21:13Z | Google | Antigravity | Neon | [32] | "consumes 12% less quota per task" | Raises, 12% per task |
| 2026-11-25T17:24Z | Google | Antigravity | Neon | [33] | "you can complete 28% more tasks within quota" | Raises, +28% tasks |
| ~11-26 → 11-30 | Google | consumer agy, custom agents | Neon (as measured) | [5, 6] | "This is intentional, not a regression." / "We have reverted this change" | **Cut, then reverted.** Users measured 4.00x; Google said only "a higher rate". The default agent was unchanged, so the net effect is unchanged |
| 11-30 / 12-01T06:19Z | Google | Antigravity | Argon, 3.8 Flash removed | [34, 35] | "Gemini 3.8 Flash and Argon are leaving AGY" | Cannot be classified for Neon or Carbon |
| 11-06, 11-13, 11-17, 11-21, 11-23, 11-26, 12-01 | Google | Antigravity | Gemini pool | [36, 37, 38, 39, 34] | "Resetting Gemini quota for all Antigravity users for Thanksgiving!" | Unchanged (resets) |
| after 11-30 | Google | API only | Carbon | [40] | "$2 ... and $10 ... until November 30. Afterward, it will cost $4 ... and $20" | Cannot be classified for plan weighting |
| 2026-11-09 | Meta | all four plans | Ember added | [21] | "Muse Ember is now available in all Muse Code subscription plans" | Raises. Prior absence cannot be proven (Wayback 403) |

**No change found in the window for:**
- Prices: OpenAI $20/$100/$200/$500 [2]; Google $19.99/$99.99/$199.99 [41]; Meta $5/$15/$50/$200 [20].
- Gemini-app limits [12]. The release notes stop at 2026.11.19 [13].
- Muse Code usage rules after 2026-10-16 [42].

**Rejected claim.** On 2026-12-01 Wisevoter reported that "Google Triples Antigravity Gemini Quotas for Paid Plans" [43]. The 3x posts it echoes date to 2026-05-22 [44]. The 2026-12-01 primary states no multiplier [34], and the changelog has no such entry [14].

### 3.2 Provider-published numerators (2026-12-02)

- **OpenAI.**
  - Plus local messages per five hours: Astra "6-50", Sol "17-180". These are "not fixed message limits".
  - Pro: "no five-hour limit", and no Pro numerator is published.
  - Credits per 1M input / cached / output tokens: Astra "200 / 10 / 1,000"; Sol "50 / 2.5 / 250".
  - USD billing: Astra "$8 ... $0.40 ... $40"; Sol "$2, $0.10, and $10".
  - GPT-6.2 speed multipliers: Fast "2x"; Ultrafast "6x" of included usage; credits at "3x ... through February 28, 2027".
  - Cache: "no separate cache-write charge" [2]. The 2.5x/8x figures on the Pro tiers page are scoped to GPT-6 Astra and GPT-6.1 Sol [8].
- **Google.**
  - Antigravity paid Pro: "A high, generous quota, refreshed every five hours until the weekly limit is reached", with models "within your shared Gemini quota". Ultra: "The highest, most generous quota" [11].
  - Ultra is 5X or 20X "worth of tokens" compared with Pro (2026-05-19, before the window) [45].
  - Gemini app: Pro "4x higher than standard limits"; Ultra "5x or 20x higher than AI Pro limits". Users can view their limits at "Settings → Usage Limits" [12].
- **Meta.**
  - Everyday: "Send 10-50 prompts every 5 hours". Higher plans: "5x", "20x" and "80x more usage". There is a five-hour allowance and a weekly allowance, and neither is sized [20].
  - Requests over 200K input tokens use usage "faster", with no factor given [22].

## 4. Part B: End-User Reports Dated 2026-10-02 to 2026-12-02

### 4.1 Reports ruled eligible (with flags)

| # | Observer | URL | Tier | Model | Report date | Window (start/end) | Quoted figures (verbatim) | Effort/speed | Entrypoint | Flags | Eligible? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | haowang | [7] | Plus in the post text. The tracker labels W1–W2 Plus and W3–W4 **Business** | GPT-6.2 Sol (+ codex-auto-review rows) | 2026-11-19 | 4 exhausted 5h windows; times not shown | "金额分别是 11.93 10.91 11.51 11.18，平均 11.38" (amounts 11.93, 10.91, 11.51, 11.18; average 11.38). Screenshots, Sol only: W1 "76.61M" input / "$11.78"; W2 "71.61M" / "$10.75". "所有成本均未考虑长上下文阶梯价" (costs exclude long-context tier pricing) | n/s | tracker of local logs | **PRE**; list-priced by tracker; auxiliary rows; W3–W4 tier conflict; page not archived | Yes (W1–W2) |
| 2 | masik19772097-ux | [46] | Plus | gpt-6.2-sol | 2026-11-25T13:06Z | 5h; n/s | "85 обращений к модели, более трёх миллионов обработанных токенов с учётом кэша и 11% пятичасового лимита" (85 model calls, more than three million processed tokens including cache, and 11% of the five-hour limit) | n/s | OpenCode 2.3.2 (ChatGPT OAuth) | **PRE/boundary**; tokens are a lower bound; no cache split; no before/after reading | Yes (weak) |
| 3 | aungaung99 | [47] | Plus | GPT-6.2 Sol | 2026-11-29 | 5h; one 17-second task | "5-hour limit: 100% → 98%"; "Total tokens: 68,468" (68,155 input incl. 47,872 cached; 313 output); "the last rate limit event reported 1% used" | Medium; Fast off | Codex Desktop, Windows | **POST**; meter moves in 1–2-point steps; 2% vs 1% self-conflict | Yes (weak) |
| 4 | Tenriffa | [48] | Plus | GPT-6.2 Sol ("No Astra usage") | 2026-11-29 | 11-28 07:32–12:32 UTC "100.5%"; 12:38–17:38 "98.2%"; a third window exhausted. Tokens: 11-28 08:12 to 11-29 10:20 UTC | "180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens" | Medium; Standard | Codex Desktop, macOS | **POST**; tokens not split per window | Yes (aggregate) |
| 5 | Kevin13 | [6] | AI Pro ("paid India student plan" [49]) | Gemini 4 Neon (High) | 2026-11-27 | one A/B turn pair; `/usage` `remaining_fraction` | Default agent: "$0.562" → "0.469%" weekly; "Cost per 1% of weekly limit ... $1.20" | High | agy CLI 1.5.18 | Default agent during the 4x window (default agent unaffected); list-priced by poster; student; small sample | Yes |
| 6 | Kevin13 | [6] | same | Neon (High) | 2026-11-30 | A/B, about $0.50 per side | "Default agent: $1.20 per 1%, unchanged" | High | agy 1.5.20 | After the revert; same account as #5 | Yes (not independent) |
| 7 | 12HCL | [50] | AI Pro, "paid, student discount" | Neon (High) | 2026-11-27 (data 23–25 Nov) | daily, 23–25 Nov | "per 1% of the weekly limit about $1.10"; "25 Nov: $18.39 of Neon used 16% of the weekly limit" | High | `agy acp --agent` (before 1.5.17) | Before the 4x window; list-priced by poster ("cached input at 5%"), no cache split; student; overlaps the 11-23/24/25 changes; same thread as #5 | Yes (weak) |
| 8 | ferghost1 | [1] | "Google AI Ultra 20x consumer plan" | Neon only (high 172 calls, xhigh 18) | 2026-12-01 | T+0 at a simultaneous reset; read at T+1h55m | weekly "4.37% used"; 5h "6.13% used"; "2,008,841" uncached, "20,315,182" cache read, "285,546" output | high, xhigh | agy CLI 1.5.20 | Tokens only; local ledger only; posted in an open sizing-bug thread; not byte-exact | Yes (weak) |
| 9 | Zydr114 | [51] | "Google AI Ultra (5x)" | Neon (Extra) | 2026-11-19 | one ~50-minute session | "~15% of my weekly Ultra 5x quota"; "~17.5M uncached input" | Extra | Antigravity Desktop 2.33.0 | No cache-read or output totals; cache-eviction anomaly; approximate | Conditional |

### 4.2 Ineligible near-misses

| Observer [ref] | Date | Tier / model | Figure (verbatim) | Disqualifier |
|---|---|---|---|---|
| haowang W3–W4 [7] | 11-19 | "Business" / Sol | $11.51, $11.18 | Tier conflict |
| #64133 [52] | 11-26 | Plus / Sol + Astra | "29,483,312 raw tokens" | Mixed |
| pateus #64301 [53] | 11-27 | Plus / Sol | "100% of the five-hour usage allowance" | No tokens in the public body |
| Tenriffa posts 15–16 [48] | 12-01/02 | Plus / Astra | Astra High "10 percentage points" of 5h | Percentage only (best Astra lead) |
| PerfectScholar #63954 [54] | 11-25 | Plus / Astra | weekly "100% -> 84%" | Meter-to-meter only |
| oraziocost-dev #63097 [55] | 11-22 | Pro 100 / Sol | weekly "Approximately 40%" → "0% / exhausted" | Percentage only |
| Dialogue [56] | 11-26 | Pro 100 / Astra Pro + Max | "about 10 percentage points" | Mixed modes; no tokens |
| szhlopp [57] | 12-01 | Pro 200 / Sol | "literally 5% of it disappear" | No tokens |
| #65228 [58] | 12-02 | Pro 500 / Astra + Sol | "Peak weekly usage" 56%…100% | Mixed; measures throughput |
| #64609 [59] | 11-29 | Pro 200 / Sol | limit hit at "100% ... remaining" | Meter bug |
| #65194 [60] | 12-02 | Pro (sub-tier unstated) / Astra | "9% used" | No tokens |
| #64983 [61] | 12-01 | Plus / Astra | "90k / 258k tokens (35% used)" | Context occupancy, not consumption |
| #65233 [62] | 12-02 | plus / Sol | "5 minutes and 58 seconds" | No tokens |
| #63138 [63] | 11-22 | Plus / Astra | "at least approximately 5 times faster" | Rough estimate |
| Kevin13 205982 [49] | 11-27 | Pro / Neon | "$19.97", "72% of my weekly" | Custom agent, 4x window |
| 12HCL after 26 Nov [50] | 11-27 | Pro / Neon | "about $0.31" per 1% | Custom agent, 4x window |
| #1890 opener [5] | 11-26 | "consumer OAuth plan" / Neon | "~$6.00 API-equivalent per weekly percentage point" | Tier not stated |
| williamnie #2086 [1] | 12-01 | n/s / Neon + Hydrogen | "3.92%" 5h, "2.39%" weekly | Tier not stated; mixed |
| Jiarong_Van [64] | 11-28 | Pro / Neon → Carbon | "48.92M total tokens consuming 40.74 percentage points" | Mixed |
| Vellerok_Olitos [65] | 11-19 | n/s / Carbon | "$16.69" | No meter; no tier |
| qirenzhr; Erdemozkan; ozzyglenn [66] | 12-01/02 | Ultra/Pro/n.s. / Carbon (± Neon) | "~$1.75+"; "60% of my weekly limit" | Mixed or no meter; percentage only |
| Speer_Albert [67] | 12-02 | Pro / Neon + Carbon | "64% burned" | Mixed |
| BryanORourke [68] | 11-20 | Ultra $199.99 / Neon | "0.00%" | Percentage only |
| AdamHoltererer [15] | 11-23 | Pro, Ultra 5x, 20x / Neon | Pro "21x", Ultra 5x "24x", Ultra 20x "48x"; "Neon preliminary" | Derived ratio chart |
| Wokey Codex [17] | 11-30 | Plus, Pro 200 / mixed | "≈ $47 of API use a week" | Aggregator |
| Wokey Antigravity [18] | undated | Pro, Ultra / pool | "≈ $92"; "≈ $1,300" | Aggregator; regression |
| goremy [69] | 11-28 | Ultra $200 / Neon | "$330", "$1,139" | Aggregator relaying an unnamed creator |
| HN ariwilson, asadm [16] | 11-18/20 | — / Astra, Sol | "$1.11 per fix" | No plan meter |
| t3code #27096 [70] | 10-29 | n/s / Wonder Full | "20%" 5h, "45%" weekly | Not Ember |
| tokscale [19] | to 12-02 | — / Ember | "617.2M" tokens | Aggregator; no tier |

### 4.3 Why the counts may be lower than they look

**Sol × Plus.**
- haowang measured a meter that OpenAI later said "incorrectly discounted" Sol [3]. The tracker labels half of his windows Business [7].
- masik reported before or at the correction, through a third-party client, and gives only a lower bound [46].
- aungaung99's 2-point step contradicts the client's own "1% used" event [47].
- Tenriffa's tokens span about 26 hours and are not split by window [48].

Counting post-correction reports only: 2. Counting post-correction reports that cover a full window: 1.

**Neon × Pro.**
- Both observers have student-discount accounts.
- The claim that "paid student plans do not have lower Antigravity limits" comes from Rebbanpalli_Naveen. That account is marked `staff: false`, titled "Regular", in the Discourse JSON [49]. Google's Plans page only distinguishes paid plans from "standard free and promotional trials" [11].
- 12HCL's window starts on the day of the Argon-bucket merge [31] and spans the 11-24 and 11-25 raises [32, 33].
- Kevin13 diagnosed 12HCL's issue in the same thread [50].

Under a same-thread rule: 1.

**Neon × Ultra 20x.** ferghost1 posted in a thread reporting that the weekly pool was only "~1.64x" the size of the five-hour pool [1]. In a separate thread from 2026-11-19 to 11-24, an Ultra 20x account showed a meter of the wrong size while its client logged an empty user tier [71]. Under a "normal metering" rule: 0.

**Neon × Ultra 5x.** Zydr114 gives no cache-read or output totals and documents an eviction anomaly [51]. At full eligibility: 0.

**Across all cells.** Every Google row overlaps with resets, efficiency claims or the reverted surcharge (Section 3.1). Every OpenAI row is dated within a week of a 25–40% cut.

## 5. Per-Cell Verdicts

"Weak" means the report carries a flag that limits its value as a measurement: a lower-bound figure, a 1–2-point meter resolution, missing token components, a bug-state window, or an observer correlated with another report.

| Cell | Verdict |
|---|---|
| GPT-6.2 Sol × Plus | **4 independent eligible reports (2 PRE, 2 POST; 2 weak); values:** PRE "$11.78" and "$10.75" Sol-only per exhausted window, at 76.61M and 71.61M input [7]; PRE ">3M tokens incl. cache = 11% of 5h" [46]; POST "180.73 million processed tokens" against windows at "100.5%" and "98.2%" plus one exhausted [48]; POST "68,468" tokens = 5h "100% → 98%" [47]. Strict current-regime count: 2 (1 weak) |
| GPT-6.2 Sol × Pro 100 | 0 independent eligible reports; values: not found [55] |
| GPT-6.2 Sol × Pro 200 | 0 independent eligible reports; values: not found [57, 59] |
| GPT-6.2 Sol × Pro 500 | 0 independent eligible reports; values: not found [58] |
| GPT-6.2 Astra × Plus | 0 independent eligible reports; values: not found [48, 54, 52] |
| GPT-6.2 Astra × Pro 100 / 200 / 500 | 0 independent eligible reports for each tier; values: not found [56, 60, 58] |
| Gemini 4 Neon × AI Pro (Antigravity) | **2 independent eligible reports (both weak-flagged: student accounts, list-priced by poster, same thread); values:** "$1.20" per 1% weekly with the default agent (Kevin13, 11-27; reconfirmed 11-30) [6]; "about $1.10" per 1% weekly, 23–25 Nov (12HCL) [50]. Strict count: 1 |
| Gemini 4 Neon × Ultra 5x (Antigravity) | 0 independent eligible reports at full eligibility; 1 conditional (weak): "~15%" weekly for "~17.5M uncached input" [51] |
| Gemini 4 Neon × Ultra 20x (Antigravity) | **1 independent eligible report (weak); values:** "4.37%" weekly and "6.13%" 5h for 2,008,841 uncached + 20,315,182 cache-read + 285,546 output tokens [1] |
| Gemini 4 Carbon × Pro / Ultra 5x / Ultra 20x (Antigravity) | 0 independent eligible reports for each tier; values: not found [64, 66] |
| Neon or Carbon × any tier (Gemini app) | 0 independent eligible reports for each cell; values: not found. A "Settings → Usage Limits" view exists [12]. Carbon in the app is Ultra-only [27] |
| Muse Ember × Everyday / High / Power / Maximum | 0 independent eligible reports for each plan; values: not found [70, 19] |

**Looking ahead.**
- OpenAI's December shared ChatGPT+Codex token pool would supersede the Sol rows above [25].
- If Google confirms the #2086 sizing bug, ferghost1's report becomes a bug-state reading [1].
- Three leads could convert near-misses into eligible rows: Tenriffa's preserved Astra logs [48], the Pro 500 logs behind #65228 [58], and the unread comments on #1890 [5].
- The unreached Reddit, Zhihu and LINUX DO search endpoints are the likeliest place for Pro-tier or Astra measurements.

## 6. Labelled Arithmetic

All figures below are the researcher's own calculations, not source figures.

1. **haowang W1** [7, 2]. Uncached input: 76.61M − 75.70M (cache-read) = 0.91M. At Sol list prices: 0.91 × $2 + 75.70 × $0.10 + 0.2386 × $10 = 1.82 + 7.57 + 2.386 = **$11.776**. This matches "$11.78", so the tracker's dollars are tokens × list price.
2. **haowang, Plus-labelled windows:** (11.78 + 10.75) / 2 = **$11.265** per window (PRE).
3. **Tenriffa at Sol list prices** [48, 2]:
   - 2.02 × 2 + 178.36 × 0.10 + 0.342 × 10 = **$25.296**.
   - Component check: 178.36 + 2.02 + 0.342 = 180.722M, consistent with the stated total.
   - Assuming the third window ended at 100% and every token falls within the three windows: $25.296 / (1.005 + 0.982 + 1.00) = **$8.47 per 100%**.
4. **Cross-regime comparison (not a measurement):**
   - 8.47 / 11.265 = **0.75**.
   - Possible readings of "25% faster" [3]: 1/1.25 = **0.80**, or **0.75**.
   - Possible readings of Astra's "40%": 1/1.40 = **0.714**, or **0.60**.
   - The workloads differ, so this comparison settles nothing.
5. **aungaung99** [47]: 20,283 × $2/M + 47,872 × $0.10/M + 313 × $10/M = **$0.0485**. Per point: **$0.0242** if the drop was 2 points, **$0.0485** if 1 point.
6. **masik:** the cache split is unknown. Bounds for 3.0M tokens: **$0.30** if all cached, **$6.00** if all uncached, for 11% of the 5h window [46].
7. **Kevin13:** 0.562 / 0.469 = **$1.198 per 1% weekly** [6].
8. **12HCL A/B** [50]: default agent 0.48 / 1.0 = **$0.48 per 5h point**; custom agent 0.37 / 5.5 = **$0.067**. The ratio is **7.1x**, against the reported ~4x, so his approximate readings are imprecise.
9. **ferghost1 at Neon list prices** ($3 input, $0.15 cached, $15 output per M) [28, 1]: 6.027 + 3.047 + 4.283 = **$13.357**. That is **$3.06 per weekly point** and **$2.18 per 5h point**.
10. **Zydr114** [51, 28]: 17.5M × $3/M = $52.5; divided by 15 gives **≥ $3.50 per weekly point** (uncached input only).
11. **Tier ratios:**
    - Ultra 20x vs Pro: 3.06 / 1.20 = **2.55x**. Ultra 5x vs Pro: 3.50 / 1.20 = **≥ 2.9x**. Neither matches Google's 5X/20X [45].
    - #1890's "$6.00" is 6.00 / 1.20 = **5.0x** Pro [5]. Its tier is unstated, so it is not assigned to any cell.
12. **Muse Code** [20]: 5x, 20x and 80x applied to "10-50 prompts every 5 hours" give **50–250**, **200–1,000** and **800–4,000** prompts per 5 hours across all models. Meta does not state these figures, and it gives no Ember-specific weight.

## Sources

[1] GitHub google-antigravity/antigravity-cli #2086: Weekly limit is only ~1.64x the 5-hour limit for GEMINI MODELS (incl. ferghost1 comment) — https://github.com/google-antigravity/antigravity-cli/issues/2086 — source date 2026-12-01; captured 2026-12-02

[2] Pricing | ChatGPT Learn (Codex pricing, credits, speed multipliers) — https://developers.openai.com/codex/pricing — source date undated; captured 2026-12-02

[3] Tibo on X: 'We made a billing mistake at launch of GPT-6.2 ...' — https://x.com/thsottiaux/status/2125784147889393806 — source date 2026-11-26; captured 2026-12-02

[4] OpenAI Developer Community, Codex Rate Limit Discussion Thread, post 1062 (robban, quoting OpenAI email) — https://community.openai.com/t/1409401/1062 — source date 2026-11-26; captured 2026-12-02

[5] GitHub google-antigravity/antigravity-cli #1890: agy acp --agent consumes 4x Gemini quota per token in 1.5.17 vs 1.5.16 — https://github.com/google-antigravity/antigravity-cli/issues/1890 — source date 2026-11-26 (staff comments 2026-11-27 and 2026-11-30); captured 2026-12-02

[6] Google AI Developers Forum 206231: Antigravity CLI custom agents use 4x the Gemini quota of the default agent (Kevin13) — https://discuss.ai.google.dev/t/206231 — source date 2026-11-27 (posts to 2026-12-02); captured 2026-12-02

[7] LINUX DO: gpt-6.2-sol 模型价格不变，但 Codex 额度有所增加 (haowang) — https://linux.do/t/topic/3204066 — source date 2026-11-19; captured 2026-12-02

[8] About ChatGPT Pro tiers | OpenAI Help Center — https://help.openai.com/en/articles/9793128-about-chatgpt-pro-tiers — source date undated (page shows 'Updated: 20 hours ago'); captured 2026-12-02

[9] ChatGPT & Codex changelog | ChatGPT Learn — https://developers.openai.com/codex/changelog — source date entry dated 2026-11-17; captured 2026-12-02

[10] Introducing GPT-6.2 Astra and Sol | OpenAI — https://openai.com/index/introducing-gpt-6-2-astra-sol/ — source date 2026-11-17; captured 2026-12-02

[11] Plans | Google Antigravity Docs — https://antigravity.google/docs/plans/ — source date undated; captured 2026-12-02

[12] Gemini Apps limits & feature availability | Gemini Apps Help — https://support.google.com/gemini/answer/16275805?hl=en — source date undated; captured 2026-12-02

[13] Gemini Apps release updates & improvements — https://gemini.google/release-notes/?hl=en — source date newest entry 2026.11.19; captured 2026-12-02

[14] Changelog | Google Antigravity Docs (rendered copy) — https://antigravity.google/docs/changelog — source date entries through 2026-12-02; captured 2026-12-02

[15] Adam Holter on X: 'How subsidized are the different tiers for different subscriptions?' (infographic) — https://x.com/AdamHoltererer/status/2124931049327083971 — source date 2026-11-23; captured 2026-12-02

[16] Hacker News comments via Algolia (ariwilson item 50550861; asadm item 50568689) — https://hn.algolia.com/api/v1/search_by_date?query=GPT-6.2%20Codex%20limit&tags=comment — source date 2026-11-18 and 2026-11-20; captured 2026-12-02

[17] Wokey: Codex Usage Limits (November 2026), ChatGPT Plus & Pro Weekly Limits, Measured — https://wokey.ai/codex-usage-limits — source date data updated 2026-11-30; captured 2026-12-02

[18] Wokey: Antigravity Limits, Measured — https://wokey.ai/antigravity-limits — source date undated (data 2026-11-09 to 2026-11-30); captured 2026-12-02

[19] Tokscale: Muse Ember 1.0 usage, active users, est. cost — https://tokscale.ai/models/muse-ember-1.0 — source date data through 2026-12-02; captured 2026-12-02

[20] Subscriptions | Meta Model API (Muse Code) — https://dev.meta.ai/docs/muse-code/subscriptions — source date undated; captured 2026-12-02

[21] Start building with Muse Ember, our smallest, most efficient model | Meta — https://dev.meta.ai/resources/blog/build-with-muse-ember — source date undated (launch 2026-11-09); captured 2026-12-02

[22] Muse Ember | Meta Model API docs — https://dev.meta.ai/docs/muse-ember — source date undated; captured 2026-12-02

[23] Tibo on X: 'We're beginning to roll out the combined Chat and Work experience to a small group of Pro users' — https://x.com/thsottiaux/status/2125284868414394550 — source date 2026-11-24 (date per TechCrunch); captured 2026-12-02

[24] TechCrunch: OpenAI says heavy ChatGPT users may hit limits sooner as it merges Chat and Work — https://techcrunch.com/2026/11/25/openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work/ — source date 2026-11-25; captured 2026-12-02

[25] Understanding ChatGPT and Codex usage limits | OpenAI Help Center — https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits — source date undated; captured 2026-12-02

[26] Tibo on X: 'all Pro plans have no 5-hour limits ... Pro 100 = 10X, Pro 200 = 20X, Pro 500 = 50X' — https://x.com/thsottiaux/status/2119296267545419987 — source date 2026-11-08; captured 2026-12-02

[27] Gemini 4 Carbon is now available | blog.google — https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ — source date 2026-11-10; captured 2026-12-02

[28] Introducing Gemini 4 Neon | blog.google — https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ — source date 2026-11-18 (last updated 2026-11-23); captured 2026-12-02

[29] Varun Mohan on X: caching improvements, '+22%' and quota reset — https://x.com/_mohansolo/status/2124070033534161407 — source date 2026-11-21; captured 2026-12-02

[30] Varun Mohan on X: 'Resetting Gemini quotas ... Paid Pro users will now have access to Carbon' — https://x.com/_mohansolo/status/2124960419429458207 — source date 2026-11-23; captured 2026-12-02

[31] Varun Mohan on X: 'getting rid of the separate Argon bucket for paid Pro users' — https://x.com/_mohansolo/status/2124971131312734707 — source date 2026-11-23; captured 2026-12-02

[32] Varun Mohan on X: 'On Neon, it now consumes 12% less quota per task' — https://x.com/_mohansolo/status/2125337132021780867 — source date 2026-11-24; captured 2026-12-02

[33] Varun Mohan on X: 'complete 28% more tasks within quota' — https://x.com/_mohansolo/status/2125641696377712968 — source date 2026-11-25; captured 2026-12-02

[34] Varun Mohan on X: 'Resetting Gemini quota on AGY for all users. Some of the models ... are leaving AGY' — https://x.com/_mohansolo/status/2127648858826223888 — source date 2026-12-01; captured 2026-12-02

[35] 9to5Google: Google Antigravity quota reset as Gemini Argon and 3.8 Flash leave — https://9to5google.com/2026/12/01/google-antigravity-argon-flash/ — source date 2026-12-01; captured 2026-12-02

[36] Varun Mohan on X: 'Resetting everyone's Gemini and Argon quota on Antigravity' — https://x.com/_mohansolo/status/2118855362518675720 — source date 2026-11-06; captured 2026-12-02

[37] Varun Mohan on X: 'we're resetting everyone's Gemini quota on Antigravity!' — https://x.com/_mohansolo/status/2121380918355234957 — source date 2026-11-13; captured 2026-12-02

[38] Varun Mohan on X: 'resetting quota for everyone across all models!' — https://x.com/_mohansolo/status/2122836883877347836 — source date 2026-11-17; captured 2026-12-02

[39] Varun Mohan on X: 'Resetting Gemini quota for all Antigravity users for Thanksgiving!' — https://x.com/_mohansolo/status/2125851902009311306 — source date 2026-11-26; captured 2026-12-02

[40] 9to5Google: Gemini 4 Carbon rolling out to Gemini app for AI Ultra — https://9to5google.com/2026/11/10/gemini-app-4-carbon/ — source date 2026-11-10; captured 2026-12-02

[41] Google AI plans with Cloud Storage | Google One — https://one.google.com/about/google-ai-plans/ — source date undated; captured 2026-12-02

[42] LimitDigest: Muse Code usage draining fast? Meta's fixes and resets — https://limitdigest.com/guides/muse-code-usage-draining-fast/ — source date updated 2026-12-02; captured 2026-12-02

[43] Wisevoter: Google Triples Antigravity Gemini Quotas for Paid Plans (rejected claim) — https://wisevoter.com/world/us/2026/12/01/google-triples-antigravity-gemini-quotas-paid-plans — source date 2026-12-01; captured 2026-12-02

[44] Sundar Pichai on X: 'We just 3xed the Antigravity limits again, but this time, the weekly quotas' — https://x.com/sundarpichai/status/2057658091831996593 — source date 2026-05-22; captured 2026-12-02

[45] Changes to Antigravity plans | Google Antigravity Blog — https://antigravity.google/blog/changes-to-antigravity-plans — source date 2026-05-19; captured 2026-12-02

[46] GitHub openai/codex #63912: ChatGPT and Codex severe productivity degradation and excessive quota consumption (masik19772097-ux) — https://github.com/openai/codex/issues/63912 — source date 2026-11-25; captured 2026-12-02

[47] GitHub openai/codex #64580: GPT-6.2 Sol uses too much of the usage limit for simple Git operations (aungaung99) — https://github.com/openai/codex/issues/64580 — source date 2026-11-29; captured 2026-12-02

[48] OpenAI Developer Community 1422616: Codex quota consumption since Nov 26, a documented analysis of 761 model calls on Plus (Tenriffa) — https://community.openai.com/t/1422616 — source date 2026-11-29 (posts to 2026-12-02); captured 2026-12-02

[49] Google AI Developers Forum 205982: Google AI Pro (paid student plan) Antigravity Gemini 4 Neon quota ~71% below expected (Kevin13) — https://discuss.ai.google.dev/t/205982 — source date 2026-11-27; captured 2026-12-02

[50] Google AI Developers Forum 206181: Paid Google AI Pro (student discount) Antigravity Gemini quota about 3.6x smaller since 26 Nov (12HCL) — https://discuss.ai.google.dev/t/206181 — source date 2026-11-27; captured 2026-12-02

[51] Google AI Developers Forum 202481: Severe server-side implicit cache eviction on Gemini 4 Neon (Zydr114) — https://discuss.ai.google.dev/t/202481 — source date 2026-11-19; captured 2026-12-02

[52] GitHub openai/codex #64133: Codex Desktop Plus five-hour allowance exhausted ~25 minutes after reset — https://github.com/openai/codex/issues/64133 — source date 2026-11-26; captured 2026-12-02

[53] GitHub openai/codex #64301: Codex rapid quota exhaustion (pateus) — https://github.com/openai/codex/issues/64301 — source date 2026-11-27; captured 2026-12-02

[54] GitHub openai/codex #63954: possible metering mismatch, exhausting a 5-hour allowance deducts 15-16% of weekly (PerfectScholar) — https://github.com/openai/codex/issues/63954 — source date 2026-11-25; captured 2026-12-02

[55] GitHub openai/codex #63097: rapid weekly quota depletion, GPT-6.2 Sol xhigh (oraziocost-dev) — https://github.com/openai/codex/issues/63097 — source date 2026-11-22; captured 2026-12-02

[56] OpenAI Developer Community 1420514 post 6 (Dialogue, Pro 100 pilot) — https://community.openai.com/t/1420514/6 — source date 2026-11-26; captured 2026-12-02

[57] OpenAI Developer Community, Codex Rate Limit Discussion Thread, post 1077 (szhlopp) — https://community.openai.com/t/1409401/1077 — source date 2026-12-01; captured 2026-12-02

[58] GitHub openai/codex #65228: Pro 500 Codex throughput halved since Nov 29 (jacksoncoin0202-ops) — https://github.com/openai/codex/issues/65228 — source date 2026-12-02; captured 2026-12-02

[59] GitHub openai/codex #64609: Codex CLI still rate-limited after reset with 100% weekly usage remaining (menyifang) — https://github.com/openai/codex/issues/64609 — source date 2026-11-29; captured 2026-12-02

[60] GitHub openai/codex #65194: GPT-6.2 Astra reports a usage limit with 91% of the Pro weekly allowance remaining — https://github.com/openai/codex/issues/65194 — source date 2026-12-02; captured 2026-12-02

[61] GitHub openai/codex #64983: GPT-6.2 Astra High exhausts 5-hour allowance within minutes on Plus (terry103707-hue) — https://github.com/openai/codex/issues/64983 — source date 2026-12-01; captured 2026-12-02

[62] GitHub openai/codex #65233: usage is disappearing in 5 min (Extra125) — https://github.com/openai/codex/issues/65233 — source date 2026-12-02; captured 2026-12-02

[63] GitHub openai/codex #63138: GPT-6.2 Astra usage quota suddenly draining at least ~5x faster (JingkaiZeng) — https://github.com/openai/codex/issues/63138 — source date 2026-11-22; captured 2026-12-02

[64] Google AI Developers Forum 206490: disproportionate weekly quota drain on cache reads (Jiarong_Van) — https://discuss.ai.google.dev/t/206490 — source date 2026-11-28; captured 2026-12-02

[65] Google AI Developers Forum 202768: Carbon High turn cost (Vellerok_Olitos) — https://discuss.ai.google.dev/t/202768 — source date 2026-11-19; captured 2026-12-02

[66] Google AI Developers Forum Antigravity quota drain threads 208102 / 208340 / 208159 (ozzyglenn, qirenzhr, Erdemozkan) — https://discuss.ai.google.dev/t/208102 — source date 2026-12-01 to 2026-12-02; captured 2026-12-02

[67] Google AI Developers Forum 208320: abnormal weekly Gemini quota drain after Dec 1 reset (Speer_Albert) — https://discuss.ai.google.dev/t/208320 — source date 2026-12-02; captured 2026-12-02

[68] Google AI Developers Forum 203267: Google AI Ultra GEMINI MODELS weekly quota drained to 0.00% (BryanORourke) — https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267 — source date 2026-11-20; captured 2026-12-02

[69] goremy.ai: Gemini 4 Neon on Anti-Gravity, Pricing and Usage Limits — https://goremy.ai/blog/articles/gemini-4-neon-antigravity-pricing-usage-limits — source date 2026-11-28; captured 2026-12-02

[70] GitHub pingdotgg/t3code #27096: Muse tierLimit 429 while usage report says 20% used — https://github.com/pingdotgg/t3code/issues/27096 — source date 2026-10-29; captured 2026-12-02

[71] Google AI Developers Forum 202548: Ultra 20x meter showing wrong tier (LAN-TIAN) — https://discuss.ai.google.dev/t/202548 — source date 2026-11-19 to 2026-11-24; captured 2026-12-02
