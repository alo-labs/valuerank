---
title: Interim report — openai-astra-and-pro-tier-gap-recheck
id: interim-report-openai-astra-and-pro-tier-gap-recheck
tags:
- plan-allowance-model-evidence-e73309
- locus-openai-astra-and-pro-tier-gap-recheck
created: '2026-12-02T15:40:35.485171Z'
updated: '2026-12-02T16:36:00.285003Z'
status: review
type: interim
deprecated: false
summary: 'Full read of OpenAI community threads 1409401/1411466 + 74 GitHub issues:
  0 eligible Sol x Pro or Astra x any rows; Pro doubling dated 2026-10-29 (pre-window);
  December pool unsized; Pro shared-meter pilot 11-24 verified.'
---

# Interim report: openai-astra-and-pro-tier-gap-recheck

**Locus question:** Is there any eligible GPT-6.2 Astra report (any tier) or any GPT-6.2 report on Pro 100/200/500 in reachable venues, and what in-window OpenAI Part A items remain unsettled (Pro doubling date; December shared-meter sizing)?
**Flavor:** dialectical (two readings: "the gap is real" vs "the gap is a reach artefact; eligible rows exist in the unread corpus")

## What the corpus already said

Wave 1/2 notes held: Sol x Plus = 4 eligible rows (haowang, masik19772097-ux #63912 [[chatgpt-and-codex-severe-productivity-degradation-and-excessive-quota-consumptio]], aungaung99 #64580, Tenriffa 1422616); Sol x Pro and Astra x any = 0. Near misses: #63954 (Plus Astra, 16/15 pp per 5h window), #63097 (Pro 100 Sol xhigh), #65228 (Pro 500 mixed), #64983, #65194 ([[gpt-62-astra-reports-a-usage-limit-with-91-of-the-pro-weekly-allowance-remaining]]), #63138 ([[gpt-62-astra-usage-quota-suddenly-draining-at-least-5x-faster-under-comparable-w]]). Part A held: help 9793128 ([[about-chatgpt-pro-tiers-openai-help-center-2]]), help 20001625 ([[understanding-chatgpt-and-codex-usage-limits-openai-help-center]]), release notes ([[chatgpt-release-notes-openai-help-center]]), [[1420514json]] (correction email paraphrase), [[tibo-on-x-hi-were-beginning-to-roll-out-the-combined-chat-and-work-experience-to]], TechCrunch [[openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work]].

## What the new sources say (method: exhaustive read, not sampling)

Method and volume. Pulled the COMPLETE post streams (Discourse `posts.json?post_ids[]=` in 20-id chunks) for community.openai.com t/1409401 (1063 posts, Oct 20 to Dec 1; only ~35 posts are dated on/after 2026-11-16, and none between 11-17 and 11-24) and t/1411466 (420 posts, 10-31 to 12-02; ~150 KB of text from 11-17 on), plus t/1422616, 1420898, 1420899, 1422243, 1417531, 1389878 (Codexometer, 88 posts, 12 on/after 11-17, none with figures). Ran 11 GitHub search-API queries on openai/codex (created > 2026-11-16; "Pro 100/200/500", Astra/Sol + tokens/weekly/5h, ccusage) = 74 distinct issues screened by body for tier + token/$ patterns, then read the bodies of #63355, #64060, #62531, #63097, #64747, #64749, #62197, #64983, #63630, #65228, #64657, #63954, #63138; 8 Discourse search.json queries. Fetched via crawler: #63954 only (others already in vault). Archive: community t/1422616, 1420898, 1420899, 1417531 and one GH search JSON saved byte-exact via archive_page.py; the `posts.json` chunk pulls and GH search variants were NOT saved byte-exact (the topic-1409401/1411466 first pages and tails were archived in wave 2). GitHub issue pages are crawler text, not byte-exact. Reddit, Bluesky, LINUX DO, Zhihu, X search remain unreached (login/Cloudflare walls; not bypassed).

### t/1409401 (Codex Rate Limit Discussion Thread) post-11-17 posts, all read
Nothing meets "meter + tokens/$ + one model + one tier". Closest:
- szhlopp, post 1077, 2026-12-01T00:58Z, Pro 200: "I watched in a few minutes literally 5% of it disappear on a 6.2-sol task" (weekly implied; no tokens/$; no window start/end). Sol x Pro 200, percent only. NOT eligible.
- robban, post 1062, 2026-11-26T11:49Z: verbatim OpenAI correction email: "We made a billing error that incorrectly discounted GPT-6.2 Astra and Sol usage in your plan ... you will reach your limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol than you did last week." (Part A, plan-agnostic.) Tier not stated.
- Ok_firefighter/Plus 1072, 1074 (2026-11-30): "consumed 15% [weekly] in a span of 3 minutes", "been using sol 6.2": Sol x Plus, % only.
- imdavid 1055 (2026-11-15, pre-6.2): Plus 200 [sic] on 6.1-sol; xi 1056 (11-15): Plus, 6.1 Terra, "1.68 million tokens" vs "half my weekly" (pre-6.2, wrong model).
- LouieVeleski 1059 (11-25) Pro 200, no model, no figures. musicman_mos 1078, no tier/model.

### t/1411466 (shared-allowance feedback) post-11-17, all read
No token or dollar figure tied to a meter anywhere. Only meter datum: Dialogue (Pro 100 pilot), post 350, 2026-11-26T07:21Z: "6.2 Astra Pro and Max in parallel on comparable heavy work cut my weekly balance by about 10 points on Nov 25; on Nov 26 it was down about 15 when the session ended and close to 20 once my next chat opened." = Astra x Pro 100, weekly pp, two parallel efforts, shared Chat+Work meter, no tokens/$: NOT eligible. Alexpell99 post 383 (11-29): "locked out of both Astra and Sol until December 4" (tier unstated, no figures). A user quotes OpenAI: "OpenAI has stated that most users aren't expected to reach their usage limits any sooner" (post 411). No OpenAI staff sizing of the December pool in 420 posts.

### Other Discourse threads
- 1422616 Tenriffa (Plus, Sol Medium, 2026-11-29T14:41Z): 761 usage records, 180.73M processed tokens (178.36M cached, 2.02M uncached input, ~342k output) over 2026-11-28 08:12Z to 11-29 10:20Z vs dashboard "07:32-12:32 UTC: 100.5%; 12:38-17:38 UTC: 98.2%" and a third window exhausted. Sol x Plus: ELIGIBLE (already counted). New in-window rows from the same author, posts 15 (2026-12-01T21:55Z) and 16 (12-02T10:31Z): Astra High 5h/weekly "10 pp / ~2 pp" (1:07, 6 decisions); Sol High "12 pp / 2 pp"; Astra Ultra "4 pp / none"; second-day: Astra High "4 pp / 1 pp ... Rate limited, timed out"; Astra Ultra "0 pp ... Immediately rate limited". These are Astra x Plus but give only percentage points + "decisions", no token counts or $, small-pp rounding: NOT eligible; flag as the best Astra x Plus lead (author keeps JSONL logs: "All four original logs have been preserved"; could yield tokens on request). yai post 14 (12-01): "6.2-Sol-High ... 75% [of 5h] ... around 15-20% of the weekly", tier not stated (Plus implied by thread), no tokens: not eligible. Posts 19/20 (12-02T12:27Z/12:39Z): both users "received the reset this morning" (a Dec 2 reset; provider source not located).
- 1420899 rolf.wenger (Pro 100, 2026-11-25..12-02): credit-ledger entries "November 28, 2026 - Web: 17 credits / 39 credits" for two Work tasks after weekly exhaustion; model not stated; balance 2,344 credits. Credits, not tokens; model unknown: NOT eligible. Also reports a display flipping 35%/100% (fixed 12-02).
- 1420898 (2026-11-25): OpenAI_Support (Mo): "Pro 500 includes more usage than Pro 200, but free promotional resets are separate from your regular scheduled refreshes and don't have guaranteed availability or timing." Indra (Pro 500, 11-25) says old Pro 200 was better than Pro 500. No figures.
- 1417531 launch thread (sps, 2026-11-17T18:00Z) quotes: "Pro 500 subscribers can use Ultrafast with either model. For the first time, we're also bringing Ultrafast to Pro 200 subscribers, starting with GPT-6.2 Sol." and API prices "GPT-6.2 Astra $8.00 / $40.00; GPT-6.2 Sol $2.00 / $10.00" (input/output per MTok). merefield post 32 (11-18T15:26Z): Codexometer DIGBENCH table, e.g. "GPT-6.2-Sol HIGH DIGBENCH P-2 WIN 18m46s 9M ~$1.4185", "GPT-6.2-Astra HIGH DIGBENCH P-2 WIN 10m17s 1.8M ~$1.2773": tokens and API-equivalent $ per benchmark run, but NO plan tier and NO meter percentage: NOT eligible (aggregator/benchmark; could serve only as a token-to-$ ratio cross-check).
- 1422243 flowwweb (Pro 200, "Sol and Astra", mixed), no figures.

### GitHub (openai/codex) near-miss recheck
| issue | handle | date | tier | model | what is stated | verdict |
|---|---|---|---|---|---|---|
| #63954 | PerfectScholar | 2026-11-25 | Plus | GPT-6.2 Astra | 5h 100%->0% moved weekly 100->84 (16 pp, 15:14-16:49 UTC+8) and 84->69 (15 pp, 21:25-22:58); "historically ... approximately 20 percentage points" | Meter-to-meter ratio only; no tokens/$: NOT eligible. Useful: first measured Astra x Plus 5h:weekly ratio (~6.7:1 per run vs ~5:1 earlier) |
| #63097 | oraziocost-dev | 2026-11-22 | Pro 100 ("$100 ... 5x") | GPT-6.2 Sol, xhigh, Normal speed | weekly ~40% (11-20 night) -> ~20% -> 0% (11-21 evening), "approximate UI readings", 3-4 agents | percent only, recollected: NOT eligible |
| #63355 | Pega16 | 2026-11-23 | Pro 100 | GPT-6.1-Sol low (wrong model) | weekly 0->46% from runaway /goal | wrong model, no tokens |
| #64060 | christinme21-debug | 2026-11-26 | Pro 100 | model "unverified" | "47.97272 credits posted as debits ... 8:51:14 to 8:52:08 PM" (54 s); weekly 50%->4%->2%->0% in ~30 min | model unverified, credits not tokens, Work: NOT eligible |
| #64747 / #64749 | Heesunjookr / mehrshadmollaafzal | 2026-11-30 | Pro 100 | gpt-6-astra (not 6.2) / 6.2 Astra Ultra->Sol Light | 429s and conflicting meters (78%/74% left) | no usage figures |
| #64983 | terry103707-hue | 2026-12-01 | Plus | 6.2 Astra High | 5h gone in ~5 min; "90k / 258k tokens (35% used)" = context occupancy only | NOT eligible (no cumulative tokens) |
| #65228 | jacksoncoin0202-ops | 2026-12-02 | Pro 500 | Astra + Sol mixed | daily median tok/s and "Peak weekly usage" 56/78/93-94/99/100% (11/26-11/30); n=732 Astra responses on 11/28 | mixed models, throughput not metering: NOT eligible; has local logs so tokens-per-% could be extracted by the author |
| #64657 | webmaxstudio | 2026-11-30 | Pro 500 | GPT-6.2-Sol | cross-host meter mismatch | no usage figures |
| #62197 | daju00 | 2026-11-18 | paid, tier unstated | model unstated | "~23% of 5-hour" | no tier/model/tokens |
Other 60+ GH hits: crash, capacity, safety-block, cosmetic issues with tier strings in templates only.

### Part A in-window rulings (evidence)
1. Pro 100/500 doubling. Release notes ([[chatgpt-release-notes-openai-help-center]], fetched 2026-12-02T15:12Z) dated entry "October 29, 2026 - More Work and Codex usage on Pro and Business Premium Plans: ... Pro 100 and Pro 500 plans now include twice their previous Work and Codex allowance. We've also canceled the Pro 200 reduction announced in our September 29 email." Help 9793128 repeats the same facts (no date inside the body) with "Updated: 20 hours ago" (a page-edit stamp, ~2026-12-01T19Z). The release-notes page has dated entries for every day 11-13, 11-16 to 11-20, 11-30, 12-01, 12-02 and NONE touches Pro allowance, price or models in Pro tiers (11-17 entry is only the 6.2 launch: "On Plus or Pro, choose either model"). The only page text that can be attributed to a post-10-29 edit is Pro 200 "Ultrafast: GPT-6.2 Sol in Codex only", which matches the 11-17 launch statement (forum copy of the launch post). Ruling: the doubling date is 2026-10-29 (pre-window); no in-window change to Pro 100/500 allowance found; the 12-01 edit stamp is not tied to any identifiable content change (help page does not carry an edit diff; Wayback not checked).
2. December shared allowance (help 20001625, "Updated: 20 hours ago"; Notebookcheck says the article was first updated Nov 2). Verbatim: "Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex ... Your usage for ChatGPT and Codex will be measured in tokens ... Instant chat will not draw from your usage ... We expect most users won't need to wait for their usage to reset more often than they do now." No size, no Plus/Pro numerator, no start date other than "December" and "A small group of users may see the usage changes before December". The 12-02 release notes do not announce a general rollout. Not found: any published pool size. The Codex pricing page's Plus "6-50 / 17-180 messages per 5h" (wave 2) is the only numerator and is unchanged after the 11-26 correction.
3. Pro group on shared meter since 11-24. Tibo post (x.com/thsottiaux/status/2125284868414394550): "We're beginning to roll out the combined Chat and Work experience to a small group of Pro users". TechCrunch (2026-11-25 12:03 PST): "began introducing the update to a small group of Pro subscribers, ... Tibo ... said in a post on X on Tuesday" (Tuesday = 2026-11-24), plus "Chat and Work will share a single usage meter across ChatGPT ... Instant ... will not count". Verified. Caveat: the X note has no timestamp; date rests on TechCrunch's "Tuesday". Corroborating users: Dialogue (Pro 100 pilot, 11-26), christinme21-debug (Support "confirmed ... Work and Codex share the weekly allowance"), lynolz (Plus, "early Chat/Work merge rollout" 11-25), Alexpell99 (11-29, tier unstated, "locked out of Thinking"). Classification: cannot be classified as cut/raise (no sizing); Pro 100 users report faster pp drops but no figures.
4. 40%/25% correction (11-25/26): verbatim email in robban post 1062; applies to Plus/Pro/Go/Business plans per Notebookcheck; classification: a cut of 40% faster burn on Astra, 25% faster on Sol (future usage only, per the thread note), one banked reset granted. Szhlopp (Pro 200) 12-01: "I know they announced a 25% effective increase in usage due to a 'billing mistake'" (user garbles the direction).

## Evidence synthesis

Two readings. (A) "Gap is real": across 1063 + 420 posts and 74 GitHub issues, every person who reports a plan meter reports it in percent, not tokens/dollars; token numbers appear only in Plus (Tenriffa JSONL, masik OpenCode, haowang, aungaung99) and tooling-heavy users. Pro users (Pro 100/200/500) are present in volume (>25 distinct accounts with Sol/Astra named) but report ratios of meters, credits, or throughput. (B) "Reach artefact": the real eligible rows would sit where users run ccusage-style tools or logs (Reddit r/codex, LINUX DO, X), which are blocked; the OpenAI community forum and GitHub templates select for complaint narratives, not measurement. Evidence for (B) is only that Plus measurers (Tenriffa, aungaung99) exist inside the same forums, so measured rows do surface when someone analyses logs, and that two Pro 500/Pro 100 authors (jacksoncoin0202-ops #65228; Dialogue) hold local logs but did not publish token totals. Evidence for (A) in reachable venues is complete: no row satisfies all of meter-percent + tokens-or-$ + one named model + one named Pro tier.

Part A is cleaner: the Pro doubling is a 2026-10-29 event and the help-page "Updated" stamp is metadata, not a change; the December shared pool is an announced-but-unsized event whose only sized sign is the 11-26 correction factor (40% Astra / 25% Sol) and per-model message estimates on the pricing page.

## Committed position

The Astra and Sol-on-Pro gaps are real in every venue I could open: after reading the entire post streams of both big OpenAI community threads, four further threads, and 74 GitHub issues, I found zero reports that tie a meter percentage to tokens or API dollars for one named 6.2 model on Pro 100, Pro 200 or Pro 500, and zero for 6.2 Astra on any tier (Plus included). The nearest are percent-only (#63097 Sol xhigh on Pro 100; Dialogue Astra on Pro 100; szhlopp Sol on Pro 200; Tenriffa Astra on Plus) or mixed-model (#65228 Pro 500), and the load-bearing reason is that Pro users post percentages and credits while only Plus users post JSONL token sums. The verdict for the README: Sol x Pro 100 / 200 / 500 = 0 eligible (audited absence, with percent-only candidates listed as flagged non-eligible); Astra x Plus / Pro 100 / 200 / 500 = 0 eligible; the one actionable follow-up is to ask Tenriffa (Plus, logs preserved for Astra High/Ultra tests of 2026-12-01/02) and jacksoncoin0202-ops (Pro 500 logs, support case 21686184) for token sums, which would convert two near-misses into eligible rows. Part A rulings: (1) Pro 100/500 doubling is dated 2026-10-29 and is PRE-window; no Nov 5-Dec 2 release-note entry changes Pro allowance, price or models; the 12-01 "Updated: 20 hours ago" stamp on help 9793128 is an unidentified edit (page text is consistent with 10-29 plus the 11-17 Pro 200 Sol Ultrafast grant), classify as unchanged/cannot be classified, do not date a change to 12-01. (2) Help 20001625 publishes no December pool size, no numerator, no start date ("Starting in December"); classify "cannot be classified"; record "not found" for any Plus/Pro token or message quota for the shared pool as of 2026-12-02. (3) The Pro-group shared-meter pilot starting 2026-11-24 is verified (Tibo X post + TechCrunch 11-25); cannot be classified for what the plan buys. The 11-25/26 billing correction is a cut: 40% faster on Astra, 25% faster on Sol, as quoted verbatim in the email.

- **Position:** No eligible Part B row exists in reachable venues for Sol x Pro 100/200/500 or Astra x any tier; Pro doubling is 2026-10-29 (pre-window) and the December pool is unsized as of 2026-12-02.
- **Confidence:** high (about 85%) for the OpenAI-forum and GitHub absence; medium (about 60%) that the absence generalises to all venues, since Reddit, LINUX DO, X, Bluesky and Zhihu were not reached; high (about 85%) on the Part A ruling for doubling (explicit dated release-note entry), medium (about 65%) on the 12-01 edit being content-neutral (no diff available).
- **Boundary conditions:** Holds for community.openai.com threads 1409401, 1411466, 1417531, 1420898, 1420899, 1422243, 1422616, 1389878 as of 2026-12-02 ~15:40Z, plus GitHub issues created after 2026-11-16 surfaced by the 11 queries (search API returns at most 50 per query; issues with unconventional wording could be missed). Does not apply to Reddit/LINUX DO/X/Bluesky/Zhihu, to comments inside GitHub issues (the search API returns issue bodies only; crawler fetched #63954 only), or to non-English forums.
- **What would change this position:** (a) A Pro-tier post giving cumulative tokens (or ccusage-style $) plus start/end percent for one Sol/Astra run, e.g. #65228's author publishing token sums for the 11/28 window (weekly 78% to 93-94%, 732 Astra responses); (b) a Tenriffa log-derived token sum for the Astra High 1:07 / 10 pp 5h run; (c) a dated OpenAI statement (help article diff, Wayback snapshot of 9793128 before 2026-11-05 vs now) showing a Pro allowance change inside the window; (d) a numeric December pool size on help 20001625 or the Pro/Plus pricing page.
- **Evidence weight:** 2 complete forum threads (1483 posts) + 6 smaller threads + 74 GitHub issues (~15 bodies read in full) screened, 0 eligible Pro/Astra rows; 3 primary documents for Part A (release notes, help 9793128, help 20001625) agree; 2 secondary (TechCrunch, Notebookcheck) corroborate the pilot; Tibo X post undated in the vault note.

## Open questions

- Reddit r/codex thread "OpenAI is merging Chat and Work but are they..." (cited by TechCrunch: reddit.com/r/codex/comments/1xs110r/) and r/ChatGPTPro: blocked; these are where ccusage-style Pro measurers likely sit.
- What did the Dec 2 morning reset (Tenriffa/yai posts 19-20 of 1422616, 12:27-12:39Z) consist of, and is there a provider post (Tibo X / help 20001498)? Not located; relevant to Part A "credits/resets".
- GitHub issue comments (e.g. under #63138, #63954, #65228, #64983) not readable via search API; per-issue API denied by egress policy; crawler only gets first screens.
- Wayback/older snapshot of help 9793128 to settle what changed at the "Updated 20 hours ago" edit.
- Who is 35mertsro's "Plus ... 283.43% weekly" dashboard analytics (post 7/6 of 1422616): tier Plus? model mixed; not mined.

## Sources

1. [[1409401json]] Codex Rate Limit Discussion Thread (full stream read)
2. [[1411466json]] Shared-allowance feedback thread (full stream read)
3. [[1420514json]] Codex used less of your allowance than intended
4. [[possible-metering-mismatch-exhausting-a-5-hour-allowance-now-deducts-1516-of-wee]] openai/codex #63954 (fetched this session)
5. [[gpt-62-astra-usage-quota-suddenly-draining-at-least-5x-faster-under-comparable-w]] #63138
6. [[gpt-62-astra-reports-a-usage-limit-with-91-of-the-pro-weekly-allowance-remaining]] #65194
7. [[about-chatgpt-pro-tiers-openai-help-center-2]] help 9793128
8. [[chatgpt-release-notes-openai-help-center]] ChatGPT release notes
9. [[understanding-chatgpt-and-codex-usage-limits-openai-help-center]] help 20001625
10. [[openai-says-heavy-chatgpt-users-may-hit-limits-sooner-as-it-merges-chat-and-work]] TechCrunch 2026-11-25
11. [[tibo-on-x-hi-were-beginning-to-roll-out-the-combined-chat-and-work-experience-to]] Tibo X 2125284868414394550
12. [[chatgpt-users-hit-limits-up-to-40-sooner-after-openai-billing-fix-notebookcheck]] Notebookcheck
13. [[chatgpt-and-codex-severe-productivity-degradation-and-excessive-quota-consumptio]] #63912
14. Not in vault as notes (read via Discourse JSON, archived under archive/ with MANIFEST rows): community.openai.com/t/1422616 (Tenriffa, posts 1, 15, 16), /t/1420898, /t/1420899, /t/1417531; GitHub search JSON (archived) for #63097, #63355, #64060, #64747, #64749, #64983, #65228, #64657.
