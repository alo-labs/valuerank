---
title: 'GitHub antigravity-cli #2086 comments ferghost1 and mkask-dev Ultra 20x'
id: gh-issue-2086-comments-ultra20x
tags:
- google-plan-allowances-575231
source: https://github.com/google-antigravity/antigravity-cli/issues/2086
status: draft
type: note
tier: practitioner
content_type: article
deprecated: false
summary: 'Imported stage-4 gap-fill from stage1 archive (Meta route); raw bytes stay in stage1/archive.'
---

# GitHub antigravity-cli #2086 comments ferghost1 and mkask-dev Ultra 20x

Source: https://github.com/google-antigravity/antigravity-cli/issues/2086 (imported from gh-issue-2086-comments-api.json; see stage1/MANIFEST.tsv for raw SHA-256)

--- by ferghost1 at 2026-12-01T08:17:08Z: Confirming exact reproduction on **Linux (`agy 1.5.20`, Google AI Ultra 20x consumer plan)** for `GEMINI MODELS`, measured cleanly from a simultaneous Weekly + 5-Hour reset (`T+0`):

| Checkpoint | Weekly Remaining (Used) | 5-Hour Remaining (Used) | Weekly ÷ 5-Hour Ratio |
| --- | --- | --- | ---: |
| `T+1h 13m` | `97.73%` (`2.27%` used, `6d 22h 47m` left) | `96.28%` (`3.72%` used, `3h 47m` left) | **1.639x** (1 full 5h = 61.0% weekly) |
| `T+1h 55m` | `95.63%` (`4.37%` used, `6d 22h 5m` left) | `93.87%` (`6.13%` used, `3h 5m` left) | **1.403x** (1 full 5h = 71.3% weekly) |
| Delta (`+42m`) | `+2.10%` | `+2.41%` | **1.148x** |

**Aggregated local `PLANNER_RESPONSE` totals (`T+0` → `T+1h 55m`):**

| Model | Calls | Uncached Input | Cache Read | Output | Cache Hit |
| --- | ---: | ---: | ---: | ---: | ---: |
| `gemini-4-neon-high` | 172 | 1,784,720 | 19,511,348 | 225,255 | 91.6% |
| `gemini-4-neon-xhigh` | 18 | 224,121 | 803,834 | 60,291 | 78.2% |
| **Total** | **190** | **2,008,841** | **20,315,182** | **285,546** | **91.0%** |

At `T+1h 13m`, the ratio (`3.72% / 2.27% = 1.639x`) matched OP's (`3.92% / 2.39% = 1.640x`) to two decimal places even though Ultra 20x scales the absolute token pool ~12x larger. Over the next 42 minutes, the ratio tightened even further (`1.403x` cumulative), meaning fewer than 2 full 5-hour windows exhaust the entire 7-day weekly cap.

**Verdict:** This strongly confirms a global backend Weekly-to-5-Hour quota sizing bug/misconfiguration for `GEMINI MODELS` (not an account-specific artifact). On a $199.99/mo Ultra 20x tier, having a single 5-hour window consume 61%–71% of the 7-day cap defeats the purpose of 5-hour rolling refreshes. Please audit the Weekly quota multiplier for `GEMINI MODELS` and publish transparent quota expectations.

Screenshots (`T+1h 13m` and `T+1h 55m`):

<img width="1766" height="527" alt="usage_t1" src="https://github.com/user-attachments/assets/87e54e8c-f614-4322-9f37-f6368abddcdc" />
<img width="1632" height="464" alt="usage_t2" src="https://github.com/user-attachments/assets/9755850c-3f0b-4c57-b73f-abb9578c2a01" />
--- by mkask-dev at 2026-12-02T18:34:29Z: Seeing the exact same post-Dec 1 shift on **Google AI Ultra (20x, €219.99 / $249.99/mo)** when auditing local `agy` (`1.5.22` on Linux) `transcript.jsonl` logs across clean single-week (168h) windows on `gemini-4-carbon-high` + `gemini-4-hydrogen-high` at the same ~93.8% prompt cache hit rate:

| Window (single 168h reset cycle) | Turns | Total Input (Cached + Fresh) | Uncached Input | Output + Thinking Tokens | Weekly Bar Consumed |
| --- | ---: | ---: | ---: | ---: | ---: |
| **Pre-Dec 1** (late Nov full 7d cycle) | ~1,150–1,450 | ~2.7B – 3.0B | ~195M | **~40M – 49M** | 100% over 6–7 days |
| **Post-Dec 1** (Dec 1–2 window) | ~550 | ~1.6B | ~100M | **~19M – 20M** | **>90% in ~36 hours** |

At nearly identical prompt sizes (~160 KB) and cache hit rates (~93–94%), the 7-day `GEMINI MODELS` weekly bar is now burning ~2.5x–3x faster per token than before the Dec 1 reset. A single 5-hour window eats ~60%–70% of the entire 7-day weekly allowance, and the `Claude and GPT models` fallback pool burned ~70% of its weekly bar in roughly a dozen normal coding turns on `claude-opus-5-5-high`.

Why does Google do this to paying customers? People trust their AI, pay real money for it, build their entire business and daily work around it, and get used to relying on it. Then overnight, with zero warning, they pull the plug and cut everything off. That kind of careless negligence is infuriating and leaves zero clarity on what you can count on tomorrow. Is Google seriously short on cash? Over €200 a month (€219.99) from one person just to use their machine is serious money for a regular person. Getting people hooked and tied to your AI, then choking off their supply just to squeeze out even more profit, leads to pretty dark conclusions about a company. I deliberately left every other AI provider because Gemini 4 Carbon suited me in every single way — and now I'm forced to give it up simply because someone still doesn't have enough money and started getting greedy.
