# Plan allowances for GPT-6.2 Sol/Astra, Gemini 4 Neon/Carbon and Muse Ember (stage 3, Silver Bullet Deep Research, deep mode)

Report date 2026-12-02. Report window for user reports: 2026-10-02 to 2026-12-02. Plan-term window: since 2026-11-05.

## Executive Summary

This stage verified the four known reports and searched for second observers across Reddit (Arctic Shift mirror), Hacker News, Bluesky, X (fxtwitter), the Google AI developer forum, the OpenAI developer community, GitHub and trackers. Every figure below is quoted from its source; any arithmetic is labelled as ours.

GPT-6.2 Sol on ChatGPT Plus is the best-covered cell: IndividualPlus2011 [1][2], FinalEditor5344 [3], Tenriffa [9], egomarker [2], AI Coding Daily [37] and (plan unstated) sukazu [1] all tie the Plus meter to API dollars or tokens. They agree that the launch-week value was near $11.75 per five hours and that it fell after OpenAI's 2026-11-26 billing fix, which OpenAI said makes limits arrive 25% faster on Sol and 40% faster on Astra [10]. Post-fix values cluster near $8-$10 per five hours, with one observer's spread up to $13.33. GPT-6.2 Astra on Plus has three sources that agree closely: IndividualPlus2011 $5.80 per 5h [2], daichiyukine $5.55-$5.88 per full 5h window [43], and AI Coding Daily's weekly meter readings [37]. Pro 100 has only AI Coding Daily's coarse whole-percent readings; Pro 200 has one ambiguous token report; Pro 500 has none.

Gemini 4 Neon on Google AI Pro has Kevin13 [28][29] and AI Coding Daily [37] (plus aggregators). Ultra 5x has Pawel Huryn [26][27] (verified: 25.8x, about $2,580 a month, self-flagged as likely low) and Zydr114 [33], with soupslurprdev [41] naming no model. Ultra 20x has ferghost1 on GitHub [35], whose page could not be archived. Gemini 4 Carbon on Ultra 20x still has only ubelai [6]; Carbon on Ultra 5x has only Yiji_Kong's 3.00x ratio [31]; Carbon on Pro has Jane_FK [30] and Jiarong_Van [32]. No Muse Ember report was found.

Plan-term changes in the window: OpenAI's billing correction (cut), the coming shared ChatGPT/Codex allowance (cannot classify), Antigravity's Carbon-to-Pro expansion and 22% caching gain (raise), a custom-agent 4x quota rate (cut) reverted on 2026-11-30, and Muse Ember added to all Muse Code plans.

## Introduction

The question, cells and evidence rules come from the brief (`../brief.md`). Allowances are treated as effort-invariant. A report is eligible only when it ties a plan meter (five-hour, weekly, monthly, or hitting the limit) to API-priced dollars or token counts for one named model on one named plan tier; reports failing a condition are listed with a flag rather than dropped. Search-cli was unavailable, so retrieval used host search and public JSON endpoints (see Methodology).

## Main Analysis

### Part A: plan terms and changes since 2026-11-05

| Date | Provider | Plan(s) | Model(s) | Change (verbatim quote) | Effect | Source |
|---|---|---|---|---|---|---|
| 2026-11-09 | Meta | Muse Code all | Muse Ember | "Muse Ember is now available in all Muse Code subscription plans" | Raises (model added); no factor | [40] |
| 2026-11-10 | Google | Ultra 5x, Ultra 20x | Carbon | "Starting today, Google AI Ultra subscribers can build with Gemini 4 Carbon in the Antigravity App" | Raises (model added) | [18] |
| 2026-11-17 | OpenAI | Plus, Pro | Sol, Astra | Codex pricing page estimates Plus local messages per 5h: "GPT-6.2 Astra 6-50 ... GPT-6.2 Sol 17-180"; "Pro plans currently have no five-hour limit." | Provider numerator (message estimate); model added | [11] |
| current page | OpenAI | Pro 200 | Sol | "On Pro 200, Ultrafast is available only for GPT-6.2 Sol in Codex, using your existing plan limits." Included Ultrafast usage "stays at 6x" | Metering rule (speed multiplier 6x) | [12][11] |
| 2026-11-18 | Google | Pro, Ultra 5x, Ultra 20x | Neon | "Starting today, Gemini 4 Neon is rolling out across paid Google AI Pro and Google AI Ultra subscribers" | Raises (model added) | [17][20] |
| about 2026-11-21 (per 9to5Google, "Saturday") | Google | Antigravity, all paid | Gemini models | caching improvements that "increased the amount you can get done in quota by 22%" (with a quota reset) | Raises, 22% (Google statement via secondary) | [24] |
| 2026-11-23 | Google | Pro | Carbon | paid AI Pro users "now have access to Carbon" after previously requiring AI Ultra; Wokey: "Pro's separate Argon quota was merged into the shared Gemini quota" | Raises (model added); metering change (shared pool) | [24][15][36] |
| 2026-11-24/25 | OpenAI | Plus, Pro (Codex) | Sol, Astra | First email: "some GPT-6.2 Astra and Sol requests in Codex used less of the allowance than intended" (user transcription) | Notice of cut | [8] |
| 2026-11-24 | OpenAI | Business | all | "Eligible ChatGPT Business users who received the November 24, 2026, banked reset have seven days" | One-time reset; unchanged terms | [14] |
| 2026-11-25 | Google | Antigravity | Neon | "This means you can complete 28% more tasks within quota."; "increased Neon usage on the subscription by close to 75%" (staff X post) | Raises, 28% / ~75% (staff claim; harness and caching, not limit) | [25] |
| 2026-11-26 | OpenAI | Go, Plus, Pro, Business | Sol, Astra | "you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on Sol." Plus "one banked reset" | Cuts: Astra 40% faster, Sol 25% faster | [10][8] |
| about 2026-11-27/28 to 2026-11-30 | Google | Pro, Ultra (Antigravity CLI and app, custom agents) | Gemini models | Engineer on GitHub #1890 (quoted): "This is intentional, not a regression." Kevin13 measured $0.30 vs $1.20 per 1% weekly; reverted: "On Nov 30 the Antigravity team posted on #1890 that they've reverted the change" | Cut 4x for custom-agent routes, then reverted (unchanged after 11-30) | [29][7] |
| 2026-11-30 | Google | all consumer | Argon, 3.8 Flash | "Gemini 4 Argon and 3.8 Flash are set to leave Antigravity on November 30." | Model removal (not a cell model) | [24] |
| 2026-12-01 | Google | API rate (quota is drawn at API pricing) | Carbon | Gemini API Carbon Standard "$4.00 ... $20.00 ... $0.20" (launch price was $2/$10, per [6][31]) | Cannot classify: if quota is drawn at list price the same tokens cost twice the quota; no Google statement on quota | [23][19] |
| December 2026 (announced early November) | OpenAI | Plus, Pro, Business | all | "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex"; "A small group of users may see the usage changes before December" | Cannot classify (shared meter; no numbers) | [13] |
| standing rule | Google | Pro, Ultra 5x, Ultra 20x | Gemini models | "a single rate limit, drawn down according to API pricing"; "$100/month Ultra plan has a rate limit of 5X worth of tokens ... $200/month Ultra plan has a rate limit of 20X" (2026-05-19) | Metering rule (context, before window) | [19][21][22] |
| standing rule | Meta | Everyday to Maximum | Ember and others | "Send 10-50 prompts every 5 hours"; Maximum "80x more usage than the Everyday Usage plan"; "a five-hour allowance and a weekly allowance" | Provider numerator; unchanged in window (no change found) | [38] |

Context before the window: OpenAI's Pro tiers page says "Pro 100 and Pro 500 now include twice their previous Work and Codex allowance" [12]; third parties date this to 2026-10-29 (not verified on an OpenAI page). API rates: GPT-6.2 Sol $2 / $0.10 / $10 and Astra $8 / $0.40 / $40 per million input, cached input and output tokens [11]; Gemini 4 Neon $3.00 / $15.00 / $0.15 [23]; Muse Ember $0.10 / $0.50 / $0.004 up to 200K input [39].

### Part B: end-user reports, GPT-6.2 Sol and Astra

| # | Observer | Plan | Model | Date | Window | Quoted figures | Effort / entrypoint | URL | Flags |
|---|---|---|---|---|---|---|---|---|---|
| S1 | IndividualPlus2011 | Plus | GPT-6.2 Sol | 2026-11-24 | 5h | "At launch, Sol 6.2 had a $11.75 allowance per 5-hour window ... decreased to $9.75" | not stated; Codex | [1] | Method self-described ("I count tokens and their API cost equivalent"); title says 17%, body 15% |
| S2 | IndividualPlus2011 | Plus | GPT-6.2 Sol | 2026-11-26 | 5h | "reduced from $11.75 to $9.40 (-17%) to $7.80 (another -17%) per 5-hour window" | not stated | [2] | Same observer as S1 (not independent); $9.40 conflicts with S1's $9.75 |
| S3 | FinalEditor5344 | Plus | GPT-6.2 Sol | 2026-11-27 (runs launch week and Nov 26-27) | weekly | "a week of Plus covered about $71 of 6.2 Sol work at launch and about $53 now" | medium; Codex | [3] | Two runs before, two after; whole-percent rounding |
| S4 | egomarker | Plus (five accounts) | Sol implied by thread | 2026-11-26 (2 days) | 5h | "The lowest i got for 5hr is $9.23 and the highest is $13.33." | not stated | [2] | Model not named in the comment |
| S5 | sukazu | not stated | GPT-6.2 Sol | 2026-11-24 (reading "thursday", 2026-11-19) | implied 5h | "ended up at 11.70 for sol 6.2" | not stated | [1] | Plan tier not stated; unit implied |
| S6 | Tenriffa | Plus | GPT-6.2 Sol | 2026-11-29 (logs 2026-11-28 08:12 to 11-29 10:20 UTC) | 5h (about three windows) | "2.02 million uncached input tokens", "178.36 million cached input tokens", "Approximately 342,000 output tokens"; windows "100.5%" and "98.2%", third exhausted | medium, Standard speed; Codex Desktop | [9] | Token span and windows do not align exactly; tokens not priced by the observer |
| S7 | AI Coding Daily | Plus ($20) | GPT-6.2 Sol | page last update 2026-11-27 ("5 days ago"; prior run "14 days ago") | 5h and weekly | Low "31% ... 5% ... $2.61"; Medium "48% ... 8% ... $4.12"; High "64% ... 10% ... $5.78" | Low/Medium/High; Codex | [37] | Controlled benchmark site, not an individual user; whole-percent meters |
| S8 | AppropriateRanger401 | Plus | not stated (6.2 Sol and Astra discussed) | 2026-11-29 | weekly | "worth ~$190" before; "the current $110" | not stated; several machines | [4] | Model not stated / possibly mixed |
| S9 | egomarker | Plus | not stated | 2026-11-30 | 5h and weekly | "$12 per 15% of weekly limit (5hr). Which is like $80 per week." | - | [4] | Model not stated; described as "always" |
| A1 | IndividualPlus2011 | Plus | GPT-6.2 Astra | 2026-11-26 | 5h | "Astra is only $5.80 per 5 hours." | not stated | [2] | No method detail in this post |
| A1b | daichiyukine | Plus | GPT-6.2 Astra | 2026-11-30 (edited) | 5h (two full windows) and weekly extrapolated | "Run 1: $5.88 * Run 2: $5.55 * Average 5-hour allowance: $5.72 * Weekly allowance (extrapolated): $36.89"; one 5h window "approximately 15–16% of the weekly allowance" | medium; Codex | [43] | Tokens priced by the observer (via Codex) at standard short-context rates; weekly is extrapolated |
| A2 | AI Coding Daily | Plus ($20) | GPT-6.2 Astra | about 2026-11-27 | 5h and weekly | Medium "120% 20% ... $7.26"; High "225% 35% ... $13.07" | Medium/High | [37] | Benchmark site; 5h value over 100% spans resets |
| A3 | AI Coding Daily | Pro 100 ($100) | GPT-6.2 Astra | about 2026-11-18 ("14 days ago"), before the fix | weekly | Medium "2% ... $9.58"; High "3% ... $14.36" | Medium/High | [37] | Benchmark site; 2-3 whole percents (wide rounding); pre-correction |
| A4 | areasofsimplex | "$200 plan" but "I use an enterprise subscription" | GPT-6.2 Astra (max) | 2026-11-28 | weekly | "about 87 agent-hours (Astra 6.2, about 1.35B tokens)" on 11-21; "5 agent-hours of Astra 6.2 max used 18%" | max | [5] | Plan tier ambiguous (Pro 200 vs enterprise); token count approximate |

Not eligible (no dollars or tokens tied to the meter): AI Coding Daily's Pro 100 Sol rows ("<1%" or "1%") [37]; percentage-only posts (for example Hacker News user revolvingthrow, Astra High "ate 92% of my 5hr usage on $20 plan", not archived).

### Part B: end-user reports, Gemini 4 Neon and Carbon

| # | Observer | Plan | Model | Date | Window | Quoted figures | Effort / entrypoint | URL | Flags |
|---|---|---|---|---|---|---|---|---|---|
| N1 | Pawel Huryn | Ultra 5x ($99.99) | Gemini 4 Neon | 2026-11-20 (measured Nov 19-20; rates read Nov 18) | monthly (from weekly 1% ticks) | "Google AI Ultra ($99.99): 25.8x on Gemini 4 Neon"; chart "25.3–26.3×", "≈ $2,580 of API usage a month", "Likely 28–41×: the CLI's token counts read 10–38% low" | default settings; Antigravity CLI | [26][27] | Self-flagged undercount; month extrapolated ("Assumes the whole week is usable") |
| N2 | Zydr114 | Ultra 5x | Gemini 4 Neon (Extra) | 2026-11-19 | weekly | "consumed ~15% of my weekly Ultra 5x quota"; "~17.5M uncached input" in 50 min | Extra; desktop app | [33] | Cache-read and output totals not stated; cache-eviction incident |
| N3 | soupslurprdev | Ultra 5x | "Gemini pool" (model not named) | 2026-11-24 | weekly | "$565/wk, ~24× Gemini pool" | - | [41] | Model not stated |
| N4 | ferghost1 | Ultra 20x | gemini-4-neon (high, xhigh) | 2026-12-01 | 5h and weekly | weekly "4.37% used", 5h "6.13% used"; total "2,008,841" uncached, "20,315,182" cache read, "285,546" output | high/xhigh; agy 1.5.20 | [35] | Page not archived (GitHub blocked); read via WebFetch; issue author williamnie (plan unstated, Neon + Hydrogen mixed) excluded |
| N5 | Kevin13 | Pro (paid student) | Gemini 4 Neon (High) | 2026-11-27 to 2026-11-30 | weekly and 5h | default agent "$0.562", weekly "0.469%", 5h "1.87%"; after revert "$1.20 of usage per 1% of the weekly limit"; custom agent "~$20 used 72% of my weekly" | High; Antigravity CLI | [28][29] | First reading inside the custom-agent 4x period (since reverted) |
| N6 | AI Coding Daily | Pro ($20) | Gemini 4 Neon | about 2026-11-26 ("6 days ago") | 5h and weekly | Medium "34% 8% ... $11.68"; High "64% 16% ... $19.10"; Xhigh "92% 21% ... $33.03" | Medium/High/Xhigh | [37] | Benchmark site |
| N7 | Wokey | Pro; Ultra ($199.99 inferred) | Gemini models (mixed) | page current at 2026-12-02 | weekly and 5h | "AI Pro · per week≈ $92", "per 5 hours≈ $24"; "Ultra · per week≈ $1,300" | gateway accounts | [36] | Aggregator; commercial; mixed models; Ultra tier inferred from size |
| N8 | AdamHoltererer (mypriors) | Pro / Ultra 5x / Ultra 20x | Gemini 4 Neon | 2026-11-23 | monthly multiple | "21x $20 Pro 24x $100 Ultra 5x 48x $200 Ultra 20x"; "Neon preliminary" | - | [41][42] | Aggregator ("priors"); preliminary; method not published |
| N9 | crwddy | not stated | Gemini 4 Neon (High) | 2026-11-22 | 5h and weekly | "48.7M uncached input, 39.6M cache read"; "the 5-hour quota plus ~58% of the weekly quota gone in about 3 hours" | High; desktop app | [34] | Plan tier not stated |
| C1 | ubelai | Ultra 20x | Gemini 4 Carbon (Low) | 2026-11-11 | 5h | pure Carbon delta "+0.28242%" of 5h; "@ `$2 / $10 / $0.10` (Launch): $0.58"; observer's bucket model "`$600` 5h capacity" | Low; desktop | [6] | Single observer for the cell; bucket size is the observer's derivation |
| C2 | ubelai | Ultra 20x | Carbon + Flash (Proof 1); Carbon + Argon + Flash (Proof 3) | 2026-11-11 | 5h; weekly | "$12.24 burned" vs "5.78% burned"; "$392.20 / $2,400" vs "47.99% burned" | Low and mixed | [6] | Mixed models |
| C3 | Yiji_Kong | Ultra 5x ($100) | Gemini 4 Carbon (High) | 2026-11-13 | 5h and weekly | "Gemini 4 Carbon (High) 3.00x" of published API price relative to Flash/Hydrogen | High | [31] | Ratio only (no dollar allowance) |
| C4 | Jane_FK | Pro | gemini-4-carbon | 2026-11-26 | weekly | "approximately 14 million tokens", "less than $12", "~27%" | app | [30] | Price basis and token split not stated |
| C5 | Jiarong_Van | Pro | Neon then Carbon on Nov 28 | 2026-11-28 | weekly | "~$43.5–$45.7" weekly cap implied | desktop app | [32] | Mixed models within the day; observer-derived cap |

### Part B: Muse Ember

No report found. Huryn's chart has "Muse Code High Usage $15/mo Muse Spark 1.3 · Muse Code 9.3×", measured Oct 1, which is another model and predates Ember's 2026-11-09 launch [27][40].

### Labelled arithmetic (ours, from quoted figures only)

- S7 Sol Plus per 5h: $2.61/0.31 = $8.42; $4.12/0.48 = $8.58; $5.78/0.64 = $9.03. Earlier run: $2.66/0.23 = $11.57; $4.37/0.39 = $11.21; $6.01/0.50 = $12.02. Weekly now: $52.2, $51.5, $57.8.
- S1/S2 to weekly using the observer's own "One 5-hour window is 1/6 of a weekly one": $11.75 x 6 = $70.50; $7.80 x 6 = $46.80 (compare S3 $71 and $53).
- S6 at Sol API rates: 2.02M x $2 + 178.36M x $0.10 + 0.342M x $10 = $25.30 over roughly three windows, about $8.4 per window.
- A2 Astra Plus weekly: $7.26/0.20 = $36.3; $13.07/0.35 = $37.3 (compare A1b's own $36.89 and A1 $5.80 x 6 = $34.80). A3 Astra Pro 100 weekly: $9.58/0.02 = $479; $14.36/0.03 = $479.
- N1: 25.8 x $99.99 = $2,579.74 a month; 25.3x-26.3x gives $2,529.75-$2,629.74.
- N2 lower bound (uncached input only, Neon $3/M): 17.5M x $3 = $52.50 for ~15%, so at least $350 a week.
- N4 at Neon API rates: $6.03 + $3.05 + $4.28 = $13.36; /0.0613 = $217.9 per 5h; /0.0437 = $305.7 per week.
- N5: $0.562/0.0187 = $30.05 per 5h; $0.562/0.00469 = $119.8 per week.
- N6: 5h $34.35, $29.84, $35.90; weekly $146.0, $119.4, $157.3.
- N8: 21 x $19.99 = $419.79; 24 x $99.99 = $2,399.76; 48 x $199.99 = $9,599.52 a month.
- C1: $0.58/0.0028242 = $205.4 per 5h at launch price; C2: $12.24/0.0578 = $211.8 per 5h; $392.20/0.4799 = $817.3 per week. These reproduce the caller's "$204-$212 per 5h" (we get $205.4-$211.8) and "$816/week" (we get $817.3).
- C4: < $12/0.27 = < $44.4 per week. C5 recomputed: $17.02-$17.75 / 0.4074 = $41.8-$43.6 per week.

## Synthesis

Verification of the known reports:
- IndividualPlus2011 (Plus, Sol, $9.75 per 5h, 2026-11-24): verified verbatim [1]. His 2026-11-26 post restates the step as $9.40 and adds $7.80 [2]; the two figures conflict.
- Pawel Huryn (Ultra 5x, Neon, ~$2,580/month, undercount): verified on the X post and its chart [26][27]; "$2,580" is printed on the chart, and the undercount flag reads "Likely 28–41×".
- ubelai (Ultra 20x, Carbon, $204-$212 per 5h, $816/week): the post does not print these numbers; they are reproducible as arithmetic from its quoted figures ($205.4-$211.8; $817.3) [6]. The weekly figure mixes Carbon with Argon and Flash.
- Yiji_Kong (Carbon at 3.00x Argon): the post says "Gemini 4 Carbon (High) 3.00x" relative to Flash (1.00x) with Argon also 3.00x [31]; so Carbon equals Argon, both 3x Flash per published dollar. The caller's wording "3.00x Argon" is a misreading.

Second observers found: Sol Plus (FinalEditor5344, Tenriffa, egomarker, AI Coding Daily, sukazu); Astra Plus (daichiyukine, AI Coding Daily); Neon Pro (AI Coding Daily, Wokey aggregator); Neon Ultra 5x (Zydr114, soupslurprdev without model, Holtererer aggregator); Neon Ultra 20x (ferghost1, aggregators); Carbon Pro (two, both flagged). None for Carbon Ultra 20x, Carbon Ultra 5x (dollar terms), Sol/Astra Pro 200/500, or Muse Ember.

Per-cell verdicts (independent eligible = named model, named tier, meter tied to dollars/tokens, not aggregator, not mixed):
- Sol x Plus: 5 independent eligible observers (IndividualPlus2011; FinalEditor5344; Tenriffa; AI Coding Daily, flagged benchmark site; egomarker, flagged model implied), plus three flagged (sukazu, tier not stated; AppropriateRanger401 and egomarker's weekly remark, model not stated). Values: launch week $11.75 per 5h [1], 11.70 [1], about $71 a week [3]; after 2026-11-26 $9.40 then $7.80 per 5h [2], $9.23-$13.33 per 5h [2], about $53 a week [3], and ACD meter readings of $2.61/31%, $4.12/48%, $5.78/64% of a 5h window [37].
- Sol x Pro 100 / Pro 200 / Pro 500: 0 eligible.
- Astra x Plus: 3 (IndividualPlus2011 $5.80 per 5h [2]; daichiyukine $5.88 and $5.55 per 5h, $36.89 weekly extrapolated [43]; AI Coding Daily $7.26 at 20% and $13.07 at 35% of weekly [37]).
- Astra x Pro 100: 1 (AI Coding Daily, pre-fix, coarse). Astra x Pro 200: 1 flagged (areasofsimplex, tier ambiguous, tokens). Astra x Pro 500: 0.
- Neon x Pro: 2 (Kevin13; AI Coding Daily) plus aggregators. Neon x Ultra 5x: 2 (Huryn; Zydr114 partial) plus soupslurprdev (model not named). Neon x Ultra 20x: 1 (ferghost1, not archived).
- Carbon x Pro: 2 flagged (Jane_FK; Jiarong_Van mixed). Carbon x Ultra 5x: 0 in dollars (Yiji_Kong ratio only). Carbon x Ultra 20x: 1 (ubelai).
- Ember x Everyday/High/Power/Maximum: 0.

## Counterevidence Register

- OpenAI says 6.2 should "still see these go further in usage compared to 6 Astra and 6.1 Sol" [10]; FinalEditor5344 measured 6.2 Sol fitting 6-9% fewer tasks than 6.1 [3].
- Wokey says Carbon is "charged at its full $4 / $20" [36], against the 3x-launch-price readings of Yiji_Kong and ubelai [31][6].
- ferghost1's Ultra 20x weekly value (~$306, arithmetic) is far below Wokey's ~$1,300 [35][36].

## Claims-Evidence Table

See `claims.jsonl` (47 claims, each linked to evidence ids in `evidence.jsonl`) and `validation/verify_claim_support.log`.

## Limitations

- reddit.com returned HTTP 403; Reddit content comes from the Arctic Shift mirror, which may hold the version captured at ingest (IndividualPlus2011's continuously edited table [1] shows only its 2026-10-28 version, without 6.2 rows).
- Arctic Shift full-text search repeatedly timed out; we fell back to paged listings of r/google_antigravity, r/AntigravityGoogle, r/MetaAI, r/MuseCode, r/MetaMuse, r/ChatGPTPro, r/GeminiAI and r/codex (listing ranges in Methodology), plus author and thread fetches. Comment-level search was incomplete.
- GitHub (issues and API) was blocked by the session's repository policy; issue #2086 was read through WebFetch and is not archived byte-exact. LINUX DO returned 403 (Cloudflare) and was not attempted further. V2EX produced no relevant thread through web search. Zhihu and YouTube were not reached.
- OpenAI's emails were not reached directly; their content comes from user transcriptions [8].
- Two chart images are manual transcriptions (archived as images).

## Recommendations

- Treat Sol x Plus as the only cell with multiple independent post-change reports; split its partition at 2026-11-26 (OpenAI change) because launch-week readings (~$11.75) predate the correction.
- Treat Neon x Ultra 5x (Huryn, Zydr114) and Neon x Pro (Kevin13, AI Coding Daily) as candidate pairs pending the owner's concordance test; note Kevin13's first figure sits in the custom-agent 4x period.
- Keep Carbon cells and Sol/Astra Pro cells on API fallback unless stage 4 finds second observers; Muse Ember remains unsupported.

## Bibliography

[1] IndividualPlus2011: PSA: Allowance for Sol has been lowered by 17% (r/codex, 2026-11-24). https://www.reddit.com/r/codex/comments/1y4fuap/psa_allowance_for_sol_has_been_lowered_by_17/
[2] IndividualPlus2011: PSA: After the second email, allowance has been decreased even further (r/codex, 2026-11-26). https://www.reddit.com/r/codex/comments/1y62rne/psa_after_the_second_email_allowance_has_been/
[3] FinalEditor5344: GPT-6.2 Sol's usage advantage over 6.1 was the billing error (r/codex, 2026-11-27). https://www.reddit.com/r/codex/comments/1y753sp/gpt62_sols_usage_advantage_over_61_was_the/
[4] AppropriateRanger401: That discounting bug fix hit Codex usage harder than expected (r/codex, 2026-11-29). https://www.reddit.com/r/codex/comments/1y8njch/that_discounting_bug_fix_hit_codex_usage_harder/
[5] areasofsimplex: The email is incorrect. Now 6.2 Astra uses 3 times as much usage (r/codex, 2026-11-28). https://www.reddit.com/r/codex/comments/1y77vza/the_email_is_incorrect_now_62_astra_uses_3_times/
[6] ubelai: Measured: Gemini 4 Carbon shipped with the exact same 3x token burn bug (r/google_antigravity, 2026-11-11). https://www.reddit.com/r/google_antigravity/comments/1xt8owo/measured_gemini_4_carbon_shipped_with_the_exact/
[7] BarryChou2009: After Antigravity 1.5.17, non-default routes burn your Gemini subscription usage 4x faster (r/google_antigravity, 2026-11-29). https://www.reddit.com/r/google_antigravity/comments/1y8g1al/after_antigravity_1517_nondefault_routes_burn/
[8] OpenAI Developer Community: Codex used less of your allowance than intended. https://community.openai.com/t/codex-used-less-of-your-allowance-than-intended/1420514
[9] Tenriffa: Codex quota consumption since Nov 26: a documented analysis of 761 model calls on Plus. https://community.openai.com/t/codex-quota-consumption-since-nov-26-a-documented-analysis-of-761-model-calls-on-plus/1422616
[10] Tibo Sottiaux (OpenAI) on X, 2026-11-26. https://x.com/thsottiaux/status/2125784147889393806
[11] OpenAI: Codex pricing. https://developers.openai.com/codex/pricing
[12] OpenAI Help Center: About ChatGPT Pro tiers. https://help.openai.com/en/articles/9793128-about-chatgpt-pro-plans
[13] OpenAI Help Center: Understanding ChatGPT and Codex usage limits. https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits
[14] OpenAI Help Center: Using Codex with your ChatGPT plan. https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
[15] Google Antigravity: Pricing. https://antigravity.google/pricing
[16] Google Antigravity docs: Plans. https://antigravity.google/docs/plans
[17] Antigravity blog: Gemini 4 Neon in Google Antigravity (2026-11-18). https://antigravity.google/blog/gemini-4-neon-in-google-antigravity
[18] Antigravity blog: Gemini 4 Carbon and /swarm (2026-11-10). https://antigravity.google/blog/gemini-4-carbon-in-google-antigravity
[19] Antigravity blog: Changes to Antigravity plans (2026-05-19). https://antigravity.google/blog/changes-to-antigravity-plans
[20] Google Antigravity docs: Changelog. https://antigravity.google/docs/changelog
[21] Google One Help: Use Google AI Ultra benefits. https://support.google.com/googleone/answer/16286513?hl=en
[22] Google AI plans. https://gemini.google/subscriptions/?hl=en
[23] Gemini Developer API pricing. https://ai.google.dev/gemini-api/docs/pricing
[24] 9to5Google: Gemini 4 Carbon is now available in Google Antigravity for AI Pro (2026-11-23). https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/
[25] Varun Mohan (Google) on X, 2026-11-25. https://x.com/_mohansolo/status/2125641696377712968
[26] Pawel Huryn on X, 2026-11-20. https://x.com/PawelHuryn/status/2123650574373605874
[27] Pawel Huryn chart image, 2026-11-20. https://pbs.twimg.com/media/HXi48LLXcAAlzcM.jpg?name=orig
[28] Kevin13: Google AI Pro (paid student plan): Antigravity Gemini 4 Neon quota. https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982
[29] Kevin13: Antigravity CLI custom agents use 4x the Gemini quota. https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231
[30] Jane_FK: Google AI Pro: gemini-4-carbon 14M tokens consumed ~27% of weekly quota. https://discuss.ai.google.dev/t/google-ai-pro-gemini-4-carbon-14m-tokens-consumed-27-of-weekly-quota-api-equivalent-12-abnormal-metering/205746
[31] Yiji_Kong: Gemini 4 Argon draws Antigravity quota at 3x Gemini 3.8 Flash per published dollar. https://discuss.ai.google.dev/t/gemini-4-argon-draws-antigravity-quota-at-3x-gemini-3-8-flash-per-published-dollar-clean-a-b-same-bucket/196351
[32] Jiarong_Van: Disproportionate weekly quota drain on KV cache reads (Google AI Pro). https://discuss.ai.google.dev/t/quota-bug-regression-disproportionate-weekly-quota-drain-on-kv-cache-reads-cache-read-tokens-in-antigravity-google-ai-pro-local-telemetry-evidence-nov-25-28-2026/206490
[33] Zydr114: Severe server-side implicit cache eviction on Gemini 4 Neon. https://discuss.ai.google.dev/t/bug-report-severe-server-side-implicit-cache-eviction-on-gemini-4-neon-64-5-miss-rate-at-400k-500k-context-95-redundant-uncached-input/202481
[34] crwddy: Gemini 4 Neon High cache misses still burn quota after Nov 21 fix. https://discuss.ai.google.dev/t/gemini-4-neon-high-cache-misses-on-unchanged-prefix-still-burn-quota-after-nov-21-fix-data-from-nov-22/203824
[35] GitHub google-antigravity/antigravity-cli issue #2086 (comment by ferghost1). https://github.com/google-antigravity/antigravity-cli/issues/2086
[36] Wokey: Antigravity limits, measured. https://wokey.ai/antigravity-limits
[37] AI Coding Daily: subscription usage. https://aicodingdaily.com/subscription-usage
[38] Meta Model API docs: Muse Code subscriptions. https://dev.meta.ai/docs/muse-code/subscriptions
[39] Meta Model API docs: Pricing and rate limits. https://dev.meta.ai/docs/pricing-rate-limits
[40] Meta developer blog: Start building with Muse Ember (2026-11-09). https://dev.meta.ai/resources/blog/build-with-muse-ember
[41] AdamHoltererer on X, 2026-11-23 (with reply by soupslurprdev). https://x.com/AdamHoltererer/status/2124931049327083971
[42] AdamHoltererer chart image, 2026-11-23. https://pbs.twimg.com/media/HX1Fho9W0AAUupK.jpg?name=orig
[43] daichiyukine: Codex Plus: 5-hour vs weekly usage limits (r/codex, 2026-11-30). https://www.reddit.com/r/codex/comments/1y9cp9c/codex_plus_5hour_vs_weekly_usage_limits/

## Methodology

Silver Bullet `silver-deep-research`, mode `deep`, research type `default`, nine phases (DR-SCOPE to DR-PACKAGE) with two critique cycles (`critique.md`). search-cli unavailable; fallback recorded in `run_manifest.json`. Retrieval: WebSearch (standard and extended, about 20 queries), WebFetch (2 pages), curl against Arctic Shift (author sweeps of IndividualPlus2011, ubelai and Yiji_Kong; thread fetches of 12 threads; keyword searches in r/codex; paged listings of r/google_antigravity and r/AntigravityGoogle from 2026-11-16, r/MetaAI, r/MuseCode and r/MetaMuse from 2026-11-09, r/ChatGPTPro, r/GeminiAI and r/codex from 2026-11-23), HN Algolia (6 queries), Bluesky public search (9 queries), fxtwitter (8 posts and conversations), Discourse search.json on discuss.ai.google.dev (17 queries, 22 topics read) and community.openai.com (7 queries, 2 topics read). Every page relied on is saved under `archive/` with `archive/MANIFEST.tsv`. Claim verification: `claims.jsonl` linked to `evidence.jsonl`; `verify_claim_support.py` results in `validation/`.

## Report Metadata

- Stage: 3 of 4 (O222 ladder); workflow WF-SILVER-DEEP-RESEARCH, FS-SILVER_DEEP_RESEARCH, AF-DECIDE
- Generated: 2026-12-02 (UTC)
- Sources registered: 43; evidence rows: 103; claims: 47
- Output directory: /home/user/valuerank/research/2026-12-02-plan-allowances/stage3
