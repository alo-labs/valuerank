# Coding-agent benchmarks with OMP, Pi, Claude Code or Codex, beyond Artificial Analysis

Pi is Mario Zechner's coding agent (earendil-works/pi). OMP is Oh My Pi (can1357/oh-my-pi, Stencil Labs). Numbers are copied from lane files, captures, or checks below, with links. My arithmetic is marked "(my arithmetic)". Captures are cited as "built-in browser capture".

## 1. Short answer

Fourteen tests have OMP numbers. Eleven of them also score plain Pi, and three score OMP only next to other agents. In the large tests Pi is usually a little ahead of OMP, sometimes by less than the stated margin, while OMP is ahead in the Composio Kimi K3 test, the MiniMax test, and on two models in the AWS fork test. Cost and time favour Pi in most tests that report them.

## 2. Table A: tests with OMP numbers

Strength means, in order: many tasks with repeated runs and a stated interval or tie rule, then a single large run, then a small single run, then a vendor or author run with unclear denominators. Rows are ordered by that meaning, strongest first.

| Test and link | Who ran it | Date | Models | Tasks and runs | OMP | Pi | Claude Code | Codex | Versions | Limits and conflict |
|---|---|---|---|---|---|---|---|---|---|---|
| Harness Leaderboard (Hugging Face), https://huggingface.co/spaces/harness-hub/harness-leaderboard | Harness Hub (Hugging Face) | Board v0.1.20, read 2026-12-22 | 5 open models (section 3) | 195 tasks, 3 attempts each | Macro 0.4829, group rank =14 | Macro 0.5038, group rank =7 | Macro 0.5137, group rank =7 | Macro 0.4853, group rank =14 | OMP 18.18.3, Pi 1.2.0, CC 2.1.300, Codex 0.162.1 | Hugging Face also makes Oppi, a Pi plugin ranked first on this board. The old Space URL redirects to this one. |
| FrontierHarness Eval v1.1, https://runta.com/blog/introducing-frontierharness-eval-v1-1/ | Runta / FrontierHarness | 2026-11-17 | 5 models (section 3) | 62 tasks, 4 attempts, 1240 scored per harness | 57.3% (711/1240) | 57.7% (716/1240) | 58.9% (730/1240) | 61.1% (758/1240) | OMP 18.12.6, Pi 1.4.0, CC 2.1.308, Codex 0.164.0 | The 61.9% headline figure is ZCode alone. FrontierHarness Arena is a 25 task re-score of v1.1, listed here and not as its own test. |
| MiniMax Code paper, Table 15, https://arxiv.org/abs/2612.13801 | MiniMax | 2026-12-08 | One M4 checkpoint | 230 tasks, 1 run each | 57.64% | 54.19% | 58.18% | 56.90% | OMP 18.2.7, Pi 0.80.7, CC 2.1.280, Codex 0.153.4 | MiniMax sells the M4 model and MiniMax Code, which ranks third in its own table. Single snapshot. |
| AWS sample fork, aarora79, mcp-gateway-registry-v2, https://github.com/aarora79/agentic-coding-harness-benchmarks (ref abdc7c80f5af) | Fork owner, from aws-samples sample code | Runs judged Aug to Sep 2026 | Claude Opus 5, Sonnet 5, Haiku 4-5; plus Qwen3.6-35B FP8 for Codex pair | 21 tasks, 1 run each | Opus 82.83, Sonnet 76.97, Haiku 56.18; FP8 59.23 | Opus 77.62, Sonnet 72.53, Haiku 57.26 | not tested on v2 in this pair | FP8 61.45 only | OMP v18.0.10 (docs only), Pi and Codex unstated | Judge is OpenAI GPT-5.6 Sol via Codex, and Codex is a contestant in the FP8 pair. The FP8 pair is kept out of the fork charts. See the verification note after this table. |
| FrontierHarness Eval v1.0, https://runta.com/blog/introducing-frontierharness-eval/ | Runta / FrontierHarness | 2026-09-01 | Kimi K3 | 30 tasks, 1 attempt each | 56.7% (17/30) | 60.0% (18/30) | 63.3% (19/30) | 66.7% (20/30) | OMP 17.4.0, Pi 0.84.2, CC 2.1.237, Codex 0.148.0 | One task of 30 separates OMP and Pi here. Costs are medians, unlike v1.1 averages (section 4). |
| SoL-Pi paper, Table 1, https://arxiv.org/abs/2609.20519 | Paper authors | 2026-09-17 | GPT-5.6 Sol | EdgeBench 51 public tasks, runs per task not stated | Avg. Score 26.921 | 44.833 | not in same comparison (run only with Opus 5 in Table 2) | 34.738 | Unstated | The authors built SoL-Pi, a Pi based harness, and it wins their Table 1. |
| Composio Kimi K3 test, https://composio.dev/content/best-ai-agent-harnesses | Composio (Reddit post by the run owner, same numbers) | 2026-08-04 | Kimi K3 | 25 valid tasks, 1 run each (200 scored runs) | 22/25 (88%) | 18/25 (72%) | 19/25 (76%) | 17/25 (68%) | Unstated | One test only: the Korean page, deuts.org and the Reddit post repeat these numbers. Tasks use Composio MCP tools, and Composio sells tool integration. |
| Composio DeepSeek V4 Flash test, https://composio.dev/content/pi-vs-omp | Composio | 2026-09-01 | DeepSeek V4 Flash | 30 tasks, 1 run each | 17/30 (56.7%) | 20/30 (66.7%) | 16/30 | 16/30 | Unstated | Pi ran on high reasoning, not max, and 24 of 30 Pi trials used the official DeepSeek API. The page prose also calls OMP the highest comparable rate, which conflicts with its own table. |
| Strands Harbor analysis, https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice | Strands (AWS) | 2026-10-13, snapshot 2026-09-17 | 12 models claimed, 9 in plotted subset | About 94,000 trials claimed over 8 benchmarks, per cell counts not given | Per model means in section 3 | not tested | Per model means in section 3 | Per model means in section 3 | Unstated in lane reads | Strands sells its harness, which wins its own comparison. Only Terminal-Bench 2.1 of the two coding benchmarks is inside the plotted six averages, and only inside the averages. Costs are measured where captured, else inferred, with 7 substituted cells. |
| Hugging Face harness adapters, https://huggingface.co/blog/harness-adapters-for-all | Hugging Face | Date not read from source | Qwen4-35B-A3B for the OMP cell | About 90 Terminal-Bench 2.1 tasks and about 40 SWE-bench Pro hard tasks, avg@3 | Adapter 59% vs base 41% (TB 2.1) and 48% vs 5% (SWE-bench Pro), all under a 32k token budget | not tested in this comparison | not tested | not tested | Unstated | This compares an OMP adapter with OMP base xhigh. It is not an OMP against Pi ranking. |
| Firment record, https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md | Firment authors | 2026-08-07 | DeepSeek V4 Flash, thinking max | 19 cases, 1 shot each | Weighted score 4.30 | not tested | not tested | 4.88 | Unstated | Small vendor side record. Firment's own agent scores 4.95 and OMP is last of four. |
| YouTube race, https://www.youtube.com/watch?v=aDHajKImwEw | Video author | 2026-12-10 | DeepSeek V4.1 Flash | 3 jobs, 37 checks, 1 run each | 37/37 checks | 37/37 checks | not tested | not tested | Pi 1.8.0, OMP 19.4.9, OpenCode 2.5.0 | All three pass everything, so only time, cost and tokens separate them. |
| Orbi micro test, https://orbi.build/zh/blog/pi-vs-oh-my-pi/ | Orbi blog author | 2026-11-23 | DeepSeek V4.1 Flash, thinking off | 1 task, 6 runs each | 6/6 tests pass | 6/6 tests pass | not tested | not tested | Pi 1.6.0, omp 19.1.0 | One small task. The author states it cannot show who writes better code on hard tasks. |
| AI Tech Insights Notebook, https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/ | Blog author | 2026-10-01 | GPT-6 Luna High | 4 projects, runs per project unclear | Failed 1 test in 3 attempts in one project | Failed on two occasions | not tested | 29/29 tests | Unstated | Weak reporting. The same page also gives 96% for Pi and 97% for Codex, which cannot be reconciled with 29/29. Both figures are recorded as a conflict. |

How read: Harness Leaderboard and FrontierHarness by curl JSON/API plus built-in browser capture. MiniMax and SoL-Pi by curl of arXiv HTML. Composio, Firment, YouTube, Orbi and AI Tech Insights by curl raw HTML (Firment via gh). Strands by curl blog plus gh raw embed. Hugging Face adapters by curl raw HTML.

AWS verification (gh raw content at ref abdc7c80f5af, this report): I opened both headline tables, six run-summary.json files, both FP8 summaries, the do-not-include README and eight metrics.json samples. Dataset, skill, judge and per task ref are the same on both sides: scope "mcp-gateway-registry-v2", skill "swe3", judge model "openai.gpt-5.6-sol" via "codex-exec" at high effort with repo ref "1.23.0", and identical per task ref maps for all three models (and the FP8 pair). The 76.97 Sonnet figure is a printed row in docs/harness-omp-swe3.md ("| claude-sonnet-5 | 76.97 | 21/21 |") and its run-summary mean, not derived. Serving instance and context window differ, and Pi and Codex versions are unstated. The repo still warns, in docs/results-swe3-v2.md: "Different task sets and harnesses, so the scores here do not compare with it." Because the data match, the pair stays in the count with the warning disclosed. Full record: work/report/aws-check.txt.

Not counted as tests: a second-hand Reddit measurement (OMP first request 22,643 tokens, falling to 5,900 with a preset, bugs fixed rising from 4 to 7 of 8, model unnamed, primary behind a Reddit wall), the puq code paper (arXiv:2612.11850, which benchmarks the authors' own OMP fork, not stock OMP, with no Pi row), and the issue count row for OMP in arXiv:2612.29384 (76 screened issues, not a score).

## 3. Per-model tables

### Harness Leaderboard

Board v0.1.20, read 2026-12-22 (curl API, plus built-in browser capture which agrees). Macro is the mean of Terminal-Bench 2.1 (87 tasks) and DeepSWE v1.1 (108 tasks) rates, 3 attempts each. All-models excludes deprecated Ripple. Raw: oh-my-pi "macro":0.4829, "ci":[0.4567,0.509]; pi 0.5038 [0.4777,0.5299]; claude-code 0.5137 [0.488,0.5393]; codex 0.4853 [0.4598,0.5108].

Performance groups put Pi and Claude Code at =7 and oh-my-pi and Codex at =14. A group is formed against its first harness, so oh-my-pi sits in a lower group than Pi. No direct OMP against Pi pairwise result exists in /api/index or index/public.json (checked by curl, 2026-12-22), only vs group head and leader (oh-my-pi vs head diff -0.01167, CI [-0.0331, 0.007371]). Board rule: "The board computes a 95% confidence interval for the difference in their scores, from a bootstrap over tasks. If that interval includes zero, the gap could be chance, and the two count as tied".

Per model macro scores (all efforts combined, Ripple excluded from the all-models row):

| Model | OMP | Pi | Claude Code | Codex |
|---|---|---|---|---|
| GLM-5.3-Flash | 0.5619 [0.5139, 0.6099] | 0.6109 [0.5637, 0.6581] | 0.6036 [0.556, 0.6512] | 0.4700 [0.4238, 0.5162] |
| DeepSeek-V4.1-Flash | 0.6125 [0.5651, 0.6598] | 0.6797 [0.6344, 0.7251] | 0.6976 [0.6529, 0.7423] | 0.6968 [0.6522, 0.7414] |
| Flint | 0.2198 [0.1633, 0.2764] | 0.2548 [0.1958, 0.3138] | 0.2335 [0.1778, 0.2892] | 0.2499 [0.1944, 0.3054] |
| Inkling-2-Mini | 0.4439 [0.3755, 0.5123] | 0.4377 [0.3695, 0.5059] | 0.4150 [0.3473, 0.4826] | 0.4426 [0.3746, 0.5107] |
| Qwen4-35B-A3B-FP8 | 0.5763 [0.5079, 0.6446] | 0.5360 [0.4681, 0.6039] | 0.6186 [0.5513, 0.6858] | 0.5670 [0.5006, 0.6335] |

I re-verified two claims against section 5 of harness-leaderboard.md and the live payload. Both stand. OMP is ahead of Pi on macro score only on Qwen4-35B-A3B (0.5763 vs 0.536) and Inkling-2-Mini (0.4439 vs 0.4377). OMP costs more per trial than Pi on four of the five counted models (GLM, DeepSeek, Inkling, Qwen4 in section 4), with Flint the exception, and Ripple deprecated and not counted.

### FrontierHarness v1.1

Each cell is 248 scored trials (62 tasks, 4 attempts), reward hacking trials scored 0 (curl feed and README at release/v1.1, plus built-in browser capture per model lines, which agree). Raw lines: "| Pi | $0.976 | 57.7% | 94.5% | 54m 01s | `1.4.0` |" and "| Oh My Pi | $0.983 | 57.3% | 93.1% | 59m 13s | `18.12.6` |". The post margin is: "But each pass rate has a 95% interval of about ±10 points, so a gap of a few points is a tie." The overall gap is 0.4 points (my arithmetic), inside that margin.

| Model | OMP | Pi | Claude Code | Codex |
|---|---|---|---|---|
| GLM-5.3 | 54.4% (135/248) | 56.5% (140/248) | 54.4% (135/248) | 57.7% (143/248) |
| GLM-5.3-Flash | 58.1% (144/248) | 58.1% (144/248) | 56.9% (141/248) | 59.3% (147/248) |
| DeepSeek-V4.1-Flash-1017 | 57.7% (143/248) | 61.3% (152/248) | 68.1% (169/248) | 67.3% (167/248) |
| Muse Spark Open | 58.9% (146/248) | 52.0% (129/248) | 52.8% (131/248) | 57.7% (143/248) |
| Kimi-K3 | 57.7% (143/248) | 60.9% (151/248) | 62.1% (154/248) | 63.7% (158/248) |
| All models | 57.3% (711/1240) | 57.7% (716/1240) | 58.9% (730/1240) | 61.1% (758/1240) |

### Strands per-model points

Points are means over six benchmarks (ALFWorld, ContextBench, GAIA, WebShop, tau3-bench, Terminal-Bench 2.1). SWE-bench Pro and LoCoMo are dropped, so Terminal-Bench 2.1 is inside the averages only and no per-benchmark OMP score is published. Costs are "measured where captured, else inferred" with 7 substituted cells (gh raw embed). Raw OMP points: Fable 5 "s: 81.21, c: 1.2912", Opus 5 "s: 82.74, c: 1.0189", Luna "s: 62.48, c: 0.0421", Sol "s: 79.13, c: 0.7398". No plain Pi row.

| Model pair available | OMP score / cost | Claude Code score / cost | Codex score / cost |
|---|---|---|---|
| Claude Fable 5 | 81.21 / 1.2912 | 80.94 / 1.8723 | not tested |
| Claude Opus 5 | 82.74 / 1.0189 | 84.60 / 1.0632 | not tested |
| GPT-5.6 Luna | 62.48 / 0.0421 | not tested | 62.66 / 0.0284 |
| GPT-5.6 Sol | 79.13 / 0.7398 | not tested | 76.59 / 0.6283 |

## 4. Cost and time, OMP against Pi

Harness Leaderboard, cost per trial (all efforts). OMP is dearer than Pi on four of five counted models (GLM, DeepSeek, Inkling, Qwen4, section 3), with Flint the exception (0.194 against 0.2598). All-models cost is 0.1158 against 0.1089 per trial and 0.3362 against 0.3213 per pass. Time per trial all-models is 1581.0 seconds for OMP against 2146.0 seconds for Pi, so Pi is slower on average here. Infra failures excluded from scoring are OMP 469 against Pi 1539 at all-models.

FrontierHarness v1.1 (average cost per task divided by pass rate): OMP 0.564 dollars per task, 0.983 dollars per pass, 34.0 minutes per task, against Pi at 0.563 dollars, 0.976 dollars and 31.2 minutes. FrontierHarness v1.0 uses median cost per pass instead and must never be compared with v1.1 averages. On its own terms OMP is 4.75 dollars median per pass (17/30) against Pi at 2.43 dollars (18/30), a one task gap in a single run of 30.

MiniMax reports tokens, not dollars: 23.82M candidate tokens per task for OMP against 17.35M for Pi. Its paired intervals cover only its own harness against each rival (for example MiniMax Code against OMP, "ΔQ = −0.05 pt [−3.93, +3.76] vs. oh-my-pi"). No OMP against Pi interval is given, and the top six span just 1.31 points.

AWS fork, Bedrock metered rows only (hardware derived dollars are not comparable across rows): per task cost 11.95 dollars for OMP against 5.83 dollars for Pi on Opus 5, 4.6715 against 2.31 dollars on Sonnet 5, and 0.7648 against 0.54 dollars on Haiku 4-5, each over 21 tasks in one run. Score gaps (my arithmetic) are 5.21 and 4.44 points for OMP on Opus and Sonnet, and 1.08 points for Pi on Haiku. The FP8 pair interval includes zero: "the paired per-task delta is +2.22 with sd 8.27, a 95% confidence interval of -1.32 to +5.75, and codex ahead on 11 of 21 tasks" (Codex 61.45 against OMP 59.23, on 4,850,652 against 10,186,260 tokens per task).

SoL-Pi (GPT-5.6 Sol): OMP uses 2.2235B tokens at 1.3347 dollars per point, Pi 2.1538B at 0.5855 dollars, Codex 3.0537B at 1.0086 dollars. Pi leads by 17.912 points (my arithmetic) with runs per task unstated, so no interval can be formed.

Composio Kimi K3: OMP 0.52 dollars per success (median 231.7s) against Pi 0.57 dollars (156.2s). The 22 against 18 gap is 4 tasks in one run of 25, which the post itself flags: "I ran each task once, and one task changes the pass rate by 4 percentage points, so small differences mean little." Composio DeepSeek: Pi 0.028 dollars per success (132.2s) against OMP 0.103 dollars (272.4s), with the warning that "Pi ran on high reasoning instead of max, and 24 of its 30 trials went through the official DeepSeek API instead of OpenRouter." A 3 task gap in one run of 30 is too small to settle the order.

Strands costs are partly inferred (section 3). Hugging Face adapters report a 32k token budget, not prices. The YouTube race totals are Pi 30 minutes and 0.20 dollars, OMP 48 minutes and 0.57 dollars, all checks passed. Orbi (1 task) gives 42,443 against 10,950 tokens and 0.00117 against 0.00098 dollars.

## 5. OMP's own edit-format test and outside repeats

These are not agent comparisons. Stencil Labs (OMP's maker) tested three edit formats, patch, replace and hashline, across 16 models, 180 tasks and 3 runs each, with a fresh session each time (https://stencil.so/blog/the-harness-problem, 2026-02-12, curl raw HTML). Quoted lines: "hashline beats patch in 14/16 models" and "Grok Code Fast 1 went from 6.7% to 68.3%". The 6.7% to 68.3% rise is measured against patch. On the same page plain replace already scores 66.7% for that model (chart title "replace 66.7%"), so the hashline gain over replace is 1.6 points (my arithmetic, 68.3 minus 66.7).

Outside repeats: nwyin/edit-bench reports the opposite ordering on its own tasks (for example Haiku 4.5 at 75.0% for react-edit against 76.3% promised, and GPT-5.4-mini at 95.0% against 62.2%, with replace ahead), stating the two benchmarks "get opposite answers" (gh raw, discovery lane). TorchTree, xiaonige, runoob and Korean and Japanese restatements repeat the Stencil table (6.7% to 68.3%, 14 of 16, 180 tasks) without a new run, so they count once under Stencil. Pi-only edit work (YuGiMob/pi-edit-benchmark, 3,060 runs, coordinator fact, not re-checked) belongs in Table B, not here.

## 6. Table B: tests with Pi but no OMP

| Test and link | One line |
|---|---|
| Artificial Analysis coding-agents index, https://artificialanalysis.ai/agents/coding-agents | Pi, no OMP. Cite the index page as "Pi, no OMP". Its two pair pages (claude-code-vs-pi, codex-vs-pi) returned HTTP 404 with no archived snapshot, so the index stands in for them. GLM-5.3-Flash Max index points 39 (Claude Code), 30 (Pi), 28 (Codex) and GPT-6 Luna Max 22, 21, 26 are derived in the lane file from its printed component rewards under its simple average rule. |
| Vals harness benchmark, https://vals.ai/benchmarks/harness-benchmark (2026-12-09, regraded 2026-12-17) | Pi, no OMP. Claude Opus 5.5 Medium: Pi 63.60% against Claude Code 58.63%. GPT-6.2 Sol Medium: Codex 59.28% against Pi 58.29%. The page states scores fall "within 6 percentage points of each other, around the size of the error bars". |
| Arena / HarnessTax, https://arena.ai/blog/coding-agents-harness-tax and https://arxiv.org/pdf/2612.05657 | Pi, no OMP. 7 models in Claude Code, Codex CLI and Pi on SWE-bench Lite and Terminal-Bench 2.0, 30 tasks each, 3 runs each. Quoted line: "Claude Code costs about twice as much as Pi ($1.33 vs $0.67)" for Fable 5 on SWE-bench Lite (order on page is Claude Code first). |
| Product Compass Bug Hunt, https://productcompass.pm/p/deepseek-harness-vs-claude-code (2026-11-05) | Pi, no OMP. DeepSeek V4.1 Flash at max effort, mean planted bugs fixed of 105: Pi 42.2 (5 runs) against Claude Code 39.1 (7 runs). |
| OpenBench, https://openbench.run/openbench/ | Pi, no OMP. Pi rows include 76.2% (32/42) on the gpt-5.6-sol board and 100.0% (8/8) on its GLM-5.2 board. The site warns scores are not comparable across bundles. |
| Composio Pi against Codex, https://composio.dev/content/pi-agent-vs-codex | Pi, no OMP. DeepSeek V4 Pro (0813) at max reasoning, 30 tasks: Pi 21/30, Codex 20/30, Claude Code 19/30 (boards lane, curl). |
| Composio Bench compare page, https://composio.dev/bench/compare/harnesses | Pi, no OMP (coordinator fact, not re-checked against the raw page): 30 tool-use tasks, DeepSeek V4 Pro Pi 17/30, Codex 16/30, Claude Code 15/30, and GPT-6 Astra (29 tasks) Codex 22, Claude Code 21, Pi 20. These figures conflict with the Pi against Codex page above (21, 20, 19), and no OMP row was confirmed on this page, so it stays in Table B and both sets are recorded. |
| NullPilot on Habr, https://habr.com/ru/articles/1119324 (2026-12-13) | Pi, no OMP (coordinator fact, not re-checked): 240 runs, Pi 1.8.0 against OpenCode and DeepSeek Harness, CSV task on DeepSeek V4.1 Flash 6/10, 4/10 and 1/10. |
| d1-m4ss/harness-benchmark, https://github.com/d1-m4ss/harness-benchmark | Pi, no OMP (coordinator fact, not re-checked): Codex, Pi, Claude Code and OpenCode on 2 to 4 tasks. |
| Databricks write-up, https://databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase (2026-07-08) | Pi named, no OMP confirmed (coordinator fact, not re-checked): its charts could not be read. |
| YuGiMob/pi-edit-benchmark, https://github.com/YuGiMob/pi-edit-benchmark | Pi edit tools only (coordinator fact, not re-checked): 3,060 runs, no OMP agent row. |

## 7. Boards checked that had neither, and pages that could not be read

Neither OMP nor Pi was found on (absence checked in HTML, JSON or API data, boards.md): Terminal-Bench 4.1 (74 rows), 4.0 (57), 3.0 (12), 2.1 (22), 2.0 (142), plus GitHub submissions; Harness-Bench; Codesota, llm-stats, BenchLM; SWE-rebench; Epoch AI; SWE-bench Verified, Multilingual and experiments; Multi-SWE-bench; SWE-PolyBench; DeepSWE; VulcanBench; Argo-Bench; Exgentic. The imec blog was not located, recorded as not found, not neither.

Unreadable pages (exact errors). Artificial Analysis pair pages: HTTP 404, Wayback {"archived_snapshots": {}}. Reddit JSON: HTTP 403 Blocked, old.reddit login wall. Lobsters: Anubis "Making sure you're not a bot!". X: login shell, 0 hits (built-in browser capture l6-10 likewise found no post). DuckDuckGo: HTTP 202, "Code: 4458". Brave: HTTP 429 captcha. CSDN: HTTP 521 (4 articles). Zhihu: HTTP 403. DeepWiki: HTTP 429 Vercel Security Checkpoint, still 429 after 60 seconds. TerminalTrove, wikidocs, DCInside: HTTP 403 Cloudflare. harness-bench.ai/.com: curl HTTP 000. openbench.ai: curl 28 timeout. FrontierHarness Wayback CDX: HTTP 503. Hugging Face LAB_NOTEBOOK.md: HTTP 404 (moved private). Semantic Scholar MiniMax citations: HTTP 429 on 4 tries, so that citing set is unread, not empty. GitHub code search CLI: HTTP 403 rate limit. Strands spreadsheets: not located (same 403).

For single run tests of 25 or 30 tasks, the closing caution applies throughout: a gap of a few tasks in one run is too small to settle the order. That caution covers both Composio tests, FrontierHarness v1.0, the first Hugging Face per model cells at a single effort, and the 21 task AWS runs.
