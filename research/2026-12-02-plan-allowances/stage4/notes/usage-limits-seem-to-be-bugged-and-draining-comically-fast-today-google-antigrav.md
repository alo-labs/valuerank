---
title: Usage limits seem to be bugged and draining comically fast today - Google Antigravity
  - Google AI Developers Forum
id: usage-limits-seem-to-be-bugged-and-draining-comically-fast-today-google-antigrav
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:15:35.024032Z'
updated: '2026-12-02T16:36:00.742700Z'
source: https://discuss.ai.google.dev/t/208052
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:15:34.817524Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Suggested by bug-report-unexpected-quota-drain-across-both-model-pools-google-antigravity-goo
  — related Dec 1 drain r...
---

*Suggested by [[bug-report-unexpected-quota-drain-across-both-model-pools-google-antigravity-goo]] — related Dec 1 drain reports*

[ Skip to last reply ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052/10) [ Skip to top ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052/1)  
[ Skip to main content ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052#main-container)
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ Usage limits seem to be bugged and draining comically fast today ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052)
You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052)
[ Cancel selecting ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052)
215 views  10 likes  1 link  8 users 
Summarize
[ Dec 1  ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052/1 "Jump to the first post")
1 / 10
Dec 1 
[ 8h ago ](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052/10)
##  post by Farmer_Herb 21 hours ago 
[ Farmer_Herb ](https://discuss.ai.google.dev/u/farmer_herb)
Hi Google team,
fired up antigravity today to utilize the generous usage reset and my entire 5 hour window drained in about 10 minutes, started at 0 context and only made it to about 50k before the window was drained, and my weekly usage went from 100% to 70% in just that 10 minutes.
Me too (18)
215 views  10 likes  1 link  8 users 
Summarize
##  post by Retro_TR_Retro_TR 20 hours ago 
[ Retro_TR_Retro_TR ](https://discuss.ai.google.dev/u/retro_tr_retro_tr)
**[Quota Issue] Google AI Pro Gemini 4 quota draining abnormally fast on simple UI & bug-fix tasks** Hi Antigravity Team,
I am writing to report a severe regression in quota consumption on my Google AI Pro plan using Gemini 4 models. My usage allowance is now depleting far too quickly, blocking me from completing even basic, routine tasks that used to run smoothly without hitting limits.
To clarify my workload: I am not running heavy parallel agent swarms, large-scale repository refactors, or automated batch jobs. I use Antigravity strictly for straightforward **bug fixing and UI/interface adjustments**. Despite this lightweight workflow, the quota drains within a very short session and locks me out of continuing my work.
The disruption has been significant enough that I had to **subscribe and pay on a second Google account** just to finish my daily work—which defeats the purpose of paying for a Pro subscription in the first place.
Given the growing number of similar reports following the recent late-November reset, could the team please investigate whether there is a metering or weekly-cap calculation bug affecting Gemini 4 on Google AI Pro accounts? A sudden drop in effective capacity like this makes it very difficult to rely on Antigravity as a daily development environment.
**Environment details:**
  * **Plan:** Google AI Pro
  * **Primary models affected:** Gemini 4
  * **Workload:** Single-session bug fixes and UI/interface updates


##  post by Farmer_Herb 20 hours ago, replying to post #2 
##  post by Daniel_Fernandes 20 hours ago 
##  post by Otavio 16 hours ago 
##  post by Daniel_Fernandes 16 hours ago 
##  post by Dane_Wilkerson 9 hours ago 
##  post by Paradoks 9 hours ago 
##  post by Jacob6 9 hours ago 
##  post by Marty 8 hours ago 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [[Bug] Google AI Pro — Antigravity weekly quota draining to 0% in 2 days](https://discuss.ai.google.dev/t/bug-google-ai-pro-antigravity-weekly-quota-draining-to-0-in-2-days/207520) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Severe Weekly Gemini Quota Drain After Nov 26 Update (57% Lost in ~2 Days on Google AI Pro)](https://discuss.ai.google.dev/t/bug-severe-weekly-gemini-quota-drain-after-nov-26-update-57-lost-in-2-days-on-google-ai-pro/206770) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Quota Issue] Weekly limit exhausted too fast on Google AI Pro, 5-hour reset unusable](https://discuss.ai.google.dev/t/quota-issue-weekly-limit-exhausted-too-fast-on-google-ai-pro-5-hour-reset-unusable/206677) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  2.7k  |  
|  [Bug Report / Quota Drain- Google AI Pro (5 TB): 5h limit hit 0% and 29%–50% of weekly quota drained in just 2–3 prompts after Dec 1 reset + Claude UI bug](https://discuss.ai.google.dev/t/bug-report-quota-drain-google-ai-pro-5-tb-5h-limit-hit-0-and-29-50-of-weekly-quota-drained-in-just-2-3-prompts-after-dec-1-reset-claude-ui-bug/207965) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Abnormal weekly Gemini quota drain after Dec 1 reset (64% burned in ~20h on Google AI Pro)](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320)  |
