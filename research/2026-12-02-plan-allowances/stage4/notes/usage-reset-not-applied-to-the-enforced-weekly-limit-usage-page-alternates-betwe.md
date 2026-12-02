---
title: 'Usage reset not applied to the enforced weekly limit; usage page alternates
  between 7% and 93% left · Issue #64123 · openai/codex'
id: usage-reset-not-applied-to-the-enforced-weekly-limit-usage-page-alternates-betwe
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:17.233172Z'
updated: '2026-12-02T16:36:00.465738Z'
source: https://github.com/openai/codex/issues/64123
source_domain: github.com
fetched_at: '2026-12-02T15:11:16.962212Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: 'Suggested by codex-cli-still-rate-limited-after-reset-with-100-weekly-usage-remaining-issue-6
  — duplicate: usage rese...'
---

*Suggested by [[codex-cli-still-rate-limited-after-reset-with-100-weekly-usage-remaining-issue-6]] — duplicate: usage reset not applied*

[Skip to content](https://github.com/openai/codex/issues/64123#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/openai/codex/issues/64123) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/openai/codex/issues/64123) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/openai/codex/issues/64123) to refresh your session. Dismiss alert
#  Usage reset not applied to the enforced weekly limit; usage page alternates between 7% and 93% left #64123
Copy link
Copy link
Backlog
Backlog
[Usage reset not applied to the enforced weekly limit; usage page alternates between 7% and 93% left](https://github.com/openai/codex/issues/64123#top)#64123
Copy link
Labels
Issues related to the Codex CLISomething isn't working[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
## Description
opened [on Nov 26, 2026](https://github.com/openai/codex/issues/64123#issue-6624929929)
Issue body actions
### What version of Codex CLI is running?
0.172.0
### What subscription do you have?
ChatGPT Pro 100 (CLI reports plan_type "prolite")
### Which model were you using?
gpt-6.2-sol / gpt-6-luna (same result with both)
### What platform is your computer?
Linux 6.8 x86_64 (Ubuntu server)
### What issue are you seeing?
A usage reset was used on the chatgpt.com usage page, but it did not restore the weekly limit that the CLI enforces. The web page also switches between two different states each time it is opened.
Timeline (all times KST, GMT+9, 2026-11-26):
  * 15:23: reset received. 16:09: reset used ("재설정 사용됨" in the history).
  * **Before the reset** , the CLI rate_limits in ~/.codex/sessions/*.jsonl showed `primary: used_percent 87–90, window_minutes 10080, resets_at 1796156188` (2026-12-02 05:16 KST).
  * **After the reset** (17:00–19:43), the CLI shows `used_percent` rising 91 → 93 → 94 with the **same`resets_at` 1796156188**. Re-login with `codex login --device-auth` changed nothing.
  * chatgpt.com usage page, same account, a minute apart: 
    * 19:39: "주간 사용 한도: 7% 남음, 5일 9시간 후 초기화" (matches the CLI: old window, not reset)
    * 19:40: "주간 사용 한도: 93% 남음, 6일 20시간 후 초기화" (looks like a new 7-day window starting at the reset time)
  * The ChatGPT iOS app shows 93% left, resetting Thu 16:10 (the reset time + 7 days).


So the web/app partly show the reset as applied (a new window, 93% left), while the enforced limit the CLI receives is still the old window at 94% used.
### What steps can reproduce the bug?
  1. Use enough Codex to bring the weekly limit to about 90% used.
  2. Use a usage reset on chatgpt.com.
  3. Run any `codex exec` and read `rate_limits.primary` in the session jsonl.
  4. Reload the chatgpt.com usage page several times.


### What is the expected behavior?
After the reset, the CLI's `primary.used_percent` drops to about 0 and `resets_at` moves to the new window. The web page and the app show one consistent value that matches what is enforced.
### Additional information
Possibly related: [#46439](https://github.com/openai/codex/issues/46439), [#32107](https://github.com/openai/codex/issues/32107), [#37442](https://github.com/openai/codex/issues/37442). The reset did not offer a choice between the 5-hour and weekly limits. If it was applied only to the 5-hour limit, the web page should not show the weekly limit at 93% left.
## Activity
  1. [github-actions](https://github.com/apps/github-actions)
added 
Something isn't working
Issues related to the Codex CLI
[rate-limits](https://github.com/openai/codex/issues?q=state%3Aopen%20label%3A%22rate-limits%22)Issues related to rate limits, quotas, and token usage reporting
[on Nov 26, 2026](https://github.com/openai/codex/issues/64123#event-37357817721)
  2. ### github-actions commented on Nov 26, 2026 
[on Nov 26, 2026](https://github.com/openai/codex/issues/64123#issuecomment-7189821723) – with [GitHub Actions](https://help.github.com/en/actions)
Contributor
More actions
Potential duplicates detected. Please review them and close your issue if it is a duplicate.
     * [Weekly quota switches from 90% remaining to 0% and back when only the network route changes #63977](https://github.com/openai/codex/issues/63977)
_Powered by[Codex Action](https://github.com/openai/codex-action)_
  3. ### suengj commented on Nov 26, 2026 
Author
More actions
This looks like the same backend split as [#63977](https://github.com/openai/codex/issues/63977) (the weekly counter differs by network route or edge, not by client).
On my side, with the same account and minutes apart:
     * **Linux CLI 0.172.0 on an EU-hosted VPS:** `used_percent` 94, `resets_at` 1796156188 (Dec 1 20:16 UTC), with no change after the reset was redeemed.
     * **Phone in Korea (ChatGPT iOS app and chatgpt.com):** usually 93% left, with the reset at the redemption time + 7 days (Dec 3 07:10 UTC). Once it showed 7% left with the old reset date.
So the reset seems to have been applied to one weekly counter and not to the one the VPS route reads. Please treat this as an additional data point for [#63977](https://github.com/openai/codex/issues/63977).
  4. ### suengj commented on Nov 26, 2026 
Author
More actions
More data (2026-11-26 ~14:45 UTC), same account:
     * On a Linux server (CLI 0.172.0) I ran `codex logout` then `codex login --device-auth` again.
     * After the fresh login, `codex exec` still fails with "You've hit your usage limit ... try again at Dec 1st, 2026 8:16 PM".
     * The session rate_limits now show `limit_id: "premium"` and `plan_type: null`. Earlier the same day they showed `limit_id: "codex"`, `plan_type: "prolite"`, and `used_percent` 68 → 94.
     * `codex cloud exec` from the same server also fails: `POST /backend-api/wham/tasks` returns 429 `{"detail":"Usage limit exceeded"}`.
     * `codex cloud list` from that server still shows the account's own tasks, so it is the same account.
     * At the same time, a Codex Cloud session started from the ChatGPT app on the same account keeps running tasks normally, and the web usage page shows most of the weekly allowance left.
So the limit seems to depend on the client or route, not on the account. Re-login does not clear it.
  5. ### suengj commented on Nov 26, 2026 
Author
More actions
Update (2026-11-26 ~23:00 UTC), same single account, two clients a few minutes apart:
     * **macOS CLI 0.172.0:** `codex exec` works. The latest session `rate_limits`: `limit_id "codex"`, `plan_type "prolite"`, `used_percent` 19, `window_minutes` 10080, `resets_at` 1796281840 (Dec 3 07:10 UTC). That is the redemption time + 7 days, so the reset is applied here.
     * **Linux server CLI 0.172.0:** `codex exec` still fails with "You've hit your usage limit ... try again at Dec 1st, 2026 8:16 PM" (`resets_at` 1796156188, the old pre-reset window).
     * On the Linux server I ran `codex logout` + `codex login --device-auth` twice more. The last time I signed in from a fresh private browser window with the same account. There was no change. After login the session shows only `limit_id "premium"` with null fields, and the request is refused before any usage is reported.
     * There is one account and one workspace. The only difference between the two clients is the machine and network path (the server's API traffic goes out through a Singapore edge, `colo=SIN`).
So the same account is enforced against two different weekly windows depending on where the request comes from. The redeemed reset is applied on one path and not on the other. This matches [#63977](https://github.com/openai/codex/issues/63977).
  6. ### suengj commented on Nov 26, 2026 
Author
More actions
Same account, chatgpt.com usage page at 2026-11-26 ~23:00 UTC: plan ChatGPT Pro 100, weekly limit **81% left, resets in 6d 8h** (≈ Dec 3 07:10 UTC). This matches the macOS CLI (`resets_at` 1796281840). The Linux server CLI is still refused against the old window (`resets_at` 1796156188, "try again at Dec 1st, 2026 8:16 PM").


[Sign up for free](https://github.com/signup?return_to=https://github.com/openai/codex/issues/64123)**to join this conversation on GitHub.** Already have an account? [Sign in to comment](https://github.com/login?return_to=https://github.com/openai/codex/issues/64123)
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
