---
title: 'Possible metering mismatch: exhausting a 5-hour allowance now deducts 15–16%
  of weekly allowance instead of ~20% · Issue #63954 · openai/codex'
id: possible-metering-mismatch-exhausting-a-5-hour-allowance-now-deducts-1516-of-wee
tags:
- plan-allowance-model-evidence-e73309
- locus-openai-astra-and-pro-tier-gap-recheck
created: '2026-12-02T15:36:40.237578Z'
updated: '2026-12-02T16:36:00.888450Z'
source: https://github.com/openai/codex/issues/63954
source_domain: github.com
fetched_at: '2026-12-02T15:36:40.094384Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: You signed in with another tab or window. Reload to refresh your session.
  You signed out in another tab or window. Re...
---

[Skip to content](https://github.com/openai/codex/issues/63954#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/63954) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/63954) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/63954) to refresh your session. Dismiss alert
#  Possible metering mismatch: exhausting a 5-hour allowance now deducts 15–16% of weekly allowance instead of ~20% #63954
Copy link
Copy link
Backlog
Backlog
[Possible metering mismatch: exhausting a 5-hour allowance now deducts 15–16% of weekly allowance instead of ~20%](https://github.com/openai/codex/issues/63954#top)#63954
Copy link
Labels
Issues related to the Codex desktop appSomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[windows-os](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22windows-os%22)Issues related to Codex on Windows systems
## Description
opened [on Nov 25, 2026](https://github.com/openai/codex/issues/63954#issue-6609402955)
Last edited by PerfectScholar
Issue body actions
### Summary
Historically on my account, fully exhausting one 5-hour allowance window consistently reduced the remaining weekly allowance by approximately 20 percentage points. On November 25, 2026, I observed two completed runs in which the weekly allowance instead decreased by 16 and 15 percentage points.
### Environment
  * Codex desktop app on Windows
  * ChatGPT Plus
  * GPT-6.2 Astra research workflow
  * A client update was offered but not installed during these observations; exact client version and per-request usage logs were not captured.


### Observations (November 25, 2026, UTC+8)  
| Run  | Local time  | 5-hour allowance remaining  | Weekly allowance remaining  | Weekly deduction  |  
| --- | --- | --- | --- | --- |  
| 1  | 15:14–16:49  | 100% → 0%  | 100% → 84%  | 16 percentage points  |  
| 2  | 21:25–22:58  | 100% → 0%  | 84% → 69%  | 15 percentage points  |  
### Expected behavior
If the relationship between the 5-hour and weekly allowance windows has not intentionally changed, I would expect the historical deduction of approximately 20 percentage points per fully exhausted 5-hour window to remain consistent. This is an observed historical baseline on my account, not a claim about an officially guaranteed ratio.
### Request
Could you please verify whether the recent GPT-6.2 metering correction was applied consistently across both allowance windows, whether the relationship between their capacities was intentionally changed, and whether the displayed percentages match the server-side usage records?
Please clarify whether this is expected behavior or a metering/display regression.
This report is limited to the discrepancy between the two allowance meters; it does not make claims about changes in model efficiency or historical execution time.
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
Issues related to the Codex desktop app
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[windows-os](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22windows-os%22)Issues related to Codex on Windows systems
[on Nov 25, 2026](https://github.com/openai/codex/issues/63954#event-37276757890)
  2. [PerfectScholar](https://github.com/PerfectScholar)
changed the title ~~[-] Possible rate-limit metering regression: exhausting a 5-hour window now consumes 15–16% of weekly allowance instead of ~20%[/-]~~ [+]Possible metering mismatch: exhausting a 5-hour allowance now deducts 15–16% of weekly allowance instead of ~20%[/+] [on Nov 25, 2026](https://github.com/openai/codex/issues/63954#event-37279016222)


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/63954)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/63954)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex desktop appSomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting[windows-os](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22windows-os%22)Issues related to Codex on Windows systems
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
