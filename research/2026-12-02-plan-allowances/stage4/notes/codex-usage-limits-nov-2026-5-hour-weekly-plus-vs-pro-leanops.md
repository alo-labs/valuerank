---
title: 'Codex Usage Limits (Nov 2026): 5-Hour, Weekly, Plus vs Pro | LeanOps'
id: codex-usage-limits-nov-2026-5-hour-weekly-plus-vs-pro-leanops
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:01.010442Z'
updated: '2026-12-02T16:36:00.448053Z'
source: https://leanopstech.com/blog/codex-usage-limits/
source_domain: leanopstech.com
fetched_at: '2026-12-02T15:11:00.662150Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'LeanOps (as of 2026-11-18): restates OpenAI pricing page; 6.2 Sol 17-180,
  Astra 6-50 per 5h on Plus; Fast 2x, Ultrafast 6x; Pro no 5h limit; changelog dates.
  Secondary; no measurements.'
utility_score: 8.0
---

## Key takeaway
As of November 18, 2026, Plus and Standard Business get an estimated 17 to 180 local messages per 5 hours on GPT-6.2 Sol and 6 to 50 on GPT-6.2 Astra, and a weekly limit may apply too. Pro ($100, $200 or $500 a month) currently has no 5-hour limit, only a weekly one. Fast mode doubles what each message uses on GPT-6.2, and Ultrafast uses 6 times as much. Run /status in the Codex CLI to see how much of each limit is left and when it refills.
**Practice this** Get more from Codex before you hit your limits. Free, hands-on, in your own project. [Start the OpenAI Codex training](https://leanopstech.com/codex/)
## Codex usage limits in November 2026: the short answer
On a ChatGPT plan, Codex gives you an allowance that refills every 5 hours, and a weekly limit may also apply. Plus users get an estimated 17 to 180 messages per 5 hours on GPT-6.2 Sol, and Pro currently has no 5-hour limit at all.
That is the headline. The details changed this week, because GPT-6.2 Astra and GPT-6.2 Sol launched on November 17, 2026. Most pages you'll find still show the GPT-6 or GPT-5.6 tables and the old Fast mode rates. This guide uses OpenAI's [Codex pricing page](https://learn.chatgpt.com/docs/pricing) as it reads on November 18, 2026.
Quick answer:
  * **Plus and Standard Business:** a 5-hour allowance, plus a weekly limit that may apply. GPT-6.2 Sol: 17 to 180 local messages per 5 hours. GPT-6.2 Astra: 6 to 50.
  * **Pro ($100, $200 or $500 a month):** no 5-hour limit right now. A weekly limit can still apply.
  * **One pool:** ChatGPT Work and Codex share the same usage, credits and limits. CLI, IDE, app and cloud tasks all draw from it.
  * **Speed costs extra:** on GPT-6.2, Fast uses 2 times the allowance per message and Ultrafast uses 6 times.
  * **Check yours:** type `/status` in the Codex CLI to see both limits and their reset times.


## How Codex counts usage (tokens, not messages)
A **token** is a small piece of text, often part of a word. Codex measures your allowance in tokens, not in messages. The message counts in the table below are estimates that translate tokens into something easier to picture.
Every message sends the whole chat to the model again: your instructions, your `AGENTS.md` file, earlier messages and tool output. So the tenth message in a long chat costs much more than the first. A quick fix for a typo in the docs is cheap. Tracing a login bug across three services in a chat that already holds a morning of work is not.
OpenAI says it plainly: "Model choice, context, reasoning, tool use, retrieval, and caching all affect usage, so prompt length alone isn't a reliable estimate." **Context** here means everything the model reads with your message. **Reasoning** is how long the model thinks before it answers.
Once you reach your included limits, **credits** let you keep working. Credits are units you buy, spent per million tokens. The price of a credit depends on your plan, and the pricing page doesn't list it in dollars.
## Messages per 5 hours by model (Plus and Business)
As of November 18, 2026, the pricing page gives these estimates for local messages per 5 hours. The numbers are the same for Plus and Standard Business.  
| Model  | Plus  | Standard Business  |  
| --- | --- | --- |  
| GPT-6.2 Astra  | 6 to 50  | 6 to 50  |  
| GPT-6.2 Sol  | 17 to 180  | 17 to 180  |  
| GPT-6 Astra  | 5 to 45  | 5 to 45  |  
| GPT-6.1 Sol  | 15 to 160  | 15 to 160  |  
| GPT-6.1 Terra  | 35 to 285  | 35 to 285  |  
| GPT-6 Sol  | 15 to 150  | 15 to 150  |  
| GPT-6 Luna  | 350 to 3,000  | 350 to 3,000  |  
How to read it:
  * **The range is wide on purpose.** A small script lands near the top. A large refactor with lots of context lands near the bottom.
  * **GPT-6.2 Sol is the everyday pick.** OpenAI's [models page](https://learn.chatgpt.com/docs/models) recommends Sol for everyday work and Astra for demanding work. Sol also gives more messages than GPT-6.1 Sol did.
  * **Astra costs more per token.** On credits, GPT-6.2 Astra charges 200 credits per million input tokens against 50 for Sol, four times as much. That is why its range is lower.
  * **Luna is for simple, clear jobs.** Renames, formatting and test data fit it well.
  * **Cloud tasks may use more.** The page notes that cloud tasks can use more of your allowance than the same work run locally.


Enterprise and Edu workspaces without flexible pricing get the same per-seat limits as Plus for most features. Workspaces with flexible pricing have no fixed rate limits, and usage scales with credits.
Choosing between Sol and Astra, and how much reasoning to ask for, decides more of your allowance than anything else. The [Codex reasoning effort guide](https://leanopstech.com/blog/codex-reasoning-effort-models/) covers that choice in detail.
## Pro $100, $200 and $500: no 5-hour limit
Pro comes in three prices: $100, $200 or $500 a month. The pricing page says: "Pro plans currently have no five-hour limit." You can work in long bursts without waiting for a 5-hour window to refill.
A weekly limit can still stop you. On Pro, the weekly limit is the one to watch.
How much more each Pro tier gives than Plus isn't on the Codex pricing page. OpenAI keeps that comparison in a Help Center article, so check it there before you upgrade.
What does differ by tier, as of the GPT-6.2 launch:
  * **Pro $200** can use Ultrafast with GPT-6.2 Sol.
  * **Pro $500** can use Ultrafast with both GPT-6.2 Sol and GPT-6.2 Astra.


That comes from the [GPT-6.2 launch notes](https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol). Some pages still say Ultrafast is Pro $500 only. That was true for GPT-6.1 Sol, not for GPT-6.2.
## The weekly limit
The weekly limit sits on top of the 5-hour one. Usage counts against both at once. You can have plenty left in your 5-hour window and still be stopped by the weekly limit late in the week.
Codex shows the reset time for your account. You don't have to work it out:
  * In the CLI, `/status` shows a `Weekly limit` row with a bar, the percentage left and the reset time.
  * The [usage dashboard](https://chatgpt.com/codex/settings/usage) shows your current limits and reset times on the web.


When a limit runs low, the CLI warns you. It shows a line such as `⚠ weekly limit: only 2% left · resets at 12:00 PM on 21 Sep · /status`. Since CLI 0.153.0 (September 2026), Plus and Team users also get an earlier warning when less than half of a 5-hour allowance is left.
To read every line of `/status` and set up the footer, see [how to check your Codex usage](https://leanopstech.com/blog/check-codex-usage/).
## What drains Codex usage faster
These come straight from OpenAI's pricing and speed pages. Each one multiplies what a message uses.  
| What you do  | Effect on your allowance (as of November 2026)  |  
| --- | --- |  
| Fast mode on GPT-6.2  | 2 times Standard  |  
| Fast mode on GPT-6.1 and GPT-6  | 2.5 times Standard  |  
| Ultrafast on GPT-6.2  | 6 times Standard  |  
| Ultrafast on GPT-6 Astra and GPT-6.1 Sol  | 8 times Standard  |  
| Image generation  | Uses limits 3 to 5 times faster on average  |  
| Cloud tasks  | May use more than the same work run locally  |  
| Each MCP server  | Adds more context to every message  |  
| A large `AGENTS.md`  | Sent with every message  |  
A few notes on the table:
  * **Fast mode is the one people forget.** The [speed multipliers](https://learn.chatgpt.com/docs/pricing#speed-multipliers) apply to every message while it's on. Fast is about 1.5 times faster on GPT-6.2 Astra, so you pay 2 times the usage for that speed. The [Codex Fast mode post](https://leanopstech.com/blog/codex-fast-mode-cost/) shows how to check it and when it's worth it.
  * **MCP servers** are add-ons that give Codex extra tools, such as a database or a browser. OpenAI's advice: "Disable MCP servers when you don't need them."
  * **`AGENTS.md`**is the instructions file Codex reads at the start of every chat. The pricing FAQ tells you to reduce its size. The guide to[one AGENTS.md for every coding agent](https://leanopstech.com/blog/agents-md-every-coding-agent/) shows how to keep it short.
  * **Long chats** cost more per message, and one that runs too long hits the context window, a separate limit from your plan's. See [the Codex "ran out of room" fix](https://leanopstech.com/blog/codex-ran-out-of-room-context-window/).


Here is a worked example, using the docs' numbers and plain arithmetic. On Plus, GPT-6.2 Sol gives 17 to 180 messages per 5 hours at Standard. With Fast on, each message uses twice as much, so the same window holds roughly 8 to 90 messages. Turn Fast off for anything you aren't waiting on.
## What happens when you hit the limit
You don't lose the work in progress. The pricing FAQ says: "If you reach your usage limits during an active turn, the agent will be able to continue working on that turn, subject to fair use limits." A **turn** is one reply from Codex, with all the steps it takes to produce it.
After that, you have these options:
  * **Wait.** Both limits refill on their own. `/status` shows when.
  * **Continue with Luna Reserve.** Since CLI 0.154.0, on some plans, the Codex CLI moves you to GPT-6 Luna when you reach a limit. The notice reads "You're now using Luna, a faster model for simpler tasks," with options to add credits, upgrade, or continue with Luna Reserve. Codex switches you back when your usual usage returns, unless you picked another model yourself. This comes from the CLI's open-source code, not the prose docs, so treat it as subject to change.
  * **Redeem a reset.** Plus and Pro users can bank earned resets and use one with `/usage`. The [guide to Codex rate limit resets](https://leanopstech.com/blog/codex-rate-limit-resets/) explains when that is worth it.
  * **Buy credits.** Plus and Pro users can buy credits to keep working without upgrading. Business, Edu and Enterprise plans with flexible pricing can buy workspace credits.
  * **Use an API key.** Any user can run extra local chats with an API key, charged at standard API rates.


The free Codex course covers this decision in its lesson "When you reach a limit": when to wait, when to take Luna, and when a reset pays off. It's at [the free Codex course](https://leanopstech.com/codex/).
## What changed in 2026
Most competing pages describe Codex as it was a few months ago. These are the changes that matter for limits, from the [ChatGPT and Codex changelog](https://learn.chatgpt.com/docs/changelog) and the docs.
  * **June 11, 2026:** rate-limit reset banking for Plus and Pro, with one free reset at launch and referral invitations to earn more.
  * **September 3, 2026 (CLI 0.153.0):** Plus and Team users get an earlier warning when less than half of a 5-hour allowance is left.
  * **September 9, 2026 (CLI 0.154.0):** the Luna Reserve fallback arrives in the CLI.
  * **October 8, 2026:** Ultrafast for GPT-6.1 Sol, on Pro $500 and eligible Enterprise and Edu plans.
  * **October 14, 2026:** GPT-5.5 retires from Codex for users who sign in with ChatGPT.
  * **November 17, 2026:** GPT-6.2 Astra and GPT-6.2 Sol launch. Fast drops to 2 times on these models, Ultrafast is 6 times, and Pro $200 gets Ultrafast with Sol.


One more detail on Ultrafast credits. For GPT-6.2, overages paid with purchased credits cost 3 times the Standard rate through February 28, 2027, and 6 times from March 1, 2027. Included usage stays at 6 times throughout.
If you also use Claude Code, the limits work differently there. The [Claude Code vs Codex usage limits comparison](https://leanopstech.com/blog/claude-code-vs-codex-usage-limits/) puts the two side by side.
## Measure your own pace
The table gives ranges. Your own pace is what you can plan with. OpenAI suggests checking the dashboard "every week or two to understand your pace and remaining capacity." Here is a simple way to do it in the CLI:
  1. Start Codex in your project with `codex` and type `/status`. Write down the percentage left on the `5h limit` and `Weekly limit` rows, with the day and time.
  2. Do one real task in that chat, such as fixing a failing test.
  3. Type `/status` again. The difference is what that task cost.
  4. Quit with `/quit`. Codex prints a `Token usage:` line with the tokens for the chat that was open. Keep it with your notes.


Plain arithmetic turns that into a budget. If one task takes your 5-hour limit from 100% to 85% left, you have room for about five more like it in that window. Repeat the same kind of task next week, at a similar point in the week, and compare.
If the numbers jump, look at the drains above first. Check Fast mode, your model and effort, and how long the chat has run.
Practise this in your own project: [the free Codex course](https://leanopstech.com/codex/). Its first lessons have you take this baseline, set up a status line, and pick the right move when a limit runs out.
## Practice this
Get more from Codex before you hit your limits
A free interactive OpenAI Codex training, about 2 hours.
[Start the OpenAI Codex training](https://leanopstech.com/codex/)
## Frequently Asked Questions
### How many messages do I get on Codex Plus?
As of November 18, 2026, OpenAI estimates 17 to 180 local messages per 5 hours on GPT-6.2 Sol and 6 to 50 on GPT-6.2 Astra. GPT-6 Luna gets 350 to 3,000. These are ranges, not fixed counts: a long chat, a big task or Fast mode moves you toward the low end.
### Does Codex Pro have a 5-hour limit?
Not at the moment. OpenAI's pricing page says Pro plans currently have no five-hour limit. A weekly limit can still apply, and /status shows it.
### When does the Codex weekly limit reset?
Codex shows the exact time for your account. Run /status in the CLI and read the reset time on the Weekly limit row, or open the usage dashboard at chatgpt.com/codex/settings/usage. Both limits refill on their own at the time shown.
### Do ChatGPT and Codex share usage limits?
ChatGPT Work and Codex share one allowance, one set of credits and one set of limits. On Plus and Pro, ChatGPT for Excel draws from the same limits too. The pricing page doesn't list regular ChatGPT chat in that pool.
### Is it cheaper to use an API key with Codex?
It depends on how much you use. With an API key you pay API rates for every token, separate from your plan, and you lose cloud features such as GitHub code review. It suits automation in CI, or extra local chats after you reach your plan's limit.
## Go ad-free
Go ad-free on every page and every training for $29.99, once.
Includes every training we add later.
What you get
  * Your progress saved on every device, so you can stop and come back
  * No ads, and no lock when you block them
  * A personal savings report you can save as a PDF
  * A setup pack with every file from the lessons
  * Lifetime updates, with an email when something changes
  * A reminder a week later to measure again
  * A verifiable certificate when you pass the final check


Go ad-freeNot now
Have a code?
Code
[14-day money-back promise: email us and we refund you.](https://leanopstech.com/terms/#refunds)
## Related posts
  * ### [Codex Pricing: Every Plan, Credit Rate and API Key Cost](https://leanopstech.com/blog/codex-pricing/)
Dec 1, 2026
Every way to pay for OpenAI Codex, from the free plan to Pro $500, Business seats and an API key, in one table. Then the credit rate card, the API prices, and three monthly profiles you can rerun with your own token counts.
  * ### [Codex config.toml Example: A Lean Setup, Line by Line](https://leanopstech.com/blog/codex-config-toml-example/)
Nov 23, 2026
A short, copy-paste Codex config.toml for GPT-6.2 Sol, with every line explained in plain words and tied to what it does to your usage. Plus where the file lives, profile files for cheap and deep work, and MCP settings that keep tools from filling your context.
  * ### [Codex Fast Mode and Ultrafast: What They Cost on GPT-6.2](https://leanopstech.com/blog/codex-fast-mode-cost/)
Nov 16, 2026
The current cost of Codex Fast and Ultrafast modes on every model, checked against OpenAI's pricing page the day after GPT-6.2 launched. It shows who can use Ultrafast, how to switch speeds in the CLI, and a short test to see if speed is worth it for you.


