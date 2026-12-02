---
title: 'Google Antigravity Quota Reset (2026): 5h & Weekly Limits'
id: google-antigravity-quota-reset-2026-5h-weekly-limits
tags:
- plan-allowance-model-evidence-e73309
- antigravity
created: '2026-12-02T15:13:05.783621Z'
updated: '2026-12-02T16:36:00.607967Z'
source: https://resetgemini.com/antigravity-quota/
source_domain: resetgemini.com
fetched_at: '2026-12-02T15:13:05.505119Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'Tracker (resetgemini.com, checked 2026-12-02) logging Antigravity quota
  events: Nov 23 Carbon to paid Pro, Nov 24 12% less quota per task on Neon, Nov 25
  28% more tasks per quota, Nov 26 reset, Nov 30 4x custom-agent multiplier rollback,
  Dec 1 reset with Argon and 3.8 Flash leaving; cites @_mohansolo X posts and GitHub
  issue 1890.'
utility_score: 9.0
---

[Skip to main content](https://resetgemini.com/antigravity-quota/#main-content)
GOOGLE ANTIGRAVITY QUOTA RESET
# Google Antigravity Quota Reset: 5-Hour Refresh vs Weekly Limit
Track the latest one-time Google Antigravity quota reset live below, and see how your personal quota resets on paid vs Free plans — why the 5-hour refresh stops once you hit the weekly limit, how to check both meters, and what to do when you run out.
LAST GEMINI RESET
Full reset · All plans
Since last reset
1
DAYS
08
HRS
53
MIN
12
SEC
## Last Google Antigravity quota reset: December 1, 2026
Dec 1, 2026, 06:19 UTC· 33 hours ago
Did Gemini reset today?No public Antigravity reset today (last: Dec 1, 2026) · API RPD resets daily 00:00 PTSources checked Dec 2, 2026 Resets tracked
    18 Average gap
    11.4 days Longest wait
    44 days Pace
    2.8 / month
Averages describe past gaps between announced resets. They are not a forecast — Google has no fixed reset schedule. One-time resets are announced by the Antigravity team on X, usually after model launches, outages or quota bugs.[How we track resets →](https://resetgemini.com/how-we-track/)
[View full reset history →](https://resetgemini.com/resets/)
2026-11-30 · ISSUE #1890
REVERTED TO 1×Nov 30, 2026 · 06:00 UTC
[Read GitHub Issue #1890 ↗](https://github.com/google-antigravity/antigravity-cli/issues/1890)[Official rollback comment ↗](https://github.com/google-antigravity/antigravity-cli/issues/1890#issuecomment-7270213103)
## Google Rolls Back 4× Custom Agent Quota Multiplier (Issue #1890)
On November 30, 2026, Google Antigravity reverted the silent 4.00× Gemini quota multiplier introduced in Antigravity CLI (agy) 1.5.17 for custom agents (--agent, .agents/agents/*, plugin agents, and subagents). Google stated the surcharge had originally been shipped to combat abuse, but reverted it server-side after community benchmarks and backlash — no CLI update or downgrade is required.
### Incident & Rollback Timeline (Nov 26 – Nov 30, 2026)
NOV 26 · 05:49 UTCBUG FILED
#### Silent 4× burn discovered in agy 1.5.17
Developer @mascarenhas opened google-antigravity/antigravity-cli#1890 with controlled stdio ACP benchmarks showing agy acp --agent consumed exactly 4.00× more Gemini 5-hour and weekly quota per token in 1.5.17 than in 1.5.16 or on the default agent, with zero mention in release notes.
NOV 27 · 21:40 UTCCLOSED AS INTENTIONAL
#### Google initially defended the higher rate
Collaborator @yaoshengzhe closed #1890 calling it "intentional, not a regression," stating custom-agent conversations (.agents/agents/*, plugin agents, and subagents) billed at a higher rate and advising users to drop --agent and move prompts into AGENTS.md, GEMINI.md, or skills.
NOV 27 – 29BACKLASH
#### 5-hour limits emptied in 10–45 minutes
Over 50 GitHub comments plus Hacker News and Reddit threads documented 5-hour limits draining in 10–45 minutes instead of 4–5 hours and weekly caps collapsing mid-session, prompting users to pin agy 1.5.16 or abandon custom agents.
NOV 30 · 06:00 UTCREVERTED
#### Server-side rollback restores 1× rate
Google reverted the custom-agent multiplier server-side, acknowledging "analytics don’t replace user feedback." Custom agents across agy 1.5.17+ immediately returned to standard 1× quota billing without requiring any client update.
### Issue #1890 Controlled Benchmark (Gemini 4 Neon XHigh)
Measurements recorded by @mascarenhas on identical prompts (fresh UUID nonce, 0 tools, 2 streamGenerateContent calls) via agy -p "/usage" --output-format json:  
| Agent Configuration  | CLI Version  | API Equiv / Weekly pp  | Quota Burn Rate  |  
| --- | --- | --- | --- |  
| agy acp --agent notools-custom (agentScript=true)  | agy 1.5.16  | $6.0022 (0.006470 pp weekly · 0.025886 pp 5h)  | 1.00× baseline  |  
| agy acp --agent notools-custom (pre-rollback)  | agy 1.5.17  | $1.5001 (0.032133 pp weekly · 0.128532 pp 5h)  | 4.001× burn  |  
| agy acp (default agent, agentScript=false)  | agy 1.5.16 & 1.5.17  | $6.0000 (~0.013–0.014 pp weekly)  | 1.00× standard  |  
| Custom agents after Nov 30 server-side revert  | agy 1.5.17+ (no update needed)  | Restored to default-agent rate  | 1.00× restored  |  
Methodology: isolated single-turn runs on Gemini 4 Neon (XHigh) with native token accounting ($3/M uncached input, $15/M output) from ~/.gemini/antigravity-cli/conversations/<session>.db and consecutive /usage JSON snapshots.
### Official Google Antigravity Rollback Statement
[@yaoshengzhe · Google Antigravity · 2026-11-30 06:00 UTC ↗](https://github.com/google-antigravity/antigravity-cli/issues/1890#issuecomment-7270213103)
> “Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don’t replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.”
### What This Means for Your Antigravity Quota Now
#### No CLI downgrade or upgrade required
Because the multiplier was enforced in Google’s quota backend, the Nov 30 revert applies immediately to agy 1.5.17 and newer builds. You no longer need to stay pinned to 1.5.16.
#### Billing revert, not a retroactive quota refill
This change stops future 4× deductions, but it does not automatically refund weekly quota already burned between Nov 26 and Nov 30. The most recent full global reset remains the Nov 26 Thanksgiving reset.
#### Verify your own live burn rate in one command
Run agy -p "/usage" --output-format json before and after a single custom-agent turn to confirm your remaining_fraction deltas match normal default-agent usage.
#### Expect future anti-abuse changes
Google noted it will continue exploring ways to curtail platform abuse. Keeping shared instructions in AGENTS.md / GEMINI.md or modular skills remains good hygiene.
Why “refreshed every five hours” can still mean waiting days
Google’s plans page describes the paid AI Pro quota as “refreshed every five hours until the weekly limit is reached.” Each model group (Gemini models, and Claude and GPT models) has two meters: a five-hour limit and a weekly limit. Use up the five-hour limit and it comes back within five hours. Use up the weekly limit and the five-hour refreshes stop helping until the weekly limit refreshes. The Free plan and Google AI Plus have no five-hour refresh: their quota refreshes weekly. Google does not publish the size of either limit, and more complex tasks use more quota.
✓ Five-hour limit used up
The five-hour meter is empty; the weekly meter still has room
Back within five hours on AI Pro and AI Ultra
⚠ Weekly limit used up
Five-hour refreshes no longer give you quota
Wait for the weekly refresh, or use AI credits on AI Pro and AI Ultra
## 4 ways to avoid running out of weekly quota
GUARD-01
### Check both meters before big tasks
In the Antigravity CLI, /usage (alias /quota) shows the quota left for each model group. In the editor, the model selector shows Weekly Limit Remaining and Five Hour Limit Remaining. Look before starting a long multi-file task.
GUARD-02
### Plan before the agent writes code
The CLI’s plan mode outlines the steps before any code is written. Reviewing a plan first is usually cheaper than letting an agent go down the wrong path and retry.
GUARD-03
### Switch model group, not model
Models in one group share a weekly limit and a five-hour limit, so moving between Gemini models does not help. The Claude and GPT group has its own meters. On the Free plan those models are removed on November 30, 2026.
GUARD-04
### Stop failing retry loops early
If an agent fails the same test or build two or three times in a row, stop the run and read the error yourself. Repeated failed attempts are the fastest way through a weekly limit.
Starter .gitignore for a lean agent workspacegitignore
COPY

```
# Dependencies
node_modules/
.venv/

# Build output and caches
dist/
build/
.next/
.astro/
coverage/
*.log

# Local data dumps
*.sqlite
*.zip
```

ANTIGRAVITY QUOTA UPDATES
## Antigravity Quota & Policy Changelog
Latest policy updates, quota multiplier changes, caching upgrades, and global resets tracked for Google Antigravity.
[View full reset & policy log →](https://resetgemini.com/resets/)
  1. Full resetAll plansDec 1, 2026, 06:19 UTC
[@_mohansolo ↗](https://x.com/_mohansolo/status/2127648858826223888)
Resetting Gemini quota on AGY for all users 🚀 Some of the models like Gemini 3.8 Flash and Argon are leaving AGY. This allows us to simplify the options we provide in the model selector and consolidate capacity around the models you love like Neon. Keep swarming with Neon 🐝
  2. Limit changeAll plansNov 30, 2026, 06:00 UTC
[@yaoshengzhe ↗](https://github.com/google-antigravity/antigravity-cli/issues/1890#issuecomment-7270213103)
[Issue #1890 — 4x custom agent quota multiplier rolled back] Thank you for the detailed reports and measurements on custom agent quota usage. As context, we initially made this change to combat abuse and the analytics suggested this would not have a meaningful impact to what our users could get done, but analytics don't replace user feedback. We have reverted this change, no update required on your end. We will look into additional ways to curtail abuse, and continue to invite feedback.
  3. Full resetAll plansNov 26, 2026, 07:19 UTC
[@_mohansolo ↗](https://x.com/_mohansolo/status/2125851902009311306)
Resetting Gemini quota for all Antigravity users for Thanksgiving! We’re very thankful for all of our users ❤️ We’re growing very quickly and are working tirelessly to make sure you all have a great experience!
  4. Limit changeAll plansNov 25, 2026, 17:24 UTC
[@_mohansolo ↗](https://x.com/_mohansolo/status/2125641696377712968)
We've increased the cache hit rate for Neon in Antigravity again by another 4.5%. This means you can complete 28% more tasks within quota. In the last 5 days, we've effectively increased Neon usage on the subscription by close to 75% through caching and harness improvements!
  5. Limit changeAll plansNov 24, 2026, 21:13 UTC
[@_mohansolo ↗](https://x.com/_mohansolo/status/2125337132021780867)
We've optimized the AGY harness even more in the new release. On Neon, it now consumes 12% less quota per task and finishes tasks 17% faster! We are relentlessly making Antigravity better, cheaper, and faster for our users. More to come today 👀
  6. Full resetAll plansNov 23, 2026, 20:16 UTC
[@_mohansolo ↗](https://x.com/_mohansolo/status/2124960419429458207)
Resetting Gemini quotas for everyone on Antigravity because we’re upgrading models across tiers! Paid Pro users will now have access to Carbon and Hydrogen will be available to all users as promised! And as always, keep swarming with Neon 🚀


PERSONAL RECOVERY ESTIMATOR
ICS · Google Calendar · URL
## 5-Hour & Weekly Limit Refresh Calculator
Estimate when your 5-hour Gemini App / Antigravity limit or your weekly limit refreshes, or turn a remaining time shown in the CLI or app into your exact local clock time.
By Start / Limit-Hit TimeBy CLI / UI Remaining Time
WINDOW PROFILE
Gemini App (5h Rolling)Antigravity (5h refresh)Weekly limit (7 days)Custom Duration
CUSTOM WINDOW (HOURS)
WHEN YOU STARTED OR HIT THE LIMIT
Now-30m-1h-2h
REMAINING HOURS
REMAINING MINUTES
2h 30m4h 45m24h 0m5d (120h)
ESTIMATED RECOVERY TELEMETRY
ESTIMATED LOCAL UNLOCK
Wed, Dec 2 · 20:13 (UTC)
TIME REMAINING
04:59:55
Export .ics Alert[Google Calendar ↗](https://calendar.google.com/calendar/render?action=TEMPLATE&text=Gemini+Rolling+Quota+Window+Recovery&dates=20261202T201300Z%2F20261202T202800Z&details=Estimated+recovery+timestamp+calculated+by+ResetGemini.com.+Check+gemini.google.com%2Fusage+or+Antigravity+%2Fusage+before+heavy+prompts.%0A%0Ahttps%3A%2F%2Fresetgemini.com%2Fantigravity-quota%2F)Copy Timer LinkBrowser Alert
HIGH FREQUENCY DIAGNOSTICS
## Frequently Asked Questions
When was the last Google Antigravity quota reset?
The most recent announced one-time Google Antigravity quota reset was on Dec 1, 2026 (Full reset, All plans), out of 18 tracked resets since May 21, 2026. One-time global resets are announced by the Antigravity team on X and refill everyone’s current 5-hour and weekly meters immediately.
Why does Antigravity say my quota refreshes in days, not five hours?
You reached the weekly limit, not just the five-hour limit. On AI Pro and AI Ultra the quota refreshes every five hours only until the weekly limit is reached; after that you wait for the weekly refresh. On Free and Google AI Plus the quota only refreshes weekly. It is not a bug.
Can I keep working when my Antigravity quota runs out?
On AI Pro and AI Ultra you can spend purchased AI credits once the plan quota is used up; /credits in the Antigravity CLI shows your balance. You can also switch to the other model group, which has its own limits. Otherwise, wait for the refresh time shown in the usage panel.
How do I check my remaining Antigravity quota?
Run /usage (alias /quota) in the Antigravity CLI, or open the model selector in the editor and choose View Usage. Both show the weekly and five-hour limits left for each model group.
Did Google roll back the 4× custom agent quota multiplier in Antigravity CLI (Issue #1890)?
Yes. After initially introducing an undocumented 4.00× quota multiplier for custom agents (--agent, .agents/agents/*, plugin agents, and subagents) in agy 1.5.17 and closing Issue #1890 as intentional on November 27, 2026, Google reverted the change server-side on November 30, 2026 at 06:00 UTC.
Do I need to downgrade Antigravity CLI to 1.5.16 or update after the Issue #1890 rollback?
No. Google confirmed the revert was applied server-side with no client update required, so agy 1.5.17 and newer versions immediately return to the standard 1× quota burn rate. However, the revert is a rate rollback rather than a quota refill, so quota burned between Nov 26 and Nov 30 is not automatically restored.
DEEP DIVE GUIDES
## Targeted Modules by Product & Intent
[Gemini API & AI Studio 00:00 PT RPD vs 60s RPM/TPM](https://resetgemini.com/api-quota-reset/)[Gemini App Limits Free · AI Plus · Pro · Ultra](https://resetgemini.com/app-limits/)[Gemini CLI & Code Assist 1,000–2,000 Requests a Day](https://resetgemini.com/cli-quota/)[How to Reset Gemini Memory · History · Default App · CLI](https://resetgemini.com/how-to-reset-gemini/)[Gemini 429 & API Errors RESOURCE_EXHAUSTED · 503 · 500 · 504](https://resetgemini.com/gemini-429-error/)[Gemini 4 Limits Carbon · Hydrogen · Neon · Argon](https://resetgemini.com/gemini-4-limits/)[Gemini Plans Compared Free · AI Plus · AI Pro · AI Ultra](https://resetgemini.com/gemini-plans-compare/)[Reset Not Working? 5h vs Weekly · PT vs UTC · UI Lag](https://resetgemini.com/gemini-reset-not-working/)[Gemini Free Limits & Reset App · AI Studio · Antigravity · CLI](https://resetgemini.com/gemini-free-limits/)
Sponsorship
## Reach Gemini users
Shown on**Every page of resetgemini.com**
Price**$199 /mo**
Ad spots**4 of 4 left**
Claim your ad spot
Email us your product → we review → pay and go live.
Questions? ads@resetgemini.com
