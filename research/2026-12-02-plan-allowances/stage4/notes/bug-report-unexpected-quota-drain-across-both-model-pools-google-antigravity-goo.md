---
title: 'Bug Report: Unexpected Quota Drain Across Both Model Pools - Google Antigravity
  - Google AI Developers Forum'
id: bug-report-unexpected-quota-drain-across-both-model-pools-google-antigravity-goo
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:12:19.001141Z'
updated: '2026-12-02T16:36:00.533822Z'
source: https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:12:18.304370Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Read the community guidelines  arrowforward   Browse topics by tag  arrowforward
utility_score: 14.0
---

[ Skip to main content ](https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086#main-container)  
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ Bug Report: Unexpected Quota Drain Across Both Model Pools ](https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086)
[Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)


You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086)
[ Cancel selecting ](https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086)
[ Dec 1  ](https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086/1 "Jump to the first post")
1 / 1
Dec 1 
[ 17h ago ](https://discuss.ai.google.dev/t/bug-report-unexpected-quota-drain-across-both-model-pools/208086/1)
##  post by diego_silva1 17 hours ago 
[ diego_silva1 ](https://discuss.ai.google.dev/u/diego_silva1)
Hello Antigravity Team,
I’m experiencing an abnormal quota drain following the December 1st quota reset.
My Gemini Models quota was depleted unexpectedly. More concerningly, my Claude and GPT Models quota also dropped to zero, despite not having used any models from that pool.
This suggests a potential issue with quota accounting or synchronization between the two independent model pools.
I’ve also noticed similar reports from other users experiencing unexpected quota depletion.
Please investigate my account’s usage records, restore any incorrectly deducted quota, and clarify whether this is a known issue.
This is significantly disrupting my professional development workflow.
Thank you.
[ Captura de tela 2026-12-01 185811573×383 23.3 KB ](https://d3qe71uytubmmx.cloudfront.net/original/3X/1/8/18716018a5d860fec789803b6e71d2c69e4f59aa.png "Captura de tela 2026-12-01 185811")
Me too (1)
16 views 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [[Bug] Claude/GPT 5h quota hit 0% and weekly quota dropped to 50% on a single prompt after Gemini 5h limit reached](https://discuss.ai.google.dev/t/bug-claude-gpt-5h-quota-hit-0-and-weekly-quota-dropped-to-50-on-a-single-prompt-after-gemini-5h-limit-reached/206246) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Massive Quota Consumption Across Gemini 4 and Claude Sonnet 5.5 + Weekly Quota Depletion in 90 Seconds](https://discuss.ai.google.dev/t/massive-quota-consumption-across-gemini-4-and-claude-sonnet-5-5-weekly-quota-depletion-in-90-seconds/206963) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Abnormal weekly Gemini quota drain after Dec 1 reset (64% burned in ~20h on Google AI Pro)](https://discuss.ai.google.dev/t/bug-abnormal-weekly-gemini-quota-drain-after-dec-1-reset-64-burned-in-20h-on-google-ai-pro/208320)  |  
|  [[Bug Report] Antigravity Phantom Quota Drain – Weekly & 5h Limits Dropping While App Is Completely Closed](https://discuss.ai.google.dev/t/bug-report-antigravity-phantom-quota-drain-weekly-5h-limits-dropping-while-app-is-completely-closed/208273)  |  
|  [Usage limits seem to be bugged and draining comically fast today](https://discuss.ai.google.dev/t/usage-limits-seem-to-be-bugged-and-draining-comically-fast-today/208052)  |
