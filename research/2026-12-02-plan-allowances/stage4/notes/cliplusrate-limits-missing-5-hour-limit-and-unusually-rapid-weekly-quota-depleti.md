---
title: '[CLI][Plus][Rate Limits] Missing 5-hour limit and unusually rapid weekly quota
  depletion (~5% per request) · Issue #62365 · openai/codex'
id: cliplusrate-limits-missing-5-hour-limit-and-unusually-rapid-weekly-quota-depleti
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:12:09.036430Z'
updated: '2026-12-02T16:36:00.519513Z'
source: https://github.com/openai/codex/issues/62365
source_domain: github.com
fetched_at: '2026-12-02T15:12:08.705890Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'Suggested by usage-rapid-weekly-quota-depletion-nov-2021-2026-gpt-62-sol-very-highxhigh-norma
  — duplicate: Plus CLI ~...'
---

*Suggested by [[usage-rapid-weekly-quota-depletion-nov-2021-2026-gpt-62-sol-very-highxhigh-norma]] — duplicate: Plus CLI ~5% per request*

[Skip to content](https://github.com/openai/codex/issues/62365#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/62365) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/62365) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/62365) to refresh your session. Dismiss alert
#  [CLI][Plus][Rate Limits] Missing 5-hour limit and unusually rapid weekly quota depletion (~5% per request) #62365
Copy link
Copy link
Open
[[CLI][Plus][Rate Limits] Missing 5-hour limit and unusually rapid weekly quota depletion (~5% per request)](https://github.com/openai/codex/issues/62365#top)#62365
Copy link
Labels
Issues related to the Codex CLISomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Nov 18, 2026](https://github.com/openai/codex/issues/62365#issue-6476934097)
Issue body actions
### What version of Codex CLI is running?
codex-cli 0.163.0
### What subscription do you have?
ChatGPT Plus
### Which model were you using?
GPT-6.2-Sol (reasoning: low)
### What platform is your computer?
Linux 6.8.0-147-generic x86_64 x86_64
### What terminal emulator and version are you using (if applicable)?
SSH terminal on Linux; exact client/version not recorded
### Codex doctor report

```
**Codex Doctor Diagnostic Report**

Diagnostic command: `codex doctor --json`

**Environment**
- Overall status: warning
- Codex CLI version: 0.163.0
- Background App Server version: 0.170.0
- Operating system: Ubuntu 24.04 (Linux x86_64)
- Installation method: npm
- Authentication: ChatGPT
- Subscription: ChatGPT Plus
- Terminal: SSH, xterm-256color

**Diagnostic results**
- App server: OK, running
- Authentication: OK, ChatGPT credentials configured
- Configuration: OK, loaded successfully
- Installation: OK, consistent
- Provider HTTP reachability: OK
- WebSocket connectivity: OK, HTTP 101 Switching Protocols
- Local state databases: OK
- Session database consistency: OK
- Available disk space: 95.3 GiB
- MCP configuration: WARNING, Obsidian bearer token environment variable is missing and its local endpoint is unreachable
- Updates: CLI version 0.170.0 was reported as available

**Rate-limit issue**

The 5-hour usage limit has disappeared from Codex CLI `/status`.

Only the weekly limit is displayed, which reached 0% remaining, with a reset scheduled for November 23, 2026.

During normal usage, individual requests appear to consume approximately 5 percentage points of the weekly allowance.

In local session logs dated November 18, 2026, two token-count events were found with:

- `limit_id: premium`
- No recorded total token usage
- No usable primary or secondary rate-limit window data

The doctor report does not contain a dedicated rate-limit accounting check, so it does not confirm whether the weekly quota calculations are correct.

**Request**

Please investigate whether the missing 5-hour rate-limit window, unusually fast weekly quota consumption, or a client/server version mismatch is related to a Codex rate-limit reporting or accounting bug.

**Feedback ID**

`no-active-thread-01a1f07b-fb63-7122-9e84-141773598ec8`
```

### What issue are you seeing?
I am experiencing a serious Codex rate-limit issue on my ChatGPT Plus account.
**The 5-hour usage limit has disappeared completely, and my weekly quota is being consumed abnormally fast — approximately 5% of the entire weekly allowance per request, based on my observations.**
Previously, Codex displayed both the 5-hour and weekly limits. Now, only the weekly limit is shown in `/status`.
Codex also appears to run continuously without the previous 5-hour restriction, until the weekly allowance is exhausted.
**Observed behavior:**
  * The `5-hour usage limit` indicator is missing.
  * Only the `Weekly limit` is displayed.
  * Weekly usage drops by approximately 5 percentage points per request in some cases.
  * The weekly quota reaches 0% much faster than expected.
  * The issue occurs with GPT-6.2-Sol at low reasoning effort.
  * The behavior is observed using Codex CLI 0.163.0 on Linux.


**Actual`/status` output:**

```
OpenAI Codex (v0.163.0)
Model: GPT-6.2-Sol (reasoning low)
Model provider: openai
Account: ChatGPT Plus

Weekly limit: 0% left
Reset: November 23, 2026, 6:14 PM

```

No 5-hour limit or 5-hour reset time is displayed.
**Local log investigation:**
Two `token_count` events were identified on November 18, 2026, at:
  * 20:39:48.869 UTC
  * 20:41:26.479 UTC


Both events contain:

```
limit_id: premium
total_token_usage: missing

```

The extracted `primary` and `secondary` records contain no `used_percent`, `window_minutes`, or `resets_at` values.
I cannot determine whether this is a server-side rate-limit configuration issue, a quota-accounting problem, or incomplete reporting by the CLI.
I request an investigation into both the missing 5-hour limit and the unusually rapid weekly quota consumption.
### What steps can reproduce the bug?
  1. Sign in to Codex CLI 0.163.0 using a ChatGPT Plus account.
  2. Select GPT-6.2-Sol with low reasoning effort.
  3. Run `/status`.
  4. Observe that only the weekly usage limit is displayed. The 5-hour limit and its reset time are missing.
  5. While usage is available, perform regular development requests and observe the weekly quota percentage before and after each request.
  6. In my experience, individual requests sometimes consume approximately 5 percentage points of the weekly allowance.
  7. Continue using Codex. The previous 5-hour restriction does not appear to interrupt usage; eventually, the weekly allowance reaches 0%.
  8. Inspect local JSONL session logs under `~/.codex/sessions/`.


**Diagnostics observed:**

```
Codex CLI: 0.163.0
Subscription: ChatGPT Plus
Model: GPT-6.2-Sol
Reasoning: low

Rate-limit ID: premium
5-hour window: not reported
Weekly limit: 0% remaining

```

The November 18 local log events did not provide token totals or usable rate-limit window values.
This is a recurring account-level issue rather than a confirmed deterministic reproduction on all Plus accounts.
### What is the expected behavior?
Codex should:
  1. Correctly display the applicable 5-hour and weekly usage limits for ChatGPT Plus, including their remaining percentages and reset times.
  2. Enforce the documented rate-limit behavior consistently.
  3. Account for weekly usage accurately and proportionally to actual model usage and workload.
  4. Provide reliable rate-limit metadata in CLI status information and diagnostic events.
  5. Avoid unexpectedly exhausting a weekly allowance after a small number of ordinary development requests.


If weekly-only limits are intentional for my account, please clarify the applicable policy and confirm whether the reported weekly quota consumption is correct.
### Additional information
**Feedback ID previously submitted through Codex:**
`no-active-thread-01a1f07b-fb63-7122-9e84-141773598ec8`
**Related GitHub issues:**
  * [Plus account: 5-hour usage limit missing in both desktop app and CLI #54905](https://github.com/openai/codex/issues/54905)
  * [Usage-limit 429: codex-family rate-limit headers discarded when x-codex-active-limit names another limit #58413](https://github.com/openai/codex/issues/58413)


**Additional diagnostics:**
The system has multiple Codex CLI processes, including an older resumed session. However, process inspection did not establish that multiple agents were simultaneously generating requests.
An older session recorded approximately 4.4 million cumulative tokens, mostly cached input tokens, on November 5. That historical session does not by itself explain the weekly quota exhaustion observed on November 18.
The observed rapid quota depletion remains unexplained.
**Request to the Codex engineering team:**
Please investigate the account-level rate-limit configuration, verify actual server-side usage accounting, and determine whether the missing 5-hour window and unusual weekly quota depletion are related.
If an accounting error is confirmed, please advise how affected usage can be reviewed and corrected.
I can provide additional sanitized diagnostic logs privately if required.
## Activity
  1. [tkolya-dotcom](https://github.com/tkolya-dotcom)
added 
Something isn't working
[on Nov 18, 2026](https://github.com/openai/codex/issues/62365#event-36580066412)
  2. [github-actions](https://github.com/apps/github-actions)
added 
Issues related to the Codex CLI
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Nov 18, 2026](https://github.com/openai/codex/issues/62365#event-36580105006)
  3. ### github-actions commented on Nov 18, 2026 
[on Nov 18, 2026](https://github.com/openai/codex/issues/62365#issuecomment-6991962643) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Abnormally high weekly limit consumption #60963](https://github.com/openai/codex/issues/60963)
     * [Multiple ChatGPT Accounts Experienced Sudden Codex Weekly Quota Depletion #61590](https://github.com/openai/codex/issues/61590)
_Powered by[Codex Action](https://github.com/openai/codex-action)_


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/62365)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/62365)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex CLISomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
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
