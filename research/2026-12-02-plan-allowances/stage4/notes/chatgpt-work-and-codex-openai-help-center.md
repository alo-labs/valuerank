---
title: ChatGPT Work and Codex | OpenAI Help Center
id: chatgpt-work-and-codex-openai-help-center
tags:
- plan-allowance-model-evidence-e73309
- openai
created: '2026-12-02T15:11:52.572762Z'
updated: '2026-12-02T16:36:00.501469Z'
source: https://help.openai.com/en/articles/20001275-chatgpt-work-and-codex
source_domain: help.openai.com
fetched_at: '2026-12-02T15:11:52.217719Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: 'OpenAI help article on Work and Codex: Pro 500 Ultrafast for GPT-6.2 uses
  included allowance at 6x Standard (credits 3x promo to 2027-02-28); Pro 200 includes
  GPT-6.2 Sol Ultrafast at 6x; unavailable on Plus/Pro 100.'
---

*Suggested by [[managing-usage-with-gpt-6-astra-in-work-and-codex-openai-help-center]] — GPT-6.2 usage and Ultrafast guidance per Astra help article*

# ChatGPT Work and Codex
Use Chat or Work in ChatGPT, or switch to Codex for software development.
Updated: 20 hours ago
_**Find GPT-6.2 models**_ _Choose GPT-6.2 Astra or GPT-6.2 Sol in the Work model picker or the Codex model selector. Your options depend on your plan, seat, and workspace settings. Regular Chat keeps its existing model choices.__**Codex CLI**_ _requires version_`0.166.0` _or later to use GPT-6.2 Astra or GPT-6.2 Sol._
# Overview
ChatGPT includes Chat and Work. Codex is available in the desktop app, and Codex Cloud lets you start and continue coding tasks from desktop, web, or mobile. Chat is for fast, conversational assistance and everyday questions. Work is an agent designed for longer, multi-step work and finished deliverables. Codex remains dedicated to software development and technical work.
[_ChatGPT Voice_](https://help.openai.com/articles/20001274) adds a live voice interface to Work on web and mobile, and to Work and Codex in the ChatGPT desktop app. You can speak, interrupt naturally, and use the tools and permissions available to the selected experience.
Work follows the same usage structure as Codex. The [_Codex pricing page_](https://developers.openai.com/codex/pricing) explains included usage and additional credits; its examples are based on coding tasks, so Work usage will vary by task.
# Models in Work and Codex
GPT-6.2 Astra is designed for complex coding and professional work, such as tracing a bug across services or turning source documents into a slide deck. GPT-6.2 Sol works with text, images and tools. Open the Work model picker or the Codex model selector to choose GPT-6.2 Astra or GPT-6.2 Sol. The models you see depend on your plan, seat, and workspace settings. Regular Chat keeps its existing model choices.
Existing Work chats using Astra or Sol may show an optional prompt to switch to the new default. You can keep your current model. For new Work chats already using Astra or Sol through Default, the upgrade happens in place; the announcement has no switch button. Work home does not show this announcement when Default is on GPT-6 Luna or when a specific model is selected. Existing chats using other models do not receive this upgrade prompt.
You may also see GPT-6.1 Sol, GPT-6.1 Terra, GPT-6 Sol or GPT-6 Luna in Work and Codex, depending on your plan and workspace settings. In regular Chat, GPT-6 Sol powers GPT-6 and does not appear as a separate Sol option. GPT-6.1 Sol, GPT-6.1 Terra and GPT-6 Luna do not appear in the regular Chat picker.
GPT-6.1 Sol has a default context window of 500,000 tokens in ChatGPT Work and Codex.
There’s no additional long-context surcharge for GPT-6.1 Sol usage covered by your subscription’s included allowance. Longer conversations and tasks still count toward your usage limits. Usage paid with purchased credits, Enterprise pay-as-you-go usage, and API usage follow their existing pricing rules.
In Work, choose Default to use the reasoning slider or select a specific model to see its available reasoning levels. Codex CLI does not use the Work slider.
In Work or desktop Codex, open the model picker in the message box. If you see a slider, select the model name above it or the arrow beside it. Select an available model, then use the slider to choose a reasoning level.
If a level such as **Max** or **Ultra** is missing, open **Settings → General**. If you see **Available reasoning levels** , select the levels you want to show. Then open the model picker again. Each model may offer fewer levels than you see in Settings. Higher levels can use your allowance faster.
In Chat on the web, the button above the slider can show a thinking level, such as **High ›**. See [how to choose a model in Chat](https://help.openai.com/articles/20001354).
For earlier Codex models, Codex keeps the model you select manually.
For workspace model access and usage details, see [_ChatGPT Business models and limits_](https://help.openai.com/articles/12003714) or [_ChatGPT Enterprise and Edu - Models & Limits_](https://help.openai.com/articles/11165333).
## If a GPT-6.2 model is missing
Check that you’re in Work or Codex and signed in to the account and workspace you want to use. In a managed workspace, ask an admin to check your model permissions.
In the ChatGPT desktop app, go to **Menu → Check for Updates** , install any available update, and restart the app.
# GPT-6 Astra usage in Work and Codex
For GPT-6 Astra at Standard speed or in Fast mode, usage draws from your plan’s included Work and Codex allowance. Pro $100 and Pro $200 plans and Business Premium seats can use their full existing allowance for GPT-6 Astra. Plus and Business Standard seats include limited GPT-6 Astra usage, with optional credits for additional usage afterward.
GPT-6 Astra may use your allowance faster than GPT-5.6 Sol. The amount depends on the task, input and output size, reasoning level, and speed setting. Ultrafast has the plan and billing rules described below.
Signing in to Codex with ChatGPT uses your ChatGPT plan’s usage and billing. Using your own API key uses [_API pricing_](https://developers.openai.com/api/docs/pricing).
For usage paid in credits, see [_personal-plan credit pricing_](https://help.openai.com/articles/12642688) or the [_Business, Enterprise and Edu credit rate card_](https://help.openai.com/articles/11481834), as applicable. Enterprise customers billed in USD should use their [_Enterprise USD rate card_](https://help.openai.com/articles/20001415) and agreement.
**Fast mode at the Standard speed usage rate** Through December 31, 2026, Fast mode on supported models in Work and Codex uses your included allowance or workspace credits at the same rate as Standard speed. This temporary rate applies to ChatGPT Business Standard and Premium seats. Usual Fast mode usage rates apply after the offer ends.
# Ultrafast in Work and Codex
Ultrafast provides lower-latency GPT-6.2 Astra, GPT-6.2 Sol, GPT-6 Astra and GPT-6.1 Sol responses for eligible accounts.
For Pro $500 and eligible Enterprise and Edu workspaces, the launch billing rules are:
  * **Pro $500:** For GPT-6.2 Astra and GPT-6.2 Sol, Ultrafast uses your included Work and Codex allowance at 6× the Standard rate for the selected model. After that allowance is used, purchased-credit usage is charged at a promotional 3× Standard rate through February 28, 2027. GPT-6 Astra and GPT-6.1 Sol continue to use included allowance at 8× and purchased credits at 6× Standard.
  * **Eligible Enterprise and Edu workspaces:** Ultrafast usage is charged to workspace credits. Access also depends on workspace permissions.


Pro $200 includes GPT-6.2 Sol Ultrafast in Codex using existing plan limits. For this model, included allowance draws down at 6× Standard, with purchased-credit usage at the promotional 3× Standard rate through February 28, 2027. Ultrafast remains unavailable on Plus, Pro $100 and Business, including through credits. GPT-6.2 Astra, GPT-6 Astra and GPT-6.1 Sol Ultrafast remain unavailable on Pro $200.
When your account and workspace have access, select an available GPT-6.2 Astra, GPT-6.2 Sol, GPT-6 Astra or GPT-6.1 Sol model, then choose **Ultrafast**.
For Pro plan details, see [_About ChatGPT Pro tiers_](https://help.openai.com/articles/9793128). For credit-based usage, review the applicable [_personal-plan credit pricing_](https://help.openai.com/articles/12642688) or [_Business, Enterprise and Edu credit rate card_](https://help.openai.com/articles/11481834).
# Choose an experience
  * **Chat:** Ask questions, search, brainstorm, or get quick conversational help.
  * **Work:** Research a topic, analyze information, or create a document, spreadsheet, presentation, report, or Site.
  * **Codex:** Write or debug code, run tests and commands, review changes, or work with a repository.
  * **Voice** : Talk naturally with Work on web or mobile, or with Work or Codex in the ChatGPT desktop app, and ask it to work on a task.


# Where Work and Codex are available
Work is available on ChatGPT web and mobile for eligible paid plans. Work is also available in the ChatGPT desktop app when included for your plan and workspace.
Work is available for eligible ChatGPT Enterprise and Edu workspaces with Enterprise Key Management (EKM) enabled. For eligible workspaces, Work is enabled by default for members who use the default workspace role unless a workspace owner or admin turns it off, and Workspace settings and role-based access controls continue to determine each member’s access.
Work on web and mobile runs in the cloud. In the desktop app, select ChatGPT from the menu, then select Work from the toggle. Chat and Work chats appear together in Recents, where you can sort, filter, and pin chats. Your existing ChatGPT Projects appear under Projects. From a project, choose Chat to start a new chat, or choose Work to start a Work chat using the project’s context. When allowed by your plan and workspace, Work in the desktop app can also use local files and desktop apps with your permission.
Cloud Work chats sync across web, mobile, and desktop. Work chats started on web or mobile appear in the desktop app, and cloud Work chats started on desktop can be continued on web or mobile. Local chats run on your computer. Messages and task context may be stored in the cloud, even when work runs locally.
Codex remains a separate view in the ChatGPT desktop app. Select **Codex** from the menu. Its history remains separate from ChatGPT history. Codex can work with local folders, repositories, terminals, and developer tools.
Codex Cloud runs coding tasks on OpenAI-managed computers, so tasks can continue while your computer is asleep. Create and publish a cloud environment on desktop or web before selecting it for a mobile task. For plan availability and usage, see: [Using Codex with your ChatGPT plan](https://help.openai.com/articles/11369540).
You can access supported desktop Codex chats from the **Remote** tab in the ChatGPT mobile app. Remote access to a desktop task is separate from running a task in a cloud environment, and it does not add those desktop chats to your web or mobile chat history.
[_ChatGPT Voice_](https://help.openai.com/articles/20001274) is available in Work on web, iOS, and Android, and in Work and Codex in the ChatGPT desktop app on macOS and Windows.
# Use Voice with Work or Codex
## On web or mobile
Open ChatGPT and choose Work, then select the Voice control to start a Live conversation. Allow microphone access if prompted.
You can ask Work to use connected apps, create documents, presentations, and spreadsheets, or use a browser. Follow written responses and task results in the chat. If a task is still running when you end the call, Work can continue it in text.
## In the desktop app
  * Open the ChatGPT desktop app and choose Work or Codex.
  * Select the Voice control, or use a shortcut you configured in Settings.
  * Allow microphone access when prompted. Computer context may also require Screen & Audio Recording and Accessibility permissions.
  * Begin speaking. You can interrupt naturally, follow the live text in the chat, and ask Voice to start or coordinate tasks.


## Permissions and usage
Voice uses the tools and permissions available to the selected experience. In managed workspaces, Voice in Work requires both Voice and Work access. Plugins retain their existing app access, data permissions, and action restrictions.
On web and mobile, if an action needs your approval, review and approve or decline it using the on-screen controls. Spoken approval is not supported.
On web and mobile, Voice in Work uses minutes from your daily Voice allowance. Work tasks follow the same pricing whether you start them by speaking or typing.
In the desktop app, connected Voice time is metered separately where flexible pricing applies; tasks started through Voice draw from the same shared agentic usage and credit pool as Work and Codex. [_Learn more about desktop Voice._](https://learn.chatgpt.com/docs/features/voice)
Only one Voice conversation can run at a time. See [_ChatGPT Voice_](https://help.openai.com/articles/20001274) for Voice settings, Chat Voice limits, retention, and data controls.
# Configure Work access for your workspace
Workspace owners and admins can manage Work for the default workspace role and custom roles in Workspace settings → **Permissions & roles.**
  * **Work Cloud:** When enabled, members can start new cloud tasks and view existing cloud tasks across supported web, mobile, and desktop surfaces.
  * **Work Local:** When enabled without Work Cloud, members can work locally in the desktop app but cannot start cloud tasks.
  * **Codex Local:** Controlled separately, so changing Work Local or Work Cloud does not change access to Codex Local.
  * **Browser use and network access:** Separate controls continue to apply where supported.


Chat remains available in every configuration. When Work or Codex Local is off for a member’s role, the member can see that the product is unavailable and request access from a workspace admin.
# Manage Codex Cloud access
Codex Cloud access is separate from Work Cloud and Codex Local. Managing workspace-shared environments requires additional permission. For plan availability, usage, and cloud-access requirements, see: [Using Codex with your ChatGPT plan](https://help.openai.com/articles/11369540).
If your workspace used the previous Codex cloud experience, Code Review, Security Review, and the existing Linear and GitHub integration workflows continue to use Codex Cloud (Legacy). For environment setup and the distinction between the two experiences, see: [Set up and configure Codex Cloud](https://developers.openai.com/codex/environments/cloud-environments).
# Set starting defaults for Work and Codex
Workspace owners and admins can use **Workspace settings > Models** to configure a starting model, reasoning level, speed, Fast Mode availability, and new-chat behavior for **Work & Codex**. Chat uses a separate starting default, so changing the Work & Codex setting does not change the starting model for a regular Chat conversation.
Where role-specific controls are available, role overrides are evaluated separately for Chat and Work & Codex. A starting default does not grant access to a model or feature that is unavailable to the member’s role.
See [_**Managing workspace settings in ChatGPT Enterprise**_](https://help.openai.com/articles/8411955) for the Chat default and role-inheritance behavior. Also review our article on [_RBAC_](https://help.openai.com/articles/11750701).
# Start on desktop
  1. Open the ChatGPT desktop app and sign in.
  2. Select ChatGPT or Codex from the menu.
  3. If you select ChatGPT, select Chat or Work from the toggle.
  4. Start a new chat or open an existing project. From a project, choose Chat to start a new chat, or choose Work to start a Work chat using project context. In Work or Codex, you can also open a local folder.
  5. To use Voice in Work or Codex, select the Voice control, allow the required permissions, and begin speaking.
  6. Describe the outcome you want. Add any files, constraints, and review criteria ChatGPT should use.
  7. Review the result, then ask for changes or follow-up work in the same chat.


# Start Work on web or mobile
  1. Open ChatGPT on the web or in the mobile app.
  2. If you see **Explore** in the mobile app, start a new chat from **Home**. Select the message box, select the model name, then choose **Work**. On the web or in the classic app, select **Work** and start a new chat or open an existing project.
  3. Add any files and context ChatGPT should use, then describe the task or deliverable you want completed


To work by speaking, select the Voice control in Work and start a Live conversation. You can review written responses and results in the chat.
A project keeps related chats, files, and instructions together. Work can also run once, repeat on a schedule or trigger, or monitor for changes through Scheduled Tasks. You can review progress, answer questions, change direction, and approve important actions.
Chats created in Chat sync between ChatGPT web and the desktop app. On desktop, Chat and Work chats appear together in Recents, where you can sort, filter, and pin chats.
Cloud Work chats sync across web, mobile, and desktop. Work chats started on web or mobile appear in the desktop app, and cloud Work chats started on desktop can be continued on web or mobile.
You can start and continue Codex Cloud tasks on web and mobile. To access supported desktop Codex chats, use the **Remote** tab in the ChatGPT mobile app. Remote access to a desktop task is separate from Codex Cloud.
# Create an event-triggered Work task
Eligible Plus, Pro, Business, Enterprise, Edu, and ChatGPT for Healthcare users can ask **Work** to run an event-triggered (webhook-based) task when a supported event occurs in a connected app. Supported events include new Gmail messages, new Slack channel messages, and GitHub pull request activity in an authorized repository.
Open the task to review **Trigger** , **Condition** , and **Prompt**. Go to **Scheduled** to manage it. Connected-app permissions, workspace controls, and approval requirements continue to apply.
For a Slack-triggered task, add **@ChatGPT** to every Slack channel the task monitors. Enterprise, Edu, and ChatGPT for Healthcare admins must enable **Allow event-triggered scheduled tasks** before members can create event-triggered tasks. In ChatGPT for Healthcare, these tasks are not covered under a Business Associate Agreement (BAA). Do not use them to transmit, store, or process protected health information (PHI).
Event-triggered tasks are not available on Free or Go, or in FedRAMP workspaces. Create or edit event triggers on the web or in supported mobile apps; the desktop app can display existing tasks but cannot create or edit their trigger conditions. Eligible users can share them with recipients who have access to **Work** and the required connected apps.
# Share a scheduled Work task
When scheduled task sharing is available for your account, you can share an eligible cloud-based scheduled task created in Work. An eligible recipient can review the shared task and schedule a separate copy. The copy can retain its Work mode and selected model when those options are available to the recipient.
The recipient needs their own access to Work, any required model, and any connected apps used by the task. Sharing does not transfer your chat history, local files, folders, device access, connected app credentials, saved memories, custom instructions, or workspace permissions. The task instructions are included in the shared link, so review them before sharing.
Event-triggered tasks can be shared and scheduled by eligible recipients. Tasks that run only on your computer cannot be scheduled from a shared link.
For more information, see: [_Scheduled tasks in ChatGPT_](https://help.openai.com/articles/10291617).
# FAQ
## Can Work use files on my computer?
Yes, in the desktop app. Open a local folder or project and grant access only to the files the task needs. Messages and task context may be stored in the cloud, even when work runs locally. Work on web and mobile cannot directly access files on your computer.
## Is Codex available on web or mobile?
Yes. With Codex Cloud, you can start and continue coding tasks from desktop, web, or mobile. Create and publish an environment on desktop or web before selecting it for a mobile task. Your plan and workspace’s cloud-access settings apply.
You can also access supported desktop Codex chats from the **Remote** tab in the ChatGPT mobile app. Remote access does not add those desktop chats to your web or mobile chat history.
## Where can I learn more?
For Codex access and usage, see: [Using Codex with your ChatGPT plan](https://help.openai.com/articles/11369540). For connecting repositories, preparing an environment, and configuring access to services, see: [Set up and configure Codex Cloud](https://developers.openai.com/codex/environments/cloud-environments). For organizing ongoing work, see: [Projects in ChatGPT](https://help.openai.com/articles/10169521). For recurring or trigger-based work, see: [Scheduled Tasks in ChatGPT](https://help.openai.com/articles/10291617).
## How do you switch between Chat, Work, and Codex?
**On desktop:**
Select ChatGPT or Codex from the menu. In ChatGPT, select Chat or Work from the toggle. Chat and Work chats appear together in Recents. Use the filter to show all chats or only Chat or Work, and sort or pin chats as needed. Codex remains a separate view; its history remains separate from ChatGPT history.
While you’re in Codex, select New chat to open Quick Chat.
**On mobile:**
If you see **Explore** , start a new chat from **Home**. Select the message box, then select the model name to choose **Chat** or **Work**. In the classic experience, choose **Chat** or **Work** from the dropdown. You can access supported desktop Codex chats from the **Remote** tab. You can also interact with Codex cloud tasks and projects on mobile.
## Can I use Voice with Work or Codex?
Yes. Eligible accounts can use Live in Work on web, iOS, and Android, and Voice in Work or Codex in the ChatGPT desktop app on macOS and Windows. Voice uses the tools and permissions available to the selected experience.
## What’s happening to regular ChatGPT?
The fast, familiar Chat experience is still available.
On desktop, select **ChatGPT** from the menu, then select Chat from the toggle.
On mobile, if you see **Explore** , start a new chat from **Home**. Select the message box, select the model name, then choose **Chat**. In the classic experience, choose **Chat** from the dropdown.
## Why can I use Work on web or mobile but not with local files in the desktop app?
As we roll out the Work feature, Cloud Work and local Work access may update at different times. First, ask a workspace owner or admin to confirm the Work permission assigned to your role. If the permission is enabled, give it time to take effect in the desktop app before contacting Support.
## Need more help? Contact us for product questions, account support and general troubleshooting.
AI Chat
Chat now
AI Phone Call
[1-888-GPT-0090](tel:+18884780090)
Calls may be recorded to improve OpenAI services. If you wish to report content, please use the in-app reporting or the [Report Content Form](https://openai.com/form/report-content/). [Learn more.](https://help.openai.com/articles/11391933-1-888-gpt-0090-openai-help-over-phone)
## Related articles
  * [ ChatGPT Enterprise and Edu release notes Review new features, administrative controls, and product updates for ChatGPT Enterprise and Edu. ](https://help.openai.com/en/articles/10128477-chatgpt-enterprise-and-edu-release-notes)
  * [ ChatGPT Business release notes Review the latest features and updates for the ChatGPT Business plan. ](https://help.openai.com/en/articles/11391654-chatgpt-business-release-notes)
  * [ Using Codex with your ChatGPT plan Learn how to access and get started with Codex. ](https://help.openai.com/en/articles/11369540-using-codex-with-your-chatgpt-plan)


## Was this article helpful?
