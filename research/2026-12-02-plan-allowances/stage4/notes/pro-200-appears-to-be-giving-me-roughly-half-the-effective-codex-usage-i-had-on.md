---
title: Pro 200 appears to be giving me roughly half the effective Codex usage I had
  on Pro 100 - Codex - OpenAI Developer Community
id: pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:12:52.164624Z'
updated: '2026-12-02T16:36:00.583426Z'
source: https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104
source_domain: community.openai.com
fetched_at: '2026-12-02T15:12:51.985717Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'OpenAI community thread opened 2026-10-03 by horton.william88: Pro 200 on
  gpt-5.6-sol, 5.9M reported tokens = about 43% of weekly meter vs 24.8M tokens on
  Pro 100. Token counts only, pre-6.2 model.'
---

*Suggested by [[chatgpt-pro-100-is-really-26x-plus-not-5x-finops-llm]] — forum user report of Pro 200 vs Pro 100 effective Codex usage*

[ Skip to main content ](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104#main-container)
#  [ Pro 200 appears to be giving me roughly half the effective Codex usage I had on Pro 100 ](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104)
[Codex](https://community.openai.com/c/codex/37)


You have selected **0** posts.
[ Select all ](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104)
[ Cancel selecting ](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104)
1.6k views  14 likes 
Summarize
[ Oct 3  ](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104/1 "Jump to the first post")
1 / 9
Oct 3 
[ ](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104/10)
##  post by horton.william88 on Oct 3 
[ horton.william88 ](https://community.openai.com/u/horton.william88)
[ ](https://community.openai.com/t/pro-200-appears-to-be-giving-me-roughly-half-the-effective-codex-usage-i-had-on-pro-100/1403104 "Post date")
I recently upgraded from ChatGPT Pro 100 to the new Pro 200 plan, and after reviewing my local Codex logs, my observed usage suggests that I am getting roughly half the effective Codex capacity I was getting on Pro 100.
Before upgrading, I was on Pro 100 and had exhausted my available Codex usage. I upgraded to Pro 200 on September 29. The upgrade reset my weekly agentic allowance to 100%, and I began using Codex again at approximately 3:47 PM Central that day.
I reviewed my local VS Code/Codex logs, including the “tokens used” value Codex reports after each run.
My logs show:
Pro 100 — September 17 through September 24:
  * 164 Codex runs
  * Approximately 24.8 million total reported tokens
  * I reached my usage limit on September 24


Pro 200 — September 29 at approximately 3:47 PM through September 30 at approximately 7:00 AM:
  * 42 Codex runs
  * Approximately 5.9 million total reported tokens
  * All 42 runs used gpt-5.6-sol
  * My weekly meter showed 57% remaining, meaning approximately 43% had been consumed


The Pro 200 numbers are what concern me.
If 5.9 million reported tokens corresponded to 43% of the weekly meter, a simple proportional calculation gives an implied total of approximately 13.7 million tokens:
5.9M ÷ 0.43 ≈ 13.7M
For comparison, my Pro 100 logs show approximately 24.8 million reported tokens over the September 17–24 period before I reached the limit on September 24.
13.7M is only about 55% of 24.8M.
So, on a simple token-for-meter comparison, my Pro 200 experience is tracking at only about 55% of the effective usage I observed on Pro 100 — in other words, roughly half — even though Pro 200 costs twice as much.
1.6k views  14 likes 
Summarize
##  post by merefield on Oct 3 
##  post by horton.william88 on Oct 3, replying to post #2 
##  post by merefield on Oct 3 
##  post by horton.william88 on Oct 3 
##  post by martin85 on Oct 4 
##  post by jb510 on Oct 6 
##  post by merefield on Oct 6, replying to post #8 
##  Closed on Oct 9 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [Are Codex Pro limits now stricter after the recent update too?](https://community.openai.com/t/are-codex-pro-limits-now-stricter-after-the-recent-update-too/1364809) [Codex CLI](https://community.openai.com/c/codex/codex-cli/39)

 |  5.7k  |  
|   |  7.3k  |  
|  [Codex - Usage after the limit reset update, single prompt eats 7% of weekly limits - Plus tier](https://community.openai.com/t/codex-usage-after-the-limit-reset-update-single-prompt-eats-7-of-weekly-limits-plus-tier/1365284)  |  13.6k  |  
|  [Sudden Change in Codex Usage Consumption Compared to Previous Levels](https://community.openai.com/t/sudden-change-in-codex-usage-consumption-compared-to-previous-levels/1366148) [Codex CLI](https://community.openai.com/c/codex/codex-cli/39)

 |  1.0k  |  
|  [ChatGPT Pro usage limits have dropped significantly](https://community.openai.com/t/chatgpt-pro-usage-limits-have-dropped-significantly/1389324) [Codex](https://community.openai.com/c/codex/37)

 |  5.5k  |  
Developer Community 
Connect with other developers building with the OpenAI Platform. 


Developer Resources 


[ Terms & policies ](https://openai.com/policies) [ Privacy policy ](https://openai.com/policies/privacy-policy)
