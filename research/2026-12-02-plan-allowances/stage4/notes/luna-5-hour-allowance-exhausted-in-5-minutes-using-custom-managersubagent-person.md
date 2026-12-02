---
title: 'Luna 5-hour allowance exhausted in ~5 minutes using custom manager/subagent
  personas · Issue #64705 · openai/codex'
id: luna-5-hour-allowance-exhausted-in-5-minutes-using-custom-managersubagent-person
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:53.644385Z'
updated: '2026-12-02T16:36:00.503631Z'
source: https://github.com/openai/codex/issues/64705
source_domain: github.com
fetched_at: '2026-12-02T15:11:53.385252Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'Suggested by suspected-quota-accounting-issue-gpt-62-astra-high-exhausts-5-hour-allowance-wit
  — duplicate: Luna 5h ex...'
---

*Suggested by [[suspected-quota-accounting-issue-gpt-62-astra-high-exhausts-5-hour-allowance-wit]] — duplicate: Luna 5h exhausted*

[Skip to content](https://github.com/openai/codex/issues/64705#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/64705) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/64705) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/64705) to refresh your session. Dismiss alert
#  Luna 5-hour allowance exhausted in ~5 minutes using custom manager/subagent personas #64705
Copy link
Copy link
Duplicate
Duplicate
[Luna 5-hour allowance exhausted in ~5 minutes using custom manager/subagent personas](https://github.com/openai/codex/issues/64705#top)#64705
Copy link
Labels
Issues related to the Codex CLISomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[subagent](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22subagent%22)Issues involving subagents or multi-agent features
## Description
opened [on Nov 30, 2026](https://github.com/openai/codex/issues/64705#issue-6693328325)
Issue body actions
### What issue are you seeing?
On a Luna Codex session using a project-scoped manager/subagent persona workflow, the operator reports the five-hour usage allowance being exhausted in approximately five minutes. This is an approximate user observation, not a measured 100%-to-0% trace. The workflow has been rolled back in a proposed repository change pending investigation.
### Environment / relevant configuration
  * Codex CLI workflow, intended for a Linux host under tmux; exact CLI version, effective model identifier, manager reasoning effort and session timestamps not yet collected.
  * ChatGPT subscription; account-level concurrent activity and starting allowance not yet verified.
  * Project config: `[agents]` with `max_concurrent_threads_per_session = 3`.
  * Seven available custom specialist roles (developer, architect, reviewer, tester, maintainer, dependency, infrastructure); all specify `model_reasoning_effort = "high"` without an explicit model override. Actual number of spawned threads and their effective models are not yet verified.
  * Manager instructions direct repository inventory, bounded delegation, independent review/testing and continued work via `/goal`. Nested delegation is discouraged. No explicit context-fork policy or cumulative token budget is specified.


### Approximate reproduction (not independently reproduced)
  1. Configure custom project-scoped specialist agents as above.
  2. Start a Luna parent session and assign a repository-management goal involving specialist delegation and reviews.
  3. Observe the five-hour allowance while the workflow runs.


### Actual vs expected
Actual: reported exhaustion of the five-hour allowance in about five minutes. Expected: usage should be proportionate to actual model activity and intelligible from usage telemetry. A five-hour window is a rate-limit window, not a guarantee of five hours of continuous inference; the report concerns the unusually rapid depletion, not that distinction.
### Investigation requested
Please investigate parent/child context inheritance, repeated context processing, cache accounting, waiting/polling inference, goal continuation and possible quota-accounting discrepancies. Per-thread request/token/usage attribution would help distinguish legitimate high consumption from an accounting defect. Related: [#58898](https://github.com/openai/codex/issues/58898) and [#55997](https://github.com/openai/codex/issues/55997). No private repository URLs, session transcripts or credentials are included. Sanitized local token-count/rate-limit telemetry and exact CLI version remain to be collected; no root cause is asserted.
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
Issues related to the Codex CLI
[subagent](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22subagent%22)Issues involving subagents or multi-agent features
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Nov 30, 2026](https://github.com/openai/codex/issues/64705#event-37680829024)
  2. ### github-actions commented on Nov 30, 2026 
[on Nov 30, 2026](https://github.com/openai/codex/issues/64705#issuecomment-7274595540) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Codex Desktop Plus: five-hour allowance exhausted ~25 minutes after reset with large inherited subagent contexts and repeated orchestration #64133](https://github.com/openai/codex/issues/64133)
     * [Codex VS Code: 100% of five-hour allowance exhausted in 34 minutes using GPT-6.1 Terra with 99.49% cached input tokens #64353](https://github.com/openai/codex/issues/64353)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  3. [kostahuffman](https://github.com/kostahuffman)
closed this as [duplicate](https://github.com/openai/codex/issues?q=is%3Aissue%20state%3Aclosed%20archived%3Afalse%20reason%3Aduplicate)[on Nov 30, 2026](https://github.com/openai/codex/issues/64705#event-37684502950)


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/64705)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/64705)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex CLISomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[subagent](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22subagent%22)Issues involving subagents or multi-agent features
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
