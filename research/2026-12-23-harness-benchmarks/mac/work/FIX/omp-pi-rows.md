# OMP and Pi counted rows (fix round, recount)

Method: each counted row (390 rows in report-final.md tables, all tiers) was checked on its table cell and on its own inventory.md entry (harness-list line). A row counts for OMP or Pi only when that harness is a compared contestant. Negations, shared-URL hits, forks and static figures were excluded (see FIX.report.md).

## OMP (counted rows)

| # | Row (name) | Tier | URL | Where OMP is named |
|---|---|---|---|---|
| 1 | FrontierHarness Eval + Arena | A | https://frontierharness.org/ | cell |
| 2 | Harness Leaderboard (HF, update) | A | https://huggingface.co/spaces/harness-hub/harness-leaderboard | inventory.md line 170 roster (+ known §2 OMP column) |
| 3 | MiniMax Code: Harness Engineering for Agent Efficiency | A | https://arxiv.org/abs/2612.13801 | cell |
| 4 | SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness | A | https://arxiv.org/abs/2609.20519 | SoL-Pi Table 1 "Oh-My-Pi [32]" (fetched arxiv.org/html/2609.20519v1) |
| 5 | Composio — newer per-harness posts (Kimi K3 full table; Pi vs OpenCode) | A | https://composio.dev/content/best-ai-agent-harnesses | cell (Kimi K3 post); DeepSeek V4 Flash page names OMP 56.7% (fetched composio.dev/content/best-agent-harness-deepseek-v4-flash) |
| 6 | aaronjmars/headless-harness-bench — 9 harnesses as headless loops | A | https://github.com/aaronjmars/headless-harness-bench | cell |
| 7 | GitHub repo — tufantunc/harness-benchmark | A | https://github.com/tufantunc/harness-benchmark | inventory.md line 2164 (results table row "omp") |
| 8 | Harness Index (harnessindex.dev) — 264 Docker runs across 8 harnesses | A | https://harnessindex.dev | cell |
| 9 | narwhrl/harness-evals — Chinese-prompt same-model harness shoot-outs | A | https://github.com/narwhrl/harness-evals | inventory.md line 2429 ("oh-my-pi 19.5.1") |
| 10 | Orbi Pi-vs-OMP micro-test (known) | A | https://orbi.build/zh/blog/pi-vs-oh-my-pi/ | cell |
| 11 | Strands Agents — "We ran 94,000 trials to measure the cost of harness choice" | A | https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice/ | cell |
| 12 | YouTube (known) — Pi vs OpenCode vs Oh My Pi: Same Model, Who Wins? | A | https://www.youtube.com/watch?v=aDHajKImwEw | cell |
| 13 | Firment record (known-only appendix) | A | https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md | cell |
| 14 | AI Tech Insights Notebook (known-only appendix) | A | https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/ | cell |
| 15 | Qwen3.6 Harness Leaderboard (HF Space, small) | B | https://huggingface.co/spaces/kuepker/qwen36-harness-leaderboard | cell |
| 16 | Hangar Harness / Model Tests (alvins82.github.io) | B | https://alvins82.github.io/hangar-harness-model-tests/ | cell |
| 17 | aarora79 fork of AWS sample harness benchmarks | B | https://github.com/aarora79/agentic-coding-harness-benchmarks | cell |
| 18 | OpenRouter: AI Coding Agents Ranked by Real Usage | C | https://openrouter.ai/blog/insights/ai-coding-agents | cell |
| 19 | NaC-L/harness-bench — Pi vs OMP (and OMP config ablations) | F | https://github.com/NaC-L/harness-bench | cell |

Row added in the fix round: HarnessRank Terminal-Bench 2.1 board (Tier A, corrected). Table cell and data/runs.js both name "Oh My Pi" (harness_name, rank 2). URL https://harnessrank.net/data/runs.js.

**OMP total (my arithmetic): {n+1} counted rows.**

## Pi (counted rows)

| # | Row (name) | Tier | URL | Where Pi is named |
|---|---|---|---|---|
| 1 | FrontierHarness Eval + Arena | A | https://frontierharness.org/ | cell |
| 2 | Harness Leaderboard (HF, update) | A | https://huggingface.co/spaces/harness-hub/harness-leaderboard | cell |
| 3 | OpenBench (Harness Bench) | A | https://github.com/minghinmatthewlam/openbench | cell |
| 4 | Vals Harness Benchmark | A | https://www.vals.ai/benchmarks/harness-benchmark | cell |
| 5 | Baselines Before Architecture: Evaluating Coding Agents for Autonomous Penetration Testing | A | https://arxiv.org/abs/2607.13085 | cell |
| 6 | Freehand: The Bitter Lesson Comes to Agent Harnesses | A | https://arxiv.org/abs/2612.02442 | cell |
| 7 | HarnessTax: How Much Does the Harness Matter for Coding Agents? | A | https://arxiv.org/abs/2612.05657 | cell |
| 8 | MiniMax Code: Harness Engineering for Agent Efficiency | A | https://arxiv.org/abs/2612.13801 | cell |
| 9 | SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness | A | https://arxiv.org/abs/2609.20519 | cell |
| 10 | The Scaffolding Matters More Than the Interface: MCP vs CLI | A | https://arxiv.org/abs/2608.08654 | cell |
| 11 | When Agents Fail: Model or Harness -- Who's to Blame? | A | https://arxiv.org/abs/2610.32483 | cell |
| 12 | 8090 Labs — Same Model, Different Harness (DeepSWE v1.1) | A | https://www.8090.ai/research/same-model-different-harness | cell |
| 13 | Composio Bench — standing dashboard + 1,800-trial research | A | https://composio.dev/bench | cell |
| 14 | Composio — newer per-harness posts (Kimi K3 full table; Pi vs OpenCode) | A | https://composio.dev/content/best-ai-agent-harnesses | cell |
| 15 | imec aistack — Coding agent harness vs model: token cost | A | https://aistack.imec-int.com/blog/harness-cost | cell |
| 16 | aaronjmars/headless-harness-bench — 9 harnesses as headless loops | A | https://github.com/aaronjmars/headless-harness-bench | cell |
| 17 | adeotek/coding-agent-bench — moca vs OpenCode, Pi, Hermes | A | https://github.com/adeotek/coding-agent-bench | cell |
| 18 | AmirinNS/harness-bench — Pi/Codex/OpenCode (+Kilo) on GLM-5.2 | A | https://github.com/AmirinNS/harness-bench | cell |
| 19 | bumblebeers/harness-benchmark-results — Omega & Iter vs mainstream | A | https://github.com/bumblebeers/harness-benchmark-results | cell |
| 20 | Factory "what is the best harness" test + Bito same-Opus test | A | https://bito.ai/blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/ | cell |
| 21 | fl4p/harness-benchmarks — Bash-only Pi vs FreeHand/OpenHands/DeepSeek Harness | A | https://github.com/fl4p/harness-benchmarks | cell |
| 22 | GitHub repo — d1-m4ss/harness-benchmark | A | https://github.com/d1-m4ss/harness-benchmark | cell |
| 23 | GitHub repo — tufantunc/harness-benchmark | A | https://github.com/tufantunc/harness-benchmark | cell |
| 24 | grigio — Same Prompt, Same Model, Wildly Different Results: 5 AI Coding Harnesses | A | https://grigio.org/same-prompt-same-model-wildly-different-results-i-put-5-ai-coding-harnesses-to-the-test/ | cell |
| 25 | grigio — Which is the BEST Coding harness for DeepSeek V4? | A | https://grigio.org/which-is-the-best-coding-harness-for-deepseek-v4-opencode-vs-pi-vs-jcode-vs-reasonix/ | cell |
| 26 | Harness Index (harnessindex.dev) — 264 Docker runs across 8 harnesses | A | https://harnessindex.dev | cell |
| 27 | HarnessMark by FARISZR — What's the best coding-agent harness? | A | https://fariszr.com/benchmarks/ | cell |
| 28 | narwhrl/harness-evals — Chinese-prompt same-model harness shoot-outs | A | https://github.com/narwhrl/harness-evals | inventory.md line 2429 ("Pi Coding Agent 1.10.0") |
| 29 | Orbi Pi-vs-OMP micro-test (known) | A | https://orbi.build/zh/blog/pi-vs-oh-my-pi/ | cell |
| 30 | prompt2bot — Benchmarking Our Agent Harness on FrontierHarness with GLM-5.3-Flash | A | https://prompt2bot.com/blog/benchmarking-our-agent-harness-on-frontier-benchmarks/ | cell |
| 31 | prompt2bot — The Harness Tax: Benchmarking Agents on the Exact Same Model | A | https://prompt2bot.com/blog/the-harness-tax-benchmarking-agents-on-the-same-model/ | cell |
| 32 | Qiita — yanma0102 DGX Spark harness comparison: OpenCode vs Pi vs Claude Code | A | https://qiita.com/yanma0102/items/0d5acaf5e53c69b34954 | cell |
| 33 | rajshah4/harness-benchmark — OpenHands / Pi / OpenCode | A | https://github.com/rajshah4/harness-benchmark | cell |
| 34 | raphaeldelors-code/harnessbench — one local model, many harnesses | A | https://github.com/raphaeldelors-code/harnessbench | cell |
| 35 | Russian (Habr) — NullPilot: GigaChat 4 708B vs DeepSeek V4.1 Flash | A | https://habr.com/ru/articles/1119324/ | cell |
| 36 | senna-lang/harness-bench — 5 harnesses x Qwen3-Coder-30B | A | https://github.com/senna-lang/harness-bench | cell |
| 37 | TanXiao / tanxiao-nexthub coding-agent-harness-eval | A | https://github.com/tanxiao-nexthub/coding-agent-harness-eval | cell |
| 38 | tsaol/harness-eval — pi vs dsh vs deepagents on Opus 5.5 | A | https://github.com/tsaol/harness-eval | cell |
| 39 | YouTube (known) — Pi vs OpenCode vs Oh My Pi: Same Model, Who Wins? | A | https://www.youtube.com/watch?v=aDHajKImwEw | cell |
| 40 | YouTube — James Layne: Qwen3.8 27B in three harnesses | A | https://www.youtube.com/watch?v=sSySOPGNdjw | cell |
| 41 | Zenn — 5-harness same-model choice test: Claude Code / Codex CLI / opencode / Pi / qwen-co | A | https://zenn.dev/ncdc/articles/2b2593798e7342 | cell |
| 42 | Product Compass Bug Hunt (known-only appendix) | A | https://productcompass.pm/p/deepseek-harness-vs-claude-code | cell |
| 43 | AI Tech Insights Notebook (known-only appendix) | A | https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/ | cell |
| 44 | Next.js Agent Evals | B | https://nextjs.org/evals | cell |
| 45 | Qwen3.6 Harness Leaderboard (HF Space, small) | B | https://huggingface.co/spaces/kuepker/qwen36-harness-leaderboard | cell |
| 46 | Red Hat Coding Agent Leaderboard (HF Space) | B | https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard | cell |
| 47 | Voratiq Coding Agent Leaderboard | B | https://voratiq.com/ | cell |
| 48 | Finding the Right Fit: Model-Harness Interactions (arXiv 2610.00917) | B | https://arxiv.org/abs/2610.00917 | cell |
| 49 | Self-Induced Livelock in LLM Agent Harnesses | B | https://arxiv.org/abs/2612.29384 | cell |
| 50 | 135 coding-agent runs on my own code | B | https://dev.to/thecybersapien/135-coding-agent-runs-on-my-own-code-which-model-which-harness-1fdo | cell |
| 51 | Alex Dunlop — Amp vs Claude Code (1 FastMCP job) and related posts | B | https://www.alexdunlop.com/writing/amp-vs-claude-code-worth-switching-2026 | cell |
| 52 | QCoda LAB-009: 5 engines x 7 local models | B | https://qcoda.com/blog/engine-model-bakeoff | cell |
| 53 | roboco-io/coding-agent-benchmark (Ralph loop) | B | https://github.com/roboco-io/coding-agent-benchmark | cell |
| 54 | Sakana Code + Fugu Max v2 vs Codex / Pi — harness comparison table | B | https://sakana.ai/sakana-code-release/ | cell |
| 55 | Session-Bench (coding-agent session-format survival) | B | https://github.com/jazzyalex/session-bench | cell |
| 56 | Ship Harness Bench (grigio): same prompt, same model | B | https://github.com/grigio/ship-harness-bench | cell |
| 57 | Vibecode Benchmarks (Senko): one-shot game builds | B | https://senko.net/vibecode-bench/ | cell |
| 58 | aarora79 fork of AWS sample harness benchmarks | B | https://github.com/aarora79/agentic-coding-harness-benchmarks | cell |
| 59 | OpenRouter: AI Coding Agents Ranked by Real Usage | C | https://openrouter.ai/blog/insights/ai-coding-agents | cell |
| 60 | SelfBench (per-repository leaderboards) | C | https://github.com/mupt-ai/self-bench | cell |
| 61 | MemoryTax: The Bitter Lesson of Agent Memory | D | https://arxiv.org/abs/2610.29823 | cell |
| 62 | aictrl — Headless coding-agent CLI benchmark | D | https://aictrl.dev/blog/headless-coding-agent-cli-benchmark | cell |
| 63 | TestDino Harness Overhead Benchmark | D | https://testdino.com/blog/harness-overhead-benchmark | inventory.md line 9009 ("Pi sent 1,894 tokens") |
| 64 | Qiita — same-model (DeepSeek) 6-CLI initial-token | D | https://qiita.com/whalehuang/items/caa81aa209eeb6d8f963 | cell |
| 65 | acoyfellow/assay-bench — Multi-SWE-TS adapters | F | https://github.com/acoyfellow/assay-bench | cell |
| 66 | NaC-L/harness-bench — Pi vs OMP (and OMP config ablations) | F | https://github.com/NaC-L/harness-bench | cell |
| 67 | Benchmarking Local LLMs Against Coding Agent Harnesses (WIP), Pasquale Minervini | A | https://neuralnoise.com/2026/harness-bench-wip/ | row cell and body (pi 123/160) |
| 68 | HarnessRank Terminal-Bench 2.1 board | A | https://harnessrank.net/data/runs.js | row cell and runs.js ("Pi" rank 1) |

**Pi total (my arithmetic): 68 counted rows.**

Excluded from the Pi count: row 225 (Augment Auggie v2 is a Pi fork; Pi itself is not scored); TestDino row 432 is counted via its inventory list (Pi 0.73.1) although its table cell lists only two agents; rows whose only Pi hit is in negation or a static quote (Efraingaray row 72, Terminal-Bench row 164, Octomind row 233, Hangar row 275 (own list), Kennel row 276, Qiita rows 436 and 439).
