# Claude allowance measurement: research note (Dec 17, 2026)

This note records how I measured the Claude plan allowance in API-list dollars. It sets out the data sources, the pricing, every usage reading with its time, the dollar total at each reading, and how I derived the $ per 1%. The summary and the analysis are repeated from `research/2026-12-17-claude-plan-value.md` so this note stands on its own.

## Method in one paragraph

I priced each measured Claude request at Anthropic list rates and added up the cost from each account's weekly reset. At every weekly-% reading I took the measured dollar total up to that moment. The $ per 1% is that total divided by the reading. The weekly allowance is 100 times the $ per 1%, and the monthly allowance is the weekly figure times 52/12 (4.333). Readings are whole percents (about ±0.5 points each). I kept one reading per hour, the first in each hour. Some readings repeat or swing by 1 point because two pollers write to the snapshot table.

## Data sources (all read-only)

- **OmniRoute call log** (`~/.omniroute/storage.sqlite`, table `call_logs`, status 200, opened with `mode=ro`).
  - Connection 509dab6e is sourcevo, and d2479326 is gmail.
  - In this table tokens_in includes cache reads and cache writes. Uncached input = tokens_in − cache_read − cache_creation, and cache writes are split into their 5m and 1h parts.
- **Mac Claude Code transcripts** (`~/.claude/projects/**/*.jsonl`). I deduped them by message id and request id, used the usage block with its 5m and 1h cache-write split. They go to sourcevo, except from Dec 12 03:24Z to Dec 14 12:39Z, when the desktop app was signed in to gmail (see the Answer section).
- **Weekly-% readings** (`quota_snapshots`, provider `claude`, window `weekly (7d)`). The percent used is 100 − remaining_percentage. There were 944 readings for sourcevo and 358 for gmail; the tables below show the hourly ones.
- **Plan tier**:
  - OmniRoute `provider_connections` lists sourcevo as default_claude_max_20x and gmail as default_claude_max_5x.
  - The Claude app's usage card shows sourcevo as "Ultra", at 72% weekly for all models and 45% for Fable (Dec 17 03:31Z), resetting Dec 22 03:00Z.
- **Scripts**: `research/2026-12-17-claude-plan-value/collect.py` prices the events, `join.py` matches them to the readings, and `reg.py` runs the per-hour regression. The per-hour series is in `series.txt` in the same folder.

## Answer (revised Dec 17, 03:45Z)

| Account | Plan | Price | API-list $ per 1% of weekly | Weekly allowance | Monthly (x52/12) | Value multiple |
|---|---|---:|---:|---:|---:|---:|
| sourcevo | Ultra (formerly Max 20x) | US$200/mo | **~$15** ($12.8–17.8) | **~$1,500** ($1,280–1,780) | **~$6,500** ($5,550–7,710) | **~33x** (28–39x) |
| gmail | Max (formerly Max 5x) | US$100/mo | **~$8.9** ($8–10), a lower bound | **~$890** ($800–1,000) | **~$3,860** ($3,470–4,330) | **~39x** (35–43x) |

Both figures are lower bounds, because cloud sessions and the PowerPoint add-on spend the same weekly limit and no local log records them.

What changed from the first version ($14 and $5.6):

1. **The desktop app was signed in to gmail from Dec 12 03:24Z to Dec 14 12:39Z.** The app's own usage log (`~/Library/Application Support/Claude/plan-usage-history.json`) records which org each sample belongs to, and it shows the gmail org for that whole stretch. sourcevo sat at 99% throughout, so the $381 of Mac Claude Code spend in that window could not have been on sourcevo. Moving it to gmail lifts gmail from $5.6 to $8.9 per 1%. sourcevo's week 1 figure is unchanged, because its readings had already reached 99% on Dec 11.
2. **sourcevo has about 8 points of invisible use this week.** The week reached 6% by Dec 15 13:05Z and 9% by Dec 16 07:58Z, while measured spend was only $26. That is the cloud sessions and the add-on, worth roughly $125 at list. Counting only from the 9% reading, this week runs **$15.7 per 1%** ($973 over 62 points).
3. **Cross-check against the plan ratio.** Anthropic says Ultra gives 2x Max's weekly usage. With gmail at $8.9 or more, 2x would put sourcevo at about $17.8. sourcevo's week 1 ($12.8) is below that, which suggests week 1 also had unmeasured cloud use, so I widened sourcevo's range up to $17.8 and set the central figure at $15.

For comparison, Muse Power came out at about $575 a month, or 11.5x its price.

Against Wokey's multi-account figures, sourcevo is now about 24% below ($1,500 against $1,974 a week), and gmail is about 13% above ($890 against $785).

I checked eleven other possible causes of the gap, and none of them matters. Two things do (see "What still separates these figures from Wokey's" below):

- **Wokey's fixed traffic split has almost no 1-hour cache writes.** Claude Code's traffic is almost all 1-hour writes.
- **Hidden cloud and add-on use** makes some stretches look cheap.

Filtering out those stretches and converting to Wokey's split puts sourcevo at about **$1,630 to $1,860 a week**. That is 6% to 17% below Wokey. It holds only if a 1-hour write counts about twice an input token against the limit, as it does in price. No public source confirms that.

## Measured

- **Pricing.** Measured dollars use the anthropic-2026-12-04 list table. The rates per million tokens are:

  | Model | Input | 5m write | 1h write | Cache read | Output |
  |---|---:|---:|---:|---:|---:|
  | Opus 5.5 | 4 | 5 | 8 | 0.20 | 20 |
  | Sonnet 5.5 | 2 | 2.5 | 4 | 0.1 | 10 |
  | Fable 5.2 | 8 | 10 | 16 | 0.2 | 40 |
  | Haiku 5.5 | 0.1 or 0.5 | 0.125 or 0.625 | 0.2 or 1 | 0.01 or 0.05 | 0.5 or 2.5 |

  Haiku uses the lower rates up to 100k prompt tokens and the higher rates above that. Cache writes are split into their 5m and 1h parts.
- **Sources.**
  - OmniRoute call_logs (status 200, by connection, read-only).
  - Mac Claude Code transcripts, deduped by message and request id. They go to sourcevo, except from Dec 12 03:24Z to Dec 14 12:39Z, when the app was signed in to gmail.
  - I also checked the other local Claude data on the Mac. The test-harness config `~/.sb-live-iso` holds $0.66 of Haiku since Dec 8, and the desktop app's agent-mode folder holds no usage records, so both are negligible.
  - Cloud sessions can't be measured. The coordinator confirmed that the session tools hide Claude Projects threads, and gmail's sessions aren't reachable at all. Their share is inferred as weekly % minus measured dollars.
- **Weekly readings.** OmniRoute quota_snapshots (window "weekly (7d)"), one per hour, plus the desktop app's own samples for the days OmniRoute has no reading.
- **Resets.**
  - sourcevo resets Tue 03:00Z, which is Tue 2 PM Sydney.
  - gmail resets Wed 19:00Z, which is Thu 6 AM Sydney.

| Window | Measured $ | Weekly % | $ per 1% |
|---|---:|---:|---:|
| sourcevo, Dec 8 to 15 | $1,264 (Opus $1,166) | 99% at Dec 11 13:24Z | 12.8 (median stretch 13.1) |
| sourcevo, Dec 15 so far | $999 (Opus $715 Mac + $47 Omni, Fable $252) | 71% at Dec 17 03:02Z | 14.1 overall; **15.7** from the 9% reading |
| gmail, Dec 9 to 16, up to the 100% cap | $890 (Opus $330 Mac + $217 Omni, Fable $243, Sonnet $52, Haiku $47) | 100% at Dec 13 19:50Z | 8.9 |

- **The app's own samples back the account switch.**
  - sourcevo read 98% on Dec 10–11 and 99% at Dec 14 12:39Z.
  - gmail read 34% at Dec 12 22:57Z, 67% at Dec 13 06:38Z, 99% at Dec 13 16:38Z and 76% at Dec 14 12:38Z.
  - The app switched back to sourcevo at Dec 14 12:39Z.
- **Fable has its own weekly cap.** The app shows sourcevo Fable weekly at 45% with $252 of measured Fable, so the Fable cap is at least about $560 a week of Fable list value.
- **Fable vs other models per dollar.** A stretch-by-stretch fit across both sourcevo weeks gives about $12.2 per 1% for Fable and $15.5 for everything else. A Fable dollar spends the weekly limit a little faster. Only three stretches are Fable-heavy, so this is a weak signal.

## Estimated, and why the ranges are wide

- **Invisible use.** Cloud sessions and the PowerPoint add-on run on sourcevo, and gmail's cloud sessions, mostly Fable, run on gmail. Shafqat confirmed both on 2026-12-17.
  - sourcevo this week: about 8 of 71 points (11%) came before any measured spend. After Dec 16 08:00Z I can't isolate any more of it.
  - sourcevo week 1: the first reading (7% for $80, or $11.5 per 1%) matches the rate, so there was no large early-week gap. Cloud use during the week can't be ruled out, and the plan-ratio cross-check suggests some.
  - gmail week 1: unknown, so $8.9 is a floor.
  - gmail this week: 22% against $18 measured, which is almost all invisible use. I left it out.
- **Stretch noise.** Stretches of 4–6 points range from $7 to $22 per 1%. Most of that spread is reading precision: each reading is a whole percent (±0.5), which is ±25% on a 4-point stretch. So week totals are the reliable figure, not single stretches.
- **gmail's readings start on Dec 12,** three days after its Dec 9 reset, so I counted dollars from the reset. On Dec 14 at 03:03Z gmail dropped from 100% to 69% with no reset due. I can't explain that, so I used only the stretch up to the first 100%.
- **Monthly figure.** Monthly = weekly × 52/12 (4.333), the ValueRank convention. The multiples use the US dollar prices. Usage credits on sourcevo are billed in AUD, so if the plan itself is billed in AUD, the multiple per AUD is lower.

## What still separates these figures from Wokey's (checked Dec 17, 04:00Z)

Shafqat asked whether anything else was missed that would bring the figures closer to Wokey's. I checked eleven possible causes. The scripts are `2026-12-17-claude-plan-value/tok.py` (token counts by type, model, account and week) and `wokey.py` (Wokey-style revaluation), next to `collect.py`.

### Ruled out (no effect, or under 1%)

| Possible cause | What I checked | Result |
|---|---|---|
| Duplicate or missed transcript lines | 28,543 unique (message id, request id) keys; no key has two different usage records | No over- or under-count |
| Failed or cancelled OmniRoute calls | Status 499 calls carried 2.3M input tokens; 429, 502 and 400 calls carried none | Under $1 |
| Long-context surcharge | Anthropic's pricing page today lists none for Opus, Sonnet or Fable 5.x | None to add |
| Fast mode | Every transcript call is `speed: standard` | None |
| Web search or fetch fees | `server_tool_use` is 0 for every call | None |
| US data-residency surcharge (1.1x) | Every call is `inference_geo: global` | None |
| Older, dearer models priced as new | 71 OmniRoute calls used Fable 5 or 5.1 ($10/$50, priced here at $8/$40); 18k output tokens | Well under $5 |
| 5-minute vs 1-hour write mix-up | OmniRoute reports the split on every row it priced, and it is 100% 1-hour writes, like the transcripts | Priced correctly |
| Account switches outside Dec 12 to Dec 14 | The desktop app's plan history shows only the two switches already used (Dec 12 03:24 and Dec 14 12:39) | None |
| Other Claude clients on the Mac | No second Claude config folder; no Cowork or desktop-agent transcripts after Dec 8; Pi reaches Claude only through OmniRoute | None found |
| Monthly scaling (4.35 vs 52/12) | 52/12 is 4.33 | 0.4% |

### Two things do matter

**1. My traffic looks very different from Wokey's fixed traffic split.** Wokey values every plan at one fixed split: 92.8% cache reads, 5.6% 5-minute writes, 0.4% 1-hour writes, 0.5% uncached input, 0.7% output. My sourcevo week 1 was 95.2% cache reads and 4.3% 1-hour writes, with almost no 5-minute writes, uncached input or output. It was 90% Opus 5.5 by tokens. Claude Code on a subscription writes 1-hour caches, but Wokey's split is almost all 5-minute writes.

API list price charges a 1-hour write at 2x input and a 5-minute write at 1.25x. Wokey found that a cache write uses about as much of the limit as uncached input, but its traffic has almost no 1-hour writes, so it cannot say how those count. No public source says either (searched today). The answer swings the comparison:

| How a 1-hour write counts against the limit | Wokey's value for my sourcevo week 1, as a share of my list-price $ |
|---|---|
| Like a 5-minute write (1x input) | 0.67 to 0.82, so Wokey's method would put me lower, about $8.6 to $10.5 per 1% |
| Like its price (2x input) | 1.03 to 1.12, so Wokey's method would put me slightly higher |

The ranges cover a cache-read weight from 0 to 0.05 of input and an output weight from 4x to 7x input, as Wokey reported. Raw token volume points to the second row. Wokey's typical Ultra week is 2.47B tokens, 169M of them not cache reads. My Mac-measured sourcevo week 1 was 2.22B tokens and 107M not cache reads, and it reached 99% on that alone. If a 1-hour write counted only once, those tokens would fill only 61% to 71% of Wokey's Ultra limit. If it counts twice, they fill 92% to 98%. That second figure fits a week that reached 99% with a little hidden use on top. This compares token volumes only, because Wokey does not publish its model mix.

**2. Hidden use on sourcevo shows up as cheap spans.** Wokey drops spans where its gateway saw too little of the account's traffic. I split sourcevo week 1 into every stretch where the weekly reading rose at least 10 points. I got 34 such stretches. Their measured $ per 1% runs from $7.3 to $16.6, with a median of $12.1, a 75th percentile of $14.2 and a 90th percentile of $15.8. The cheapest stretches are Dec 8 21:00 to Dec 9 03:00 and Dec 10 05:00 to 09:00 (UTC). In those stretches, about half of what used the limit never reached my logs. Those are the cloud-session and add-in hours. The best stretches, $15.8 to $16.6, are the nearest thing to "everything was measured".

### Putting it together for sourcevo (Ultra)

| Step | $ per 1% | Weekly |
|---|---|---|
| Mac-measured only, whole week | $12.8 | $1,264 |
| Best-covered stretches only (Wokey-style filter) | $15.8 to $16.6 | $1,580 to $1,660 |
| Then converted to Wokey's split, if 1-hour writes count 2x | $16.3 to $18.6 | $1,630 to $1,860 |
| Wokey Ultra, week of Dec 7 to 14 | $19.7 | $1,974 |
| Wokey Ultra, its lower quartile that week | $17.8 | $1,779 |

With both corrections, sourcevo comes to about $1,630 to $1,860 a week. That is 6% to 17% below Wokey's median, and its top end is above Wokey's lower quartile. That rests on one assumption I can't prove: that a 1-hour cache write counts against the limit about as much as it costs. If it counts like a 5-minute write, the corrected figure falls to $1,060 to $1,360, 31% to 46% below Wokey, and only a large amount of cloud, chat and add-in use I can't see would explain it.

**gmail (Max) does not fit the same way.** It is already above Wokey's Max figure ($8.9 vs $7.85 per 1%), even though its cloud Fable sessions are missing from my logs, so $8.9 is a floor. The conversion moves it to about $9.1 to $11.1 if 1-hour writes count 2x. My Ultra/Max ratio is therefore about 1.5x to 2.0x, against Wokey's 2.5x ($1,974 / $785). Two things could explain this, and nothing in my data settles which. First, my Haiku weight is a guess, and Haiku was 20% of gmail's tokens. Second, gmail is a single account, while Wokey's figure pools many accounts.

**The one test that would settle the 1-hour question:** run a fixed Claude Code workload for about 5 points of the weekly limit once with 5-minute caching forced and once with the default 1-hour caching. Compare the points used. That changes a setting, so I have not done it.

## Sources

- Plan names, prices and the 10x vs 5x weekly limits: [buildmvpfast summary of the Ultra rename](https://www.buildmvpfast.com/blog/claude-max-plan-changes-ultra-5-hour-limit-2026) and [Anthropic Max plan help article](https://support.claude.com/en/articles/11049741-what-is-the-max-plan). The $200 Ultra price was confirmed only by third-party sources.
- The sourcevo plan reads "Ultra" in the Claude app usage card. OmniRoute lists gmail's tier as default_claude_max_5x.
- Scripts and the per-hour series are in `research/2026-12-17-claude-plan-value/` (collect.py, join.py, reg.py, series.txt). collect.py now applies the gmail sign-in window.

## All hourly readings

Measured dollars include the Dec 12–14 Mac spend on gmail. sourcevo week 1 lists no readings after Dec 11 13:24Z because none changed.

### sourcevo (Ultra), week Dec 8 03:00Z to Dec 15 03:00Z

| Reading time (UTC) | Weekly % used | Measured list $ since reset | $ per 1% |
|---|---:|---:|---:|
| 2026-12-08 03:00 | 0% | $0.0 | n/a |
| 2026-12-08 06:57 | 1% | $7.0 | 7.0 |
| 2026-12-08 07:30 | 2% | $8.4 | 4.2 |
| 2026-12-08 08:02 | 3% | $25.3 | 8.4 |
| 2026-12-08 09:00 | 7% | $80.3 | 11.5 |
| 2026-12-08 10:01 | 11% | $116.4 | 10.6 |
| 2026-12-08 11:01 | 15% | $163.2 | 10.9 |
| 2026-12-08 12:07 | 20% | $220.6 | 11.0 |
| 2026-12-08 13:11 | 24% | $275.0 | 11.5 |
| 2026-12-08 14:00 | 28% | $339.2 | 12.1 |
| 2026-12-08 15:02 | 33% | $426.5 | 12.9 |
| 2026-12-08 16:05 | 39% | $514.7 | 13.2 |
| 2026-12-08 17:06 | 43% | $592.5 | 13.8 |
| 2026-12-08 18:08 | 45% | $615.5 | 13.7 |
| 2026-12-08 19:10 | 48% | $648.3 | 13.5 |
| 2026-12-08 20:09 | 50% | $681.4 | 13.6 |
| 2026-12-08 21:00 | 53% | $714.0 | 13.5 |
| 2026-12-08 22:12 | 57% | $746.3 | 13.1 |
| 2026-12-08 23:00 | 60% | $761.7 | 12.7 |
| 2026-12-09 00:17 | 63% | $789.3 | 12.5 |
| 2026-12-09 01:03 | 66% | $812.1 | 12.3 |
| 2026-12-09 02:03 | 68% | $827.0 | 12.2 |
| 2026-12-09 03:04 | 72% | $879.4 | 12.2 |
| 2026-12-09 04:22 | 76% | $933.7 | 12.3 |
| 2026-12-09 06:17 | 78% | $969.3 | 12.4 |
| 2026-12-09 07:43 | 79% | $985.9 | 12.5 |
| 2026-12-09 11:39 | 80% | $1,000.0 | 12.5 |
| 2026-12-09 16:30 | 81% | $1,018.5 | 12.6 |
| 2026-12-10 00:29 | 82% | $1,037.7 | 12.7 |
| 2026-12-10 03:49 | 83% | $1,054.6 | 12.7 |
| 2026-12-10 04:55 | 84% | $1,068.1 | 12.7 |
| 2026-12-10 05:01 | 83% | $1,071.6 | 12.9 |
| 2026-12-10 06:10 | 87% | $1,091.7 | 12.5 |
| 2026-12-10 07:11 | 89% | $1,121.3 | 12.6 |
| 2026-12-10 08:23 | 92% | $1,145.7 | 12.5 |
| 2026-12-10 09:01 | 93% | $1,154.2 | 12.4 |
| 2026-12-10 10:06 | 94% | $1,168.5 | 12.4 |
| 2026-12-10 11:13 | 97% | $1,234.0 | 12.7 |
| 2026-12-11 13:24 | 99% | $1,263.7 | 12.8 |

### sourcevo (Ultra), week Dec 15 03:00Z to Dec 22 03:00Z (in progress)

| Reading time (UTC) | Weekly % used | Measured list $ since reset | $ per 1% |
|---|---:|---:|---:|
| 2026-12-16 07:58 | 9% | $24.7 | 2.7 |
| 2026-12-16 08:03 | 8% | $30.1 | 3.8 |
| 2026-12-16 09:03 | 17% | $139.9 | 8.2 |
| 2026-12-16 10:00 | 25% | $231.5 | 9.3 |
| 2026-12-16 11:01 | 35% | $364.7 | 10.4 |
| 2026-12-16 12:35 | 38% | $401.4 | 10.6 |
| 2026-12-16 13:01 | 39% | $423.4 | 10.9 |
| 2026-12-16 14:05 | 42% | $489.0 | 11.6 |
| 2026-12-16 15:08 | 44% | $531.4 | 12.1 |
| 2026-12-16 16:18 | 46% | $566.9 | 12.3 |
| 2026-12-16 17:16 | 47% | $594.3 | 12.6 |
| 2026-12-16 18:08 | 50% | $635.1 | 12.7 |
| 2026-12-16 19:00 | 51% | $671.3 | 13.2 |
| 2026-12-16 20:10 | 56% | $753.0 | 13.4 |
| 2026-12-16 21:08 | 58% | $811.4 | 14.0 |
| 2026-12-16 22:09 | 60% | $832.6 | 13.9 |
| 2026-12-16 23:03 | 62% | $871.2 | 14.1 |
| 2026-12-17 00:27 | 64% | $887.8 | 13.9 |
| 2026-12-17 01:09 | 66% | $931.8 | 14.1 |
| 2026-12-17 02:30 | 69% | $974.0 | 14.1 |
| 2026-12-17 03:02 | 71% | $999.4 | 14.1 |

### gmail (Max), week Dec 9 19:00Z to Dec 16 19:00Z

| Reading time (UTC) | Weekly % used | Measured list $ since reset | $ per 1% |
|---|---:|---:|---:|
| 2026-12-12 06:07 | 3% | $35.6 | 11.9 |
| 2026-12-12 10:02 | 5% | $57.5 | 11.5 |
| 2026-12-12 11:26 | 6% | $73.4 | 12.2 |
| 2026-12-12 14:04 | 7% | $89.5 | 12.8 |
| 2026-12-12 15:14 | 9% | $107.0 | 11.9 |
| 2026-12-12 16:20 | 10% | $116.1 | 11.6 |
| 2026-12-12 17:06 | 11% | $127.3 | 11.6 |
| 2026-12-12 18:02 | 15% | $177.1 | 11.8 |
| 2026-12-12 19:08 | 19% | $221.3 | 11.6 |
| 2026-12-12 20:09 | 24% | $278.9 | 11.6 |
| 2026-12-12 21:03 | 28% | $320.6 | 11.5 |
| 2026-12-12 22:09 | 30% | $345.7 | 11.5 |
| 2026-12-12 23:52 | 35% | $376.6 | 10.8 |
| 2026-12-13 00:02 | 36% | $394.2 | 10.9 |
| 2026-12-13 01:00 | 44% | $461.5 | 10.5 |
| 2026-12-13 04:55 | 52% | $532.9 | 10.2 |
| 2026-12-13 05:06 | 53% | $536.1 | 10.1 |
| 2026-12-13 06:02 | 59% | $579.3 | 9.8 |
| 2026-12-13 09:50 | 67% | $635.1 | 9.5 |
| 2026-12-13 10:00 | 72% | $667.6 | 9.3 |
| 2026-12-13 14:51 | 83% | $753.8 | 9.1 |
| 2026-12-13 15:03 | 87% | $779.7 | 9.0 |
| 2026-12-13 16:04 | 95% | $850.6 | 9.0 |
| 2026-12-13 19:50 | 100% | $889.7 | 8.9 |
| 2026-12-13 20:05 | 100% | $889.7 | 8.9 |
| 2026-12-13 21:03 | 100% | $889.7 | 8.9 |
| 2026-12-13 22:01 | 100% | $889.7 | 8.9 |
| 2026-12-13 23:01 | 100% | $889.7 | 8.9 |
| 2026-12-14 00:00 | 100% | $889.7 | 8.9 |
| 2026-12-14 01:05 | 100% | $889.7 | 8.9 |
| 2026-12-14 02:04 | 100% | $889.7 | 8.9 |
| 2026-12-14 03:03 | 69% | $962.0 | 13.9 |
| 2026-12-14 04:03 | 74% | $999.1 | 13.5 |
| 2026-12-14 07:27 | 76% | $1,001.3 | 13.2 |
| 2026-12-14 08:13 | 75% | $1,001.3 | 13.4 |
| 2026-12-16 07:41 | 77% | $1,012.0 | 13.1 |
| 2026-12-16 08:12 | 80% | $1,032.1 | 12.9 |
| 2026-12-16 17:16 | 81% | $1,032.1 | 12.7 |
| 2026-12-16 18:04 | 80% | $1,032.3 | 12.9 |

### gmail (Max), week Dec 16 19:00Z to Dec 23 19:00Z (in progress; excluded)

| Reading time (UTC) | Weekly % used | Measured list $ since reset | $ per 1% |
|---|---:|---:|---:|
| 2026-12-16 19:00 | 0% | $0.3 | n/a |
| 2026-12-16 20:13 | 1% | $1.4 | 1.4 |
| 2026-12-16 21:03 | 20% | $18.2 | 0.9 |
| 2026-12-17 01:17 | 22% | $18.2 | 0.8 |
