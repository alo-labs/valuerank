# Gap-fill: OpenAI (cc-4, cc-5), fetched 2026-12-02

## cc-4 Sol x Pro 100/200/500 and Astra x all tiers

Queries run: 2 WebSearch (Pro 200 Astra weekly percent tokens ccusage; Sol Pro 100 weekly percent million tokens reddit Dec 2026). Neither returned any GPT-6.2 user measurement; hits were GPT-5.6-era forum threads, plus sovereignmagazine and sessionwatcher (already in vault). Not run: X, HN Algolia, Bluesky (budget).

Fetched
- https://community.openai.com/t/1422616.json  note `1422616json`; 19 posts (post #5 missing from stream), last post 2026-12-02T12:39Z. Archived byte-exact (plain GET, 427550 bytes). Parsed copy: research/runs/plan-allowance-model-evidence-e73309/temp/thread1422616.md
- https://github.com/openai/codex/issues/65228  note `pro-500-codex-throughput-halved-since-nov-29-not-restored-after-weekly-reset-fas`. NOT byte-exact: archiver got HTTP 403 (error body only kept). Crawler text is the only copy.
- https://github.com/openai/codex/issues/43193  (opened 2026-09-06, GPT-6 Astra, MAX5) out of window, ineligible; same 403 on archive.

### #65228 (jacksoncoin0202-ops) verdict: NOT ELIGIBLE
- Opened 2026-12-02. Pro 500, gpt-6.2-astra AND gpt-6.2-sol mixed. CLI 0.169.0.
- Only meter figure: "Peak weekly usage" per day (11/26 56%, 11/27 78%, 11/28 93-94%, 11/29 99%, 11/30 100%, 12/1 7-9% after reset, 12/2 13%). Quote: "Speed = `last_token_usage.output_tokens` ÷ time from request to `token_count` event".
- No token sum or dollar figure tied to any percentage. Only output-token speed (tok/s medians). Visible comments: only github-actions duplicate-bot (2026-12-02). No later comments with token sums at crawl time.
- Flags: models mixed, percent-only, no numerator. Support case 21686184 mentioned, not public.

### Thread 1422616 candidate rows
| # | handle / URL | date | tier | model | window | figures (verbatim) | effort/speed | entrypoint | flags | eligible? |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Tenriffa, https://community.openai.com/t/1422616/1 (+ /3 clarifying model) | 2026-11-29 | Plus | GPT-6.2 Sol only (per /3: "All 761 model usage records ... were from GPT-6.2 Sol ... No Astra") | two 5h windows: "November 28, 07:32-12:32 UTC: 100.5%"; "November 28, 12:38-17:38 UTC: 98.2%" (third window exhausted next morning) | "Between November 28, 08:12 UTC and November 29, 10:20 UTC ... 180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens" | medium, Standard speed | Codex Desktop macOS, local | Token span (28 Nov 08:12 to 29 Nov 10:20, ~26 h) does NOT align to the two quoted 5h windows and spans >=3 windows; OP says "actual subscription quota formula is unknown"; Plus cell for Sol, not a Pro cell; Sol has the Plus cell in the brief | Borderline; flag window-misaligned. Not a Pro row. |
| 2 | yai, /14 | 2026-12-01 | not stated | "6.2-Sol-High" | 5h; "Yes it was the 5-hours. I believe it used around 15-20% of the weekly." | "record of 75% quota in a single prompt" | High | not stated | tier not stated, no tokens/$ | No |
| 3 | Tenriffa, /15 | 2026-12-01 | Plus (stated /16 "my Plus account"; /15 not explicit) | Astra High, Sol High, Astra Ultra (separate runs) | 5h/weekly | Astra High "10 percentage points" 5h, "approx. 2 percentage points" weekly (6 decisions); Sol High 12 / 2; Astra Ultra 4 / "No visible change" | High/Ultra | Codex agent test | percent only, no tokens/$ | No (no numerator) |
| 4 | Tenriffa, /16 | 2026-12-02 | Plus | Sol Medium, Sol High, Astra High, Astra Ultra | 5h/weekly | Sol Medium "9 | 1 pp | 0 pp"; Sol High "18 | 1 pp | 0 pp"; Astra High "5 | 4 pp | 1 pp" rate limited; Astra Ultra "0 | 0 pp | 0 pp" | per row | Codex | percent only, rounded, no tokens | No |
| 5 | Tenriffa, /9 | 2026-12-01 | not stated | Sol High | 5h | "Seven percentage points of the five-hour allowance were consumed" (54% to 47%) | High | CLI | tier not stated; failed requests/429; no tokens | No |
| 6 | 35mertsro #6/#7 (aggregator of third-party GitHub reports, in Turkish + English) | 2026-12-01 | various incl. Plus, Pro 100 ("prolite"), MAX5 | mixed | various | e.g. embedded Plus issue: "Between reset and rejection, 207 response records showed 29,483,312 raw tokens ... 29,030,528 cached input tokens and 41,603 output tokens"; table Sol parent/child1/child2 + Astra child (6,559,144 input, 20,548 output); 5h reset 2026-11-26 03:46:27 (CST) then 97% -> 41% -> `usage_limit_exceeded` at 04:11:11 | Sol Low + Astra High mixed | Windows Codex Desktop 0.171.0, Plus | AGGREGATOR; MODELS MIXED (Sol + Astra); issue number/author not recoverable from the Discourse text (links stripped); window ends in limit hit, not a measured percent per token | No (mixed + aggregator). Pointer for follow-up: find the original GitHub issue (Plus, 2026-11-26, "Windows Codex Desktop, bundled CLI 0.171.0"). |
| 7 | 35mertsro #7 quoting a Pro 100 report | 2026-11-25/30 | Pro 100 (plan `prolite`, 604800 s weekly window) | gpt-6.2-sol (Hermes provider) | weekly | weekly remaining "90%" vs "0%" for same token on different routes | n/a | VPS CLI | percent-only metering inconsistency, no token/$ | No |
| 8 | 35mertsro line ~828 (Turkish) | 2026-11 | n/a | Sol, Astra | n/a | "customers would reach limits about 25% faster on GPT-6.2 Sol and 40% on Astra" (alleged support correspondence; correction forward-only + reset) | n/a | n/a | Second-hand, unverified Part A lead (correction 11-25/26); not provider primary | Part A lead only |

No Pro 100/200/500 x Sol or Astra row tying meter % to tokens/$ was found. Eligible new count for Pro tiers: 0. cc-4 verdict: NOT FILLED (audited absence; one borderline Plus-Sol row (#1) flagged).

## cc-5 Part A OpenAI baseline / diffs

Wayback availability API (plain curl, http://archive.org/wayback/available, worked, not blocked):
- help.openai.com/en/articles/9793128, timestamp 20261104 and 20261201: closest = 20260918065744 (http://web.archive.org/web/20260918065744/https://help.openai.com/en/articles/9793128). No snapshot between 2026-09-18 and 2026-12-01. Pre-GPT-6.2 and pre 10-29 doubling, so useless as an 11-05 baseline; not fetched.
- developers.openai.com/codex/pricing, 20261104 and 20261201: closest = 20260708070312. Not fetched (stale).
- learn.chatgpt.com/codex/pricing: no snapshot ({}).
- developers.openai.com/codex/changelog 20261104: closest 20260709161949 (stale).
- Wayback CDX endpoint: "Blocked by egress policy" (not bypassed). Result: no in-window archive diff obtainable. "Not obtained".

Codex changelog note `chatgpt-codex-changelog-chatgpt-learn` scanned (grep Nov/Ultrafast/credit/cache/limit). In-window (>= 2026-11-05) metering/plan entries:
- 2026-11-17, "GPT-6.2 Astra and GPT-6.2 Sol in Work and Codex", provider OpenAI, source https://learn.chatgpt.com/docs/changelog (note url as stored). Quotes: "With GPT-6.2 Sol, you can complete more tasks on the same paid plan than with GPT-6.1 Sol." and "Pro $200 subscribers can use GPT-6.2 Sol in Ultrafast mode. Pro $500 subscribers can use Ultrafast with both GPT-6.2 Sol and GPT-6.2 Astra." Classification: Sol on all paid plans: RAISES (stated qualitatively, no factor); Pro 200 Sol Ultrafast: model/mode inclusion new (cannot be classified in plan buys; no factor); Pro 500 Ultrafast Astra+Sol: same.
- No other in-window entry mentions usage limits, credits, cache accounting or plan price. CLI/app release entries (0.167.0 to 0.172.0, app 26.1103 to 26.1120) contain no metering changes beyond PRs (e.g. 2026-11-20 CLI 0.171.0 PR #61417 "Expose Codex rate limits in statusline state"; 2026-11-24 0.172.0 PR #62329 "Report API spend limit errors by scope") which are UI/reporting, UNCHANGED for plan buys.
- Pre-window Ultrafast item (2026-09/10 range, line ~3048 of note): "Ultrafast is available on Pro $500 ..." for GPT-6.1 Sol; context only.
- Not found in changelog: the 11-25/26 "correction", the 29-Oct Pro 100 increase (pre-window), December shared-allowance change.

Third-party restating the pricing page as of 2026-11-17 (already in vault): https://sessionwatcher.com/news/codex-gpt-6-2-usage-limits-ultrafast-credit-rate-february-28-2027 (note `codex-gpt-62-usage-limits-ultrafast-uses-6x-credits-3x-through-february-28-sessi`; published 2026-11-19; the 2027 in the URL is the promo end date, not a publish date). Quotes: "Fast mode on GPT-6.2 Astra and GPT-6.2 Sol uses 2x the Standard rate"; "Ultrafast uses 6x of your included usage"; "Ultrafast overages paid with purchased credits ... cost 3x the Standard rate through February 28, 2027. Both rise to 6x starting March 1, 2027"; Plus local messages per 5h "GPT-6.2 Astra at 6-50 and GPT-6.2 Sol at 17-180"; credits "GPT-6.2 Sol costs 50 credits per million input tokens, 2.5 per million cached input tokens and 250 per million output tokens. GPT-6.2 Astra costs 200, 10 and 1,000 credits." Secondary source (AI-assisted editorial); primary is the pricing page. Dated launch-day baseline suggests Plus estimates and multipliers existed at 11-17 and match the current page per prior vault work; no later diff available.

12-01 "Updated: 20 hours ago" stamp on help 9793128: unidentified; no archive to diff. Verdict cc-5: NOT FILLED (archive baseline not obtainable; changelog scan found no additional in-window metering entries beyond 11-17).

## Observation affecting Tension
Tenriffa /15-/16 and yai /12 show model-differentiated percent consumption on Plus only; none on Pro tiers. Pro tier users in the thread are third-party GitHub reports relayed by 35mertsro (aggregator).
