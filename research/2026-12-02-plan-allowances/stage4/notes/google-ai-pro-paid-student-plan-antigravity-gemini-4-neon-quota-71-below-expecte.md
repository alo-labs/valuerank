---
title: 'Google AI Pro (paid student plan): Antigravity Gemini 4 Neon quota ~71% below
  expected - ~$120/month API-equivalent vs ~$420 - Google Antigravity - Google AI
  Developers Forum'
id: google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expecte
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:15:03.642046Z'
updated: '2026-12-02T16:36:00.718206Z'
source: https://discuss.ai.google.dev/t/205982
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:15:03.514600Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'Kevin13, Google AI Pro, agy CLI, Neon High: 305 requests, 2.0M uncached
  + 41.3M cached + 0.52M output = $19.97 API priced = 72% of weekly (custom-agent
  4x rate). Later default-agent A/B: $0.56 -> 0.469% weekly; $1.20 per 1% weekly after
  4x revert (2026-11-30, agy 1.5.20).'
---

*Suggested by [[bug-report-severe-weekly-quota-scaling-bug-possible-ultra-5x-entitlement-desync]] — Pro Neon measured dollars/tokens*

[ Skip to main content ](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982#main-container)  
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ Google AI Pro (paid student plan): Antigravity Gemini 4 Neon quota ~71% below expected - ~$120/month API-equivalent vs ~$420 ](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982)
[Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)


You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982)
[ Cancel selecting ](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982)
1.3k views  6 links 
[ Nov 27  ](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982/1 "Jump to the first post")
1 / 6
Nov 26 
[ 2d ago ](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982/6)
##  post by Kevin13 on Nov 27 
[ Kevin13 ](https://discuss.ai.google.dev/u/kevin13)
Hi all,
I’m a paying Google AI Pro subscriber (paid India student plan). My Antigravity Gemini quota runs out far faster than what other AI Pro users report, and I’d like to know whether this is a bug or an undocumented limit.
**What I measured** (since my weekly reset at 3 PM IST, Nov 26, almost entirely Gemini 4 Neon High in the Antigravity CLI):
  * 305 requests
  * 2.0M uncached input tokens
  * 41.3M cached input tokens (95.5% cache hit rate)
  * 0.52M output tokens (thinking included)


I priced every request from Antigravity’s own local token logs at Google’s published Neon API rates ($3/M input, $0.15/M cached input, $15/M output). This is an exact per-request sum, not an estimate: **$19.97**.
**Quota consumed:**
  * That ~$20 used **72%** of my weekly Gemini limit, so the full week is worth about **$28** , roughly **$120/month**
  * The 5-hour limit ran out after about **$7.40**


**What I expected:** @AdamHolterererAdamHoltererer on X measured Gemini 4 Neon on AI Pro at 21x the plan price, about **$420/month** : <com/AdamHoltererer/status/2124931049327083971>
So I’m getting **about 71% less** than expected. Put the other way, the expected allowance is **about 3.5x** what I actually get.
My Claude/GPT quota looks normal; only Gemini seems off. I couldn’t find anything from Google saying the paid student plan gets lower Antigravity limits.
**Questions:**
  1. Do paid student AI Pro members get lower Antigravity Gemini limits than regular AI Pro members? If so, where is this documented?
  2. If not, could someone from the team check whether my account is on the wrong quota tier?


If you’re on the paid student plan (or regular AI Pro) and have measured your own Neon usage, please share your numbers.
I’ve also opened a Google One support case: 2-4459000042071.
My quota screen right after hitting the 5-hour limit:
[ Screenshot From 2026-11-27 05-34-121125×760 48.5 KB ](https://d3qe71uytubmmx.cloudfront.net/original/3X/a/7/a715dbe1e085644ba7251d345a1a84d991848732.png "Screenshot From 2026-11-27 05-34-12")
Me too (7)
  * [ Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x smaller since 26 Nov 2026's reset ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181)


1.3k views  6 links 
##  post by Kevin13 on Nov 27 
##  post by Rebbanpalli_Naveen on Nov 27 
##  post by Kevin13 on Nov 27, replying to post #3 
##  post by Kevin13 4 days ago 
##  post by Kevin13 2 days ago 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x smaller since 26 Nov 2026’s reset](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Antigravity Weekly Quota unexpectedly collapsed to 6% (Family Plan) — Bug or Shared Pool?](https://discuss.ai.google.dev/t/antigravity-weekly-quota-unexpectedly-collapsed-to-6-family-plan-bug-or-shared-pool/191634) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  1.0k  |  
|  [Antigravity CLI: custom agents (–agent) use 4x the Gemini quota of the default agent - reproduced on 1.5.18](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  2.2k  |  
|  [Paid Google AI Pro account still shows “Antigravity Starter Quota” in CLI 1.5.19 — Gemini 4 Neon missing](https://discuss.ai.google.dev/t/paid-google-ai-pro-account-still-shows-antigravity-starter-quota-in-cli-1-5-19-gemini-4-neon-missing/206565) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Google AI Ultra] Gemini 4 Neon, Carbon and Argon missing in Antigravity CLI](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-4-neon-carbon-and-argon-missing-in-antigravity-cli/205355) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |
