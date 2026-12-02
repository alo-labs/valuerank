---
title: 'Codex Desktop Plus: five-hour allowance exhausted ~25 minutes after reset
  with large inherited subagent contexts and repeated orchestration · Issue #64133
  · openai/codex'
id: codex-desktop-plus-five-hour-allowance-exhausted-25-minutes-after-reset-with-lar
tags:
- plan-allowance-model-evidence-e73309
- part-b-report
created: '2026-12-02T15:11:40.966940Z'
updated: '2026-12-02T16:36:00.489557Z'
source: https://github.com/openai/codex/issues/64133
source_domain: github.com
fetched_at: '2026-12-02T15:11:40.504991Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'Plus user, 2026-11-26, Codex Desktop CLI 0.171.0: 5h meter 97% to limit
  in ~23 min; 207 responses, 29,483,312 raw tokens (29,030,528 cached) split across
  Sol Low parent/2 children and an Astra High child with per-agent tokens. Mixed models;
  flagged. Page not archivable (proxy 403).'
---

*Suggested by [[suspected-quota-accounting-issue-gpt-62-astra-high-exhausts-5-hour-allowance-wit]] — duplicate: Plus 5h exhausted with subagents*

[Skip to content](https://github.com/openai/codex/issues/64133#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/64133) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/64133) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/64133) to refresh your session. Dismiss alert
#  Codex Desktop Plus: five-hour allowance exhausted ~25 minutes after reset with large inherited subagent contexts and repeated orchestration #64133
Copy link
Copy link
Backlog
Backlog
[Codex Desktop Plus: five-hour allowance exhausted ~25 minutes after reset with large inherited subagent contexts and repeated orchestration](https://github.com/openai/codex/issues/64133#top)#64133
Copy link
Labels
Issues related to the Codex desktop appSomething isn't working[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[subagent](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22subagent%22)Issues involving subagents or multi-agent features
## Description
opened [on Nov 26, 2026](https://github.com/openai/codex/issues/64133#issue-6625834518)
Issue body actions
## Environment
  * Windows Codex Desktop, bundled CLI 0.171.0
  * ChatGPT Plus, standard speed configuration
  * GPT-6.2 Sol Low parent and two Sol Low subagents; later GPT-6.2 Astra High subagent


## Observed behavior
On 2026-11-26 (CST, UTC−06:00), the five-hour usage telemetry reset at 03:46:27. At 03:48:05, 97% remained. At 03:51:57 an Astra High subagent was spawned with `fork_turns: "none"`; approximately 84% remained at that point. At 04:00:28 the remaining Sol subagent completed, with approximately 41% remaining. At 04:11:11 the Astra task ended with `usage_limit_exceeded` before final delivery. The reset banner indicated 08:47 AM.
## Local JSONL analysis
Per-response token usage records were deduplicated rather than summing cumulative thread/turn counters. Between reset and rejection, 207 response records showed 29,483,312 raw tokens, including 29,441,709 input tokens, 29,030,528 cached input tokens and 41,603 output tokens (reasoning included in output). These totals include 31 auto-review calls, which are reported separately and should not count against included usage according to documentation.  
| Agent  | Calls  | Input tokens  | Output tokens  |  
| --- | --- | --- | --- |  
| Sol parent  | 22  | 4,599,690  | 2,285  |  
| Sol child 1  | 25  | 5,600,079  | 5,179  |  
| Sol child 2  | 49  | 10,940,741  | 9,691  |  
| Astra child  | 80  | 6,559,144  | 20,548  |  
The two Sol children inherited conversation history and averaged ~224K input tokens per response. The fresh Astra child began at 23,651 input tokens and grew to 112,051. Nine parent `wait_agent` invocations were associated with ~1.88M raw tokens. No new compaction was identified during the incident; identical older compaction records were inherited by multiple children. The Astra agent did substantial legitimate engineering work, but did not complete the task before the limit was reached.
## Expected behavior / request for investigation
Please investigate whether the observed rate of allowance depletion is intended under the included Plus accounting formula, whether inherited history and repeated wait/status inference are unnecessarily amplifying resource consumption, and whether there are regressions in context management or metering in this version. Raw token totals alone cannot establish an accounting defect; cached input and model weighting matter. A clear way to bound subagent context and avoid paid inference just to poll status would be helpful.
Related reports: [#37299](https://github.com/openai/codex/issues/37299) and [#55997](https://github.com/openai/codex/issues/55997). The user has retained original local logs and usage snapshots for private support investigation. No private repository contents, account identifiers, or raw logs are included in this public report.
👍React with 👍1Reacted by K Huffman
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
Issues related to the Codex desktop app
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[subagent](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22subagent%22)Issues involving subagents or multi-agent features
[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)
[on Nov 26, 2026](https://github.com/openai/codex/issues/64133#event-37362486651)
  2. ### github-actions commented on Nov 26, 2026 
[on Nov 26, 2026](https://github.com/openai/codex/issues/64133#issuecomment-7190998507) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Long-horizon multi-agent monitoring trap in 0.172.0: 3600s wait_agent cap, unhookable short functions.wait loops (62.1M tokens), and 60s polling prompt in gpt-6.2 #64090](https://github.com/openai/codex/issues/64090)
     * [[Bug] Entire 5-hour Codex quota exhausted in 8m 30s, with missing session usage records #63141](https://github.com/openai/codex/issues/63141)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  3. ### 6hn68 commented on Dec 2, 2026 
More actions
25 minutes from a fresh reset to zero is the part that rules out normal use. were those 31 auto-review calls working from one shared context, or did each one pull the whole history again?


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/64133)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/64133)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex desktop appSomething isn't working[context](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22context%22)Issues related to context management (including compaction)[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[subagent](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22subagent%22)Issues involving subagents or multi-agent features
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
