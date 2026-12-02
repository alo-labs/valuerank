---
title: Gemini 4 Neon and Orchestrator (Neon) are now available in Google Antigravity
  - Google Antigravity - Google AI Developers Forum
id: gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity-goog
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:10:32.871481Z'
updated: '2026-12-02T16:36:00.426189Z'
source: https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:10:32.548015Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Suggested by gemini-4-neon-is-now-antigravitys-default-on-pro-and-ultra-who-gets-it-and-the-c
  — Google forum announce...
utility_score: 15.0
---

*Suggested by [[gemini-4-neon-is-now-antigravitys-default-on-pro-and-ultra-who-gets-it-and-the-c]] — Google forum announcement, cited primary*

[ Skip to last reply ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301/8) [ Skip to top ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301/1)  
[ Skip to main content ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301#main-container)
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ Gemini 4 Neon and Orchestrator (Neon) are now available in Google Antigravity ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301)
[Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)


You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301)
[ Cancel selecting ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301)
6.0k views  3 links  6 users 
Summarize
[ Nov 18  ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301/1 "Jump to the first post")
1 / 7
Nov 18 
[ 7d ago ](https://discuss.ai.google.dev/t/gemini-4-neon-and-orchestrator-neon-are-now-available-in-google-antigravity/202301/8)
##  post by rody on Nov 18 
Regular 
Hi everyone,
Gemini 4 Neon is rolling out today in the Antigravity app, Antigravity CLI, and Antigravity IDE Extensions. Neon sits between Gemini 4 Carbon (deepest long-horizon work) and Gemini 4 Hydrogen (fast everyday execution), and it becomes the default model for new conversations on plans that include it.
**Why try Neon**
  * Built for daily coding and agent work: repo-level edits, debugging, refactoring, and multi-step instructions, with the lowest fabrication rate we have measured in Antigravity testing.
  * #1 on the Artificial Analysis Coding Agent Index (58.6) and #3 overall on the Artificial Analysis Intelligence Index (61, at Extra High).
  * At its default High thinking level, about 32% lower cost per task than Carbon, so your quota goes further.
  * Four thinking levels: Low, Medium, High (default), and Extra. In the CLI: `--model gemini-4-neon-xhigh` or `--effort xhigh`.
  * Context window of up to 512K tokens in Antigravity.


**Orchestrator (Neon)**
Orchestrator pairs two Gemini 4 models in one conversation. With Orchestrator (Neon), Neon plans and reviews, and Hydrogen does the implementation work: code edits, package updates, and test runs. If Hydrogen gets stuck, it hands control back to Neon to inspect the state, fix the plan, and continue. You get Neon’s judgment where it matters and Hydrogen’s speed everywhere else. Select **Orchestrator (Neon)** in the model selector under the prompt box.
**Who gets what**  
| **Plan**  | **Gemini 4 Neon**  | **Orchestrator (Neon)**  |  
| --- | --- | --- |  
| Free and Google AI Plus  | Not included  | Not included  |  
| Google AI Pro (paid)  | Included  | Included  |  
| Google AI Pro (trial)  | Only on trials with eligible premium devices  | Only on trials with eligible premium devices  |  
| Google AI Ultra  | Included  | Included  |  
| Enterprise  | Included through Gemini for business  | Not included  |  
If you are on a Google AI Pro trial and want to switch to a paid plan, you can [submit a request](https://one.google.com/support). The full model and plan table is on the [Choose a model](https://antigravity.google/docs/models) page.
Read more in the [launch post](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity). If you hit a problem with Neon or Orchestrator, reply in a new topic with your Antigravity version, plan, and the model you selected so we can follow up.
Happy building, The Google Antigravity team
Me too
6.0k views  3 links  6 users 
Summarize
##  post by Devjay on Nov 19 
##  post by Rebbanpalli_Naveen on Nov 20 
##  post by jwin on Nov 22 
##  post by Devjay on Nov 22, replying to post #3 
##  post by Kasempiternal on Nov 23 
##  post by Max_Lunau on Nov 25 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [Gemini 4 Neon missing despite active Google AI Pro plan](https://discuss.ai.google.dev/t/gemini-4-neon-missing-despite-active-google-ai-pro-plan/203511) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Google AI Ultra] Gemini 4 Neon, Carbon and Argon missing in Antigravity CLI](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-4-neon-carbon-and-argon-missing-in-antigravity-cli/205355) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Gemini 4 Neon and Hydrogen unavailable in Antigravity 2.34.0 on Google AI Pro (work on web)](https://discuss.ai.google.dev/t/gemini-4-neon-and-hydrogen-unavailable-in-antigravity-2-34-0-on-google-ai-pro-work-on-web/203602) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Gemini 4 Neon/Hydrogen/Argon is currently available to paid Pro and Ultra subscribers](https://discuss.ai.google.dev/t/gemini-4-neon-hydrogen-argon-is-currently-available-to-paid-pro-and-ultra-subscribers/202536) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  2.4k  |  
|  [Gemini 4 Neon unavailable in Antigravity despite active Google AI Pro subscription](https://discuss.ai.google.dev/t/gemini-4-neon-unavailable-in-antigravity-despite-active-google-ai-pro-subscription/204238) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  1.2k  |
