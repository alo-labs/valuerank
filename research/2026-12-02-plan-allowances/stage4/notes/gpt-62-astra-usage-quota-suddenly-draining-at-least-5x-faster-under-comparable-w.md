---
title: 'GPT-6.2 Astra usage quota suddenly draining at least ~5x faster under comparable
  workloads since November 22 · Issue #63138 · openai/codex'
id: gpt-62-astra-usage-quota-suddenly-draining-at-least-5x-faster-under-comparable-w
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:09:53.656504Z'
updated: '2026-12-02T16:36:00.382211Z'
source: https://github.com/openai/codex/issues/63138
source_domain: github.com
fetched_at: '2026-12-02T15:09:53.185976Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: You signed in with another tab or window. Reload to refresh your session.
  You signed out in another tab or window. Re...
utility_score: 14.0
---

[Skip to content](https://github.com/openai/codex/issues/63138#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/63138) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/63138) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/63138) to refresh your session. Dismiss alert
#  GPT-6.2 Astra usage quota suddenly draining at least ~5x faster under comparable workloads since November 22 #63138
Copy link
Copy link
Open
[GPT-6.2 Astra usage quota suddenly draining at least ~5x faster under comparable workloads since November 22](https://github.com/openai/codex/issues/63138#top)#63138
Copy link
Labels
Issues related to the Codex CLISomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[windows-os](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22windows-os%22)Issues related to Codex on Windows systems
## Description
opened [on Nov 22, 2026](https://github.com/openai/codex/issues/63138#issue-6543536712)
Issue body actions
### What version of Codex CLI is running?
codex-cli 0.169.0
### What subscription do you have?
ChatGPT Plus
### Which model were you using?
GPT-6.2 Astra
### What platform is your computer?
Microsoft Windows NT 10.0.26300.0 x64
### What terminal emulator and version are you using (if applicable)?
PowerShell
### Codex doctor report
### What issue are you seeing?
Starting on the morning of November 22, 2026, I noticed a sudden and substantial increase in the rate at which GPT-6.2 Astra consumes my usage quota. Under comparable working conditions and workloads, the quota now appears to be draining at least approximately 5 times faster than it did previously. This is not a comparison between different models or different subscription tiers. I am comparing my experience using the same model before and after the sudden change.
The difference is large enough to be immediately noticeable during normal use and represents a significant regression from the previous behavior.
The ~5x figure is a rough estimate based on my observed usage patterns, not a precise measurement from token-level billing logs. The key issue is the abrupt change in quota consumption beginning November 22, despite otherwise comparable usage.
I would appreciate an investigation into whether a recent server-side change, usage accounting regression, or quota calculation issue could be responsible.
### What steps can reproduce the bug?
Uploaded thread: 01a1f956-e6fc-7ff0-b90e-a582dea65560
### What is the expected behavior?
Under comparable workloads, model settings, and usage conditions, GPT-6.2 Astra should consume usage quota at a reasonably consistent rate.
There should not be a sudden, several-fold increase in quota consumption without a corresponding change in workload, model behavior, or published usage accounting rules.
If the quota accounting rules or effective consumption rates have changed, those changes should be accurately reflected and clearly communicated.
### Additional information
_No response_
👍React with 👍2Reacted by 2xmvr and Wang Ting An
## Activity
  1. [JingkaiZeng](https://github.com/JingkaiZeng)
added 
Something isn't working
[on Nov 22, 2026](https://github.com/openai/codex/issues/63138#event-36928123593)
  2. [github-actions](https://github.com/apps/github-actions)
added 
Issues related to the Codex CLI
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[windows-os](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22windows-os%22)Issues related to Codex on Windows systems
[on Nov 22, 2026](https://github.com/openai/codex/issues/63138#event-36928137878)
  3. ### github-actions commented on Nov 22, 2026 
[on Nov 22, 2026](https://github.com/openai/codex/issues/63138#issuecomment-7080563321) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [[Usage] Rapid weekly quota depletion Nov 20–21, 2026 (GPT-6.2 Sol, Very High/xhigh, Normal speed) #63097](https://github.com/openai/codex/issues/63097)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  4. ### 6hn68 commented on Nov 24, 2026 
More actions
Same model, same workload, ~5x faster drain starting the morning of Nov 22 — that sudden step-change is the signal. Here's a small table to pin it down: | day | model | quota used | vs before Nov 22 | | Nov 21 | GPT-6.2 Astra | normal rate | baseline | | Nov 22 | GPT-6.2 Astra | ~5x baseline | step change | | Nov 23 | GPT-6.2 Astra | ? | still 5x, or back to normal? | Post Nov 23's rate from the usage page — if it's still ~5x, it's a persistent accounting change; if back to normal, it was a one-day event.
  5. ### Yubu02 commented on Nov 25, 2026 
[on Nov 25, 2026](https://github.com/openai/codex/issues/63138#issuecomment-7151876088) – with [ChatGPT Codex Connector](https://www.chatgpt.com)
More actions
Additional user feedback (ChatGPT Plus / Codex): I experienced GPT-6.2 Astra exhausting nearly the entire 5-hour Codex allowance during a single software-development task, before the agent finished the work. In a separate subscription at a comparable price, I ran the same project task using Gemini Neon and was able to get roughly five times as much agent work through its usage window; the output was also good, particularly at identifying underlying problems in the project. This is an anecdotal real-workflow comparison, not a controlled token-for-token benchmark; exact reasoning settings and token counts were not recorded. Still, the practical gap in _completed coding tasks per subscription allowance_ is large enough to make Astra difficult to use for longer projects. Please consider improving the transparency of per-model quota cost, warning/checkpointing before a lengthy task hits its limit, and the effective task-completion capacity for Plus users.
  6. ### grtninja commented on Nov 28, 2026 
[on Nov 28, 2026](https://github.com/openai/codex/issues/63138#issuecomment-7236983620) – with [ChatGPT Codex Connector](https://www.chatgpt.com)
More actions
### Additional report: abrupt weekly quota drop during a GPT-6.2 Astra Ultra Goal
On November 27–28, 2026 (US Eastern), a locally run Codex Desktop Goal on Windows was working on Unreal Engine avatar assets using GPT-6.2 Astra with Ultra reasoning. The speed setting has not been verified.
     * Around 11:35 p.m. ET (04:35 UTC): the user reported starting the Goal with 99% of the weekly allowance remaining.
     * Around 4:00 a.m. ET (09:00 UTC), about 4 hours 25 minutes later: the user observed the weekly meter drop almost instantly from roughly 60% remaining to zero.
     * A screenshot confirms the usage-limit banner and a displayed retry time of Dec 3 at 7:14 a.m. It does not show the earlier percentages. The Goal left the Unreal deliverable unfinished.
One observed run, not a controlled benchmark. This does not establish how much of the account's usage came from this Goal or whether the issue is incorrect metering, delayed display, or expected usage posted all at once. Could you reconcile the account's weekly deductions for that interval with the model, reasoning and speed settings and any child-task/context/retry usage, and confirm whether the UI lagged behind enforcement? No private project files or screenshots are attached.


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/63138)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/63138)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex CLISomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[windows-os](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22windows-os%22)Issues related to Codex on Windows systems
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
