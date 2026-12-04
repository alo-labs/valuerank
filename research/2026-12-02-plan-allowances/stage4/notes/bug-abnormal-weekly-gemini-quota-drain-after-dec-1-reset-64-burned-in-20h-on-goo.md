---
title: '[Bug] Abnormal weekly Gemini quota drain after Dec 1 reset (64% burned in
  ~20h on Google AI Pro) - Google Antigravity - Google AI Developers Forum'
id: bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-goo
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:12.553489Z'
updated: '2026-12-02T16:36:00.461213Z'
source: https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:11:12.220424Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Read the community guidelines  arrowforward   Browse topics by tag  arrowforward
utility_score: 16.0
---

[ Skip to main content ](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320#main-container)  
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ [Bug] Abnormal weekly Gemini quota drain after Dec 1 reset (64% burned in ~20h on Google AI Pro) ](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320)
You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320)
[ Cancel selecting ](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320)
##  post by Speer_Albert 6 hours ago 
[ Speer_Albert ](https://discuss.ai.google.dev/u/speer_albert)
Hi Antigravity team,
Since the December 1 reset, my Gemini weekly quota has been draining abnormally fast even with normal daily coding.
Environment:
  * Plan: Google AI Pro (paid)
  * Client: Antigravity v2.37.0
  * Models used: Gemini 4 Neon, Gemini 4 Carbon


What happened: Between the evening of Dec 1 and the morning of Dec 2 (UTC+8), I was just doing regular everyday coding—the same workload I used to run without issues. Yet in only about 20 hours after the reset, my Gemini weekly quota already dropped to 36% remaining (64% burned).
At this rate, the weekly limit will lock me out well before the 7-day cycle ends, making the 5-hour refresh unusable. I have attached a screenshot of my View Usage panel below.
Could the team check if there is still a quota metering bug affecting Pro accounts after the Dec 1 reset, and consider resetting the affected weekly quotas? Thanks.
Me too (4)
49 views 
Summarize
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [[Bug] Abnormal 60% weekly quota drain in a few hours on Gemini Carbon (Google AI Pro)](https://discuss.ai.google.dev/t/bug-abnormal-60-weekly-quota-drain-in-a-few-hours-on-gemini-carbon-google-ai-pro/208159) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Google AI Pro — Abnormal Weekly Quota Drain & 5-Hour Window Lockout After Dec 1 Update](https://discuss.ai.google.dev/t/bug-google-ai-pro-abnormal-weekly-quota-drain-5-hour-window-lockout-after-dec-1-update/208419) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Weekly Gemini Models quota drained to 3% after updating to v2.36.0 (Google AI Pro)](https://discuss.ai.google.dev/t/weekly-gemini-models-quota-drained-to-3-after-updating-to-v2-36-0-google-ai-pro/207594)  |  
|  [[Bug] Severe Weekly Gemini Quota Drain After Nov 26 Update (57% Lost in ~2 Days on Google AI Pro)](https://discuss.ai.google.dev/t/bug-severe-weekly-gemini-quota-drain-after-nov-26-update-57-lost-in-2-days-on-google-ai-pro/206770) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Google AI Pro: Gemini weekly limit NOT reset to 100% after Dec 1 reset, but refresh timer was pushed back to 6d 6h](https://discuss.ai.google.dev/t/bug-google-ai-pro-gemini-weekly-limit-not-reset-to-100-after-dec-1-reset-but-refresh-timer-was-pushed-back-to-6d-6h/208160) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |
