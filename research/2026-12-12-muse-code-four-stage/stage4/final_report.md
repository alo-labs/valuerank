# Ember 1.1 and Ember 1.0 measured allowance on Muse Code: is there a second independent observer?

## 1. Question and Qualifying Test

The question asks what measured usage allowance Ember 1.1 (or, failing that, Ember 1.0) gets on each Muse Code subscription tier, Everyday ($5), High ($15), Power ($50) and Maximum ($200), and whether a second independent observer reports a measured Muse Code plan reading for either model [1][2]. Ember is Meta's small, cheap model family, and "Ember 1.1" and "Ember 1.0" are its two current versions [1][2]. A "gauge" here means the percentage meter Muse Code shows for a five-hour window and a weekly allowance [3].

A reading qualifies only if four conditions all hold. The observer must be a separate account making a separate measurement, not NavHur/slopsubs and not someone repeating that measurement. The reading must be a weekly or five-hour gauge percentage that moved by a known token count or a known list-price cost, where list price means the published per-token rate. The date must be 2026-10-02 or later. A reading taken before Meta's metering fix (announced 2026-10-12 22:31 UTC) or inside Meta's free Ember 1.1 API week (2026-12-08 to 2026-12-15) must be flagged [4][5].

Two arithmetic rules govern everything below. A five-hour reading never converts to a weekly or monthly figure, because they are different windows. A weekly figure converts to monthly at 52/12. The list prices used for any conversion are Meta's published rates: Ember 1.1 at $0.07 input, $0.002 cached input and $0.35 output per million tokens; Ember 1.0 at $0.10 input, $0.004 cached and $0.50 output, rising above 200K input tokens to $0.30, $0.012 and $1.50 [5]. Cached input is input the model already holds from an earlier request, billed at a lower rate.

The answer, in short, is no. Stage 4 found no second independent observer. The only measured Ember 1.1 weekly movement remains the NavHur/slopsubs reading, which is one account on the Everyday tier inside the free week [6]. For every other tier, the Ember figures are scaled from Everyday by Meta's published multiples (5x for High, 20x for Power, 80x for Maximum) and are labelled as scaled [7].

## 2. Baseline: Stage 1-3 Readings (Not New)

Stage 2 found the same single candidate: the NavHur weekly move is the only Ember 1.1 measurement it reached. Stage 1 recorded two readings, and both are restated here as baseline, not as Stage 4 findings [6][8]. The first (A1) is the Ember 1.1 weekly reading from NavHur/slopsubs: the weekly gauge moved from 35% to 63% across 44 review sessions on 2026-12-08, Everyday tier, costing $1.79 at list price [6]. That is 28 points of the week, which Stage 1 turned into $6.40 a week [6]. Applying the 52/12 rule once to that single-observer weekly figure gives about $27.73 a month for Everyday, which matches Stage 1's $27.74 to rounding; it is a conversion of one reading, not a second measurement. The second (A2) is the Ember 1.0 five-hour reading from the same account: about 3% of the five-hour window for ten runs of about 39K input tokens, about $0.04 in total, or about $1.35 per window [8].

Stage 3 added the closest independent Ember observation, jeong-sik/masc PR 54694 (Ember 1.0, 2026-11-25) [9]. Its `muse usage --json` output read the window at 3% and the weekly gauge at 1% before and after, so the gauge did not move [9]. Its spend was about $0.006, far below the one-point resolution of the gauge, so the null says little about the A2 move [8][9]. Stage 3 also recorded the High tier's absolute limits, 100e9 weighted units per five hours and 300e9 per week, from developing-today/code issues #1167 and #1301 [10]. Those figures carry no model name, so they cannot be converted into Ember tokens or dollars. Stage 3 ended with no second observer.

## 3. Stage 4 Search: Channels and Volume

Stage 4 widened the search to channels the earlier stages covered thinly [11][12][13][14][16]. The Bluesky public AppView (api.bsky.app, searchPosts) returned 200 for the Muse queries, after the public.api host returned 403 at the edge; four searches returned 7 to 12 posts each [11]. X posts were read by id through the fxtwitter mirror: 16 ids, 15 returned, with one 404 [12]. Eight YouTube watch pages were archived; their caption tracks came back empty when fetched headlessly, so the review rests on titles and descriptions [13]. GitHub was searched for commits and issues that paste `muse usage` output. Commit search returned about 959 results, mostly automated `muse_usage.json` snapshot updates from a handful of repositories [14]. The GitHub code-search endpoint returned 401 without authentication and was not retried [15].

The other channels were Qiita, Zenn, Lobsters, Mastodon, Hacker News, npm, Threads and three usage trackers (aiusagelimits, aiplans.dev and limitdigest). aiusagelimits states that the weekly size of Muse Code plans is not published, so no tracker supplies a weekly ceiling; aiplans.dev and limitdigest show no Ember gauge reading [7]. Qiita and Zenn returned 48 articles for the Muse Code query, one Muse-related and none with a gauge; Lobsters served a bot challenge on all three queries, so it contributes no result and is logged as not reached; GitHub commit search returned about 959 results, almost all automated snapshot commits. Qiita and Zenn returned Japanese measurement articles, one of which is assessed below [16]. Arctic Shift was queried only for r/ClaudeAI, as the coordinator directed; the five excluded subreddits were not queried. Every relied-on page is archived with its SHA-256 in MANIFEST.tsv, and every unreachable URL is logged in not-reached.tsv [15]. The Bluesky `api.bsky.app` search and the Meta changelog at dev.meta.ai/docs/changelog were not reached.

## 4. Every Ember Reading Found or Re-verified

The table lists every Ember reading in the corpus, including the baseline. Each row states what it does and does not establish.

| Date | Observer | Tier | Model | Gauge and window | Tokens or cost | Flags | Archive |
|---|---|---|---|---|---|---|---|
| 2026-12-08 | NavHur/slopsubs (A1, baseline) | Everyday $5 | Ember 1.1 | weekly 35% to 63% | 44 sessions, $1.79 list | free week, single account, not new | archive/gh-pr-slopsubs-172.json |
| 2026-11-16 | NavHur/slopsubs (A2, baseline) | Everyday $5 | Ember 1.0 | five-hour 3% | 10 runs, about $0.04 | single account, not new | archive/gh-pr-slopsubs-172.json |
| 2026-11-25 | jeong-sik/masc PR 54694 (Stage 3) | not stated | Ember 1.0 | window 3%, weekly 1%, no movement | about $0.006 | below one-point resolution | stage3 research_report.md |
| 2026-12-09 | Qiita mirevo_ai (Stage 4) | not stated | Ember 1.1 | none | token counts; $0 on the OpenRouter free route | no plan gauge, different route | archive/qiita-api-mirevo-a1bf942f8c00194c694a |

Only the first row is a measured plan movement, and it is single-sourced. The same PR also lists the move as "28% of the week" in its readings table [6]. That is the same 35%-to-63% move restated, not a second observation, so it adds no count. The Qiita article is the most important Stage 4 addition, and it does not qualify [16]. Its author measured Ember 1.1 per-unit token counts through OpenRouter's free route, which charged zero, and showed that most of Ember's output is reasoning tokens rather than visible text: on an arithmetic unit, 49,895 of 50,672 completion tokens were reasoning [16]. That is a real measurement of the model's cost structure, but it is not a Muse Code allowance, because it does not read any plan gauge. Its route is different from the Muse Code plan, and it was free.

Per tier, the table gives one Everyday reading and nothing measured for High, Power or Maximum: the Everyday row is the only observation, and every other tier figure is scaled (section 5). Two more Stage 4 gauges were found, and neither qualifies. The GitHub muse-usage snapshot repositories publish a plan gauge with no model: fuyu7450 records plan "free weekly" at 0% used on 2026-12-12, and an mj3206 commit reads "Free 30% used, resets 2026-12-02" from 2026-11-27 [14]. They fail the pairing test because no token count or cost sits beside the gauge. The Orca PR 38907 payload shows an Everyday five-hour reading of 9% and a weekly reading of 3% dated 2026-11-06, which is real, but it carries no model and no work [17].

## 5. Absolute-Units and Tier Evidence

The NavHur PR also states value-per-dollar ratios of 5.5x on Everyday, 9.2x on High and 11x on Power and Maximum [6]. These are derived estimates from one observer's data, not measured allowances, and they are not used as readings.

The High tier's absolute limits are real but unpaired. The developing-today/code issues give 100e9 weighted units per five hours and 300e9 per week [10]. A weighted unit is an internal accounting measure that weights different kinds of work differently, so the figure is not a token count. Without a model and a token count to pair it with, it cannot be turned into Ember tokens or dollars. The 5x High multiplier is a published ratio, not a measurement, and it tells us how High relates to Everyday, not how many Ember tokens High buys [7].

For Power and Maximum, no measured reading exists at all. The published multiples give 20x and 80x Everyday [7]. Any Ember figure for those tiers is therefore a scaled figure, and it must be labelled so. A scaled figure is a calculation from a single Everyday observation, so it can never count as an independent observer. The Stage 4 YouTube descriptions also quote Power at $20 a month and Maximum at $100, which do not match the question's $50 and $200 tiers, so those descriptions are not used [13].

## 6. What Did Not Qualify and Why

Each excluded reading failed a specific test. The Qiita mirevo_ai article fails the plan-reading test: it is a free route at zero cost, with no gauge [16]. The GitHub muse-usage snapshots fail the pairing test: they show a gauge but no model, token count or cost [14]. The Orca payload fails the same pairing test [17]. The price-only and API-only sources (Mortar PR 458, Tokemon PR 53, valuerank PR 38, sub2api PR 8722) carry an Ember price or cost row but no plan gauge, so they are excluded from the reading table by design. The Bluesky results are either a free-week spend test (gunjobiyori, 2026-12-09, which set a 10-yen monthly spend limit and reported no gauge) or a repeat of published tier multiples (everydevai, 2026-11-16, scaled and excluded) [11]. The Hacker News Wonder thread is pre-fix and reports Muse Wonder, not Ember [18]. Its one measured Wonder figure, that two small Max-contributor prompts moved the weekly quota by 4%, shows the scale of the pre-fix Wonder effect, and it is context only [18]. The Unity CLI demo uses Muse Spark 1.2, not Ember, and reports no gauge [13].

## 7. Opinionated Synthesis

The NavHur author reads the 35%-to-63% move as the plan's own cap: the PR's gauge code treats it as the Ember 1.1 weekly limit, and its test expects about $6.39 a week on Everyday [6]. That is a fair reading of the plan, and the report does not dispute the arithmetic. The objection is narrower: nothing in the corpus shows that the free-week meter is the same meter a paid subscriber is charged on, so the move cannot yet be taken as the paid allowance.

The honest answer is that the question cannot be answered to the standard the question sets. The only measured Ember 1.1 weekly movement is real for one account, on the Everyday tier, inside the free week [6]. It is the best evidence in the corpus, but it does not establish a plan allowance, for two reasons. The first is that Meta's pricing page covers only pay-as-you-go billing and does not say whether the subscription gauge uses the same meter during the free promotion [5]. If the free route is metered separately, the move reflects the promotion, not what a paid subscriber gets. The second is that a single account cannot establish a per-tier figure at all.

The Ember 1.0 readings are compatible with each other, though neither confirms the other [8][9]. The A2 move (about 3% for about $0.04) and the masc null (no movement for about $0.006) do not contradict, because the masc spend sits well below the one-point resolution of the gauge: at A2's rate of about 75 points per dollar, $0.006 would move the window by about 0.45 of a point, under the one-point resolution the gauge can show [8][9]. A controlled pair above about $0.04 from an unrelated account would test them directly, and none was found [9][12].

The fix (2026-10-12 22:31 UTC) changes how any reading is read [4]. Meta's own post says it fixed unusually fast quota use for Muse Wonder and Wonder Full [4]. Read by its text, the fix does not touch Ember, so Ember readings are not confounded by it. But no archived source shows an Ember gauge before and after that time, so the fix remains untested for Ember rather than cleared. This is the honest limit of the evidence, and it should be stated.

The High units tension resolves the same way. The absolute units are real, and the 5x multiplier is real, and both can hold together [7][10]. Neither gives Ember tokens or dollars, so High, Power and Maximum have no measured Ember allowance in this corpus.

The verdict for the question is therefore:
- Everyday, Ember 1.1, weekly: one measured movement (35% to 63%, $1.79, 44 sessions), free week, one account. Not yet a plan allowance.
- Everyday, Ember 1.0, five-hour: one measured movement (about 3%, about $0.04), one account. The masc null is below resolution and does not contradict it.
- High, Power, Maximum, Ember 1.1 or 1.0: no measured reading. Scaled figures only (5x, 20x, 80x), never observers.

What would change the verdict is a dated weekly or five-hour movement from an unrelated account, paired with a known Ember token count or list cost, from 2026-10-02 onward [6][9]. A Meta statement that the free route uses a separate meter would also change how the NavHur reading is weighed. Neither exists in the channels reached.

## Sources

[1] Meta, Muse Ember 1.1 launch post, X (2026-12-08). archive/fx-x-2130332900449001661.json
[2] Meta pricing and rate limits, Muse Ember models. archive/meta-dev-pricing-rate-limits
[3] Muse Code usage gauge, as shown on the aiusagelimits tracker page. archive/aiusagelimits-meta.html
[4] Meta (Muse Code account), metering-fix post on X (2026-10-12 22:31:38 UTC). archive/fxwang-2109774017574113780.json
[5] Meta pricing and rate limits: Ember rates, free-week rule, 150 RPM. archive/meta-dev-pricing-rate-limits
[6] NavHur/slopsubs, PR 172, Ember 1.1 weekly 35% to 63% across 44 sessions. archive/gh-pr-slopsubs-172.json
[7] Muse Code plan multiples (5x High, 20x Power, 80x Maximum), as published on Bluesky by everydevai (2026-11-16). archive/bsky-q-muse-code-limit-2026-12-12
[8] NavHur/slopsubs, PR 84 (merged 2026-11-17), commit dae6f3fa, Ember 1.0 five-hour window, 10 runs (Stage 1 README, row A2; PR 84 was not re-archived in Stage 4, so these figures are Stage 1's).
[9] jeong-sik/masc PR 54694, muse usage --json, window 3% and weekly 1% before and after (Stage 3). stage3/research_report.md
[10] developing-today/code issues #1167 and #1301, High weighted units 100e9 per five hours and 300e9 per week (Stage 3). stage3/research_report.md
[11] Bluesky searchPosts via api.bsky.app: bsky-q-muse-ember-usage-2026-12-12, bsky-q-muse-code-limit-2026-12-12, bsky-q-muse-code-weekly-2026-12-12, bsky-q-muse-5h-window-2026-12-12.
[12] X mirror (fxtwitter), 16 ids archived; 15 returned, 1 404 (2100438258325037118, not archived). archive/fx-x-*.json
[13] YouTube watch pages (8) and the Unity CLI video. archive/yt-watch-5jiZxgHM2Og and related files.
[14] GitHub commit search and muse-usage snapshot repositories: archive/gh-commits-muse-usage-json, archive/gh-raw-fuyu7450-muse-usage-json, archive/gh-commit-mj3206mcj-widget.
[15] GitHub code-search endpoint, 401 without authentication (not-reached.tsv).
[16] Qiita, mirevo_ai, third experiment on Ember 1.1 per-task cost via the OpenRouter free route (2026-12-10). archive/qiita-api-mirevo-a1bf942f8c00194c694a
[17] Orca PR 38907, muse usage --json payload, Everyday five-hour 9% and weekly 3% (2026-11-06). archive/gh-orca-pr38907.json
[18] Hacker News thread on Muse Wonder, pre-fix gauge comments (2026-10-12). archive/hn-item-50059115.json
