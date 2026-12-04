---
title: '[Bug]: Weekly limit is only ~1.64x the 5-hour limit for GEMINI MODELS (1 full
  5h window consumes ~61% of weekly quota) · Issue #2086 · google-antigravity/antigravity-cli'
id: bug-weekly-limit-is-only-164x-the-5-hour-limit-for-gemini-models-1-full-5h-windo
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:25.942122Z'
updated: '2026-12-02T16:36:00.472784Z'
source: https://github.com/google-antigravity/antigravity-cli/issues/2086
source_domain: github.com
fetched_at: '2026-12-02T15:11:25.374150Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'GitHub antigravity-cli #2086 (opened 2026-12-01, label comp:billing/quota,
  Backlog). OP (macOS, consumer, tier not stated): 53 min Neon(Medium)+Hydrogen(Low)
  = 886,299 tokens used 3.92% of 5h and 2.39% of weekly. ferghost1 (Linux, Ultra 20x,
  agy 1.5.20): 190 Neon high/xhigh calls, 2,008,841 uncached + 20,315,182 cache-read
  + 285,546 output tokens over T+0 to T+1h55m used 4.37% weekly / 6.13% 5h. No Google
  reply on the page.'
utility_score: 15.0
---

[Skip to content](https://github.com/google-antigravity/antigravity-cli/issues/2086#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/2086) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/2086) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/google-antigravity/antigravity-cli/issues/2086) to refresh your session. Dismiss alert
#  [Bug]: Weekly limit is only ~1.64x the 5-hour limit for GEMINI MODELS (1 full 5h window consumes ~61% of weekly quota)
Copy link
Copy link
Backlog
Backlog
[[Bug]: Weekly limit is only ~1.64x the 5-hour limit for GEMINI MODELS (1 full 5h window consumes ~61% of weekly quota)](https://github.com/google-antigravity/antigravity-cli/issues/2086#top)#2086
Copy link
Labels
[](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%221.5.20%22)Something isn't working[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks[subtype:arm64](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3Aarm64%22)ARM64 architecture build or crash issues[subtype:macOS](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3AmacOS%22)macOS specific issues (e.g., /var symlink handling)
## Description
opened [on Dec 1, 2026](https://github.com/google-antigravity/antigravity-cli/issues/2086#issue-6715163330)
Issue body actions
### Antigravity CLI Version
1.5.20
### Environment Context
  * **OS:** macOS 15.7.7 (arm64)
  * **Shell:** zsh
  * **Auth Method:** Consumer account (via `agy` CLI)
  * **Model Group:** `GEMINI MODELS` (Gemini 4 Neon, Gemini 4 Hydrogen, etc.)


### Steps to Reproduce
  1. Wait until both the **Weekly Limit** and **Five Hour Limit** for `GEMINI MODELS` reset cleanly (no prior usage in either window).
  2. Run normal coding/Q&A conversations exclusively in `agy` CLI over a 53-minute span (3 sessions, 35 total `PLANNER_RESPONSE` calls, ~81.7% prompt cache hit rate).
  3. Run `/usage` inside `agy` and compare the consumption percentages of the **Five Hour Limit** and **Weekly Limit**.


### Expected Behavior
A 7-day (168-hour) **Weekly Limit** should be substantially larger than a single **5-Hour Limit** (there are 33.6 five-hour windows in a week), allowing sustained multi-day usage rather than exhausting the entire weekly quota in less than two 5-hour windows.
### Actual Behavior / Error Screenshots
Both windows started at the **exact same timestamp** (53 minutes prior to running `/usage`), meaning both limits recorded the **exact same set of requests** with zero carryover from previous days:

```
GEMINI MODELS
  Models within this group: Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Hydrogen, Orchestrator (Neon), Orchestrator (Carbon), Orchestrat

  Weekly Limit Remaining
    [█████████████████████████████████████████████████░] 97.61%
    Refreshes in 6d 23h 7m

  Five Hour Limit Remaining
    [████████████████████████████████████████████████░░] 96.08%
    Refreshes in 4h 7m

```

  * **Five Hour Limit consumed:** `3.92%` (`100% - 96.08%`)
  * **Weekly Limit consumed:** `2.39%` (`100% - 97.61%`)
  * **Implied Weekly / 5-Hour ratio:** `3.92% / 2.39% ≈ 1.64x`


This means **a single full 5-hour window consumes ~61% of the entire weekly quota** , and the weekly quota is exhausted after only **~1.64** full 5-hour windows. This looks like a quota calculation or configuration bug where the weekly pool is sized almost identically to the 5-hour pool.
### Logs & Configurations
#### Anonymized Token Usage Summary (exact 53-minute window matching both resets)
Aggregated from local `transcript.jsonl` `PLANNER_RESPONSE` records (all personal info, paths, IDs, and prompts removed):  
| Model  | Calls  | Uncached Input Tokens  | Cache Read Tokens  | Output Tokens  | Total Tokens  | Cache Hit Rate  |  
| --- | --- | --- | --- | --- | --- | --- |  
| Gemini 4 Neon (Medium)  | 27  | 112,395  | 541,648  | 14,752  | 668,795  | 82.8%  |  
| Gemini 4 Hydrogen (Low)  | 8  | 46,997  | 168,754  | 1,753  | 217,504  | 78.2%  |  
| **Total**  | **159,392**  | **710,402**  | **16,505**  | **886,299**  | **81.7%**  |  
#### Linear Extrapolation to 100% (at this workload mix & ~81.7% cache hit rate)  
| Metric  | Consumed (53 min)  | Estimated 5-Hour Limit (100%)  | Estimated Weekly Limit (100%)  |  
| --- | --- | --- | --- |  
| Total Tokens (incl. cache reads)  | 886,299  | ~22.61M  | ~37.08M  |  
| Non-cached Tokens (uncached input + output)  | 175,897  | ~4.49M  | ~7.36M  |  
| Output Tokens only  | 16,505  | ~0.42M  | ~0.69M  |  
Even accounting for weighted token pricing (output vs. uncached input vs. cache read), the **~1.64x ratio between Weekly and 5-Hour limits** is directly observed from the simultaneous `/usage` deltas (`2.39%` vs. `3.92%`) on identical traffic. Please investigate whether the weekly quota multiplier/accounting for `GEMINI MODELS` is misconfigured.
👀React with 👀1Reacted by Bowen
## Activity
  1. ### ferghost1 commented on Dec 1, 2026 
More actions
Confirming exact reproduction on **Linux (`agy 1.5.20` , Google AI Ultra 20x consumer plan)** for `GEMINI MODELS`, measured cleanly from a simultaneous Weekly + 5-Hour reset (`T+0`):  
| Checkpoint  | Weekly Remaining (Used)  | 5-Hour Remaining (Used)  | Weekly ÷ 5-Hour Ratio  |  
| --- | --- | --- | --- |  
| `T+1h 13m`  |  `97.73%` (`2.27%` used, `6d 22h 47m` left)  |  `96.28%` (`3.72%` used, `3h 47m` left)  |  **1.639x** (1 full 5h = 61.0% weekly)  |  
| `T+1h 55m`  |  `95.63%` (`4.37%` used, `6d 22h 5m` left)  |  `93.87%` (`6.13%` used, `3h 5m` left)  |  **1.403x** (1 full 5h = 71.3% weekly)  |  
| Delta (`+42m`)  | `+2.10%`  | `+2.41%`  | **1.148x**  |  
**Aggregated local`PLANNER_RESPONSE` totals (`T+0` → `T+1h 55m`):**  
| Model  | Calls  | Uncached Input  | Cache Read  | Output  | Cache Hit  |  
| --- | --- | --- | --- | --- | --- |  
| `gemini-4-neon-high`  | 172  | 1,784,720  | 19,511,348  | 225,255  | 91.6%  |  
| `gemini-4-neon-xhigh`  | 18  | 224,121  | 803,834  | 60,291  | 78.2%  |  
| **Total**  | **190**  | **2,008,841**  | **20,315,182**  | **285,546**  | **91.0%**  |  
At `T+1h 13m`, the ratio (`3.72% / 2.27% = 1.639x`) matched OP's (`3.92% / 2.39% = 1.640x`) to two decimal places even though Ultra 20x scales the absolute token pool ~12x larger. Over the next 42 minutes, the ratio tightened even further (`1.403x` cumulative), meaning fewer than 2 full 5-hour windows exhaust the entire 7-day weekly cap.
**Verdict:** This strongly confirms a global backend Weekly-to-5-Hour quota sizing bug/misconfiguration for `GEMINI MODELS` (not an account-specific artifact). On a $199.99/mo Ultra 20x tier, having a single 5-hour window consume 61%–71% of the 7-day cap defeats the purpose of 5-hour rolling refreshes. Please audit the Weekly quota multiplier for `GEMINI MODELS` and publish transparent quota expectations.
Screenshots (`T+1h 13m` and `T+1h 55m`):
  2. [manirajc](https://github.com/manirajc)
added 
Something isn't working
[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks
[subtype:arm64](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3Aarm64%22)ARM64 architecture build or crash issues
[subtype:macOS](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3AmacOS%22)macOS specific issues (e.g., /var symlink handling)
[on Dec 1, 2026](https://github.com/google-antigravity/antigravity-cli/issues/2086#event-37813293302)


[Sign up for free](https://github.com/signup?return_to=https://github.com/google-antigravity/antigravity-cli/issues/2086)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/google-antigravity/antigravity-cli/issues/2086)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
[](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%221.5.20%22)Something isn't working[comp:billing/quota](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22comp%3Abilling%2Fquota%22)Live quota, credit reporting, SMS eligibility checks[subtype:arm64](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3Aarm64%22)ARM64 architecture build or crash issues[subtype:macOS](https://github.com/google-antigravity/antigravity-cli/issues?q=state%3Aopen%20label%3A%22subtype%3AmacOS%22)macOS specific issues (e.g., /var symlink handling)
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
