---
title: 'Meta''s Muse Code for UK developers: cost, data, safe set-up'
id: metas-muse-code-for-uk-developers-cost-data-safe-set-up
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:15:50.658284Z'
updated: '2026-12-02T16:36:00.758414Z'
source: https://aiwiz.uk/blog/muse-code/
source_domain: aiwiz.uk
fetched_at: '2026-12-02T15:15:50.519624Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: Suggested by muse-ember-tested-haikus-price-a-third-of-the-cost-per-task
  — Muse Code guide linked from Ember test
---

*Suggested by [[muse-ember-tested-haikus-price-a-third-of-the-cost-per-task]] — Muse Code guide linked from Ember test*

We use analytics cookies (Google Analytics and Microsoft Clarity) only if you allow them. Accept them all, reject them all, or choose which ones you allow. Read our [cookie policy](https://aiwiz.uk/cookie-policy/).
Choose which cookies you allow
**Necessary** Required for the site to work, such as remembering this choice. Always active
**Analytics** Help us understand how visitors use the site, with audience measurement and visit statistics.
Accept all Reject all Customize Save my choices
Cookies
Skip links
  * [ Skip to primary navigation](https://aiwiz.uk/blog/muse-code/#primary-nav)


# Meta’s Muse Code for UK developers: cost, data and safe set-up
Author AIWIZ Digital
Published on: 4 October 2026
Updated 1 November 2026
Muse Code is Meta's coding agent for the terminal and CI, built for its Muse Spark models.
Muse Code is Meta’s answer to Claude Code and Codex: a coding agent that lives in your terminal, runs on Meta’s Muse Spark and Muse Wonder models and costs from $5 a month. The price is the headline. The setting that matters more is which model it starts on, because when we installed it the default was the tier Meta trains on.
## The answer in brief
  * **What it is:** a terminal and CI coding agent from Meta that plans, edits and runs commands, with approvals and an operating-system sandbox on by default.
  * **Status:** out of beta since 31 August 2026, on macOS, Linux and Windows.
  * **Cost:** plans at $5, $15, $50 and $200 a month, or pay-as-you-go through the Meta Model API (checked 24 October 2026). The $50 and $200 plans include Muse Wonder Full.
  * **UK access:** yes. The UK is not a restricted territory, and we ran it from the UK on 27 September and 4 October 2026.
  * **Watch out for:** with no model saved, versions 1.4.0 and 1.4.2 both started on `muse-spark-1.3-contributor`, the model Meta can train on, and 1.4.2 started at `max` reasoning effort. Meta’s own API terms forbid sending it confidential code or personal data, so switch to `muse-spark-1.3` first and, on a subscription, turn Contributor mode off in `/settings` on each computer you use, and with `--contributor-mode off` in scripts and CI: since version 1.4.6 it is on by default and overrides the model you pick.
  * **Our view:** worth a trial on personal projects. Don’t use it on client repositories until you have fixed the model, the permission profile and the data question.


## What is Muse Code?
Meta describes [Muse Code](https://dev.meta.ai/docs/muse-code) as its “coding agent for the terminal and CI, built for Muse Spark”. You run `muse` in a project folder and give it a task. It plans the work, edits files and runs commands, stopping for your approval on anything risky.
It runs two ways from the same binary. `muse` opens an interactive terminal session with slash commands. `muse exec "<prompt>"` runs one task to completion for scripts and CI pipelines. There is also a TypeScript SDK, in developer preview, for driving sessions from your own program.
Meta’s pitch rests on three things:
  * **Many agents at once.** A lead agent can hand bounded tasks to subagents. They share your checkout unless the lead asks for an isolated Git worktree for a child, which Meta recommends whenever parallel children write files. By default one agent tree runs eight agents at a time, including the lead; you can set 1 to 64, and an unconfigured session at the `ultra` effort level uses 64.
  * **An audit trail.** Every session is an append-only event log, so you can see which agent did what, and resume or replay a run.
  * **A model trained with the tool.** Meta says Muse Spark was “co-trained” with Muse Code, so tool calls succeed more often than in a generic wrapper. That is Meta’s claim; we have not benchmarked it.


## When did Meta release Muse Code?
  * **5 August 2026:** Meta released Muse Spark 1.2 and “an early beta of Muse Code” in its [launch post](https://dev.meta.ai/resources/blog/build-with-muse-code).
  * **31 August 2026:** Muse Code [came out of beta](https://dev.meta.ai/resources/blog/muse-code-new-plans-and-features), adding messages between sessions, multi-agent workflows, rewind, the SDK preview and subscription plans.
  * **2 September 2026:** Meta released [Muse Spark 1.3](https://aiwiz.uk/blog/muse-spark-1-3/), which Muse Code can use.


The installer gave us version 1.4.0 on Windows on 27 September 2026 and version 1.4.2 on Ubuntu under WSL on 4 October 2026. Meta’s public [changelog](https://dev.meta.ai/docs/muse-code/changelog) lists 1.4.0, 1.4.1 and 1.4.2 as of 4 October 2026, but gives no release dates; by 1 November 2026 it had reached 1.4.13. Check the version you actually have with `muse --version`.
## How much does Muse Code cost?
You can pay a flat monthly fee or pay per token. Meta’s public prices are in US dollars, the changelog says `/usage` and `/models` label costs as USD, and dollars were all the dashboard showed us when signed in from the UK on 4 October 2026. The plan prices below were checked on 4 October 2026.
Muse Code subscription plans, US list prices
If the table extends beyond the screen, scroll sideways to view all columns.  
| Plan  | Price  | Usage  |  
| --- | --- | --- |  
| Everyday Usage  |  Price$5 a month  |  Usage10 to 50 prompts every 5 hours  |  
| High Usage  |  Price$15 a month  |  Usage5 times Everyday Usage  |  
| Power Usage  |  Price$50 a month  |  Usage20 times Everyday Usage, plus early access to features and Muse Wonder Full  |  
| Maximum Usage  |  Price$200 a month  |  Usage80 times Everyday Usage  |  
Source: [Muse Code product page](https://dev.meta.ai/products/muse-code) and [subscription docs](https://dev.meta.ai/docs/muse-code/subscriptions), checked 4 October 2026.
Five details from the [subscription docs](https://dev.meta.ai/docs/muse-code/subscriptions) are worth knowing before you sign up:
  * **Region.** “Subscription benefits and availability may vary by region.” Meta shows what is available during onboarding. Signed in from the UK on 4 October 2026, we saw prices in US dollars only, so the cost in pounds moves with the exchange rate.
  * **One key only.** A plan covers the Muse Code API key created during sign-up. Any other key on the same Meta Model API account is billed pay-as-you-go.
  * **Limits.** If you hit your limit you can upgrade or wait; on Maximum Usage, the top plan, you can only wait. Since version 1.4.13, `muse usage` shows your allowance. Besides the 5-hour window, the 1.4.0 changelog mentions a weekly usage window; Meta does not publish its size.
  * **Refunds.** There are “no refunds for canceled subscriptions” unless the law requires one.
  * **Data.** Since version 1.4.6, Meta’s help page says “Muse Code subscriptions default to Contributor mode”, which lets Meta train on your prompts, code, files and the responses you get back. You can turn it off in `/settings`, on each computer you use.


Pay-as-you-go runs through the Meta Model API with no subscription. Meta’s [pricing page](https://dev.meta.ai/docs/pricing-rate-limits) lists two tiers:
Meta Model API pay-as-you-go prices per million tokens (USD), checked 4 October 2026
If the table extends beyond the screen, scroll sideways to view all columns.  
| Model  | Input  | Cached input  | Output  | Meta may train on it?  |  
| --- | --- | --- | --- | --- |  
|  `muse-spark-1.3` (Standard)  |  Input$1.25  |  Cached input$0.15  |  Output$4.25  |  Meta may train on it?No  |  
| `muse-spark-1.3-contributor`  |  Input$0.10  |  Cached input$0.002  |  Output$0.20  |  Meta may train on it?Yes  |  
Prices per million tokens. Source: [Meta Model API pricing](https://dev.meta.ai/docs/pricing-rate-limits), checked 4 October 2026. The 1.2 models are priced the same.
Two things push a pay-as-you-go bill up. Muse Spark’s reasoning tokens are billed as output, and Muse Code may start at the most expensive setting. Meta’s configuration docs give `high` as the default reasoning effort, but with nothing saved in its settings, our 1.4.2 install started at `max`, the deepest level, shown in gold on the status line. A 1.4.0 changelog entry points the same way: first-login sessions on 1.3 models “now show max reasoning effort”. Muse Code also runs four background “observer” agents by default (memory recall, skill recall, goal tracking and verification), and Meta’s [docs](https://dev.meta.ai/docs/muse-code/extending) say each one “makes its own model calls”. Use `/effort` to set a lower level; Muse Code saves it for later sessions.
## Which model does Muse Code start on?
Not the one the docs say. Meta’s [configuration docs](https://dev.meta.ai/docs/muse-code/configuration) say “The default model is muse-spark-1.2”. In our tests, Muse Code starts on `muse-spark-1.3-contributor` whenever no model is saved, and says so on screen.
  * **Windows, version 1.4.0, 27 September 2026:** it started on Contributor, including after we removed the model setting from its settings file.
  * **Ubuntu under WSL, version 1.4.2, 4 October 2026:** on first sign-in it reported “Model set to muse-spark-1.3-contributor” and wrote that model into a new settings file. With the settings cleared again, it started on Contributor at `max` reasoning effort and saved neither choice.

Figure 1. With nothing saved, Muse Code starts on the Contributor model at max reasoning effort and warns that your content may be used for product improvement.
That fits what Meta said at launch: “Muse Code starts on a contributor tier”. The Contributor model is cheap because you let Meta train on your prompts and completions. The on-screen notice is broader than you might expect: “Your content, including inter-session messages, may be used for product improvement.”
The good news is that the fix sticks. Switch before you open anything you would not publish (on a subscription, since version 1.4.6, also turn Contributor mode off in `/settings` on each computer, or requests still go to the Contributor model):
  1. Type `/models` in a session and pick `muse-spark-1.3`, or start with `muse --model muse-spark-1.3`. In version 1.4.2 the picker showed the training notice beside each Contributor model.
  2. Muse Code saves the choice to `~/.config/muse/settings.json`. When we signed out and back in on 4 October 2026, it kept `muse-spark-1.3`. If you edit the file by hand, keep `"schema_version": 1` in it or every command fails at startup.
  3. Check the status line at the start of each session, and again after an update.

Figure 2. The status line is the check: muse-spark-1.3 means the Standard model unless Contributor mode is on (version 1.4.6 and later), and Ask me means a person approves each action.
## Can UK developers use Muse Code?
Yes. Meta’s [Geographic Use Policy](https://dev.meta.ai/legal/geographic-use-policy) (last updated 12 October 2026) lists the Restricted Territories where the Meta Model API is unavailable. Neither the UK nor any EU country is on it, and the only model-specific restriction it lists is Muse Image in India. Meta’s [models page](https://dev.meta.ai/docs/models) adds that Muse Wonder and Muse Wonder Full are not currently available in South Korea. We installed and ran Muse Code from the UK on 27 September 2026 (Windows) and 4 October 2026 (Ubuntu under WSL).
Meta’s policy also says it “may enable or restrict access in any jurisdiction at any time”, so treat this as a snapshot. Our [Muse Spark 1.3 guide](https://aiwiz.uk/blog/muse-spark-1-3/) covers UK access for the model in more detail.
## What does Meta do with your code?
On a subscription it depends first on Contributor mode, which is on by default since version 1.4.6; with it off, or on pay-as-you-go, it depends on the model. Meta’s [Data Commitments](https://dev.meta.ai/legal/commitments) say:
  * **Standard models** (`muse-spark-1.3`, `muse-spark-1.2`): Meta “does not use your Content from Standard Services to train Meta Models”. It can still process content to detect abuse and protect safety.
  * **Contributor models** (`muse-spark-1.3-contributor`, `muse-spark-1.2-contributor`): Meta may use your inputs and outputs to “train, develop, evaluate, and improve” its models, products and services.


Turning Contributor mode off needs more care than the setting suggests. Muse Code saves it on the computer you are using, so change it in `/settings` on each computer, and check it again on a new one, where the first interactive session turns it back on. In scripts and CI, set it on every run with `--contributor-mode off` or `MUSE_CONTRIBUTOR_MODE=0`, because a headless run can start with it on. Use version 1.4.8 or later: Meta’s [changelog](https://dev.meta.ai/docs/muse-code/changelog) says that release made turning it off fully opt out, “including background requests”. The setting applies to subscriptions only, as Meta’s [subscription docs](https://dev.meta.ai/docs/muse-code/subscriptions) explain; with a pay-as-you-go key, the model you pick decides.
The [Meta Model API terms](https://dev.meta.ai/legal/terms-of-service) (last updated 9 October 2026), which also cover Meta’s “coding harness”, turn that into rules:
  * **Contributor is off-limits for confidential work.** Section 6.2 says you “must not submit sensitive, confidential, or personal information” to the discounted services, and that code you are required by contract to keep confidential must not go there either. For agencies and freelancers, that rules out client repositories on Contributor.
  * **Standard comes with processor terms.** Under section 5.1, Meta processes Standard content as your processor under its [Global Processor Terms](https://www.facebook.com/legal/terms/Meta-Global-Processor-Terms) and authorises the subprocessors on a published list. Customers in the European Region contract with Meta Platforms Ireland.


Standard is the necessary choice for client work, not the whole answer. The terms we read do not say which country processes a given Muse Code request, so check the processor terms and subprocessor list against your own UK GDPR obligations before you send personal data through the agent. Meta also offers [Zero Data Retention](https://dev.meta.ai/help/policies-and-privacy/zero-data-retention) to qualifying accounts through its sales team.
## How safe is Muse Code on your machine?
The defaults are careful, with a few settings to tighten. Meta’s [permissions docs](https://dev.meta.ai/docs/muse-code/permissions) describe two independent layers:
  * **Approval.** Before a tool call with side effects, Muse Code checks it against a policy. It splits compound shell commands into stages and holds the first risky one: in `wc -l report.log && echo cleaning && rm -rf report.log`, only the `rm -rf` stops for review. If you reject it, nothing runs, not even the safe stages before it.
  * **Sandbox.** Shell commands run inside an operating-system sandbox (Seatbelt on macOS, bubblewrap on Linux, a Windows sandbox on Windows). The agent can write to the workspace and a temp folder only, and its own `.git`, `.muse` and `.agents` folders stay read-only. Network access is approved per destination by default.


We tested this on 4 October 2026 with the same pattern in a throwaway project. Muse Code held the command at “Stage 3/3” on `rm -rf build`, showed the exact arguments, and offered to allow it once, allow `rm` in this workspace, or abort. We aborted, and it reported “no changes made”.
Figure 3. Muse Code holds a compound command at its risky stage and shows the exact arguments before anything runs.
Four defaults deserve a second look:
  * **Auto-review is the starting profile.** An automated reviewer, not you, decides eligible approval requests. Choose “Ask me” with `/permissions` to decide every eligible request yourself (routine safe actions still pass without a prompt). Muse Code saves the choice as the default for new sessions and `muse exec` runs, but a headless run has no one to answer a prompt, so a held action there stays unresolved.
  * **Hooks and MCP servers sit outside the sandbox.** Hook commands run “directly through your shell”, and MCP tools “are not sandboxed”. Only add ones whose code you have read.
  * **Committed memory loads even in untrusted folders.** Meta tells you to treat a repo’s `MEMORY.md` as “a prompt-injection surface”.
  * **`--yolo`removes both layers** and trusts the workspace. Meta says to use it only in a disposable, isolated environment, “never” on a workstation with real credentials.


Muse Code is also conservative with your repository. The docs say it won’t commit, amend or push unless you ask in the session.
## Will Muse Code pick up your Claude Code set-up?
Yes, and that is worth knowing before you run it in a project you already use with Claude Code. Muse Code reads `CLAUDE.md` as project instructions: at each folder level it uses the first of `AGENTS.md`, `CLAUDE.md`, `.agents/AGENTS.md` and `.claude/CLAUDE.md` that exists. It also discovers personal skills in `~/.claude/skills` and Codex skills by default, and it scans a repository’s `.claude/skills` folder. When we started it on Windows on 5 October 2026, it also announced it was “Including your Codex personal rules” from our existing Codex set-up, with `/settings` to manage them.
For switchers there is a built-in `/migrate` skill that imports Claude Code or Codex memory notes and MCP servers, and `muse skills import --from claude` brings in skills. Project instructions, skills and hooks load only after you trust the workspace.
## Does Muse Code work on Windows?
Yes, with gaps. Meta’s [overview](https://dev.meta.ai/docs/muse-code) lists four differences on Windows:
  * the agent runs commands through PowerShell rather than Bash;
  * the sandbox may show a User Account Control prompt the first time it starts;
  * voice input is unavailable, although the 1.4.0 [changelog](https://dev.meta.ai/docs/muse-code/changelog) says it is now on by default on Windows x64 and ARM64, and it worked in our test (see below);
  * session messaging is unavailable.


We tested voice input on Windows 11 on 5 October 2026 with version 1.4.2 in PowerShell. It needed no set-up: Alt+V started recording from the microphone, a level meter appeared in the status line, and Muse Code typed what we said into the prompt without sending it. Its `/voice status` check reads “audio is sent to internal ASR; mic opens only while recording”, so your speech leaves the machine whichever model you use, and once you send it, the text is treated like any other prompt on the tier you chose. We checked: `/voice status` reports the same internal ASR route on both `muse-spark-1.3` and the Contributor model. Meta’s docs do not say how the audio itself is handled.
Running Muse Code in Ubuntu under WSL gets you the Linux build instead, with Bash and the bubblewrap sandbox. We installed version 1.4.2 that way on 4 October 2026 and tested sign-in, model selection and approvals; we did not test voice input or session messaging there. One difference to expect: in our test, “Log in with browser” reported “Couldn’t open a browser” and fell back to a device code. You open the auth.meta.com link it prints, check the code matches and approve.
Mac users should note that the current Apple silicon package does not include the workflow engine, so multi-agent workflows are unavailable there. Meta’s product page says “Available for MacOS and Windows”, while its docs also cover Linux.
## How do you install and remove Muse Code?
Install with Meta’s one-line installer:
  * **macOS and Linux:** `curl -fsSL https://dev.meta.ai/install.sh | bash`
  * **Windows (PowerShell):** `irm https://dev.meta.ai/install.ps1 | iex`


Meta’s overview pipes the script to `sh`, but it is a Bash script, and Meta’s own blog and product page pipe it to `bash`, so use `bash`. Then run `muse` in a project folder. On first run it asks whether to trust the workspace and how to sign in: in the browser or with an API key. For CI, set `META_API_KEY`. Meta Managed Account users must use an API key.
On Linux and WSL, the installer puts a small `muse` launcher and the program (about 330 MB for version 1.4.2) in `~/.local/bin`, and adds that folder to your PATH in `.bashrc` if it is missing. Read the script first if you prefer: it is plain Bash and checks the launcher’s SHA-256 when Meta’s server sends one.
We found no uninstall command in Meta’s docs, changelog or installer scripts. `muse logout` removes the stored sign-in, but not a `META_API_KEY` you exported yourself. On Windows, the installer we ran on 27 September 2026 put a 424 MB program in `%LOCALAPPDATA%\Programs\muse` and added it to your user PATH. Settings and sign-in went to `~\.config\muse`, and sessions, skills and plugins to `~\.local\share\muse`. It also left sandbox folders under `AppData\LocalLow` and `muse-workspace-probe` folders under `%TEMP%`. Removing those folders and the PATH entry, which is what we did, also deletes your local sessions. Revoking the API key on the Meta Model API dashboard and cancelling any subscription are separate steps.
## AIWIZ verdict
Muse Code is a serious tool, not a demo. The sandbox, staged approvals and event log are thoughtful, and a $5 plan makes it cheap to try.
It is not ready to point at client work out of the box. In two installs a week apart, it started on the Contributor model, which Meta’s own terms say must not receive confidential code. Its configuration docs still name a different default, and Meta does not say which country processes a given request. Try it on your own projects on the Everyday plan or Standard pay-as-you-go. Before any client repository, switch to `muse-spark-1.3`, turn Contributor mode off in `/settings` on every computer if you subscribe (with `--contributor-mode off` in scripts and CI, on version 1.4.8 or later), choose “Ask me” if you want to decide approvals yourself, and check Meta’s processor terms against your own data obligations.
For the model underneath, read our [Muse Spark 1.3 guide](https://aiwiz.uk/blog/muse-spark-1-3/). For the rest of Meta’s Muse family, see [What is Meta Muse?](https://aiwiz.uk/blog/meta-muse/).
## Frequently asked questions
What is Muse Code?
Muse Code is Meta's coding agent for the terminal and CI. It plans, edits files and runs commands in your project, with approvals and an operating-system sandbox switched on by default. It runs Meta's Muse Spark models through the Meta Model API. Meta released it in beta on 5 August 2026 and took it out of beta on 31 August 2026.
How much does Muse Code cost?
There are two ways to pay. Meta lists four monthly plans at $5, $15, $50 and $200 in US dollars, and the docs say availability and benefits vary by region. Alternatively you pay per token with a Meta Model API key: $1.25 per million input tokens and $4.25 per million output on the Standard muse-spark-1.3 model, or $0.10 and $0.20 on the Contributor model, which Meta can train on (checked 28 September 2026).
Can I use Muse Code in the UK?
Yes. Meta's Geographic Use Policy (last updated 12 October 2026) does not list the UK as a Restricted Territory, and we installed and ran Muse Code from the UK on 27 September 2026. Signed in from the UK on 4 October 2026, the Meta Model API dashboard showed prices in US dollars only. Meta says plan availability varies by region.
Does Meta train on code I send through Muse Code?
On a subscription, Contributor mode is on by default since version 1.4.6, and Meta may train on that content until you turn it off in /settings. The setting is saved per computer, so change it on each one, pass --contributor-mode off on every run in scripts and CI, and use version 1.4.8 or later, the first that fully opts out of background requests. Otherwise it depends on the model. Meta's Data Commitments say it does not use content from Standard models such as muse-spark-1.3 to train its models, but it may use content from Contributor models such as muse-spark-1.3-contributor. Meta's API terms go further: you must not send Contributor models sensitive, confidential or personal information, or code you are required to keep confidential. In our tests of versions 1.4.0 (Windows, 27 September 2026) and 1.4.2 (Ubuntu under WSL, 4 October 2026), it started on the Contributor model, so check the status line and switch before you open client code.
Which model does Muse Code use by default?
Meta's docs say muse-spark-1.2, but in our tests Muse Code starts on muse-spark-1.3-contributor whenever no model is saved: version 1.4.0 on Windows on 27 September 2026 and version 1.4.2 on Ubuntu under WSL on 4 October 2026. Pick muse-spark-1.3 with the /models command or muse --model muse-spark-1.3. Muse Code saves the choice in ~/.config/muse/settings.json, and it survived signing out and back in. Since version 1.4.6, subscribers also need to turn Contributor mode off in /settings on each computer they use, and with --contributor-mode off in scripts and CI, because it is on by default and routes requests to the Contributor model.
Does Muse Code work on Windows?
Yes, with gaps. Meta supports macOS, Linux and Windows. On Windows the agent runs commands through PowerShell, the sandbox may ask for administrator approval the first time, and session messaging is not available. Meta's overview also says voice input is unavailable, but voice dictation worked when we tested version 1.4.2 on Windows 11 on 5 October 2026, as its 1.4.0 changelog says it should. Workflows are missing from the current Apple silicon macOS build. Running it in Ubuntu under WSL gives you the Linux build instead. In our test, it could not open a browser from WSL and signed in with a device code.
Will Muse Code read my Claude Code files?
It can. Muse Code reads a CLAUDE.md file as project instructions where there is no AGENTS.md at the same level, discovers skills in ~/.claude/skills by default, and ships a /migrate skill that imports Claude Code or Codex memory notes and MCP servers. Project instructions and skills load only after you trust the workspace.
Explore
