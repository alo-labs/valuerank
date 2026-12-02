---
title: 'Pro 500: Codex throughput halved since Nov 29, not restored after weekly reset;
  Fast/Ultrafast served as service_tier "default" · Issue #65228 · openai/codex'
id: pro-500-codex-throughput-halved-since-nov-29-not-restored-after-weekly-reset-fas
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:45:35.888760Z'
updated: '2026-12-02T16:36:00.898053Z'
source: https://github.com/openai/codex/issues/65228
source_domain: github.com
fetched_at: '2026-12-02T15:45:35.732427Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: You signed in with another tab or window. Reload to refresh your session.
  You signed out in another tab or window. Re...
---

[Skip to content](https://github.com/openai/codex/issues/65228#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/65228) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/65228) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/65228) to refresh your session. Dismiss alert
#  Pro 500: Codex throughput halved since Nov 29, not restored after weekly reset; Fast/Ultrafast served as service_tier "default" #65228
Copy link
Copy link
Backlog
Backlog
[Pro 500: Codex throughput halved since Nov 29, not restored after weekly reset; Fast/Ultrafast served as service_tier "default"](https://github.com/openai/codex/issues/65228#top)#65228
Copy link
Labels
Issues related to the Codex CLISomething isn't working[performance](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22performance%22)[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Dec 2, 2026](https://github.com/openai/codex/issues/65228#issue-6743482297)
Issue body actions
### What version of Codex CLI is running?
0.169.0 when measured (0.173.0 installed now)
### What subscription do you have?
ChatGPT Pro 500 ($500/month)
### Which model were you using?
gpt-6.2-astra, gpt-6.2-sol
### What platform is your computer?
Microsoft Windows NT 10.0.26300.0 x64 (CLI); comparison scripts ran from WSL Ubuntu on the same machine
### What terminal emulator and version are you using (if applicable)?
Not relevant (server-side behavior; also reproduced without the CLI)
### Codex doctor report
not included (it contains account details); happy to share it privately with the team
### What issue are you seeing?
Three things, all on the same Pro 500 account. OpenAI support case **21686184** has the request IDs, response IDs, cf-ray values and UTC timestamps.
**1. Throughput halved from Nov 29 and did not come back after the weekly reset.**
From my local Codex CLI session logs (`~/.codex/sessions`). Speed = `last_token_usage.output_tokens` ÷ time from request to `token_count` event, so it includes time to first token. Absolute numbers are low; the trend is the point.  
| Date (JST)  | Astra median tok/s  | Sol median tok/s  | Peak weekly usage  |  
| --- | --- | --- | --- |  
| 11/26  | 26.6 (n=30)  | –  | 56%  |  
| 11/27  | 31.0 (n=43)  | 40.9 (n=89)  | 78%  |  
| 11/28  | 26.0 (n=732)  | 30.4 (n=33)  | 93–94%  |  
| 11/29  | 18.5 (n=519)  | 20.9 (n=240)  | 99%  |  
| 11/30  | 14.4 (n=120)  | –  | 100%  |  
| 12/1  | 13.4 (n=1055)  | 12.0 (n=147)  | 7–9% (after reset)  |  
| 12/2  | 13.8 (n=161)  | –  | 13%  |  
Only counting responses with under 60k input tokens gives the same trend (Astra 25.6 → 11.1 tok/s), so this is not prompt growth.
The slowdown started as I approached the weekly limit. That would be understandable. But after the reset on 12/1, with 91%+ of the weekly limit available, speed stayed at the throttled level. Whatever was applied near the limit was not released.
**2. Fast / Ultrafast have no effect, and the server reports`service_tier: "default"`.**
My account's Codex model catalog lists `priority` and `ultrafast` for both `gpt-6.2-astra` and `gpt-6.2-sol`.  
| How it was requested  | Result  |  
| --- | --- |  
| Official CLI, `service_tier = "fast"` vs standard, same prompt  | 58.6 s vs 61.4 s for ~1,100 output tokens — no difference  |  
| Codex Responses endpoint, `service_tier: "priority"`  | 26–27 tok/s, response says `default`  |  
| Codex Responses endpoint, `service_tier: "ultrafast"`  | 26–30 tok/s, response says `default`  |  
| Same, plus the `x-codex-routing-hint` header the CLI sends  | 27–28 tok/s, response says `default`  |  
The docs describe Fast as roughly 1.5x and Ultrafast as up to 4.5x. Neither is applied on this account.
**3. Sol requests fail with "overloaded" about half the time, while the API on the same machine is fast and error-free.**
Same prompt (~700 words), same model, 3 interleaved rounds, medians, 2026-12-02:  
| Channel  | TTFT  | Generation  | Success  | Tier reported  |  
| --- | --- | --- | --- | --- |  
| Astra · subscription, standard  | 8.1 s  | 27 tok/s  | 3/3  | default  |  
| Astra · subscription, priority  | 8.9 s  | 26 tok/s  | 2/3  | default  |  
| Astra · API, standard  | 2.4 s  | 35 tok/s  | 3/3  | default  |  
| Astra · API, priority  | 1.7 s  | 58 tok/s  | 3/3  | fast  |  
| Sol · subscription, standard  | –  | –  | 0/3  | –  |  
| Sol · subscription, priority  | 8.8 s  | 28 tok/s  | 1/3  | default  |  
| Sol · API, standard  | 1.4 s  | 56 tok/s  | 3/3  | default  |  
| Sol · API, priority  | 1.4 s  | 143 tok/s  | 3/3  | fast  |  
In a separate run of 8 Sol requests on the subscription, 4 failed with `Our servers are currently overloaded` and 4 succeeded but were served as `default`.
Ruled out: local config, MCP (test scripts use none), client type (the official CLI shows the same slowdown), transport (SSE and the CLI's WebSocket behave the same), entitlement (catalog lists both tiers), network (the API on the same machine at the same time is fast and stable).
### What steps can reproduce the bug?
  1. On a Pro 500 account, run `/ultrafast` (or set `service_tier = "fast"`) in Codex CLI and ask gpt-6.2-astra or gpt-6.2-sol for a ~1,000-token answer.
  2. Run the same prompt with Fast off. Compare wall time and tokens/s.
  3. Optionally, compare with the same prompt on the OpenAI API with `service_tier: "priority"`.


On my account, steps 1 and 2 give the same speed, and both are well below what the account delivered before Nov 29.
### What is the expected behavior?
  * Throughput returns to pre-Nov 29 levels after the weekly reset.
  * Fast / Ultrafast are applied when requested on an account whose catalog lists them, and the response reports the tier actually served.
  * If the account is being deprioritized for any reason, Codex says so in `/status` instead of silently serving a lower tier.


### Additional information
This looks related to the capacity reports since Nov 28–29 ([#64434](https://github.com/openai/codex/issues/64434), [#64598](https://github.com/openai/codex/issues/64598), [#64618](https://github.com/openai/codex/issues/64618), [#64986](https://github.com/openai/codex/issues/64986), [#65150](https://github.com/openai/codex/issues/65150), [#65202](https://github.com/openai/codex/issues/65202)). My report adds two things those don't cover: the slowdown persisting after the weekly reset, and Fast/Ultrafast being silently served as `default`.
Could someone on the Codex team check the account behind case 21686184 and confirm whether a throttle or tier downgrade is in place? I'm paying $500 a month specifically for Codex speed.
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
Issues related to the Codex CLI
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Dec 2, 2026](https://github.com/openai/codex/issues/65228#event-37950212694)
  2. ### github-actions commented on Dec 2, 2026 
[on Dec 2, 2026](https://github.com/openai/codex/issues/65228#issuecomment-7343771244) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [The response speed is very slow. #64700](https://github.com/openai/codex/issues/64700)
     * [Persistent "Selected model is at capacity" on $500/mo Pro account across 2 machines ($200 Pro works fine on same PC/network) #65003](https://github.com/openai/codex/issues/65003)
     * [[bug] HTTP 200 then stream closed with "Selected model is at capacity", ~300s retry delay, 46% success over six days #64598](https://github.com/openai/codex/issues/64598)
     * [Codex Desktop Unusable for Several Days Across All Tested Models — Persistent server_is_overloaded, SSE Failures and Model Discovery Timeouts #64713](https://github.com/openai/codex/issues/64713)
_Powered by[Codex Action](https://github.com/openai/codex-action)_


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/65228)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/65228)
## Metadata
## Metadata
### Assignees
No one assigned
### Labels
Issues related to the Codex CLISomething isn't working[performance](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22performance%22)[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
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
