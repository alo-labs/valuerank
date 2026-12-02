---
title: 'OpenAI Codex changelog: releases, prices and limits - Modelpeers'
id: openai-codex-changelog-releases-prices-and-limits-modelpeers
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:09:28.280229Z'
updated: '2026-12-02T16:36:00.344853Z'
source: https://modelpeers.com/agents/openai-codex/changes
source_domain: modelpeers.com
fetched_at: '2026-12-02T15:09:28.160942Z'
fetch_provider: crawl4ai
status: review
type: note
tier: unknown
content_type: unknown
deprecated: false
summary: All (49)Releases (16)Retiring (7)Breaking changes (3)Prices/limits (14)Quality
  (5)Benchmarks (4)
utility_score: 13.0
---

[All (49)](https://modelpeers.com/agents/openai-codex/changes)[Releases (16)](https://modelpeers.com/agents/openai-codex/changes?category=releases)[Retiring (7)](https://modelpeers.com/agents/openai-codex/changes?category=retiring)[Breaking changes (3)](https://modelpeers.com/agents/openai-codex/changes?category=breaking)[Prices/limits (14)](https://modelpeers.com/agents/openai-codex/changes?category=prices)[Quality (5)](https://modelpeers.com/agents/openai-codex/changes?category=quality)[Benchmarks (4)](https://modelpeers.com/agents/openai-codex/changes?category=benchmarks)
## November 2026
### [ChatGPT fixes GPT-6.2 billing error, so Astra and Sol use plan usage faster](https://modelpeers.com/changes/openai-2026-11-26-6-2-astra-limits)
A billing mistake at the GPT-6.2 launch discounted Astra and Sol usage for most users. After the fix, users reach their limits 40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol compared with last week. Who is affected: 
    Subscribers who use GPT-6.2 Astra or GPT-6.2 Sol in ChatGPT or Codex will hit their plan usage limits sooner. Suggested next step: 
    Plan your GPT-6.2 Astra and Sol usage knowing that limits are reached 40% and 25% faster than last week.
### [Codex makes GPT-6.2 Sol the default model in its catalog](https://modelpeers.com/changes/openai-2026-11-20-openai-codex-default-change)
Codex CLI 0.171.0 adds GPT-6.2 Sol and Astra to model catalogs. Sol is the default catalog selection.
After
GPT-6.2 Sol
### [OpenAI Codex with GPT-6.2 Astra slips to 6th on Terminal-Bench 4.0](https://modelpeers.com/changes/tbench-2026-11-20-openai-codex-terminal-bench-agent-6a7191a7)
OpenAI Codex with GPT-6.2 Astra at max effort now scores 62.1% on Terminal-Bench 4.0, 6th of 67. Its previous result there was 60.9%, 5th.
Before
60.91%, rank 5 of 59
After
62.12%, rank 6 of 67
### [GPT-6.2 Astra and GPT-6.2 Sol arrive in ChatGPT Work and Codex](https://modelpeers.com/changes/openai-2026-11-17-6-2-astra-release-afbd42)
GPT-6.2 Sol lets users complete more tasks on the same paid plan than GPT-6.1 Sol. Pro $200 subscribers can use GPT-6.2 Sol in Ultrafast mode, and Pro $500 subscribers can use Ultrafast with both GPT-6.2 Sol and GPT-6.2 Astra.
### [OpenAI Codex with GPT-6.1 Sol slips to 5th on Terminal-Bench 4.0](https://modelpeers.com/changes/tbench-2026-11-14-openai-codex-terminal-bench-agent-4c44f93b)
OpenAI Codex with GPT-6.1 Sol at max effort now scores 60.9% on Terminal-Bench 4.0, 5th of 59. Its previous result there was 58.2%, 3rd.
Before
58.18%, rank 3 of 35
After
60.91%, rank 5 of 59
### [Codex CLI 0.169.0 adds multi-tab side chats and terminal provider setup](https://modelpeers.com/changes/openai-2026-11-13-openai-codex-release)
The opt-in terminal workspace supports multiple side-chat tabs. Custom model providers can be added or edited from the terminal, and Cloud conversations can be sent to with images and archived from the terminal.
### [ChatGPT Pro plans have no 5-hour limits and give 10X, 20X and 50X Plus usage](https://modelpeers.com/changes/openai-2026-11-08-chatgpt-limits)
OpenAI clarified that all Pro plans have no 5-hour limits. Pro 100 gives 10X, Pro 200 gives 20X and Pro 500 gives 50X the Plus allowance, with access to ultrafast on Pro 500.
After
Pro 100 = 10X, Pro 200 = 20X, Pro 500 = 50X with ultrafast
### [Codex CLI 0.167.0 adds agent command center and Vertex AI setup](https://modelpeers.com/changes/openai-2026-11-06-openai-codex-release)
Codex CLI 0.167.0 adds the codex agents --no-daemon command center with unread markers, backend switching in the session picker, and a gcp_setup_wizard option for Google Cloud Vertex AI setup.
## October 2026
### [Codex CLI 0.166.0 adds GPT-6.1 Terra to Vertex AI and Bedrock catalogs](https://modelpeers.com/changes/openai-2026-10-29-6-1-terra-availability)
Codex CLI 0.166.0 adds GPT-6.1 Terra to the bundled, Vertex AI, and Amazon Bedrock model catalogs. Who is affected: 
    Codex users on Vertex AI or Bedrock can select GPT-6.1 Terra. Suggested next step: 
    Update to Codex CLI 0.166.0 to see the model in your catalog.
### [ChatGPT doubles all usage limits for Pro 100, 200, 500 and Business Premium](https://modelpeers.com/changes/openai-2026-10-29-chatgpt-limits)
OpenAI is doubling all usage limits for the Pro 100/200/500 tiers and Business Premium, effective today. Pro 200 limits will not be reduced, so Work and Codex usage stays the same.
After
doubled
### [Codex CLI 0.166.0 adds transcript selection and codex doctor --network-only](https://modelpeers.com/changes/openai-2026-10-29-openai-codex-release)
Codex CLI 0.166.0 adds keyboard-driven transcript selection, codex queue --resume, clearer safety-block explanations with safer follow-up prompts, and codex doctor --network-only for network diagnostics. Who is affected: 
    Codex CLI users get new terminal navigation and diagnostics features. Suggested next step: 
    Run npm install -g @openai/codex@0.166.0 to update.
### [OpenAI API, Codex and ChatGPT Work purchasable through Oracle Marketplace](https://modelpeers.com/changes/openai-2026-10-27-openai-api-availability)
Oracle customers in the U.S. can buy access to the OpenAI API, Codex and ChatGPT Work through Oracle Marketplace. Purchases use existing procurement processes and eligible Oracle Universal Credits.
### [Codex CLI 0.165.0 adds a Google Cloud Vertex AI provider](https://modelpeers.com/changes/openai-2026-10-27-openai-codex-release)
Codex CLI 0.165.0 adds a built-in Vertex AI provider set with model_provider = "gcp" and adds GPT-6.1 Terra to the model catalogs. It also turns on reasoning effort changes during a conversation by default and makes memory v2 the default for fresh profiles. Who is affected: 
    Codex CLI users who want Google Cloud models or who start fresh profiles are affected. Suggested next step: 
    Run npm install -g @openai/codex@0.165.0 to update.
### [GPT-6.1 Terra gives 2X more usage than GPT-6.1 Sol](https://modelpeers.com/changes/openai-2026-10-26-6-1-terra-limits)
Terra gives 2X more usage than 6.1 Sol across the API and subscriptions.
After
2X more usage than 6.1 Sol Who is affected: 
    Subscribers using Terra get more usage from their plan than with Sol. Suggested next step: 
    Consider using Terra to stretch plan usage.
### [GPT-6.1 Terra arrives in ChatGPT Work and Codex](https://modelpeers.com/changes/openai-2026-10-26-6-1-terra-release-afbd42)
GPT-6.1 Terra is available in ChatGPT Work and Codex on Plus, Pro, Business, Enterprise and Edu plans. It is not available in Chat and does not support UAE inference residency. Who is affected: 
    Users of Codex and ChatGPT Work on paid plans can now pick a fast model with strong image understanding and computer use. Suggested next step: 
    Choose GPT-6.1 Terra from the model list in Advanced in the ChatGPT desktop app or in ChatGPT Work on the web.
### [Codex CLI 0.164.0 adds /presets and inline /model arguments](https://modelpeers.com/changes/openai-2026-10-23-openai-codex-release)
Codex CLI 0.164.0 adds ten numbered /presets slots for reusable prompts and slash commands. It also lets users set model, reasoning effort, speed and permission profiles with inline /model and /permissions arguments, and enables the Amazon Bedrock setup wizard by default. Who is affected: 
    Codex CLI users get faster model and permission switching and reusable prompts. Suggested next step: 
    Run npm install -g @openai/codex@0.164.0 to update.
### [OpenAI models and Codex coming to Google Cloud](https://modelpeers.com/changes/openai-2026-10-21-google-cloud-availability)
OpenAI and Google Cloud announced OpenAI frontier models and Codex workflows in Model Garden through Google Cloud Marketplace.
### [Codex and Work raise effective usage through better caching](https://modelpeers.com/changes/openai-2026-10-16-openai-codex-limits)
Reusing context across subagents, caching context longer and better request routing increase cache hits and the effective usage you get.
### [GPT-5.5 retired from Codex and ChatGPT](https://modelpeers.com/changes/openai-2026-10-14-gpt-5-5-retired-chatgpt-codex)
At noon PDT (19:00 UTC) on October 14, 2026, GPT-5.5 retired from Codex for ChatGPT sign-in. Replacements are GPT-6.1 Sol on paid plans and GPT-6 Luna on Free and Go. API-key sessions are not affected. Who is affected: 
    Codex and ChatGPT users and scheduled tasks that selected GPT-5.5. Suggested next step: 
    Replace gpt-5.5 with gpt-6.1-sol in defaults, custom agents, scheduled tasks and scripts.
### [Codex makes Auto-review free for all ChatGPT sign-ins](https://modelpeers.com/changes/openai-2026-10-06-openai-codex-plan-change)
Auto-review no longer draws usage from the plan for users signed in through a ChatGPT account. Who is affected: 
    Codex users can run auto-review without spending plan usage. Suggested next step: 
    Enable it in settings > permissions > auto-review.
### [GPT-6.1 Sol in Codex matches Astra at 58.2% on Terminal-Bench 4.0 for about a fifth of the cost](https://modelpeers.com/changes/tbench-2026-10-06-gpt-6-1-sol-terminal-bench-4)
Codex with GPT-6.1 Sol at max effort resolved 58.18% (plus or minus 3.1, 330 trials) for $634.24 total, against $3,267.18 for GPT-6 Astra at the same score. Posted October 6, 2026. Who is affected: 
    Codex users deciding between GPT-6.1 Sol and GPT-6 Astra. Suggested next step: 
    Try GPT-6.1 Sol first for terminal tasks.
## September 2026
### [MarginLab Codex tracker shows GPT-6 Sol pass rates falling while its baseline is still being collected](https://modelpeers.com/changes/marginlab-2026-09-29-codex-gpt-6-sol-baseline)
MarginLab's Codex tracker (GPT-6 Sol at high effort, from September 24, 2026) showed 54% on the latest day (50 tasks), 59% over 7 days (350 tasks) and 79% over 30 days (1,450 tasks). The page marks 1-day (-29.4%) and 7-day (-24.9%) changes as statistically significant but says degradation detection is paused while the new baseline is built. Who is affected: 
    Codex CLI users on GPT-6 Sol at high effort. Suggested next step: 
    Treat the drop as provisional and compare GPT-6.1 Sol on your own tasks.
### [ChatGPT Pro 200 moves to 10X the Plus allowance, and existing plans keep 20X for a bit](https://modelpeers.com/changes/openai-2026-09-29-chatgpt-limits)
OpenAI changed the relative difference between plans to Plus 1X, Pro 100 5X and Pro 200 10X, and reopened Pro 200 to new subscribers. People with an existing plan keep the 20X multiplier for a bit and get additional credits.
Before
Pro 200 = 20X
After
Plus = 1X, Pro 100 = 5X, Pro 200 = 10X Who is affected: 
    New Pro 200 subscribers get 10X the Plus allowance, and existing ones move from 20X once their period ends, while the Plus floor rises. Suggested next step: 
    Check your plan's allowance and credits in your account.
### [GPT-6.1 Sol becomes the default model in the Codex CLI catalog](https://modelpeers.com/changes/openai-2026-09-29-codex-cli-default-gpt-6-1-sol)
Codex CLI 0.159.1 added GPT-6.1 Sol as the default model in the bundled catalog and the Amazon Bedrock Mantle and Runtime catalogs.
After
GPT-6.1 Sol Who is affected: 
    Codex CLI users who have not pinned a model. Suggested next step: 
    Pin a model in your Codex config if you need the previous default.
### [GPT-6.1 Sol arrives in Codex and ChatGPT Work](https://modelpeers.com/changes/openai-2026-09-29-codex-gpt-6-1-sol)
GPT-6.1 Sol rolled out to Codex and ChatGPT Work for Plus, Pro, Business, Enterprise and Edu. Free and Go were not included at launch. Who is affected: 
    Codex and ChatGPT Work users. Suggested next step: 
    Try gpt-6.1-sol for long-running work.
### [New ChatGPT Pro 500 plan at $500 a month](https://modelpeers.com/changes/openai-2026-09-29-pro-500-plan)
OpenAI announced a Pro 500 plan at $500 a month with its highest included usage and Ultrafast access in ChatGPT Work and Codex. Who is affected: 
    Heavy Codex and ChatGPT Work users. Suggested next step: 
    Compare Pro 500 against Pro 200 plus credits.
### [OpenAI fixes an image encoding bug that degraded GPT-6 Sol and Luna image understanding](https://modelpeers.com/changes/openai-2026-09-25-gpt-6-sol-luna-image-encoding-fix)
OpenAI's API changelog says a bug in image encoding degraded image understanding in GPT-6 Sol and GPT-6 Luna, and the fix improves visual tasks in the API and Codex, including computer use. Who is affected: 
    Apps and Codex sessions that sent image inputs or used computer use with GPT-6 Sol or GPT-6 Luna after their September 22 release. Suggested next step: 
    Rerun evaluations and retry workflows that used image inputs with GPT-6 Sol or GPT-6 Luna.
### [GPT-6 Sol and Luna roll out in Codex and ChatGPT Work](https://modelpeers.com/changes/openai-2026-09-22-codex-gpt-6-sol-luna)
GPT-6 Sol and GPT-6 Luna rolled out to Codex and ChatGPT Work for Plus, Pro, Business, Enterprise and Edu at lower token prices than GPT-5.6. Free and Go get Luna in the desktop app. They are not available in ChatGPT Chat. Who is affected: 
    Codex and ChatGPT Work users. Suggested next step: 
    Pick gpt-6-sol or gpt-6-luna. Enterprise admins must enable them.
### [GPT-5.3-Codex-Spark research preview retired](https://modelpeers.com/changes/openai-2026-09-14-codex-spark-retired)
GPT-5.3-Codex-Spark was deprecated on September 14, 2026 and is no longer available in the ChatGPT desktop app, Codex CLI or IDE extension. Who is affected: 
    Codex users and scripts that select gpt-5.3-codex-spark. Suggested next step: 
    Switch to a recommended model. Use Fast mode for speed.
### [GPT-5.5 to retire from ChatGPT, ChatGPT Work and Codex on October 14](https://modelpeers.com/changes/openai-2026-09-14-gpt-5-5-chatgpt-codex-retirement-announced)
OpenAI announced GPT-5.5 would retire from ChatGPT, ChatGPT Work and Codex on all plans on October 14, 2026. The API is not affected. Who is affected: 
    ChatGPT and Codex users and admins who select GPT-5.5. Suggested next step: 
    Update workspace defaults, saved settings, custom agents and scripts that select gpt-5.5.
### [codex mcp-server command removed](https://modelpeers.com/changes/openai-2026-09-05-codex-mcp-server-removed)
The codex mcp-server command and the standalone codex-mcp-server binary were removed after deprecation on August 24, 2026. Connecting to external MCP servers through codex mcp still works. Who is affected: 
    Integrations that launch Codex as an MCP server. Suggested next step: 
    Move integrations to the Codex app server before upgrading Codex.
### [GPT-6 Astra in Codex scores 58.2% on Terminal-Bench 4.0](https://modelpeers.com/changes/tbench-2026-09-03-gpt-6-astra-terminal-bench-4)
Codex with GPT-6 Astra at max effort resolved 58.18% (plus or minus 2.8, 330 trials, $3,267.18 total cost). Xhigh and high scored 57.88% and medium 54.24%.
## August 2026
### [GPT-5.4 and GPT-5.4 mini retired from Codex](https://modelpeers.com/changes/openai-2026-08-31-codex-gpt-5-4-retired)
gpt-5.4 and gpt-5.4-mini retired from Codex with ChatGPT sign-in on August 31, 2026. The Codex models page now lists gpt-6-sol and gpt-6-luna as replacements. Who is affected: 
    Codex users signed in with ChatGPT. Suggested next step: 
    Replace gpt-5.4 with gpt-6-sol and gpt-5.4-mini with gpt-6-luna.
### [Five-hour usage limit returns for Plus in Codex and ChatGPT Work](https://modelpeers.com/changes/openai-2026-08-24-plus-5h-limit-restored)
OpenAI said the five-hour usage limit returns for Plus subscribers in Codex and ChatGPT Work from August 25, after several weeks with only a weekly cap. Pro $100 and Pro $200 stay without the five-hour limit for now. Who is affected: 
    ChatGPT Plus users who run Codex or Work. Suggested next step: 
    Spread heavy Codex sessions across five-hour windows or buy credits.
### [Premium seats on ChatGPT Business with 5x usage and no five-hour limit](https://modelpeers.com/changes/openai-2026-08-10-business-premium-seats)
ChatGPT Business added premium seats with 5x more usage and no five-hour usage limit. Who is affected: 
    ChatGPT Business workspaces. Suggested next step: 
    Admins: decide which members need premium seats.
## July 2026
### [GPT-5.4 and GPT-5.4 mini leave Codex on August 31](https://modelpeers.com/changes/openai-2026-07-31-codex-gpt-5-4-retirement-announced)
GPT-5.4 and GPT-5.4 mini will no longer be available in Codex for ChatGPT sign-in from August 31, 2026. They stay on the API. Replacements named were GPT-5.6 Terra and GPT-5.6 Luna. Who is affected: 
    Codex users signed in with ChatGPT who use GPT-5.4 or GPT-5.4 mini. Suggested next step: 
    Update workspace defaults, saved settings and scheduled tasks before August 31.
### [Codex moves into the ChatGPT desktop app](https://modelpeers.com/changes/openai-2026-07-09-codex-in-chatgpt-desktop)
Codex became part of the ChatGPT desktop app on macOS and Windows. Existing Codex app users keep their projects and settings. Who is affected: 
    Codex desktop app users. Suggested next step: 
    Update the app. Settings carry over.
### [Codex users report GPT-5.5 reasoning tokens clustering at 516, linked to weaker answers](https://modelpeers.com/changes/hn-2026-07-04-gpt-5-5-codex-reasoning-token-clustering)
A GitHub issue analyzing Codex token metadata from February 1 to June 27, 2026 found gpt-5.5 responses landing disproportionately at exactly 516 reasoning tokens, consistent with a reasoning-budget threshold. The author says it does not prove truncation. The thread drew 372 points and 152 comments. Who is affected: 
    Codex users running gpt-5.5 on complex tasks. Suggested next step: 
    No action needed. GPT-5.5 retired from Codex with ChatGPT sign-in on October 14, 2026.
## June 2026
### [OpenAI fixes Codex bug that burned usage limits too fast](https://modelpeers.com/changes/openai-2026-06-30-codex-usage-drain-fixed)
OpenAI's Codex lead said auto-review and subagents sometimes ran more often than intended or retried too aggressively, draining usage limits. Fixes were deployed and limits were reset for all users. Who is affected: 
    Codex users who hit usage limits early in late June 2026. Suggested next step: 
    No action needed. Limits were reset.
### [OpenAI finds abuse systems wrongly rate-limited some Codex accounts](https://modelpeers.com/changes/openai-2026-06-26-codex-limits-depleting-incident)
OpenAI's status page investigated reports of Codex usage limits depleting faster than expected from June 26 and said some were caused by its abuse and fraud prevention systems incorrectly rate limiting certain accounts. It was resolved June 29, 2026.
### [Codex adds banked rate-limit resets for Plus and Pro](https://modelpeers.com/changes/openai-2026-06-11-codex-reset-banking)
Codex added rate-limit reset banking for Plus and Pro users, with one free reset at launch and more earned through referrals during a promotion.
## May 2026
### [GPT-5.3-Codex and GPT-5.2 deprecated in Codex](https://modelpeers.com/changes/openai-2026-05-26-codex-gpt-5-3-codex-deprecated)
GPT-5.3-Codex and GPT-5.2 are no longer user-selectable in Codex for ChatGPT sign-in. API-key workflows are not affected. Who is affected: 
    Codex users signed in with ChatGPT who used these models. Suggested next step: 
    Switch to GPT-5.5, GPT-5.4 or GPT-5.4 mini.
## April 2026
### [OpenAI models, Codex and Managed Agents on AWS](https://modelpeers.com/changes/openai-2026-04-28-aws-availability)
OpenAI announced its GPT models, Codex and Managed Agents on AWS.
### [GPT-5.5 available in Codex and recommended for most tasks](https://modelpeers.com/changes/openai-2026-04-23-codex-gpt-5-5)
GPT-5.5 became available in Codex as the recommended choice for most Codex tasks once it appears in the model picker. Who is affected: 
    Codex users. Suggested next step: 
    Select gpt-5.5 in Codex.
### [Codex drops GPT-5.2-Codex, GPT-5.1-Codex models and GPT-5 for ChatGPT sign-in](https://modelpeers.com/changes/openai-2026-04-07-codex-older-models-removed)
From April 7 the Codex model picker stopped showing gpt-5.2-codex, gpt-5.1-codex-mini, gpt-5.1-codex-max, gpt-5.1-codex, gpt-5.1 and gpt-5, and they were removed for ChatGPT sign-in on April 14. Who is affected: 
    Codex users signed in with ChatGPT who selected these models. Suggested next step: 
    Switch to gpt-5.4 or another listed model, or use an API key.
### [Codex pricing moves to API token usage instead of per-message](https://modelpeers.com/changes/openai-2026-04-05-codex-rate-card-token-pricing)
OpenAI published a Codex rate card that ties Codex credit usage to API token usage rather than a per-message estimate. The Hacker News thread drew 211 points and 193 comments. The OpenAI help page blocks automated access, so details beyond the headline were not verified. Who is affected: 
    ChatGPT plan users who buy Codex credits. Suggested next step: 
    Check the Codex rate card before buying credits.
### [Codex adds pay-as-you-go pricing for Business and Enterprise](https://modelpeers.com/changes/openai-2026-04-02-codex-pay-as-you-go)
OpenAI added pay-as-you-go Codex pricing for ChatGPT Business and Enterprise.
## October 2025
### [OpenAI publishes its Codex degradation investigation and finds smaller issues, not one large cause](https://modelpeers.com/changes/openai-2025-10-31-codex-degradation-investigation)
After public reports that Codex performed worse around the gpt-5-codex launch on September 15, 2025, the Codex team investigated full time, removed over 60 feature flags, and reported a combination of behavior shifts (such as compaction) and smaller concrete issues rather than one large regression. Who is affected: 
    Codex CLI and cloud users who saw weaker results in September and October 2025. Suggested next step: 
    Update the Codex CLI and start new conversations for targeted tasks instead of relying on repeated compaction.
### [Codex SDK released with Codex general availability](https://modelpeers.com/changes/openai-2025-10-06-codex-sdk-release)
OpenAI released the Codex SDK for TypeScript when Codex became generally available. It lets developers run the same agent that powers the Codex CLI inside their own tools and workflows.
16 incidents are listed on the [OpenAI Codex page](https://modelpeers.com/agents/openai-codex#incidents). Get this changelog in a feed reader with the [RSS feed](https://modelpeers.com/agents/openai-codex/changes/rss.xml).
