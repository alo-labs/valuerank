# Plans and AI credits

Google Antigravity offers personal Google Account plans with rate limits and model availability determined by your [Google AI](https://one.google.com/about/google-ai-plans/) subscription. View local pricing on **[Plans and pricing](/pricing)** and compare per-tier models on **[Choose a model](/docs/models)**.

Using a work, team, or organization account?

The plans on this page apply to personal Google Accounts only—standard Google Workspace subscriptions don’t include Antigravity usage or higher individual rate limits. For company accounts, compare **[Business overview](/docs/business)**, **[Gemini Team plans](/docs/teams)** (Team Standard or Team Premium, up to 200 seats), **[Google Workspace accounts](/docs/workspace)** (pay-as-you-go with prepaid credits), and **[Gemini Enterprise plans](/docs/enterprise)**.

## Personal plans and baseline quota

| Plan | Quota refresh | Included models | AI credit overages |
| --- | --- | --- | --- |
| **Free and Google AI Plus** | Weekly rate limit | Gemini Helium and Gemini Hydrogen | Not available |
| **Google AI Pro trial** _(standard free and promotional trials)_ | Lower trial entitlement _(subject to available capacity)_ | Subset of Gemini models _(including Gemini Helium and Gemini Hydrogen)_; trials bundled with eligible premium devices receive paid Pro entitlements | Paid plans only |
| **Paid Google AI Pro** _(and eligible premium-device trials)_ | Every 5 hours _(up to a higher weekly limit)_ | Frontier Gemini models—Gemini Neon, Gemini Carbon, Gemini Helium, and Gemini Hydrogen (including [Orchestrator](/docs/models#orchestrator))—within your shared Gemini quota, plus paid-tier third-party models ([Models](/docs/models)) | Supported |
| **Google AI Ultra** | Every 5 hours _(highest 5-hour and weekly limits)_ | Full access to frontier Gemini models (including [Orchestrator](/docs/models#orchestrator)) and third-party partner models | Supported |

All personal plans include these baseline capabilities:

*   **Core agent models**: Gemini Helium and Gemini Hydrogen as the core agent models
*   **All personal surfaces**: Desktop **Antigravity App**, **Antigravity CLI (`agy`)**, **[IDE extensions](/docs/ide/extensions)**, **Antigravity Web**, and **[Antigravity Mobile](/docs/mobile/overview/)** (**Remote Control** and **Remote Agents** work on every personal plan; eligible personal accounts can also view **Plan** and **Usage** or tap **Upgrade** and **Manage subscription** in the Android and iOS apps)
*   **Agent workflows**: Parallel background agents, subagents, browser use, scheduled tasks, and unlimited Tab completions in the standalone Antigravity IDE

Switching from a Google AI Pro trial to a paid plan

Trial and promotional benefits and usage limits may differ from paid subscriptions under the [Google One Terms of Service](https://one.google.com/terms-of-service). To get **Paid Google AI Pro** quotas and full model availability right away, [submit a request](https://one.google.com/support) to cancel your trial and switch to a paid plan (see [How do I upgrade to a paid Google AI plan?](/docs/faq#how-do-i-upgrade-to-a-paid-google-ai-plan)).

Baseline rate limits are primarily determined by available capacity and exist to prevent abuse. Limits correlate with the amount of work the agent performs per prompt—straightforward tasks leave room for more prompts, while complex multi-step tasks consume more quota. Usage limits are subject to modification to manage system capacity and maintain service stability.

## AI credits and overages

Personal **Paid Google AI Pro** and **Google AI Ultra** accounts can use [purchased AI credits](https://one.google.com/ai/credits) (or one-time promotional credits) for additional usage after exhausting baseline quota. AI credits are shared across your personal surfaces and consumed at standard Gemini Enterprise consumption pricing.

Antigravity always uses your baseline model quota first. When overages are turned on and a model’s baseline quota runs out, Antigravity draws from your AI credits automatically and switches back to baseline quota as soon as it refreshes. When overages are turned off, requests wait until baseline quota refreshes.

Personal Google AI Pro and Ultra accounts only

Google One AI credits don’t apply to Google Workspace, Gemini Team plans, Gemini Enterprise, or Gemini API key sessions. Organization accounts use administrator-managed prepaid credits in the **[Gemini Admin Console](/docs/business/gemini-admin-console)** or **Google Cloud Billing** (see [Business overview](/docs/business)).

### Antigravity App

Applies to **Antigravity App (desktop)**, **Antigravity Web**, and the **VS Code, Visual Studio, and Eclipse extensions**:

1.  Open **Settings** > **Usage**.
2.  Under **Model Credits**, turn **Enable AI credit overages** on or off.
3.  While turned on, view your **Available AI credits** balance and use **See Activity** or **Get More AI Credits** from the same card.

_Antigravity Mobile shares the same account credit pool; toggle overages on or off from Antigravity App, Web, or CLI._

### Antigravity CLI

These settings, commands, and status line indicators apply to **Antigravity CLI (`agy`)** only:

*   **Interactive toggle**: Run `/config` (or `/settings`) in the CLI and set **Use AI Credits** to **on** or **off**. Standalone CLI sessions automatically inherit `Enable AI credit overages` if you already turned it on in the desktop App.
    
*   **Configuration file (`settings.json`)**: Add `useG1Credits` to `~/.gemini/antigravity-cli/settings.json` _(also forwarded to ACP editor sessions)_:
    
    ```json
    {
      "useG1Credits": true
    }
    ```
    
*   **Check balance and top up**: Run **[`/credits`](/docs/cli/commands/credits)** to open the **Model AI Credits** panel (**Remaining AI Credits**, **Get More AI Credits**, and **See Activity**), or run **[`/usage`](/docs/cli/commands/usage)** to see quota and **Model Credits** together.
    
*   **Status line indicator**: When `useG1Credits` is on and your balance is above `0`, the right side of the CLI status line shows `AI Credits: <N>`, switching to a bold warning (`AI: <N> (/credits to add more)`) when your balance drops below `1000`.
    
*   **Inline quota prompt**: If you hit a quota limit with AI credits available while `useG1Credits` is off, select **Use AI credits** directly from the limit prompt to turn overages on.

## Check your usage and quota

Monitor your remaining model quota, reset countdowns, and AI credit balance from whichever surface you use:

| Surface | How to check usage |
| --- | --- |
| **Antigravity App (Desktop)** | Open **Settings** > **Usage** to view per-model-group quota cards, reset timers, and AI credits. For quick checks inside a chat, open **Model selector** > **View Usage**, or turn on the opt-in **[Context and quota indicator](/docs/settings#context-and-quota-indicator)** (**Settings** > **Appearance** > **Advanced Settings** > **Chat Layout**). |
| **Antigravity Web** | Open **Settings** > **Usage** or **Model selector** > **View Usage** to view model quota _(the composer context and quota ring isn’t available in cloud sessions)_. |
| **VS Code, Visual Studio, and Eclipse extensions** | Open **Model selector** > **View Usage** in the chat panel, open **Antigravity Settings** > **Usage**, or enable the opt-in **[Context and quota indicator](/docs/settings#context-and-quota-indicator)** in Antigravity **Settings** > **Appearance** > **Advanced Settings** > **Chat Layout**. For VS Code shortcuts, refer to [Check quota and usage](/docs/ide/extensions/vscode#check-quota-and-usage). |
| **JetBrains IDEs, Android Studio, Zed, and Xcode (ACP)** | Run `/usage` in the editor’s chat panel to view session token usage and remaining model quota without sending a prompt (refer to [Model quotas (`/usage`)](/docs/cli/commands/usage#using-usage-in-acp-editors)). |
| **Antigravity CLI** | Run [`/usage`](/docs/cli/commands/usage) (alias `/quota`) in an interactive session, run `agy usage` (`--json`) from your shell, check AI credits with [`/credits`](/docs/cli/commands/credits), or enable live **Model quota** and **Quota reset time** indicators under **Usage Indicators** in `/config` ([Status line](/docs/cli/statusline#built-in-usage-indicators)). |
| **Antigravity Mobile (Android and iOS)** | Open **Settings** > **Usage** for per-model-group remaining quota and reset timers, and view your active plan on the **Plan** card in **Settings** _(for eligible personal accounts)_. |

Account and billing differences

*   **Gemini Enterprise and Google Cloud accounts**: Per-model quota bars are hidden by default on accounts governed by Google Cloud Terms of Service, and the composer indicator shows context window usage only (**Context window indicator**). Administrators monitor Gemini Enterprise usage in the **[Gemini Admin Console](/docs/business/gemini-admin-console)** (**Usage & spend**) or [Google Cloud Billing](https://console.cloud.google.com/billing), and monitor Google Cloud project pay-as-you-go usage in Cloud Billing.
*   **Gemini Team plans and Google Workspace pay-as-you-go**: Team members can check their per-user 5-hour and weekly Gemini quota in **Settings** > **Usage**, **Model selector** > **View Usage**, or CLI [`/usage`](/docs/cli/commands/usage); Workspace pay-as-you-go displays pay-as-you-go status cards instead of personal quota bars. Administrators track organization usage and prepaid credits under **Usage & spend** in the Gemini Admin Console.
*   **Personal Gemini API key**: Quota meters and `agy usage` don’t apply to local API-key conversations in the desktop App or CLI API-key sessions. Monitor key spend and rate limits in [Google AI Studio](https://aistudio.google.com/usage).

### Manage quota during multi-agent and autonomous runs

Parallel and long-running commands consume quota faster than a single chat turn because each worker or continuation triggers additional model calls. Use these habits to keep usage predictable:

*   **Check headroom and reset timers first**: Open **Settings** > **Usage** (App) or run [`/usage`](/docs/cli/commands/usage) (CLI) before starting a large [`/swarm`](/docs/swarm) or [`/goal`](/docs/commands/goal) run so you know your remaining quota and when your next refresh arrives.
*   **Route worker roles to lighter models**: Use [Orchestrator](/docs/models#orchestrator) to pair a frontier planner with a faster executor (**Gemini Helium** or **Gemini Hydrogen**), or instruct a `/swarm` coordinator to assign lighter models to straightforward search or implementation workers while reserving heavier models for planning or verification.
*   **Define explicit scope and stop conditions**: Because [`/goal`](/docs/commands/goal) runs with no iteration cap, run [`/plan`](/docs/plan) first on large changes and name exact files, packages, and verification commands so the agent finishes cleanly instead of looping.
*   **Resume paused workers deliberately**: If a `/swarm` member hits a quota limit, it pauses rather than auto-resuming when quota refreshes—either ask the coordinator to move it to another available model, turn on [AI credit overages](#ai-credits) (on eligible paid plans), or message the coordinator once your reset countdown finishes.

## Pay as you go, API keys, and business options

Want to bill per token without a subscription, bring your own Gemini API key, or deploy Antigravity across a company? Choose the guide that fits your setup:

[Pay as you go (Gemini API)](/docs/gemini-api)Pay per token with $0 seat fees using a Google AI Studio Gemini API key or a Google Cloud project.

[Business and enterprise plans](/docs/business)Compare Gemini Team plans, Google Workspace pay-as-you-go, and Gemini Enterprise.

[Bring your own Gemini API key (App)](/docs/models#bring-your-own-gemini-api-key)Configure a personal Google AI Studio key in Settings > Models > API Keys and review local routing limits.

[Plans and pricing](/pricing)Compare current local pricing across Individual, Business, and API key tabs.

Personal Gemini API keys aren’t supported for Google Workspace, Gemini Enterprise, or managed enterprise accounts, and don’t cover third-party model providers or cloud conversations; custom Gemini-compatible endpoints (`GOOGLE_GEMINI_BASE_URL`) are supported in [Antigravity CLI](/docs/install?tab=cli#point-the-cli-to-a-custom-endpoint) only.

## Terms of service

*   **Personal Google Accounts**: Governed by the [Antigravity Terms of Service](/terms) (derived from Google’s Terms of Service); Google AI Pro and Ultra subscriptions and trials are also governed by the [Google One Terms of Service](https://one.google.com/terms-of-service).
*   **Gemini Team plans and Workspace pay-as-you-go**: Governed by the [Antigravity Terms of Service](/terms) (up to 200 seats on [Gemini Team plans](/docs/teams) for eligible direct-online teams with or without Google Workspace; resold accounts and net-terms billing aren’t yet available). Google doesn’t use your company data to train AI models on these plans by default.
*   **Gemini Enterprise and Google Cloud projects**: Governed by the [Google Cloud Terms of Service](https://cloud.google.com/terms).