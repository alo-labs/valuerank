# Fetch batch 8 report (Antigravity / Gemini plan guides, trackers)

Fetcher: step 2. Dates are as stated by each page. Archive status is from archive_page.py output (MANIFEST.tsv is the authority). Quotes verbatim.

## Archive caveat
All github.com and api.github.com URLs returned HTTP 403 to the plain GET archiver (NOT_ARCHIVED, 378-byte error body kept). The text was nevertheless obtained by hyperresearch fetch (crawl4ai). So GitHub claims below rest on the vault note body only, with no byte-exact archive. Archived byte-exact (plain GET, no JS execution, so JS-rendered content may differ from the note text): gemini-reset.org, belreos x2, orcarouter, enjoy.dev x2, whizi, resetgemini x2, note.com, antigravity.google x3, x.com status page.

## Per-URL

### 1. https://gemini-reset.org/antigravity-quota-reset
- note: antigravity-quota-reset-gemini-limits-and-history | archive ARCHIVED (200, 21281 B) | date: page current as of Dec 2026 (calendar shows December 2026) | aggregator/tracker, logs @_mohansolo X posts.
- Part A event log (Google-side quota events, all cite X posts by @_mohansolo, Antigravity lead; Google blog not cited):
  - 2026-11-06 23:57 UTC Reset, Gemini + Argon, all users. https://x.com/_mohansolo/status/2118855362518675720 . "Gemini and Argon quotas reset for everyone on Antigravity after a week of updates." Classification: one-time refill (cannot classify as plan cut/raise).
  - 2026-11-13 23:13 UTC Reset, Gemini models. https://x.com/_mohansolo/status/2121380918355234957 . "Everyone's Gemini quota on Antigravity was reset to mark a week of releases." (tracker paraphrase)
  - 2026-11-17 23:38 UTC Reset, all models (Antigravity anniversary). https://x.com/_mohansolo/status/2122836883877347836
  - 2026-11-20 18:38 UTC Notice: "A cache pool change on Neon was rolling out and burning quota faster; a reset was promised once it finished." https://x.com/_mohansolo/status/2123848516581892181 (tracker paraphrase)
  - 2026-11-21 09:18 UTC Reset. "The caching change raised how much you can get done per quota by 22%." https://x.com/_mohansolo/status/2124070033534161407 . Classification: raises, stated factor 22% (tasks per quota, vendor self-report).
  - 2026-11-23 20:16 UTC Reset. "paid Pro users get Carbon, and Hydrogen opens to all users." https://x.com/_mohansolo/status/2124960419429458207 . Classification: raises what Pro buys (adds Carbon; Pro). No numeric factor.
  - 2026-11-26 ~07:10 UTC observed unannounced reset (tracker's own account; no post).
  - Resets before Nov 5 (Oct 16, Sep 15, Sep 3, May 25, May 21 "Rate limits for Gemini models tripled on all paid tiers") are outside the Part A window; May 21 listed for context.
- Does not itself show Dec 1 reset (resetgemini.com does).
- Part B: none.

### 2. https://github.com/rhymesofrivia/antigravity-token-usage-tracker
- note: github-rhymesofriviaantigravity-token-usage-tracker-zero-dependency-cross-platfo | NOT_ARCHIVED (403) | latest commit Nov 30, 2026 (v1.3.0).
- Tool (agy-tokens). Reads local transcripts; `--quota` calls `agy --print /usage --output-format json`. README "Example Output" is a SAMPLE (span 2026-09-07 -> 2026-11-29, gemini-4-neon-high row 6,262,710 new tokens), no tier, no meter %. NOT a user report (ineligible: illustrative/sample, tier unstated, no % tied to $).
- Pricing.json example: `"gemini-4-neon-high": { "input": 1.25, "cache_read": 0.3125, "output": 10.0 }` - these are the tool's placeholder rates, DO NOT match Google's $3/$15 Neon API price (flag: do not use).
- Issues: API fetch via hyperresearch returned JUNK_CONTENT (empty); could not list issues. Not found.

### 3. https://github.com/yuhuan-dev/antigravity-usage-monitor
- note: github-yuhuan-devantigravity-usage-monitor-real-time-google-antigravity-monitor | NOT_ARCHIVED (403) | v1.5.8 Nov 29, 2026 | 910 stars.
- Issues list fetched via api.github.com (note id `issues`, NOT archived, 403 to plain GET; first 30 issues, #69 to #98, Nov 28 to Dec 2). All are feature/bug/PR items. Only quota-relevant: #95 (display reset time), #83 "fix(quota): 修正配额归因、双窗口历史和胶囊显示", #74 (even-pace marker), #92 (statusline: "仅存在周限池如 Argon/Carbon" i.e. Argon/Carbon exist only as weekly-limit pools in some snapshots). #98 body has one `gemini-4-carbon-medium` call: "总输出 750 个 token，其中 65 个是推理 token" (speed/TPS, no quota). No user measurement of tier + meter % against $/tokens. Part B: none eligible.

### 4. https://belreos.com/tools/antigravity
- note: google-antigravity-review-2026-gemini-4-neon-quota-pricing | ARCHIVED (200, 80329 B) | published Nov 28, 2026 | review/aggregator.
- Part A: "Antigravity's lead said that caching and changes to the agent software deliver about 75% more Neon usage on the same subscription." (2026-11-26, vendor self-report; primary = https://x.com/_mohansolo/status/2125641696377712968, which I fetched: "In the last 5 days, we've effectively increased Neon usage on the subscription by close to 75% through caching and harness improvements!" Nov 25 2026 17:24 UTC per resetgemini). Classification: raises, stated factor ~75% (Neon, subscription, all plans unspecified).
- Also: T3 Code posted 2026-11-26 that Google asked it to remove Antigravity usage-limit reporting (ToS) - third-party claim only.
- Part B candidates (second-hand X reports, NOT opened; belreos names handles only, no URLs):
  - @Seikojinsama: "used 96% of the weekly quota in a day and a half" (one project, Neon + Hydrogen mixed, Google AI Pro per belreos; ~2026-11-26). Flags: AGGREGATOR-relayed, mixed models, no $/tokens. INELIGIBLE (no $/token, mixed, URL not opened).
  - @Reclyo: "a single window between refreshes ate 25 to 35% of the weekly limit" (Pro, ~Nov 26). Flags: aggregator-relayed, no $/tokens. INELIGIBLE.
  - @srikanthvaluri, @francogp, @ben_petro_x, @EsionZhu, @Petrichorf3: anecdotes, no figures.
  - @CHYchenhongyu 44.2% in a day - that is Cursor, not in scope.
  Leads: find original X posts for @Seikojinsama and @Reclyo (X search needed; not done: batch closed to new searches).
- Belreos states: "Neither Google's pricing page nor its plans documentation gives a number for any plan."

### 5. https://www.orcarouter.ai/blog/gemini-4-neon-ai-pro-vs-ultra
- note: gemini-4-neon-is-on-the-1999-google-ai-pro-plan-not-ultra | ARCHIVED (200, 269368 B) | read-date Nov 21, 2026 | vendor blog (LLM router, commercial interest) / aggregator.
- Part A claims, state as of 2026-11-21 (pre Nov 23 change): Pro has Neon, no Carbon; Ultra has Carbon. Google One quoted: Plus "access to our Hydrogen model"; Pro "access to our Gemini 4 Neon model"; Ultra "higher access to Gemini 4 Neon in Google Antigravity and Google AI Studio". CONFLICT: orcarouter says Plus is $9.99 and Ultra 20x price "not published"; enjoy.dev (Dec 1) says Plus $4.99 and Ultra 20x $199.99. Treat orcarouter price claims as unreliable; verify on Google One.
- Antigravity context: "Context window: Up to 512K tokens." Also "$80 is what 5.33 million output tokens or 26.7 million input tokens cost on gemini-4-neon" - orcarouter's own arithmetic ($80 gap / $15 or $3 per M), DERIVED, not a measured allowance.
- Part B: @kimmonismus X post 2026-11-20 23:27 UTC "Yes, Gemini 4 Neon is that good. I subscribed to Ultra tier." (1,216 likes) - no meter, no figure. INELIGIBLE.
- Prices for the other gateway models listed on page (GPT-6.2 Astra $8/$40, Sol $2/$10 per 1M, listed 2026-11-17 on OrcaRouter): lead for API-fallback cost cross-check, aggregator.

### 6. https://enjoy.dev/blog/gemini-4-neon/
- note: gemini-4-neon-is-now-antigravitys-default-on-pro-and-ultra-who-gets-it-and-the-c | ARCHIVED (200, 51590 B) | dated Nov 18 2026, updated Nov 19, checked Nov 19 | vendor blog (Enjoy sells agent client) / aggregator, but quotes Google primaries with links.
- Part A: 2026-11-18 Neon launched in Antigravity (default for new conversations) on paid Pro, Ultra, Enterprise; Gemini app Pro/Ultra. Quote: "Neon at High has 'about 32% lower cost per task than Carbon, so your quota goes further.'" Google primary: https://antigravity.google/blog/gemini-4-neon-in-google-antigravity ; forum https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301 (already in vault, backlink added); models https://antigravity.google/docs/models . Classification: raises/leaves unchanged (new model; "32% lower cost per task" is a Google claim, factor 0.68 per task vs Carbon).
- Quote: Gemini app limits page https://support.google.com/gemini/answer/16275805 "compute-based", Pro "4x higher than standard limits".
- API prices (Google AI Studio pricing, via enjoy): Neon $3 in / $15 out / $0.15 cached; Carbon and Argon $2/$10 through Nov 30, $4/$20 from Dec 1. Google's $ credits: Nov 13 post https://blog.google/innovation-and-ai/technology/developers-tools/google-cloud-credits-gdp-ai-studio/ ("a $5 minimum prepayment").
- "What Google hasn't said": "How much Antigravity quota or Gemini app usage a Neon turn takes, beside Carbon and Hydrogen." Audited absence as of Nov 19.
- Forum reports (Google AI Ultra subscribers): "Thinking level is unsupported: THINKING_LEVEL_XHIGH" error on Neon Extra. No quota figures.

### 7. https://enjoy.dev/blog/google-ai-pro-vs-ultra-antigravity/
- note: google-ai-pro-vs-ultra-for-antigravity-in-2026-which-plan-to-buy-and-when-enjoy | ARCHIVED (200, 70656 B) | dated Nov 8, updated Dec 1, 2026, prices "checked December 1, 2026" | vendor blog, careful quoting; 5,275 words (medium-long).
- Part A events (all Google-primary-linked):
  - 2026-11-23 Carbon on paid Pro. Quote (models page): "Gemini 4 Carbon is included on paid Google AI Pro plans (and trials with eligible premium devices), Google AI Ultra, and Gemini Enterprise within the shared Gemini quota." Cites https://x.com/_mohansolo/status/2124960419429458207 and 9to5Google https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/ . Classification: RAISES what Pro buys (Carbon added; no factor). Applies Gemini 4 Carbon, Google AI Pro. Gemini APP still Ultra-only for Carbon per enjoy (support.google.com/gemini/answer/18648722).
  - 2026-11-30 Argon, Gemini 3.8 Flash, Claude 4.6, GPT-OSS-120b removed from personal plans ("Will be removed on November 30, 2026" in web.archive.org/web/20261130143914/https://antigravity.google/docs/models/). Classification: cuts model menu (Argon off Pro); not Neon/Carbon.
  - 2026-12-01 Carbon/Argon API price doubled $2/$10 -> $4/$20 per M (Google AI Studio pricing). Matters for API-fallback cost of Carbon: factor 2x.
  - 2026-11-13 Google AI Plus lost Pro models in Gemini app (9to5Google https://9to5google.com/2026/10/14/gemini-ai-plus-loses-pro-november/); Cloud credits claim move (blog.google link above).
  - Plan prices (checked Dec 1): Pro $19.99/mo or $199.99/yr; Ultra 5x $99.99; Ultra 20x $199.99; Plus $4.99.
- Provider-published multiples (primary https://antigravity.google/blog/changes-to-antigravity-plans, May 19 2026, FETCHED): "The $100/month Ultra plan has a rate limit of 5X worth of tokens compared to the $20/month Pro plan, and the $200/month Ultra plan has a rate limit of 20X worth of tokens compared to the $20/month Pro plan." and "a single rate limit, drawn down according to API pricing". Plans doc 2026-12-02 does NOT repeat multiples.
- Enjoy's arithmetic (derived, labelled as theirs): Ultra 5x "five times the price for five times the tokens"; 20x "20 times for ten times the price".
- Google publishes no Antigravity quota size ("none of the pages we read gives a credit's price in dollars or says how many credits a request uses"). Audited absence.
- Part B: none (no user measurements).

### 8. https://whizi.io/resources/google-ai-ultra-limits/
- note: google-ai-ultra-limits-what-5x-and-20x-really-give-you | ARCHIVED (200, 188514 B) | table compiled Oct 25 2026, re-checked Nov 26 2026, "Updated November 2026" | commercial competitor (sells Gemini by message) / aggregator.
- Gemini APP (not Antigravity) numerators: Pro "4x standard", Ultra $99.99 "5x AI Pro (20x standard)", Ultra $199.99 "20x AI Pro (80x standard)". Quote of Google's limits page: "5x or 20x higher than AI Pro limits depending on your subscription"; "Your limit refreshes every 5 hours until you reach your weekly limit." Whizi's $5.00/$5.00/$2.50 "price per standard allowance" is whizi's own DERIVED arithmetic.
- Google moved Gemini app to compute limits 2026-05-17 (https://support.google.com/gemini/answer/17004136); Ultra price cut to $199.99 and $99.99 tier added 2026-05-19.
- Antigravity row: Pro "Entry rate limits", Ultra 5x "Higher rate limits", 20x "Highest rate limits" (Google One plan table https://one.google.com/about/google-ai-plans/). Whizi says top Gemini app model on Pro is Neon, Ultra gets Carbon "Ultra only" (app).
- No change after Nov 5 found on this page. Part B: none. Mentions Google dev forum April 2026 thread (outside window).

### 9. https://resetgemini.com/antigravity-quota/
- note: google-antigravity-quota-reset-2026-5h-weekly-limits | ARCHIVED (200, 86422 B) | live page, "Sources checked Dec 2, 2026" | tracker/aggregator, but links GitHub primaries.
- Part A log (cites X/GitHub primaries):
  - 2026-12-01 06:19 UTC full reset, all plans. https://x.com/_mohansolo/status/2127648858826223888 . "Resetting Gemini quota on AGY for all users. Some of the models like Gemini 3.8 Flash and Argon are leaving AGY. This allows us to simplify the options we provide in the model selector and consolidate capacity around the models you love like Neon." Classification: cuts model menu (Argon, 3.8 Flash); one-time refill; no factor.
  - 2026-11-30 06:00 UTC 4x custom-agent multiplier rolled back. https://github.com/google-antigravity/antigravity-cli/issues/1890#issuecomment-7270213103 . Quote (@yaoshengzhe, Google collaborator): "we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end." Classification: custom-agent burn 4.00x introduced in agy 1.5.17 (Nov 26 or earlier), reverted Nov 30 -> raises (restores) for custom-agent users; default agent unchanged. Applies Gemini models (Neon measured), all plans.
  - 2026-11-27 21:40 UTC Google collaborator: "This is intentional, not a regression. Conversations run by a custom agent ... are billed as custom-agent requests, which draw quota at a higher rate than the default agent."
  - 2026-11-26 07:19 UTC Thanksgiving reset. https://x.com/_mohansolo/status/2125851902009311306
  - 2026-11-25 17:24 UTC "We've increased the cache hit rate for Neon in Antigravity again by another 4.5%. This means you can complete 28% more tasks within quota. In the last 5 days, we've effectively increased Neon usage on the subscription by close to 75%" https://x.com/_mohansolo/status/2125641696377712968 (FETCHED, note varun-mohan-on-x-...). Raises: 28% / ~75%.
  - 2026-11-24 21:13 UTC "On Neon, it now consumes 12% less quota per task and finishes tasks 17% faster!" https://x.com/_mohansolo/status/2125337132021780867 (not fetched). Raises: 12% less quota per task.
  - 2026-11-23 20:16 UTC reset + Carbon to Pro (above).
- Meter mechanics: "Each model group (Gemini models, and Claude and GPT models) has two meters: a five-hour limit and a weekly limit." "Google does not publish the size of either limit."
- Part B (first-person measured, reproduced by tracker from GitHub; primary fetched, see below): @mascarenhas, issue #1890.

### 10. https://note.com/s_kashiwakura/n/ne0f7a2bf6d8f
- note: gemini-4-carbonが使えないultraと提供条件を確認シンタロウ非エンジニアのai実測 | ARCHIVED (200, 309504 B) | published 2026年11月11日 21:10 JST | blog, secondary. Author @s_kashiwakura.
- Original: 「一般ユーザー向けの対象は Ultra」「Pro・Plus の提供は今回の案内に無し」 Translation (mine): "Target for general users is Ultra"; "Pro and Plus availability is not in this announcement."
- Original quote of Google JP: 「また、すべての Google AI Ultra ユーザーの皆さまにも、Google Antigravity、Gemini アプリ、および Google 検索の AI モードにて順次展開していきます。」 Translation: "We will also roll out progressively to all Google AI Ultra users in Google Antigravity, the Gemini app and Google Search AI Mode." Source: https://blog.google/intl/ja-jp/company-news/technology/gemini-4-carbon/ ; English https://deepmind.google/blog/gemini-4-carbon-is-now-available/ ; first limited release (Fairwind Program) 2026-10-29 JST https://deepmind.google/blog/gemini-4-carbon-our-next-frontier-model/ . Carbon API paid release Nov 10-11.
- Pre-Nov-23 snapshot only; superseded for Antigravity Pro by Nov 23. Part B: none (no usage figures).

## Chased primaries (Phase 2): 8 fetched
1. https://github.com/google-antigravity/antigravity-cli/issues/1890 (note bug-agy-acp-agent-custom-agent-consumes-4x-gemini-quota-per-token-in-1517-vs-151) | NOT_ARCHIVED (403), text from crawl | opened 2026-11-26, closed Nov 27, reverted Nov 30.
2. https://github.com/google-antigravity/antigravity-cli/issues/1886 (note bug-agy-cli-when-the-background-safety-pre-check-hits-http-429-every-tool-call-i) | NOT_ARCHIVED (403) | opened 2026-11-26. 11,591 words incl. comments (not fully read; first ~90 lines only).
3. https://antigravity.google/docs/plans (note plans-google-antigravity-docs-2) | ARCHIVED 200 133505 B | fetched 2026-12-02.
4. https://belreos.com/blog/gemini-neon-vs-claude-opus-vs-codex-usage-limits (note claude-codex-and-gemini-4-neon-usage-limits-compared-belreos) | ARCHIVED 200 82239 B | read 2026-11-26, published ~Nov 27.
5. https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301 | already in vault (duplicate; backlink added; not archived by me).
6. https://resetgemini.com/gemini-4-limits/ (note gemini-4-limits-carbon-hydrogen-neon-and-argon-by-plan) | ARCHIVED 200 55406 B | Updated Nov 28, 2026.
7. https://antigravity.google/blog/changes-to-antigravity-plans (note changes-to-antigravity-plans-google-antigravity-blog) | ARCHIVED 200 177813 B | May 19, 2026.
8. https://antigravity.google/docs/models (note choose-a-model-google-antigravity-docs-2) | ARCHIVED 200 209123 B | fetched 2026-12-02.
9. (9th, X page) https://x.com/_mohansolo/status/2125641696377712968 (note varun-mohan-on-x-weve-increased-the-cache-hit-rate-for-neon-in-antigravity-again) | ARCHIVED 200 136212 B (plain GET raw; tweet text from crawl). Slightly over cap of 8 because #5 was a duplicate that cost no fetch.
Also: api.github.com issues JSON for yuhuan-dev (note `issues`) fetched; rhymesofrivia returned JUNK_CONTENT (empty). Both NOT_ARCHIVED (403 to plain GET).

### Google primary: https://antigravity.google/docs/plans (2026-12-02)
- Verbatim: "A high, generous quota, refreshed every five hours until the weekly limit is reached"; "Access to frontier Gemini models-including Gemini 4 Neon, Gemini 4 Carbon, and Gemini 4 Hydrogen-within your shared Gemini quota, plus paid-tier third-party models"; Ultra "The highest, most generous quota, refreshed every five hours" and "The highest weekly rate limits"; "Users on Google AI Pro or Ultra plans can use purchased AI credits ... AI credits are consumed at standard Gemini Enterprise consumption pricing." "Usage limits for this service are subject to modification." No numeric quota, no 5x/20x multiples on this page. Pro trial: "A lower quota entitlement and a more limited set of models". No dates on page.
### Google primary: https://antigravity.google/docs/models (2026-12-02)
- Selector shows Neon and Carbon "Available with paid Google AI Pro plans or on trial with eligible premium devices." Neon thinking levels Medium/High/Extra; Carbon Medium/High. Meters shown: "Gemini Models Weekly Limit Remaining 100% / Five Hour Limit Remaining 100%; Claude models ...". Orchestrator custom planner/executor selection on Pro and Ultra only.

## Part B candidate table

| # | Observer | URL (opened?) | Tier | Model | Report date | Window | Figures (verbatim) | Effort | Entrypoint | Flags | Eligible? |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | @mascarenhas (GitHub) | https://github.com/google-antigravity/antigravity-cli/issues/1890 (opened via crawl; NOT byte-archived) | NOT STATED ("consumer OAuth plan, Gemini Models") | Gemini 4 Neon (single model) | 2026-11-26 (opened) | Weekly and five-hour pp deltas per single run; no window start/end | "~$6.00 API-equivalent per weekly percentage point on Gemini 4 Neon" (default agent); table: 1.5.16 default agent run1 12,007 in / 2,868 out tokens, $0.079041, weekly 0.013173 pp, 5h 0.052696 pp, "$6.0004" per weekly pp; run2 12,009/2,741, $0.077142, 0.012857 pp, 0.051421 pp, $6.0001; 1.5.17 run1 12,001/3,317, $0.085758, 0.014293 pp, 0.057173 pp, $5.9999; run2 12,003/3,014, $0.081219, 0.013536 pp, 0.054145 pp, $6.0001. Custom agent 1.5.16: 740/2,441 tokens, $0.038835, 0.006470 pp weekly, 0.025886 pp 5h, $6.0022 per pp. Custom agent 1.5.17: 737/3,066, $0.048201, 0.032133 pp, 0.128532 pp, $1.5001 (4.001x). Pricing basis "$3/M uncached input, $15/M output; 0 cached tokens". | XHigh ("Gemini 4 Neon (XHigh)") | Headless `agy acp` stdio client, Antigravity CLI 1.5.16 / 1.5.17, Linux | TIER UNSTATED (blocking for the plan-tier requirement). Measured (not ratio-derived): pp read from `agy -p "/usage" --output-format json` remaining_fraction; $ derived by applying API list price to token counts in local conversation DB, i.e. $ is computed by reporter. Very small deltas (0.006-0.014 pp), so precision limited by `/usage` resolution. | INELIGIBLE as stated for tier cell; strongest Neon $/pp datapoint; could become eligible if reporter states tier. Note Google says 1x default after Nov 30 revert; default agent 1.5.16/1.5.17 identical. |
| 2 | issue #1886 reporter (handle not captured in note; GitHub) | https://github.com/google-antigravity/antigravity-cli/issues/1886 (opened via crawl) | NOT STATED | NOT STATED (Gemini quota; monitor calls) | 2026-11-26 | One incident 18:49-20:00 local; 5h and weekly | "`/usage` fell 36 points in 5-hour quota and 9 points in weekly quota ... about 2.6 times the normal rate per token (1.007% per million weighted tokens, against 0.381% before)"; "after adding the character volume ... about 0.365% per million" | not stated | CLI agy 1.5.17 macOS, many concurrent sessions, `--dangerously-skip-permissions` | tier and model unstated; "weighted tokens" is reporter's unit; incident with hidden monitor billing. | INELIGIBLE |
| 3 | @stai-code (GitHub comment on #1890) | same URL | NOT STATED ("Desktop IDE v44.9.1") | not stated, mixed | 2026-12-01 | 2026-11-26 to 2026-11-30 weekly | "608.28M tokens / 3,137 requests recorded in that window even at a 91.2% cache hit rate" and "my weekly quota ... was already heavily drained" | n/a | Desktop IDE | no % figure, no tier, no model. | INELIGIBLE |
| 4 | @lolmatikx, @Pgooone (GitHub comments on #1890) | same URL | NOT STATED | not stated | 2026-11-26/27 | 5-hour | "5-hour Usage limits drained in 45 minutes Vs 4-5 hours before"; "drained in 10 minutes" | n/a | CLI | no $/tokens, no tier. | INELIGIBLE |
| 5 | @erikdemarco (GitHub comment) | same URL | Ultra (tier size 5x/20x not stated) | not stated | 2026-11-30 | n/a | "gemini response in ultra subscription feels so fast" | | | qualitative. | INELIGIBLE |
| 6 | @Seikojinsama, @Reclyo (X) | NOT opened; relayed by belreos (aggregator) | Pro (per belreos) | Neon + Hydrogen mixed (Seikojinsama) | ~2026-11-26 | weekly / "single window" | "96% of the weekly quota in a day and a half"; "25 to 35% of the weekly limit" | | | aggregator-relayed, mixed, no $/tokens. | INELIGIBLE |
| 7 | @kimmonismus (X) | NOT opened; relayed by orcarouter | Ultra (stated) | Neon | 2026-11-20 | none | none | | | no figures. | INELIGIBLE |
| 8 | rhymesofrivia README sample | github.com/rhymesofrivia/antigravity-token-usage-tracker | none | gemini-4-neon-high | built from 2026-11-29 data | all-time | 6,262,710 new tokens | | CLI | sample output; no tier, no meter %. | INELIGIBLE |

Eligible Part B reports for Neon/Carbon with a named tier in this batch: 0. Closest: #1890 (tier missing).
Not found in this batch: any report tying a Pro, Ultra 5x or Ultra 20x meter % to $/tokens for Carbon; any Reddit/HN/forum report with first-person figures (HN/Reddit threads on the 10-45 minute drain are mentioned by resetgemini but no URLs given); any GPT-6.2 or Muse Ember data (out of batch scope).

## Cross-cell leads for OpenAI (from belreos comparison, read 2026-11-26)
- "On Plus, OpenAI's pricing page estimates 17 to 180 GPT-6.2 Sol messages per five-hour window, against 6 to 50 for GPT-6.2 Astra. The page says these are not fixed limits and that weekly limits may also apply." Pricing pages: https://learn.chatgpt.com/docs/pricing (cited by enjoy.dev), help.openai.com/en/articles/6950777-what-is-chatgpt-plus.
- "OpenAI's help page says Plus, Pro and Business allowances will be shared across ChatGPT and Codex, measured in tokens, with Instant chat excluded" starting December; "A small group of users may see the change before December."
- X user posted an email attributed to OpenAI: some "GPT-6.2 Astra and Sol requests in Codex had used less allowance than intended" and users may hit limit sooner; unconfirmed, user-posted.
- Belreos says "Codex Pro currently has none [five-hour limit]" and "Pro $100, $200, $500".
- Artificial Analysis cost per task (via enjoy.dev, 2026-11-19): GPT-6.2 Astra max $4.00/task, Neon xhigh $6.44, Carbon high $7.76.
- OrcaRouter lists GPT-6.2 Sol $2.00/$10.00 and Astra $8.00/$40.00 per 1M tokens (2026-11-17) - third-party router, check vs OpenAI API pricing.

## Unfetched leads (cap reached)
- https://x.com/_mohansolo/status/2127648858826223888 (Dec 1 reset, models leaving), /2125337132021780867 (Nov 24: "12% less quota per task"), /2124960419429458207 (Nov 23, Carbon to Pro), /2124070033534161407 (Nov 21, 22%), /2123848516581892181 (Nov 20), /2125851902009311306 (Nov 26 reset). X pages fetched fine with crawl (one test) so these are cheap.
- https://antigravity.google/blog/gemini-4-neon-in-google-antigravity ("32% lower cost per task than Carbon")
- https://antigravity.google/docs/changelog (v2.37.0 Nov 30), https://antigravity.google/pricing
- https://9to5google.com/2026/11/23/antigravity-gemini-4-carbon/
- https://github.com/google-antigravity/antigravity-cli/issues/1886 remaining comments (11.6k words), #1660, #1823, #1759; issues list with label comp:billing/quota in google-antigravity/antigravity-cli (best place for first-person $/pp measurements) - https://github.com/google-antigravity/antigravity-cli/issues?q=label%3A%22comp%3Abilling%2Fquota%22
- https://resetgemini.com/resets/ (full policy log), https://resetgemini.com/app-limits/
- https://x.com/AnxKhn/status/2127112418094641219 and https://labs.anaskhan.me/open-letter/ (open letter on quota change, Nov 29)
- Hacker News / Reddit threads on the 10-45 minute drain (URLs not given by tracker).
- https://support.google.com/gemini/answer/16275805 , https://one.google.com/about/google-ai-plans/ , https://aistudio.google.com/docs/pricing , https://support.google.com/gemini/answer/18648722
- https://web.archive.org/web/20261130143914/https://antigravity.google/docs/models/ (removal notice)
- Reporter @mascarenhas other issues/profile to find tier.

## Flags
- enjoy.dev: vendor of an agent client; careful but still secondary. orcarouter: price claims conflict with enjoy.dev (Plus $9.99 vs $4.99; Ultra 20x "not published" vs $199.99) and with Nov 23 change (orcarouter Nov 21 snapshot says Pro lacks Carbon). whizi: competitor. resetgemini / gemini-reset: trackers with ad sponsorship; their text paraphrases X posts.
- Long sources: enjoy.dev Pro-vs-Ultra (5,275 words) and issue #1886 (11,591 words) could go to source-analyst.
- Summaries and tags were not all individually written in notes (time); orchestrator curation pass should handle.
