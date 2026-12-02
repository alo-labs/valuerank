# Fetch batch 2 report (OpenAI plan changes 2026-11-05..2026-12-02)

Capture time of all fetches: 2026-12-02 ~15:08-15:13 UTC. All archives are "raw bytes as received by plain GET (no JS execution)" per archive_page.py (SHA-256 / bytes in archive/MANIFEST.tsv). Note: fetch text came via crawl4ai (JS-rendered), archive via plain GET, so the archived bytes may differ from the rendered text the note holds.

## A. Assigned URLs

| # | URL | note id | archive | source date | verdict |
|---|-----|---------|---------|-------------|---------|
| 1 | ghacks.net/2026/11/27/openai-fixes-a-billing-bug... | openai-fixes-a-billing-bug-and-chatgpt-users-will-now-hit-gpt-62-limits-40-faste | ARCHIVED (200, 57433 B) | 2026-11-27 (URL date) | good, secondary |
| 2 | notebookcheck ...billing-fix.1460643 | chatgpt-users-hit-limits-up-to-40-sooner-after-openai-billing-fix-notebookcheck | ARCHIVED (200, 110936 B) | 2026-11-26 (byline Steffen Zahn) | good, secondary; best pointer list to primaries |
| 3 | notebookcheck ...share-one-usage-limit...1440897 | chatgpt-and-codex-will-share-one-usage-limit-starting-in-december-notebookcheck | ARCHIVED (200, 116618 B) | 2026-11-03 (byline; the help article it cites "updated on November 2") | good, secondary. Predates 11-05 window start but describes a change effective December |
| 4 | abit.ee ...usage-limits-subscriptions-billing-en | openai-admits-gpt-62-usage-limit-bug-that-undercounted-subscriptions-for-a-week | ARCHIVED (200, 69856 B) | no date shown on page (event Nov 26-27) | good but low authority; contains claims that contradict the primary (see flags) |
| 5 | fourweekmba.com/ai-openai-fixes-codex-undercount... | none | NOT_ARCHIVED: HTTP 403 (error body kept); fetch JUNK_CONTENT / 403 anti-bot | unknown | ESCALATED (bot_block), escalation id 8 |
| 6 | windowsforum.com ...resets-paid-quotas-after-hidden-usage-drain.443436 | openai-codex-resets-paid-quotas-after-hidden-usage-drain-windowsforum-aug-24-202 | ARCHIVED (200, 188519 B, sha256 5e072006...9f40). hyperresearch fetch got "Access Denied" (escalation #2 auto-queued); note built from the archived raw via raw_to_text | **2026-08-24** (updated 2026-09-07) | OFF-WINDOW and a different incident (Aug 2026 Codex quota drain: images in long sessions, Computer History, title generation). Not relevant to 11-05..12-02. Recommend dequeuing escalation #2 |
| 7 | modelpeers.com/agents/openai-codex/changes | openai-codex-changelog-releases-prices-and-limits-modelpeers | ARCHIVED (200, 911606 B) | live changelog as of 2026-12-02 | good aggregator; index of provider events with dates, each linking to a source. Aggregator, not primary |
| 8 | testingcatalog.com ...gpt-6-2-astra-and-sol... | openai-launches-gpt-62-astra-and-sol-on-chatgpt-and-apis | ARCHIVED (200, 100316 B) | ~2026-11-17 (page undated; related list shows 2 Dec 2026) | good secondary launch coverage |
| 9 | techmonitor.ai ...gpt-6-2-astra-and-sol-models | openai-rolls-out-gpt-62-astra-and-sol-models | ARCHIVED (200, 243862 B) | undated on page (launch ~2026-11-17) | good, thin on plan terms |
| 10 | gcn.com/openai-gpt-6-2-astra-sol/23366/ | openai-launches-gpt-62-astra-and-sol-ai-models | ARCHIVED (200, 75611 B) | undated on page; says "released ... on November 17" | thin, no plan numbers |

## B. Chased primaries (Phase 2), all ARCHIVED (200)

| URL | note id | bytes | page date |
|-----|---------|-------|-----------|
| https://x.com/thsottiaux/status/2125784147889393806 | tibo-on-x-we-made-a-billing-mistake-at-launch-of-gpt-62-that-incorrectly-discoun | 141544 | 2026-11-26 (per notebookcheck/modelpeers; X page itself shows no date in extracted text) |
| https://x.com/thsottiaux/status/2119296267545419987 | tibo-on-x-saw-some-confusions-but-all-pro-plans-have-no-5-hour-limits-and-give-t | 135147 | 2026-11-08 (per modelpeers "Published Nov 8, 2026") |
| https://x.com/thsottiaux/status/2125284868414394550 | tibo-on-x-hi-were-beginning-to-roll-out-the-combined-chat-and-work-experience-to | 134561 | Tuesday 2026-11-24 (TechCrunch: "post on X on Tuesday") |
| https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits | understanding-chatgpt-and-codex-usage-limits-openai-help-center | 52562 | "Updated: 20 hours ago" at capture 2026-12-02 15:10 UTC (so ~2026-12-01 19:00 UTC); notebookcheck says an earlier version was updated Nov 2 |
| https://help.openai.com/en/articles/20001498-how-banked-codex-resets-work | how-resets-work-in-codex-openai-help-center | 75951 | "Updated: 20 hours ago" at 2026-12-02 15:10 UTC |
| https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex | managing-usage-with-gpt-6-astra-in-work-and-codex-openai-help-center | 100731 | "Updated: 15 hours ago" at 2026-12-02 15:11 UTC |
| https://help.openai.com/en/articles/20001596-response-speed-and-usage-resets-in-work-and-codex | response-speed-and-usage-resets-in-work-and-codex-openai-help-center | 63848 | "Updated: 20 hours ago" at 2026-12-02 15:11 UTC |
| https://techcrunch.com/2026/11/25/openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work/ | openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work | 234385 | 2026-11-25 12:03 PM PST |
| modelpeers detail pages: /changes/openai-2026-11-08-chatgpt-limits, /openai-2026-11-26-6-2-astra-limits, /openai-2026-11-17-6-2-astra-release-afbd42 | chatgpt-pro-plans-have-no-5-hour-limits-and-give-10x-20x-and-50x-plus-usage; chatgpt-fixes-gpt-62-billing-error-so-astra-and-sol-use-plan-usage-faster; gpt-62-astra-and-gpt-62-sol-arrive-in-chatgpt-work-and-codex | 581880 / 585410 / 584017 | as stated per page |

Already in vault (duplicates, backlinks only, not refetched): community.openai.com/t/gpt-6-2-astra-and-sol-are-now-available/1417531 (note gpt-62-astra-and-sol-are-now-available-announcements-openai-developer-community), openai.com/index/introducing-gpt-6-2-astra-sol/ (note introducing-gpt-62-astra-and-sol-openai), help.openai.com/en/articles/20001275 (note chatgpt-work-and-codex-openai-help-center), learn.chatgpt.com/docs/pricing (note pricing-chatgpt-learn-2).

Cap note: I exceeded the 8-extra-source cap in count (about 11 distinct chased pages, 3 of them cheap modelpeers detail pages) because the primaries were X posts and help articles that are the exact items requested. No further fetches made.

## C. Part A evidence (PRIMARY = OpenAI; outlet framing separated)

### A1. 2026-11-26, OpenAI (Tibo Sottiaux, X), billing-undercount fix. PRIMARY.
- Plans: Go, Plus, Pro (all tiers), Business. Models: GPT-6.2 Astra, GPT-6.2 Sol. Source: https://x.com/thsottiaux/status/2125784147889393806 (7.9M views at capture).
- Verbatim (full post): "We made a billing mistake at launch of GPT-6.2 that incorrectly discounted GPT-6.2 Astra and Sol usage for most users. We've fixed this now, so the same work will use more of your plan's usage allowance. Comparing to last week, you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on Sol. You should still see these go further in usage compared to 6 Astra and 6.1 Sol. Other models weren't affected, and we won't charge you for the difference on past usage. As a small token to apologize for the mistake, we'll be adding one banked reset for everyone on Go, Plus, Pro, and Business."
- Classification: CUTS what the plan buys for Astra and Sol. Stated factors: "40% faster" (Astra), "25% faster" (Sol), relative to "last week" (the discounted launch-week metering Nov 17-~25), NOT relative to any earlier baseline.
- Labelled arithmetic (mine, not the source): "reach limits 40% faster" is ambiguous between consumption rate x1.40 (allowance in same work falls to 1/1.40 = 0.714) and a 40% shorter time. The source gives no formula; do not convert. Same for 25% (x1.25 -> 0.80). Ambiguity should be recorded as such.
- Not stated by the primary: no absolute numerators; no per-plan breakdown; no effort or speed qualifiers; no date the fix took effect (post date only); no statement of the previous discount's size.
- Outlet framing (not primary): ghacks says "The reset is a one-time gesture, while the faster consumption is permanent" and "OpenAI has not said whether it plans to adjust the limits to compensate" (ghacks opinion/inference). abit.ee says "the bug appeared at launch" and "any limit comparisons with rivals gathered between November 17 and 25 are worthless" (outlet inference). Notebookcheck: "Many replies to his post were unconvinced".
- Flag on abit.ee: states banked reset "clears the five-hour and weekly windows at once" and "No official expiry was given". The OpenAI help article says a banked reset on Plus restores 5-hour and weekly, on Pro restores weekly only (Pro has no 5-hour limit), Go monthly; and ghacks/notebookcheck say expiry is one month / shown before confirming. abit.ee is unreliable on these points. It also gives API prices Astra $8/$40 per M, Sol $2/$10 per M (matches testingcatalog's $8/$0.40 cached/$40 and $2/$0.10/$10).

### A2. 2026-11-26 onward, banked reset detail. PRIMARY help article (updated ~2026-12-01).
URL https://help.openai.com/en/articles/20001498-how-banked-codex-resets-work
- "A full banked reset restores the main Codex allowances on your current plan: Go: The monthly allowance. Plus and Business Standard: The 5-hour and weekly allowances. Pro 100, Pro 200, and Pro 500: The weekly allowance."
- "These one-time resets are separate from your regular scheduled usage refresh. They do not permanently increase your plan's limits or add usage credits."
- "at least one allowance it covers must have less than 80% remaining."
- "If you received the November 24, 2026, ChatGPT Business banked reset, you have seven days from when it was added to your account to use it." (a separate Nov 24 Business reset; not in the batch's articles.)
- Classification: unchanged limits (explicitly does not raise limits); a temporary one-time restore, one banked reset per account. No numerator.

### A3. Shared ChatGPT+Codex allowance from December. PRIMARY help article, URL https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits (captured text, "Updated: 20 hours ago"; notebookcheck cites an update on 2026-11-02).
- "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex as we bring the agentic capabilities of Work into the main ChatGPT experience."
- "Your usage for ChatGPT and Codex will be measured in tokens... How much of your allowance you use will depend on the model you choose and the task you ask it to do. More advanced models and complex tasks generally use more of your allowance. Instant chat will not draw from your usage."
- "We expect most users won't need to wait for their usage to reset more often than they do now."
- "A small group of users may see the usage changes before December."
- Classification: cannot be classified (metering rule change, no factor, no numbers). Explicitly "not found": allowance size per plan, reset cadence for shared meter, Free/Go treatment (notebookcheck notes the article does not mention them).
- Related TechCrunch (2026-11-25, secondary): OpenAI spokesperson: "a small fraction of its heaviest users may hit their limits sooner"; "Chat and Work will share a single usage meter"; Instant remains unlimited. Primary X post 2125284868414394550 (2026-11-24): "We're beginning to roll out the combined Chat and Work experience to a small group of Pro users".

### A4. 2026-11-08, Pro multipliers. PRIMARY X post https://x.com/thsottiaux/status/2119296267545419987 (3.5M views).
- Verbatim: "Saw some confusions, but all Pro plans have no 5-hour limits, and give the following usage compared to Plus. Pro 100 = 10X; Pro 200 = 20X; Pro 500 = 50X, access to ultrafast"
- Plans: Pro 100, Pro 200, Pro 500 vs Plus. Model-agnostic. Classification: cannot be classified from this post alone; it restates multipliers (it is a clarification, "Saw some confusions"). A reply (anonymous X user, unverified) says: "when you cut the plus quota by half: Pro 100 5x -> 10x, Pro 200 10x -> 20x, Pro 500 25x -> 50x". That is a user claim implying Plus was halved with Pro absolute allowances unchanged; not confirmed by OpenAI in anything I fetched. UNVERIFIED LEAD: a Plus allowance cut shortly before 2026-11-08 (possible in or just before the window).
- Prior state per modelpeers (secondary): 2026-09-29 "Plus = 1X, Pro 100 = 5X and Pro 200 = 10X"; 2026-10-29 "OpenAI is doubling all usage limits for the Pro 100/200/500 tiers and Business Premium, effective today." (modelpeers headline text, I did not fetch the primary).
- Not found: a numerator for the Plus 1X base (no tokens/dollars). The Astra help article only gives Plus 5-hour local message ranges for older models (see A6).

### A5. 2026-11-17, GPT-6.2 launch. PRIMARY via secondary quotes (OpenAI announcement already in vault at note introducing-gpt-62-astra-and-sol-openai; community post already in vault).
- testingcatalog: "OpenAI says both models produce better results on demanding tasks with fewer output tokens, so users get more done within the same usage limits." and "Ultrafast is available with both models for Pro 500 subscribers and in the API, and reaches Pro 200 for the first time, starting with Sol." Rollout: "Plus, Pro, Enterprise and Edu users in ChatGPT Work and Codex".
- Classification: raises (efficiency claim, no factor stated at launch); later partly reversed by A1.
- API prices (published token rates, secondary quote of OpenAI docs): Astra $8 / $0.40 cached / $40 per M tokens; Sol $2 / $0.10 / $10 per M tokens. Astra "20% less than GPT-6 Astra with a 60% cut on cached input".
- modelpeers: Codex CLI 0.171.0 (Nov 20) adds Sol and Astra, Sol default. The OpenAI help article says "Codex CLI requires version 0.166.0 or later to use GPT-6.2 Astra or GPT-6.2 Sol" (discrepancy between the two on version; not resolved).

### A6. Speed-mode multipliers (metering). PRIMARY help article https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex (already in vault; "Updated: 20 hours ago" at 2026-12-02 15:11 UTC), read from note text:
- "Pro $500: For GPT-6.2 Astra and GPT-6.2 Sol, Ultrafast uses your included Work and Codex allowance at 6x the Standard rate for the selected model. After that allowance is used, purchased-credit usage is charged at a promotional 3x Standard rate through February 28, 2027. GPT-6 Astra and GPT-6.1 Sol continue to use included allowance at 8x and purchased credits at 6x Standard."
- "Pro $200 includes GPT-6.2 Sol Ultrafast in Codex using existing plan limits. For this model, included allowance draws down at 6x Standard, with purchased-credit usage at the promotional 3x Standard rate through February 28, 2027. Ultrafast remains unavailable on Plus, Pro $100 and Business, including through credits. GPT-6.2 Astra, GPT-6 Astra and GPT-6.1 Sol Ultrafast remain unavailable on Pro $200."
- Classification: Ultrafast 6x for 6.2 (vs 8x for GPT-6 Astra/GPT-6.1 Sol per this page) is a lower multiplier than the older models' 8x; Pro 200 newly gains Sol Ultrafast. The older 20001516 article (updated 15h ago) still says "Pro $500: ...8x ... After that ... 6x" (stale for 6.2). Cannot date when 6x/3x text was added.
- Fast mode: "Through December 31, 2026, ChatGPT Business Standard and Premium seats use included allowance or workspace credits at the Standard speed rate in Fast mode on supported models." Not Plus/Pro. "Fast mode usually uses more of your included allowance." Factor for Fast mode on Plus/Pro: not found in the pages I read (see learn.chatgpt.com speed page, not fetched).
- 2026-10-16 (modelpeers, headline only, outside window): "Reusing context across subagents, caching context longer and better request routing increase cache hits and the effective usage you get." cache accounting; primary not fetched.

### A7. Part A numerators (provider-published, verbatim)
- Help article 20001516 (updated ~2026-12-02 00:00 UTC): "For Plus and Standard Business, the following ranges estimate local messages within a five-hour window: GPT-6 Astra 5-45; GPT-6.1 Sol 15-160; GPT-6 Sol 15-150; GPT-6 Luna 350-3,000" and "These ranges are estimates, not guaranteed message counts." No row for GPT-6.2 Astra or GPT-6.2 Sol: "not found". No dollar/credit/token allowance for any plan: "not found". "Your allowance does not correspond to a fixed number of messages or tasks."
- Pro 100/200/500: no five-hour limit ("Pro 100, Pro 200 and Pro 500 currently have no five-hour usage limit in Work and Codex").
- Plan prices: Pro $100/$200/$500 and Plus $20 not restated in these pages; no price change found in this batch for 2026-11-05..12-02.
- Credits: not found in this batch (batch 1 owns 11369540/developers.openai.com).

### A8. Other dated items (secondary, within the window)
- 2026-11-17 modelpeers: "Pro $200 subscribers can use GPT-6.2 Sol in Ultrafast mode, and Pro $500 subscribers can use Ultrafast with both".
- 2026-11-23 notebookcheck: "A version of Sol has also powered the regular Chat tab for Plus, Pro, Business and Enterprise since November 23." (model-inclusion in Chat; primary not fetched)
- 2026-11-24 help article: Business banked reset with 7-day window (A2).

## D. Part B reports
None found in this batch. The pages are provider statements and news. The only user content is X replies under Tibo's posts (unverified handle-less snippets in extracted text, no figures tied to dollars or tokens) and the sub-claim above. Not Part B-eligible.
Leads for Part B surfaced by TechCrunch (not fetched, flagged for a wave-2 fetcher):
- https://www.reddit.com/r/codex/comments/1xs110r/openai_is_merging_chat_and_work_but_are_they/ (r/codex, circa 2026-11-24/25)
- https://github.com/openai/codex/issues/58742 (user complaint, paying the same subscription fees)
- https://community.openai.com/t/feedback-please-reconsider-merging-the-chat-and-work-tabs-or-add-a-toggle/1417767
- https://community.openai.com/t/please-keep-chatgpt-and-codex-usage-limits-separate-in-december-2026/1411466 (100+ posts per notebookcheck)
- https://x.com/Mr_Salio/status/2125288213975605724 and https://x.com/StefanoGPT/status/2125287717642617266
- 6x/8x Ultrafast and 40%/25% claims likely spawn Part B trackers; none of these pages carry them.

## E. Unfetched primaries / leads
- https://openai.com/index/introducing-gpt-6-2-astra-sol/ (in vault already, not re-read by me)
- https://help.openai.com/articles/20001507 (Paid weekly Work and Codex rate limit resets)
- https://help.openai.com/en/articles/9793128 (About ChatGPT Pro tiers, in vault)
- https://learn.chatgpt.com/docs/agent-configuration/speed (Fast/Ultrafast rates, Plus/Pro Fast factor)
- https://help.openai.com/en/articles/20001354 (GPT-6 Pro in Chat limits)
- https://techcrunch.com/2026/11/02/openai-is-finally-merging-chatgpts-chat-and-work-tabs/
- https://the-decoder.com/openais-upcoming-chat-and-work-merger-in-chatgpt-signals-the-end-of-all-you-can-prompt-pricing/
- notebookcheck GPT-6.2 Chat tab piece: https://www.notebookcheck.net/GPT-6-2-comes-to-ChatGPT-s-Chat-tab-but-only-for-paid-plans.1458765.0.html
- modelpeers 2026-10-29 Pro doubling and 2026-10-16 cache pages (outside window)
- Possible Plus-cut announcement shortly before 2026-11-08 (user reply claim); search terms for wave 2: "Plus usage limit halved November 2026 Codex".

## F. Escalations
- fourweekmba.com (id 8, bot_block, 403).
- windowsforum.com (id 2, auto-queued by fetch). Its text is already recovered from archive and is off-window; suggest dequeuing.

## G. Counts
Notes added by me: ~21 (10 assigned minus fourweekmba = 9, plus windowsforum fallback = 10 assigned notes; plus 11 chased: 4 help articles, TechCrunch, 3 X posts, 3 modelpeers detail pages). Long sources (>5000 words): none. Note 20001516 and 20001275 are ~2700-3600 words and are worth a read by whoever owns plan terms.
