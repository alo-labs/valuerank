---
title: 'Antigravity CLI: custom agents (--agent) use 4x the Gemini quota of the default
  agent - reproduced on 1.5.18 - Google Antigravity - Google AI Developers Forum'
id: antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent
tags:
- e3-google-s4
- e3-google-test
- google-plan-allowances-575231
created: '2026-12-17T06:59:00.075480Z'
source: https://discuss.ai.google.dev/t/206231
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-17T06:58:59.913466Z'
fetch_provider: crawl4ai
status: draft
type: note
deprecated: false
summary: Read the community guidelines  arrowforward   Browse topics by tag  arrowforward
---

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
2.8k views  8 links 
read  4 min 
[ Nov 27  ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231/1 "Jump to the first post")
1 / 10
Nov 27 
[ 14d ago ](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231/10)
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


2.8k views  8 links 
read  4 min 
##  post by Kevin13 on Nov 27 
##  post by Kevin13 on Nov 28 
##  post by Prasmit_Pradhan on Nov 29, replying to post #3 
##  post by Kevin13 on Nov 29, replying to post #4 
##  post by Prasmit_Pradhan on Nov 30, replying to post #5 
##  post by Kevin13 on Nov 30 
##  post by Rebbanpalli_Naveen on Dec 2 
##  post by toriga on Dec 3 
##  post by BlackHope on Dec 3 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x smaller since 26 Nov 2026’s reset](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  1.0k  |  
|  [[Bug] Abnormal weekly Gemini quota drain after Dec 1 reset (64% burned in ~20h on Google AI Pro)](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320)  |  1.2k  |  
|  [[Bug] Severe Weekly Gemini Quota Drain After Nov 26 Update (57% Lost in ~2 Days on Google AI Pro)](https://discuss.ai.google.dev/t/bug-severe-weekly-gemini-quota-drain-after-nov-26-update-57-lost-in-2-days-on-google-ai-pro/206770) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Google AI Ultra ($200/mo) — Severe Real-Time Weekly Quota Drain (30–50% in One 5h Window) After Dec 1 Reset](https://discuss.ai.google.dev/t/bug-google-ai-ultra-200-mo-severe-real-time-weekly-quota-drain-30-50-in-one-5h-window-after-dec-1-reset/208583) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  2.1k  |  
|  [Laintext [Bug] Severe Weekly Gemini Quota Drain After Dec 1 Reset — 70% Burned in <15h on Basic Python Scripting](https://discuss.ai.google.dev/t/laintext-bug-severe-weekly-gemini-quota-drain-after-dec-1-reset-70-burned-in-15h-on-basic-python-scripting/208084)  |
