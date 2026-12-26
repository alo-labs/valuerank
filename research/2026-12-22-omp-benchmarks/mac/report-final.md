# Coding-agent benchmarks with OMP, Pi, Claude Code or Codex, beyond Artificial Analysis

Pi is Mario Zechner's coding agent ([earendil-works/pi](https://github.com/earendil-works/pi)). OMP is Oh My Pi ([can1357/oh-my-pi](https://github.com/can1357/oh-my-pi), made by Stencil Labs). Arithmetic of mine is marked "(my arithmetic)".

## 1. Short answer

Thirteen tests report OMP numbers next to other agents. Eleven also score plain Pi. Two (Strands, Firment) score OMP against other agents only. In large tests Pi is usually slightly ahead of OMP, sometimes within the stated margin. OMP leads Pi in the Composio Kimi K3 test, the MiniMax test and on two models in the AWS fork. Against Claude Code and Codex, OMP is not clearly ahead in any large test. It beat both in the two small Composio tests, and in the MiniMax test it was within a point of both. Cost and time usually favour Pi.

## 2. Tests with OMP numbers

Rows run from strongest evidence (many tasks, repeated runs, a stated margin) to weakest. Both tables use the same order.

### Table 1: setup and scores

| Test | Setup (models, tasks, runs) | OMP | Pi | Claude Code | Codex |
|---|---|---|---|---|---|
| [Harness Leaderboard (Hugging Face)](https://huggingface.co/spaces/harness-hub/harness-leaderboard) | 5 models (section 3); 195 tasks, 3 attempts each | 48.3% average pass rate over the two benchmarks, group rank =14 | 50.4%, group rank =7 | 51.4%, group rank =7 | 48.5%, group rank =14 |
| [FrontierHarness Eval v1.1](https://runta.com/blog/introducing-frontierharness-eval-v1-1/) | 5 models (section 3); 62 tasks, 4 attempts, 1240 scored per harness | 57.3% (711/1240) | 57.7% (716/1240) | 58.9% (730/1240) | 61.1% (758/1240) |
| [MiniMax Code paper, Table 15](https://arxiv.org/abs/2612.13801) | One M4 checkpoint; 230 tasks, 1 run each | 57.64% | 54.19% | 58.18% | 56.90% |
| [AWS sample fork (aarora79)](https://github.com/aarora79/agentic-coding-harness-benchmarks) | Opus 5, Sonnet 5, Haiku 4.5, plus Qwen3.6-35B FP8 for the Codex pair; 21 tasks, 1 run each | Opus 5 82.83, Sonnet 5 76.97, Haiku 4.5 56.18; FP8 59.23 | Opus 5 77.62, Sonnet 5 72.53, Haiku 4.5 57.26 | not tested | FP8 only: 61.45 |
| [FrontierHarness Eval v1.0](https://runta.com/blog/introducing-frontierharness-eval/) | Kimi K3; 30 tasks, 1 attempt each | 56.7% (17/30) | 60.0% (18/30) | 63.3% (19/30) | 66.7% (20/30) |
| [SoL-Pi paper, Table 1](https://arxiv.org/abs/2609.20519) | GPT-5.6 Sol; EdgeBench, 51 public tasks, runs per task not stated | Avg. Score 26.921 | 44.833 | not in this comparison | 34.738 |
| [Composio Kimi K3 test](https://composio.dev/content/best-ai-agent-harnesses) | Kimi K3; 25 valid tasks, 1 run each (200 scored runs) | 22/25 (88%) | 18/25 (72%) | 19/25 (76%) | 17/25 (68%) |
| [Composio DeepSeek V4 Flash test](https://composio.dev/content/best-agent-harness-deepseek-v4-flash) | DeepSeek V4 Flash; 30 tasks, 1 run each | 17/30 (56.7%) | 20/30 (66.7%) | 16/30 | 16/30 |
| [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | 12 models claimed, 9 in the plotted subset; about 94,000 trials claimed over 8 benchmarks, per-cell counts not given | Per-model means in section 3 | not tested | Per-model means in section 3 | Per-model means in section 3 |
| [Firment record](https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md) | DeepSeek V4 Flash, thinking max; 19 cases, 1 shot each | Weighted score 4.30 | not tested | not tested | 4.88 |
| [YouTube race](https://www.youtube.com/watch?v=aDHajKImwEw) | DeepSeek V4.1 Flash; 3 jobs, 37 checks, 1 run each | 37/37 checks | 37/37 checks | not tested | not tested |
| [Orbi micro test](https://orbi.build/zh/blog/pi-vs-oh-my-pi/) | DeepSeek V4.1 Flash, thinking off; 1 task, 6 runs each | 6/6 tests pass | 6/6 tests pass | not tested | not tested |
| [AI Tech Insights Notebook](https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/) | GPT-6 Luna High; 4 projects, runs per project unclear | Failed 1 test in 3 attempts in one project | Failed on two occasions | not tested | 29/29 tests |

### Table 2: who ran it, versions and limits

| Test | Who ran it | Date | Versions | What limits it |
|---|---|---|---|---|
| [Harness Leaderboard (Hugging Face)](https://huggingface.co/spaces/harness-hub/harness-leaderboard) | Harness Hub (Hugging Face) | Board v0.1.20, read 2026-12-22 | OMP 18.18.3, Pi 1.2.0, Claude Code 2.1.300, Codex 0.162.1 | Hugging Face also makes Oppi, a Pi plugin ranked first on this board. The old Space URL redirects here. |
| [FrontierHarness Eval v1.1](https://runta.com/blog/introducing-frontierharness-eval-v1-1/) | Runta / FrontierHarness | 2026-11-17 | OMP 18.12.6, Pi 1.4.0, Claude Code 2.1.308, Codex 0.164.0 | The 61.9% headline figure is ZCode alone. FrontierHarness Arena is a 25-task re-score of v1.1 and is not counted as its own test. |
| [MiniMax Code paper, Table 15](https://arxiv.org/abs/2612.13801) | MiniMax | 2026-12-08 | OMP 18.2.7, Pi 0.80.7, Claude Code 2.1.280, Codex 0.153.4 | MiniMax sells the M4 model and MiniMax Code, which ranks third in its own table. Single snapshot. |
| [AWS sample fork (aarora79)](https://github.com/aarora79/agentic-coding-harness-benchmarks) | Fork owner, from AWS sample code | Judged 27 to 31 Aug 2026 (OMP and Pi pairs); FP8 pair judged 10 and 11 Sep 2026 | OMP v18.0.10 (stated in docs only); Pi and Codex not stated | The upstream AWS sample repository says "Model names in the published results are indicative placeholders, not the models that were run." The fork's files read carry no such notice, so the model names may not be the real models. The judge is OpenAI GPT-5.6 Sol run through Codex, and Codex is a contestant in the FP8 pair. The FP8 pair is kept out of the fork's charts. See the note after Table 2. |
| [FrontierHarness Eval v1.0](https://runta.com/blog/introducing-frontierharness-eval/) | Runta / FrontierHarness | 2026-09-01 | OMP 17.4.0, Pi 0.84.2, Claude Code 2.1.237, Codex 0.148.0 | One task of 30 separates OMP and Pi. Costs are medians, unlike the v1.1 averages (section 4). |
| [SoL-Pi paper, Table 1](https://arxiv.org/abs/2609.20519) | Paper authors | 2026-09-17 | Not stated | The authors built SoL-Pi, a Pi-based harness, and it wins their Table 1. Claude Code appears only in their Table 2 with Opus 5. |
| [Composio Kimi K3 test](https://composio.dev/content/best-ai-agent-harnesses) | Composio (the run owner's Reddit post repeats the numbers) | 2026-08-04 | Not stated | One test only. The Korean page, deuts.org and the Reddit post repeat these numbers. Tasks use Composio MCP tools, and Composio sells tool integration. |
| [Composio DeepSeek V4 Flash test](https://composio.dev/content/best-agent-harness-deepseek-v4-flash) | Composio | Report 2026-08-11; pi-vs-omp page 2026-09-01 | Not stated | Pi ran on high reasoning, not max, and 24 of 30 Pi trials used the official DeepSeek API. Composio's main report page (the linked test) says "OMP had the highest comparable pass rate" while its table puts Pi first (66.7% against 56.7%). This is not a contradiction: the same page says Pi "used a different reasoning setting, and it used two model providers. This limits a direct comparison." The OMP and Pi rows are repeated on the [pi-vs-omp page](https://composio.dev/content/pi-vs-omp), which carries the high-reasoning and API warning but not the "highest comparable" sentence. |
| [Strands Harbor analysis](https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice) | Strands (AWS) | Posted 2026-10-13, data snapshot 2026-09-17 | Not stated in the blog post or its embedded sheet | Strands makes its own harness, which wins its own comparison. Terminal-Bench 2.1 is the only coding benchmark inside the six averages, and only inside the averages. Costs are "measured where captured, else inferred". Six cells are substituted from another sheet (1 Claude Code, 4 OMP, 1 Codex), including the ContextBench cell for all four OMP points. |
| [Firment record](https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md) | Firment authors | 2026-08-07 | Not stated | Small vendor record. Firment's own agent scores 4.95 and OMP is last of four. |
| [YouTube race](https://www.youtube.com/watch?v=aDHajKImwEw) | Video author | 2026-12-10 | Pi 1.8.0, OMP 19.4.9, OpenCode 2.5.0 | All three pass everything, so only time, cost and tokens separate them. |
| [Orbi micro test](https://orbi.build/zh/blog/pi-vs-oh-my-pi/) | Orbi blog author | 2026-11-23 | Pi 1.6.0, OMP 19.1.0 | One small task. The author states it cannot show who writes better code on hard tasks. |
| [AI Tech Insights Notebook](https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/) | Blog author | 2026-10-01 | Not stated | Weak reporting. The same page also gives 96% for Pi and 97% for Codex, which cannot be reconciled with 29/29. Both figures are recorded as a conflict. |

**AWS fork note.** Dataset ("mcp-gateway-registry-v2"), skill ("swe3"), judge ("openai.gpt-5.6-sol" via "codex-exec", high effort), repo ref "1.23.0" and per-task refs are identical on both sides, and 76.97 is a printed row ("| claude-sonnet-5 | 76.97 | 21/21 |"), not derived. Serving instance and context window differ. The fork's page warns "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count, with that warning and the placeholder caveat in Table 2.

**Not counted as tests:**

| Item | Why it is not counted |
|---|---|
| [Hugging Face harness adapters post](https://huggingface.co/blog/harness-adapters-for-all) | Compares OMP with an adapter against OMP without one, with no other agent: "59% versus 41% on Terminal-Bench 2.1, and 48% versus 5% on SWE-bench Pro" (Qwen4-35B-A3B, about 90 Terminal-Bench 2.1 and 40 SWE-bench Pro hard tasks, 32k token budget). |
| Second-hand Reddit measurement | OMP first request 22,643 tokens, falling to 5,900 with a preset; model unnamed; primary source behind a Reddit wall. |
| puq code paper ([arXiv:2612.11850](https://arxiv.org/abs/2612.11850)) | Benchmarks the authors' own OMP fork, with no Pi row. |
| OMP issue count in [arXiv:2612.29384](https://arxiv.org/abs/2612.29384) | 76 screened issues, not a score. |

## 3. Per-model tables

### Harness Leaderboard

Board v0.1.20, read 2026-12-22. The score is the average pass rate over the two benchmarks, Terminal-Bench 2.1 (87 tasks) and DeepSWE v1.1 (108 tasks), 3 attempts each. Ripple (deprecated) is excluded. Averages with 95% intervals: OMP 48.3% (45.7% to 50.9%), Pi 50.4% (47.8% to 53.0%), Claude Code 51.4% (48.8% to 53.9%), Codex 48.5% (46.0% to 51.1%).

Group rank: the board groups harnesses whose scores are statistically tied, and "=7" means tied for 7th place. Pi and Claude Code share =7, OMP and Codex share =14, so OMP sits in a lower group than Pi. No direct OMP against Pi result is published. Board rule (built-in browser capture): "Two harnesses are statistically tied when the 95% confidence interval of their score difference, from a bootstrap over tasks, includes zero."

Per model, all efforts combined:

| Model | OMP | Pi | Claude Code | Codex |
|---|---|---|---|---|
| GLM-5.3-Flash | 56.2% (51.4% to 61.0%) | 61.1% (56.4% to 65.8%) | 60.4% (55.6% to 65.1%) | 47.0% (42.4% to 51.6%) |
| DeepSeek-V4.1-Flash | 61.3% (56.5% to 66.0%) | 68.0% (63.4% to 72.5%) | 69.8% (65.3% to 74.2%) | 69.7% (65.2% to 74.1%) |
| Flint | 22.0% (16.3% to 27.6%) | 25.5% (19.6% to 31.4%) | 23.4% (17.8% to 28.9%) | 25.0% (19.4% to 30.5%) |
| Inkling-2-Mini | 44.4% (37.6% to 51.2%) | 43.8% (37.0% to 50.6%) | 41.5% (34.7% to 48.3%) | 44.3% (37.5% to 51.1%) |
| Qwen4-35B-A3B-FP8 | 57.6% (50.8% to 64.5%) | 53.6% (46.8% to 60.4%) | 61.9% (55.1% to 68.6%) | 56.7% (50.1% to 63.4%) |

OMP is ahead of Pi only on Qwen4-35B-A3B and Inkling-2-Mini.

### FrontierHarness v1.1

Each cell is 248 scored trials (62 tasks, 4 attempts). The post's margin: "But each pass rate has a 95% interval of about ±10 points, so a gap of a few points is a tie."

| Model | OMP | Pi | Claude Code | Codex |
|---|---|---|---|---|
| GLM-5.3 | 54.4% (135/248) | 56.5% (140/248) | 54.4% (135/248) | 57.7% (143/248) |
| GLM-5.3-Flash | 58.1% (144/248) | 58.1% (144/248) | 56.9% (141/248) | 59.3% (147/248) |
| DeepSeek-V4.1-Flash-1017 | 57.7% (143/248) | 61.3% (152/248) | 68.1% (169/248) | 67.3% (167/248) |
| Muse Spark Open | 58.9% (146/248) | 52.0% (129/248) | 52.8% (131/248) | 57.7% (143/248) |
| Kimi-K3 | 57.7% (143/248) | 60.9% (151/248) | 62.1% (154/248) | 63.7% (158/248) |
| All models | 57.3% (711/1240) | 57.7% (716/1240) | 58.9% (730/1240) | 61.1% (758/1240) |

### Strands per-model points

Points are means over six benchmarks (ALFWorld, ContextBench, GAIA, WebShop, tau3-bench, Terminal-Bench 2.1), so no per-benchmark OMP score is published. No plain Pi row. Cells are score / cost per task.

| Model | OMP | Claude Code | Codex |
|---|---|---|---|
| Fable 5 | 81.21 / 1.2912 | 80.94 / 1.8723 | not tested |
| Opus 5 | 82.74 / 1.0189 | 84.60 / 1.0632 | not tested |
| GPT-5.6 Luna | 62.48 / 0.0421 | not tested | 62.66 / 0.0284 |
| GPT-5.6 Sol | 79.13 / 0.7398 | not tested | 76.59 / 0.6283 |

## 4. Cost and time, OMP against Pi

The Harness Leaderboard is one of the tests where OMP was faster than Pi (1581.0 s against 2146.0 s per trial). In most other rows Pi was cheaper, faster or both.

| Test | Measure | OMP | Pi | Note |
|---|---|---|---|---|
| Harness Leaderboard | Cost per trial, all models | 0.1158 | 0.1089 | OMP dearer on four of five models; Flint is the exception (0.194 against 0.2598). |
| Harness Leaderboard | Time per trial, all models | 1581.0 s | 2146.0 s | OMP faster. |
| Harness Leaderboard | Excluded infrastructure failures | 469 | 1539 | |
| FrontierHarness v1.1 | Average cost per task | $0.564 | $0.563 | |
| FrontierHarness v1.1 | Cost per pass | $0.983 | $0.976 | |
| FrontierHarness v1.1 | Average minutes per task | 34.0 | 31.2 | |
| FrontierHarness v1.0 | Median cost per pass | $4.75 | $2.43 | Medians: do not compare with v1.1 averages. The 17/30 against 18/30 gap is one task. |
| FrontierHarness v1.0 | Median time | 6m 46s | 7m 33s | OMP faster. |
| MiniMax | Candidate tokens per task | 23.82M | 17.35M | Paired intervals cover only MiniMax's own harness, e.g. "−0.05 pt [−3.93, +3.76] vs. oh-my-pi" and "ΔQ = −0.59 pt [−3.65, +2.46] vs. Claude Code". No OMP against Pi interval. |
| AWS fork, Opus 5 | Cost per task | $11.95 | $5.83 | Bedrock metered rows only; dollars derived from hardware time are not comparable across rows. |
| AWS fork, Sonnet 5 | Cost per task | $4.6715 | $2.31 | OMP figure printed as "mean_cost_per_task" in the fork's data file. |
| AWS fork, Haiku 4.5 | Cost per task | $0.7648 | $0.54 | Same. |
| AWS fork, FP8 pair | Tokens per task | 10,186,260 | not run | OMP against Codex, not Pi (Codex used 4,850,652): "the paired per-task delta is +2.22 with sd 8.27, a 95% confidence interval of -1.32 to +5.75, and codex ahead on 11 of 21 tasks" (Codex 61.45, OMP 59.23). |
| SoL-Pi, GPT-5.6 Sol | Tokens | 2.2235B | 2.1538B | |
| SoL-Pi | Dollars per point | 1.3347 | 0.5855 | Pi leads by 17.912 points (my arithmetic). Runs per task not stated, so no interval. |
| Composio Kimi K3 | Cost per success | $0.52 | $0.57 | "I ran each task once, and one task changes the pass rate by 4 percentage points, so small differences mean little." |
| Composio Kimi K3 | Median time | 231.7 s | 156.2 s | |
| Composio DeepSeek V4 Flash | Cost per success | $0.103 | $0.028 | "Pi ran on high reasoning instead of max, and 24 of its 30 trials went through the official DeepSeek API instead of OpenRouter." |
| Composio DeepSeek V4 Flash | Median time | 272.4 s | 132.2 s | |
| YouTube race | Total time | 48 minutes | 30 minutes | |
| YouTube race | Total cost | $0.57 | $0.20 | |
| Orbi (1 task) | Average tokens per run | 42,443 | 10,950 | |
| Orbi (1 task) | Average cost per run | $0.00117 | $0.00098 | |

Strands costs are partly inferred (section 3).

## 5. OMP's own edit-format test and outside repeats

These are not agent comparisons. Stencil Labs, OMP's maker, tested three edit formats (patch, replace, hashline) on 16 models, 180 tasks, 3 runs each ([The Harness Problem](https://stencil.so/blog/the-harness-problem), 2026-02-12): "hashline beats patch in 14/16 models" and "Grok Code Fast 1 went from 6.7% to 68.3%". That rise is against patch. Plain replace already scores 66.7% for that model, so hashline's gain over replace is 1.6 points (my arithmetic).

[nwyin/edit-bench](https://github.com/nwyin/edit-bench) says its benchmark and OMP's react-edit benchmark "get opposite answers". Its table lists replace first and hashline second. On OMP's react-edit benchmark hashline was slightly ahead (Haiku 4.5: 75.0% replace, 76.3% hashline). On nwyin's edit-bench replace was ahead (Haiku 4.5: 73.3% and 72.2%; GPT-5.4-mini: 95.0% and 62.2%). Other sites repeat the Stencil table without a new run, so they count once. Pi-only edit work is in section 6.

## 6. Tests with Pi but no OMP

| Test | One line |
|---|---|
| [Artificial Analysis coding-agents index](https://artificialanalysis.ai/agents/coding-agents) | Pi, no OMP. Its two pair pages (claude-code-vs-pi, codex-vs-pi) could not be read, so the index page stands in. GLM-5.3-Flash Max index points 39 (Claude Code), 30 (Pi), 28 (Codex) and GPT-6 Luna Max 22, 21, 26 are derived, not printed, from its component rewards under its simple average rule. |
| [Vals harness benchmark](https://vals.ai/benchmarks/harness-benchmark) (2026-12-09, regraded 2026-12-17) | Pi, no OMP. Opus 5.5 Medium: Pi 63.60% against Claude Code 58.63%. GPT-6.2 Sol Medium: Codex 59.28% against Pi 58.29%. The page states scores fall "within 6 percentage points of each other, around the size of the error bars". |
| [Arena HarnessTax](https://arena.ai/blog/coding-agents-harness-tax) and [paper](https://arxiv.org/pdf/2612.05657) | Pi, no OMP. 7 models in Claude Code, Codex CLI and Pi on SWE-bench Lite and Terminal-Bench 2.0, 30 tasks each, 3 runs each. Quoted line: "Claude Code costs about twice as much as Pi ($1.33 vs $0.67)" for Fable 5 on SWE-bench Lite. |
| [Product Compass Bug Hunt](https://productcompass.pm/p/deepseek-harness-vs-claude-code) (2026-11-05) | Pi, no OMP. DeepSeek V4.1 Flash at max effort, mean planted bugs fixed of 105: Pi 42.2 (5 runs) against Claude Code 39.1 (7 runs). |
| [OpenBench](https://openbench.run/openbench/) | Pi, no OMP. Pi rows include 76.2% (32/42) on the gpt-5.6-sol board and 100.0% (8/8) on its GLM-5.2 board. The site warns scores are not comparable across bundles. |
| [Composio Pi against Codex](https://composio.dev/content/pi-agent-vs-codex) | Pi, no OMP. DeepSeek V4 Pro (0813) at max reasoning, 30 tasks: Pi 21/30, Codex 20/30, Claude Code 19/30. |
| [Composio Bench compare page](https://composio.dev/bench/compare/harnesses) | Pi, no OMP (not re-checked). 30 tool-use tasks, DeepSeek V4 Pro: Pi 17/30, Codex 16/30, Claude Code 15/30; GPT-6 Astra (29 tasks): Codex 22, Claude Code 21, Pi 20. Its DeepSeek V4 Pro counts differ from the Pi against Codex page above (21, 20, 19). These are two sets of figures that could not be reconciled, and both are recorded. |
| [NullPilot on Habr](https://habr.com/ru/articles/1119324) (2026-12-13) | Pi, no OMP (not re-checked). 240 runs, Pi 1.8.0 against OpenCode and DeepSeek Harness; CSV task on DeepSeek V4.1 Flash 6/10, 4/10 and 1/10. |
| [d1-m4ss/harness-benchmark](https://github.com/d1-m4ss/harness-benchmark) | Pi, no OMP (not re-checked). Codex, Pi, Claude Code and OpenCode on 2 to 4 tasks. |
| [Databricks write-up](https://databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase) (2026-07-08) | Pi named, no OMP confirmed (not re-checked). Its charts could not be read. |
| [YuGiMob/pi-edit-benchmark](https://github.com/YuGiMob/pi-edit-benchmark) | Pi edit tools only (not re-checked). 3,060 runs, no OMP agent row. |

## 7. Boards with neither, and pages that could not be read

Neither OMP nor Pi was found on (absence checked in HTML, JSON or API data): Terminal-Bench 4.1 (74 rows), 4.0 (57), 3.0 (12), 2.1 (22) and 2.0 (142), plus GitHub submissions; Harness-Bench; Codesota, llm-stats and BenchLM; SWE-rebench; Epoch AI; SWE-bench Verified, Multilingual and experiments; Multi-SWE-bench; SWE-PolyBench; DeepSWE; VulcanBench; Argo-Bench; Exgentic. The imec blog was not located.

Pages that could not be read:

| Kind of source | What happened |
|---|---|
| Artificial Analysis pair pages | Not found, no archived copy. |
| Reddit, Lobsters, X | Blocked by login or bot-check walls. |
| Search engines (DuckDuckGo, Brave) | Refused automated queries. |
| CSDN, Zhihu, DCInside, wikidocs, TerminalTrove | Blocked or unavailable. |
| DeepWiki | Blocked by a security check, still blocked after a minute. |
| harness-bench.ai, harness-bench.com, openbench.ai | No response. |
| FrontierHarness web-archive index | Unavailable. |
| Hugging Face lab notebook | Moved to a private repository. |
| Semantic Scholar citations of the MiniMax paper | Rate-limited after four tries; unread, not empty. |
| GitHub code search | Rate-limited. |
| Strands source spreadsheets | Not located. |

Single-run tests of 25 or 30 tasks (both Composio tests, FrontierHarness v1.0, the 21-task AWS runs) cannot settle an order from a gap of a few tasks. The Harness Leaderboard is different: each task gets 3 attempts.

## How this was checked

Pages were read on 22 December 2026 from raw pages or public data files (HTML, JSON, GitHub raw files, arXiv text). The Harness Leaderboard and FrontierHarness were also read in a built-in browser capture, which agreed. Rows marked "not re-checked" were read only through page summaries.
