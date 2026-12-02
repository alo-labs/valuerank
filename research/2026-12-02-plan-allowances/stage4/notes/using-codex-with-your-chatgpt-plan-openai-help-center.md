---
title: Using Codex with your ChatGPT plan - OpenAI Help Center
id: using-codex-with-your-chatgpt-plan-openai-help-center
tags:
- plan-allowance-model-evidence-e73309
- openai
created: '2026-12-02T15:09:44.191086Z'
updated: '2026-12-02T16:36:00.365577Z'
source: https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan
status: review
type: note
content_type: docs
deprecated: false
summary: 'OpenAI help article (text extracted from plain-GET raw bytes, 2026-12-02,
  ''Updated 15 hours ago''): Codex/Work share allowance pool; 5-hour and weekly limits;
  Business Nov 24 2026 banked reset; no numeric plan limits.'
---

> PROVENANCE: text extracted from raw bytes archived by a plain HTTP GET (no JS executed) at 2026-12-02T15:08:40Z UTC; sha256 7d5b2697173762254d13d02a52ff7b22787d5eaf0d13545e8c5de484a3a2fc01; source https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan. Headless crawl was blocked; no challenge was solved or bypassed.

OpenAI Support

- All Collections

- Codex

- Using Codex with your ChatGPT plan

# Using Codex with your ChatGPT plan

Learn how to access and get started with Codex.

Updated: 15 hours ago

# Overview

This article covers Codex, OpenAI's coding agent that helps you write, review, and ship code.

If you're interested in ChatGPT Work, a separate ChatGPT experience for longer research and deliverable tasks, see: ChatGPT Work and Codex; for technical Codex details, see the Codex page on our developers site.

## Availability

Codex is included across ChatGPT plans, including Free and Go. Codex Cloud is available to eligible Plus, all Pro tiers, Business, Enterprise, Healthcare, and Education accounts, subject to rollout and workspace settings. It is not included with Free or Go.

# Get started

## Connect Codex with your ChatGPT account

To start using Codex with your ChatGPT plan:

Sign in with your ChatGPT account.

Codex is included across ChatGPT plans, including Free and Go. Usage limits vary by plan.

For more information, including higher-usage options for individuals and Codex credit plans for business users, visit chatgpt.com/pricing.

Launch your preferred Codex client and follow the instructions to sign in with ChatGPT:

- 
ChatGPT desktop app (Codex mode)

- 
Codex CLI

- 
Codex IDE extension

- 
Codex web

- 
Follow the setup steps shown in the selected client.

If you’re asked to add or verify a phone number when accessing Codex in the ChatGPT desktop app, see: What does phone verification look like?

## Auto-review

Auto-review lets a separate reviewer check eligible actions that would otherwise pause for your approval. If a check approves an action, Codex can continue. If it denies an action, Codex may try a safer approach or ask for your input.

When you’re signed in with a ChatGPT account, auto-review safety checks are free and don’t count toward your plan’s usage limits. They do not remove your workspace’s restrictions or replace every approval prompt.

If auto-review is available, open the approvals menu in the ChatGPT desktop app’s composer and select Approve for me.

For details and configuration options, see: Auto-review guide.

## Use Codex in the terminal

Codex CLI lets you work with code from your terminal. Open your project directory, run codex, and sign in with your ChatGPT account when prompted. Describe the task you want Codex to complete.

The refreshed CLI includes:

- 
Agent view: Follow agents and the work they’re doing.

- 
Multi-agent tools: Let agents open, read, or fork other tasks.

- 
Voice: Speak to Codex and hear its responses while you work.

- 
Worktrees: Keep work for separate tasks in separate Git worktrees.

- 
Usage stats: Review usage information in the CLI.

- 
Rendering improvements: View LaTeX formulas and Mermaid diagrams in the terminal.

For installation, updates, commands, and configuration, see: Codex CLI guide.

## Use Codex on Windows

Codex on Windows includes these tools:

- 
Codex Doctor: Run codex doctor in the Codex CLI for diagnostics covering startup, connectivity, and performance issues.

- 
Remote Control: Control other devices from your Windows device. Workspace permissions and the device’s discovery and control settings still apply.

- 
WSL distribution selection: If you have multiple Windows Subsystem for Linux (WSL) distributions installed, choose which Linux distribution Codex uses.

If your organization manages app updates, your administrator needs to deploy the approved build through MDM before you can use features that require that build.

## Use Codex Cloud

Codex Cloud runs coding tasks on OpenAI-managed computers using reusable cloud environments. Create and publish an environment on desktop or web. You can then start and continue cloud tasks from desktop, web, or mobile. For connecting repositories, preparing your environment, and configuring credentials and network access, see: Set up and configure Codex Cloud.

Cloud tasks can continue while your computer is asleep. Remote access to a task running on your own computer still depends on that computer and its access settings.

Guest, K–12, and Enterprise view-only seats are not eligible to create cloud environments.

## Terms for using Codex

When you sign in to Codex using an existing ChatGPT account, the ChatGPT Terms of Use and Privacy Policy—or the corresponding online services agreement for OpenAI API and ChatGPT Enterprise, Education or Business Users—apply to data shared between Codex and ChatGPT.

## Enterprise setup and controls

### Model defaults for Codex

Workspace admins and owners can configure the starting model, reasoning level, speed, Fast Mode availability, and new-chat behavior for Codex from Workspace settings > Models. Fast Mode is enabled by default; where role-specific controls are available, admins can override the workspace default for selected roles. These settings define a member’s starting experience; they do not make unavailable models available or override enforced workspace requirements.

When more than one setting applies, enforced controls take priority: managed requirements.toml requirements override workspace starting defaults, and workspace starting defaults override a member’s local starting choice. Members can switch away from a starting default only when the model remains available to them and no enforced requirement prevents the change.

### Setup

For workspace setup instructions, see: Enterprise Admin Guide

### Cloud access

Your workspace’s Codex cloud-access settings control whether you can use cloud tasks. Cloud access is off by default for Enterprise workspaces that have not enabled it. Existing Enterprise cloud-access settings carry over to Codex Cloud.

Cloud access is separate from access to Codex Local. Eligible members with Cloud access can create and edit their own personal environments. Creating or editing workspace-shared environments also requires Manage workspace environments, which is off by default. If an action is unavailable, ask a workspace administrator to check your access.

### Plugins

The Plugins Directory is visible across ChatGPT plans. Whether a member can install or use a plugin depends on their plan, workspace settings, role, surface, and any app permissions the plugin requires. For Business and Enterprise/Edu workspaces, admins and owners manage plugin installation in Admin console. Select the intended ChatGPT workspace and open Plugins. Manage underlying app access in Workspace settings > Apps. To open the Apps page from Admin console, select the intended ChatGPT workspace, open Plugins, and select Manage Legacy Apps. For workspace app and plugin controls, see: Admin controls, security, and compliance for plugins and apps.

A plugin can include skills, apps, and app templates. If a plugin requires an app, that app must be enabled for the member's role before Codex can use the app-backed capability. Existing app settings continue to apply, including role access, action controls, approval settings, sync settings, domain restrictions, and provider authentication.

Workspace plugin controls can choose whether a plugin is Available or Installed for eligible roles. Installed installs the plugin for that role by default; Available lets members install it themselves. These controls apply across ChatGPT web, ChatGPT mobile, ChatGPT desktop, and Codex when the plugin is available on that surface. Admins do not set a separate per-surface app or plugin toggle.

Some local or Codex-specific plugins may be usable only in Codex. If a plugin was created locally, it may need to be uploaded, imported, or made available by an admin before it can be used by the broader workspace.

### Sites in Codex

Sites availability depends on your plan, workspace, and what you want to do. For availability details, see: Creating and using ChatGPT Sites.

If Sites is available in Codex, describe what you want to build, review the preview, and use the available sharing controls.

Building or editing a Site counts toward Codex usage. For the full workflow, see: Codex Sites developer guide.

Workspace admins can control Sites creation and public publishing through the settings available to their plan.

The controls available depend on your plan and workspace settings. If you can’t find a control you expect, contact OpenAI Support.

### Developer mode for Browser use and in-app browser

Developer mode works with Browser use in Chrome and the Codex in-app browser. It gives Codex controlled access to Chrome DevTools Protocol (CDP) for deeper browser debugging, such as inspecting console output, network traffic, page state, and JavaScript performance.

You can enable the feature locally in the ChatGPT desktop app by opening Settings > Browser and turning on Enable full CDP access under Developer mode. Full CDP access lets Codex inspect and control sensitive browser internals that may put your data at risk, and Codex asks for explicit approval before it uses full CDP access to inspect a website.

Users with permission to administer Codex can disable full CDP access from Managed configuration by setting browser_use_full_cdp_access to false. Disabling Browser use also disables CDP.

For setup and approval details, see: Developer mode. Note admins/owners will first need to enable the in-app browser before enabling developer mode.

### Role-based access control (RBAC)

Workspace admins can grant Codex access to specific roles. For setup instructions, see: RBAC

### Compliance API

Codex usage, including local clients such as the CLI and IDE extension as well as web or cloud-delegated usage, is available in the Compliance API. This log surface covers supported Codex clients, separate from cloud-task-specific endpoints.

# Usage limits by plan

If you’re nearing or have reached a Codex limit, open Settings or your usage dashboard. Check which allowance is exhausted, your credit balance, and any reset time shown. In an active Codex CLI session, enter /status.

At launch, standard Codex Cloud environments have no separate VM charge. Model usage counts toward your normal Codex usage limits and applicable credits or billing.

When you’re signed in with a ChatGPT account, auto-review safety checks are free and don’t count toward your plan’s usage limits. Other Codex activity remains subject to your plan’s usage limits and applicable charges.

For current limits, rates, and credit options, check the pricing page.

## Why usage can run out

For plans that use shared allowances or credits, Codex, ChatGPT Work, ChatGPT for Excel, and Workspace Agents use a shared allowance and credit pool when those features are available on your plan. Usage depends on the model, where the task runs, task complexity, context, reasoning, speed, and tools. A long-running task can use substantially more than a short request.

Codex usage on token-based Enterprise agreements is billed in US dollars (USD), instead of deducted from credits. Ask your admin which billing model applies. For applicable rates, see: Enterprise token-based rate card. For billing concepts, see: Token-based billing for ChatGPT Enterprise.

Task work started through ChatGPT Voice in Work or Codex on desktop uses that same allowance. Connected Voice time is metered separately where flexible pricing applies. Regular Chat Voice has separate limits and doesn’t consume Codex usage.

For credit-based plans, where supported, ChatGPT Desktop shows credit usage for individual Work and Codex chats. Regular Chat usage isn’t included. Estimated dollar values appear only when your workspace enables member cost visibility. They’re planning estimates, not invoices.

Members of eligible Enterprise workspaces with credit-based billing can open Settings > Usage & billing in ChatGPT Desktop. This shows their monthly Work and Codex allowance and recent credit history. Where available, they can also review locally available high-usage Work and Codex chats and each chat’s lifetime credit usage. See Reviewing Work and Codex usage and using Personal Analytics for navigation, data freshness, and setup.

## What you can do next

If your Enterprise workspace uses token-based billing in USD, contact your workspace admin to check the workspace budget, your effective user limit, and the reset period shown for each control. Follow your organization's process for requesting additional usage. For workspace controls, see: Manage usage limits and overages in ChatGPT Enterprise and Edu.

Check the limit notice for the options available to your account. You may be able to add credits, use an available reset, upgrade, or wait until the displayed reset time. Eligible Plus and Pro users can buy credits without changing plans.

If purchased credits appear missing, first check that you’re in the correct account or workspace and review your recent usage. The credits guide also explains how a negative balance can affect a later purchase.

## Can Support investigate my Work or Codex usage?

On personal plans, Support can’t investigate why you reached a limit sooner than you expected or why you used more credits than you expected. We don’t audit individual accounts on request, verify whether a task used the right amount, or provide a breakdown by message or task.

## How can I review my usage?

On a personal plan, open Settings > Usage in ChatGPT to check your remaining allowance, reset times, and credit balance.

In the Codex desktop app:

- 
Open Settings.

- 
Select Usage & billing.

- 
Select Analytics.

- 
Credits history shows credits used over time, grouped by product. Select a period that includes the day you want to check.

- 
In Usage history, select By model to see which models you used across your plan allowance and credits.

- 
If you see Top chats, select Credits used to sort recent chats. Expand a chat to see its models, reasoning effort, and speed when available.

Top chats shows recent chats on this device. Each total covers the chat’s lifetime, including work by subagents, even if you select a shorter date range in the charts.

Learn how the 5-hour and weekly limits work and why some tasks use more of your allowance.

## What happens if there’s an issue with my usage?

We look for errors in how Work and Codex count usage and deduct credits. When we investigate an issue, we can often tell who was affected, even if they haven’t contacted Support.

If a credit purchase or paid reset hasn’t appeared, sign in to the account you used to pay and refresh Usage. If the purchase is still missing, contact Support with the purchase date and receipt reference.

## Does using Codex guarantee that my task will be completed successfully?

No. On personal plans, your subscription provides access to Codex and includes a usage allowance. It does not guarantee that Codex will complete a task successfully or produce a particular result within your available usage.

Codex may misunderstand instructions, make mistakes, or produce unexpected results. This work can still count toward your usage limits or consume credits.

OpenAI Support does not issue refunds, restore credits or resets, or grant additional usage solely because Codex did not complete a task as expected. This does not change your eligibility under our existing refund policy or applicable law.

# Context and data controls

Some Codex features can make Codex more helpful by letting it remember context, continue work over time, and connect with tools you choose to use. These include Memories, Scheduled Tasks, Codex’s in-app browser, and Computer Use. For more information on these and other features, including how to manage the data that these features store and interact with, see our developer center.

## Record & Replay

Record & Replay is available in the ChatGPT desktop app while using Codex on macOS for eligible users. It lets you demonstrate a workflow once and turn it into a reusable skill. It is useful for stable, repeatable workflows that are easier to show than describe.

Record & Replay requires Computer Use to be available and enabled, and initial availability excludes the European Union, Switzerland, and the UK. During recording, Codex observes the actions and window content needed to learn the workflow. Keep recordings focused on the task, and avoid entering secrets or sensitive data during the recording.

To learn more, see: Record & Replay guide.

## Data controls

Your ChatGPT training data controls apply to content processed through Codex, including screenshots taken by Computer Use. Local workflows run on your device; cloud tasks run in OpenAI-managed environments. Connected services may be available across supported ChatGPT and Codex surfaces, and you can disconnect them at any time.

# FAQ

## Which model does the Codex CLI or IDE extension use?

The model Codex uses by default will depend on your version of the CLI or IDE extension and configuration. Check out the Codex documentation for available models and how to configure different models.

## Does OpenAI train on my Codex usage?

### Business, Enterprise, and Edu

By default, OpenAI does not use any inputs or outputs from our products for business users, including ChatGPT Business, ChatGPT Enterprise, and the API, to improve our models. However, API organization owners can choose to opt in to share API data with OpenAI. This setting is not available to certain organizations, including Enterprise and customers with Zero Data Retention enabled.

Learn more about Sharing feedback, evaluation and fine-tuning data, and API inputs and outputs with OpenAI.

### Pro and Plus

Conversations may be used to improve models unless you turn off training in ChatGPT data controls. For more information, see: how your data is used to improve model performance.

## Can I run Codex in my IDE?

Yes, the Codex VS Code extension is compatible with most VS Code forks. For other IDEs, you can also run the Codex CLI in the IDE’s terminal.

## How do workspace permissions apply to Codex in the ChatGPT desktop app?

Managed workspaces can control Codex local use and Codex cloud tasks separately. Codex Local covers the CLI, IDE extension, and desktop workflows, while Codex Cloud covers delegated cloud tasks. Remote Control may also require workspace enablement or RBAC permission, and the device must allow discovery and control in ChatGPT desktop settings.

For workspace setup instructions, see: Enterprise Admin Guide

## What can I try if Codex gets stuck?

If Codex repeatedly shows “Context automatically compacted” without making progress, stop the affected task and start a new Codex chat with a short summary of your goal and the work already completed. Starting a new chat does not reset your usage limits.

If Codex in the ChatGPT desktop app on Windows opens a site but cannot control its tab and shows a “Trusted RPC dependency” error, try the task in a new Codex chat. Keep the existing chat for reference. Do not edit or delete bundled browser files or trusted-path settings.

## Where can I find help troubleshooting Codex in the ChatGPT desktop app?

If you run into issues using Codex in the ChatGPT desktop app, see: Troubleshooting. For more help, contact OpenAI Support.

## How can I get access to Codex Enterprise Analytics?

Codex Enterprise Analytics is available to Enterprise workspaces with Codex enabled. To use the API, ask a workspace owner or admin to create a workspace-scoped Admin key with the codex.enterprise.analytics.read permission.

In Admin console, select the correct ChatGPT workspace, open Credentials > Admin keys, and set Codex analytics API to Read. API Platform organization keys do not provide access to ChatGPT workspace analytics.

For setup and permissions, see: Managing Admin keys in Admin console.

For endpoint details, see: Codex Enterprise Analytics API reference.

## Do ChatGPT file-upload, image, and voice limits apply to Codex?

ChatGPT file uploads, image generation, and voice have separate usage limits, reset periods, and banners. For example, if you see banners such as “50 images in the last day” or “resets in 720 hours,” reach voice caps, or see upload-limit banners while uploading files in ChatGPT, those limits do not apply to Codex.

For details about image generation and voice usage limits, see: Images in ChatGPT and voice usage limits. For information about ChatGPT file upload limits and troubleshooting, see: File Uploads FAQ. For information on the status of various ChatGPT services, including file uploads, refer to the OpenAI status page.

ChatGPT Voice used inside Work or Codex on desktop is metered separately, while tasks started through Voice use the same shared agentic pool as Work and Codex on plans that use shared allowances or credits. Learn more.

## How do Codex referral invitations and banked resets work?

Eligible users may see Codex referral invitations in the profile menu. Personal plan users may see Invite a friend, and eligible Business workspace members may see Invite a coworker. The invitation dialog shows details for the current offer, such as the current reward, invite limits, expiration, and any recipient requirements that apply.

For some Plus and Pro promotions, a successful referral can add a banked Codex rate-limit reset. To use a banked reset, open the profile menu and select the usage summary showing the available reset count, such as 1 reset available.

Using a full banked reset refreshes your 5-hour and weekly Codex usage windows and changes your weekly reset date. Go to Settings > Usage to check your updated reset time.

Referral rewards vary by offer and plan. For current reward, limit, and eligibility details, see: Invite friends and coworkers and Codex Referral Promotions.

## How can I create project instructions in Codex?

Use /init in the ChatGPT desktop app while using Codex to generate an AGENTS.md scaffold for the current project. This uses the same initialization workflow as the Codex CLI. For other commands, see: Slash commands.

## What happens if I reach a usage limit while Codex is working?

For Enterprise workspaces with token-based billing in USD, continuation can depend on the workspace budget and user limits. Contact your workspace admin to identify the relevant limit and available options.

For plans with included allowances or credit-based billing, if you reach a usage limit during an active turn, Codex can continue working on that turn, subject to fair-use limits. After that turn, check the Codex usage page or the limit banner for the options available on your plan, such as adding credits, applying an available reset, upgrading, or waiting for the limit to reset.

For more details, see: Codex usage limits.

## What happens to GPT-5.4 and GPT-5.4 mini in Codex?

As of August 31, 2026, GPT-5.4 and GPT-5.4 mini are no longer available in Codex when you sign in with your ChatGPT account.

- 
Replace GPT-5.4 with GPT-5.6 Terra.

- 
Replace GPT-5.4 mini with GPT-5.6 Luna.

- 
Update any workspace defaults, saved model settings, managed configurations, or automations that still use these models.

This change does not affect the OpenAI API or using Codex with your own API key.

## Can Support reset my usage limits?

No. OpenAI Support does not reset ChatGPT or Codex usage limits. If you reach a limit, wait until it resets or use another available option shown in your account.

If access hasn’t returned after the stated reset time, contact Support so we can investigate.

## How do one-time usage-limit resets work?

OpenAI may occasionally provide eligible users with a one-time reset of Codex or ChatGPT Work usage limits. Eligibility, the limits affected, and any redemption or expiration requirements may vary by offer. Future resets are not guaranteed.

Eligible ChatGPT Business users who received the November 24, 2026, banked reset have seven days from the grant to use it. See How resets work in Codex to find your reset and check its expiration.

An automatic reset is applied directly to the usage limits covered by the announcement. The automatic reset itself is not saved for later. Usage after it is applied counts toward your refreshed allowance. Some offers may also include a separate banked reset. If you receive one, check your account or the offer for redemption and expiration details.

We do not provide an additional reset, credit, refund, or other compensation solely because you were not eligible for a one-time reset, did not notice a correctly applied reset, or did not use a banked reset before its stated expiration.

For free promotional resets, Support does not investigate whether a reset should have been granted or applied. If access has not returned after the stated reset time, contact Support.

## Why does Codex fail to start with approval_policy = "untrusted"?

Codex no longer supports the untrusted approval policy. If your configuration still uses it, Codex may fail to start with this error: approval_policy = "untrusted" is no longer supported; remove this setting.

This change applies to Codex CLI version 0.149.0 and later, the Codex desktop app version 26.818.31338 and later on macOS, Windows, and Linux, and the Codex VS Code extension version 26.818.31338 and later.

To fix the issue, open ~/.codex/config.toml on macOS or Linux, or %USERPROFILE%\.codex\config.toml on Windows, and remove approval_policy = "untrusted".

Also check active profiles, organization-managed configuration, allowed_approval_policies, and commands using --ask-for-approval untrusted for references to the unsupported policy.

For a restrictive alternative, set sandbox_mode = "read-only" and approval_policy = "on-request".

Restart Codex after updating your configuration. The project-level trust_level = "untrusted" setting is separate and remains supported.

## Was this article helpful?

Submit

ChatGPTAPIService StatusCookie Preferences
