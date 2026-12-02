---
title: 'kirillshsh, antigravity-cli #1665: Neon and Carbon prompt cache drops to 0,
  burning about 2.5x weekly quota'
id: kirillshsh-antigravity-cli-1665-neon-and-carbon-prompt-cache-drops-to-0-burning
tags:
- plan-allowance-model-evidence-e73309
- post-critic-fill
created: '2026-12-02T16:24:36.957897Z'
updated: '2026-12-02T16:36:00.923169Z'
source: https://github.com/google-antigravity/antigravity-cli/issues/1665
status: review
type: note
content_type: forum
deprecated: false
summary: '> PROVENANCE: issue body extracted verbatim from archived GitHub search-API
  JSON api.github.comsearchissuesqrepogoogl...'
---

> PROVENANCE: issue body extracted verbatim from archived GitHub search-API JSON api.github.com_search_issues_q_repo_google-antigravity_antigravity-cli_is_issue_label_22comp_billing_quota_22_sort_creat__308173a2d2dc.raw (url https://api.github.com/search/issues?q=repo:google-antigravity/antigravity-cli+is:issue+label:%22comp:billing/quota%22&sort=created&order=desc&per_page=50, fetched 2026-12-02T15:20:30Z UTC, sha256 308173a2d2dc96de445fb24d52844a26a40fee9e3c41f1d26e327341882d663a). Comments not included (per-issue API denied by session proxy policy).

# [Bug]: Gemini 4 Neon & Carbon prompt cache drops to 0 after ~25–30s between turns, burning ~2.5x weekly quota

- URL: https://github.com/google-antigravity/antigravity-cli/issues/1665
- Author: kirillshsh
- Created: 2026-11-19T11:58:34Z
- State: open

### Antigravity Version
- **Desktop App:** `2.31.0`
- **CLI:** `agy 1.5.12`
- **OS:** macOS (Apple Silicon / arm64)
- **Models:** `Gemini 4 Neon (XHigh / High)`, `Gemini 4 Carbon (High)` (compared with `Gemini 4 Hydrogen (High)`)

### Related Issues
Related to #1638 (Carbon/Orchestrator missing cache 34–55s apart) and #1533 (intermittent `cachedContentTokenCount=0` drops). This report confirms the same severe ~25–30s cache drop-off also happens on **Gemini 4 Neon** across both Desktop and CLI, with a full gap-vs-hit-rate curve over 2,031 calls.

### Description
In real multi-turn agentic sessions (where thinking on High/XHigh or running commands/tests routinely takes 30–90 seconds), prompt cache hits on **Gemini 4 Neon** and **Gemini 4 Carbon** drop off sharply after ~25–30 seconds between consecutive calls in the same conversation.

When the cache misses, `cached` input drops to `0` and the full 200k–510k context is re-billed as uncached input on every turn. Over ~35 hours (Nov 18–19, 2026), this consumed **44% of the weekly Gemini quota**; with a normal ~5-minute cache TTL (90% hit rate), the exact same workload would have used **~17%** (~2.5x less).

### Measured Data (2,031 Gemini calls across 195 sessions, Nov 18–19, 2026)

#### 1. Cache hit probability by time gap between consecutive calls (same conversation)

| Gap since previous call | Gemini 4 Neon | Gemini 4 Carbon | Gemini 4 Hydrogen (control) |
| --- | --- | --- | --- |
| `< 15s` | **85.2%** (345 / 405) | **70.8%** (75 / 106) | **97.3%** (36 / 37) |
| `15–30s` | **62.9%** (271 / 431) | **37.7%** (46 / 122) | **87.0%** (20 / 23) |
| `30–60s` | **33.6%** (85 / 253) | **21.4%** (25 / 117) | **90.9%** (10 / 11) |
| `1–2 min` | **9.0%** (11 / 122) | **14.3%** (13 / 91) | **50.0%** (3 / 6) |
| `2–5 min` | **4.9%** (2 / 41) | **2.4%** (1 / 41) | 0% (0 / 2) |
| `> 5 min` | **0.0%** (0 / 11) | 23.3% (7 / 30) | 0% (0 / 1) |

Notice that `Gemini 4 Hydrogen` keeps **90.9%** cache hit rate at 30–60s gaps, whereas `Neon` falls to **33.6%** (and **9.0%** at 1–2 min) and `Carbon` falls to **21.4%**.

#### 2. Token & Quota Impact
- **Gemini 4 Neon (XHigh):** 1,168 calls — **47%** had `0` cached tokens (`84.2M` uncached vs `81.1M` cached; 49.0% overall cache share).
- **Gemini 4 Carbon (High):** 576 calls — **71%** had `0` cached tokens (`66.0M` uncached vs `16.8M` cached; 20.3% overall cache share).
- **93.6%** of all uncached input tokens (`157.3M / 168.1M`) came from repeat-turn cache misses.
- **71.7%** of weighted spend happened on `>200k` context calls.
- Concrete examples of consecutive turns with `cached = 0` inside the same append-only session:
  - **Neon XHigh** (~470k–506k context): 8 consecutive turns 33–63s apart (`+33s`, `+44s`, `+63s`, `+49s`, `+53s`, `+56s`, `+46s`, `+63s`), every single one sent 473k–506k uncached tokens with `0` cached tokens.
  - **Carbon High** (~500k context): consecutive turns 45–82s apart repeatedly sent 497k–510k uncached tokens with `0` cached tokens.

### Expected Behavior
Prompt cache for `Gemini 4 Neon` and `Gemini 4 Carbon` should remain warm for at least **5 minutes** across consecutive turns in the same conversation (matching standard agentic tool-execution / XHigh-thinking turn durations) instead of evicting / missing shard routing after ~25–30 seconds.
