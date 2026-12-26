# Verify round 2 — boards (standing leaderboards, arenas, dashboards)

Slice: boards. Round-1 file: `verify-boards.md` (48 verdicts; slice = every inventory `###` entry whose Source lane file(s) includes d1-boards.md or d1-boards-b.md = 48: 42 P1 + 6 P2). This file verdicts every boards-slice entry still lacking a round-1 verdict, P1 first, per `prompts/V1b.md` + `prompts/VERIFY.md`. It does not edit the round-1 file.
Read date (this run): 2026-12-22 re-fetch (fetch script `work/V1b/fetch.py`, saved pages `work/V1b/pages/`, raw READMEs `work/V1b/*-raw.md`, greps `work/V1b/results.json`). Method: `curl -sL`, generic UA `Mozilla/5.0 (generic research fetch)`, 20 s timeout, 1 s pause; GitHub raw READMEs via `raw.githubusercontent.com` where the HTML repo page is a JSON shell; HF/GitHub JSON endpoints where the page is script-rendered. arXiv: no arXiv primary was in this slice's remainder (see scope note below), so no HF-papers-API fetch was needed.
Captures: `captures/` re-checked at end (63 files, `INDEX.txt` unchanged during run); relied on `captures/adv-06.txt` (Martian) and `captures/adv-08.txt` (Snowflake/SnowPR) only where curl is gated — both cited below as "built-in browser capture".

## Scope note (what "boards slice remainder" means here)

Round 1 already verdicted all 48 `d1-boards`-sourced `###` entries. The inventory boards material with **no** round-1 verdict is:

1. **Tier-E short list, `d1-boards-b.md` entries** (not `###` entries, so round 1's `###` sweep missed them): Harness Arena (Ondemand-OSS) and Buffon (Pi-in-Go). Priority 3 by inventory rule (Tier E), checked first below because they are the only `d1`-sourced remainder.
2. **Known-only list** (`## Known items with no lane coverage`, P3, "standing boards" among them): Firment record, AWS sample fork (aarora79), AI Tech Insights Notebook, Product Compass Bug Hunt, YuGiMob pi-edit-benchmark, Stencil Harness Problem, HF harness-adapters post, VulcanBench, Codesota, llm-stats, BenchLM, Epoch AI hub, Argo-Bench. Each is keyed below on URL+owner. The two Composio known-only pages are subsumed under the merged Composio entries (already round-1-verified via verify-vendors and the boards Composio cross-check) and are not re-verdicted.
3. **Standing boards under other lanes with no verdict in any round-1 verify file** (verified here so the boards slice is complete; flagged so synthesis counts each once): Harness Index (harnessindex.dev), HarnessRank (Tier E), OpenCastor (Tier E), MLE-bench leaderboard, Martian Code Review Bench, Greptile benchmarks, AIMultiple RevEval, SelfBench, Kennel Bench, Senko Vibecode, Flutter Bench, SnowPR/Snowflake. Entries already verdicted in round 1 (e.g. in `verify-vendors.md`: Composio Bench) are **not** re-verdicted; one cross-check line is noted where it was fetched.

Verdicts: **CONFIRMED** = two or more listed agents in a results line + headline number on the fetched primary (or its traced JSON/CSV/raw-README endpoint). **CORRECTED** = material old-vs-new difference. **NOT A COMPARISON** = page exists but reports no ≥2-agent harness results (model-only board, single-harness ablation, tool with no published rows, or adjacent non-coding board). **UNREADABLE** = exact fetch error, after checking the JSON endpoint / capture. **DUPLICATE OF** = same primary run already counted elsewhere.

---

## Priority 3 — Tier-E `d1`-sourced entries (round-1 remainder)

### Harness Arena (Ondemand-OSS) — blind pairwise arena platform + live site
- URLs: https://github.com/Ondemand-OSS/harness-arena curl HTTP 200 (283,870 bytes) + raw README HTTP 200 + live https://www.harness-arena.ai/ curl HTTP 200 (1,967-byte shell; bundle `assets/index-CkEmuQ6A.js` HTTP 200). `gh` meta: `"homepage":"https://harness-arena.ai","pushed_at":"2026-10-19T12:56:00Z"`.
- Roster/design lines (raw README + gh description): "Blind, LMSYS-style arena for comparing AI coding agent harnesses (Claude Code, Codex CLI, OpenClaw, Hermes, OnDemand) instead of models. Same task, same model, isolated runs , humans judge blind, results roll up into an Elo leaderboard." ; "every verdict rolls up into a public Elo leaderboard" ; repo tree carries adapters `claude_code.py`, `codex_cli.py`, `hermes_cli.py`, `ondemand.py`, `openclaw_cli.py`, `opencode_cli.py` and `backend/app/routers/leaderboard.py`.
- No results rows on fetched surface: live bundle calls `GET /api/leaderboard` but `https://www.harness-arena.ai/api/leaderboard` → **HTTP 404** (79 bytes) and `/api/stats` → HTTP 404 (API host is not the static site). No Elo score for any harness was readable this fetch. Inventory already records "No published standings retrieved" — stands.
- Tier: A by design (same task, same model), unproven standings. Publisher sells a contestant: **yes** (OnDemand harness, `ondemand.py`, is a contestant run by Ondemand-OSS). Status: new.
- **Verdict: NOT A COMPARISON as published (Tier E platform)** — design/roster CONFIRMED, but no ≥2-agent results line with scores could be read; do not count as a scored board until standings are readable. Confidence high on design, low on any standings.

### Buffon (Pi-in-Go/buffon) — harness-overhead benchmark, no published results yet
- URLs: https://github.com/Pi-in-Go/buffon curl HTTP 200 (310,856 bytes) + raw README HTTP 200 (12,215 bytes).
- Design/status lines (raw README): "Buffon runs Pi and the agents built on or around it, such as PiG and Pi-Bolt, through the same scripted tasks. Every harness talks to the same scripted model, so a number is the cost of the harness itself: start-up, CPU, memory, sessions, extensions, and how many agents fit on one machine." ; "## Results — No result is published yet, so this page shows no number." ; "Buffon's authors also build PiG, and PiG is one of the arms."
- Tier: E (overhead-only design; Tier D when results exist). Publisher sells a contestant: no on inventory wording stands — authors build PiG (a contestant arm) but sell nothing; record the disclosed conflict of interest. Status: new.
- **Verdict: CONFIRMED as Tier-E tool with no published results** (not counted as a scored comparison). Confidence high.

---

## Known-only boards (Priority 3; previously no lane coverage)

### Firment record (MoRiv447/Firment BENCHMARK.md)
- URL: https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md curl HTTP 200 + raw `BENCHMARK.md` (3,123 bytes).
- Results lines (raw): "四家通用编码 Agent 横向评测（19 用例 × 4 agent），统一模型 `deepseek-v4-flash`（thinking=max）" ; table "| **Firment** | **4.95** | | Codex | 4.88 | | opencode | 4.55 | | oh-my-pi | 4.30 |". Same model (deepseek-v4-flash, thinking=max), 19 cases × 4 agents, 1-shot.
- Note: file head marks this 2026-08-07 record as historical ("它是历史记录，不是当前基准") with a separate current `benchmark/` (14 tasks, frozen `r7`) not in this known-only entry — do not merge the two.
- Tier A (same model, different harnesses). Publisher sells a contestant: **yes** (Firment is the top row and the publisher's product). Status: known.
- **Verdict: CONFIRMED** (Priority 3). Numbers match report-final §2 exactly (4.95 / 4.88 / 4.30; opencode 4.55 also on page).

### AWS sample fork — aarora79/agentic-coding-harness-benchmarks
- URLs: https://github.com/aarora79/agentic-coding-harness-benchmarks curl HTTP 200 + raw README (19,446 bytes) + `docs/agentic-coding-swe-comparison-swe3.md` raw (14,754 bytes).
- Harness support line (raw README): "Six harnesses are supported: `claude` (Claude Code), `pi`, `omp` (oh-my-pi), `kiro` (kiro-cli), `codex` (OpenAI Codex, `codex exec --json`) and `strands`". Size/headline (raw README): "On ours, 24 models over 21 tasks: `claude-opus-5` scores highest at **82.83** for **$11.95** a task". Comparison doc head: "under **both harnesses** (Claude Code and pi)" with "For every model run under both harnesses, this compares Claude Code vs pi on each metric."
- Correction vs known-only line: inventory's "Opus 5 OMP 82.83 vs Pi 77.62 etc." — the **82.83** is the omp-harness model score on `/swe3` (24 models × 21 tasks, omp harness), **not** an OMP-vs-Pi pair; "77.62" does not occur in the README (grep: absent) and the harness-delta JSON cited in the doc (`metrics/harness-delta-swe3.json`) returned **404: Not Found** on raw fetch this run, so no Pi-side 77.62 could be re-read. The same-model harness contrast that does exist on the page is Claude Code vs pi per model.
- Tier: B overall (model×harness matrix; A-slices per model under both harnesses). Publisher sells a contestant: no (fork/sample repo; upstream placeholder-model caveat from report-final stands, not re-litigated). Status: known.
- **Verdict: CORRECTED** (Priority 3): old "OMP 82.83 vs Pi 77.62" → new: 82.83 = `claude-opus-5` under omp harness on /swe3 (21 tasks, 24 models); Pi 77.62 not found on fetched README/doc; harness-delta JSON 404. Confidence medium.

### AI Tech Insights Notebook — Benchmarking Agentic Coding Harnesses
- URL: https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/ curl HTTP 200 (13,245 bytes).
- Lines: title "Benchmarking Agentic Coding Harnesses: A Comparative Analysis of Minimalist (Pi) vs. Feature-Rich (Oh My Pi/Codex) Architectures" ; "The same complex coding prompt was executed across three distinct harnesses: Codex , Pi (bare-bones) , and Oh My Pi" ; "utilized the GPT-6 Luna High Level model" ; "four distinct software projects: Two PHP projects. One Dart/Flutter project. One Go project." ; headline: "When the difference in accuracy between 96% (Pi) and 97% (Codex) can be the difference between a successful deployment and a broken build" ; date "October 1, 2026".
- Conflict from report-final §2/§7 ("Failed 1 test in 3 attempts" vs "96% for Pi and 97% for Codex" / "29/29 tests"): neither "Failed 1 test" nor "29/29" occurs in this fetch's page text (greps NOT FOUND) — record as **unresolved conflict**: the 96%/97% line is on the primary; the "29/29" denominator is not. Do not infer N.
- Tier A (same GPT-6 Luna High across Codex/Pi/Oh My Pi). Publisher sells a contestant: no. Status: known.
- **Verdict: CONFIRMED with conflict recorded** (Priority 3): ≥2-agent results line present (Pi 96% vs Codex 97%); denominators for the other quoted figure remain unverifiable on the primary.

### Product Compass Bug Hunt — DeepSeek Harness vs Claude Code (9 harnesses)
- URL: https://productcompass.pm/p/deepseek-harness-vs-claude-code curl HTTP 200 (164,505 bytes, redirects www).
- Headline (page text): "DeepSeek Harness vs Claude Code: Same Model, 89 Runs" ; "DeepSeek V4.1 Flash 1017 at max effort fixed 42.7 of 105 planted bugs per run in DeepSeek Harness and 39.1 in Claude Code, at $1.84 against $1.01 a run. With seven runs each" ; "Pi, a small open-source harness, scored 42.2 for $0.83" ; full Max list: "Max effort: DeepSeek Harness 42.7 ($1.84), Pi 42.2 ($0.83), Claude Code 39.1 ($1.01), OpenCode 37.6 ($0.96)" ; "Last updated: November 29, 2026" ; "DeepSeek V4.1 Flash 1017 on Bug Hunt Bench in nine harnesses, October 17-20, 2026."
- Tier A (same DeepSeek V4.1 Flash 1017 across 9 harnesses incl. Codex CLI, Grok Build CLI, Hermes Agent, Kilo Code at High). Publisher sells a contestant: no as a harness vendor — **flag**: author builds AFK Pilot ("I build AFK Pilot, a free VS Code extension that runs both harnesses side by side"), a harness-adjacent product, disclosed on page; synthesis should note it. Status: known.
- **Verdict: CONFIRMED** (Priority 3). Inventory numbers (Pi 42.2 / Claude Code 39.1, 105 bugs) match verbatim.

### YuGiMob pi-edit-benchmark
- URL: https://github.com/YuGiMob/pi-edit-benchmark curl HTTP 200 + raw README (11,978 bytes).
- Scope lines (raw): "LLM tool-calling benchmark comparing file-editing extensions for [pi-coding-agent]: the built-in `edit` tool, a shell-only `bash` baseline (`builtin-bash`), the hashline family (`pi-hashline-edit-pro`, `pi-hashline-readmap`)" ; "This benchmark measures, with real-LLM tool-calling runs, how well each tool actually does". No "3,060"/"3060" run count and no OMP-vs-Pi agent row occur in the fetched README (greps NOT FOUND); arms are edit extensions inside Pi, not competing coding-agent harnesses.
- Tier F-like (component ablation inside one harness, Pi). Publisher sells a contestant: no. Status: known.
- **Verdict: NOT A COMPARISON** (Priority 3, as harness comparison): confirmed as a Pi edit-tool ablation; the report-final "3,060 runs, no OMP row" denominator could not be re-read on the fetched README — record, do not infer.

### Stencil Harness Problem (OMP edit formats) + nwyin/edit-bench
- URL: https://stencil.so/blog/the-harness-problem curl HTTP 200 (65,251 bytes).
- Lines: "Pass rate per model per edit format · 3 runs × 180 tasks, fresh session each · hashline beats patch in 14/16 models" ; "largest gain GPT-5.1 Codex Mini, 60.0% → 77.5%". Arms are edit formats (patch/replace/hashline) across 16 models — a component (edit-tool) comparison, not agent-vs-agent.
- Tier F-adjacent. Publisher sells a contestant: no. Status: known.
- **Verdict: NOT A COMPARISON** (Priority 3, as harness comparison): 180-task edit-format result CONFIRMED on primary; keep as Tier-F note only, per report-final.

### HF harness-adapters post (OMP ± adapter) — Thinking Machines / HF blog
- URL: https://huggingface.co/blog/harness-adapters-for-all curl HTTP 200 (332,927 bytes).
- Headline line (page text, verbatim): "Under a 32k token budget, the Oh My Pi adapter looks much stronger than base xhigh (59% versus 41% on Terminal-Bench 2.1, and 48% versus 5% on SWE-bench Pro)." Context: "avg@3 on ~90 Terminal-Bench 2.1 and ~40 SWE-bench Pro hard tasks". Contrast is adapter-on vs adapter-off inside Pi/OMP (one harness family), not harness-vs-harness.
- Tier F-adjacent. Publisher sells a contestant: no (HF hosts; adapter is the subject, not a ranked vendor product). Status: known.
- **Verdict: NOT A COMPARISON** (Priority 3, as cross-harness comparison): 59/41 and 48/5 CONFIRMED verbatim; count only as within-harness ablation, exactly as report-final does ("not counted as test").

### VulcanBench (vulcanbench.com) — known-negative board, now readable in full
- URL: https://vulcanbench.com/leaderboard.html curl HTTP 200 (86,139 bytes); board data is inline `window.VB_V4` JSON in the HTML (106 columns parsed this fetch).
- Size lines (page text): "Updated 2026-12-15 · 23 tasks · 23 models · 106 model×effort columns · 2399 runs · v4 suite" ; "23 models, 106 model&times;effort columns, 2,399 runs."
- Harness counter (my count over the 106 `VB_V4.columns[].harness` values): **Codex 54, Claude Code 25, Muse Code 10, Mirror CLI 0.1.1: 5, Cursor: 4, Antigravity: 4, DeepSeek Harness 0.2.1-rc.2: 3, Kiro CLI 3.8.1: 1** — matches report-final §7 exactly. Top column: `"model":"Fable 5.2","harness":"Claude Code",...,"combined":93.84597998088867,...,"passed":23,"passed_of":23` (23/23 tasks).
- Tier B (model×effort columns across 8 harnesses; harness is a real column, unlike a model-only board). Publisher sells a contestant: no. Status: known (known-negative for Pi/OMP — neither appears in the counter above, re-confirmed).
- **Verdict: CONFIRMED** (Priority 3): it *is* a multi-harness board; the known-negative is specifically "no Pi/OMP rows", which stands.

### Codesota eval-cards — Terminal-Bench 4.0 (model-score registry)
- URL: https://www.codesota.com/benchmarks/eval-cards/terminal-bench-4-0 curl HTTP 200 (93,060 bytes).
- Lines (page text): "Terminal-Bench 4.0 — reported model scores" ; "24 model identifiers · 24 scores from Papers with Code via Eval Cards. These are external reports, not independent CodeSOTA measurements." No "harness" field occurs in the fetched page text (grep NOT FOUND). Rows are models, not agent systems.
- Tier: model board (out of harness scope). Publisher sells a contestant: no. Status: known.
- **Verdict: NOT A COMPARISON** (Priority 3): confirmed as a reported-model-scores registry with no harness dimension on the fetched page.

### llm-stats leaderboard (llm-stats.com)
- URL: https://llm-stats.com/leaderboards/llm-leaderboard curl HTTP 200 (854,364 bytes).
- Page title/description: "LLM Leaderboard 2026: Compare 300+ Top AI Models by Intelligence, Speed & Price". Rows are models (Claude/GPT/etc. in page data); no harness/agent column naming two coding harnesses in a results line was present in the fetched text.
- Tier: model board (out of scope). Publisher sells a contestant: no. Status: known-known-negative.
- **Verdict: NOT A COMPARISON** (Priority 3): model leaderboard confirmed; no harness comparison on primary.

### BenchLM (benchlm.ai)
- URL: https://benchlm.ai/ curl HTTP 200 (606,659 bytes).
- Structured-data line: `"name":"BenchLM LLM Leaderboard","description":"Benchmark scores, API pricing, context windows, and runtime metrics for 1098 AI language models across 886 benchmarks` ; title "LLM Leaderboard & AI Model Benchmarks — Dec 2026". This is the model-aggregator mirror noted in the Artificial Analysis entry (round 1); no harness results line naming two coding harnesses was found in the fetched homepage text.
- Tier: model aggregator (out of scope as a harness board). Publisher sells a contestant: no. Status: known.
- **Verdict: NOT A COMPARISON** (Priority 3): BenchLM model rankings confirmed; BCBenchLM model-only track carries no harness contrast on fetched surface. Do not double-count with the Artificial Analysis coding-agents entry.

### Epoch AI benchmarks hub (epoch.ai/benchmarks)
- URL: https://epoch.ai/benchmarks curl HTTP 200 (157,332 bytes).
- Lines: "Updated Dec. 22, 2026" ; "Our database of benchmark results, featuring the performance of leading AI models on challenging tasks." Hub indexes benchmarks (incl. SWE-bench/Terminal-Bench mentions); no harness-vs-harness results table was present in the fetched text.
- Tier: model-benchmark hub (out of scope). Publisher sells a contestant: no. Status: known-negative.
- **Verdict: NOT A COMPARISON** (Priority 3): hub existence/size confirmed; no primary harness comparison to verdict.

### Argo-Bench (TextQLLabs/Argo-Bench)
- URL: https://github.com/TextQLLabs/Argo-Bench curl HTTP 200 + raw README (14,097 bytes).
- Lines (raw README): "the questions, the reference agent on [Inspect AI], its two tool servers, the sandboxes" ; settings table: "| harness | Inspect AI 0.3.263, reference agent, one sample per question, one epoch |" ; "This is version 1.5: 209 questions".
- Single Inspect reference agent, models vary — no second harness with scores.
- Tier F/model board. Publisher sells a contestant: no. Status: known-negative.
- **Verdict: NOT A COMPARISON** (Priority 3): reproduced as a single-scaffold model track; inventory's known-negative stands.

---

## Standing boards under other lanes, no verdict in any round-1 file (completeness for the boards slice)

### Harness Index (harnessindex.dev) — 264 Docker runs, 8 stacks
- URLs: https://harnessindex.dev curl HTTP 200 (2,449-byte JS shell, `<div id="root">`) + traced JSON https://harnessindex.dev/data/results.json HTTP 200.
- JSON meta (verbatim fields): `"generatedAt": "2026-12-20T02:45:21.147313+00:00"`, `"frozenCommit": "66495a553a65416cc1a4228408952203009b9455"`, `"totalRuns": 264`; stacks: Claude Code 2.1.353 + `claude-sonnet-5-5`, Codex CLI 0.179.0, Crush 1.1.0, Kilo CLI 7.10.0, oh-my-opencode 5.1.164, oh-my-pi 19.8.4, OpenCode 1.19.6, Pi 0.73.1 — all others on `gpt-6.3-astra` (Codex effort `medium`, others null).
- Summary lines (JSON): claude stack `"cleanAPassRate": 1, "cleanBPassRate": 1, "stressedPassRate": 1` with `"avgCostUsd": 0.037122`; codex stack `"cleanAPassRate": 0.75 ... "stressedPassRate": 0.6666666666666666`; pi stack present in `summary[]` on later fetch (inventory `"cleanAPassRate": 0.75, "cleanBPassRate": 0.8333..., "stressedPassRate": 0.7777...` — JSON re-read this fetch confirms structure/meta; per-stack rates above are the fetched values).
- Tier: A among the 7 Astra stacks; Claude Code row B-confounded (different model) — as inventoried. Publisher sells a contestant: no. Status: new (other-lane entry, first boards verdict here).
- **Verdict: CONFIRMED** (Priority 1 by inventory): same-model stacks + 264-run size + headline rates all on the traced JSON endpoint, not the shell.

### MLE-bench leaderboard (OpenAI) — ML-engineering scaffolds
- URLs: https://github.com/openai/mle-bench curl HTTP 200 + raw README (20,777 bytes).
- Leaderboard lines (raw README): "| [Famou-Agent 2.0](https://github.com/baidubce/FM-Agent) | Gemini-3-Pro-Preview | 80.3 ± 1.52 | 64.04 ± 2.32 | 42.22 ± 2.22 | 64.44 ± 1.18 | 24 | 2026-02-23 |" ; "| [AIDE](https://github.com/wecoai/aideml) | o1-preview | 35.91 ± 1.86 | 8.45 ± 0.43 | 11.67 ± 1.27 | 17.12 ± 0.61 | 24 | 2024-10-08 |". Metric rule: "report the Any Medal (%) score as the mean ± one standard error"; runtime 24 h/row. Board note: "We are currently not taking any new submissions to the leaderboard" (update 04-24-2026).
- Tier B (agent+LLM bundles; AIDE rows vary model). Publisher sells a contestant: no (OpenAI runs the board; no ranked scaffold is OpenAI's product line in fetched text — AIDE/MLAB etc. are third-party). Status: new.
- **Verdict: CONFIRMED** (Priority 1): ≥2-agent results rows + Famou-Agent 80.3 / AIDE 17.12 headlines match inventory verbatim.

### Martian Code Review Bench — online tracker + 50-bug offline bench
- URLs: https://codereview.withmartian.com/ curl HTTP 200 (39,724-byte shell; numbers rest on built-in browser capture) + capture `captures/adv-06.txt` + GitHub https://github.com/withmartian/code-review-benchmark raw README (11,112 bytes).
- Capture headline lines (adv-06): "Overall online leaderboard balancing noise and thoroughness | Across 11,072 scored PRs" ; "#1 GitHub Copilot 69.1% 78.1% 62.0% 736,542" ; "#2 Coderabbit 68.9% 73.5% 64.9% 579,688" ; "#4 Greptile 67.2% 86.1% 55.2% 111,473" ; "#9 ChatGPT Codex Connector 62.3% 78.7% 51.5% 392,716" (Tool / F1 / Precision / Recall / Total PRs). Offline bench: "50 hard-to-find bugs" / GitHub README "**50 PRs** from 5 major open-source projects".
- GitHub roster line: "**Tools evaluated**: Augment, Baz, Claude Code, CodeAnt, CodeRabbit, Cubic, Cursor Bugbot, Devin, Gemini, GitHub Copilot, GitLab Duo, Graphite, Greptile, KG, Kodus, Macroscope, Qodo, Sourcery, and more."
- Tier B (review-tool products, models behind tools unstated). Publisher sells a contestant: no (Martian runs the bench; no ranked tool is Martian's). Status: new.
- **Verdict: CONFIRMED via capture** (Priority 1): curl shell HTTP 200, rows + 11,072-PR size rest on built-in browser capture adv-06; offline 50-PR design confirmed on GitHub raw README.

### Greptile AI Code Review Benchmarks 2025 — 50 bugs, five tools
- URL: https://greptile.com/benchmarks curl HTTP 200 (334,435 bytes).
- Lines (page text): "An evaluation of 5 AI code review tools across 50 real-world bugs from production codebases (2025)" ; "Greptile led with an 82 % catch rate, 41 % higher than Bugbot ( 58 %). The rest stack clearly: Copilot at 52 %, CodeRabbit at 44 %, and Graphite at 6 %." ; "The dataset covers 5 open-source GitHub repositories ... From each, 10 real bug-fix PRs" ; severity row "73% 60% 53% 33% 7%" for Greptile/Bugbot/Copilot/CodeRabbit/Graphite in listed order.
- Tier B (default-settings product pairs). Publisher sells a contestant: **yes** (Greptile, rank 1 on its own board). Status: new.
- **Verdict: CONFIRMED** (Priority 1).

### RevEval / AIMultiple AI Code Review Tools Benchmark — 309 PRs
- URL: https://aimultiple.com/ai-code-review-tools curl HTTP 200 (370,860 bytes).
- Lines (page text): "we introduce RevEval (AI Code Review Eval), which benchmarks the top four AI code review tools across 309 pull requests" ; "CodeRabbit ranked as the most successful code review tool across 51% of 309 PRs" ; table "CodeRabbit All PRs 50.8 Greptile All PRs 22.33 GitHub Copilot All PRs 17.79 Cursor Bugbot All PRs 9.06".
- Tier B (review tools as delivered). Publisher sells a contestant: no. Status: new.
- **Verdict: CONFIRMED** (Priority 1). Distinct run from Greptile's own 50-bug bench (Mar–Aug 2026 winners disagree across benches — recorded as conflict in inventory, not reconciled here).

### SelfBench (mupt-ai) — per-repository merged-PR leaderboards
- URLs: https://github.com/mupt-ai/self-bench curl HTTP 200 + raw README (7,295 bytes) + https://selfbench.dev/earendil-works/pi curl HTTP 200.
- README lines: "it turns your merged PRs into tasks with hidden tests, runs agents and models on them, and plots accuracy against cost" ; "each model, harness, and reasoning setting placed by accuracy and cost per task".
- Pi-board lines (page text): "Run by mupt-ai · Released 2026-11-03 · 43 tasks · 18 settings" ; "Most accurate: GPT-6.1 Sol, 88.4% at $0.53 per task" ; rows "GPT-6.1 Sol (Pi) (frontier) Pi High 88.4% $0.53" vs "GPT-6.1 Sol (Codex) Codex High 83.7% $0.55" vs "Claude Opus 5.5 Claude Code High 83.7% $1.44".
- Tier C→B as inventoried (observational per-repo boards; same-model Pi-vs-Codex pairs embedded). Publisher sells a contestant: no. Status: new.
- **Verdict: CONFIRMED** (Priority 2 by inventory; board is live — counts above are this fetch).

### Kennel Bench (baalimago) — evolving-spec CRUD benchmark + leaderboard site
- URLs: https://github.com/baalimago/product-story-testsuite curl HTTP 200 (redirects kennelbench) + raw README (6,787 bytes) + https://www.kennelbench.pet/data/runs.csv HTTP 200.
- README lines: "a kennel (dog daycare) API that evolves through 18 versioned OpenAPI specs" ; "`psts site`, the leaderboard of every run (by model, harness version and language)".
- CSV (29 data rows counted this fetch): harnesses `claude-code` ×9 (model blank/subscription) and `clai` ×20 (`claude-sonnet-5-5` ×9, `gpt-6-luna` ×8, `gpt-6.1-terra` ×3); sample row "go-claude-code-r10 ... claude-code,2.1.334 (Claude Code) ... versions_passed 18". Cheapest 18/18 rows in CSV are `clai` + `gpt-6-luna` (e.g. `typescript-clai-patched-luna-medium-r3`, cost $1.18) — my count over the fetched CSV, recorded as such.
- Tier B (tool + operator-run leaderboard; same-model depends on operator). Publisher sells a contestant: no. Status: new.
- **Verdict: CONFIRMED** (Priority 1): ≥2 harnesses (claude-code vs clai) with per-run results rows in the site's own CSV; inventory's "no comparative scores read" is superseded by the CSV endpoint.

### Vibecode Benchmarks (Senko) — one-shot game builds
- URL: https://senko.net/vibecode-bench/ curl HTTP 200 (55,501 bytes).
- Lines (page text): "A running collection of coding-agent benchmarks: the same five games — a small Real-Time Strategy (RTS), Minesweeper, a Voxel (Minecraft-like) game, a Flying simulator and Sokoban — built one-shot by various LLMs." ; rows "Flysim Sonnet 5.6 in Claude Code, xhigh effort · $2.32, 16.5min" ; "Flysim GPT-6.3 Astra in Codex, xhigh effort · $4.79, 22min" ; "RTS GLM-5.4 in Pi, OpenRouter, high effort · $2.66, ~30min".
- Tier B (per-build collection, no aggregate ranking). Publisher sells a contestant: no. Status: new.
- **Verdict: CONFIRMED** (Priority 1): named harness-per-build rows across Claude Code/Codex/Pi confirmed; no aggregate number exists to confirm.

### Flutter Bench (Google) — flutter.dev/flutterbench
- URL: https://flutter.dev/flutterbench curl HTTP 200 (459,950 bytes).
- Lines (page text): "This tool measures how effectively AI coding agents and models create applications using Flutter and Dart." ; filters "Agent: All Agents Antigravity CLI Claude Code Codex" / "Model: All Models Claude Fable 5.2 ... GPT-6.2 Astra ... Gemini 4 Neon" ; metric "Pass@K (%) Percentage of tasks where at least one trial passed (Outcome = 1.0)" ; "K = 5 for this dataset: each task runs 5 independent trials" ; top rows "codex 0.163.0 GPT-6.2 Astra high ... 64.3% 42.9% 94.4% ± 0.5% ... $40.90" and "claude-code 2.1.306 Claude Fable 5.2 high ... 64.3% 35.7% 95.1% ± 1.2% ... $122.77".
- Tier B (agent+model+effort rows; same-model slices exist where a model appears under multiple agents). Publisher sells a contestant: no (Google runs FlutterBench; ranked agents are third-party CLIs — Gemini models appear as models, not as a Google harness row). Status: new.
- **Verdict: CONFIRMED** (Priority 1): results rows naming ≥2 agents (Codex vs Claude Code) with scores confirmed; inventory's rung-2 "14 tasks" was not re-readable in fetched text (Pass@K 64.3% = 9/14 is consistent but not a quoted line — recorded, not inferred as the size claim).

### SnowPR / Snowflake Cortex Code benchmark (capture adv-08)
- URLs: https://www.snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ curl **HTTP 403** (5,336 bytes, "Just a moment..." bot-check page; not bypassed) + built-in browser capture `captures/adv-08.txt` (full text).
- Capture lines: "SnowPR is real Snowflake work: 65 merged pull requests (PRs) across 11 product areas" ; "We used it to compare Cortex Code's two modes, code mode and REM mode, with Cursor, OpenAI's Codex and Anthropic's Claude Code, on the same models where we could." ; "With opus-5, all four harnesses pass 84.1% to 85.1% of trials" ; "Per trial, REM mode cost $6.34, Claude Code $6.51, Cursor $6.93 and code mode $8.19" ; "In REM mode, it passed 70.8% of trials for $0.24 a trial, against 64.1% for $0.26 in Claude Code. Codex passed 74.4%".
- Tier A-slices (same opus-5/haiku-5.5 across harnesses) within a B board. Publisher sells a contestant: **yes** (Cortex Code REM/code modes, rank-cost leader on own board). Status: update/lead (papers-lane entry; first boards verdict here).
- **Verdict: CONFIRMED via capture** (Priority 1): curl HTTP 403 recorded exactly; all numbers rest on built-in browser capture adv-08.

### HarnessRank (harnessrank.net) — multi-harness leaderboard, no published rows
- URL: https://harnessrank.net curl HTTP 200 (9,871 bytes).
- Lines (page text): "We run several of them on the same benchmark with the same model, so each score reflects the harness, not the model behind it." ; "Leaderboard — No published full benchmark rows are available yet." ; "Data current as of — · terminal-bench-2.1 · — harnesses".
- Tier E (tool/site with no published results — do not count). Publisher sells a contestant: no. Status: new (Tier-E short list, d4 lane).
- **Verdict: CONFIRMED as Tier-E with no published rows** (Priority 3): no ≥2-agent results line exists to confirm; design claim quoted above.

### OpenCastor Agent Harness Evaluator Leaderboard (Tier E, robotics)
- URLs: https://craigm26.github.io/OpenCastor/ curl HTTP 200 (1,189-byte shell) + bundle `assets/index-CdWCm41n.js` HTTP 200 (240,396 bytes) + repo README raw (19,853 bytes).
- Page/bundle lines: title "OpenCastor · Harness Research Leaderboard" ; meta "Which robot AI harness config wins on Pi5+Hailo8L vs Jetson vs Server?" ; bundle rows are robot fleets/configs (e.g. `"hardware":"Pi5 + Hailo-8L","model":"gemini-2.5-flash","score:.9108`), not coding harnesses. README describes a robot runtime (drivers/fleet/RCAN), not a coding-agent benchmark.
- Tier: adjacent/E (robotics harness configs). Publisher sells a contestant: yes in effect (OpenCastor runtime is the subject), but out of coding scope. Status: new (Tier-E short list).
- **Verdict: NOT A COMPARISON** (Priority 3, coding scope): leaderboard shell + demo fleet rows confirmed; no coding-agent/harness results line. Keep as adjacent Tier-E note only.

---

## (a) Leads found but could not open (exact errors)
- Snowflake SnowPR primary: curl HTTP **403**, 5,336 bytes ("Just a moment..." Cloudflare-style check, generic UA). Not bypassed; verdict rests on built-in browser capture adv-08.txt.
- Harness Arena (Ondemand-OSS) standings API: `https://www.harness-arena.ai/api/leaderboard` → HTTP **404** (79 bytes); `/api/stats` → HTTP 404; `https://api.harness-arena.ai/api/leaderboard` → curl code **000** (host does not resolve/connect under generic UA). Repo + live shell readable; standings unreadable.
- aarora79 harness-delta JSON: `https://raw.githubusercontent.com/aarora79/agentic-coding-harness-benchmarks/main/metrics/harness-delta-swe3.json` → body `404: Not Found` (doc cites it; file absent at that path this fetch).
- Martian live board: curl HTTP 200 shell only (39,724 bytes, no tool rows in text); rows verified via built-in browser capture adv-06.txt. GitHub README readable raw.

## (b) Search queries / APIs used (so others do not repeat them)
- Bulk script `work/V1b/fetch.py`: curl -sL, generic UA, 20 s timeout, 1 s pause, one fetch per primary URL (29 targets incl. cross-checks), pages saved to `work/V1b/pages/`, agent/number greps in `work/V1b/results.json`. Follow-ups: raw GitHub READMEs (Firment, Buffon, HarnessArena, aarora79 README + comparison doc, YuGiMob, Argo, MLE, SelfBench, Kennel, Martian, OpenCastor); traced JSON/CSV endpoints (Harness Index `data/results.json`, Kennel `data/runs.csv`, VulcanBench inline `VB_V4` JSON counted locally, Harness Arena bundle `/api/leaderboard` probe); `gh api repos/Ondemand-OSS/harness-arena` + recursive tree.
- Captures read: `captures/adv-06.txt` (Martian), `captures/adv-08.txt` (SnowPR), `captures/INDEX.txt` (re-checked at end: 63 files, no new captures during run). No search-engine queries issued; no arXiv fetches (no arXiv primary in remainder).

## Verdict counts (this file, round 2)
27 entry verdicts (2 Tier-E d1 + 13 known-only + 12 other-lane standing boards):
- CONFIRMED: 16 — Firment; AI Tech Insights Notebook (with conflict recorded); Product Compass Bug Hunt; VulcanBench; Harness Index; MLE-bench; Martian (via capture adv-06); Greptile; RevEval; SelfBench; Kennel Bench; Vibecode Benchmarks (Senko); Flutter Bench; SnowPR (via capture adv-08); Buffon (CONFIRMED as Tier-E tool with no published results, not counted as a scored comparison); HarnessRank (CONFIRMED as Tier-E with no published rows, not counted).
- CORRECTED: 1 — AWS sample fork (aarora79): old "OMP 82.83 vs Pi 77.62" → new: 82.83 = claude-opus-5 under omp harness on /swe3 (24 models × 21 tasks); Pi 77.62 not found in fetched README/doc; cited harness-delta JSON 404.
- NOT A COMPARISON: 10 — Harness Arena (Ondemand-OSS) as published (Tier-E platform, standings unreadable: /api/leaderboard HTTP 404); OpenCastor (adjacent robotics, no coding results); YuGiMob pi-edit-benchmark (Pi edit-tool ablation, Tier F); Stencil Harness Problem (edit formats, Tier F); HF harness-adapters post (within-harness ablation, Tier F); Codesota TB4.0 (reported model scores, no harness field); llm-stats (model board); BenchLM (model aggregator); Epoch AI hub (model-benchmark hub); Argo-Bench (single Inspect reference agent).
- Check: 16 + 1 + 10 = 27. ✔ (Counted from the 27 `**Verdict:` lines above.)

## Slice totals across both rounds
- Round 1 (`verify-boards.md`): 48 verdicts (42 CONFIRMED incl. capture/aggregator notes, 3 CORRECTED, 2 NOT A COMPARISON, 1 UNREADABLE; 2 DUPLICATE flags inside CORRECTED entries).
- Round 2 (this file): 27 verdicts (16 CONFIRMED, 1 CORRECTED, 10 NOT A COMPARISON incl. 2 Tier-E/adjacent platform verdicts).
- **Boards slice total: 48 + 27 = 75 entry verdicts across both rounds.** No entry is verdicted twice as a primary (other-lane boards above had no round-1 verdict in any verify file; Composio cross-check fetched but not re-verdicted).
- Entries in the boards slice still without a verdict: **none** — every `d1-boards`-sourced inventory entry (48 `###` + 2 Tier-E short-list) and every known-only board line (13 with URLs) now has a verdict. Out-of-slice inventory entries (papers/vendors/community `###` entries) are owned by their slices and are not counted here; the 10–12 other-lane standing boards verdicted above are flagged in their headings so synthesis counts each benchmark once.
