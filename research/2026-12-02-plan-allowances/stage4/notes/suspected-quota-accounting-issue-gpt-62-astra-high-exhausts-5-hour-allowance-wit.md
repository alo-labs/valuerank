---
title: 'Suspected quota accounting issue: GPT-6.2 Astra High exhausts 5-hour allowance
  within minutes on Plus (Work and Codex) · Issue #64983 · openai/codex'
id: suspected-quota-accounting-issue-gpt-62-astra-high-exhausts-5-hour-allowance-wit
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:09:21.401543Z'
updated: '2026-12-02T16:36:00.341426Z'
source: https://github.com/openai/codex/issues/64983
source_domain: github.com
fetched_at: '2026-12-02T15:09:21.234062Z'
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

[Skip to content](https://github.com/openai/codex/issues/64983#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/64983) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/64983) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/64983) to refresh your session. Dismiss alert
#  Suspected quota accounting issue: GPT-6.2 Astra High exhausts 5-hour allowance within minutes on Plus (Work and Codex) #64983
Copy link
Copy link
Backlog
Backlog
[Suspected quota accounting issue: GPT-6.2 Astra High exhausts 5-hour allowance within minutes on Plus (Work and Codex)](https://github.com/openai/codex/issues/64983#top)#64983
Copy link
Labels
Issues related to the Codex desktop appSomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Dec 1, 2026](https://github.com/openai/codex/issues/64983#issue-6720826946)
Last edited by terry103707-hue
Issue body actions
### Summary
On December 1, 2026, I experienced unexpectedly rapid exhaustion of my 5-hour usage allowance while using GPT-6.2 Astra High on a ChatGPT Plus subscription. I would appreciate an investigation into whether this is expected usage accounting or a quota-metering regression.
### Environment
  * Subscription: ChatGPT Plus
  * Model / reasoning effort: GPT-6.2 Astra High
  * Surfaces: ChatGPT Work and Codex desktop
  * Exact client version: not recorded


### Observed behavior
  1. **Work:** I started with the 5-hour allowance showing 100% remaining. A development task running for approximately five minutes exhausted that allowance.
  2. **Codex:** In a separate, newly created conversation later the same day, another development task reached the usage limit after **6 minutes 25 seconds**. I did not capture the starting quota percentage for this second run, so I am not claiming that it independently consumed a full allowance.


The second task involved improving an offline HTML game. Before hitting the limit, Codex read the existing handoff documentation and source, verified the baseline tests, launched three subagents (Experiments, Mechanics, Interface), and ran 1,008 programmatic gameplay simulations. It was still working on the project when access was interrupted.
The UI showed:
  * Elapsed time: 6m 25s
  * Context window: approximately 90k / 258k tokens (35% used)
  * Codex and Work usage allowance exhausted


I understand that context occupancy is not cumulative billed token usage, that subagents may incur additional usage, and that opening a new conversation does not reset shared usage limits. The simulation count is also not a count of model calls.
### Expected behavior
Usage deductions should accurately reflect actual billable model activity, including subagents and any applicable model-specific weighting. If the rapid depletion is expected under the current allowance, users should have enough usage information to understand why a short task exhausted it.
### Actual behavior
The first task reportedly consumed a fully available 5-hour allowance in about five minutes. A later Codex task also reached the shared usage limit after only 6m 25s. The UI does not provide enough per-task accounting detail to explain the depletion.
### Request for investigation
Could the team please check:
  * Whether there is a known quota-metering regression affecting Astra High or shared Work/Codex allowances.
  * Whether usage is being counted more than once across parent and subagent sessions, retries, or shared surfaces.
  * Whether this level of depletion is expected under the current Plus usage policy.
  * Whether per-task usage and model-weighted deductions can be exposed to help users diagnose such cases.


I have a screenshot of the second run and can provide redacted screenshots or diagnostic/session details through an appropriate support channel if needed. I do not have backend billing records or a controlled reproduction with subagents disabled yet.
Thank you for investigating.
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
Issues related to the Codex desktop app
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Dec 1, 2026](https://github.com/openai/codex/issues/64983#event-37828410597)
  2. ### github-actions commented on Dec 1, 2026 
[on Dec 1, 2026](https://github.com/openai/codex/issues/64983#issuecomment-7311867883) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Codex Desktop Plus: five-hour allowance exhausted ~25 minutes after reset with large inherited subagent contexts and repeated orchestration #64133](https://github.com/openai/codex/issues/64133)
     * [Luna 5-hour allowance exhausted in ~5 minutes using custom manager/subagent personas #64705](https://github.com/openai/codex/issues/64705)
     * [Codex VS Code: 100% of five-hour allowance exhausted in 34 minutes using GPT-6.1 Terra with 99.49% cached input tokens #64353](https://github.com/openai/codex/issues/64353)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
👍React with 👍1Reacted by terry103707-hue


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/64983)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/64983)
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
