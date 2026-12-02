---
title: 'Tenriffa: Codex quota vs 761 Sol calls on Plus (OpenAI community 1422616)'
id: tenriffa-codex-quota-vs-761-sol-calls-on-plus-openai-community-1422616
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:15:43.816933Z'
updated: '2026-12-02T16:36:00.750493Z'
source: https://community.openai.com/t/1422616
status: review
type: note
content_type: forum
deprecated: false
summary: 'Provenance: archive file community.openai.comt1422616.json0a3e362758d4.raw;
  fetched 2026-12-02T15:14:05Z; sha256 0a3e...'
---

Provenance: archive file community.openai.com_t_1422616.json__0a3e362758d4.raw; fetched 2026-12-02T15:14:05Z; sha256 0a3e362758d4258c8657db61a48f268815a8f4ebcf1bc541aba5ce9eac339618 (427550 bytes). Reliability: first-person end-user forum post (OpenAI Developer Community, Discourse), user-measured from local Codex JSONL logs vs official usage dashboard.

Thread: "Codex quota consumption since Nov 26: a documented analysis of 761 model calls on Plus" https://community.openai.com/t/1422616 . Author handle: Tenriffa.

## Post 1 (2026-11-29T14:41:01Z) https://community.openai.com/t/1422616/1
Verbatim: "ChatGPT Plus / Codex Desktop on macOS / Local execution / GPT-6.2 / Medium reasoning effort / Standard speed, not Fast"
"Between November 28, 08:12 UTC and November 29, 10:20 UTC, the session logs recorded: 761 model usage records; 180.73 million processed tokens; 178.36 million cached input tokens; 2.02 million uncached input tokens; Approximately 342,000 output tokens; 664 custom tool calls and 24 function calls; Two automatic context compactions. The median input context per model call was approximately 238,000 tokens."
"Official usage dashboard: November 28, 07:32-12:32 UTC: 100.5%; November 28, 12:38-17:38 UTC: 98.2%. A third five-hour allowance was exhausted the following morning."
"An exploratory analysis ... suggests approximately 28% higher relative quota consumption after applying estimated token-type weights. This is not proof of a billing error."

## Post 3 (2026-11-29T15:19:44Z) https://community.openai.com/t/1422616/3
"All 761 model usage records in the TV launcher case study were from GPT-6.2 Sol, with medium reasoning effort and Standard speed. No Astra usage was involved in this case study."

Caveat for use: the token totals span 2026-11-28 08:12 UTC to 2026-11-29 10:20 UTC (~26 h, three five-hour windows), while only two window percentages are quoted; tokens are not apportioned per window by the author. Plan tier Plus, model GPT-6.2 Sol (clarified post 3), entrypoint Codex Desktop macOS local.

## Post 9 (2026-12-01T16:01Z) https://community.openai.com/t/1422616/9
GPT-6.2 Sol High, two parallel agent sessions: "Five-hour allowance: 53% remaining. Weekly allowance: 86% remaining." (tier not stated in that post; HTTP 429 incident; no token figures.)

## Post 15 (2026-12-01T21:55Z) https://community.openai.com/t/1422616/15
Table (Plus per thread; one-run observations, percentage points, no tokens): Astra High 1:07, 6 decisions, 10 pp 5h, ~2 pp weekly; Sol High 11:01, 50 decisions, 12 pp 5h, 2 pp weekly; Astra Ultra 1:57, 10 decisions, 4 pp 5h, no visible weekly change.

## Post 16 (2026-12-02T10:31Z) https://community.openai.com/t/1422616/16
"four sequential tests on my Plus account": GPT-6.2 Sol Medium 9 decisions, 1 pp 5h, 0 pp weekly; Sol High 18 decisions, 1 pp, 0 pp; Astra High 5 decisions, 4 pp 5h, 1 pp weekly, rate limited; Astra Ultra 0 decisions, 0 pp, immediately rate limited. "Consumption is measured in percentage points (pp) from the displayed, rounded quota indicators." No token counts.

## Post 14 (yai, 2026-12-01T17:11Z) https://community.openai.com/t/1422616/14
"6.2-Sol-High to build an app with instructions. Yes it was the 5-hours. I believe it used around 15-20% of the weekly." (tier not stated; no tokens: ineligible.)
