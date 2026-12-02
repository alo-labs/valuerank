---
title: 'Codex Usage Limits by Plan (2026): 5-Hour, Weekly, Reset'
id: codex-usage-limits-by-plan-2026-5-hour-weekly-reset
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:10:26.654328Z'
updated: '2026-12-02T16:36:00.421820Z'
source: https://www.betterclaw.io/blog/chatgpt-codex-shared-usage-limit
source_domain: www.betterclaw.io
fetched_at: '2026-12-02T15:10:25.626621Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'BetterClaw (checked 2026-11-19/20): per-plan windows, 6.2 message ranges,
  Fast 2x/Ultrafast 6x, Pro no 5h limit (OpenAI help 18 Nov), announced December shared
  ChatGPT+Codex allowance (no date or sizes as of 19 Nov). Secondary; no user measurements.'
utility_score: 10.0
---

[Models and Pricing](https://www.betterclaw.io/blog/category/models-and-pricing)Updated November 20, 2026November 6, 2026 15 min read
# Codex Usage Limits by Plan (2026): 5-Hour, Weekly, Reset
Codex usage limits by plan (Go, Plus, Pro, Business): the 5-hour and weekly windows, how to check and reset them, credits, and the December shared pool.
[Shabnam Katoch](https://www.betterclaw.io/author/shabnam-katoch)
Growth Head
7-day free trial
### [Try it free. 7 days on us.](https://www.betterclaw.io/free-plan)
Launch an AI agent in minutes. No code, no Docker, no config files.Pick any plan and use it free for a week. Bring your own API key, zero markup.
[Start your free trial ](https://www.betterclaw.io/)
Any plan · BYOK · No Docker
Everything below was checked on **19–20 November 2026** against OpenAI's [Codex pricing page](https://developers.openai.com/codex/pricing), its help-centre articles and the `openai/codex` source (CLI 0.171.0, released 20 November). Where OpenAI publishes no number, we say so rather than guess.
##  Codex usage limits by plan 
Two tables. The first is the shape of the limit on each plan. The second is the only set of numbers OpenAI actually publishes.
###  Which window applies on your plan   
|  Plan   |  Price   |  Five-hour window   |  Weekly window   |  What OpenAI publishes   |  
| --- | --- | --- | --- | --- |  
|  Free   |  $0   |  —   |  — (limited, "quick coding tasks")   |  GPT-6 Luna only, in the desktop app only   |  
|  Go   |  $8/mo   |  —   |  — (**monthly** allowance)   |  GPT-6 Luna only, in the desktop app only; no numbers   |  
|  Plus   |  $20/mo   |  **Yes**  |  **Yes**  |  message ranges below; limited GPT-6 Astra, credits for more   |  
|  Pro 100 / 200 / 500   |  $100 / $200 / $500 per month   |  **No** ("currently")   |  **Yes**  |  no numbers; Pro 100 and 500 doubled on 29 Oct; Ultrafast on Pro 500 (and GPT-6.2 Sol Ultrafast on Pro 200)   |  
|  Business Standard   |  $20/user/mo annual ($25 monthly)   |  **Yes**  |  **Yes**  |  same ranges as Plus; limited Astra   |  
|  Business Premium   |  (seat upgrade)   |  **Yes**  |  "more usage than Standard, with no 5-hour limit"   |  
|  Enterprise / Edu   |  contact sales   |  depends on billing   |  depends   |  flexible pricing: "no fixed rate limits, usage scales with credits"; otherwise same per-seat limits as Plus   |  
Sources: OpenAI's Codex pricing page; "[Managing usage with GPT-6 Astra in Work and Codex](https://help.openai.com/en/articles/20001516-managing-usage-with-gpt-6-astra-in-work-and-codex)" (updated 18 November: "_Pro 100, Pro 200 and Pro 500 currently have no five-hour usage limit in Work and Codex_ "); "[How resets work in Codex](https://help.openai.com/en/articles/20001498-how-resets-work-in-codex)" (a full reset restores "Go: the monthly allowance; Plus and Business Standard: the 5-hour and weekly allowances; Pro: the weekly allowance"); "[ChatGPT Business models and limits](https://help.openai.com/en/articles/12003714-chatgpt-business-models-and-limits)".
Note the word _currently_. OpenAI uses it on every page that mentions Pro's missing five-hour window, and the five-hour limit has already been switched off and on once this year.
###  Estimated local messages per five hours (Plus and Business Standard)   
|  Model   |  Plus   |  Business Standard   |  
| --- | --- | --- |  
|  GPT-6.2 Astra (new, 17 Nov)   |  6–50   |  6–50   |  
|  GPT-6.2 Sol (new, 17 Nov)   |  17–180   |  17–180   |  
|  GPT-6 Astra   |  5–45   |  5–45   |  
|  GPT-6.1 Sol   |  15–160   |  15–160   |  
|  GPT-6.1 Terra   |  35–285   |  35–285   |  
|  GPT-6 Sol   |  15–150   |  15–150   |  
|  GPT-6 Luna   |  350–3,000   |  350–3,000   |  
Source: developers.openai.com/codex/pricing, 19 November 2026. OpenAI's own caveats: these are "local messages per five-hour period", "not fixed message limits", "cloud tasks may use more of your allowance than local messages", and "weekly limits may also apply". There are **no published numbers for Go, any Pro tier, Business Premium, Enterprise or Edu**. (The older chatgpt.com/codex/pricing page still shows GPT-5.5, which left Codex in October; use the developers page.)
A quick exchange rate, using the midpoints of OpenAI's ranges (our arithmetic, not OpenAI's): **one GPT-6.2 Astra message costs about the same allowance as 3.5 GPT-6.2 Sol messages or 60 GPT-6 Luna messages.** That spread is the single most useful fact on this page. The model you pick decides whether your five hours last five hours.
###  Does Codex still have a 5-hour limit? 
Yes on Plus and Business Standard; no on Pro and Business Premium. A new five-hour window starts with your **first Codex or Work message after the previous window ends** , not on the clock, so you can hit the five-hour cap at 2 pm, send nothing until 7 pm, and start a fresh window then. There is no daily limit on any plan; Go's limit is monthly.
##  How to check your Codex usage 
Four places, all showing the same meters:
  1. **ChatGPT → Settings → Usage** (web). Remaining allowance per window, reset times, credit balance, and, from December, the combined ChatGPT-and-Codex meter. If you use Codex through another app, the **App limits** section is here too. 
  2. **ChatGPT desktop / Codex app → Settings → Usage & billing.** Same meters, plus banked resets, receipts and the "Buy an instant reset" option where it's offered. 
  3. **Codex CLI:`/status`.** Shows the plan next to your account, a bar for each window with **percent left** and the local reset time, and a Credits row. From the source: 


Copy
```
Account:          you@example.com (Pro 200)
Context window:   100% left (2.2K used / 272K)
5h limit:         [███████████░░░░░░░░░] 55% left (resets 09:25)
Weekly limit:     [██████████████░░░░░░] 70% left (resets 09:55)
Credits:          Available

```

On Pro the `5h limit` row is absent; on Go it reads `monthly`.
  1. **Codex CLI:`/usage`.** Opens a small menu: **View analytics** (`/usage daily`, `/usage weekly`, `/usage cumulative` jump straight to token history) and **Redeem reset** , which lists any banked reset you've earned. 


The CLI also warns you before the wall. It prints "Heads up, you have less than 25% of your 5h limit left. Run /status for a breakdown." at 50, 75, 90 and 95 percent used (Plus accounts get the first five-hour warning at 50 percent), and the composer footer shows `⚠ 5h limit: 8% left`.
OpenAI's advice is to check "every week or two". If you run Codex hard, check at the start of every session; it costs three keystrokes.
##  When Codex limits reset, and three ways to reset early 
**Normal resets.** The five-hour window resets about five hours after it started; the weekly window on its own seven-day cycle. The two can end at different times, so "100 % weekly, 10 % five-hour" is a normal state. If you hit a limit mid-task, OpenAI says "the agent will be able to continue working on that turn, subject to fair use limits"; the next turn waits. Support cannot reset limits, switching models does not refill a shared pool, and starting a new chat changes nothing.
Then there are three ways the clock can move early, all added since the summer:  
|  Reset   |  Who gets it   |  What it does   |  Where   |  
| --- | --- | --- | --- |  
|  **Banked reset** (free)   |  promotions, referrals; Plus, Pro, Business, Go   |  saved on your account until you use it; a full one restores both windows on Plus, the weekly on Pro, the monthly on Go   |  Settings → Usage & billing → "1 reset available"; CLI `/usage` → Redeem reset   |  
|  **Automatic (global) reset** (free)   |  whoever an announcement names   |  OpenAI refills the limits directly; nothing to redeem   |  —   |  
|  **Purchased instant reset** (paid, new)   |  eligible **Plus and Pro** personal accounts only   |  restores both windows immediately, even if you have usage left; your next weekly reset becomes 7 days after your next Codex/Work request; no refunds   |  Usage settings on desktop, or the banner after the **weekly** limit (the five-hour limit alone does not trigger it)   |  
Two details worth knowing. A banked reset can only be used when a covered allowance is below 80 percent remaining. And a paid reset "pulls your normal weekly allowance forward rather than adding a separate usage entitlement"; it's a loan from next week, not extra capacity.
Some Plus and Pro accounts also see **Luna Reserve** : once regular usage is gone, a separate, smaller allowance keeps GPT-5.6 Luna available. It's a fallback, not a plan feature, and it isn't offered to everyone.
##  What counts against the allowance 
Everything in Work and Codex except the things OpenAI has explicitly excluded.  
|  Activity   |  How it counts (OpenAI's wording)   |  
| --- | --- |  
|  Local Codex messages (CLI, IDE, desktop app)   |  draws from the Work-and-Codex allowance   |  
|  Codex Cloud tasks   |  "may use more of your allowance than local messages"; no separate VM charge   |  
|  ChatGPT Work tasks, ChatGPT for Excel/Word/PowerPoint, Workspace Agents   |  same pool on plans that share it   |  
|  Fast mode   |  **2×** on GPT-6.2 Astra/Sol; **2.5×** on GPT-6.1 and GPT-6 models   |  
|  Ultrafast   |  from included usage: **6×** on GPT-6.2 models, **8×** on GPT-6 Astra and GPT-6.1 Sol; paid with credits or Enterprise pay-as-you-go: **6×** , except GPT-6.2 at **3×** through 28 February 2027 (Pro 500, Pro 200 for GPT-6.2 Sol only, and eligible Enterprise and Edu plans; not on Plus or Business)   |  
|  Image generation inside Codex   |  "3–5× faster" than a similar turn without images   |  
|  Higher reasoning effort, bigger inputs, multi-step tasks, more MCP servers, long AGENTS.md   |  more tokens, more allowance   |  
|  Auto-review safety checks   |  **free** , don't count   |  
|  Composer predictions (Pro beta)   |  free during the beta   |  
|  Regular Chat, Chat Voice, file uploads, image limits in ChatGPT   |  separate meters (until December, for Chat)   |  
|  Codex with an **API key**  |  API billing; never touches the plan   |  
One line from OpenAI's Astra guide is worth pinning above your desk: "_Astra at Low effort can outperform Sol at High effort._ " Dropping the reasoning slider is the cheapest lever you have, and it often costs nothing in quality.
##  Codex usage limit messages, decoded 
The message you see depends on where you hit the wall.
**Codex CLI** prints a plan-specific line (these are the exact strings in the 0.171.0 source, unchanged from 0.170.0):
  * Plus: "_You've hit your usage limit. Upgrade to Pro (<https://chatgpt.com/explore/pro>), visit <https://chatgpt.com/settings/usage> to purchase more credits or try again at 15:45._" 
  * Pro: "_You've hit your usage limit. Visit<https://chatgpt.com/settings/usage> to purchase more credits or try again at …_" 
  * Free or Go: "_You've hit your usage limit. Upgrade to Plus to continue using Codex (<https://chatgpt.com/explore/plus>), or try again at …_" 
  * Business / Team: "_You've hit your usage limit. To get more access now, send a request to your admin or try again at …_ " 
  * A per-model cap: "_You've hit your usage limit for {model}. Switch to another model now, or try again at …_ " 
  * Plan without Codex: "_To use Codex with your ChatGPT plan, upgrade to Plus_ " (error code `usage_not_included`). 


**ChatGPT desktop and Work mode** show a banner, "_Codex and Work mode usage limit reached — upgrade your plan to continue now, or wait until the limit resets on …_ ", with the reset time at the end. Chat keeps working; Work and Codex wait. Our [decoder entry for that banner](https://www.betterclaw.io/tools/agent-error-decoder/chatgpt-5-hour-work-usage-limit) has the step-by-step.
**Business and Enterprise workspaces** can also see "_Your workspace is out of credits_ " or "_You hit your spend cap set by the owner of your workspace_ "; those are admin settings, not your personal window.
###  `subscription_sharing_usage_limit_exceeded` (OpenCode, Pi and other apps) 
If you use your ChatGPT plan inside a third-party tool through "Sign in with ChatGPT" (OpenCode, Pi, oh-my-pi and similar), the error looks different:
Copy
```
{"code":"subscription_sharing_usage_limit_exceeded",
 "message":"The ChatGPT user has reached their Subscription Sharing usage limit. Ask the user to try again after their usage limit resets or use an API key instead."}

```

It is **not a Codex CLI error** and it is **not necessarily your plan being empty**. Apps that borrow your plan get their own **weekly cap** , a percentage of your overall weekly usage that you set in **Settings → Usage → App limits → Manage limits**. OpenAI's wording: "The app can reach its limit while you still have ChatGPT usage remaining." So Codex CLI can carry on while OpenCode is blocked on the same account. Signing in again does not help ("Signing in again or repeatedly retrying does not restore your usage"), and apps can only spend your credits if you switched that on (it's off by default and needs the app cap at 100 %). Raise the app's weekly percentage, wait for the reset shown in Settings → Usage, or give the tool an API key. Full walkthrough: [`subscription_sharing_usage_limit_exceeded` in the decoder](https://www.betterclaw.io/tools/agent-error-decoder/subscription-sharing-usage-limit-exceeded).
Hermes Agent's local ChatGPT sign-in is different: it goes through the Codex login, so at the plan limit it fails with a plain 429 rather than this error. Its model list and limits are in our [Hermes subscription status](https://www.betterclaw.io/blog/hermes-agent-claude-chatgpt-subscription) guide.
##  Codex token limit vs context window 
People type "codex token limit" meaning two different things. The **usage allowance** is measured in tokens but shown to you as a percentage of a window; there is no published "tokens per day" number on any plan. The **context window** is how much one conversation can hold: GPT-6.1 Sol runs at 500,000 tokens in Work and Codex with no long-context surcharge on included usage, and `/status` shows the live figure for whatever model you're on. When Codex prints "Context automatically compacted" over and over, you've hit the second limit, not the first; start a new chat with a short summary. (That doesn't reset your usage either.)
##  Is there a Codex unlimited plan? 
No. Pro's "unlimited" applies to GPT-5.6 in Chat, "subject to abuse guardrails"; Pro still has an included Work-and-Codex allowance with a weekly window. Business's "virtually unlimited" is Instant chat only; OpenAI's own page says it "does not make reasoning, Pro, ChatGPT Work, Codex, or other tools unlimited." Enterprise workspaces with flexible pricing have "no fixed rate limits", because every token is billed in credits or dollars instead. An API key has no plan window but has rate limits and your spend cap. The honest ranking of "most Codex for a flat fee" is Pro 500 → Pro 200 → Pro 100 → Business Premium → Plus; nothing above that is flat.
##  Understanding ChatGPT and Codex usage limits: what changes in December 
OpenAI's help-centre article "Understanding ChatGPT and Codex usage limits" is three paragraphs long, and the first sentence is the news: "_Starting in December, Plus, Pro, and Business plans' usage allowance will be shared across ChatGPT and Codex as we bring the agentic capabilities of Work into the main ChatGPT experience._ "
What it confirms:
  * One token-measured allowance for ChatGPT and Codex on **Plus, Pro and Business**. 
  * **Instant chat is excluded** ("will not draw from your usage"). 
  * You'll see the combined meter and reset times in **Settings → Usage**. 
  * At the limit: wait, upgrade, or buy credits. 
  * OpenAI "expects most users won't need to wait for their usage to reset more often than they do now." 


What it still doesn't say, as of 19 November: the start date, the size of the new allowance on each plan, whether the five-hour and weekly windows change, and whether GPT-6 Pro's separate chat limit survives. Nothing in the Codex changelog, the ChatGPT release notes or OpenAI's developer pricing page adds to it. Treat any date or number you read elsewhere as a guess.
Picture the failure mode anyway. You point Codex at a refactor in the morning: GPT-6.2 Astra, Fast mode, three cloud tasks. At four o'clock you ask ChatGPT for a client email and get a reset time instead. Today that can't happen, because Chat has its own meter. From December it can. The fix is the same one this article has been building toward: decide which work deserves the plan, and move the rest onto a key.
##  7 legitimate ways to stretch Codex limits 
Every "bypass" guide ends up here, because there is no bypass; there are only levers OpenAI documents.
###  1. Pick the model before you write the prompt 
GPT-6.2 Sol does "more tasks on the same paid plan" than GPT-6.1 Sol, in OpenAI's words, and the ranges agree (17–180 vs 15–160 per five hours on Plus). Default to Sol or Terra; reach for Astra when the task needs it. On credits, GPT-6.2 Astra costs 200 credits per million input tokens, GPT-6.2 Sol 50, GPT-6.1 Terra 25, GPT-6 Luna 2.5.
###  2. Start at low reasoning effort 
"Higher effort can use more of your allowance and does not always produce a better result." Start low, raise only when a task misses.
###  3. Keep AGENTS.md short and MCP servers few 
Codex reads your instruction files on every run and loads at most 32 KiB of them. OpenAI's own tips say "Reduce the size of your AGENTS.md" and "Limit the number of MCP servers you use", because every server adds tool descriptions to every message. Our [AGENTS.md best practices](https://www.betterclaw.io/blog/agents-md-best-practices) guide has a 40-line template; our list of [skills that reduce token usage](https://www.betterclaw.io/blog/skills-that-reduce-token-usage) covers the rest.
###  4. Run fewer parallel and cloud tasks 
Cloud tasks "may use more of your allowance than local messages", and every subagent does its own reading and tool calls. Go parallel when the work splits cleanly, not because five agents look good in the terminal.
###  5. Keep context cached, and leave Fast mode off 
Cached input is a tenth to a twentieth of the price (GPT-6.2 Astra: 10 credits per million cached vs 200 uncached). Continue threads instead of re-pasting files, and don't edit AGENTS.md mid-session. Fast mode doubles the burn on 6.2 models and multiplies it by 2.5 on older ones; it buys latency, not better answers.
###  6. Use a reset only when the weekly window is the problem 
A paid instant reset restores both windows but moves your weekly cycle. If you only ran out of the five-hour window, wait; it comes back on its own. Spend a banked reset first if you have one (`/usage` → Redeem reset).
###  7. Put unattended work on an API key, or behind the subscription as a backup 
OpenAI's pricing page calls Codex with an API key "great for automation in shared environments like CI". API sessions are billed at API rates and leave the plan alone; the trade is no cloud features (GitHub review, Slack). Move `codex exec` jobs and CI to a key. For an agent that runs on your subscription, the equivalent is a second model on another provider that takes over when the plan hits the wall (see below).
##  When an API key beats a ChatGPT plan 
A plan is a flat fee for an allowance that resets. A key has no five-hour or weekly window; you pay per token inside the provider's rate limits. Which wins depends on the shape of the work, not the headline price.
  * **A key tends to win** for steady, automated work (CI, scheduled jobs, overnight runs) that can live on a small model. 
  * **A plan tends to win** for interactive sessions on premium models, and cloud features need one anyway. 


OpenAI warns not to convert one into the other on paper: API token prices "don't estimate included tasks". Run your real workload on a key for a week and compare the bill. (The API credits that Pro and Business subscribers can claim since 28 October are for building with the API; OpenAI states they "do not cover Codex usage through API keys" and don't increase Codex limits.) For whether to call OpenAI directly or through a router, see [OpenRouter vs direct API keys for agents](https://www.betterclaw.io/blog/openrouter-vs-direct-api-agents).
##  Codex vs Claude Code vs your own agent: whose limits bite? 
Switching tools helps less than you'd hope. Anthropic's plans have the same shape: a five-hour session limit and a weekly limit shared across Claude and Claude Code on Pro and Max, weekly only on verified Ultra. The full side-by-side, with prices, models and the cheapest way to lose the five-hour wall on each side, is in our [Codex vs Claude Code usage limits comparison](https://www.betterclaw.io/blog/codex-vs-claude-code).  
|  Codex on a ChatGPT plan   |  Claude Code on a Claude plan   |  Your own agent on API keys   |  
| --- | --- | --- |  
|  Limit type   |  plan allowance, shared with Work today and with ChatGPT from December   |  plan limits shared across Claude and Claude Code   |  provider rate limits and your spend   |  
|  Reset window   |  five-hour + weekly on Plus/Business Standard; weekly only on Pro and Business Premium; monthly on Go   |  five-hour + weekly on Pro and Max; weekly only on verified Ultra   |  none   |  
|  At the cap   |  current turn may finish; then wait, buy credits, use a reset, or switch to a key   |  warnings, then wait or use usage credits   |  rate-limit errors, or a stop at your spend limit   |  
|  Cheapest "no five-hour wall"   |  Pro 100 ($100)   |  verified Ultra ($200)   |  any key   |  
Moving to Claude Code gives you a second allowance, not a different kind of one. If limits are why you're shopping, read our roundup of [Claude Code and ChatGPT rate limit alternatives](https://www.betterclaw.io/blog/claude-code-chatgpt-rate-limit-alternatives-2026) before you move anything.
##  Where BetterClaw fits 
That split, plans for humans and keys for robots, is how BetterClaw is built. Your agent runs on your own API keys across 28+ providers with zero markup, so a Codex reset never decides when your automation runs. There's a free plan (1 agent, 100 credits), Starter at $19, Pro at $49, and a 7-day trial on your first workspace. [See plans and pricing](https://www.betterclaw.io/pricing)
##  Frequently Asked Questions 
###  What are the Codex usage limits on ChatGPT Plus? 
A rolling five-hour window plus a weekly window, both drawn from the allowance Plus shares between Work and Codex. OpenAI's estimates per five hours are 6–50 local messages on GPT-6.2 Astra, 17–180 on GPT-6.2 Sol, 15–160 on GPT-6.1 Sol and 350–3,000 on GPT-6 Luna; cloud tasks use more. Plus can buy credits to continue.
###  Does Codex still have a 5-hour limit? 
On Plus and Business Standard, yes: a window that starts with your first message and lasts about five hours, alongside a weekly limit. Pro 100, 200 and 500 and Business Premium "currently have no five-hour usage limit"; they have a weekly one. Go has a monthly allowance.
###  Does GPT Pro have a 5-hour limit? 
No. As of OpenAI's 18 November update, all three Pro tiers have only a weekly Work-and-Codex allowance, and a full reset on Pro restores "the weekly allowance" only. OpenAI says "currently", so check Settings → Usage if that changes.
###  How do I see my Codex usage limits? 
Open Settings → Usage in ChatGPT (web) or Settings → Usage & billing in the desktop app. In the Codex CLI, type `/status` for percent left and reset time on each window, or `/usage` for daily, weekly and cumulative token history and any banked reset.
###  When does the Codex usage limit reset? 
The five-hour window resets about five hours after your first message in it; the weekly window resets on its own seven-day cycle, and the two can end at different times. The exact times are in Settings → Usage and in `/status`. A purchased or banked reset refreshes the windows early and moves your weekly reset to seven days after your next request.
###  Does ChatGPT Go include Codex? 
Yes, for local use. Go ($8/month) includes Codex with GPT-6 Luna in the desktop app, on a monthly allowance rather than five-hour and weekly windows. OpenAI lists only the desktop app for Go (Codex on the web, in the CLI and in the IDE start at Plus), and OpenAI publishes no message numbers for Go. When the limit hits, the CLI says "Upgrade to Plus to continue using Codex".
###  Is there a Codex unlimited plan? 
No. Every plan meters Work and Codex: Plus and Business Standard by five-hour and weekly windows, Pro and Business Premium weekly, Go monthly. Pro's "unlimited" refers to GPT-5.6 in Chat. Enterprise flexible pricing removes fixed limits by billing every token in credits.
###  What does `subscription_sharing_usage_limit_exceeded` mean? 
A third-party app using your ChatGPT plan through Sign in with ChatGPT has hit either your plan limit or the weekly cap you set for that app in Settings → Usage → App limits. Codex CLI may still work on the same account. Raise the app's limit or wait for the reset; re-signing in does not help.
###  Can I buy more Codex usage? 
Yes, on Plus and Pro (and some Free/Go accounts): credits from Settings → Usage or Usage & Billing in the Codex app, used after included usage runs out, expiring 12 months after purchase. Plus and Pro can also buy an instant reset. Business workspaces use workspace credits set by an admin.
###  Will hitting the limit break a Codex task halfway through? 
No. OpenAI says the agent "will be able to continue working on that turn, subject to fair use limits". The next turn waits for the reset, a credit top-up, a reset, or an API key.
###  Do cloud tasks count the same as local messages? 
No. "Cloud tasks may use more of your allowance than local messages", and both draw from the same pool. There is no separate charge for the cloud VM itself.
###  Is an API key cheaper than a ChatGPT plan for Codex? 
For steady automation on a small model, usually; for interactive work on Astra-class models, usually not. OpenAI says API prices "don't estimate included tasks", so test your real workload on a key for a week. The API credits Pro and Business subscribers can claim do not cover Codex on a key.
###  When does the shared ChatGPT and Codex limit start? 
OpenAI says "starting in December" and has not given a date or new allowance sizes as of 19 November 2026. It applies to Plus, Pro and Business; Instant chat is excluded.
###  Is Claude Code a good alternative to Codex for limits? 
As a second allowance, yes. As an escape from limits, no: Claude Pro and Max also have a five-hour and a weekly limit shared between Claude and Claude Code. See [Codex vs Claude Code](https://www.betterclaw.io/blog/codex-vs-claude-code) for the numbers, and our [Claude rate limit reached](https://www.betterclaw.io/blog/claude-rate-limit-reached) guide if you're already stuck.
_Changelog — 19 Nov 2026: re-angled to limits by plan; added GPT-6.2 Astra/Sol ranges and multipliers, the plan-by-window table,`/usage` , banked and purchased resets, Luna Reserve, Go's monthly allowance, Business Premium, the exact CLI limit messages and `subscription_sharing_usage_limit_exceeded`; corrected auto-review (free) and API-credits (not for Codex keys). Facts re-checked against OpenAI's pricing page, help centre and Codex CLI 0.170.0._
### Want to skip the setup?
BetterClaw does this in 60 seconds. No Docker, no config files.
[Start free ](https://app.betterclaw.io/sign-in)
Tags:codex usage limits by plancodex usage limitcodex 5 hour limitcodex weekly limitcodex rate limit resetchatgpt codex shared usage limitchatgpt plus codex limitcodex pro limitssubscription_sharing_usage_limit_exceeded
Written by
[Shabnam Katoch](https://www.betterclaw.io/author/shabnam-katoch)
Growth Head
Shabnam leads growth at BetterClaw and has spent the past three years building organic distribution for AI-native products. She writes about no-code agent builders, content strategy, and what it actually takes to grow without an ads budget.
Share this article
Was this helpful?
Yes  No 
## Related Articles
[ Comparison November 6, 2026 GLM 5.3 vs MiMo v2.6 Pro: Which Model Should Run Your Agent? GLM 5.3 vs MiMo v2.6 Pro compared for AI agents: pricing, coding and tool-calling benchmarks, open weights and which model to pick for your workload. Shabnam Katoch 11 min read ](https://www.betterclaw.io/blog/glm-5-3-vs-mimo-v2-6-pro)[ Guides November 6, 2026 LFM3 on Ollama: Setup, Tool Calling and Agent Fixes Run LFM3 on Ollama from Liquid AI: which tag to pull, how much memory it needs, whether tool calling works, and the fix when tool calls come back as text. Shabnam Katoch 13 min read ](https://www.betterclaw.io/blog/lfm3-ollama-tool-calling-agent-setup)[ Guides November 5, 2026 DeepSeek V4.1 Flash 1017 for AI Agents: Price, Hardware and Local vs Ollama Cloud vs API DeepSeek V4.1 Flash 1017 costs $0.30/$1.20 per 1M tokens at peak, half off-peak. Local vs Ollama Cloud vs API, hardware needs and agent setup. Shabnam Katoch 13 min read ](https://www.betterclaw.io/blog/deepseek-v4-1-flash-agents)
