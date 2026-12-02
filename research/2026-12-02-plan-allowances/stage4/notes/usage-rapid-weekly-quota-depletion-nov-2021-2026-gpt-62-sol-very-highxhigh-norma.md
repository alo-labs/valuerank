---
title: '[Usage] Rapid weekly quota depletion Nov 20–21, 2026 (GPT-6.2 Sol, Very High/xhigh,
  Normal speed) · Issue #63097 · openai/codex'
id: usage-rapid-weekly-quota-depletion-nov-2021-2026-gpt-62-sol-very-highxhigh-norma
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:10:53.794389Z'
updated: '2026-12-02T16:36:00.443394Z'
source: https://github.com/openai/codex/issues/63097
source_domain: github.com
fetched_at: '2026-12-02T15:10:53.406381Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'Suggested by gpt-62-astra-usage-quota-suddenly-draining-at-least-5x-faster-under-comparable-w
  — duplicate: Sol xhigh ...'
---

*Suggested by [[gpt-62-astra-usage-quota-suddenly-draining-at-least-5x-faster-under-comparable-w]] — duplicate: Sol xhigh weekly depletion Nov 20-21*

[Skip to content](https://github.com/openai/codex/issues/63097#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/63097) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/63097) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/63097) to refresh your session. Dismiss alert
#  [Usage] Rapid weekly quota depletion Nov 20–21, 2026 (GPT-6.2 Sol, Very High/xhigh, Normal speed) #63097
Copy link
Copy link
Open
[[Usage] Rapid weekly quota depletion Nov 20–21, 2026 (GPT-6.2 Sol, Very High/xhigh, Normal speed)](https://github.com/openai/codex/issues/63097#top)#63097
Copy link
Labels
Issues related to the Codex desktop appSomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Nov 22, 2026](https://github.com/openai/codex/issues/63097#issue-6540160966)
Last edited by oraziocost-dev
Issue body actions
### Summary
I would like OpenAI to investigate a suspected Codex **weekly usage quota** accounting or consumption anomaly between the night of **20 November and the evening of 21 November 2026** , in the **Europe/Rome time zone (CET, UTC+1)**.
I was using **GPT-6.2 Sol** , **Very High reasoning (Italian UI: “Molto alto”; xhigh)** , and **Normal speed (not Fast)**. My weekly allowance depleted significantly faster than I usually observe with comparable work.
### Approximate timeline (Italian local time)  
| When  | Weekly quota remaining  |  
| --- | --- |  
| Night of Friday, Nov 20  | Approximately **40%**  |  
| Morning of Saturday, Nov 21  | Approximately **20%**  |  
| By the evening of Saturday, Nov 21  | **0% / exhausted**  |  
These are recollected, approximate UI readings; I do not have minute-precise timestamps or usage log evidence at this stage.
### Workload and environment
  * **Subscription:** ChatGPT Pro **$100/month, 5× Codex usage tier** , as reported by the account holder.
  * **Model selected:** GPT-6.2 Sol
  * **Reasoning effort:** Very High / “Molto alto” (xhigh; not Standard reasoning)
  * **Speed:** Normal speed (**Fast mode was not enabled** ; speed setting is separate from reasoning effort)
  * **Agents:** Usually **3–4 agents** during active work; I believe only **one agent may have remained working overnight** from Nov 20 to Nov 21.
  * **Quota affected:** Weekly Codex allowance
  * **OS / Codex app version:** Not yet supplied


I understand that multi-agent work, high reasoning effort, long contexts and retries can legitimately use more quota. However, in my experience, **similar work with this setup normally lasts roughly twice as long**. The rate of depletion felt comparable to my prior experience with a more expensive model (GPT-5.6 Sol), **but I cannot establish that the backend used or charged a different model**.
### Work performed during the affected period (additional clarification)
According to my recollection, the workload was relatively modest and consisted mainly of:
  * Reviewing **a few articles**.
  * Having another agent **draft a few articles**.
  * Having a different agent perform **a basic review of an app/project hosted on GitHub**.


This was not, to my knowledge, a particularly extensive development or bulk-generation session. I did use multiple agents, however, and recognize that their actual token usage, context sizes, tool calls, and retries may differ from the apparent size of these tasks. Please correlate the **actual per-agent activity and deductions** with the weekly meter changes rather than assuming a model-billing error.
### Expected behavior
Weekly quota usage should be consistent with the actual model, selected speed tier, executed work, token consumption, and running subagents. Any delayed/batched quota updates should be explainable.
### Actual behavior
The remaining weekly allowance fell from roughly 40% to 20% overnight and reached 0% by the following evening, unexpectedly quickly relative to similar prior sessions, despite Normal speed being selected.
### Requested investigation
Could the team please:
  1. Correlate server-side usage and weekly quota deductions for **20–21 November 2026 (Europe/Rome local time)**.
  2. Confirm the **model actually served** , reasoning effort and **Normal vs Fast speed** metering for the affected work, including all subagents.
  3. Break down cached/uncached input, output/reasoning tokens, tool calls, retries, concurrent/background sessions, and possible delayed/batched deductions.
  4. Check for duplicate metering or other accounting issues; if incorrect deductions are confirmed, **restore the incorrectly consumed allowance or provide the appropriate remedy**.
  5. Indicate how I can provide relevant **redacted diagnostics or session IDs privately** , without exposing sensitive logs publicly.


This is **a request for investigation, not proof of a billing defect**.
Potentially related reports: [#54677](https://github.com/openai/codex/issues/54677) (weekly quota jump) and [#62880](https://github.com/openai/codex/issues/62880) (rapid quota depletion with activity/status problems).
👍React with 👍1Reacted by 2xmvr
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
Issues related to the Codex desktop app
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Nov 22, 2026](https://github.com/openai/codex/issues/63097#event-36912394318)
  2. ### github-actions commented on Nov 22, 2026 
[on Nov 22, 2026](https://github.com/openai/codex/issues/63097#issuecomment-7076410188) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [[CLI][Plus][Rate Limits] Missing 5-hour limit and unusually rapid weekly quota depletion (~5% per request) #62365](https://github.com/openai/codex/issues/62365)
     * [Codex macOS: misleading work status, incomplete stop handling, and rapid quota depletion #62880](https://github.com/openai/codex/issues/62880)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  3. [oraziocost-dev](https://github.com/oraziocost-dev)
changed the title ~~[-][Usage] Unusually rapid weekly quota depletion on Nov 20–21, 2026 (GPT-6.2 Sol, Standard, Extra High)[/-]~~ [+][Usage] Rapid weekly quota depletion Nov 20–21, 2026 (GPT-6.2 Sol, Very High/xhigh, Normal speed)[/+] [on Nov 22, 2026](https://github.com/openai/codex/issues/63097#event-36912547453)
  4. ### 6hn68 commented on Nov 24, 2026 
More actions
40% on the night of Nov 20, 20% by the morning of Nov 21, 0% by that evening — with GPT-6.2 Sol on Very High and Normal speed, that overnight drop is the part worth isolating, since you note similar work normally lasts about twice as long. One-minute check: in usage, split Nov 20 night vs Nov 21 day by session and look for the single agent you think kept running overnight — if one session accounts for most of the 40→0 move, the cause is that session's retries or long context, not the daily rate. Post that session's date, model and rough token count and I'll help tell whether the burn matches the work.
  5. ### doublemover commented on Nov 24, 2026 
More actions
Experiencing something very similar, not seeing any indication of what could have caused it. Was also using Sol 6.2 on High/Xhigh, Normal speed. Just a couple threads, a very modest amount of sub agents, mostly on low and medium, working against bounded, well defined tasks. Usage felt accelerated for the first half of the day and then suddenly 45% was gone.
Compared to last week where I had several 6.2 Sol highs working quite literally around the clock for days on end, I know something is broken, and what the analytics are telling me does not match up with reality.
  6. ### 6hn68 commented on Nov 25, 2026 
More actions
same here tbh. if you still have the usage page open, does that 45% drop line up with one session or is it spread across everything?


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/63097)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/63097)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex desktop appSomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
No type
### Projects
No projects
### Milestone
No milestone
### Relationships
None yet
### Development
No branches or pull requests
### Participants
## Issue actions
  * Open in GitHub Copilot app


You can’t perform that action at this time. 
