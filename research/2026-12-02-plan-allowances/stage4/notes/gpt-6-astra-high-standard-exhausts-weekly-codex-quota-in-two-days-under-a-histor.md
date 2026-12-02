---
title: 'GPT-6 Astra High / Standard exhausts weekly Codex quota in two days under
  a historically sustainable workload · Issue #63630 · openai/codex'
id: gpt-6-astra-high-standard-exhausts-weekly-codex-quota-in-two-days-under-a-histor
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:09:43.005359Z'
updated: '2026-12-02T16:36:00.362378Z'
source: https://github.com/openai/codex/issues/63630
source_domain: github.com
fetched_at: '2026-12-02T15:09:42.876932Z'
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

[Skip to content](https://github.com/openai/codex/issues/63630#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/63630) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/63630) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/63630) to refresh your session. Dismiss alert
#  GPT-6 Astra High / Standard exhausts weekly Codex quota in two days under a historically sustainable workload #63630
Copy link
Copy link
Backlog
Backlog
[GPT-6 Astra High / Standard exhausts weekly Codex quota in two days under a historically sustainable workload](https://github.com/openai/codex/issues/63630#top)#63630
Copy link
Labels
Something isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Nov 24, 2026](https://github.com/openai/codex/issues/63630#issue-6581760224)
Last edited by khoix
Issue body actions
### What issue are you seeing?
As of November 24, 2026, Astra in Codex has consumed an entire week's usage allowance in approximately two days. The workload was comparable to work that would ordinarily be manageable within a full weekly quota. The effective rate of allowance depletion appears substantially higher than my historical experience.
### Affected thread
`6b04357b-0988-83ea-88de-4568ec0e30e0`
Please use this thread ID to correlate server-side execution and usage-metering records.
### Observed behavior and configuration
  * Product: Codex
  * Model: GPT-6 Astra (displayed as `6 Astra`)
  * Intelligence: High
  * Speed: Standard (not Fast)
  * Subscription: ChatGPT Plus
  * Weekly allowance exhausted in approximately two days under a historically sustainable workload.
  * The comparison is based on observed historical usage, not a controlled token-level benchmark.


The model, intelligence, and speed selections are confirmed by the supplied screenshot of the Advanced settings. Standard speed was selected, so Fast-mode weighting would not explain the observed depletion if the displayed configuration was applied correctly.
### Expected behavior
Comparable workloads should consume a reasonably consistent amount of weekly allowance, absent a material change in workload, configuration, or documented metering policy.
### Requested investigation
  * Reconcile the thread's actual execution and token usage with the weekly allowance deductions.
  * Check for recent changes or regressions in quota weighting, model attribution, context processing, retries, and agent orchestration that could explain the disproportionate depletion.
  * Verify that Standard-speed metering was applied correctly.
  * Determine whether the deductions were correct and, if not, restore incorrectly consumed allowance.


### Related reports
[#63138](https://github.com/openai/codex/issues/63138) reports a sudden increase in Astra quota consumption beginning November 22, 2026. [#55348](https://github.com/openai/codex/issues/55348) and [#56072](https://github.com/openai/codex/issues/56072) also describe disproportionate Astra allowance consumption. These may be related, but a common root cause is not established.
### Reproducibility / environment
The affected thread is identified above. Exact client version, platform, and detailed token or quota logs are not available in this report. A deterministic reproduction has not been established.
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Nov 24, 2026](https://github.com/openai/codex/issues/63630#event-37127882458)
  2. ### github-actions commented on Nov 24, 2026 
[on Nov 24, 2026](https://github.com/openai/codex/issues/63630#issuecomment-7131477138) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [GPT-6.2 Astra usage quota suddenly draining at least ~5x faster under comparable workloads since November 22 #63138](https://github.com/openai/codex/issues/63138)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  3. [khoix](https://github.com/khoix)
changed the title ~~[-] Astra exhausts weekly Codex quota in two days under a historically sustainable workload[/-]~~ [+]GPT-6 Astra High / Standard exhausts weekly Codex quota in two days under a historically sustainable workload[/+] [on Nov 24, 2026](https://github.com/openai/codex/issues/63630#event-37128200759)
  4. ### kendirov commented on Nov 26, 2026 
[on Nov 26, 2026](https://github.com/openai/codex/issues/63630#issuecomment-7195728298) – with [ChatGPT Codex Connector](https://www.chatgpt.com)
Last edited by kendirov
More actions
Adding a related concern from a $200/month ChatGPT Pro subscriber (November 26, 2026). I have relied on OpenAI for professional software architecture, research and agentic development. My allowance was already insufficient before the latest GPT-6.2 Astra/Sol metering correction. Reducing the effective workload further at the same subscription price seriously undermines the value of Pro. The planned shared ChatGPT/Codex allowance is especially concerning for customers who depend on both products.
This is not just a quota problem. In my recent work, I repeatedly have to restate established requirements, prompt the assistant to continue, and explain the same task again in new conversations. Even then, completion is unreliable. Rework consumes time and paid allowance, so the effective cost of a successful result increases on both fronts. As a loyal paying customer, I am extremely disappointed. If the current experience is not corrected, I will cancel and move my work elsewhere. I would not even pay $20 per month for this level of reliability, and I do not intend to return after leaving.
Please escalate this to the product and usage-metering teams. Reconsider the reduction, preserve a sustainable professional tier, publish transparent model-specific quota calculations and before/after comparisons, clarify the combined allowance before rollout, and investigate whether failed or repeated attempts consume allowance disproportionately. A one-time reset is not a lasting solution. Please provide a concrete remediation plan rather than generic reassurance.
I have not independently reproduced the exact two-day depletion described in the original issue; this is related customer feedback about the practical impact of quota policy.
  5. ### kingjames23460 commented on Nov 30, 2026 
More actions
This is likely a corporate strategy that allowed lower usage costs until a high enough user base became dependent on the product. Once your work has been moved into codex workflows they seem to be charging more usage. Smart strategy but the increase is too steep, too fast to be justifiable as a consumer. Move to open source options immediately.
  6. ### shelamov commented on Nov 30, 2026 
[on Nov 30, 2026](https://github.com/openai/codex/issues/63630#issuecomment-7271776958) – with [ChatGPT Codex Connector](https://www.chatgpt.com)
More actions
I am seeing a similar increase in quota consumption as of November 30. GPT-6 Astra (the original 6 Astra, not GPT-6.2) has been my main working model in Codex for frontend development and other coding tasks. Recently, the allowance appears to be depleted noticeably faster than I have come to expect from my usual workflow. I am now considering switching to GPT-6.1 Sol primarily to conserve quota, rather than because of Astra's code quality.
This is an observation from daily use, not a controlled benchmark; I do not have exact before/after token counts. Could the Codex team investigate whether there have been any recent changes or regressions in usage accounting or effective quota for the original GPT-6 Astra, independently of the GPT-6.2 metering changes?
It would also be very helpful to expose absolute usage units and per-task deductions, rather than only percentages, so users can distinguish changes in metering from increased model consumption.


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/63630)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/63630)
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
