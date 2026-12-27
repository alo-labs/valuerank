# New rows since the 2026-12-17 capture — v3.14.0 refresh third-party re-read (2026-12-26)

Last capture compared: `research/2026-12-17-ember-1-1-admission/third-party/` (LiveBench 20261216
31 models, Bug Hunt `436b2f3` 254 runs, VulcanBench v4 board `0227db0a`, Argo-Bench v1.4.3 chunk
`ClNXxhj3.js` 90 rows, AI Coding Daily 75 rows, tbench.ai rendered 4.1/4.0). Values below are copied
from the raw captures in this folder (see `rows.json` per board); no cohort-coverage decision is
made here.

Scope of this file (per brief): every row whose model is **Claude Opus 5.6 (any effort)**,
**Claude Sonnet 5.6 (any effort)**, **Muse Ember 1.1 (high/xhigh/max)**, **GPT-6.3 Astra
(low/medium/persistent)**, plus **every row added since the 2026-12-17 capture** (diff against the
template's `rows.json` files). Target-model rows that already existed on 2026-12-17 are listed once,
marked UNCHANGED, so the file is complete for the four target models; rows added since 2026-12-17
are marked NEW.

## Claude Opus 5.6 (any effort)

| Board | Rows |
|---|---|
| LiveBench 2.0 | **NEW** — one row, site metadata effort **max** (`site-main.js`): `claude-opus-5.6`, release **20261216** only: Long Agentic 80.0, Reasoning 92.1, Coding 88.5, Browser 97.4, Data Analysis 84.9, Research 93.4, Design 83.8, **Overall 87.36**. Added in place to 20261216 since 2026-12-17 (not in 20261106). |
| Bug Hunt Bench | **NEW** — Claude Code, means of 3: **max 64.3** (featured, 2026-12-21), xhigh 58.0 (featured, 2026-12-21), high 52.7 (2026-12-22), medium 51.0 (2026-12-22), low 51.3 (2026-12-22). `fixed` shown; `extras`, repo splits in `bughunt/rows.json`. |
| VulcanBench Frontier v4 | **No Opus 5.6 row.** Board CSV byte-identical to 2026-12-17 (106 rows). |
| Argo-Bench v1.4.3 | **NEW** — four rungs (low/medium/high/xhigh; no max rung on this board): low 62.949, medium 65.3475, high 64.0664, xhigh (Extra high) 68.9048. |
| AI Coding Daily | **NEW** — three rows, Claude Code: (Medium) **91.63** tested 2026-12-22, (High) 91.24 tested 2026-12-22, (Low) 91.12 tested 2026-12-22. No Max/Xhigh row. |
| tbench.ai TB 4.1 | New: Opus 5.6 (max) 70.30, Sonnet 5.6 (max) 69.39, Gemini Helium (xhigh) 60.6 (see `tbench/rows-v41.json`; read by the Orchestrator). |

## Claude Sonnet 5.6 (any effort)

| Board | Rows |
|---|---|
| LiveBench 2.0 | **NEW** — one row, effort **max**: `claude-sonnet-5.6`, release **20261216** only: Long Agentic 75.5, Reasoning 89.2, Coding 88.1, Browser 83.3, Data Analysis 75.7, Research 86.3, Design 84.9, **Overall 82.78**. Added in place to 20261216 since 2026-12-17. |
| Bug Hunt Bench | **NEW** — Claude Code, means of 3: **max 49.0** (featured, 2026-12-22), xhigh 44.0 (featured, 2026-12-22), high 43.7 (2026-12-22), medium 37.3 (2026-12-22), low 38.3 (2026-12-22). |
| VulcanBench Frontier v4 | **No Sonnet 5.6 row.** (Board unchanged.) |
| Argo-Bench v1.4.3 | **NEW** — four rungs: low 49.2176, medium 45.3118, high 49.7658, xhigh (Extra high) 56.5779. |
| AI Coding Daily | **NEW** — three rows, Claude Code: (High) **89.14** tested 2026-12-23, (Medium) 86.35 tested 2026-12-23, (Low) 83.79 tested 2026-12-23. No Max/Xhigh row. |
| tbench.ai TB 4.1 | **NEW** — Claude Code: max 69.39 (dated 2026-12-21; read by the Orchestrator, `tbench/rows-v41.json`). |

## Muse Ember 1.1 (high / xhigh / max only, per brief; other efforts noted where present)

| Board | Rows |
|---|---|
| LiveBench 2.0 | One row, effort **max** (UNCHANGED vs 2026-12-17): `muse-ember-1.1` — release **20261216**: Long Agentic 40.1, Reasoning 90.6, Coding 56.8, Browser 63.7, Data Analysis 80.0, Research 90.9, Design 70.7, **Overall 66.29**. Release 20261106: same except Coding 78.2, Design 70.8, **Overall 69.88**. |
| Bug Hunt Bench | Muse Code / Meta API, dated 2026-12-09 (all UNCHANGED vs 2026-12-17; no new Ember row). Current, not superseded: **max 34.8** (mean of 5), **xhigh 34.0** (mean of 5), **high 34.2** (mean of 5). Superseded same-day means of 3: max 35.3, xhigh 34.7, high 35.3. (medium 26.3 / low 23.3 / minimal 22.0 exist but are outside the brief's high/xhigh/max scope.) |
| VulcanBench Frontier v4 | Five effort columns, Muse Code (all UNCHANGED; CSV byte-identical): **high 85.5916** (best_effort), extra-high 85.4352, max 84.5848 (n=22), low 84.5303, medium 81.5503 (n=22). |
| Argo-Bench v1.4.3 | Four rungs (UNCHANGED): low 30.1993, medium 31.6722, high 33.2596, **xhigh (Extra high) 38.0377**. No max rung on this board. |
| AI Coding Daily | One row: **Muse Ember 1.1 (Max)**, OpenCode — UNCHANGED key, but **re-scored**: total **83.04** (was 80.84), tested 2026-12-17 (was 2026-12-09); laravel 8.45, react 9, python 13.8, speed 19.24, bug 15.8, edge 16.75, penalty 0 (fields under the 2026-12-27 column order; see README). No other Ember 1.1 effort row. |
| tbench.ai TB 4.1 | UNCHANGED — Muse Code: xhigh 47.27 (`tbench/rows-v41.json`). |

## GPT-6.3 Astra (low / medium / persistent only, per brief)

| Board | Rows |
|---|---|
| LiveBench 2.0 | One row, site metadata effort **max** — outside the brief's low/medium/persistent scope, listed for completeness (UNCHANGED): release 20261216 Overall **85.03** (74.4 / 90.1 / 88.6 / 96.6 / 82.9 / 86.8 / 84.8); 20261106 Overall 85.03 (Coding 89.1, Design 84.3). **No low/medium/persistent LiveBench row exists** (one run per model, top effort). |
| Bug Hunt Bench | In-scope rows (UNCHANGED vs 2026-12-17; Codex CLI, means of 3, 2026-12-11): low **50.3**, medium **52.0**. (max 64.7 / xhigh 63.3 / high 59.7 also present but outside scope.) **No persistent-effort row.** |
| VulcanBench Frontier v4 | **No GPT-6.3 Astra row** (unchanged; no low/medium/persistent column to report). |
| Argo-Bench v1.4.3 | In-scope rungs (UNCHANGED): low 44.41, medium 61.7641. (high 65.2159 / xhigh 66.8305 outside scope.) No persistent rung on this board. |
| AI Coding Daily | Three rows, Codex CLI — **all re-scored** (same keys, new totals/dates): (High) **92.85** tested 2026-12-17 (was 89.18 / 2026-12-12, outside scope), (Medium) **92.08** tested 2026-12-17 (was 88.83 / 2026-12-12), (Low) **88.99** tested 2026-12-19 (was 85.96 / 2026-12-13). No Max/Xhigh/Persistent row. |
| tbench.ai TB 4.1 | No low/medium/persistent row; board has max 68.18 (`tbench/rows-v41.json`). |

## Every other row added since the 2026-12-17 capture

- **LiveBench 20261216 (31 → 37 models; edited in place, no row removed/edited):** the Opus 5.6 and
  Sonnet 5.6 rows above, plus `gemini-helium` (Gemini Helium, xhigh; Overall 80.92 — LongAg 72.0,
  Rsn 90.2, Cod 73.8, Brw 96.1, Dat 81.9, Res 91.4, Des 76.0), `mistral-5-flash` (Mistral 5 Flash
  (Preview), max; Overall 69.97), `mistral-5-nano` (Mistral 5 Nano (Preview), max; Overall 64.55)
  and `muse-glimmer-1.5` (Muse Glimmer 1.5, xhigh; Overall 61.18). Releases 20261014 / 20261025 /
  20261106: no added/removed/changed model. `notes-20261216.json` gained a refusal-fallback entry
  for Opus 5.6 / Sonnet 5.6 (2 tasks each).
- **Bug Hunt (254 → 278 runs; 24 new ids, 0 removed, no same-id `fixed` changed):** Opus 5.6 ×5 and
  Sonnet 5.6 ×5 above, plus Gemini Helium ×4 (Antigravity CLI, means of 3, 2026-12-20: xhigh 45.0
  featured, high 43.3 featured, medium 25.7, low 9.0), Mistral 5 Flash ×3 (Mistral Vibe CLI 3.2.9,
  means of 3, 2026-12-24: max 49.0 featured, high 45.0 featured, low 42.0), Mistral 5 Nano ×3
  (Mistral Vibe CLI 3.2.9, 2026-12-24/25: max 44.3 featured mean of 3, high 42.0 mean of 5, low 36.0
  mean of 3), Muse Glimmer 1.0 (4.3, mean of 3, 2026-12-21) and Muse Glimmer 1.5 4-bit (18.3, mean
  of 3, 2026-12-21), Qwen4-35B-A3B xhigh on Alibaba API (19.0, mean of 3, 2026-12-21) and its 4-bit
  OpenRouter/DeepInfra variant (15.0, mean of 3, 2026-12-21). `harnessComparisonRuns` 14 → 23
  (9 new Mistral 5 Flash/Nano comparison ids; none removed).
- **VulcanBench v4:** **nothing added** — CSV byte-identical to 2026-12-17 (106 rows); repo HEAD
  moved `0227db0a` → `9dcdd8e6` but the board file did not change. (`leaderboard-v5.html` 404s at
  the new HEAD; saved with headers.)
- **Argo-Bench (27 → 29 models, 90 → 98 rows):** exactly the 8 new rungs above (Opus 5.6 ×4 +
  Sonnet 5.6 ×4). No existing rung changed (score/solved/cost equality on all 90 prior rungs).
  Data chunk `ClNXxhj3.js` → `B622PqOf.js`; source path now `…/export-preprint-29/…`.
- **AI Coding Daily (75 → 87 all-rows rows; 80 in the default render):** 14 new (model,harness)
  keys — Opus 5.6 ×3 and Sonnet 5.6 ×3 above, plus Gemini 4 Helium (Xhigh) 82.88 / (High) 80.13 /
  (Medium) 78.82 Antigravity (tested 2026-12-20/21/23), Kimi K3.2-Flash (Max) 81.24 / (High) 78.96
  OpenCode (2026-12-23/24), Mistral 5 Flash (Max) 83.08 / (High) 81.76 OpenCode (2026-12-19/20) and
  Mistral 5 Nano (Max) 74.46 OpenCode (2026-12-19). 2 keys left the board:
  DeepSeek-V4.1-Flash-1214 (Max) on DeepSeek Harness and on OpenCode Go. **Every continuing row was
  re-scored** (0 of 73 continuing keys unchanged in total+tested) and the project columns were
  reordered (Python/Improve-Speed now precede Bug Fixing) — see README before diffing field-by-field.
  Board header: "Last update: December 26th, 2026".
- **tbench.ai:** not read (needs browser, Orchestrator does it) — no new-row claim can be made here.

## Bug Hunt date check

Newest Bug Hunt row date is **2026-12-25** (Mistral 5 Nano); `meta.updated` is **2026-12-25**; HEAD
commit `f74fd0b` is dated 2026-12-25T03:10:44+01:00. All source dates above are on or before the
2026-12-26 read instant.
