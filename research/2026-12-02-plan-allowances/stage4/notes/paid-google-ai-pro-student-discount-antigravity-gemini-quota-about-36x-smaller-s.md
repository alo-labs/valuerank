---
title: 'Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x
  smaller since 26 Nov 2026''s reset - Google Antigravity - Google AI Developers Forum'
id: paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-36x-smaller-s
tags:
- plan-allowance-model-evidence-e73309
- part-b-candidate
created: '2026-12-02T15:15:13.464604Z'
updated: '2026-12-02T16:36:00.724187Z'
source: https://discuss.ai.google.dev/t/206181
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:15:13.238358Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: '12HCL (2026-11-27), paid Google AI Pro student discount, Antigravity CLI
  1.5.18, Neon High: poster-computed at list price ($3/$15 per M, cached 5%): about
  $1.10 per 1% weekly on 23-25 Nov vs about $0.31 since 26 Nov 13:21 UTC+5; full 5h
  about $29 vs about $8. Post 3: drop traced to custom agent (agy acp --agent), default
  agent unaffected; Kevin13 post 2 attributes to 4x custom-agent billing (reverted
  2026-11-30). So the $1.10 figure is default-agent; $0.31 is custom-agent 4x.'
---

*Suggested by [[bug-report-severe-weekly-quota-scaling-bug-possible-ultra-5x-entitlement-desync]] — Pro Neon measured dollars*

[ Skip to main content ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181#main-container)  
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x smaller since 26 Nov 2026’s reset ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181)
[Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)


You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181)
[ Cancel selecting ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181)
[ Nov 27  ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181/1 "Jump to the first post")
1 / 3
Nov 27 
[ 5d ago ](https://discuss.ai.google.dev/t/paid-google-ai-pro-student-discount-antigravity-gemini-quota-about-3-6x-smaller-since-26-nov-2026s-reset/206181/3)
##  post by 12HCL on Nov 27 
[ 12HCL ](https://discuss.ai.google.dev/u/12hcl)
Subject: Paid Google AI Pro (student discount): Antigravity Gemini quota about 3.6x smaller since 26 Nov 2026
Plan: Google AI Pro, paid, student discount. Antigravity shows “Google AI Pro”. Client: Antigravity CLI 1.5.18. Model: Gemini 4 Neon (High). Same workload before and after, the drop began with the early weekly reset Google gave on 26 Nov (my week was due to end 1 Dec). Four earlier early resets (18, 21, 24 Nov) did not change it.
What changed Starting with the weekly window that began on 26 Nov 2026 at 13:21 (UTC+5), the same requests use about 3.6 times more of both Gemini limits than on 23-25 Nov.
Measured at Gemini 4 Neon API list prices ($3 / $15 per million tokens, cached input at 5%):

```
                           23-25 Nov          since 26 Nov 13:21

```

per 1% of the 5-hour limit $0.26 - $0.34 $0.076 - $0.114 full 5-hour limit about $29 about $8 (41-53 requests) per 1% of the weekly limit about $1.10 about $0.31 full weekly limit about $110 about $31
Examples
  * 25 Nov: $18.39 of Neon used 16% of the weekly limit.
  * 26 Nov: $15.90 of Neon (97 requests) used 50% of the weekly limit.
  * 27 Nov: $9.12 of Neon (44 requests) used 30% of the weekly limit, and one 5-hour limit was used up by $7.73 (41 requests).


Not the cause
  * Usage pattern: same model and effort, about 50-70k input tokens and about 4k output tokens per request before and after.
  * Other users: every rise in the meter matches my own logged requests.
  * Account: a second account in my family group shows the identical meter and reset times.
  * Claude/third-party quota in Antigravity is unaffected.


Questions
  1. Is my account on the correct Antigravity quota tier for a paid Google AI Pro plan?
  2. Did Gemini limits for student-discount AI Pro plans change on or about 26 Nov 2026? If so, where is that documented?
  3. If this is an entitlement error, please re-sync my account.


A similar report from another paid student-plan user:
Me too (5)
629 views  2 links 
Summarize
##  post by Kevin13 on Nov 27 
##  post by 12HCL on Nov 27, replying to post #2 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [Google AI Pro (paid student plan): Antigravity Gemini 4 Neon quota ~71% below expected - ~$120/month API-equivalent vs ~$420](https://discuss.ai.google.dev/t/google-ai-pro-paid-student-plan-antigravity-gemini-4-neon-quota-71-below-expected-120-month-api-equivalent-vs-420/205982) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  1.3k  |  
|  [Antigravity CLI: custom agents (–agent) use 4x the Gemini quota of the default agent - reproduced on 1.5.18](https://discuss.ai.google.dev/t/antigravity-cli-custom-agents-agent-use-4x-the-gemini-quota-of-the-default-agent-reproduced-on-1-5-18/206231) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  2.2k  |  
|  [[Bug] Severe Weekly Gemini Quota Drain After Nov 26 Update (57% Lost in ~2 Days on Google AI Pro)](https://discuss.ai.google.dev/t/bug-severe-weekly-gemini-quota-drain-after-nov-26-update-57-lost-in-2-days-on-google-ai-pro/206770) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Laintext [Bug] Severe Weekly Gemini Quota Drain After Dec 1 Reset — 70% Burned in <15h on Basic Python Scripting](https://discuss.ai.google.dev/t/laintext-bug-severe-weekly-gemini-quota-drain-after-dec-1-reset-70-burned-in-15h-on-basic-python-scripting/208084)  |  
|  [Usage limits seem to be bugged and draining comically fast today](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052)  |
