---
title: 'Severe weekly allowance regression — GPT-6 Astra High/Fast exhausts weekly
  quota in one day · Issue #55348 · openai/codex'
id: severe-weekly-allowance-regression-gpt-6-astra-highfast-exhausts-weekly-quota-in
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:10:07.472236Z'
updated: '2026-12-02T16:36:00.392167Z'
source: https://github.com/openai/codex/issues/55348
source_domain: github.com
fetched_at: '2026-12-02T15:10:07.284267Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: You signed in with another tab or window. Reload to refresh your session.
  You signed out in another tab or window. Re...
utility_score: 8.0
---

[Skip to content](https://github.com/openai/codex/issues/55348#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/55348) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/55348) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/55348) to refresh your session. Dismiss alert
#  Severe weekly allowance regression — GPT-6 Astra High/Fast exhausts weekly quota in one day #55348
Copy link
Copy link
Open
[Severe weekly allowance regression — GPT-6 Astra High/Fast exhausts weekly quota in one day](https://github.com/openai/codex/issues/55348#top)#55348
Copy link
Labels
Issues related to the Codex desktop appSomething isn't working[model-behavior](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22model-behavior%22)Issues related to behaviors exhibited by the model[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Oct 19, 2026](https://github.com/openai/codex/issues/55348#issue-5929757114)
Last edited by mrak-
Issue body actions
### What version of the Codex App are you using (From “About Codex” dialog)?
26.1013.40934 (Desktop build); bundled Codex core 0.163.0-alpha.10.2
### What subscription do you have?
ChatGPT Prolite
### What platform is your computer?
Darwin 27.0.0 arm64 arm
### What issue are you seeing?
## Severe regression in Codex weekly allowance consumption
On October 19, 2026, my entire weekly Codex allowance was exhausted during a single ZITADEL staging upgrade and migration validation workflow.
I am a paying ChatGPT Prolite subscriber. Previously, the same GPT-6 Astra High / Fast mode configuration supported substantially larger workloads, including parallel engineering tasks, without exhausting my weekly allowance in one day.
After using an available allowance reset, approximately 42% of the new weekly allowance was consumed again within hours.
This represents a significant and unexpected change in effective service usage.
### Environment
  * Codex Desktop on macOS
  * Desktop build: `26.1013.40934`
  * Codex core: `0.163.0-alpha.10.2`
  * Model: `gpt-6-astra`
  * Reasoning: `high`
  * Speed: Fast mode
  * Configuration: `service_tier = "priority"`
  * Subscription: ChatGPT Prolite
  * Timezone: Europe/Kyiv (UTC+3)
  * Affected date: October 19, 2026


### Main-agent telemetry
I analyzed local Codex JSONL records, including older sessions still active on October 19.
| Date | Main-agent tokens | Tool calls | |---|---:|---:| | October 12 | 35.31M | 143 | | October 15 | 27.95M | 78 | | October 16 | 22.47M | 156 | | October 19 | ~146.23M | 995 | 
On October 19, the main agent recorded approximately:
  * 143.25 million cached input tokens
  * 509,659 output tokens
  * 1,089 usage counter updates
  * 687 `exec` calls
  * 263  calls
  * 22 asynchronous user-input requests
  * 23 `wait`/`sleep` calls


Only 10 exact duplicate tool calls beyond their first occurrences were identified. This does not appear to be a simple loop repeating identical commands.
The increase is mainly associated with substantially more agent/tool activity.
These are local token-processing measurements, not direct subscription quota charges.
### Guardian activity
Local telemetry also recorded approximately 40.78 million Guardian subagent tokens on October 19.
OpenAI Support confirmed that automatic approval safety checks should not count against plan usage limits.
I am not assuming these Guardian tokens were charged against the allowance.
### Usage & billing evidence
The official Usage & billing interface shows:
  * ZITADEL chat: **40.04% of weekly allowance**
  * Model: GPT-6 Astra
  * Reasoning: High
  * Speed: Fast mode


The affected October 13–20 weekly usage history is marked unavailable or incomplete, preventing full reconciliation of usage deductions.
After the allowance reset, the dashboard showed approximately 58% remaining, with nearly seven days until the next reset.
### Why this appears anomalous
Fast mode and High reasoning were already used during previous weeks. The Fast-mode multiplier alone therefore does not explain the abrupt difference from the prior usage pattern.
I understand that workload complexity can legitimately affect usage. I am requesting an investigation into whether the increase was caused by different workload execution, a Codex client/model regression, or a change in allowance accounting.
My existing OpenAI Support case is #17699326.
### What steps can reproduce the bug?
## Observed reproduction scenario
  1. Sign in to Codex Desktop on macOS using a ChatGPT Prolite subscription.
  2. Use GPT-6 Astra with High reasoning and Fast mode (`service_tier = "priority"`).
  3. Start or continue a long-running autonomous DevOps workflow in a single Codex chat.
  4. In my case, the task involved a ZITADEL upgrade from 4.2.0 to 4.19.5, preparation of the Helm chart, staging deployment, database migration, recovery/rollback testing, and authentication validation.
  5. Allow Codex to perform the required operations autonomously using shell and other tools.
  6. Monitor the weekly allowance under Settings → Usage & billing and inspect the local Codex token-usage records.


### Observed on October 19
The weekly allowance fell from approximately 100% remaining to 0% during the day's work.
Following an available allowance reset, a substantial part of the new weekly allowance was consumed again within hours.
Main-agent local telemetry recorded approximately 146.23 million tokens and 995 tool calls.
The workflow was a single user-assigned engineering task, not multiple separately launched parallel user tasks.
### Relevant session
Codex chat/session identifier:
`01a0ed72-5526-7bf0-8366-11799f9a60a9`
This session originally started on September 29 and remained active during the affected period.
### Reproducibility
Observed during the October 19 workflow. I have not deliberately repeated the full migration to reproduce the issue because of the cost in weekly allowance and the stateful nature of the database migration tests.
The original session logs and sanitized usage summaries are available for further investigation.
Please compare server-side request and allowance metering with the local session activity for October 19, 2026, Europe/Kyiv timezone.
### What is the expected behavior?
Codex should provide consistent and correctly metered weekly allowance consumption under the same subscription, model, reasoning, and speed configuration.
I understand that the allowance is usage-based and that different engineering workloads can consume different amounts.
However, a previously sustainable workflow should not suddenly exhaust an entire weekly allowance in one day without an identifiable change in actual execution, metering, or model behavior.
Expected behavior:
  * Correct accounting of main-agent usage and applicable Fast-mode weighting.
  * Exclusion of free Guardian automatic approval reviews from plan allowance consumption.
  * No unintended duplicated execution or excessive orchestration caused by a client/model regression.
  * Sufficient Usage & billing history to reconcile the deductions.
  * The ability to perform substantial autonomous engineering tasks without unexpected allowance depletion caused by a regression.


I would like the engineering team to identify whether the October 19 behavior was expected or caused by a change or defect.
### Additional information
## Additional diagnostic information
The issue is already escalated to OpenAI Support under case **#17699326**.
OpenAI Support confirmed:
  * Work and Codex share the same subscription allowance.
  * Guardian/automatic approval safety checks are free and should not count toward plan limits.
  * Fast mode consumes included allowance at 2.5× the Standard rate on supported models.


I was already using Fast mode prior to the incident, so I would like the team to investigate what changed in the effective execution or usage accounting.
### Questions for engineering
  1. Were there changes in GPT-6 Astra execution, context handling, orchestration, or weekly usage accounting around October 16–19, 2026?
  2. Why did main-agent activity increase from approximately 22–35M tokens on recent working days to over 140M tokens on October 19?
  3. Was the allowance debited correctly for all Fast-mode requests?
  4. Were free Guardian reviews correctly excluded?
  5. Why is the affected week's usage breakdown unavailable?
  6. Can the weekly allowance depletion be reconciled with server-side activity and the reported chat usage?


### Diagnostic evidence
I have collected detailed local telemetry from Codex Desktop session logs, including:
  * Main-agent token usage and cached input statistics
  * Tool-call counts and execution patterns
  * Historical comparisons across October 12, 15, 16, and 19
  * Guardian subagent activity
  * Weekly allowance consumption observations


The Usage & billing dashboard showed that the ZITADEL chat consumed 40.04% of a weekly allowance using GPT-6 Astra High in Fast mode.
The affected weekly usage breakdown was unavailable in the dashboard.
I prefer not to publish screenshots or raw session logs publicly for privacy and security reasons.
I can provide additional sanitized diagnostics privately to OpenAI engineers if required.
Related OpenAI Support case: #17699326. I will not publicly upload raw rollout logs because they may contain private infrastructure configuration or credentials.
I am requesting investigation into a possible regression, not merely recommendations to reduce reasoning, disable Fast mode, or limit autonomous operation.
## Activity
  1. [mrak-](https://github.com/mrak-)
added 
Issues related to the Codex desktop app
[on Oct 19, 2026](https://github.com/openai/codex/issues/55348#event-33675845399)
  2. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[model-behavior](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22model-behavior%22)Issues related to behaviors exhibited by the model
[on Oct 19, 2026](https://github.com/openai/codex/issues/55348#event-33675929042)
  3. ### github-actions commented on Oct 19, 2026 
[on Oct 19, 2026](https://github.com/openai/codex/issues/55348#issuecomment-6274973768) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Codex quota drain: weekly usage 26%→67% during one turn and its subagents #54995](https://github.com/openai/codex/issues/54995)
     * [[Pro][Weekly quota] ~80% of Codex weekly allowance consumed on Oct 19 vs ~10% on a normal day — request audit #55282](https://github.com/openai/codex/issues/55282)
     * [Weekly allowance dropped from 48% to 0%; usage still drains much faster after a banked reset #54767](https://github.com/openai/codex/issues/54767)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  4. ### mrak- commented on Oct 20, 2026 
Author
More actions
I reviewed the potentially related reports identified by the duplicate detection bot.
My findings appear consistent with the sudden increase in weekly allowance consumption reported in [#54995](https://github.com/openai/codex/issues/54995), [#55282](https://github.com/openai/codex/issues/55282), and [#54767](https://github.com/openai/codex/issues/54767).
In particular, my issue involves the same general timeframe (October 16–19), unexpectedly rapid weekly allowance depletion, and substantially increased Codex execution activity compared with previous days.
I was already using GPT-6 Astra High with Fast mode before the incident, so the Fast-mode multiplier alone does not explain the change in my experience.
I believe these reports may share a common underlying cause, although this has not yet been confirmed.
Please consider investigating or tracking them together. My issue [#55348](https://github.com/openai/codex/issues/55348) includes additional local telemetry that may help identify the cause.
I am happy to provide further sanitized diagnostics if requested.
  5. ### snassimr commented on Oct 27, 2026 
More actions
"OpenAI ships GPT-6.1 Terra at $1/M tokens, matching Astra's performance at one-tenth the price" . Might be this is the solution ?
  6. ### mrak- commented on Nov 19, 2026 
Author
More actions
The issue reproduced on November 16, 2026, after updating Codex.
The affected session's local metadata confirms:

```
Codex core: 0.167.0-alpha.4.1

Originator: Codex Desktop

Session source: vscode

Session ID: 01a1e558-deb0-7b72-8307-5105f24f7230

Current Desktop build: 26.1111.21308

```

Approximately 18% of a freshly reset weekly allowance was consumed within two hours.
The original October 19 incident occurred on core 0.163.0-alpha.10.2.
This demonstrates that the reported behavior persists across different Codex core versions. The exact root cause remains unconfirmed.
OpenAI Support has requested a technical review under case #20225939.


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/55348)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/55348)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex desktop appSomething isn't working[model-behavior](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22model-behavior%22)Issues related to behaviors exhibited by the model[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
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
