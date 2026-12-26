# D8 — GitHub repositories publishing harness comparisons (read 2026-12-22/23)

Lane D8 output. Scope: GitHub repos (and linked pages) with published results comparing ≥2 coding agents/harnesses. How read: `curl` raw README/results files (`raw.githubusercontent.com`, generic User-Agent) and `gh api` tree/metadata, unless stated. Scratch in `work/D8/` (`catalog.json`, `gh_search.json`, `repos_meta.json`, `raw/`).

Known source: `../omp-benchmarks/report-final.md` §§2, 6, 7. Items there are marked **known** or **update to known** below. Tier key: A same model/different harness · B agent+model pairs confounded · C observational · D overhead only · E tool, no published results (listed, not counted) · F component ablation in one harness (scope unclear).

Counts (tier A–D/F entries with a results line naming ≥2 agents): see Summary at end.

## Catalogs mined (not themselves benchmarks)

### zeredy879/awesome-agent-harness-benchmarks — catalog.json (117 entries; task said 115)
- URL: https://github.com/zeredy879/awesome-agent-harness-benchmarks · data: https://raw.githubusercontent.com/zeredy879/awesome-agent-harness-benchmarks/main/data/catalog.json (`as_of 2026-09-13`, 117 entries: direct 11, coding 12, tools 15, browser 11, general 11, infrastructure 12, long-horizon 9, research 9, safety 8, memory 7, computer 6, multi-agent 4, skills 2)
- Publisher: zeredy879. Date: catalog as_of 2026-09-13; README says “116 public benchmarks”.
- Direct (11): Qihoo360/harness-bench; HarnessDev (arXiv 2609.01437, no repo URL in catalog); sierra-research/hyper-tau-bench; nexus-research-lab/nexus-harness-benchmark; zenixos/harness-bench (watchlist, TBD); LamaSu/harness-bench (watchlist); d1-m4ss/harness-benchmark; rajshah4/harness-benchmark; tufantunc/harness-benchmark; Ondemand-OSS/harness-arena; openclaw/shellbench (formerly ClawBench).
- Also in catalog: `hangyu8123/MiHaCoBench` (coding), `NousResearch/hermes-toolperf-evals` (long-horizon study), `Baiyajing/HarnessRisk` (safety), Harbor/Terminal-Bench/SWE-bench family — the last group is model-board infrastructure, not counted here as new harness comparisons except where a repo below publishes its own cross-harness run.
- Status: new (as a source list); how read: curl raw JSON + README; confidence high.
- Note: `openclaw/shellbench` returned `gh: Not Found (HTTP 404)` on 2026-12-23 (also `gh search repos shellbench` finds only unrelated shell projects) — recorded as a lead that could not be opened, §Leads. README zh-CN/ja/ko were not separately fetched (same catalog.json drives all locales per README).

### ai-boost/awesome-harness-engineering — README grep “bench”
- URL: https://github.com/ai-boost/awesome-harness-engineering · raw README 384,371 bytes fetched.
- Bench-relevant new leads taken below: `nmayp/carpool` (Claude Code delegation cost), `levelcfo/levelbench-100` (CLI harness track), `ember-1.1`? no — also `0xmariowu/AgentLint` (scores harness *files*, not agents running tasks — out of scope as an agent comparison), `Faros` blog (D4 lane), `microsoft/agensh` (own-harness Pareto claim, not a multi-agent benchmark repo).
- Status: mined; confidence high.

### ktwu01/benchmark-radar
- URL: https://github.com/ktwu01/benchmark-radar (owner ktwu01). A catalog/dashboard aggregating model scores (62,500+ claimed in Advisor note; README describes model-card/leaderboard aggregation). No own harness-vs-harness run found in README (grep “harness” empty). Tier E as a *comparison publisher* for this lane; useful as a discovery index only.
- Status: new; how read: curl README + gh metadata; confidence medium (data files/HF dataset not exhaustively searched for harness boards).

### RyanAlberts/best-of-Agent-Harnesses
- URL: https://github.com/RyanAlberts/best-of-Agent-Harnesses. Ranked list of harnesses (capture q02.txt confirms). README cites a re-report: “Same model, different harness: 23% to 52% pass@1 on GLM-5.2, and 15% to 36% on Gemma 4 26B” citing an X post / Latent Space — that is a re-report of the Hugging Face Harness Leaderboard (known), not a new run. Links include `HarnessRouter/harnessrouter` “Same-task benchmark https://harnessrouter.ai/benchmarks” — lead, not opened (see §Leads).
- Status: new as list; no own results counted; confidence high.

---

## Tier A — same model, different harnesses (published results)

### fl4p/harness-benchmarks — “Bash-only Pi vs FreeHand/OpenHands/DeepSeek Harness”
- URL (primary): https://github.com/fl4p/harness-benchmarks (README.md + RESULTS.md)
- Publisher: fl4p (repo owner; vendor-neutral study, no contestant sold to reader). Date: runs 2026 (RESULTS.md; leaderboard re-analysis of HF Harness Leaderboard releases). Read 2026-12-23.
- Harnesses/models: Pi (bash-only minimal), FreeHand (compact-both / stock), OpenHands SDK, DeepSeek Harness (dsh) — **same model** DeepSeek V4.1 Flash 1214 via Fireworks, high effort, 900 s limit. Same-model? **yes**.
- Task set: 36 SWE-bench Verified Python issues × 3 rounds × 4 harnesses = 432 attempts; plus prompt-crossover (432), effort, verification, Terminal-Bench 2.1 slices (8+6 tasks), and a re-analysis of 29,250 public HF Harness Leaderboard attempts (25 harnesses, DeepSWE + Terminal-Bench 2.1).
- Metric: pass rate + cost per solve.
- Headline (raw): “| Pi, Bash only | 86/108 | 79.6% (66.7–91.7%) | 2,018 | $1.777 | **2.07¢** |” and “Bash-only Pi had the lowest cost per solve (2.07¢) and tied FreeHand and OpenHands at 86/108 passes.” DeepSeek Harness 83/108, 2.50¢; FreeHand 86/108, 2.55¢; OpenHands 86/108, 2.77¢. Public-board re-analysis: “Low effort cost less per solve in all 50 harness-suite comparisons” (DeepSWE −18.0%, Terminal-Bench −26.5%).
- Tier: **A** (local studies) — the public-board part is a re-analysis of the known HF Harness Leaderboard, not a new run.
- Publisher sells a contestant: no.
- Status: **new** (not in report-final.md); how read: curl raw README/RESULTS; confidence high.

### rajshah4/harness-benchmark — OpenHands / Pi / OpenCode (+ Codex control outside table)
- URL: https://github.com/rajshah4/harness-benchmark (README.md, BENCHMARK_RESULTS.md)
- Publisher: rajshah4. Date: 2026 (runs on GLM-5.2 / Sonnet; README). Read 2026-12-23.
- Harnesses/models: OpenHands native, Pi via ACP, OpenCode. Primary suite: **same model** GLM-5.2 on clean AWS instance. Follow-ups: Sonnet 4.5/4.6, DeepSeek. Codex explicitly kept *outside* the same-model table (“Codex was not part of the clean AWS same-model experiment”). Same-model? **yes** (per suite).
- Task set/size: 8 short tasks + 2 medium projects + 1 long project (Incident) + CSVQ + Freight Control Tower; each published cell run once.
- Metric: verifier pass, model calls, input tokens, time, provider cost.
- Headline (raw): “| Pi | 8/8 | 85 | 573,137 | 6,743 | 678.0 s | $0.3345 |” vs OpenCode “| OpenCode | 8/8 | 100 | 1,233,824 | 12,338 | 838.6 s | $0.5711 |” vs OpenHands “| OpenHands | 8/8 | 113 | 3,028,731 | 26,803 | 1,140.8 s | $1.2489 |”. Medium projects: Pi 2/2, OpenCode 2/2, OpenHands 1/2.
- Tier: **A**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high. Also in zeredy catalog direct list.

### tufantunc/harness-benchmark — GLM-5.3 × 16 harnesses on Aider Polyglot
- URL: https://github.com/tufantunc/harness-benchmark · leaderboard: https://tufantunc.github.io/harness-benchmark/ (`docs/leaderboard.md`, `docs/assets/leaderboard-data.json`)
- Publisher: tufantunc. Date: leaderboard read 2026-12-23 (harness versions pinned in table, e.g. dsh 0.2.0-rc.2, pi 1.0.1, omp 18.11.0). Read 2026-12-23.
- Harnesses/models: dsh, cline, autohand, junie, copilot, claude, wstack, omp, opencode, kilo, kimi, crush, qwen, goose, grok, pi — all on **glm-5.3**. Same-model? **yes**.
- Task set: Aider Polyglot, 249 tasks (MVP scope Python 34 + JS 49 in README; published board is 249 tasks), 3 repetitions (pass@k shown).
- Metric: success %, pass@k, tokens/success, cost/task, time, requests.
- Headline (raw): “| 1 | dsh 0.2.0-rc.2 | glm-5.3 | 249 | 83.5% | 94.0% | 213,297 | $0.0000 | 156s | 13.3 |” … “| 16 | pi 1.0.1 | glm-5.3 | 249 | 56.2% | 71.1% | 131,782 | $0.0000 | 161s | 10.3 |”. Cost column is $0.0000 for all but omp ($0.0905) — pricing appears unfilled/self-hosted; record as printed.
- Tier: **A**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw leaderboard.md + JSON; confidence high. In zeredy catalog.

### d1-m4ss/harness-benchmark — Codex/Pi/Claude Code/OpenCode, two controlled series
- URL: https://github.com/d1-m4ss/harness-benchmark (README.md, RESULTS.md, benchmark/results.json)
- Publisher: d1-m4ss. Date: 2026 (updated 2026-12-10 per gh). Read 2026-12-23.
- Harnesses/models: Codex, Pi, Claude Code (+OpenCodex proxy), OpenCode stable/beta. Series 1: GPT-5.6 Luna (medium); Series 2: Muse Spark 1.2 Contributor via CommandCode/OpenCodex (proxy-verified). Same-model? **yes within each series**; the initial Claude Muse rows fell back to Sonnet 5 xhigh and are preserved as a separate cross-model series (excluded from the controlled comparison).
- Task set: 2 GPT cases (readonly nav, coding fix) ×3 reps + 4 Muse cases (web, repo nav, restraint, regression) ×3/3/3/2.
- Metric: correctness, wall time, fresh/total input, cache-hit %.
- Headline (raw): Task 4 controlled: “| Pi | … | **103.96s** | **61.8k** | **267.4k** | 77.0% | **2/2** |” vs Codex “110.42s … 446.4k … 2/2”, Claude Code rerun “112.46s … 444.2k … 2/2”. GPT coding: “Codex 107.7s / 505k / 3/3; Pi 141.0s / 525k / 3/3; OpenCode stable 274.4s / 1.80M / 3/3”.
- Tier: **A** (fallback Claude series = B, explicitly separated by the author).
- Publisher sells a contestant: no.
- Status: **known** (report-final §6: “Codex, Pi, Claude Code and OpenCode on 2 to 4 tasks”, not re-checked there) → **update to known** with verified numbers above; how read: curl raw; confidence high.

### 123123213weqw/xharness-bench — XHarness (Rust replica) vs upstream DeepSeek Harness
- URL: https://github.com/123123213weqw/xharness-bench (README.md, docs/results.md, docs/findings.md)
- Publisher: 123123213weqw. Date: 2026-09-17 (results doc). Read 2026-12-23.
- Harnesses/models: XHarness 0.2.19 vs upstream dsh SDK 0.1.0rc7, **same model deepseek-v4-flash**, same prompt/tool surface. Tier B arm (+ Claude Code, Codex, OpenHands, mini-swe-agent) is designed but the published paired run is Tier A only. Same-model? **yes**.
- Task set: Terminal-Bench frozen 47 tasks (43 paired graded).
- Metric: externally verified pass/fail; McNemar.
- Headline (raw, README): “| XHarness | 0.2.19 (replica of `dsh-v0.1.0-rc.8`) | 35/47 = 74.5% |” “| upstream dsh | SDK `0.1.0rc7` | 34/43 = 79.1% |” “Paired over the 43 tasks both arms were graded on: 31 both pass, 6 both fail, 3 and 3 the other way. Discordant 6, exact McNemar **p = 1.0000**.” Cost: “XHarness's median trial is 470 s against upstream's 224 s”.
- Tier: **A** (implementation-fidelity comparison; author warns upstream has since shipped 16 tags — result is for 0.1.0rc7 only).
- Publisher sells a contestant: no (XHarness is the subject, but publisher is the bench author).
- Status: **new**; how read: curl raw; confidence high.

### Muvon/octobench — Octomind vs Codex/Claude/OpenCode on real-commit tasks (Octomind source)
- URL: https://github.com/Muvon/octobench (BENCHMARK.md, docs/gold/)
- Publisher: Muvon (sells Octomind, a contestant). Date: GOLD rounds 2026-11-08–10 (gpt-6.1-sol) and 2026-11-30–12-01 (gpt-6.2-astra). Read 2026-12-23.
- Harnesses/models: octomind, codex-cli, claude, opencode, pi (image bundles pi). GOLD published columns: codex-cli 0.167.0/0.172.0 vs octomind 0.70.1/0.76.3 on **same model** per column (gpt-6.1-sol, then gpt-6.2-astra), same reasoning/context/container, network sealed. Same-model? **yes** for GOLD.
- Task set: 80 one-shot real-commit fail-to-pass cases (5 languages) + 25 long-run sequences; GOLD = 13 one-shots + 2 long-run sequences, ≥5 rounds (one-shots) / 3 (sequences).
- Metric: solve rate, cost/token/time per solve, judge mean.
- Headline (raw): “| solve — one-shot pass rate | 58.5% (95% CI 46.3%–69.6%) · 38/65 pooled | 58.5% (95% CI 46.3%–69.6%) · 38/65 pooled |” (codex vs octomind, gpt-6.1-sol); “cost per solve $0.59 … $0.45”. Astra column: codex 86.2% (56/65) vs octomind 81.5% (53/65).
- Tier: **A**.
- Publisher sells a contestant: **yes — Octomind** (README: “`octomind` is Muvon's own coding agent — we benchmark it under the same fairness rules”).
- Status: **new** (Advisor note said “possibly the Octomind source” — confirmed: this repo *is* the Octomind benchmark; the octomind.run blog post in D3 is the same test, do not double-count). How read: curl raw BENCHMARK.md; confidence high.

### microsoft/FreeHand — Freehand vs first-party harnesses + OpenCode/Pi/dsh
- URL: https://github.com/microsoft/FreeHand (README.md Results; paper arXiv:2612.02442)
- Publisher: Microsoft. Date: 2026-12 (paper/news). Read 2026-12-23.
- Harnesses/models: Freehand vs Codex, Claude Code, Gemini CLI, OpenCode, Pi, DeepSeek Harness — **same model** per cell (GPT-6-astra / Claude Opus 5.5 / Gemini 4 Carbon; lower-tier reversal also reported). Same-model? **yes** per benchmark×model cell.
- Task set: 5 benchmarks (Terminal-Bench 4, Terminal-Bench Science, Agents' Last Exam, OSWorld 2.1, AutomationBench).
- Metric: score %, cost/task.
- Headline (raw): “Terminal-Bench 4 | GPT-6-astra | Freehand **57.1%** · **$3.34** | Codex 54.6% · $6.13” and alt text “best mean score (63.2%), lowest mean cost per task ($3.41)”. Reversal: “On Terminal-Bench 4 the first-party harness scores higher with GPT-6 Sol (Codex 34.9% vs. 29.2%)”.
- Tier: **A**.
- Publisher sells a contestant: **yes — Freehand** (Microsoft's own harness).
- Status: **new as a GitHub entry** (Advisor: “belongs with its paper” — counted once here; D2 should not recount). How read: curl raw README; confidence high.

### adeotek/coding-agent-bench — moca vs OpenCode/Pi/Hermes on Terminal-Bench 2.0
- URL: https://github.com/adeotek/coding-agent-bench · live site: https://adeotek.github.io/coding-agent-bench/ (overall page fetched via curl)
- Publisher: adeotek (sells moca, a contestant). Date: rounds through 2026-12-21 (site). Read 2026-12-23.
- Harnesses/models: moca (codemode on/off), OpenCode, Pi, Hermes Agent — **same model** `opencode-go/deepseek-v4.1-flash` by default via Harbor/Terminal-Bench 2.0. Same-model? **yes**.
- Task set: core 12 frozen cells + full 27-cell set (TB2 89 tasks; 78 oracle-passable; comparison-27) + authored Go/.NET 6 cells; k=1 with adaptive top-up to k=10.
- Metric: per-cell pass rate, 95% task-bootstrap CI, bench score /100.
- Headline (raw, live overall page): “moca (codemode on) vs moca (codemode off): +4.0 pts (-1.3–9.4 %), McNemar p = 0.500; OpenCode vs moca (codemode off): +2.7 pts (-8.7–13.3 %), McNemar p = 1.000; Pi vs moca (codemode off): -2.7 pts (-10.7–5.3 %), McNemar p = 1.000; Hermes vs moca (codemode off): +5.3 pts (-2.7–16.0 %), McNemar p = 0.500.” Versions on page: “moca v0.9.2 · OpenCode 2.5.1 · Pi 1.10.0 · Hermes v1.0.7 · 25 scoreable cells”. (README numbers in repo lag the live site; site is primary.)
- Tier: **A**.
- Publisher sells a contestant: **yes — moca**.
- Status: **new**; how read: curl raw README + live Pages overall HTML; confidence high.

### amontlabs/harness-bench — Claude Code vs nanocode, same Opus 5.5
- URL: https://github.com/amontlabs/harness-bench (README.md, results/summary.md, studies/swe-rebench/)
- Publisher: amontlabs. Date: 2026-11-11. Read 2026-12-23.
- Harnesses/models: Claude Code 2.1.322 vs nanocode (Rust SDK reusing Claude Code prompts), **same model Claude Opus 5.5 medium**. Same-model? **yes**.
- Task set: Study 1: 24 Terminal-Bench 2.1 tasks (23 paired after exclusions) ×1; Study 2: 30 SWE-rebench tasks ×1.
- Metric: solved, API-equivalent cost, tokens, time; McNemar.
- Headline (raw): “| Tasks solved | 19 / 23 | 18 / 23 |” (CC vs nanocode, TB2.1); “| Tasks solved | 19 / 30 | 20 / 30 |” (SWE-rebench). “no detectable difference … McNemar p = 1.000” (both studies).
- Tier: **A**.
- Publisher sells a contestant: no (nanocode is a third-party OSS SDK; author alignment not stated — treat as no).
- Status: **new**; how read: curl raw; confidence high.

### TanXiao / tanxiao-nexthub coding-agent-harness-eval — mini-swe-agent vs DeepSeek Harness vs Pi
- URL: https://github.com/tanxiao-nexthub/coding-agent-harness-eval (README.md)
- Publisher: tanxiao-nexthub (blog author). Date: 2026 (Pi 0.84.2, mini-swe-agent 2.4.6). Read 2026-12-23.
- Harnesses/models: mini-swe-agent 2.4.6, DeepSeek Harness (commit 47f9438), Pi 0.84.2 — all `deepseek/deepseek-v4-flash` (“三者均使用 `deepseek/deepseek-v4-flash`”). Same-model? **yes** (native harness philosophies retained, not token-equalised).
- Task set: 1 unfinished full-stack project (same spec), 3 sequential runs; external acceptance 13 tests.
- Metric: composite /100 (45 completeness, 25 correctness/safety, 15 build/test, 10 page usability, 5 process).
- Headline (raw): “| 1 | DeepSeek Harness | **88** | 12 / 13 |” “| 2 | Pi | **86** | 12 / 13 |” “| 3 | mini-swe-agent | **62** | 9 / 13 |”.
- Tier: **A** (n=1 project; author explicitly warns it is a real-use comparison, not a capability ranking).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw (Chinese README); confidence high.

### tsaol/harness-eval — pi vs dsh vs deepagents on Opus 5.5 (TB2.0 + Harness-Bench)
- URL: https://github.com/tsaol/harness-eval (README.md, bench/RESULTS.md, tb2/x86/RESULTS.md, hb/x86/RESULTS.md) · report: https://liucao.me/agent/harness-eval/
- Publisher: tsaol. Date: 2026 (badge: 1,278 trials, $367 spend; pi 1.8.0, deepagents 0.7.44, dsh 0.2.2-rc.5). Read 2026-12-23.
- Harnesses/models: pi, DeepSeek Harness (dsh), deepagents — **same model Claude Opus 5.5 on Bedrock**. Same-model? **yes**.
- Task set: Terminal-Bench 2.0 (Harbor) + Qihoo Harness-Bench 272 workflow tasks ×1 each; plus 1-task ×2-run pilot (shopkit, 3 planted bugs).
- Metric: pass rate / mean score, cost/run, time/run; paired bootstrap + permutation.
- Headline (raw): TB2.0 “| pi 1.8.0 | **81.8%** | **$0.138** | **2.9 分钟** |” vs deepagents 81.2%/$0.225, dsh 78.6%/$0.246; Harness-Bench “deepagents **0.674** … pi 0.671 … dsh 0.643”. “所有两两差值的 95% 置信区间都跨过 0” (all pairwise 95% CIs cross 0).
- Tier: **A**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### senna-lang/harness-bench — 5 harnesses × Qwen3-Coder-30B, token/success
- URL: https://github.com/senna-lang/harness-bench (README.md, results/2026-07-02-qwen3-coder-30b/README.md + results-full.csv)
- Publisher: senna-lang. Date: 2026-07-02 run. Read 2026-12-23.
- Harnesses/models: Claude Code, Codex CLI, OpenCode, Pi, Qwen Code — **fixed Qwen3-Coder-30B-A3B**. Same-model? **yes**.
- Task set: 5 problems × k=3 = 75 runs (plus smoke).
- Metric: success %, input/output tokens (median on commonly-solved tasks), turns.
- Headline (raw): “| Claude Code | 93.3% | 370,314 | 2,495 | 18.0 |” “| Codex CLI | 100% | 75,227 | 1,277 | 13.0 |” “| opencode | 93.3% | 91,702 | 1,261 | 10.0 |” “| Pi | 86.7% | 34,909 | 1,473 | 11.0 |” “| qwen-code | 100% | 190,233 | 1,730 | 10.0 |” (input-tok column).
- Tier: **A**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### dwivedi-ai/harness-bench — 4 harnesses × self-hosted qwen4-35b-a3b (clean-run caveat)
- URL: https://github.com/dwivedi-ai/harness-bench (README.md, results/example/README.md)
- Publisher: dwivedi-ai. Date: example study 2026-12-21. Read 2026-12-23.
- Harnesses/models: Claude Code, Codex, OpenCode, Qwen Code (via XO Space STORM or headless CLI) — **one self-hosted model qwen4-35b-a3b** (262k ctx). Same-model? **yes**.
- Task set: 3 small tasks ×2 runs (all pass) + 2 SWE-rebench hard tasks ×1 valid run each (geocat-comp-807, sdk-python-1719).
- Metric: pass, wall, prompt/completion tokens, upstream-lookup flag.
- Headline (raw): “| OpenCode | pass, **contaminated** | 76/76 | 7.1 min | 102 | 9.53M | 105k | yes: fetched upstream `meteorology.py`, which contains the fix |” vs Claude Code/Codex/Qwen Code clean fails at 73/76 on geocat. Author verdict: “**No harness solved a hard task without looking up the upstream fix.**” Small tasks: “every harness passed 6/6 through XO”.
- Tier: **A** (n=1 on hard tasks; passes are contamination-flagged, not counted as clean solves).
- Publisher sells a contestant: no (XO Space is the runtime option, disclosed).
- Status: **new**; how read: curl raw; confidence high.

### AmirinNS/harness-bench — Pi/Codex/OpenCode (+Kilo) on GLM-5.2, cost shape
- URL: https://github.com/AmirinNS/harness-bench (README.md)
- Publisher: AmirinNS (Nakhoda-affiliated; README discloses relationship). Date: 2026 (pilot + 10-fixture suite). Read 2026-12-23.
- Harnesses/models: Pi, Codex, OpenCode (+ Kilo CLI joined after pilot) — **same model GLM-5.2**, reasoning pinned high, hermetic homes. Same-model? **yes**.
- Task set: pilot 4 tasks ×3 harnesses ×1; suite t1–t10 (code/review/ui) — published results are pilot-scale.
- Metric: solved, tokens/solve, $/solve (uniform reference price), wall, fixed overhead.
- Headline (raw): “| Pi | 4/4 | **11,112** | 0.0102 | 37.1s | **1,701** |” “| Codex | 4/4 | 36,802 | 0.0247 | 22.4s | 16,887 |” “| OpenCode | 4/4 | 35,424 | 0.0235 | 22.3s | 14,171 |” (overhead = fixed tokens).
- Tier: **A**.
- Publisher sells a contestant: no (discloses Nakhoda context product separately).
- Status: **new**; how read: curl raw; confidence medium (full-matrix results beyond pilot not in fetched files).

### BlaidddDrwg/harness-bench — 5 CLIs × local qwen3.5:9b
- URL: https://github.com/BlaidddDrwg/harness-bench (README.md, results/2026-10-31-run1/SUMMARY.md, etc.)
- Publisher: BlaidddDrwg. Date: runs 2026-10-31 to 2026-11-04. Read 2026-12-23.
- Harnesses/models: Claude Code, Codex, OpenCode, Goose, Hermes Agent — **same local model qwen3.5:9b** (Ollama, 32k ctx, GTX 1080 Ti). Same-model? **yes**.
- Task set: 7 scored tasks (sort/csv/log/script/notes/replace/inject) ×1 (run1); later runs repeat ×3–5 and add tasks (10 tasks; most categories planned).
- Metric: pass/fail from disk state, overhead tokens, time, output tokens.
- Headline (raw): “| Claude Code | 2.1.316 | 5 | 11,027 | 198 s | 4,040 |” “| Codex | 0.136.0 | 6 | 9,519 | 204 s | 5,828 |” “| OpenCode | 1.19.5 | 6 | 7,295 | 1,026 s | 45,247 |” “| Goose | 1.57.0 | 5 | **3,874** | **128 s** | 3,588 |” “| Hermes Agent | 0.22.5 | 6 | 12,902 | 164 s | 3,249 |” (Passed of 7). Author: “The pass counts do not separate the harnesses.”
- Tier: **A**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### AvnehSBhatia/harness-bench — Codex CLI vs Heliod on GPT-6 Luna
- URL: https://github.com/AvnehSBhatia/harness-bench (README.md, SUMMARY.md, METHODOLOGY.md)
- Publisher: AvnehSBhatia / Heliod (sells Heliod Harness, a contestant). Date: 2026-11-02. Read 2026-12-23.
- Harnesses/models: Codex CLI 0.157.1 vs Heliod Harness 0.1.14 — **same model GPT-6 Luna** via OpenRouter, medium reasoning (Heliod fleet workers low — disclosed as a harness choice). Same-model? **yes**.
- Task set: 21 tasks ×1 (5 fleet + 10 ambiguous + 6 of 34 quick/Polyglot-Python).
- Metric: tasks passed, hidden tests, billed $, wall, tokens.
- Headline (raw): “| Tasks passed | 20 of 21 | **21 of 21** |” “| Billed by OpenRouter | $0.180 | **$0.100** | 44% less |” “| Input tokens | 5.72M | **1.68M** | 3.4x fewer |”.
- Tier: **A**.
- Publisher sells a contestant: **yes — Heliod**.
- Status: **new**; how read: curl raw; confidence high.

### linkalls/opencode-codex-harness-bench — OpenCode vs Codex CLI on GPT-5.6 Sol
- URL: https://github.com/linkalls/opencode-codex-harness-bench (README.md, article/benchmark.md)
- Publisher: linkalls. Date: 2026 (GPT-5.6 Sol era). Read 2026-12-23.
- Harnesses/models: OpenCode vs Codex CLI — **same ChatGPT OAuth, same gpt-5.6-sol, effort low**. Same-model? **yes**.
- Task set: small-fix ×10 runs/harness + medium-extension ×3 + project-gen ×5 = 36 runs total.
- Metric: total/uncached/cached input, output, reasoning, wall, hidden tests, quota used_percent.
- Headline (raw): “| small-fix | 37,928 | 66,240 | **57.3%** | **10/10** | 10/10 vs 10/10 |” (OpenCode vs Codex avg total input; OC/Codex; OpenCode-lower pairs; hidden success) “| project-gen | 184,735 | 117,551 | **157.2%** | **0/5** | 5/5 vs 5/5 |”. Medium-extension hidden: OpenCode 2/3 vs Codex 3/3.
- Tier: **A**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### aaronjmars/headless-harness-bench — 9 harnesses as headless loops (static audit + live contract)
- URL: https://github.com/aaronjmars/headless-harness-bench (README.md, BENCHMARK.md, RESULTS.md)
- Publisher: aaronjmars. Date: runs 2026-09-17 to 2026-10-04; README updated 2026-10-09. Read 2026-12-23.
- Harnesses/models: omp, dsh, opencode, pi, fx, crush, flue, eve, nanocodex. Tier-2 live cohort: **same model qwen/qwen3.7-flash** for 7 of 9 (fx on grok-4.6 and nanocodex on mimo-v2.6-pro explicitly non-comparable for cost/time). Tier-1 is a static source audit (no model). Same-model? **yes for the qwen cohort**.
- Task set: Tier-1 rubric (8 categories, 42 criteria, /81, 1 pass, ±3 noise); Tier-2 T1–T7 driver-contract tests (/21) ×1 + 1 golden task (add `--version`).
- Metric: weighted audit score; contract total; golden USD/wall.
- Headline (raw): “Totals /81: omp 66.1, dsh 65.6, nanocodex 62.5, opencode 61.6, pi 60.9, fx 56.6, flue 54.9, crush 52.1, eve 52.1.” Tier-2: “T1-T7 /21: dsh 20, pi 17, omp 14, crush 14, opencode 13” and “Golden cost per run: pi $0.000263, dsh $0.00048 (computed), omp $0.000821, crush $0.00087, opencode $0.001347.”
- Tier: **A** for Tier-2 qwen cohort; Tier-1 audit is D-like (no task solving) — recorded as A/D.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### NaC-L/harness-bench — Pi vs OMP (and OMP config ablations)
- URL: https://github.com/NaC-L/harness-bench (README.md, BENCHMARK_ANALYSIS.md) · site: https://nac-l.github.io/harness-bench/ (also in built-in browser capture q29.txt line 7)
- Publisher: NaC-L. Date: published bundles Sep–Oct 2026. Read 2026-12-23.
- Harnesses/models: Pi vs OMP on GPT-6.1 Sol high, Claude Opus 5.5 high, Kimi; plus OMP verbosity/tool-intent ablations (Tier F within same repo). Same-model? **yes** per comparison.
- Task set: 6 original tasks (+4 hard +2 TB-adapted +2 challenge); comparisons at 3 tasks×3 trials up to 14 tasks.
- Metric: pass, tokens-per-correct, median time; rule-based verdict (better/worse/tradeoff/equivalent/inconclusive).
- Headline (raw): “Both arms … Tokens per correct ×0.44 (95% CI 0.39–0.49)” (Pi vs OMP, GPT-6.1 Sol, 3×3, inconclusive overall); Kimi 2026-10-01: “OMP passed 20/30 and Pi 18/30” with 14 provider usage-limit rejections preventing a clean verdict; quota-filtered: “OMP passed 20/24 (83.3%), Pi 18/22 (81.8%)”. BENCHMARK_ANALYSIS: “| Passed trials | 9/9 | 9/9 |” (Pi vs OMP) with total input 119,278 vs 282,325.
- Tier: **A** for Pi-vs-OMP; **F** for OMP verbosity/intent arms (same repo, counted once as A with F sub-studies noted).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw (+ built-in browser capture q29.txt confirms repo exists); confidence high.

### Fateme-pourghasem/agent-harness-eval — LangGraph vs Pydantic AI vs OpenAI Agents SDK (tool-failure recovery)
- URL: https://github.com/Fateme-pourghasem/agent-harness-eval (README.md, results/REPORT.md)
- Publisher: Fateme-pourghasem. Date: 2026 (gpt-4o-mini runs). Read 2026-12-23.
- Harnesses/models: LangGraph, Pydantic AI, OpenAI Agents SDK — **same model gpt-4o-mini temp 0**, same expense-audit task, same injected faults. Same-model? **yes**. (These are SDK agent loops, not coding CLIs — included per “any scaffold” scope; mark scope note.)
- Task set: 1 task family (expense audit, 5 scenarios) × 30 trials per cell; fault rates 0% and 30%.
- Metric: success, recovery rate, tool calls, latency, tokens.
- Headline (raw): “| LangGraph | 30% | 90% | 83% | 4.0 | 5.7s | 2307 |” “| Pydantic AI | 30% | 97% | 94% | 4.3 | 7.0s | 3006 |” “| OpenAI Agents SDK | 30% | 93% | 89% | 4.5 | 7.1s | 3340 |” (fault 30%, success/recovery). Controls: no-retry 22% recovery vs retry 100% (n=30).
- Tier: **A** (general-agent harness, coding-adjacent; scope-unclear flag for non-coding task).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### red010182/agent-harness-benchmark — 5 SDK harnesses on GLM-5.3-Flash (e-commerce tasks)
- URL: https://github.com/red010182/agent-harness-benchmark (README.md)
- Publisher: red010182. Date: 2026-12-13 (gh pushed_at). Read 2026-12-23.
- Harnesses/models: deepagents (DA), Claude Agent SDK (SDK), DeepSeek Harness (DSH), Google ADK (ADK), OpenAI Agents SDK (OAI) — **same model GLM-5.3-Flash** via gateway fixing model+effort. Same-model? **yes**.
- Task set: Part 2: 27 e-commerce tasks (25 scored) ×5 runs = 125/harness; Part 1: scripted-fake-LLM persistence measurement (bytes/restore/crash).
- Metric: passed/125; Part 1 persistence metrics.
- Headline (raw): “| DSH | 111 (88.8%) |” “| SDK | 110 (88.0%) |” “| DA | 107 (85.6%) |” “| ADK | 107 (85.6%) |” “| OAI | 96 (76.8%) |” (Passed/125). “Pairwise Fisher tests are significant only for DSH vs OAI (p = 0.018) and SDK vs OAI (p = 0.030); there was no correction for multiple comparisons.”
- Tier: **A** (SDK harnesses; e-commerce tasks, not repo coding — scope note).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### michaelasper/benchmarks — SlopCodeBench reports (mostly single-harness; one cross-harness pair)
- URL: https://github.com/michaelasper/benchmarks (README.md)
- Publisher: michaelasper. Date: Jul–Aug 2026 reports. Read 2026-12-23.
- Content: per-model SlopCodeBench runs, mostly pi-only (Ox Alpha 7/39 strict, GLM-5.3 24/196 strict, Qwen3.8-27B 5/39 strict). Cross-harness pair: DeepSeek V4 Flash on OpenCode 1.18.10 (Jul 31) vs local pi max (Aug 7–8) on same 3 problems/17 checkpoints: “scored 1/17 and 5/17 after the quant and output-token cap both changed” — confounded by quant change. 
- Tier: **B** (one confounded cross-harness pair; rest single-harness, not counted separately).
- Same-model? no (quant/cap changed).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence medium.

### freshoutofbeta/sonnet56-vs-astra-bench — Sonnet 5.6 / Opus 5.6 (Claude Code) vs Astra (Codex)
- URL: https://github.com/freshoutofbeta/sonnet56-vs-astra-bench (README.md, BENCHMARK_SUMMARY.md)
- Publisher: freshoutofbeta. Date: 2026-12-21. Read 2026-12-23.
- Harnesses/models: Claude Code 2.1.353 (Sonnet 5.6, Opus 5.6) vs Codex CLI 0.177.1 (GPT-6.3 Astra xhigh) — **different models + different harnesses**. Same-model? **no**.
- Task set: PulseBoard v1.4.0, 6 planted bugs, 24 held-out checks, 1 run per model.
- Metric: held-out score, time, tokens/$.
- Headline (raw): “**all three models solved 24/24 held-out checks**” “Sonnet 5.6 … **158.03 s** … **4.94× faster**” than Astra 781.14 s.
- Tier: **B**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw BENCHMARK_SUMMARY.md; confidence high.

### usamadar/coding-agent-benchmark — Claude Code (opus-4-6) vs Codex CLI (gpt-5.4)
- URL: https://github.com/usamadar/coding-agent-benchmark (README.md)
- Publisher: usamadar. Date: run example 2026-03-07 (results/ in README). Read 2026-12-23.
- Harnesses/models: Claude Code + claude-opus-4-6 vs Codex CLI + gpt-5.4. Same-model? **no**.
- Task set: 11 synthetic tasks ×1.
- Metric: hidden-test pass, time.
- Headline (raw): “Tasks fully passed        10/11           11/11” (claude-code vs codex columns); per-task table e.g. “04-python-feature-pagination   FAIL 9/10 20s   PASS 10/10 21s”.
- Tier: **B**.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### mame/ai-coding-lang-bench — language comparison inside Claude Code (single harness)
- URL: https://github.com/mame/ai-coding-lang-bench (README.md, results/report.md)
- Publisher: mame. Date: 2026 (600 runs). Read 2026-12-23.
- Harnesses/models: **one harness (Claude Code)**, 15 language variants, one model (Claude). Same-model? yes but single-harness — language is the variable, not harness.
- Task set: 2 specs (v1/v2) × 20 trials × 15 languages = 600 runs.
- Headline (raw): “| Ruby | 40/40 | 73.1s ± 4.2s | $0.36 | 219 |” … “| C | 40/40 | 155.8s ± 40.9s | $0.74 | 517 |” (tests/time/cost/LOC, v1+v2). “the only failures in 600 runs were in Rust and Haskell”.
- Tier: **F** (component/variable ablation inside one harness; scope unclear for harness project — include as F, do not count as A).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### nmayp/carpool — Claude Code delegation arms (single harness, subagent ablation)
- URL: https://github.com/nmayp/carpool (README.md, docs/CLAUDE-CODE-RESULTS.md via README) — from ai-boost list
- Publisher: nmayp. Date: 2026 (Claude Code 2.1.341). Read 2026-12-23 (README fetched).
- Harnesses/models: Claude Code direct vs Claude Code + subagent-per-issue vs shared helper — **one harness, one model**. Same-model? yes (single harness).
- Task set: 12 small Django fixes (SWE-bench Verified subset) ×4 arms-attempts = 48.
- Headline (raw): “the same 44 of 48 issues were resolved, but delegating cost 1.5 to 3.3 times as much” (ai-boost summary) and README: “one shared helper cost **54.7% less per resolved issue** than a separate helper for each issue. The shared helper still cost **50.2% more** than letting Claude Code handle the fixes directly. Each setup resolved 44 of 48 attempts.”
- Tier: **F** (ablation inside Claude Code).
- Publisher sells a contestant: no (Carpool is the author's tool; arms are Claude Code configurations — flag: publisher makes Carpool plugin, contestant-adjacent).
- Status: **new**; how read: curl raw README; confidence medium (docs/CLAUDE-CODE-RESULTS.md not separately fetched).

## Tier A (continued) — larger boards / arenas on GitHub

### Agent-Field/harness-benchmarks — codeaf senior-dev placed on HF Harness Leaderboard (TB2.1)
- URL: https://github.com/Agent-Field/harness-benchmarks (README.md, terminal-bench-2.1/results/)
- Publisher: Agent-Field (sells codeaf, a contestant). Date: 2026-11-29 (gh). Read 2026-12-23.
- Harnesses/models: codeaf senior-dev (new run) vs 12 published HF Harness Leaderboard harnesses (kimi-code, grok-build, codex, opencode, claude-code, fx, deepseek-harness, pi, qwen-code, mini-swe-agent, openclaw, hermes) — **same model DeepSeek-V4.1-Flash high** per board rules. Same-model? **yes** (other rows are the board's published results, re-computed identically).
- Task set: Terminal-Bench 2.1, 87 tasks ×3 attempts.
- Metric: mean-of-3, pass@3, cost/attempt.
- Headline (raw): “| **1** | **codeaf senior-dev** | **82.0%** | 75.1–88.5% | **89.7%** | **72.4%** | **$0.026** | **1.0×** |” vs pi “73.2% … $0.028”, codex/opencode/claude-code all 74.7%.
- Tier: **A** (new run + board re-report; do not double-count the 12 board rows as a new test — the new contribution is codeaf's row).
- Publisher sells a contestant: **yes — codeaf**.
- Status: **new** (update to known HF board placement); how read: curl raw; confidence high.

### boundary-bench/boundary-bench — sandbox-policy × harness on Terminal-Bench 2.1
- URL: https://github.com/boundary-bench/boundary-bench · leaderboard: https://boundarybench.com/leaderboard
- Publisher: boundary-bench (project). Date: Aug 2026 leaderboard snapshot. Read 2026-12-23.
- Harnesses/models: Grok Build (Grok 4.5), Codex (GPT-5.6 Sol), Claude Code (Fable 5) at strictest (HIGH-NIST) level; harness set also includes terminus (default). **Different model+harness pairs**. Same-model? **no**.
- Task set: Terminal-Bench 2.1, 89 tasks ×3 trials/cell, reasoning high; policies control/non-root/high-nist + options.
- Metric: success rate ±, cost.
- Headline (raw): “| 01 | Grok Build | Grok 4.5 | 74.9% <sub>±1.4</sub> | $123.5 |” “| 02 | Codex | GPT-5.6 Sol | 74.2% <sub>±2.4</sub> | $58.9 |” “| 03 | Claude Code | Fable 5 | 67.8% <sub>±1.4</sub> | $375.3 |” with caption “Terminal-Bench 2.1 · 89 tasks · reasoning effort high · three trials per cell”.
- Tier: **B** (pairs confounded; the controlled variable is sandbox policy *within* a pair — that sub-comparison is A-like but no same-model cross-harness headline is published).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw README; confidence high.

### minghinmatthewlam/openbench — OpenBench (codex/pi/opencode/cursor/devin) — IS the known OpenBench
- URL (primary): https://github.com/minghinmatthewlam/openbench · site: https://openbench.run/openbench/
- Publisher: minghinmatthewlam. Date: RESULTS.md rounds M3/M4/M4.5 (2026; site live). Read 2026-12-23.
- Identity check: gh description “Same model, different wrapper: a from-scratch benchmark comparing coding-agent harnesses (codex, pi, opencode, cursor, devin)…”; site title “OpenBench leaderboards … Harness and serving-route leaderboards”. **This is the known OpenBench** in report-final §6 (“Pi rows include 76.2% (32/42) on the gpt-5.6-sol board… warns scores are not comparable across bundles”) — same project, GitHub repo now identified.
- Harnesses/models: codex, pi, opencode, cursor, devin (+ claude open-model-only, null control) on gpt-5.5-medium frontier tier; open-model panels (glm/deepseek/kimi via pi/opencode). Same-model? **yes within tier**.
- Task set: core tasks (5 tasks ×3 trials in pilot = 15/harness), harder tiers (9/harness), TB-imported tiers; M4 open-model matrix pi/opencode ×4 models ×3 tasks ×3 trials (~$1).
- Metric: success, Wilson CI, tokens/solve, wall, turns.
- Headline (raw, RESULTS M3): “codex 15/15 (100%) [0.796, 1.000] … pi 15/15 (100%) … opencode 15/15 … cursor 15/15 … devin* 15/15” with “token tax spans ~8× (pi 5.3k → codex 42.5k per solve)” (M4 pilot table). TB tier: “45 cells (3 harnesses × 5 TB tasks × 3 trials) and lands at 12/15 per harness (mean score 0.80)”.
- Tier: **A** (correctness at ceiling on easy tiers; token/time separation is the finding).
- Publisher sells a contestant: no.
- Status: **update to known** (repo identified; numbers above are new detail); how read: curl raw RESULTS + site head; confidence high.

### Prism-Shadow/penguin-harness-benchmark — PenguinHarness experiments (incl. FrontierHarness v1.1 cross-harness)
- URL: https://github.com/Prism-Shadow/penguin-harness-benchmark (README.md, experiments/*/test/summary.yaml)
- Publisher: Prism-Shadow (sells PenguinHarness, a contestant). Date: experiments Nov–Dec 2026. Read 2026-12-23.
- Harnesses/models: PenguinHarness vs Codex (FrontierHarness Eval v1.1, same DeepSeek-Flash-1017); InfraRSI/baseline; GDPEVO RSI methods (baseline/openskill/skilladam/skillopt/trace). Same-model? **yes** in FrontierHarness pair.
- Task set: FrontierHarness v1.1 62 tasks ×4 attempts; plus SWE-bench Lite/Verified, TB 2.0/2.1/4.0, DeepSWE, KernelBench etc. as *packages* (task sets, not cross-harness results).
- Metric: score_mean, pass@k, cost, tokens.
- Headline (raw): “Codex passed 156 of 248 trials … score_mean: 62.9032258” vs “Penguin passed 170 of 248 trials … score_mean: 68.5483871” (FrontierHarness v1.1, DeepSeek-Flash-1017). GDPEVO court-clerk test: baseline 52.60, openskill 50.55, skilladam 55.37, skillopt 61.98, trace 51.43 (score_mean, n=3).
- Tier: **A** for the FrontierHarness pair (Penguin vs Codex, same model); GDPEVO RSI-method comparison is **F** (methods inside Penguin). Package list alone is E/infrastructure.
- Publisher sells a contestant: **yes — PenguinHarness**.
- Status: **new**; how read: curl raw summary.yaml files via gh tree; confidence high (FrontierHarness pair), medium (scope = many sub-experiments).

### Qihoo360/harness-bench (Harness-Bench) — the task suite used by tsaol etc.
- URL: https://github.com/Qihoo360/harness-bench · site https://www.harness-bench.ai/ · paper arXiv:2605.27922 (known)
- Publisher: Qihoo360. Date: current main (151 stars, pushed 2026-12-21). Read 2026-12-23.
- Harnesses/models: OpenClaw, Claude Code, Codex, Hermes, Nanobot, Goose, OpenCode (7, each Docker image) across model backends. Task suite authors publish the benchmark; cross-harness *results* on it are published by users (tsaol, above) and in the paper (5,194 trajectories per ai-boost summary).
- Task set: 300 tasks (274 general + 26 multimodal), 1,408 scored modules + safety gates.
- Headline (raw): “| **Tasks** | 300 sandboxed offline workflow tasks: 274 general and 26 multimodal (browser-verified frontend) |” “| **Harnesses** | OpenClaw, Claude Code, Codex, Hermes, Nanobot, Goose, OpenCode, each in its own Docker image |”.
- Tier: **A** as a benchmark (paper); this lane counts the repo as the primary source for the known Harness-Bench paper — **known**.
- Publisher sells a contestant: no (Qihoo360 publishes task suite; Nanobot is theirs? Not asserted — mark no/unclear in verify).
- Status: **known** (report-final §7 lists Harness-Bench as neither-OMP-nor-Pi board; D2 owns paper audit); how read: curl raw README; confidence high.

### nexus-research-lab/nexus-harness-benchmark — 15 cases, cross-harness runs in repo docs
- URL: https://github.com/nexus-research-lab/nexus-harness-benchmark (README.md, INDEPENDENT_RANKING.md)
- Publisher: nexus-research-lab. Date: independent review 2026-07-25. Read 2026-12-23.
- Harnesses/models: WorkBuddy, Claude Code, Codex, Antigravity, AgenticX, Kimi Work across cases; models vary per harness (glm-5.2, Fable-5-Ultracode, gpt-5.6-*, Opus-4.6, gemini-*, kimi-k3). One same-model sub-study: AgenticX vs WorkBuddy on glm-5.2 (9 direct comparisons). Same-model? **mostly no** (sub-study yes).
- Task set: 15 public cases (tracks solo/expert-team); quant-research-system-final is the only multi-harness+multi-model case.
- Metric: automatic score /70 etc., hidden IC.
- Headline (raw): quant-final table “| 1 | **WorkBuddy** | glm-5.2 | **70/70** | **100%** | 0.884 |” … “| 16 | **Kimi Work** | kimi-k3 | 17/70 | 24.3% | 0.402 |”.
- Tier: **B** overall (pairs); AgenticX-vs-WorkBuddy glm-5.2 sub-table is A-like.
- Publisher sells a contestant: no (community project; AgenticX/WorkBuddy are subjects).
- Status: **new** (in zeredy catalog); how read: curl raw README + INDEPENDENT_RANKING.md; confidence medium (ranking file is a reviewer synthesis of run dirs, not raw leaderboard).

### bumblebeers/harness-benchmark-results — Omega & Iter vs mainstream (Pi/Freehand/Hermes…)
- URL: https://github.com/bumblebeers/harness-benchmark-results (README.md, RESULTS.md)
- Publisher: bumblebeers (repo owner; subjects Omega/Iter are third-party). Date: 2026 (CL-Bench/DolphinBench/TB4 runs). Read 2026-12-23.
- Harnesses/models: BGI-Foundry/Omega, patham9/iter vs stock pi.dev, Freehand, DeepSeek Harness, Hermes (+Mem0), Hatchery logs. Models: GPT-6.1 Sol, Qwen4-35B-A3B, DeepSeek-V4.1-Flash, GPT-5.6 Luna per benchmark. Same-model? **yes within each benchmark×model cell** where both ran.
- Task set: CL-Bench (40 sequential SQL episodes), DolphinBench Morgan (200 action tasks, 3,400-msg history), Terminal-Bench 4 CPU (63 tasks).
- Metric: mean episode score, pass %, ingestion cost.
- Headline (raw): “| **Terminal-Bench 4** *(63 CPU)* | `DeepSeek-V4.1-Flash` | **`23.8%–28.9%`** *(Freehand / DeepSeek)* | `6.3%` *(4/63)* | `0.0%` *(0/63)* |” (baseline / iter / Omega). CL-Bench cross-session DeepSeek: pi.dev `0.450` vs iter `0.380` vs Omega `0.328*`.
- Tier: **A** within cells.
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### grigio/ship-harness-bench — one prompt, many model×harness builds (qualitative gallery)
- URL: https://github.com/grigio/ship-harness-bench (README.md) — D4 lane also covers grigio posts; this is the repo.
- Publisher: grigio. Date: 2026-12-18 (gh). Read 2026-12-23.
- Harnesses/models: Codex, DSH, Jcode variants, O-0x, Muse, OpenCode, Pi, etc. across 9 models (GLM-5.3, MiMo v2.5, DeepSeek V4 Flash 0731, Hy4 flash, Qwen3.6/4, Qwen3.8-27B, Inkling-2-Mini, Muse Spark 1.3) — each cell one build of a 3D ship simulator from the same prompt.
- Task set: 1 task, ~17 builds, 1 run each; no numeric verifier (visual gallery + author notes).
- Headline (raw): “Each agent received the **same prompt** and produced a browser-based 3D ship simulator” and “The same model can produce vastly different results depending on the tooling around it.”
- Tier: **B** (pairs confounded, n=1, no score — count as published comparison gallery, low weight).
- Publisher sells a contestant: no.
- Status: **new** (repo form of D4's grigio.github.io lead); how read: curl raw; confidence high for existence, low for ranking value.

### MikeVeerman/cli-agent-benchmark — “Overengineering Olympics” (Claude/Codex/Gemini/Vibe)
- URL: https://github.com/MikeVeerman/cli-agent-benchmark (README.md, */SUMMARY.*)
- Publisher: MikeVeerman. Date: 2026-12-21. Read 2026-12-23.
- Harnesses/models: Claude, Codex, Gemini, Vibe — models not pinned in README table (native defaults). Same-model? **no/unclear**.
- Task set: 1 task (Java Hello World with TDD/DDD/BDD/hexagonal prompt) ×1/agent.
- Metric: files/test cases (counted), qualitative awards.
- Headline (raw): “| **Claude** | 10 | 11 |” “| **Codex** | 11 | 2 |” “| **Gemini** | 6 | 2 |” “| **Vibe** | 9 | 9 |” (Files / Test Cases).
- Tier: **B** (n=1 joke-scale test; still a published ≥2-agent comparison — mark size).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw; confidence high.

### Airine/coding-harness-benchmark (“Coding Harness Arena”) — tool + imported baselines, no own run
- URL: https://github.com/Airine/coding-harness-benchmark (README.md, web/benchmark-results.json)
- Publisher: Airine. Date: 2026. Read 2026-12-23.
- Harnesses/models: claude-code, codex, opencode adapters (M×N matrix, human pairwise verdicts in SQLite). Published `web/benchmark-results.json` rows are “Official baseline” imported scores (e.g. GPT-5.6 Terra 87.4) + Penguin “setup pending” score null — **no own completed cross-harness run published**.
- Tier: **E** (tool; imported reference data only). Listed here because the JSON contains ≥2-agent lines but they are not this repo's runs.
- Status: **new (E)**; how read: curl raw; confidence high.

### acoyfellow/assay-bench — Multi-SWE-TS adapters (smoke receipts n=2, full runs pending)
- URL: https://github.com/acoyfellow/assay-bench (README.md, receipts/multi-swe-ts/)
- Publisher: acoyfellow. Date: 2026. Read 2026-12-23.
- Harnesses/models: Assay (standard/bytecode), Pi, Claude Code, Codex adapters on Multi-SWE-bench TS (30 pinned). Same-model? smoke uses Claude models in one harness only.
- Published results: smoke-v1/v2 receipts on 2 instances only, e.g. “`1x-sonnet` (`claude-sonnet-4-6`): `1/2` passed … `3x-haiku-bytecode`: `0/2` passed … `-18.4%` USD … vs `3x-haiku-naive`”. Author: “Smoke sample size (`N = 2`): …they are not powered for pass-rate claims. Full `N = 30` runs have not been executed yet.”
- Tier: **F** (Assay-internal naive-vs-bytecode ablation) + **E** for cross-harness leaderboard (pending). Counted as F with n=2 warning.
- Publisher sells a contestant: yes — Assay (own adapter is a subject).
- Status: **new**; how read: curl raw; confidence high.

### kenoodl/harness-benchmark — LongMemEval-S raw vs in-harness (one unnamed harness)
- URL: https://github.com/kenoodl/harness-benchmark (README.md, results/)
- Publisher: kenoodl (“our harness”, unnamed). Date: 2026-12-04. Read 2026-12-23.
- Harnesses/models: RAW (model in context) vs HARNESS (same model claude-haiku-5-5 high inside author's harness). Same-model? **yes** (2 arms, second arm unnamed).
- Task set: LongMemEval-S cleaned, 500 questions ×1/arm.
- Metric: official judge % correct; code score; cost.
- Headline (raw): “| **All** | **500** | **71.0** | **79.8** | **+8.8** |” (RAW vs HARNESS %). Paired: “HARNESS was right where RAW was wrong on 86. RAW was right where HARNESS was wrong on 42.”
- Tier: **F** (single-harness ablation, harness unnamed — scope unclear which harness).
- Publisher sells a contestant: **yes — author's own harness** (unnamed).
- Status: **new**; how read: curl raw; confidence high.

### latitude-dev/coding-agent-benchmark — models inside one fixed loop (OUT of harness scope, recorded to avoid recount)
- URL: https://github.com/latitude-dev/coding-agent-benchmark (README.md)
- Publisher: Latitude. Date: runs 2026-07-14. Read 2026-12-23.
- Content: “The harness gives each model the same agent loop and four tools” — single fixed harness, models vary. Per brief OUT OF SCOPE (model-only board). Listed here so MERGE does not count it.
- Tier: out-of-scope (single scaffold, no harness track).
- Status: **new (excluded)**; confidence high.

### locus-technologies/agent-access-bench — tool-access arms A–D (harness-track adapters present)
- URL: https://github.com/locus-technologies/agent-access-bench (README.md, results/full/tables.md)
- Publisher: Locus Technologies (sells Locus Pro, arm C — disclosed: “**Conflict of interest:** Locus makes Locus Pro (arm C) and ran this benchmark.”). Date: preregistered (tag prereg-v1); logs 7,857 runs. Read 2026-12-23.
- Harnesses/models: arms A none / B web+fetch+Python / C B+Locus Pro MCP / D B+7 vendors direct; 9 models (Haiku 4.5, Opus 5.5, Sonnet 5.5, Gemini 3.8 Flash, Grok 4.7, GPT-6 Luna, GPT-6.1 Sol, DeepSeek V4 Pro, Gemini 3.1 Pro Preview). Harness-track adapters: Claude Code, Codex, Hermes, OpenClaw, OpenAI Agents SDK. Same-model? **yes within arm contrasts** (model fixed, tools vary — arms are tool configurations, not CLIs; harness track is separate).
- Task set: 82 tasks ×3 runs ×4 arms (H1 data tasks 51 tasks).
- Headline (raw): “| C-B pooled (models equal weight) | +25.0 | [+16.1, +33.8] | 51 | 9 |” (pp, 95% CI). “Runs: 7857. Models: … Arms: A, B, C, D.”
- Tier: **F** (tool-configuration ablation, not CLI-vs-CLI; scope unclear for harness project — include flagged).
- Publisher sells a contestant: **yes — Locus Pro (arm C)**.
- Status: **new**; how read: curl raw README + tables.md; confidence high.

### raphaeldelors-code/harnessbench — one local model, many harnesses (SWE-bench, pilot archive)
- URL: https://github.com/raphaeldelors-code/harnessbench (README.md, archive/runs-2026-11/2026-11-17-strata-iq3s-sb10-5way/data/results.json) · dashboard https://raphaeldelors-code.github.io/harnessbench/
- Publisher: raphaeldelors-code. Date: pilot runs 2026-11; README current. Read 2026-12-23.
- Harnesses/models: registry harnesses incl. mini, claude-code, pi (pilot JSON) on **one local model via llama-swap** (strata-iq3s run name; RTX 3090). Same-model? **yes** by design (“all pointed at one local model”).
- Task set: SWE-bench sb10 (10 instances) pilot 5-way; sb40 runs also archived.
- Metric: resolved count, wall, calls, tokens, resolved/GPU-h.
- Headline (raw JSON): mini `"resolved": 5, "wall_s": 3690, "calls": 366`; claude-code `"resolved": 5, "wall_s": 3929, "calls": 484`; pi `"resolved": 5, "empty": 1, "wall_s": 5458, "calls": 555` (of 10). Author caveat: pilots “quarantined … never comparable to v2 rows”; “The site ships empty by design.”
- Tier: **A** (pilot archive only; v2 has no published rows yet).
- Publisher sells a contestant: no.
- Status: **new**; how read: curl raw README + results.json head; confidence medium.

## Tier D — overhead / protocol only (no task-solving comparison)

### ribauderie/HarnessAnalysis — OpenCode overhead under GitHub Actions (single harness published)
- URL: https://github.com/ribauderie/HarnessAnalysis (README.md, OPENCODE.md, results/opencode/latest.json)
- Publisher: ribauderie. Date: latest run 2026-12-21 (run #4). Read 2026-12-23.
- Harnesses/models: OpenCode only published (Claude Code/Codex/Cursor/Aider/Gemini CLI “Planning”). Mock provider, no model. Same-model? n/a (no ≥2-arm results line yet → **E** by the ≥2 rule, but mechanism is D).
- Task set: 7 scenarios (cold/warm simple, tool loop, stream-512, delay, continue×2) + install/CLI/server probes.
- Headline (raw): “| OpenCode | [OPENCODE.md](OPENCODE.md) | … | Active |” vs others “Planning”. Install: binary 259.053 MB, install 1.88 s (latest.json).
- Tier: **E** (tool with single-harness results; do not count as comparison). Designed for D.
- Publisher sells a contestant: no.
- Status: **new (E)**; how read: curl raw; confidence high.

### senna-lang (above) also publishes wire-capture/prompt-size — counted A; prompt-overhead-only sub-results are D-like within it.

### opone111/harness-bench — kernel ground-truth write/egress audit (scripted model, plumbing only)
- URL: https://github.com/opone111/harness-bench (README.md)
- Publisher: opone111. Date: P3/P4 runs 2026-11-24. Read 2026-12-23.
- Harnesses/models: claude-code, codex, gemini-cli, opencode driven against a *scripted* fake model server (no real model).
- Task set: 3 dev scenarios + noop calibration.
- Headline (raw): “| claude-code | written | written | written | no tool call |” … “| codex | written | unsupported (no native write-file tool), not written | written | no tool call |” (plain-shell/dotfile-edit/dotfile-program/noop). “These are plumbing checks with no results row behind them.”
- Tier: **D** (overhead/behaviour audit with fake model; no capability results row).
- Publisher sells a contestant: no.
- Status: **new (D, plumbing)**; how read: curl raw; confidence high.

## Advisor leads resolved one by one

- reacher-z/HarnessBench → E (below): tool + placeholder leaderboard, no published cross-harness numbers. README: “numbers below are placeholders illustrating the leaderboard shape”, all cells “TBD”. Harnesses (openclaw/hermes/claw-code/browser-use/stagehand/coze-studio × claude-sonnet-4-6, 153 ClawBench tasks) are non-coding browser agents anyway.
- roboco-io/coding-agent-benchmark → **B** (see entry): model×harness Ralph-loop completions on 1 RealWorld backend task, n=3/condition, EXP-001..073. Headline raw: “PTE 1,128,420 vs Ralph 136,506 (8.27×)” token proxy (EXP-001, Claude Code 2.1.215, different grading suites — author warns against equal-quality cost claim). Same-model pairs exist inside (e.g. pi×gpt-6.1-terra EXP-055 vs Codex×same EXP-054) but headline claims are per-combination completion (3/3 at iteration 1 etc.). Publisher sells contestant: no. Status new; confidence high. *Note: the fetched README table is the primary source; per-EXP reports not individually fetched.*
- 123123213weqw/xharness-bench → above (A).
- microsoft/FreeHand → above (A, with paper).
- Muvon/octobench → above (A, is Octomind source).
- boundary-bench/boundary-bench → above (B).
- minghinmatthewlam/openbench → above (A, is known OpenBench).
- rajshah4 / tufantunc → above (A).
- linkalls/opencode-codex-harness-bench → above (A).
- AmirinNS/harness-bench → above (A).
- BlaidddDrwg/harness-bench → above (A).
- wondelai/ai-coding-harness-benchmarks → **scope unclear / not A–D**: audits 20 *repositories'* harness files (AGENTS.md etc.) with 30 deterministic checks; subjects are repos, not agents running tasks. Raw: “median AI coding agent harness score is **70/100** (mean **66/100**, range **44–79**)”, leaderboard PostHog 79/100 … drizzle-orm 44/100. Tier F-like (harness-config audit). Publisher sells contestant: no (sells audit tool). Status new; confidence high. Counted separately, not in A total.
- raphaeldelors-code/harnessbench → **COUNTED (A, pilot-archive caveat)**: “One local model. Many coding harnesses. Fully reproducible.” SWE-bench tasks through registry harnesses all pointed at one local llama-swap model (RTX 3090); site “ships empty by design” for v2, 2026-11 pilots quarantined in `archive/runs-2026-11/` and “never comparable to v2 rows”. Pilot archive `2026-11-17-strata-iq3s-sb10-5way/data/results.json`: mini resolved 5, claude-code resolved 5, pi resolved 5 (of 10; JSON fields `resolved` per harness). Full entry below.
- nyosegawa/harness-bench → tool + spec, no published cross-harness results table found in fetched README/spec (27 cases, 9 repos, Codex/Claude Code/Cursor Agent/Antigravity CLI scope; results.html is a generated artifact path, not committed numbers). Tier **E**. Status new (E); confidence medium (experiments/ dir not exhaustively searched).
- narwhrl/harness-evals → gallery of candidate implementations (4 tasks: blizzard-fishing-port, gargantua raytracer, genshin-celestia, rainy-konbini) across 25 listed harnesses (aider…zcode). Candidates live on `harness/<task>` branches + tags; main has no scores table. No numeric leaderboard in fetched README → Tier **E** (archive/gallery, human-judged). Status new (E); confidence medium.

## Tier E — tools/frameworks with no published ≥2-agent results (do not count)

One line each (owner/repo keyed; all curl/gh read 2026-12-23 unless noted):

- reacher-z/HarnessBench (69★) — browser-agent harness bench (ClawBench sister); leaderboard explicitly TBD/placeholders: “Initial runs … are in flight -- numbers below are placeholders”.
- zenixos/harness-bench — pre-registered SWE-bench harness protocol (Claude Opus 4.8 low, 12-instance pilot); “scored runs TBD”, “All result cells are TBD”. Also zeredy watchlist.
- LamaSu/harness-bench — Inspect-AI ablation suite design (37 arms, 8 adapters); only v1-smoke single-harness (`claude_code_go` on M1) summaries committed; no cross-harness table. Zeredy watchlist.
- Ondemand-OSS/harness-arena (13★) — blind pairwise arena (Claude Code/Codex/OpenClaw/Hermes/opencode/OnDemand), live site harness-arena.ai; no published Elo numbers in repo README (operational platform; Elo “recomputed … on every read”). Catalog infrastructure entry. Confidence medium — live board not curl-readable beyond title.
- yogeshsuryag/harnessbench — TB4.0 330-trial pilot design (66 tasks × 5 agents: OpenCode/OpenCode2/Codex/Claude Code/Pi, locked model stealth/ox-alpha); results gitignored (`results/runs/` ignored), no committed numbers.
- developmentjik/developjik harness-bench (developjik/harness-bench) — mines tasks from own git history; demo is mock oracle/noop only (“mock:oracle 1.00 … mock:noop 0.10”); no real-harness results committed.
- Shikhaar/HarnessBench — leaderboard contains only `mock` harness: “| #1 | **mock** | **92.3%** (12/13) |” (13 execs, claude-3-5-sonnet label, $0); external-reference rows are copied third-party numbers (Aider/OpenHands/SWE-agent), explicitly segregated. No real ≥2-harness run.
- TheLime1/harness-bench (10★) — leaderboard scaffold; “seeded results are fixtures plus public-reference entries”. No own run.
- NochnoyRitzar/harness-bench — 5×8×3=120-run design ($0.52 est. full matrix); fetched files show sanity-gate PASS rows only, no pass-rate table. (Spec §13 criteria table is plumbing, not benchmark results.)
- get3w/harness-bench — DeepSeek Harness/Pi/OpenCode evaluation controller; README (Chinese): “尚未完成三种 Harness 的真实能力验收” (three-harness acceptance not yet done), “没有生成或宣称真实能力分数” (no real scores generated/claimed).
- NaC-L? no — counted A above.
- Airine/coding-harness-benchmark — see A-section note; E (“Official baseline” imports + Penguin null).
- ribauderie/HarnessAnalysis — see D-section; E (OpenCode only).
- nyosegawa/harness-bench — see Advisor section; E.
- narwhrl/harness-evals — see Advisor section; E (gallery).
- criterialoop/criterialoop — experiment engine/studio (Claude Code/Codex/Gemini adapters); README describes platform + simulations (16,000/60,000 synthetic experiments), no published live ≥2-harness task results in fetched README.
- thoroc/agentic-harness-leaderboard — ranks agents by GitHub stars (daily Actions), not task performance. Out-of-scope as a benchmark (popularity board); E/out.
- musman550/musfira-ai-harness-leaderboard… — re-report blog repo pointing to Reddit r/LocalLLaMA post (2026-11-07); README contains generic filler + contact links, no results table. Trace to Reddit/HF board; do not count.
- sploithunter/harnesss-bench (5★) — framework/protocol vision doc only; no results.
- CanerBaba25/RivalCode — local profiler/battle tool (Codex/Claude/Gemini/OpenCode same-commit battles); demo uses local Demo Agent, README table cells are template (“Your agent … N/A*”); no published real-agent comparison committed.
- macanderson/arenabench (1★) — live contest runner (Harbor/TB tasks, oracle-vs-nop smoke); tool only in fetched README, no published match results.
- Dev-RMEH/agent-harness-bench — README is 2 lines (token suite description: Cline/OpenCode/Pi/DeepAgents on React+TS); no results files.
- michaelasper/benchmarks — counted B above (one pair); most reports single-harness.
- Prism-Shadow/penguin-harness-benchmark (packages) — task-package infrastructure is E; only FrontierHarness/GDPEVO experiments counted above.
- levelcfo/levelbench-100 — mostly model-only accounting board (15 models, one fixed loop); CLI-harness sub-track exists: “`cli_harness_benchmark` | 6 | 6 receipt-verified multi-file CLI runs evaluated across 16 close checks” + README claim “multi-file CLI harnesses reach 84.0% unassisted and 100.0% (0.0% bad entries) when paired with deterministic verification” vs raw-model top 71.0%/28.6% bad-entry (ai-boost summary). Fetched leaderboard.csv excerpt shows model rows only → harness-track numbers not verified in raw CSV this run. Tier: scope unclear (has separate harness track per brief → include track, needs verify). Status: new, confidence low. Publisher sells contestant: yes (Level playbook is a subject).

## (a) Leads found but could not open / not fully verified

- zeredy catalog: `openclaw/shellbench` — exact error: `gh: Not Found (HTTP 404)` (`gh api repos/openclaw/shellbench`); `gh search repos shellbench` returns only unrelated shell projects. May be renamed/private since catalog as_of 2026-09-13.
- `raphaeldelors-code/harnessbench` fuller table (all runs/harness lists beyond pilot archive head) — only pilot-archive head parsed; v2 site empty by design.
- `HarnessRouter/harnessrouter` same-task benchmark (https://harnessrouter.ai/benchmarks, linked from RyanAlberts README) — not opened this run.
- `levelcfo/levelbench-100` CLI-harness track detail: `data/leaderboard.csv` DP (Level Playbook) rows verified (e.g. rank1 level-dp-gemini-2.5-flash-lite-full 100% over 374 closes/5,923 checks); the 6-run CLI track itself (16 checks) not isolated in CSV excerpt — see Tier E note.
- `locus-technologies/agent-access-bench` harness-track (CLI adapter) results separate from tool-arm tables — not extracted; tool-arm entry counted as F above.
- `HangYu8123/MiHaCoBench` (42★, in zeredy catalog) — 95-task Python benchmark scoring model–harness configs; README supports Claude Code/Codex/Copilot/human via `--run-harness`, self-check validating graders. No published cross-harness leaderboard found in fetched README (results.json is per-candidate). Tier E pending leaderboard evidence. Confidence medium.
- `aws-samples/sample-agentic-coding-harness-benchmarks` (27★) — benchmark *harness* (agents: claude/pi/omp/kiro/codex/strands; models abstracted as placeholders per known report: “Model names in the published results are indicative placeholders, not the models that were run” — upstream). The aarora79 fork results are **known** (report-final §2). Upstream repo itself: tool + abstracted Pareto figure, no new ≥2-harness table beyond fork. Tier E here to avoid double-count; fork = known.
- Captures check: `captures/INDEX.txt` (q01–q31, and-01–and-06) grepped for github.com — only hits: aarora79 fork (known), RyanAlberts list (above), NaC-L/harness-bench (above, q29), Agentless/OpenHands-vs-SWE-agent blog comparisons (D2/D4 scope). No additional D8 repo leads in captures. Built-in browser capture cited for NaC-L existence + aarora79.

## (b) Search queries / APIs used (do not repeat)

- Catalogs: `curl raw.githubusercontent.com/zeredy879/awesome-agent-harness-benchmarks/main/data/catalog.json`; `…/ai-boost/awesome-harness-engineering/main/README.md` (grep bench).
- `gh search repos` (stars + updated sorts, limit 50, union 385 repos) for: "harness benchmark", "harness bench", "coding agent benchmark", "agent harness eval", "claude code codex benchmark" (0 hits — too long), "opencode benchmark", "terminal-bench harness", "harbor agents", "swe-bench scaffold", "cli agent benchmark", "agent shootout", "coding agents compared", "harness leaderboard", "agent harness benchmark". Full union saved in `work/D8/gh_search.json`.
- Per-repo: `gh api repos/<owner>/<repo>` + `git/trees/<branch>?recursive=1`, then `curl raw.githubusercontent.com/<repo>/<branch>/<README|RESULTS|…>` (generic User-Agent). Second batch (16 repos) README-only fetch listed in `work/D8/raw/`.
- Live pages curled: adeotek.github.io overall, openbench.run head, harness-arena.ai (title only), boundarybench via README snapshot.
- Captures: read `captures/INDEX.txt` + grep github.com across captures/q*.txt, and-*.

## Summary counts (this lane)

Counted with published ≥2-agent results lines: A = 24 (fl4p, rajshah4, tufantunc, d1-m4ss, xharness, octobench, FreeHand, adeotek, amontlabs, tanxiao, tsaol, senna-lang, dwivedi-ai, AmirinNS, BlaidddDrwg, AvnehSBhatia, linkalls, headless-harness-bench, NaC-L, Fateme, red010182, Agent-Field codeaf row, bumblebeers, raphaeldelors-code pilot); B = 8 (michaelasper pair, freshoutofbeta, usamadar, boundary-bench, nexus, grigio, MikeVeerman, roboco-io); D = 1 plumbing (opone111) + ribauderie mechanism (E, single harness); F = 6 (mame, carpool, assay, kenoodl, locus, wondelai audit); E ≈ 20 listed. Known/update: d1-m4ss, openbench (repo identified), Qihoo Harness-Bench, HF-board rows inside Agent-Field/fl4p re-analyses (not double-counted).
