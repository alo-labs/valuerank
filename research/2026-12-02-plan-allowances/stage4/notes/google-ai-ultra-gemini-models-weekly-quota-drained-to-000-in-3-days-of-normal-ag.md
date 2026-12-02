---
title: 'Google AI Ultra: GEMINI MODELS weekly quota drained to 0.00% in ~3 days of
  normal agy use; error tells an active Ultra subscriber to upgrade (Error ID f3ce1100-…-35842)
  - Google Antigravity - Google AI Developers Forum'
id: google-ai-ultra-gemini-models-weekly-quota-drained-to-000-in-3-days-of-normal-ag
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:02.553954Z'
updated: '2026-12-02T16:36:00.452572Z'
source: https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267
source_domain: discuss.ai.google.dev
fetched_at: '2026-12-02T15:11:02.314141Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Read the community guidelines  arrowforward   Browse topics by tag  arrowforward
utility_score: 16.0
---

[ Skip to main content ](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267#main-container)  
#  Build with Google AI Forum 
[ Read the community guidelines  _arrow_forward_ ](https://discuss.ai.google.dev/faq) [ Browse topics by tag  _arrow_forward_ ](https://discuss.ai.google.dev/tags)
Hi Everyone,
Starting June 19, 2026, the Gemini API will stop accepting requests from unrestricted API keys to prevent unauthorized usage and billing risks.
If your Google Cloud project has the Gemini API enabled and contains unrestricted keys, please restrict them immediately.
###  [](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267#p-311902-what-to-do-1)What to do:
  * Option 1 (Restrict existing keys): Go to [Google Cloud Credentials](https://console.cloud.google.com/apis/credentials), select your key, and under API restrictions, restrict it to Gemini API ([generativelanguage.googleapis.com](http://generativelanguage.googleapis.com)).
  * Option 2 (New keys): Generate new restricted keys in [Google AI Studio](https://aistudio.google.com/app/apikey) and update your code.


Note: Keys generated directly in AI Studio are restricted to the Gemini API by default.
#  [ Google AI Ultra: GEMINI MODELS weekly quota drained to 0.00% in ~3 days of normal agy use; error tells an active Ultra subscriber to upgrade (Error ID f3ce1100-…-35842) ](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267)
[Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)


You have selected **0** posts.
[ Select all ](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267)
[ Cancel selecting ](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267)
[ Nov 20  ](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267/1 "Jump to the first post")
1 / 2
Nov 20 
[ 7d ago ](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267/2)
##  post by BryanORourke on Nov 20 
[ BryanORourke ](https://discuss.ai.google.dev/u/bryanorourke)
Hello Google Antigravity Team,
I am reporting a suspected weekly quota accounting/multiplier bug on an active **Google AI Ultra ($199.99/mo)** subscription (~2 weeks old) while using **Gemini 4 Neon** in the Antigravity CLI (`agy`) on Windows 11.
###  [](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267#p-377071-summary-of-the-issue-1)Summary of the Issue
During normal coding and development work in a local repository, my `GEMINI MODELS` weekly quota pool collapsed prematurely to `0.00%`, disabling my 5-hour rolling window and triggering a ~4.4-day lockout (`105h 41m 26s` at initial trigger, currently `98h 16m` remaining).
Notably:
  1. The CLI error message explicitly prompts me to upgrade (`"Please upgrade your subscription to increase your limits"`), even though `/usage` confirms my Ultra tier entitlement is active (displaying `Gemini 4 Carbon` and `Claude Opus 5.5`).
  2. At the same time, my `CLAUDE AND GPT MODELS` pool shows **45.48% weekly remaining** and **100.00% 5-hour remaining**. The two pools are on different weekly cycles (Gemini refreshes in 98h 16m, Claude/GPT in 160h 47m), so this is not a like-for-like comparison, but the Gemini pool’s exhaustion within roughly 3 days of normal use may indicate a misapplied Ultra multiplier on the `GEMINI MODELS` bucket following the Gemini 4 Neon rollout.


###  [](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267#p-377071-environment-account-details-2)Environment & Account Details
  * **OS:** Windows 11 (PowerShell 7+)
  * **Client:** Antigravity CLI (`agy`)
  * **Subscription Tier:** Google AI Ultra ($199.99/mo — subscribed ~2 weeks ago)
  * **Model Used:** Gemini 4 Neon
  * **Error ID:** `f3ce1100-230e-45b2-b14c-7dc76589a468-35842`


###  [](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267#p-377071-exact-error-message-3)Exact Error Message

```
Individual quota reached. Please upgrade your subscription to increase your limits. Resets in 105h41m26s.
Error ID: f3ce1100-230e-45b2-b14c-7dc76589a468-35842

```

###  [](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267#p-377071-usage-readout-4)`/usage` Readout

```
GEMINI MODELS
Models within this group: Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Argon, Gemini 4 Hydrogen, Orchestrator (Neon), Orchestrator (Carbon), Orchestrator (Argon), Gemini 3.8 Flash
Weekly Limit Remaining
[░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░] 0.00%
Refreshes in 98h 16m
Five Hour Limit Remaining
Disabled: You have hit your weekly limit, the 5-hour limit does not currently apply. Your weekly limit will fully refresh in 4 days, 2 hours.

CLAUDE AND GPT MODELS
Models within this group: Claude Opus 5.5, Claude Sonnet 5.5, GPT-OSS 120B
Weekly Limit Remaining
[███████████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░] 45.48%
Refreshes in 160h 47m
Five Hour Limit Remaining
[██████████████████████████████████████████████████] 100.00%
Quota available

```

###  [](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-models-weekly-quota-drained-to-0-00-in-3-days-of-normal-agy-use-error-tells-an-active-ultra-subscriber-to-upgrade-error-id-f3ce1100-35842/203267#p-377071-request-for-review-5)Request for Review
Could the team please inspect Error ID `f3ce1100-230e-45b2-b14c-7dc76589a468-35842` and audit my account’s `GEMINI MODELS` weekly bucket to verify:
  1. Whether my Google AI Ultra multiplier is properly applied to the new Gemini 4 Neon token accounting, or if requests are being metered against a lower/baseline weekly cap.
  2. Whether my `GEMINI MODELS` weekly quota can be reset/resynced so I am not locked out of all Gemini 4 and Orchestrator models for the next 4+ days.


Thank you!
Me too (1)
225 views  1 link 
Summarize
##  post by Rebbanpalli_Naveen on Nov 25 
Reply
###  Related topics   
Topic list, column headers with buttons are sortable.  
|  Topic   |  Replies   |  Views   |  Activity   |  
| --- | --- | --- | --- |  
|  [[Bug] Individual quota reached (429) with ~157h reset timer persists on Gemini models after upgrading to Google AI Ultra](https://discuss.ai.google.dev/t/bug-individual-quota-reached-429-with-157h-reset-timer-persists-on-gemini-models-after-upgrading-to-google-ai-ultra/205930)  |  
|  [[Google AI Ultra] Gemini 4 Neon, Carbon and Argon missing in Antigravity CLI](https://discuss.ai.google.dev/t/google-ai-ultra-gemini-4-neon-carbon-and-argon-missing-in-antigravity-cli/205355) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [Upgrade from AI Pro to AI Ultra, limit did not reset](https://discuss.ai.google.dev/t/upgrade-from-ai-pro-to-ai-ultra-limit-did-not-reset/207546) [Gemini API](https://discuss.ai.google.dev/c/gemini-api/4)

 |  
|  [[Bug] Instant ~48% 5-hour & severe weekly quota drain after agent execution error on Gemini 4 Neon (v2.36.0)](https://discuss.ai.google.dev/t/bug-instant-48-5-hour-severe-weekly-quota-drain-after-agent-execution-error-on-gemini-4-neon-v2-36-0/206348) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |  
|  [[Bug] Claude/GPT 5h quota hit 0% and weekly quota dropped to 50% on a single prompt after Gemini 5h limit reached](https://discuss.ai.google.dev/t/bug-claude-gpt-5h-quota-hit-0-and-weekly-quota-dropped-to-50-on-a-single-prompt-after-gemini-5h-limit-reached/206246) [Google Antigravity](https://discuss.ai.google.dev/c/antigravity/64)

 |
