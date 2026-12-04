---
title: 'Codex Usage Limit: Real Cap or the 40,000-Account Bug? - DEV Community'
id: codex-usage-limit-real-cap-or-the-40000-account-bug-dev-community
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:10:14.907635Z'
updated: '2026-12-02T16:36:00.408927Z'
source: https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189
source_domain: dev.to
fetched_at: '2026-12-02T15:10:14.741315Z'
fetch_provider: crawl4ai
status: review
type: note
tier: commentary
content_type: blog
deprecated: false
summary: 'Last updated: November 3, 2026'
utility_score: 9.0
---

#  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#codex-usage-limit-real-cap-or-the-40000account-bug) Codex Usage Limit: Real Cap or the 40,000-Account Bug? 
_Last updated: November 3, 2026_
**Short answer:** On October 20, 2026, OpenAI publicly confirmed that a bug applied the wrong usage limits to approximately 40,000 Codex accounts. So a meter draining at a speed that makes no sense may not mean you hit a real cap at all, and this guide separates that confirmed bug from real usage limits, which have no fixed messages-per-day number.
Your Codex usage limit just ran out — again — and you have barely done any real work. Before you blame your plan, read this: on October 20, 2026, OpenAI publicly confirmed that a bug applied the **wrong usage limits to approximately 40,000 Codex accounts**. If your meter has been draining at a speed that makes no sense this week, you may not have hit a real cap at all.
This guide separates the two situations. You will learn exactly what OpenAI admitted, how Codex limits actually work on each plan, how to check your real usage in under a minute, the six signs that your limit error is the bug rather than your own usage, when your limit resets, and what to do while you wait for quota to come back.
For a related device fix, see our guide on [Apple Watch wrong time](https://theglitchfixer.blogspot.com/2026/11/apple-watch-wrong-time-daylight-saving-fix.html) after a daylight-saving change.
**Update: October 28, 2026.** Re-checked against OpenAI's Help Center on October 28. The estimates table, the shared Work and Codex allowance, the five-hour and weekly windows, and the rule that Pro 100, Pro 200 and Pro 500 currently have no five-hour limit still match the [Help Center article](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex). The Help Center also confirms that Fast mode uses included allowance at 2.5 times the Standard rate and Ultrafast at 8 times, that Support cannot reset limits. The planned Pro 200 allowance reduction was canceled on October 29, 2026 — the higher allowance is kept, and the lower allowance was doubled to match it, at the same $200/mo. The October 20 statement about approximately 40,000 accounts and any credits update could not be verified from an OpenAI page in this check, and no follow-up statement appeared in the Help Center pages checked.
##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#what-openai-actually-confirmed-about-the-codex-limits-bug) What OpenAI actually confirmed about the Codex limits bug 
Reports started over the weekend of October 17–18, 2026: subscribers said their Codex quota was draining far faster than the same work had cost a week earlier. On October 20, Tibo Sottiaux — the OpenAI lead for Codex and ChatGPT — answered publicly on X:
On October 20, Tibo Sottiaux, the OpenAI lead for Codex and ChatGPT, said in a public post that reports of usage draining faster than expected over the weekend had led OpenAI to identify approximately 40,000 accounts where the usage limits applied did not match the plan the user had selected, that OpenAI had corrected the issue, was reaching out to affected users individually, and would add credits to affected accounts. The exact wording of that post was not re-verified for this update.
Three things in that statement matter for you:
  * **The bug is fixed on OpenAI's side.** The wrong limits are no longer being applied.
  * **OpenAI is contacting affected users individually** — you do not need to file a claim to be on the list.
  * **Affected accounts get credits added.** OpenAI has not said how many credits, or exactly when they land.


What OpenAI has _not_ said is just as important. It has not named the plans involved, has not published a way to check whether your account is one of the 40,000, and has not linked this bug to every fast-drain report — including the separate complaints about GPT-6.1 Sol usage. So the honest position is: some limit errors this week are the confirmed bug, some are real caps, and the checks below are how you tell them apart.
##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#how-codex-usage-limits-actually-work) How Codex usage limits actually work 
Codex does not have a fixed "messages per day" number. OpenAI's own Help Center article is explicit: the ranges "are estimates, not guaranteed message counts," because what a message costs depends on the model, the size and complexity of the task, how much context the agent holds, reasoning effort, tool use, and whether the task runs locally or in the cloud. Two more facts shape everything:
  * **Codex and ChatGPT Work share one allowance.** Heavy Work sessions drain the same pool your coding uses.
  * **Local messages and cloud chats share the pool too** — and cloud tasks usually cost more per task than local messages.


###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#the-two-meters-a-5hour-window-and-a-weekly-cap) The two meters: a 5-hour window and a weekly cap 
On **Plus and Standard Business** , usage is metered in a rolling five-hour window, and a weekly limit may also apply on top. OpenAI's published estimates for local messages per five-hour window on Plus are:  
| Model  | Estimated local messages per 5 hours (Plus)  |  
| --- | --- |  
| GPT-6 Astra  | 5–45  |  
| GPT-6.1 Sol  | 15–160  |  
| GPT-6 Sol  | 15–150  |  
| GPT-6 Luna  | 350–3,000  |  
On **Pro plans there is currently no five-hour limit** — only the weekly allowance gates you. That is why a Pro user who suddenly hits a wall mid-afternoon should look at the weekly meter first. (The five-hour window itself is not new trouble: OpenAI restored it for Plus back on August 25, 2026, after a temporary removal, and said so publicly at the time.)
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#what-burns-your-allowance-faster-than-you-expect) What burns your allowance faster than you expect 
  * **Speed modes.** Fast mode uses your included usage at 2.5× the Standard rate; Ultrafast on GPT-6 Astra or GPT-6.1 Sol uses it at 8×.
  * **Image generation** uses included limits roughly 3–5× faster than a similar text-only turn.
  * **Long sessions with big context.** The more of your codebase the agent holds, the more each message costs.
  * **Extra baggage on every message.** A large AGENTS.md file and every enabled MCP server add context — and cost — to each request.


##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#how-to-check-your-real-codex-usage-60-seconds) How to check your real Codex usage (60 seconds) 
Do not guess from memory. OpenAI gives you two official places to look, and they should agree with each other:
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#option-1-the-usage-dashboard-works-everywhere) Option 1: The usage dashboard (works everywhere) 
  1. Go to **chatgpt.com/codex/settings/usage** — or open ChatGPT Settings → Usage.
  2. Read the meters for the current window and the week. Note the percentage used _and_ the reset time shown next to each limit.
  3. If you use the Codex app, the same information lives under Settings → Usage & billing, including a usage analytics breakdown by model and by chat.


###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#option-2-status-inside-the-codex-cli) Option 2: /status inside the Codex CLI 
  1. Open a Codex CLI session (or use the CLI built into the desktop app).
  2. Type `/status` and press Enter.
  3. Codex shows your remaining limits for the active session — run it _before_ a long task, not after the task stalls.


OpenAI's own advice is to check the dashboard every week or two so you learn your normal pace. That baseline is what makes an abnormal drain obvious when it happens.
##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#false-limit-or-real-limit-the-6-signs) False limit or real limit? The 6 signs 
Work through this checklist against what your dashboard shows. The more "bug" signs match, the less likely your own usage explains the wall.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#signs-it-is-probably-the-bug-or-a-counting-error) Signs it is probably the bug (or a counting error) 
  1. **The percentage jumped in a huge leap.** In one public GitHub report from October 16, a Pro account's weekly meter went from 19% to 75% in about 15 minutes of ordinary work. Real usage climbs; it does not teleport.
  2. **Usage is attributed to a model you never selected.** One Pro user found roughly 80% of a week's usage charged to GPT-6 Astra in the analytics view while every individual chat showed GPT-6.1 Sol. If the by-model chart and the per-chat breakdown disagree, the counting is wrong somewhere.
  3. **Two official meters contradict each other.** Users have been refused Codex code reviews for "usage limits" while the usage page showed half the weekly allowance still remaining. Contradictory meters are an OpenAI-side problem, not yours.
  4. **The drain started over the October 17–18 weekend** with no change in how you work — that is the exact window OpenAI's statement covers.


###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#signs-it-is-probably-a-real-limit) Signs it is probably a real limit 
  1. **Your settings explain it.** You have been running Fast or Ultrafast mode, maximum reasoning, image generation, or very long high-context sessions. At 2.5×–8× burn rates, a real cap arrives fast.
  2. **You are a grandfathered Pro $200 subscriber approaching October 30.** OpenAI's Help Center says grandfathering applies if you had an active Pro 200 subscription at any point from September 22, 2026 through 10 a.m. Pacific Time on September 29, 2026. The planned Pro 200 allowance reduction was canceled on October 29, 2026 — the higher allowance is kept, and the lower allowance was doubled to match it, at the same $200/mo.


If signs 1–4 fit you, the practical move is patience plus evidence: screenshot your dashboard meters (percentages and reset times), note the dates, and watch for OpenAI's individual outreach and the promised credits. If you contact Support, those screenshots and timestamps are what a counting investigation needs.
##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#when-does-the-codex-usage-limit-reset) When does the Codex usage limit reset? 
  * **The 5-hour window (Plus and Business)** is rolling: usage frees up five hours after it was spent, not at midnight. A heavy 9 a.m. stretch has cleared by 2 p.m.
  * **The weekly limit** resets on an account-specific date and time — yours is shown in the usage dashboard next to the weekly meter. There is no single global reset moment for everyone.
  * **Banked and purchased resets** can move your reset earlier; if you have a saved reset available, it refreshes the limits it covers when used.
  * **OpenAI-wide resets happen occasionally** — whether an all-subscriber reset also landed on the morning of October 20 alongside the bug statement could not be confirmed from the OpenAI Help Center pages checked for this update. They are goodwill gestures, not a schedule you can count on.
  * **Support cannot reset your limit for you.** OpenAI's help guidance is blunt on this point — asking support for a manual reset will not work. Your real options are below.


##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#what-to-do-while-you-wait-for-quota) What to do while you wait for quota 
  1. **Let the current turn finish.** If you hit the limit mid-task, OpenAI lets the agent complete the turn already in progress, subject to fair use. Do not kill a nearly-done task.
  2. **Switch to a cheaper model.** GPT-6 Luna's allowance stretches dramatically further than Astra or Sol on the same plan. Use the big models for the work that needs them and Luna for routine edits.
  3. **Drop back to Standard speed and sane reasoning.** Fast at 2.5× and Ultrafast at 8× are how allowances evaporate. Save them for deadlines.
  4. **Trim what rides along.** Shrink oversized AGENTS.md files, disable MCP servers you are not using, and start fresh chats instead of dragging a giant context through every message.
  5. **Buy credits if the work cannot wait.** Plus and Pro users who reach their limit can purchase additional ChatGPT credits and keep working on the same plan — no upgrade needed.
  6. **Run local chats on an API key.** Any user can run extra local Codex chats authenticated with an OpenAI API key, billed at standard API rates, completely separate from the subscription allowance. You give up cloud features (GitHub code review, Slack) on those sessions.


##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#lookalike-errors-that-are-not-your-usage-limit) Lookalike errors that are NOT your usage limit 
  * **"Selected model is at capacity. Please try a different model."** That is OpenAI-side serving capacity for that model in your region — not your quota. Your remaining usage does not affect it. Wait a few minutes or switch models with `/model`.
  * **Codex stops you in regular Chat mode instead.** Limit messages inside Codex and Work come from the shared agentic allowance; a plain Chat conversation does not draw on it. If Chat itself is erroring, that is a different problem — see our guide to the [ChatGPT "Model Not Found" error and its 6 fixes](https://theglitchfixer.blogspot.com/2026/10/chatgpt-model-not-found-error-6-fixes.html).
  * **Privacy or account confusion while you troubleshoot.** While you are in ChatGPT settings checking usage, it is also worth knowing about the newest account feature — our walkthrough of [ChatGPT Locked Chats and the PIN reset warning](https://theglitchfixer.blogspot.com/2026/10/chatgpt-locked-chats-how-to-lock-chats.html) covers what locking does and does not protect.


##  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#frequently-asked-questions) Frequently asked questions 
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#what-is-the-codex-usage-limit-bug-openai-confirmed) What is the Codex usage limit bug OpenAI confirmed? 
On October 20, 2026, OpenAI's Codex lead Tibo Sottiaux said approximately 40,000 accounts had an inconsistency where the usage limits applied did not match the plan the user had actually selected. OpenAI says it has corrected the issue, is reaching out to affected users individually, and will add credits to affected accounts.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#how-do-i-check-my-codex-usage-limit) How do I check my Codex usage limit? 
Open the usage dashboard at chatgpt.com/codex/settings/usage (or ChatGPT Settings → Usage) to see your current limits and reset times. Inside an active Codex CLI session, type /status to see your remaining limits without leaving the terminal.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#when-does-my-codex-usage-limit-reset) When does my Codex usage limit reset? 
On Plus and Business, the five-hour window is rolling — usage frees up five hours after it was spent — and the weekly cap resets on the account-specific date shown in your usage dashboard. Pro plans currently have no five-hour limit, so the weekly reset is the one that matters.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#can-openai-support-reset-my-codex-limit) Can OpenAI Support reset my Codex limit? 
No. OpenAI's help guidance states that Support cannot reset ChatGPT or Codex limits. Your options are to wait for the reset shown in your dashboard, use a banked reset if you have one, buy additional credits on Plus or Pro, or run local chats with an API key.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#why-is-my-codex-usage-draining-so-fast-if-i-am-not-one-of-the-40000-accounts) Why is my Codex usage draining so fast if I am not one of the 40,000 accounts? 
Because the meter counts work, not messages. Fast mode burns included usage at 2.5× and Ultrafast at 8× the Standard rate, image generation runs about 3–5× faster, cloud tasks cost more than local ones, and long sessions carrying a large context — plus big AGENTS.md files and extra MCP servers — raise the cost of every single message.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#what-should-i-do-if-i-think-the-bug-drained-my-quota) What should I do if I think the bug drained my quota? 
Screenshot your usage dashboard showing the percentages, the by-model breakdown, and the reset times, and note when the abnormal drain happened. OpenAI says it is contacting affected users individually and adding credits, so keep that evidence in case you need to follow up with Support about a counting error.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#can-i-buy-extra-credits-without-upgrading) Can I buy extra credits without upgrading? 
Yes — Plus and Pro can buy extra credits, no upgrade needed.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#what-burns-allowance-fastest) What burns allowance fastest? 
Fast at 2.5x, Ultrafast at 8x, images about 3 to 5x a text turn, cloud over local, plus long context, AGENTS.md, and MCP servers.
###  [ ](https://dev.to/theglitchfixer/codex-usage-limit-real-cap-or-the-40000-account-bug-3189#is-codex-really-capped-or-is-my-account-bugged) Is Codex really capped, or is my account bugged? 
Both are real. Codex has real limits — a 5-hour window and a weekly cap — and OpenAI confirmed on October 20, 2026 that a bug applied the wrong limits to about 40,000 accounts. Use the 6 signs in this guide to tell them apart: if your drain matches the bug pattern, screenshot your usage dashboard and keep the evidence for Support; if it matches the meter rules, such as Fast mode at 2.5x and Ultrafast at 8x, it is a real limit that frees up on the reset shown in your dashboard.
**Bottom line:** a Codex limit that arrives after a weekend of normal work, in one giant percentage leap, is worth suspecting — OpenAI has admitted the counting was wrong for roughly 40,000 accounts. Check the dashboard, run the six-sign test, and stretch what you have left with cheaper models and Standard speed until your reset lands.
Taking a break from coding? See the [Xbox Game Pass new games October 26–30](https://theglitchfixer.blogspot.com/2026/10/xbox-game-pass-new-games-50-titles.html) — 50 new titles arrive, and only 3 are on Game Pass.
[ The DEV Team ](https://dev.to/devteam) Promoted
Dropdown menu


##  [Why Your AI Agent Keeps Forgetting (and Getting Slower): 4 Memory Options and 3 Context Fixes](https://dev.to/googleai/why-your-ai-agent-keeps-forgetting-and-getting-slower-4-memory-options-and-3-context-fixes-2e02?bb=264952)
Most AI agents have two memory problems: they forget what a user told them last week, and every turn costs more than the one before.
In this episode of AI Agent Clinic, Google Cloud engineer Laxmi Harikumar and developer Miles Libbey compare 4 ways to give an agent memory and 3 fixes for keeping context small, using an agent built with Agent Development Kit (ADK).
Read More 
[ Google Cloud ](https://adsapi.daily.dev/v1/publishers/c?id=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJPYmplY3QiOnsiY3BjIjoiMCIsImVjIjoiMCIsImJtIjoib2xkbG9naWMiLCJpIjoiNmNiOGJiMWEtMTE3NS00ZmRjLWIzMGUtMTJjZjkyYzkzYzE1IiwidSI6Imh0dHBzOi8vY2xvdWQuZ29vZ2xlLmNvbS9nY3A_dXRtX3NvdXJjZT1EYWlseURldlx1MDAyNnV0bV9tZWRpdW09ZGlzcGxheVx1MDAyNnV0bV9jYW1wYWlnbj1DbG91ZC1TUy1EUi1HQ1AtMTcxMzY1OC1HQ1AtRFItTkEtVVMtZW4tRGFpbHlEZXYtRGlzcGxheS1EaXNwbGF5LUFsbC0lZXBpZCEtJWVjaWQhLUdlbmVyaWNHQ1BcdTAwMjZ1dG1fY29udGVudD17ZGV2aWNlfS17YWRncm91cGlkfS17bmV0d29ya30te3RhcmdldGlkfS17bG9jX3BoeXNpY2FsX21zfS17Y2FtcGFpZ25pZH0iLCJwaWQiOiI3ZDcxMzMxZi00ODNhLTRkY2YtYTkwMC1lYWMyNjA3YjUxMGUiLCJhaSI6IjFhNjY4ZGE2LWY3NjEtNDAzZi1hMjY4LTU1MDNlOGQyYThhNyIsImMiOiIwOTEyNGEwMi1iYzYzLTQzODYtODg3OS00OTRkODUxY2Q2MzUiLCJhIjoiZTRkM2NjYWEtNDE5Ni00MjA2LTkxMzctN2MwYjk0OTIxZTVmIiwicCI6ImRlZmF1bHRfY2FyZCIsInRpZCI6IjBhN2MzNmIzLTM0OWItNDZiNi04NTMxLTQ2YWMyMjFlNWRiYSIsInRpZHMiOlsiMGE3YzM2YjMtMzQ5Yi00NmI2LTg1MzEtNDZhYzIyMWU1ZGJhIl0sImNyIjoiMjc3MTVjOWYtMDczYS00ZmViLWFjMjktZjE2M2ExMjc4MmExIiwidXMiOiI3ZDcxMzMxZi00ODNhLTRkY2YtYTkwMC1lYWMyNjA3YjUxMGU6YW5vbi0zYTI0NDdiYy03Y2E3LTRhN2MtYWIyNC1iNGUxY2M5NzViZGQiLCJ0IjoxNzk2MjI0MjExfX0.FadQgBhhFOnvOWalzCyD-G0jQMxLuHTnP_pULvWmk3M) Promoted
## [$300 Free Credits for Your Google Cloud Projects](https://adsapi.daily.dev/v1/publishers/c?id=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJPYmplY3QiOnsiY3BjIjoiMCIsImVjIjoiMCIsImJtIjoib2xkbG9naWMiLCJpIjoiNmNiOGJiMWEtMTE3NS00ZmRjLWIzMGUtMTJjZjkyYzkzYzE1IiwidSI6Imh0dHBzOi8vY2xvdWQuZ29vZ2xlLmNvbS9nY3A_dXRtX3NvdXJjZT1EYWlseURldlx1MDAyNnV0bV9tZWRpdW09ZGlzcGxheVx1MDAyNnV0bV9jYW1wYWlnbj1DbG91ZC1TUy1EUi1HQ1AtMTcxMzY1OC1HQ1AtRFItTkEtVVMtZW4tRGFpbHlEZXYtRGlzcGxheS1EaXNwbGF5LUFsbC0lZXBpZCEtJWVjaWQhLUdlbmVyaWNHQ1BcdTAwMjZ1dG1fY29udGVudD17ZGV2aWNlfS17YWRncm91cGlkfS17bmV0d29ya30te3RhcmdldGlkfS17bG9jX3BoeXNpY2FsX21zfS17Y2FtcGFpZ25pZH0iLCJwaWQiOiI3ZDcxMzMxZi00ODNhLTRkY2YtYTkwMC1lYWMyNjA3YjUxMGUiLCJhaSI6IjFhNjY4ZGE2LWY3NjEtNDAzZi1hMjY4LTU1MDNlOGQyYThhNyIsImMiOiIwOTEyNGEwMi1iYzYzLTQzODYtODg3OS00OTRkODUxY2Q2MzUiLCJhIjoiZTRkM2NjYWEtNDE5Ni00MjA2LTkxMzctN2MwYjk0OTIxZTVmIiwicCI6ImRlZmF1bHRfY2FyZCIsInRpZCI6IjBhN2MzNmIzLTM0OWItNDZiNi04NTMxLTQ2YWMyMjFlNWRiYSIsInRpZHMiOlsiMGE3YzM2YjMtMzQ5Yi00NmI2LTg1MzEtNDZhYzIyMWU1ZGJhIl0sImNyIjoiMjc3MTVjOWYtMDczYS00ZmViLWFjMjktZjE2M2ExMjc4MmExIiwidXMiOiI3ZDcxMzMxZi00ODNhLTRkY2YtYTkwMC1lYWMyNjA3YjUxMGU6YW5vbi0zYTI0NDdiYy03Y2E3LTRhN2MtYWIyNC1iNGUxY2M5NzViZGQiLCJ0IjoxNzk2MjI0MjExfX0.FadQgBhhFOnvOWalzCyD-G0jQMxLuHTnP_pULvWmk3M)
Easily integrate with Google Cloud's AI, AppDev, and data services. Avoid vendor lock-in and run your apps on open source solutions. Start your proof of concept with Google Cloud’s easy-to-use platform, tools, and APIs.
[ Google Cloud ](https://adsapi.daily.dev/v1/publishers/c?id=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJPYmplY3QiOnsiY3BjIjoiMCIsImVjIjoiMCIsImJtIjoib2xkbG9naWMiLCJpIjoiZWEwODc1YWYtODE5Mi00NTY2LWExOWItZGM3MTZlNjhhNTM3IiwidSI6Imh0dHBzOi8vY2xvdWQuZ29vZ2xlLmNvbS91c2UtY2FzZXMvYXBwbGljYXRpb24tZGV2ZWxvcG1lbnQ_dXRtX3NvdXJjZT1EYWlseURldlx1MDAyNnV0bV9tZWRpdW09ZGlzcGxheVx1MDAyNnV0bV9jYW1wYWlnbj1DbG91ZC1TUy1EUi1HQ1AtMTcxMzY1OC1HQ1AtRFItTkEtVVMtZW4tRGFpbHlEZXYtRGlzcGxheS1EaXNwbGF5LUFsbC0lZXBpZCEtJWVjaWQhLVdlYkRldlx1MDAyNnV0bV9jb250ZW50PXtkZXZpY2V9LXthZGdyb3VwaWR9LXtuZXR3b3JrfS17dGFyZ2V0aWR9LXtsb2NfcGh5c2ljYWxfbXN9LXtjYW1wYWlnbmlkfSIsInBpZCI6IjdkNzEzMzFmLTQ4M2EtNGRjZi1hOTAwLWVhYzI2MDdiNTEwZSIsImFpIjoiMWE2NjhkYTYtZjc2MS00MDNmLWEyNjgtNTUwM2U4ZDJhOGE3IiwiYyI6IjA5MTI0YTAyLWJjNjMtNDM4Ni04ODc5LTQ5NGQ4NTFjZDYzNSIsImEiOiJlNGQzY2NhYS00MTk2LTQyMDYtOTEzNy03YzBiOTQ5MjFlNWYiLCJwIjoiZGVmYXVsdF9jYXJkIiwidGlkIjoiMGE3YzM2YjMtMzQ5Yi00NmI2LTg1MzEtNDZhYzIyMWU1ZGJhIiwidGlkcyI6WyIwYTdjMzZiMy0zNDliLTQ2YjYtODUzMS00NmFjMjIxZTVkYmEiXSwiY3IiOiJkZmU5ZWMwOC0yMTAxLTQyNDQtOWRmMS1kMGU1MWRhNDQ1YjIiLCJ1cyI6IjdkNzEzMzFmLTQ4M2EtNGRjZi1hOTAwLWVhYzI2MDdiNTEwZTphbm9uLTNhMjQ0N2JjLTdjYTctNGE3Yy1hYjI0LWI0ZTFjYzk3NWJkZCIsInQiOjE3OTYyMjQyMTF9fQ.z8ArgHD804TIGM3p86L6WsGeTSAhu94ZKncpKB3249I) Promoted
## [Save Up to 91% on Cloud Compute With Spot VMs](https://adsapi.daily.dev/v1/publishers/c?id=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJPYmplY3QiOnsiY3BjIjoiMCIsImVjIjoiMCIsImJtIjoib2xkbG9naWMiLCJpIjoiZWEwODc1YWYtODE5Mi00NTY2LWExOWItZGM3MTZlNjhhNTM3IiwidSI6Imh0dHBzOi8vY2xvdWQuZ29vZ2xlLmNvbS91c2UtY2FzZXMvYXBwbGljYXRpb24tZGV2ZWxvcG1lbnQ_dXRtX3NvdXJjZT1EYWlseURldlx1MDAyNnV0bV9tZWRpdW09ZGlzcGxheVx1MDAyNnV0bV9jYW1wYWlnbj1DbG91ZC1TUy1EUi1HQ1AtMTcxMzY1OC1HQ1AtRFItTkEtVVMtZW4tRGFpbHlEZXYtRGlzcGxheS1EaXNwbGF5LUFsbC0lZXBpZCEtJWVjaWQhLVdlYkRldlx1MDAyNnV0bV9jb250ZW50PXtkZXZpY2V9LXthZGdyb3VwaWR9LXtuZXR3b3JrfS17dGFyZ2V0aWR9LXtsb2NfcGh5c2ljYWxfbXN9LXtjYW1wYWlnbmlkfSIsInBpZCI6IjdkNzEzMzFmLTQ4M2EtNGRjZi1hOTAwLWVhYzI2MDdiNTEwZSIsImFpIjoiMWE2NjhkYTYtZjc2MS00MDNmLWEyNjgtNTUwM2U4ZDJhOGE3IiwiYyI6IjA5MTI0YTAyLWJjNjMtNDM4Ni04ODc5LTQ5NGQ4NTFjZDYzNSIsImEiOiJlNGQzY2NhYS00MTk2LTQyMDYtOTEzNy03YzBiOTQ5MjFlNWYiLCJwIjoiZGVmYXVsdF9jYXJkIiwidGlkIjoiMGE3YzM2YjMtMzQ5Yi00NmI2LTg1MzEtNDZhYzIyMWU1ZGJhIiwidGlkcyI6WyIwYTdjMzZiMy0zNDliLTQ2YjYtODUzMS00NmFjMjIxZTVkYmEiXSwiY3IiOiJkZmU5ZWMwOC0yMTAxLTQyNDQtOWRmMS1kMGU1MWRhNDQ1YjIiLCJ1cyI6IjdkNzEzMzFmLTQ4M2EtNGRjZi1hOTAwLWVhYzI2MDdiNTEwZTphbm9uLTNhMjQ0N2JjLTdjYTctNGE3Yy1hYjI0LWI0ZTFjYzk3NWJkZCIsInQiOjE3OTYyMjQyMTF9fQ.z8ArgHD804TIGM3p86L6WsGeTSAhu94ZKncpKB3249I)
Run VMs on high-performance and reliable cloud infrastructure. Choose from preset or custom machine types for web servers, databases, and applications that fuel your agents.
[ The DEV Team ](https://dev.to/devteam) Promoted
Dropdown menu


##  [Why Your AI Agent Keeps Forgetting (and Getting Slower): 4 Memory Options and 3 Context Fixes](https://dev.to/googleai/why-your-ai-agent-keeps-forgetting-and-getting-slower-4-memory-options-and-3-context-fixes-2e02?bb=264951)
Most AI agents have two memory problems: they forget what a user told them last week, and every turn costs more than the one before.
In this episode of AI Agent Clinic, Google Cloud engineer Laxmi Harikumar and developer Miles Libbey compare 4 ways to give an agent memory and 3 fixes for keeping context small, using an agent built with Agent Development Kit (ADK).
DEV is Hiring
Dropdown menu


#  Help take care of the DEV community. 
Our new Community Manager will support members, spotlight great writers, and keep DEV welcoming and high quality. 
[ Read the Post and Apply ](https://dev.to/devteam/want-to-make-dev-your-full-time-job-were-hiring-a-community-manager-4p1f?bb=264895)
We're a place where coders share, stay up-to-date and grow their careers. 
