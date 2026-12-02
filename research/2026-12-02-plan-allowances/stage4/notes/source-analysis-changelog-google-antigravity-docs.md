---
title: Source Analysis — Changelog Google Antigravity Docs
id: source-analysis-changelog-google-antigravity-docs
tags:
- plan-allowance-model-evidence-e73309
- source-analysis
created: '2026-12-02T15:23:36.932872Z'
updated: '2026-12-02T16:36:00.930853Z'
status: review
type: source-analysis
deprecated: false
summary: Antigravity changelog 2026-11-05..12-02 has no numeric quota/price/credit
  changes; no Dec-1 3x weekly quota entry; no 4x custom-agent billing/revert entry;
  Neon 11-18 on Ultra/Pro/Enterprise; agy 1.5.22 (12-02) adds agy usage + fixes under-counted
  child-agent totals
---

# Source Analysis — Changelog | Google Antigravity Docs

**Original source:** [[changelog-google-antigravity-docs]]
**Source type:** other (vendor changelog, crawler-rendered HTML-to-markdown; sections App, CLI/agy, IDE Extensions, SDK, Antigravity IDE)
**Source word count:** 101,400 (wc -w of the note file; about 5,150 lines)
**Your judgment:** Negative/boundary evidence for Part A. In the 2026-11-05 to 2026-12-02 window the changelog states no numeric quota, plan price, credit or weekly/5-hour allowance, and no plan-allowance cut or raise. Its value is model-availability-by-plan dates, quota-UX and metering-adjacent changes, and an audited absence for three claims (the "tripled weekly quotas" claim, the 4x custom-agent billing issue and its revert, and cache-hit accounting changes).

*Suggested by [[changelog-google-antigravity-docs]] — source analyst's digest of the full source body*

**Byte-backing caveat.** The archived raw of antigravity.google/changelog is a 3.7 KB JS shell. This note body is crawl4ai-rendered text (fetch_provider crawl4ai, fetched 2026-12-02T15:12Z), so it is NOT byte-backed. The rendered page says it came from `https://antigravity.google/docs/changelog` and offers a Markdown copy at `https://antigravity.google/docs/changelog.md`. Cite the note as a rendered copy, not as raw bytes. The page header says "New versions roll out gradually and may take a few days to reach all users."

**Coverage statement.** I read in full: the App section (2026-11-03 back to 2026-09-02 and part of Jun-Aug), the CLI section (2026-12-02 back to 2026-09-23; v1.5.0 to v1.5.22), the VS Code extension subsection (Nov 2, 9, 16 plus the Nov 10/12/18 launch cards, then back to Sep 29), the SDK top entries (2026-11-16 v0.1.24, 2026-10-26 v0.1.23), and the Antigravity IDE section top (Nov 12, 16, 19 plus launch cards). I only probed the headers of the Visual Studio, JetBrains, Zed, Xcode and Eclipse subsections. Their tops show only model-launch cards for Nov, with no dated Nov changelog entries seen. Older CLI entries before 2026-09-23 and older App entries before 2026-07-28 were not read, apart from scattered probes. A grep was not possible because Bash was denied mid-task, so a stray quota line in an unread part is possible but unlikely for the focus window.

## Thesis / Central claim
The changelog is a vendor release log, not a plan-terms document. For 2026-11-05 to 2026-12-02 it records model launches (Gemini 4 Carbon 11-10, Hydrogen 11-12, Neon 11-18), a plan-gated Neon rollout, and several quota-display and error-handling tweaks. It never publishes a numerator (dollars, tokens, credits, % per window), a plan price, or a multiplier. Any quantitative claim about plan-allowance changes (a tripling of weekly quotas, a 4x custom-agent billing rate and its revert) must come from other sources. The changelog neither confirms nor contradicts them.

## Methodology / Basis of claims
Vendor-authored dated release notes, grouped by surface (App, CLI "agy" with version numbers, IDE extensions, SDK). Entries are first-party and verbatim, but the log is selective: quota policy changes are not necessarily announced here. The CLI headers give version numbers (1.5.0 on 11-04 through 1.5.22 on 12-02). App entries carry no version number in the rendered text.

## Key findings / Claims (with specific numbers where present)

Classification key: cuts / raises / unchanged / unclassifiable, with the stated factor. "Unclassifiable" here means the entry gives no allowance number.

### A. In-window entries (2026-11-05 to 2026-12-02) touching plan, quota or model access

1. **2026-11-18, Model launch card, all sections (App, CLI, IDE extensions, SDK/IDE tabs).** Gemini 4 Neon: "Gemini 4 Neon is now available on Google AI Ultra, Google AI Pro, and Gemini Enterprise, and it's the default model if you haven't chosen one, with four thinking levels and Orchestrator (Neon) for planning with Gemini 4 Neon and implementing with Gemini 4 Hydrogen." Class: model-availability change. It adds a model to Pro and Ultra. Allowance effect: unclassifiable, with no factor. It also makes Neon the default for users who have not chosen a model, which may shift consumption. The page says nothing about quota.
2. **2026-11-20, App (Gemini 4 Neon, MCP Apps release).** "Gemini 4 Neon and Orchestrator (Neon) are now available for eligible paid consumer plans, and Gemini 4 Neon is available with Gemini API keys and Application Default Credentials. Enterprise and Application Default Credentials accounts also now support the Orchestrator." Class: model availability scoped to "eligible paid consumer plans". The tiers are not named, and this is narrower and later than the 11-18 card. Allowance effect: unclassifiable. The same release adds a "Thinking effort header with a tooltip explaining latency and quota tradeoffs" to the effort submenu. It is a quota-tradeoff hint with no numbers, and it contrasts with the brief's "allowances are effort-invariant" premise.
3. **2026-11-19, CLI 1.5.13 and 1.5.12.** Neon (Low, Medium, High, XHigh) added to `/model` for ADC / enterprise gateway (1.5.13) and `GEMINI_API_KEY` (1.5.12). These are API-key and ADC paths, not plan routes. Class: unclassifiable and off-plan.
4. **2026-11-19, CLI 1.5.13 fix.** "Fixed agents starting a swarm on their own when you hadn't typed `/swarm`, which can use far more of your quota than a single agent; the swarm skill is no longer offered to the agent." Class: metering-adjacent. It reduces unintended quota burn with no factor stated.
5. **2026-11-10, CLI 1.5.5.** Swarms preview: "`/swarm` is labeled `(Preview & Quota Heavy)` in the `/` menu because every worker is a separate agent that uses your quota"; workers "pause instead of retrying when their model runs out of quota". Class: unclassifiable, with a qualitative warning only. Carbon is added via ADC at the same time ("Gemini 4 Carbon (Low, Medium, and High)").
6. **2026-11-10, Model launch card.** "Gemini 4 Carbon is our strongest model for long-horizon software engineering, knowledge work, scientific discovery, and cybersecurity." No plan list is given on the card. This is the Carbon launch date in the Antigravity changelog. The brief's "Ultra since 2026-11-10" is not stated on this card. Not found.
7. **2026-11-12/13, Hydrogen launch and 11-13 CLI 1.5.8 / App 11-13.** Hydrogen "alongside Orchestrator for dynamic multi-model planning and execution with Gemini 4 Carbon". CLI 1.5.8 lists Carbon (Low, Medium, High) under `GEMINI_API_KEY`. App 11-11 and 11-13 add Carbon and Hydrogen "when you sign in with Google Cloud application default credentials". Class: API/ADC only.
8. **2026-11-17, CLI 1.5.10.** Orchestrator added for Gemini Enterprise and ADC: "it plans with Gemini 4 Carbon (High) and hands the plan's execution to Gemini 4 Hydrogen (High)". Same release, on rate limits: "when the model API asks the CLI to wait before retrying, the CLI now waits and retries for delays of up to 4 minutes instead of stopping the turn when the delay is longer than 30 seconds, so per-minute rate and capacity limits no longer end your turn, while spend-cap, prepaid-balance, and weekly quota errors now stop the turn right away." Class: the final clause confirms a weekly quota error class exists (it gives no size). No allowance change. The 4-minute retry window reverses the 2026-10-13 App/CLI change ("waits at most 30 seconds between automatic retries instead of up to 4 minutes"), which is a retry-behaviour change, not a limit change.
9. **2026-11-17, CLI 1.5.10.** `/model` "your plan offers more than one Orchestrator planner: the separate `Orchestrator (Carbon)` and `Orchestrator (Argon)` rows are now a single `Orchestrator` row with a `Planner` choice". This indicates that Carbon and Argon planners coexist on some plans. The plans are not named.
10. **2026-11-21, CLI 1.5.14.** "Improved the `Orchestrator` row in `/model` on consumer plans in local sessions so you can pick both its `Planner` and `Executor` models and each one's thinking `Effort`". Same release: "Fixed the status line permanently showing a red `AI: Out of credits` warning when AI credits are enabled and your credit balance is `0`, even while normal model quota is still available; the status line now shows AI credits only when you have a positive balance." This confirms that AI credits are a separate meter from "normal model quota". No numbers.
11. **2026-11-19, CLI 1.5.12.** "Fixed the status line showing a red `AI: Out of credits` when you connect with a `GEMINI_API_KEY` and AI credits are turned on in your settings; API keys don't use AI credits". Class: API keys do not use AI credits (a metering rule, no factor).
12. **2026-11-18, CLI (agy 1.5.11 entry).** Fix: "`/usage`, `/quota`, and `/credits` loading forever or showing an empty quota when you connect with a `GEMINI_API_KEY`, which has no account quota to show; ... points you to the key's usage in AI Studio". Class: usage display, API key has no account quota.
13. **2026-11-23, CLI 1.5.15.** "Changed the default thinking `Effort` for the `Orchestrator` row's `Planner` and `Executor` roles in `/model` to `high` when available ...; previously unset roles and newly selected model families defaulted to the family's highest level, such as `xhigh` or `max`." The App (11-23) says the same: "Default Orchestrator and Executor models in Settings > Models now start at High thinking effort when available instead of the highest available effort level." Class: a default change that plausibly reduces burn per Orchestrator turn. Allowance effect: unclassifiable, with no factor stated.
14. **2026-11-24, CLI 1.5.16.** "Improved model quota tracking during turns lasting a minute or longer by refreshing your quota periodically while the agent streams, so `/usage`, `/quota`, and custom `statusLine` commands stay current before the turn finishes." Class: usage-display only.
15. **2026-11-25, CLI 1.5.17.** `/usage` format: "format quota refresh countdowns of 24 hours or longer in days, hours, and minutes (such as `in 3d 3h 59m` instead of `in 75h 59m`)". This is a display example. It shows that refresh countdowns longer than 24h exist, consistent with a weekly window, but it states no reset period. The `in 75h 59m` and `in 3d 3h 59m` strings are a formatting example, not a measured quota figure. Not a rate.
16. **2026-11-25, CLI 1.5.17 (the entry associated in the brief with the "4x custom-agent billing" issue).** Nothing about custom-agent billing, a 4x rate, or any revert. Its entries cover altscreen mouse selection, the Orchestrator row, background `NotificationTimeoutSeconds`, `/usage` formatting, MCP OAuth, a prepaid-wallet fix and token-expiry fixes. **The 4x issue and the ~11-30 revert are NOT in the changelog.** No CLI entry for 11-30 exists. CLI entries run 11-29 (1.5.20), 12-01 (1.5.21) and 12-02 (1.5.22). Nothing in 1.5.17 to 1.5.22 mentions a billing multiplier, custom agents or subagents billing, or a revert.
17. **2026-11-25, CLI 1.5.17 fix and App 11-27 fix (enterprise only).** CLI: "Fixed turns on Gemini Enterprise accounts with an empty prepaid wallet retrying repeatedly and reporting `You have exhausted your quota on this model.`; the CLI now stops right away and tells you `Your organization's prepaid balance is insufficient. Contact your administrator to add funds.`" App 11-27: "an empty organization prepaid wallet was misreported as a temporary model quota limit". Class: enterprise, not consumer plans, and not an allowance change.
18. **2026-11-26, CLI 1.5.18.** Fix: "the model quota section of the Remote Control browser view's settings spinning forever when quota fails to load; it now shows an empty state or the last known quota". Display fix only.
19. **2026-11-30, App (Model selector upgrade prompts).** "Updated the model selector to group models that are not included in your current plan under an upgrade prompt and show your current plan with an upgrade button in its footer. This appears only on plans that have an upgrade available." And: "Updated the View Usage panel in the model selector to highlight any quota with 20% or less remaining, and to show an upgrade option when a quota is running low on plans that have an upgrade available." Class: UX and upsell. It shows that models are gated by plan in the selector, but it does not say which models sit on which plan. The "20% or less remaining" threshold is a UI highlight threshold, not an allowance.
20. **2026-12-02, CLI 1.5.22.** "Added the `agy usage` subcommand to check account quota from the command line without starting a conversation, matching `agy -p "/usage"` ... with `--output-format` (`text`, `json`, `stream-json`) and `--json`." Same release: "Fixed headless runs and session usage/cost totals missing active `run_workflow` child agents by linking workflow worker conversations to their parent session." Class: usage display, and a bug fix in which session usage/cost totals under-counted `run_workflow` child agents. This is a metering-adjacent bug, but it is about the local usage/cost display, not what the plan bills. Useful for Part B: `agy usage --json` is a new machine-readable quota source from 2026-12-02.
21. **2026-12-01, CLI 1.5.21.** Cache accounting (API-key sessions only): "Fixed direct `GEMINI_API_KEY` sessions summing prompt and cache-read token counts across automatic multi-hop response continuations, which inflated reported context usage and triggered premature auto-compaction." Also "losing prompt-cache reuse after switching models mid-conversation (such as between Gemini and Claude)" for context compaction. Class: cache accounting, API-key context-usage display, and compaction behaviour. It does not change plan billing. The earlier 2026-10-21 entry ("retain tool declarations on summarization requests so the model API reuses its cached prompt prefix") is pre-window.
22. **2026-11-09, App.** Fix: "business and enterprise accounts that reached a usage limit saw personal plan upgrade prompts, and ... accounts with AI credits were told to upgrade instead of being offered AI credit overages." Class: the existence of "AI credit overages" is confirmed as a consumer setting. This is UX only, with no numbers.
23. **2026-11-09, App.** "Remote agents have finished rolling out to Google AI Ultra subscribers and to Google AI Pro subscribers on a paid plan." (The 11-03 note says "starting to roll out to Google AI Ultra and Pro subscribers.") Class: feature access by plan, not model allowance.
24. **2026-11-09, App.** "Voice mode ... available to everyone except business and enterprise accounts." Feature only.
25. **2026-11-17, App.** Fix: "top-tier Google AI plans still showed Upgrade links." This is evidence that a "top-tier" plan exists, but it does not name a tier or a multiplier (5x/20x).
26. **2026-11-02, VS Code extension.** "Updated onboarding billing and license selection copy to present Subscription ... and Choose a Subscription alongside updated pay-as-you-go billing descriptions." Copy only. Pre-window (11-02).

### B. Items asked about that are NOT in the changelog (audited absences)
- The 2026-12-01 "tripled weekly Gemini quotas for paid plans" claim: **not in changelog.** No entry on 12-01 or 12-02 in any section mentions tripling, "3x", weekly quota, or paid-plan limit increases. The Dec 1 CLI entry (1.5.21) is about mouse support in /diff, PostToolUse redaction, sign-in latency, and the cache-read token-count fix. The Dec 2 CLI entry (1.5.22) is `agy usage`. There is no App entry for 12-01 or 12-02 (latest App entry is 11-30).
- Google AI Pro vs Ultra 5x / 20x, $99.99 / $199.99 prices, Gemini 4 Carbon on "paid AI Pro in Antigravity since 2026-11-23": **not found.** The changelog never names Ultra 5x/20x, prices or credit amounts. The only Carbon plan statement is indirect: Orchestrator and Carbon via ADC/Enterprise, and "your plan offers more than one Orchestrator planner" (Carbon and Argon). The 2026-11-23 App entry says nothing about Carbon on Pro. Its only Gemini 4 text is "Updated the official Gemini API Marketplace plugin to v2.8.0 with Gemini 4 Neon usage and migration guidance."
- Argon, Hydrogen, 3.8 Flash plan availability: no plan list. Argon launch card (10-13) is generic. 3.8 Flash is only noted as "Enterprise users can now select ... using ADC" (09-03).
- Weekly or 5-hour refresh, quota reset changes, quota resets: no change entry. Only displays (see items 14, 15, 19, 20).
- Caching and cache-hit accounting for plan billing: not found. Only the API-key display fix (item 21) and the 2026-10-21 prompt-prefix reuse note.
- Plan price changes, credits grants, AI credits amounts: not found.
- Custom-agent billing rate (4x) and its revert: not found (see item 16).

### C. Pre-window baseline (October 2026 and earlier) on quota
- 2026-09-15 App: "Fixed an issue where the quota reset time in the model selector was cut off mid-sentence. It now shows a compact duration." The model selector shows quota reset times.
- 2026-09-09 App: "Adjusted spacing in the model quota panel ..." and "Removed the usage panel from the model selector for Enterprise and Business accounts, which do not have per-model quotas." Per-model quotas exist for consumer plans.
- 2026-09-02 App: `/boost` for "paid users", described as a multi-agent reasoning pass (no cost figure).
- 2026-09-27 CLI: `GEMINI_API_KEY` sessions "stop immediately when the Gemini API reports an exhausted daily quota, a project or billing-account spend cap, or depleted prepaid credits".
- 2026-09-29 CLI: rate-limit retry honours the server delay, and "stops right away ... when the delay is longer than 30 seconds or the quota is a daily or billing cap".
- 2026-10-02 CLI: `/usage` reset times shown in local time; "after your plan quota is used up and your AI credits balance cannot cover them" the CLI says "Your AI credits balance is too low to continue." (This shows a plan quota, then AI credits as overflow.)
- 2026-10-10 CLI: "reaching your individual quota is reported right away instead of being retried."
- 2026-10-12 App: "Fixed an issue where the AI credit overages setting appeared off after a reload".
- 2026-10-13 CLI: retries cap at 30 s ("instead of up to 4 minutes"), which 11-17 reverses to 4 minutes.
- 2026-10-13 launch: Gemini 4 Argon. 2026-10-15 CLI: Claude Opus 5.5 and Sonnet 5.5 via ADC.
- 2026-10-21 CLI: compaction keeps tool declarations so "the model API reuses its cached prompt prefix".
- 2026-10-22 CLI: credit balance refreshed less often while streaming.
- 2026-10-30 CLI: billing choice after Google Cloud sign-in: "Gemini subscription or Pay As You Go".
- 2026-06-11 App: "Quota screen redesign: clearer, unambiguous view into 'used' versus 'remaining' credits in the Models tab". 2026-05-19 App: "Resolved an issue where Google One credits were not being applied or utilized." 2026-05-28: "G1 credit bug fix."

## Load-bearing citations / sources this source depends on
None. It is a primary vendor log. Linked blog posts (not fetched here): `antigravity.google/blog/gemini-4-neon-in-google-antigravity`, `.../gemini-4-carbon-in-google-antigravity`, `.../gemini-4-hydrogen-in-google-antigravity`, `.../gemini-4-argon-in-google-antigravity`. Those blog posts, the Antigravity plans page (the note [[plans-google-antigravity-docs]] cited as the parent lead) and Google AI plans / Gemini app release notes are where plan numerators would appear. The orchestrator should chase them.

## Caveats, limitations, contradictions
- Not byte-backed (JS-shell raw archive; text is a crawler render of docs page). Dates are as rendered. The rendered header says new versions "roll out gradually and may take a few days to reach all users", so a dated entry is not a ship date for every user.
- App entries have no version numbers in the render; the CLI has them. Two 2026-11-09 and two 2026-11-13 App entries exist (distinct releases on the same date). The 11-19 CLI has two entries (1.5.12, 1.5.13). Order is newest-first, but the CLI "1.5.11" entry (dated 11-18) is shown without a version number in its summary.
- Release-note silence is not proof that a quota change did not happen. A provider can change quotas server-side without a client release note. The changelog is also not the plan terms page.
- Enterprise and consumer items are mixed in one stream. Several quota-looking entries (prepaid wallet) are enterprise-only and must not be applied to Pro/Ultra.
- The CLI 1.5.10 note about "weekly quota errors" and the 1.5.17 `in 3d 3h 59m` example hint at a weekly window but never state its length or size. Do not turn them into a figure.
- Brief premise "allowances are effort-invariant" is not supported or contradicted: the 11-20 App tooltip says thinking effort has "latency and quota tradeoffs", which hints at effort-dependent burn. This is a flag to check against provider docs.
- Brief dates (Carbon "Ultra since 2026-11-10", Pro in Antigravity 11-23) are not confirmed by this page.

## Relevance to research_query
Useful as boundary and negative evidence for Part A on the Gemini 4 Neon and Carbon cells (Google AI Pro, Ultra 5x, Ultra 20x). It gives dated first-party anchors for Neon launch on Ultra and Pro (2026-11-18 card; "eligible paid consumer plans" on 2026-11-20), the Carbon launch card (2026-11-10, no plan list), and the 2026-11-30 plan-gated model selector with a 20% low-quota highlight. It contributes no provider-published numerator (no dollars, credits, tokens or % per window) and no price. It does not confirm the 12-01 tripled-weekly-quota claim, the 1.5.17 4x custom-agent billing issue or its ~11-30 revert, or any caching change affecting plan billing. For the contradiction graph, record these as "changelog silent" rather than "contradicted". For Part B, the new `agy usage` (12-02) and `/usage` refresh and countdown fixes tell the investigator where users read the meter (App View Usage panel, `/usage`, `/quota`, `agy -p "/usage"`) and that `--json` output exists. Also note the 1.5.22 under-counting fix for `run_workflow` child agents in usage/cost totals, which is a caution on any user-reported figure from a workflow/swarm session. None of the five brief models other than the Gemini pair appears here (no OpenAI or Meta content).

## Extracted quotes
> Gemini 4 Neon is now available on Google AI Ultra, Google AI Pro, and Gemini Enterprise, and it's the default model if you haven't chosen one, with four thinking levels and Orchestrator (Neon) for planning with Gemini 4 Neon and implementing with Gemini 4 Hydrogen.

Model launch card, 2026-11-18 (App, CLI, IDE sections).

> Gemini 4 Neon and Orchestrator (Neon) are now available for eligible paid consumer plans, and Gemini 4 Neon is available with Gemini API keys and Application Default Credentials.

App, 2026-11-20. Plan scope here is narrower and less specific than the 11-18 card.

> Updated the View Usage panel in the model selector to highlight any quota with 20% or less remaining, and to show an upgrade option when a quota is running low on plans that have an upgrade available.

App, 2026-11-30. UX threshold, not an allowance.

> Improved rate-limit handling: when the model API asks the CLI to wait before retrying, the CLI now waits and retries for delays of up to 4 minutes instead of stopping the turn when the delay is longer than 30 seconds, so per-minute rate and capacity limits no longer end your turn, while spend-cap, prepaid-balance, and weekly quota errors now stop the turn right away.

CLI 1.5.10, 2026-11-17. Confirms that a weekly quota error class exists. It gives no size.

> Fixed the status line permanently showing a red `AI: Out of credits` warning when AI credits are enabled and your credit balance is `0`, even while normal model quota is still available

CLI 1.5.14, 2026-11-21. AI credits are a separate meter from the normal model quota.

> Added the `agy usage` subcommand to check account quota from the command line without starting a conversation, matching `agy -p "/usage"` across terminal, piped, and structured output with `--output-format` (`text`, `json`, `stream-json`) and `--json`.

CLI 1.5.22, 2026-12-02.

> Fixed agents starting a swarm on their own when you hadn't typed `/swarm`, which can use far more of your quota than a single agent

CLI 1.5.13, 2026-11-19. Qualitative quota-burn statement, no factor.
