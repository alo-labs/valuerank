# New rows since the last capture — E2a third-party re-read (2026-12-17)

Last captures compared: `research/2026-12-03-recapture/third-party/` (LiveBench 20261106 pin, Bug Hunt `d13ba73`, AI Coding Daily, tbench.ai 4.1) and `research/2026-12-08-adopt-vulcan-argo/` (VulcanBench v4 board `d507bb1`, Argo-Bench v1.4.3 chunk `4AJZGNwu.js`). Values below are copied from the raw captures in this folder (see `rows.json` per board); no cohort-coverage decision is made here (E2b does that).

## Muse Ember 1.1 (all efforts present per board)

| Board | Rows |
|---|---|
| LiveBench 2.0 | One row, site metadata effort **max** (`site-main.js`): `muse-ember-1.1` — release **20261216**: Long Agentic 40.1, Reasoning 90.6, Coding 56.8, Browser 63.7, Data Analysis 80.0, Research 90.9, Design 70.7, **Overall 66.29**. Release 20261106 (added in place since 2026-12-03): same except Coding 78.2, Design 70.8, **Overall 69.88**. Coding/Design are not comparable across releases (20261216 notes). |
| Bug Hunt Bench | Muse Code / Meta API, dated 2026-12-09. Current (not superseded): **max 34.8** (mean of 5), **xhigh 34.0** (mean of 5), **high 34.2** (mean of 5), medium 26.3, low 23.3, minimal 22.0 (means of 3). Superseded same-day means of 3: max 35.3, xhigh 34.7, high 35.3. `fixed` shown; `extras` in `bughunt/rows.json`. |
| VulcanBench Frontier v4 | Five effort columns, Muse Code, report `swe-v4-muse-ember11-v336.html`: **high 85.5916** (best_effort), extra-high 85.4352, max 84.5848 (n=22), low 84.5303, medium 81.5503 (n=22). Added 2026-12-15 (page text). |
| Argo-Bench v1.4.3 | Four rungs (low/medium/high/xhigh; no max rung on this board): low 30.1993, medium 31.6722, high 33.2596, **xhigh (Extra high) 38.0377**. New since 2026-12-08. |
| AI Coding Daily | One row: **Muse Ember 1.1 (Max)**, OpenCode, tested 2026-12-09, total 80.84 (laravel 8.45, react 9, python 15.8, speed 13.8, edge 16.75, bug 17.08, penalty −0.04). No other Ember 1.1 effort row. (Muse Ember 1.0 (Max) also present, tested 2026-12-06 — a different model.) |
| tbench.ai TB 4.1 | **BLOCKED rendered capture** (see README). Plain-HTTPS flight payload only: Muse Ember 1.1, **xhigh**, Muse Code, accuracy **47.27** ±3.64, date 2026-12-07. Not a substitute for the built-in-browser read. |

## GPT-6.3 Astra (all efforts present per board)

| Board | Rows |
|---|---|
| LiveBench 2.0 | One row, effort **max**: 20261216 Overall **85.03** (74.4 / 90.1 / 88.6 / 96.6 / 82.9 / 86.8 / 84.8). Added in place to 20261106 as well: Overall 85.03 (Coding 89.1, Design 84.3). |
| Bug Hunt Bench | Codex CLI, means of 3, dated 2026-12-11: **max 64.7** (featured), xhigh 63.3 (featured), high 59.7, medium 52.0, low 50.3. All five efforts new since 2026-12-03. |
| VulcanBench Frontier v4 | **No GPT-6.3 Astra row.** (GPT-6.2 Astra rows unchanged since 2026-12-08.) |
| Argo-Bench v1.4.3 | Four rungs, all new: low 44.41, medium 61.7641, high 65.2159, xhigh 66.8305. |
| AI Coding Daily | Three rows, Codex CLI: **High 89.18** (2026-12-12), Medium 88.83 (2026-12-12), Low 85.96 (2026-12-13). No Max/Xhigh row. All new (familyId 24, same as GPT-6.2-Astra rows which remain). |
| tbench.ai TB 4.1 | BLOCKED (payload only): **max**, Codex, accuracy **68.18** ±2.1, date 2026-12-11. |

## DeepSeek V4.1 Flash 1214 (all efforts present per board)

| Board | Rows |
|---|---|
| LiveBench 2.0 | One row, effort **max**, version 1214: 20261216 Overall **70.24** (45.8 / 91.1 / 67.3 / 70.8 / 79.4 / 82.4 / 77.3). Added in place to 20261106: Overall 72.56 (Coding 81.1). |
| Bug Hunt Bench | DeepSeek Harness, means of 3, dated 2026-12-14: **max 49.0** (featured), high 47.3 (featured), low 46.3. No medium/xhigh row. (DeepSeek V4.1 Flash 1017 rows pre-date this capture.) |
| VulcanBench Frontier v4 | **No 1214 row.** The board carries "DeepSeek V4.1 Flash" (no version suffix) low/high/max — unchanged since 2026-12-08; do not read as 1214. |
| Argo-Bench v1.4.3 | **No 1214 row.** Board carries DeepSeek V4.1 Flash 1017 and DeepSeek V4.1 Flash (unsuffixed) — unchanged since 2026-12-08. |
| AI Coding Daily | Four rows: (Max) OpenCode 81.39 tested 2026-12-14; (Max) DeepSeek Harness 79.34 tested 2026-12-15; (Max) OpenCode Go 75.87 tested 2026-12-15; (High) OpenCode 72.56 tested 2026-12-15. All new. |
| tbench.ai TB 4.1 | BLOCKED (payload only): **max**, Claude Code, accuracy **56.97** ±3.61, date 2026-12-14. |

## Every other model whose row is new since the last capture

- **LiveBench 20261216 vs the 2026-12-03 20261106 table:** 5 models added in place to release 20261106 itself — `muse-ember-1.1`, `gpt-6.3-astra`, `deepseek-v4.1-flash-1214`, `minimax-m4` (max; 20261216 Overall: LongAg 50.9, Rsn 85.8, Cod 60.2, Brw 68.5, Dat 78.8, Res 86.8, Des 78.0), `qwen4-35b-a3b` (20261216: 24.7 / 75.8 / 53.1 / 49.9 / 74.2 / 77.5 / 73.2). No existing 20261106 row was edited or removed. The 20261216 release table itself (31 models) is a new release with a harder Coding suite and updated Design scoring; 17 models present in 20261106 are absent from 20261216 (incl. GPT-6.2 Astra, GPT-6.1 Sol, Claude Fable 5.1, Gemini 4 Argon) — listed in README. Whether the Frontier Leaders pin (O211: 20261106) moves is an E2b/E4 decision, not made here.
- **Bug Hunt (24 new run ids vs 2026-12-03):** the Ember 1.1 (9 incl. 3 superseded), GPT-6.3 Astra (5) and DeepSeek 1214 (3) rows above, plus: Ergo 1.0 mean-of-3 dated 2026-12-03 (41), MiniMax M4 max mean-of-3 dated 2026-12-04 (31.3), and GPT-6 Luna re-runs dated 2026-12-08 (xhigh mean-of-5 19, max mean-of-5 18.6, high mean-of-5 8.6, low mean-of-3 4.7, medium mean-of-3 3.7). No same-id `fixed` value changed.
- **VulcanBench v4:** exactly 6 new columns vs 2026-12-08 (100 → 106 rows): Muse Ember 1.1 ×5 (above) + Amazon Ergo (Kiro CLI 3.8.1, default effort). No row removed, no `combined_33` changed.
- **Argo-Bench:** exactly 8 new rungs vs 2026-12-08 (24 → 27 models, 82 → 90 rows): Muse Ember 1.1 ×4 + GPT-6.3 Astra ×4. No existing rung changed (byte-level score equality on all 82 prior rungs).
- **AI Coding Daily (72 → 75 rows):** 14 new (model,harness) keys — DeepSeek 1214 ×4 and GPT-6.3 Astra ×3 and Muse Ember 1.1 above, plus GLM-5.4 (High) OpenCode, Gemini 4 Hydrogen (Xhigh) Antigravity, MiniMax M4 (High) OpenCode, Qwen4 35B-A3B (Xhigh) OpenCode, SubQ Savant 1.4 (High) and (Max) OpenCode. 11 keys left the board (incl. GPT-6-Astra High/Medium, GPT-6.1-Sol High/Low/Medium, SWE-2 (Max)) — see README. Board header: "Last update: December 15th, 2026 (Added Deepseek-v4.1-Flash-1214)".
- **tbench.ai (payload only, BLOCKED):** vs 2026-12-03 (68 rows): 5 new keys — GPT-6.3 Astra max, DeepSeek 1214 max, Muse Ember 1.1 xhigh (above), plus Amazon Ergo 1.0 max (mini-swe-agent) and GLM 5.4 max (Claude Code). No accuracy changed on continuing rows; leaderboard `updated_at` 2026-12-16T20:17:25Z. The `?version=4.0` HTML carries the same 4.1 payload today (SSR is a skeleton; the version switch is client-side) — do not use it as a 4.0 read.

## Bug Hunt O69 check

No Bug Hunt row is dated on or after 2026-12-17. Newest row date is **2026-12-14** (DeepSeek 1214); `meta.updated` is **2026-12-14**; HEAD commit `436b2f3` is dated 2026-12-14T16:32:18+01:00. **O69 does not trigger on this capture.**
