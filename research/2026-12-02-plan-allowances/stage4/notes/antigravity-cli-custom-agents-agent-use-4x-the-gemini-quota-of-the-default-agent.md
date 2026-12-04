---
title: 'Antigravity CLI: custom agents (--agent) use 4x the Gemini quota of the default
  agent - reproduced on 1.5.18 - Google Antigravity - Google AI Developers Forum'
id: antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent
tags:
- plan-allowance-model-evidence-e73309
- part-b-candidate
created: '2026-12-02T15:14:55.173542Z'
updated: '2026-12-02T16:36:00.711278Z'
source: https://discuss.ai.google.dev/t/206231
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:14:55.018658Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'Kevin13 (Google AI Pro, Linux, agy 1.5.18, Neon High): A/B on /usage remaining_fraction,
  tokens priced by poster at list $3/$0.15/$15: custom agent $0.543 -> 1.810% weekly,
  7.24% 5h ($0.30 per 1% weekly); default agent $0.562 -> 0.469% weekly, 1.87% 5h
  ($1.20 per 1%). Post 3 (2026-11-28) engineer: intentional; post 7 (2026-11-30) reverted,
  agy 1.5.20 both $1.20 per 1% weekly; post 8 (2026-12-02) forum staff confirms revert.'
---

*Suggested by [[subject-paid-google-ai-ultra-99-severe-quota-drain-bug-entitlement-desync-reques]] — custom agent 4x thread, Pro Neon measured dollars*

[ Skip to main content ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231#main-container)  
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ Antigravity CLI: custom agents (–agent) use 4x the Gemini quota of the default agent - reproduced on 1.5.18 ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231)
[Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)


You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231)
[ Cancel selecting ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231)
2.2k views  6 links 
Summarize
[ Nov 27  ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231/1 "Jump to the first post")
1 / 8
Nov 27 
[ 3h ago ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231/8)
##  post by Kevin13 on Nov 27 
[ Kevin13 ](https://discuss.ai.google.dev/u/kevin13)
Using a custom agent in Antigravity CLI (`agy --agent <name>`, an `agent.md` with my own system prompt and tool list) drains the Gemini weekly and 5-hour limits **4x faster** than the default agent for the same work. This matches GitHub issue [#1890](https://github.com/google-antigravity/antigravity-cli/issues/1890), which was reported on 1.5.17. I’ve confirmed it’s still there in **1.5.18**.
**Test**
  * Google AI Pro, Linux, agy 1.5.18, Gemini 4 Neon (High), interactive CLI in the same terminal
  * Two fresh conversations with identical messages: read two ~120 KB files with `view_file` and write a long review, then one follow-up
  * Quota read from `/usage` JSON (`remaining_fraction`) before and after each turn. Token cost taken from the conversation DB and priced at Neon API rates ($3/M input, $0.15/M cached, $15/M output)

  
| Custom agent  | Default agent  |  
| --- | --- |  
| API-equivalent cost  | $0.543  | $0.562  |  
| Weekly quota used  | 1.810%  | 0.469%  |  
| 5-hour quota used  | 7.24%  | 1.87%  |  
| Cost per 1% of weekly limit  | **$0.30**  | **$1.20**  |  
Each turn came out at exactly 4.0x, and the 5-hour limit shows the same 4x.
**Real impact** Since the Nov 26 reset I used about $21 of Gemini (API-equivalent, 95% cache hit rate) through custom agents. That took ~75% of my weekly limit and hit the 5-hour limit. At the default-agent rate the same work would have used ~18%. In other words, my weekly limit is worth ~$120 of usage with the default agent and only ~$30 with a custom agent.
`/usage` itself says “Quota is consumed proportionally to the cost of the tokens”, and nothing in the 1.5.17 or 1.5.18 changelog mentions a multiplier for custom agents, so this looks like a bug rather than a policy.
(The background safety monitors from [#1886](https://github.com/google-antigravity/antigravity-cli/issues/1886) also draw from the plan quota, but for me they were small, about 5% of usage.)
**Requests**
  1. Fix the custom-agent multiplier, or document it if it’s intentional.
  2. Restore the weekly quota it consumed for affected users.


If you use `--agent` (or a tool that launches agy with a custom agent) and your limits run out much faster than expected, this is likely why. The same work without `--agent` uses a quarter of the quota.
Me too
  * [ Google AI Pro (paid student plan): Antigravity Gemini 4 Neon quota ~71% below expected - ~$120/month API-equivalent vs ~$420 ](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982/2)
  * [ Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x smaller since 26 Nov 2026's reset ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181/2)


2.2k views  6 links 
Summarize
##  post by Kevin13 on Nov 27 
##  post by Kevin13 4 days ago 
##  post by Prasmit_Pradhan 4 days ago, replying to post #3 
##  post by Kevin13 3 days ago, replying to post #4 
##  post by Prasmit_Pradhan 3 days ago, replying to post #5 
##  post by Kevin13 2 days ago 
##  post by Rebbanpalli_Naveen 3 hours ago 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x smaller since 26 Nov 2026’s reset](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Severe Weekly Gemini Quota Drain After Nov 26 Update (57% Lost in ~2 Days on Google AI Pro)](https://discuss.ai.google.dev/t/bug-severe-weekly-gemini-quota-drain-after-nov-26-update-57-lost-in-2-days-on-google-ai-pro/206770) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Google AI Pro — Antigravity weekly quota draining to 0% in 2 days](https://discuss.ai.google.dev/t/bug-google-ai-pro-antigravity-weekly-quota-draining-to-0-in-2-days/207520) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Google AI Pro (paid student plan): Antigravity Gemini 4 Neon quota ~71% below expected - ~$120/month API-equivalent vs ~$420](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  1.3k  |  
|  [[Bug] Claude/GPT 5h quota hit 0% and weekly quota dropped to 50% on a single prompt after Gemini 5h limit reached](https://discuss.ai.google.dev/t/bug-claude-gpt-5h-quota-hit-0-and-weekly-quota-dropped-to-50-on-a-single-prompt-after-gemini-5h-limit-reached/206246) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |
