---
title: 'GPT-6.2 Astra reports a usage limit with 91% of the Pro weekly allowance remaining
  · Issue #65194 · openai/codex'
id: gpt-62-astra-reports-a-usage-limit-with-91-of-the-pro-weekly-allowance-remaining
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:09:04.038329Z'
updated: '2026-12-02T16:36:00.326906Z'
source: https://github.com/openai/codex/issues/65194
source_domain: github.com
fetched_at: '2026-12-02T15:09:03.892055Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: You signed in with another tab or window. Reload to refresh your session.
  You signed out in another tab or window. Re...
utility_score: 16.0
---

[Skip to content](https://github.com/openai/codex/issues/65194#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/65194) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/65194) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/65194) to refresh your session. Dismiss alert
#  GPT-6.2 Astra reports a usage limit with 91% of the Pro weekly allowance remaining #65194
Copy link
Copy link
Backlog
Backlog
[GPT-6.2 Astra reports a usage limit with 91% of the Pro weekly allowance remaining](https://github.com/openai/codex/issues/65194#top)#65194
Copy link
Labels
Something isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Dec 2, 2026](https://github.com/openai/codex/issues/65194#issue-6739916505)
Issue body actions
### What issue are you seeing?
On December 2, 2026, Codex rejected GPT-6.2 Astra turns across three threads on a ChatGPT Pro account. The weekly usage meter showed 9% used (91% remaining) around the failures. The client displayed this error:
> You’ve hit your usage limit. Try again at 3:46 PM.
The affected session metadata records Codex app-server 0.172.0 on Ubuntu 20.04 (x86_64). The model was GPT-6.2 Astra at xhigh or max reasoning effort.
All times below are UTC+8.  
| Time  | Observation  |  
| --- | --- |  
| 15:17:56–15:18:11  | Two Astra turn errors reported a 15:23 retry time.  |  
| 15:41:11–15:41:22  | Five turn errors across three threads all reported the same 15:46 retry time.  |  
| 15:46:53–15:47:45  | Previously affected threads produced assistant output again on GPT-6.2 Astra. The weekly meter still showed 9% used.  |  
The weekly usage window in the session logs was 10,080 minutes. The usage-limit snapshots at failure time had null values for the limit name, quota windows, and limit reason.
### What steps can reproduce the bug?
Observed during normal use with multiple GPT-6.2 Astra threads on one Pro account. Additional turns during the affected period received the same near-term deadline. The same model worked again in affected threads after the deadline. I haven't isolated a deterministic trigger.
### What is the expected behavior?
Requests should proceed while the weekly allowance is available and no other limit applies. If another limit applies, the message should identify it and show when requests can resume.
### Additional information
The shared, multi-minute deadline resembles [#63861](https://github.com/openai/codex/issues/63861). In this case the client explicitly displayed a usage-limit error and retry time. Could you check which limit generated the December 2 response and whether that limit can be surfaced in the client?
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Dec 2, 2026](https://github.com/openai/codex/issues/65194#event-37930803840)
  2. ### github-actions commented on Dec 2, 2026 
[on Dec 2, 2026](https://github.com/openai/codex/issues/65194#issuecomment-7338896385) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [gpt-6.2-astra: concurrent threads stall on silent multi-minute 429 back-offs (shared retry deadline) on 0.172.0 #63861](https://github.com/openai/codex/issues/63861)
_Powered by[Codex Action](https://github.com/openai/codex-action)_


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/65194)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/65194)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Something isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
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
