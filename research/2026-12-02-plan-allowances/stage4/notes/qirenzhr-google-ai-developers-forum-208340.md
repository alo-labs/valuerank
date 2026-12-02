---
title: qirenzhr, Google AI Developers Forum 208340
id: qirenzhr-google-ai-developers-forum-208340
tags:
- plan-allowance-model-evidence-e73309
- post-critic-fill
created: '2026-12-02T16:24:37.523451Z'
updated: '2026-12-02T16:36:00.924985Z'
source: https://discuss.ai.google.dev/t/208340
status: review
type: note
content_type: forum
deprecated: false
summary: '> PROVENANCE: built from archived Discourse JSON discuss.ai.google.devt208340.json98ef4d7c2127.raw
  (url https://discu...'
---

> PROVENANCE: built from archived Discourse JSON discuss.ai.google.dev_t_208340.json__98ef4d7c2127.raw (url https://discuss.ai.google.dev/t/208340.json, fetched 2026-12-02T15:14:41Z UTC, sha256 98ef4d7c21271bc8a141a53d5e3b26e185dae140fa229a0a5c2cb215e0a12ff3). Post text verbatim (HTML stripped).

# [Bug][v2.37.0] Forced 30m "idle with background tasks" SYSTEM_MESSAGE wakeup causes 100% cache-miss full-context re-billing loop

## Post 1 — qirenzhr — 2026-12-02T10:12:44.061Z (staff=False)
https://discuss.ai.google.dev/t/bug-v2-37-0-forced-30m-idle-with-background-tasks-system-message-wakeup-causes-100-cache-miss-full-context-re-billing-loop/208340/1

Environment

Product: Google Antigravity Desktop (language_server --override_ide_version 2.37.0)

OS: Linux x86_64

Plan: Google AI Ultra ($200/mo)

Models affected: Gemini 4 Carbon (High), Gemini 4 Neon (High)


Summary
After upgrading to v2.37.0 (on 2026-12-01), Antigravity began injecting a high-priority SYSTEM_MESSAGE every 30 minutes whenever a conversation has a running background run_command task (IsDaemon=false, the default):


[Notice] The conversation has been idle for 30m with background tasks or subagents still running. You can check their status or stop anything that is stuck or no longer needed.


Because 30 minutes exceeds the implicit prefix cache TTL (~19 minutes), every single 30-minute reminder wakes up the LLM with cache_read_tokens = 0, forcing a 100% full-price re-read of the entire conversation context (often 250k–450k tokens), followed by extra tool calls (manage_task / run_command) prompted by the notice text. This silently burns through massive Ultra quota while the user is completely AFK.

Timeline / Regression Evidence (from local transcript.jsonl)

2026-11-15 to 2026-11-30 (pre-v2.37.0): 0 occurrences of this 30m idle notice across all conversations. Long-running background wait/training tasks consumed 0 tokens until they exited.

2026-12-01 03:43 PST: Client auto-updated to v2.37.0.

2026-12-01 05:22 PST – 2026-12-02 00:12 PST (~19 hours): 144 forced wakeups across 5 long-running sessions.


Real log sample (sanitized)
{
  "type": "SYSTEM_MESSAGE",
  "created_at": "2026-12-02T07:59:45Z",
  "content": "[Notice] The conversation has been idle for 30m with background tasks or subagents still running. You can check their status or stop anything that is stuck or no longer needed."
}
{
  "type": "PLANNER_RESPONSE",
  "created_at": "2026-12-02T07:59:45Z",
  "model": "gemini-4-carbon-high",
  "input_tokens": 438297,
  "cache_read_tokens": 0,
  "output_tokens": 367,
  "tool_calls": [{"name": "manage_task"}, {"name": "run_command"}]
}

A single forced idle wakeup on a 438k-token Carbon session costs ~$1.75+ in equivalent API quota (438k * $4/M uncached input + follow-up steps) for zero useful work. Across 5 active sessions left running overnight (8 hours), this mechanism alone silently burns ~$72+ (~$215/day) in equivalent quota—made even more painful after Gemini 4 Carbon’s pricing doubled on Dec 1.

Steps to Reproduce

Open a conversation with substantial context (e.g., 200k–400k tokens).

Run any long-running background command via run_command with default IsDaemon=false (e.g., a multi-hour training/build/eval job or a 0-token wait script) without setting a 30m NotificationTimeoutSeconds.

Leave the conversation idle for >30 minutes.

Observe in transcript.jsonl that the client injects the 30m SYSTEM_MESSAGE every ~30 minutes, waking the model with cache_read_tokens: 0 each time.


Controlled Workaround Comparison (IsDaemon=false vs IsDaemon=true)
We ran a 35-minute controlled test (sleep 2100) using run_command(..., IsDaemon=true):


At t = 30m: 0 idle notices injected (0 tokens burned) (not_fully_idle stays 0).

At t = 35m: When the script exited with code 0, Antigravity still delivered the task-completion message and woke the conversation within 1 second.


This confirms that IsDaemon=false unconditionally forcing periodic 30m LLM wakeups is unnecessary and severely harmful to quota.

Suggested Fixes

Do NOT wake the LLM for idle background-task reminders — surface idle/long-running task warnings as a zero-token local UI banner / desktop notification instead of injecting a SYSTEM_MESSAGE that triggers a paid LLM inference turn.

Respect NotificationTimeoutSeconds: Only send an in-session reminder if the agent/tool call explicitly requested NotificationTimeoutSeconds, and make it one-shot or capped instead of an infinite 30-minute loop.

Add a user setting to disable periodic background-task idle wakeups (or configure the interval / max count).

Never default a periodic wakeup right past the ~19m prompt-cache expiry boundary, as 30 minutes is the worst possible cadence for implicit context caching.

