---
title: Interim report — google-part-a-dating-and-classification
id: interim-report-google-part-a-dating-and-classification
tags:
- plan-allowance-model-evidence-e73309
- locus-google-part-a-dating-and-classification
created: '2026-12-02T15:38:43.213179Z'
updated: '2026-12-02T16:36:00.282405Z'
status: review
type: interim
deprecated: false
summary: 'Google Part A verified: 12 tweet-ID decodes confirmed (tracker clock is
  UTC); classification rule (resets unchanged; per-task gains raise; 4x custom-agent
  cut user-measured then reverted 11-30); Gemini app release notes still end 2026.11.19;
  no Neon/Carbon-specific 5x/20x statement'
---

# Interim report: google-part-a-dating-and-classification

**Locus question:** For each Google in-window change (11-10 Carbon Ultra, 11-18 Neon, 11-21 +22%, 11-23 Carbon to Pro + Argon bucket merge + reset, 11-24 Neon -12% quota/task, 11-25 +28% tasks, 11-26..30 custom-agent 4x and revert, 12-01 Argon/3.8 Flash removal + reset), confirm primary URL, UTC date, surface, verbatim, and cut/raise/unchanged/unclassifiable with factor.
**Flavor:** technical (verification + classification rule)

## What the corpus already said

Batch 13 (temp/fetch-batch-13.md) pinned most Google primaries (Mohan X posts, blog.google, Antigravity docs) and the snowflake decodes. The changelog source-analysis [[source-analysis-changelog-google-antigravity-docs]] showed the Antigravity changelog states NO numeric quota, price or credit change in 11-05..12-02, and has no 4x/revert entry. The Wisevoter "Dec 1 3x weekly" claim [[google-triples-antigravity-gemini-quotas-for-paid-plans-wisevoter]] traces to the 2026-05-22 Pichai/Mohan posts [[sundar-pichai-on-x-excited-to-see-what-you-are-building-with-antigravity-we-just]] (out of window).

## What the new sources say (4 fetches used, all archived by archive_page.py)

1. [[gemini-apps-release-updates-improvements-2]] (https://gemini.google/release-notes/?hl=en, fetched 2026-12-02 ~15:35Z; the plain URL was a DUPLICATE_URL of [[gemini-apps-release-updates-improvements]], so I used the `?hl=en` variant). Raw archived, 328,714 bytes. Newest heading is still `## 2026.11.19` (Computer use on Mac), then `2026.11.17`, `2026.10.13` (Argon). There is NO entry for Neon (11-18), Carbon (11-10) or any Gemini-app limit change, even though blog.google says Neon rolled out in the app on 11-18. So the page is an incomplete log: an audited absence, not proof of no change.
2. [[varun-mohan-on-x-resetting-everyones-gemini-and-argon-quota-on-antigravity-lots]] (https://x.com/_mohansolo/status/2118855362518675720): "Resetting everyone's Gemini and Argon quota on Antigravity. Lots of updates this week so want to make sure everyone can build for the weekend. Lots more to come next week!" Decodes to 2026-11-06T23:57:39.510Z.
3. [[varun-mohan-on-x-to-mark-a-week-of-relentless-shipping-were-resetting-everyones]] (https://x.com/_mohansolo/status/2121380918355234957): "To mark a week of relentless shipping, we're resetting everyone's Gemini quota on Antigravity! Go build something amazing with swarms". Decodes to 2026-11-13T23:13:18.944Z.
4. [[varun-mohan-on-x-one-more-thing-in-honor-of-antigravity-turning-1-were-resetting]] (https://x.com/_mohansolo/status/2122836883877347836): "One more thing... In honor of Antigravity turning 1, we're resetting quota for everyone across all models!" Decodes to 2026-11-17T23:38:48.175Z.

Archive caveat: archive_page.py stores raw bytes of a plain HTTP GET (no JS). For x.com these are ~130 KB shells; the tweet text in the notes comes from the crawl4ai render, so the quote is not byte-backed in the raw file.

Also re-read in full from the vault (no new fetch): Mohan posts for 11-21, 11-23 (x2), 11-24, 11-25, 11-26, 12-01; blog.google Carbon (11-10) and Neon (11-18, "Last updated November 23, 2026"); antigravity.google blog Neon (11-18) and "Changes to Antigravity plans" (2026-05-19); antigravity.google/docs/plans and /docs/models; Gemini Apps help 16275805; Google One plans page; Google One Ultra help; 9to5google 11-10, 11-23, 12-01; GitHub #1890 [[bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151]]; Google forum 206231 [[antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent]].

## Snowflake decode (labelled arithmetic, mine)

Formula: ms = (id >> 22) + 1288834974657; UTC = epoch ms. Run with python3 -I.

| tweet id | id>>22 | ms since Unix epoch | UTC | cross-check |
|---|---|---|---|---|
| 2118855362518675720 | 505174484853 | 1794009459510 | 2026-11-06T23:57:39.510Z | agyresets lists "Nov 6, 11:57 PM" |
| 2121380918355234957 | 505776624287 | 1794611598944 | 2026-11-13T23:13:18.944Z | agyresets "11:13 PM" |
| 2122836883877347836 | 506123753518 | 1794958728175 | 2026-11-17T23:38:48.175Z | agyresets "11:38 PM" |
| 2124070033534161407 | 506417759307 | 1795252733964 | 2026-11-21T09:18:53.964Z | 9to5google 11-23 says reset "on Saturday" (11-21 is a Saturday): consistent |
| 2124917777630961911 | 506619877250 | 1795454851907 | 2026-11-23T17:27:31.907Z | "Today will be a big day" teaser, embedded in 9to5google 11-23 |
| 2124960419429458207 | 506630043847 | 1795465018504 | 2026-11-23T20:16:58.504Z | 9to5google article stamped 1:16 pm PT = 21:16Z, after the post: consistent |
| 2124971131312734707 | 506632597759 | 1795467572416 | 2026-11-23T20:59:32.416Z | "One more thing" Argon-bucket post, 42 min after the reset post |
| 2125337132021780867 | 506719859128 | 1795554833785 | 2026-11-24T21:13:53.785Z | |
| 2125641696377712968 | 506792472929 | 1795627447586 | 2026-11-25T17:24:07.586Z | |
| 2125851902009311306 | 506842589857 | 1795677564514 | 2026-11-26T07:19:24.514Z | Thanksgiving (US) is 11-26; post is the night before in US time |
| 2127648858826223888 | 507271017748 | 1796105992405 | 2026-12-01T06:19:52.405Z | 9to5google: "Google on Monday evening reset"; 06:19Z = 22:19 PT Mon 11-30: consistent |
| 2057658091831996593 / 2057656550286885284 | | | 2026-05-22T03:01:33Z / 02:55:25Z | out of window (the real "3x") |

Finding: all 12 decodes reproduce batch 13's values. One correction: batch 13 labelled the agyresets timestamps "Mohan time"; the decode shows they are UTC (23:57, 23:13, 23:38 match exactly). Also the 11-30 "Argon/3.8 Flash leaving" row in batch 13 cites the 12-01T06:19Z post: the post date is 12-01 UTC; the removal took effect 11-30 (9to5google 12-01: "As of November 30 ... no longer have access"). GitHub dates (11-26 open, 11-27 staff, 11-30 revert) are date-only and their timezone is not stated.

## Classification rule applied (proposed, then used everywhere)

Question asked of each change: does it durably change how much of the NAMED model a plan tier buys per window?
- R1 RAISES / CUTS: durable change in standing entitlement, or a provider-stated efficiency ratio, for the named model. Give the stated factor, and say who stated it (provider employee vs user measurement).
- R2 UNCHANGED: a one-off quota reset (refill of the meter to 100%). It does not alter window size or rate; flag "transient grant, <= 1 window" and flag that it moves Part B window boundaries.
- R3 Efficiency gains (+22%, -12% quota/task, +28% tasks): RAISES with the stated factor, labelled as a per-task/throughput claim, not a quota-size change. Because Google's /usage text (as quoted by a user in forum 206231) reads "Quota is consumed proportionally to the cost of the tokens", a cache-hit or harness gain changes tokens-per-task, so it likely leaves dollars-per-1%-of-meter unchanged. That reading is a user-quoted inference, not a Google statement.
- R4 Model additions: RAISES for the added model (access 0 to >0; no factor). Removals of a different model: UNCHANGED for the cell unless the provider says the freed capacity goes to the cell.
- R5 Direction-only: classify "raises/cuts, no factor" ONLY when the provider explicitly says users can use more/less of the named model. Capacity-consolidation language without that is UNCLASSIFIABLE.
- R6 UI, display, ToS, API-price changes: no plan-allowance change; marked "n/a" (API-price changes flagged where API-priced credits or quota weighting could be touched).

## Part A table, Google (in-window, >= 2026-11-05)

Cells: Neon and Carbon on Google AI Pro, Ultra 5x ($99.99), Ultra 20x ($199.99); surfaces Antigravity (app/CLI/IDE) and Gemini app. "Q" = primary quote. Prices and multipliers: no change found in-window (see end).

| # | Date UTC | Provider / plan(s) | Model(s) / surface | Primary URL | One-line verbatim | Class + factor | Corroboration |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-06T23:57:39Z | Google; all Antigravity plans | Gemini + Argon quota, Antigravity | https://x.com/_mohansolo/status/2118855362518675720 | "Resetting everyone's Gemini and Argon quota on Antigravity." | UNCHANGED (R2, one-off reset) | agyresets.com |
| 2 | 2026-11-10 (blog dated Nov 10; 9to5google 8:00 am PT) | Google; AI Ultra (5x and 20x) | Carbon; Antigravity, Gemini app, AI Mode | https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/ | "It is also rolling out to all Google AI Ultra subscribers in Google Antigravity, the Gemini app, and AI Mode in Search." | RAISES (R4: Carbon added on Ultra; no factor). Pro not included at this date. | 9to5google 2026/11/10 "AI Ultra subscribers can now access Carbon in the Gemini app, AI Mode, and Antigravity"; Google One Ultra help (undated) "Gemini app with access to Gemini 4 Carbon" |
| 3 | 2026-11-13T23:13:18Z | Google; all Antigravity | Gemini quota | https://x.com/_mohansolo/status/2121380918355234957 | "we're resetting everyone's Gemini quota on Antigravity!" | UNCHANGED (R2) | agyresets.com |
| 4 | 2026-11-17T23:38:48Z | Google; all Antigravity | all models | https://x.com/_mohansolo/status/2122836883877347836 | "we're resetting quota for everyone across all models!" | UNCHANGED (R2) | agyresets.com, [[google-gives-all-antigravity-users-a-free-quota-reset-for-its-first-birthday]] |
| 5 | 2026-11-18 (blog dated Nov 18) | Google; paid AI Pro, AI Ultra | Neon; Antigravity app/CLI/IDE ext; Gemini app | https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/ ; https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/ | "for paid Google AI Pro and Ultra subscribers in Google Antigravity, and for Pro and Ultra subscribers in the Gemini app" | RAISES (R4: Neon added to Pro, Ultra 5x, Ultra 20x; no factor). Google's only efficiency number is relative to Carbon, not to a quota: "a 32% lower cost per task than Carbon". | Antigravity changelog 11-18 launch card; Google One plans page "Includes Gemini 4 Neon" (Pro) |
| 6 | 2026-11-21T09:18:53Z | Google; all Antigravity plans | Neon, Antigravity | https://x.com/_mohansolo/status/2124070033534161407 | "The caching improvements have increased the amount you can get done in quota by 22%." | RAISES, +22% more done per quota (R3, per-task throughput claim by a Google exec; quota size not stated). Accompanied by a reset (R2). | 9to5google 2026/11/23 |
| 7 | 2026-11-23T20:16:58Z | Google; paid AI Pro (Carbon); all (Hydrogen) | Carbon, Hydrogen; Antigravity | https://x.com/_mohansolo/status/2124960419429458207 | "Paid Pro users will now have access to Carbon and Hydrogen will be available to all users as promised!" | RAISES for Carbon on Pro (R4: access added; no factor). The same post's reset ("Resetting Gemini quotas for everyone on Antigravity") is UNCHANGED (R2). | 9to5google 2026/11/23/antigravity-gemini-4-carbon/; antigravity.google/docs/plans ("Gemini 4 Carbon ... within your shared Gemini quota"); docs/models |
| 8 | 2026-11-23T20:59:32Z | Google; paid AI Pro | Argon/Carbon/Neon bucket; Antigravity | https://x.com/_mohansolo/status/2124971131312734707 | "we're also getting rid of the separate Argon bucket for paid Pro users. The capacity from that is moving to the general Gemini bucket, so you can also just use more Argon, Carbon, and (most importantly) Neon!" | RAISES for Neon and Carbon on Pro, direction-only, no factor (R5 satisfied: "use more ... Neon"). Ultra: not stated, UNCHANGED/not found. | chromegeek 2026-11-24; resetgemini.com |
| 9 | 2026-11-24T21:13:53Z | Google; all Antigravity plans | Neon, AGY harness | https://x.com/_mohansolo/status/2125337132021780867 | "On Neon, it now consumes 12% less quota per task and finishes tasks 17% faster!" | RAISES, 12% less quota per task (R3; per-task claim; "17% faster" is latency, not allowance) | resetgemini.com tracker |
| 10 | 2026-11-25T17:24:07Z | Google; all Antigravity plans | Neon, cache hit rate | https://x.com/_mohansolo/status/2125641696377712968 | "We've increased the cache hit rate for Neon in Antigravity again by another 4.5%. This means you can complete 28% more tasks within quota." / "close to 75%" cumulative in 5 days | RAISES, +28% more tasks (R3; unclear if incremental or cumulative); cumulative "close to 75%" is Mohan's figure | resetgemini.com |
| 11 | first user observation 2026-11-26 (GitHub #1890 opened Nov 26; staff "intentional" Nov 27; server-side start date NOT STATED by Google) | Google; consumer plans via agy CLI (Pro measured in forum 206231; #1890 reporter on "consumer OAuth plan", tier not stated) | Neon via custom agents (`--agent`, plugin agents, their subagents); agy CLI 1.5.17 per reporter | https://github.com/google-antigravity/antigravity-cli/issues/1890 ; https://discuss.ai.google.dev/t/206231 | Staff (yaoshengzhe, Collaborator, Nov 27): "Conversations run by a custom agent ... are billed as custom-agent requests, which draw quota at a higher rate than the default agent. The default agent and built-in agents are unchanged." | CUTS for custom-agent runs only. Factor 4.00x is USER-MEASURED (#1890: "exactly 4.00x"; forum: "Each turn came out at exactly 4.0x"), NOT stated by Google; staff said only "a higher rate". Default agent unchanged. | resetgemini.com; GitHub reactions (613 thumbs-down on staff reply, per page) |
| 12 | 2026-11-26T07:19:24Z | Google; all Antigravity | Gemini quota | https://x.com/_mohansolo/status/2125851902009311306 | "Resetting Gemini quota for all Antigravity users for Thanksgiving!" | UNCHANGED (R2) | agyresets.com |
| 13 | 2026-11-30 (GitHub comment dated Nov 30, time not shown; tracker's ~06:00Z NOT verified) | Google; same scope as #11 | agy custom agents | https://github.com/google-antigravity/antigravity-cli/issues/1890 | Staff (yaoshengzhe, Nov 30): "We have reverted this change, no update required on your end." and "we initially made this change to combat abuse" | RAISES back to baseline: net UNCHANGED vs pre-11-26. Server-side revert (no client release). Revert not in changelog (audited absence). | commits citing the revert (xian0x5a, Nov 30); reporter stai-code Dec 1 "Thanks for rolling back the 4x multiplier" |
| 14 | announced by 2026-11-23 (9to5google, 1:16 pm PT); effective 2026-11-30 | Google; Free, Plus, Pro, Ultra | Argon, 3.8 Flash (and GPT-OSS) removed; Antigravity | https://9to5google.com/2026/12/01/google-antigravity-argon-flash/ ; https://x.com/_mohansolo/status/2127648858826223888 | "Some of the models like Gemini 3.8 Flash and Argon are leaving AGY. This allows us to simplify the options we provide in the model selector and consolidate capacity around the models you love like Neon." | UNCLASSIFIABLE for Neon/Carbon cells (R5: "consolidate capacity" is not an allowance statement; no factor). For Argon itself: model-inclusion cut. | 9to5google 11-23 ("set to leave Antigravity on November 30"), chromegeek, sureno, newsbytes |
| 15 | 2026-12-01T06:19:52Z | Google; all Antigravity | Gemini quota | https://x.com/_mohansolo/status/2127648858826223888 | "Resetting Gemini quota on AGY for all users" | UNCHANGED (R2). No multiplier stated. | 9to5google 12-01 "Google on Monday evening reset the Gemini quota" |
| 16 | 2026-11-30 (app 2.37.0 "yesterday" per 9to5google 12-01) | Google; all | model selector UX | https://antigravity.google/docs/changelog (rendered, not byte-backed) | "highlight any quota with 20% or less remaining" | n/a (R6, UI only) | 9to5google 12-01; newsbytes |
| 17 | 2026-12-01 | Google; API (not consumer plans) | Argon/Carbon API price | 9to5google 2026/11/10: "$2 per million input tokens and $10 per million output tokens until November 30. Afterward, it will cost $4 ... and $20" | | n/a to plan allowance (R6), BUT unresolved: Google says Antigravity quota is "drawn down according to API pricing" (May 19 blog), so a Carbon list-price doubling could change Carbon quota weighting. Google states nothing on this: NOT FOUND. Treat Carbon cell post-12-01 as UNCLASSIFIABLE for that reason. | runtimewire teaser (paywalled) |

Gemini app side (11-05..12-02), all cells: (a) Gemini Apps help 16275805 (fetched 2026-12-02T15:11Z) says "AI Pro 4x higher than standard limits; AI Ultra 5x or 20x higher than AI Pro limits depending on your subscription" and "Your limit refreshes every 5 hours until you reach your weekly limit". Page is undated; whizi.io (secondary) says it re-checked the multiplier rows on 2026-11-26 and "none had changed". No in-window change found. (b) Release notes end at 2026.11.19, with no Neon/Carbon/limits entry (fetched twice). (c) Model-availability facts: Carbon Gemini app = Ultra only from 11-10 (9to5google; chromegeek 11-24: "Google has not said that AI Pro gets Carbon in the Gemini app"); Neon app = Pro and Ultra from 11-18 (blog.google). 9to5google 11-10 also notes "the Gemini app has removed 3.1 Pro with this launch": model removal, not a cell. Classification: Gemini-app allowance for Neon/Carbon: no change found = "UNCHANGED (not found)".

Price/multiplier changes since 11-05: NOT FOUND. Google One plans page (fetched today) lists Pro $19.99, Ultra 5x $99.99, Ultra 20x $199.99; the Ultra price cut ($250 to $200) and the new $100 tier are dated 2026-05-19 (outside window): https://antigravity.google/blog/changes-to-antigravity-plans, https://blog.google/products-and-platforms/products/google-one/google-ai-subscriptions/.

Ultra 5x vs 20x for Neon/Carbon (task 4): Still current as far as documents go. Google statements: "The $100/month Ultra plan has a rate limit of 5X worth of tokens compared to the $20/month Pro plan, and the $200/month Ultra plan has a rate limit of 20X worth of tokens compared to the $20/month Pro plan. This ratio also applies during promotional periods" (antigravity.google/blog/changes-to-antigravity-plans, 2026-05-19); Google I/O blog: "5X higher usage limit in the Gemini app and Google Antigravity than our Pro plan" and "20X higher usage limit" (blog.google ... google-ai-subscriptions, May 2026); Google One Ultra help (undated): "you get 5x or 20x usage quota in Gemini and Google Antigravity compared to the Google AI Pro plan". The shared pool is stated model-agnostic for Gemini models: "combining these into a single rate limit, drawn down according to API pricing" and docs/plans/models "within your shared Gemini quota". No Google statement distinguishes 5x vs 20x per model (Neon vs Carbon); not found. Non-Gemini (Claude) models are on a separate fixed limit. Absolute numerators (dollars, tokens, % per window) for Pro/Ultra: not published; plans page says only "A high, generous quota, refreshed every five hours until the weekly limit". Gemini Enterprise docs ($10/$15 credit per user per month) are a different product.

Efficiency arithmetic (labelled, mine, NOT a source figure): 1.22 (11-21) x 1/0.88 = 1.136 (11-24) x 1.28 (11-25) = 1.774, i.e. +77%; two-factor products: 1.22x1.28 = 1.562; 1.136x1.28 = 1.455. Mohan's "close to 75%" in 5 days is closest to the three-way product, suggesting the three claims were meant as cumulative multiplicative, but this is my inference. Do not apply as a conversion.

## Evidence synthesis

Every in-window Google quota change comes from one channel: Varun Mohan's X account (Antigravity lead), amplified by 9to5google. The Antigravity changelog, plans page and Gemini app release notes are silent on all numeric changes, and Google never published a quota numerator. Dates are solid: all 12 snowflake decodes reproduce, are timezone-consistent with 9to5google's PT stamps, and the agyresets tracker is on UTC. Of the 17 rows, 5 are one-off resets, 4 are efficiency claims (3 stated by Mohan with numbers, plus the 32% Neon-vs-Carbon "cost per task" in the launch post), 3 are model-access changes, 1 is a pooling change, and 1 is the 4x cut-and-revert.

Two points matter for ValueRank. First, only three changes touch a Neon or Carbon standing entitlement with provider-stated sizes: +22%, -12% quota/task, +28% tasks, all Neon, all per-task claims, all in 11-21..11-25, and all moving in the user's favour. Their cumulative effect cannot be inferred as a dollar change per meter-percent: if quota is "proportional to the cost of the tokens", they lower tokens per task, not dollars per percent. Any Part B figure for Neon dated before 11-25 and any after sits on a different tokens-per-task basis. Second, the 4x custom-agent cut is the only quota-RATE change with a factor, but the factor is user-measured and Google confirmed only direction ("a higher rate") and then reverted. It applies to custom-agent runs, not default-agent runs, so it should not be applied to a plan cell as a whole.

A tension in the evidence: Google's Mohan says the 11-23..11-25 changes raised Neon usage by about 75%, yet forum users on paid Pro (e.g. threads 205982, 206181) report Pro Neon quota "about 3.6x smaller since 26 Nov". These are Part B, but they show Google's stated raises and observed meter burn can diverge, probably because the 4x custom-agent charge (11-26..11-30) and hidden background-safety-monitor draws (#1886, user-reported, unconfirmed) were hitting at the same time. Part A cannot reconcile that; it only records what Google said.

## Committed position

Classification rule: a change counts as RAISES or CUTS only when it durably alters how much of the named model a tier buys per window, either in a provider-stated efficiency ratio or in explicit "you can use more/less of model X" language; one-off resets are UNCHANGED (flagged as transient grants that shift Part B window boundaries); model additions are RAISES (no factor); capacity-consolidation language without an allowance statement is UNCLASSIFIABLE. Applied to the Google cells, the verdicts are: Neon on Pro/Ultra 5x/Ultra 20x: 11-18 launch = RAISES (access added); 11-21 = RAISES +22% more done per quota (Mohan); 11-23 Pro only = RAISES, direction-only (Argon bucket merged into the general Gemini bucket); 11-24 = RAISES, 12% less quota per task (Mohan); 11-25 = RAISES, 28% more tasks (Mohan; cumulative "close to 75%"); 11-26..11-30 custom agents = CUTS 4.00x (user-measured, scope custom agents only) then reverted, so net UNCHANGED; 11-30/12-01 Argon/3.8 Flash removal = UNCLASSIFIABLE for Neon; all six resets (11-06, 11-13, 11-17, 11-23, 11-26, 12-01, plus the 11-21 reset) = UNCHANGED. Carbon: Ultra access 11-10 = RAISES (access added); Pro access 11-23 = RAISES (access added, no factor); Carbon quota weighting after the 12-01 API price doubling = UNCLASSIFIABLE (not found). Ultra 5x/20x relative to Pro is a plan-level, model-agnostic ratio over a shared Gemini pool (Google, 2026-05-19, still on the Ultra help page); no Neon- or Carbon-specific multiplier exists in Google documents. The Gemini app side shows no change in-window (Pro 4x standard, Ultra 5x/20x Pro), but the release notes are not a complete log. Load-bearing reason: Google's only in-window quantitative statements are three Neon throughput claims and one unquantified pooling change, all via X posts, so "raises" is well supported in direction and badly supported in dollar terms.

- **Position:** In 2026-11-05..12-02 Google raised Neon throughput per quota (+22%, -12% quota/task, +28% tasks; all stated by Mohan, all per-task claims), added Carbon to Pro with an unquantified pooling raise, briefly cut custom-agent runs 4.00x (user-measured, reverted 11-30), and otherwise did only one-off resets; no plan price, tier multiplier or published numerator changed.
- **Confidence:** high (>80%) on dates and verbatims; medium (50-80%) on the classifications of #8, #14 and #17; low (30-50%) on whether the efficiency claims change dollars-per-meter-percent.
- **Boundary conditions:** Holds for individual consumer plans (Pro, Ultra 5x, Ultra 20x) in Antigravity and the Gemini app, not Gemini Enterprise/Workspace. The 4x applies only to custom-agent conversations (agy `--agent`, plugin agents, subagents). Resets are all-users, Gemini models (the 11-17 one all models).
- **What would change this position:** a Google primary (docs or staff) stating a quota size or per-model weighting for Pro/Ultra (it would make the efficiency claims convertible, and Carbon's weighting after 12-01 classifiable); a later-dated Google statement that the 4x factor was never reverted or applied to default agents; a Gemini-app release note or help-page diff dated in-window showing a limit change; evidence that the 12-01 Argon/Flash removal came with a cut or raise to the Neon bucket; a Times of India or X primary for the Wisevoter "Dec 1 3x" claim (not found; the only 3x primaries are 2026-05-22).
- **Evidence weight:** 12 of 12 snowflake decodes consistent with independent cross-checks (agyresets UTC, 9to5google PT stamps); 11 Mohan X posts (Google exec, primary) plus 4 Google web primaries (blog.google x2, antigravity.google blog/docs); 1 GitHub staff reply pair for 4x (date-only); changelog and Gemini app release notes silent (audited absence); 5 secondary outlets (9to5google, chromegeek, resetgemini, whizi, newsbytes) corroborate but add no numbers.

## Open questions

- Server-side start time of the custom-agent 4x and the time-of-day of the 11-30 revert: not found (GitHub shows date only; tracker's ~06:00Z unverified).
- Whether Carbon's plan-meter weight doubled on 12-01 when API price rose from $2/$10 to $4/$20 per million tokens: not found.
- Whether the Argon-bucket capacity move on 11-23 applied to Ultra: not stated.
- Whether "28% more tasks" on 11-25 is incremental to the 22% and 12% claims or cumulative.
- Google forum announcement text for Neon ("so your quota goes further", per enjoy.dev) was not opened directly.
- Gemini app Neon/Carbon limits: no in-app numeric limit anywhere; Gemini app usage panel (Settings > Usage Limits) is only observable by users.

## Sources

1. [[gemini-apps-release-updates-improvements-2]] Gemini release notes, fetched 12-02 (archived)
2. [[varun-mohan-on-x-resetting-everyones-gemini-and-argon-quota-on-antigravity-lots]] Mohan 11-06
3. [[varun-mohan-on-x-to-mark-a-week-of-relentless-shipping-were-resetting-everyones]] Mohan 11-13
4. [[varun-mohan-on-x-one-more-thing-in-honor-of-antigravity-turning-1-were-resetting]] Mohan 11-17
5. [[varun-mohan-on-x-reset-everyones-gemini-quota-on-antigravity-the-caching-improve]] Mohan 11-21 (+22%)
6. [[varun-mohan-on-x-resetting-gemini-quotas-for-everyone-on-antigravity-because-wer]] Mohan 11-23
7. [[varun-mohan-on-x-one-more-thing-as-part-of-this-change-were-also-getting-rid-of]] Mohan 11-23 Argon bucket
8. [[varun-mohan-on-x-weve-optimized-the-agy-harness-even-more-in-the-new-release-on]] Mohan 11-24 (-12%)
9. [[varun-mohan-on-x-weve-increased-the-cache-hit-rate-for-neon-in-antigravity-again]] Mohan 11-25 (+28%)
10. [[varun-mohan-on-x-resetting-gemini-quota-for-all-antigravity-users-for-thanksgivi]] Mohan 11-26
11. [[varun-mohan-on-x-resetting-gemini-quota-on-agy-for-all-users-some-of-the-models]] Mohan 12-01
12. [[bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151]] GitHub #1890
13. [[antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent]] Google forum 206231
14. [[gemini-4-carbon-is-now-available]] blog.google 11-10
15. [[introducing-gemini-4-neon]] blog.google 11-18
16. [[gemini-4-neon-in-google-antigravity-google-antigravity-blog]] antigravity.google blog 11-18
17. [[changes-to-antigravity-plans-google-antigravity-blog]] 2026-05-19 (5X/20X)
18. [[plans-google-antigravity-docs-2]] and [[choose-a-model-google-antigravity-docs-2]] docs
19. [[gemini-apps-limits-feature-availability-gemini-apps-help]] Gemini Apps help
20. [[use-google-ai-ultra-benefits-google-one-help]], [[google-ai-plans-with-cloud-storage-google-one]], [[google-ai-subscription-updates-from-google-io-2026]]
21. [[gemini-4-carbon-is-now-available-in-google-antigravity-for-ai-pro]], [[google-antigravity-quota-reset-as-gemini-4-argon-38-flash-leave]], [[gemini-4-carbon-rolling-out-to-gemini-app-for-ai-ultra-argon-remains]] (9to5google)
22. [[argon-and-38-flash-leave-antigravity-chrome-geek]], [[gemini-4-carbon-comes-to-antigravity-for-ai-pro-users-chrome-geek]], [[google-ai-ultra-limits-what-5x-and-20x-really-give-you]], [[gemini-4-limits-carbon-hydrogen-neon-and-argon-by-plan]] (secondary)
23. [[source-analysis-changelog-google-antigravity-docs]], [[google-triples-antigravity-gemini-quotas-for-paid-plans-wisevoter]], [[sundar-pichai-on-x-excited-to-see-what-you-are-building-with-antigravity-we-just]]
