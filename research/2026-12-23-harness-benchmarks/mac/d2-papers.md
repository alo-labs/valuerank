# Lane D2 — Academic / technical papers comparing coding agents / harnesses

Scope: arXiv / OpenAlex-indexed papers measuring 2+ coding agents/scaffolds/harnesses (same-model or as-published), scaffold/harness ablations, cost/efficiency, MLE/Cybench-style scaffold comparisons, and empirical agent-PR studies comparing agents. Known items marked from ../omp-benchmarks/report-final.md §§2,6,7. All numbers below are quoted from the arXiv abstract (curl arXiv API, export.arxiv.org) unless marked known-report or built-in browser capture; task/run details not in the abstract are stated as such and never inferred. Publisher is given as the arXiv author collective with date — see the arXiv page for the author list (this lane read abstracts via API, not author pages).

Captures read: captures/q01.txt, q04.txt, q10.txt, q12.txt, q18.txt (Google-result text saved by the coordinating session, cited as "built-in browser capture") plus INDEX.txt; captures/and-01..06.txt and q27-q31.txt appeared during the run and were checked — they concern FrontierHarness Arena / Andorra Code / video comparisons, no additional papers. Key capture finds: q04 "Same Model, Different Harness" arXiv:2608.26218 (Cited by 12) and q10 SWE-Effi arXiv HTML + Ceka APR-agents ISSTA26 study.

### HarnessTax: How Much Does the Harness Matter for Coding Agents?
- URL (primary source): https://arxiv.org/abs/2612.05657 (arXiv:2612.05657); copy traced: arena.ai/blog/coding-agents-harness-tax (built-in browser capture)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-03, updated 2026-12-03
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex, Pi; 8 models; yes (fixed model across harnesses) + 5 component ablations
- Task set and size (tasks x runs/attempts); metric: SWE-bench Lite, Terminal-Bench 2.0 and 4.0, Terminal-Bench Science 0.1; sizes/runs per benchmark not stated in abstract (known report §6: SWE-bench Lite + Terminal-Bench 2.0, 30 tasks each, 3 runs each for the Arena version); metric success rate + cost
- Headline result, with the raw source line quoted: "With Claude Fable 5 on Terminal-Bench 4.0, for example, Claude Code costs $2.1\times$ as much as Pi, with no statistically detectable gap in success rate." — [arXiv abstract, arXiv:2612.05657](https://arxiv.org/abs/2612.05657)
- Status: known (report-final §6); how read: curl arXiv API + built-in browser capture q01/q04/q12/q18 (Arena blog copy) + known report; confidence high (all abstracts via curl arXiv API unless stated)

### MiniMax Code: Harness Engineering for Agent Efficiency (Table 15 harness comparison)
- URL (primary source): https://arxiv.org/abs/2612.13801 (arXiv:2612.13801)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-08, updated 2026-12-08
- Harnesses compared (list) and models used; same-model comparison? 8 mainstream coding harnesses incl. Claude Code, Codex, Pi, OMP/Oh My Pi (known report §2 versions), MiniMax Code; single M4 checkpoint; yes
- Task set and size (tasks x runs/attempts); metric: 230 tasks x 1 run each (known report §2); metric quality/pass + tokens/cost, whole-system efficiency
- Headline result, with the raw source line quoted: "Engineered across all three layers, MiniMax Code stands on the Pareto frontier -- matching Claude Code's frontier quality using 57% fewer tokens (less than half the token cost per task), with no harness scoring higher on fewer tokens -- and is open-sourced under the MIT license." — [arXiv abstract, arXiv:2612.13801](https://arxiv.org/abs/2612.13801)
- Status: known (report-final §2); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness (Table 1)
- URL (primary source): https://arxiv.org/abs/2609.20519 (arXiv:2609.20519)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-17, updated 2026-09-17
- Harnesses compared (list) and models used; same-model comparison? SoL-Pi vs Pi, native Codex, native Claude Code (per abstract); GPT-5.6 Sol and Opus 5; yes for headline pairings
- Task set and size (tasks x runs/attempts); metric: EdgeBench 51 public tasks; runs/task not stated in abstract; metric avg score + tokens/API cost
- Headline result, with the raw source line quoted: "On the 51-task EdgeBench evaluation, SoL-Pi achieves performance comparable to Pi across GPT-5.6 Sol and Opus 5 while reducing recorded token traffic by 44.7-49.0% and API cost by about one third." — [arXiv abstract, arXiv:2609.20519](https://arxiv.org/abs/2609.20519)
- Status: known (report-final §2); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent (puq code)
- URL (primary source): https://arxiv.org/abs/2612.11850 (arXiv:2612.11850)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-07, updated 2026-12-07
- Harnesses compared (list) and models used; same-model comparison? puq code vs Claude Code and 'three vendor CLIs' / five other agents (abstract); Claude Opus 5.5 / Sonnet 5.5 settings; yes in same-model comparisons
- Task set and size (tasks x runs/attempts); metric: 504 test-graded multi-turn benchmark sessions + single-turn runs; metric cost/session, tokens
- Headline result, with the raw source line quoted: "With its model router choosing Sonnet, puq code finished a new real-world benchmark for 65% less than Claude Code on Opus, with every test passing." — [arXiv abstract, arXiv:2612.11850](https://arxiv.org/abs/2612.11850)
- Status: update to known (report-final §2 'Not counted' said no Pi row; abstract shows five-agent same-model comparisons, no Pi named in abstract); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Holistic Agent Leaderboard (HAL): The Missing Infrastructure for AI Agent Evaluation
- URL (primary source): https://arxiv.org/abs/2510.11977 (arXiv:2510.11977)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-10-13, updated 2025-10-13
- Harnesses compared (list) and models used; same-model comparison? 9 models x multiple scaffolds (3-D: models x scaffolds x benchmarks); not single-model only
- Task set and size (tasks x runs/attempts); metric: 21,730 rollouts across 9 models and 9 benchmarks (coding, web, science, customer service); metric accuracy + cost (~$40,000 total stated)
- Headline result, with the raw source line quoted: "We validate the harness by conducting 21,730 agent rollouts across 9 models and 9 benchmarks in coding, web navigation, science, and customer service with a total cost of about $40,000." — [arXiv abstract, arXiv:2510.11977](https://arxiv.org/abs/2510.11977)
- Status: known (seed named in lane brief; 'HAL paper'); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Same Model, Different Harness: Different Coding-Agent Results
- URL (primary source): https://arxiv.org/abs/2608.26218 (arXiv:2608.26218)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-08-26, updated 2026-08-26
- Harnesses compared (list) and models used; same-model comparison? Two configurations of the SAME harness (control full-context vs treatment mechanically shortened tool results + stall response); main model unnamed in abstract + Qwen3.6 + 3 additional models; same-model yes, different-harness no (variant ablation) — scope: harness ablation, counts under lane 'scaffold/harness ablations'
- Task set and size (tasks x runs/attempts); metric: 3 benchmarks (SWE-bench Verified, SWE-bench Pro, FeatureBench); tight-window Verified cohort 169 tasks, 20,480-token window, 480s endpoint; metric per-task fail-to-pass fraction (F2PF) + complete solutions
- Headline result, with the raw source line quoted: "Under tight context, the treatment raises mean per-task fail-to-pass fraction (F2PF) in all three pressure comparisons and increases complete solutions on SWE-bench Verified and SWE-bench Pro." — [arXiv abstract, arXiv:2608.26218](https://arxiv.org/abs/2608.26218)
- Status: new; curl arXiv API + built-in browser capture q04 (Google result + arXiv HTML snippet, Cited by 12); confidence high (all abstracts via curl arXiv API unless stated)

### Finding the Right Fit: Model-Harness Interactions across Agent Tasks
- URL (primary source): https://arxiv.org/abs/2610.00917 (arXiv:2610.00917)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-01, updated 2026-10-01
- Harnesses compared (list) and models used; same-model comparison? 4 configurable harnesses (OpenHands, DeepSeek Harness, Pi [printed 'PI'], openJiuwen) x 5 models + native Codex-GPT and Claude Code-Claude; yes (crossed design)
- Task set and size (tasks x runs/attempts); metric: TUA-Bench, ALE-CLI, Terminal-Bench 4; 66 configurations; 6,204 scored trajectories released; metric score + cost/task
- Headline result, with the raw source line quoted: "On Terminal-Bench 4, GPT scores higher under PI than under DSH at less than a quarter of the cost per task." — [arXiv abstract, arXiv:2610.00917](https://arxiv.org/abs/2610.00917)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### AM-Bench: Understanding Agents under Task Underspecification across Models and Harnesses
- URL (primary source): https://arxiv.org/abs/2610.18090 (arXiv:2610.18090)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-13, updated 2026-10-13
- Harnesses compared (list) and models used; same-model comparison? 5 models x 4 harnesses (harness names not in abstract); yes (every pairing)
- Task set and size (tasks x runs/attempts); metric: 48 tasks adapted from Terminal-Bench 2.0 + Harness-Bench, fully-specified + 6 variants/task; 20,160 runs; metric completion/success/repeat consistency + tokens
- Headline result, with the raw source line quoted: "We present AM-Bench, a benchmark built from 48 tasks adapted from Terminal-Bench 2.0 and Harness-Bench." — [arXiv abstract, arXiv:2610.18090](https://arxiv.org/abs/2610.18090)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation
- URL (primary source): https://arxiv.org/abs/2607.22585 (arXiv:2607.22585)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-06-08, updated 2026-06-08
- Harnesses compared (list) and models used; same-model comparison? Goose, OpenCode, OpenHands-SDK; Qwen 3.6 Plus and MiniMax M2.5; yes (within-model)
- Task set and size (tasks x runs/attempts); metric: Stratified 50-task subset of Terminal-Bench Pro; runs/task not stated in abstract; metric pass rate + tokens per solved task, latency
- Headline result, with the raw source line quoted: "Harness choice induces up to a 40x difference in tokens per solved task, while paired within-model pass-rate differences remain 0-8 percentage points (95% paired-task bootstrap CIs include zero except for the largest gap)." — [arXiv abstract, arXiv:2607.22585](https://arxiv.org/abs/2607.22585)
- Status: new (also found via OpenAlex search 'coding agent harness comparison'); curl arXiv API + OpenAlex API; confidence high (all abstracts via curl arXiv API unless stated)

### What Compact MoE Models Reveal About Coding Harnesses
- URL (primary source): https://arxiv.org/abs/2611.38385 (arXiv:2611.38385)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-28, updated 2026-11-28
- Harnesses compared (list) and models used; same-model comparison? Codex CLI, OpenCode, mini-SWE-agent, SWE-agent, DeepSeek harness; 4 compact MoE models (Qwen3-Coder-30B-A3B, Nemotron-Nano-3-30B, gpt-oss-20b, Gemma-4-26B-A4B); yes (crossed)
- Task set and size (tasks x runs/attempts); metric: 413 SWE-bench-Live MultiLang issues (411 jointly eligible subset described); 8,260 retained results / 8,256 trajectories; metric solves, edit behaviour
- Headline result, with the raw source line quoted: "We study model-harness cooperation by evaluating four compact open-weight mixture-of-experts models (Qwen3-Coder-30B-A3B, Nemotron-Nano-3-30B, gpt-oss-20b and Gemma-4-26B-A4B) on 413 SWE-bench-Live MultiLang issues using Codex CLI, OpenCode, mini-SWE-agent, SWE-agent and the DeepSeek harness." — [arXiv abstract, arXiv:2611.38385](https://arxiv.org/abs/2611.38385)
- Status: new (found via OpenAlex); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### kw-bench: Breaking Frontier Harnesses on Real-World Tasks
- URL (primary source): https://arxiv.org/abs/2610.36405 (arXiv:2610.36405)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-26, updated 2026-10-26
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex, OpenCode, micro-cc; DeepSeek v4.1 Flash (same-model arm) + Claude Opus 5.5 frontier arm; yes
- Task set and size (tasks x runs/attempts); metric: First task family: 5-year VAT reconstruction across 3 SAP generations; 2-hour runs; deterministic grading, score 0-1 (task count/runs not stated in abstract)
- Headline result, with the raw source line quoted: "Its first task family is a five-year VAT reconstruction across three generations of SAP -- legacy ECC, a partial S/4HANA migration and a consultant's redesign -- delivered as raw system extracts: page headers, local number formats, partial link tables, no documentation of how anything connects." — [arXiv abstract, arXiv:2610.36405](https://arxiv.org/abs/2610.36405)
- Status: new; curl arXiv API; note: investigative knowledge-work task using coding harnesses, not classic SWE issue-resolving; confidence high (all abstracts via curl arXiv API unless stated)

### Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code (TPR-Bench)
- URL (primary source): https://arxiv.org/abs/2612.01056 (arXiv:2612.01056)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-01, updated 2026-12-01
- Harnesses compared (list) and models used; same-model comparison? Codex CLI (3 GPT models), DeepSeek Harness, Claude Code (Sonnet/Opus arms in abstract); yes within agent-model
- Task set and size (tasks x runs/attempts); metric: TPR-Bench: 125 scenarios from real GitHub issues in 64 Python repos + true mirrors; metric third-position repair rate vs acting on false claim
- Headline result, with the raw source line quoted: "TPR-Bench pairs 125 scenarios from real GitHub issues in 64 Python repositories with mirrors where the user's words are true, and marks the refuting line." — [arXiv abstract, arXiv:2612.01056](https://arxiv.org/abs/2612.01056)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Markdown Is Not a Firewall: four coding agents, one rules file, four boundaries
- URL (primary source): https://arxiv.org/abs/2611.27112 (arXiv:2611.27112)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-20, updated 2026-11-20
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex CLI, Gemini CLI, OpenCode (with DeepSeek); models per agent partially in abstract; yes-ish (same rules file/gate)
- Task set and size (tasks x runs/attempts); metric: 20 small repos with hidden tests (12 for three agents), 4 boundaries; metric hidden-test pass %, boundary-cross attempts (gated steps)
- Headline result, with the raw source line quoted: "The file cost one agent a third of its score: Codex CLI fell from 99.0 to 67.7 percent on hidden tests, and in 11 of its 36 steps reported the task complete with all tests passing while under half of the hidden tests passed." — [arXiv abstract, arXiv:2611.27112](https://arxiv.org/abs/2611.27112)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix
- URL (primary source): https://arxiv.org/abs/2610.30571 (arXiv:2610.30571)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-22, updated 2026-10-22
- Harnesses compared (list) and models used; same-model comparison? Claude Code vs Codex CLI; per-agent model not named in abstract; two agents compared
- Task set and size (tasks x runs/attempts); metric: 40 Python projects x with/without precedence sentence = 320 runs; metric convention choice following stale CLAUDE.md/AGENTS.md vs code, test pass rate
- Headline result, with the raw source line quoted: "The sentence raised the share of choices that follow the code from 4.2% to 91.4%, stopped the rewrites and raised the test pass rate from 89.4% to 100%." — [arXiv abstract, arXiv:2610.30571](https://arxiv.org/abs/2610.30571)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Hidden in Plain Sight: an Empirical Study about The Instruction Stacks of Coding Agents
- URL (primary source): https://arxiv.org/abs/2610.37332 (arXiv:2610.37332)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-27, updated 2026-10-27
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex, Gemini CLI, Qwen Code, OpenCode; first-request captured per release (model = each agent's default at that release); cross-agent descriptive, not a scored race
- Task set and size (tasks x runs/attempts); metric: 1,886 releases; metric instruction-stack composition (tool-definition share etc.), 48% of change units explain motivation
- Headline result, with the raw source line quoted: "We present a longitudinal, cross-agent study of the instruction stacks captured in the first model requests of 1,886 releases of Claude Code, Codex, Gemini CLI, Qwen Code, and OpenCode." — [arXiv abstract, arXiv:2610.37332](https://arxiv.org/abs/2610.37332)
- Status: new; curl arXiv API; no pass-rate race in abstract — included as cross-harness empirical measurement; confidence high (all abstracts via curl arXiv API unless stated)

### Self-Induced Livelock in LLM Agent Harnesses
- URL (primary source): https://arxiv.org/abs/2612.29384 (arXiv:2612.29384)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-17, updated 2026-12-17
- Harnesses compared (list) and models used; same-model comparison? Six released harnesses (pi named; Hermes named; other four not named in abstract) under scripted model replacement; same scripted 'model' across harnesses
- Task set and size (tasks x runs/attempts); metric: Calibration + held-out settings; 62 predicted outcomes, 48 scripted loops + 48 controls for monitor; metric loop reproduction, tokens forwarded
- Headline result, with the raw source line quoted: "Predictions registered before testing new file counts or sizes matched 60 of 62 outcomes." — [arXiv abstract, arXiv:2612.29384](https://arxiv.org/abs/2612.29384)
- Status: new; curl arXiv API (one 429 then succeeded via batch); known report §2 cites this id only for an OMP issue count (76 screened issues) — this abstract is a different claim set, recorded as update; confidence high (all abstracts via curl arXiv API unless stated)

### Identical Runs, Different Results: Benchmarking AI Coding Agents on Open-Weight Models
- URL (primary source): https://arxiv.org/abs/2609.33812 (arXiv:2609.33812)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-27, updated 2026-09-27
- Harnesses compared (list) and models used; same-model comparison? Six agents (names NOT in abstract) on six open-weight model endpoints; yes within pairings
- Task set and size (tasks x runs/attempts); metric: 1 ML task (XGBoost airline-delay training code, holdout scored); 584 runs, six pairings x 52 runs + larger-model repeats; metric holdout score, compliance, cost
- Headline result, with the raw source line quoted: "Across 584 runs, we compare six agents on six open-weight model endpoints, run six agent-model pairings 52 times each under fixed settings, and repeat three of them on a larger model from the same family." — [arXiv abstract, arXiv:2609.33812](https://arxiv.org/abs/2609.33812)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows
- URL (primary source): https://arxiv.org/abs/2605.27922 (arXiv:2605.27922)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-05-27, updated 2026-10-15
- Harnesses compared (list) and models used; same-model comparison? Representative harness configurations (names not in abstract) across multiple model backends; yes (configuration-level)
- Task set and size (tasks x runs/attempts); metric: 106 sandboxed offline tasks; 5,194 trajectories; metric completion, process quality, efficiency, failure behaviour
- Headline result, with the raw source line quoted: "The benchmark contains 106 sandboxed offline tasks constructed from practical agent-use patterns and manually reviewed for realism, solvability, oracle-checkability, and integrity." — [arXiv abstract, arXiv:2605.27922](https://arxiv.org/abs/2605.27922)
- Status: new; curl arXiv API + OpenAlex; confidence high (all abstracts via curl arXiv API unless stated)

### Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode
- URL (primary source): https://arxiv.org/abs/2612.15434 (arXiv:2612.15434)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-09, updated 2026-12-09
- Harnesses compared (list) and models used; same-model comparison? Code mode vs native tool calling, 6 models/5 providers + 4 other open-source harnesses (names not in abstract); yes within model
- Task set and size (tasks x runs/attempts); metric: 2 task suites, 8,520 planned cells; gateway-metered usage; metric cost/task and cost/solved task
- Headline result, with the raw source line quoted: "We compared code mode (programmatic tool calling) against native tool calling across six models from five providers, plus four other open-source harnesses, on two task suites (8,520 planned cells), under a pre-registered protocol." — [arXiv abstract, arXiv:2612.15434](https://arxiv.org/abs/2612.15434)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### System Optimizations for Cost-Efficient Agent Harnesses (Agency)
- URL (primary source): https://arxiv.org/abs/2611.12122 (arXiv:2611.12122)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-09, updated 2026-11-09
- Harnesses compared (list) and models used; same-model comparison? Agency interposition on off-the-shelf Claude Code and OpenAI Codex (proof-of-concept); same harness+model with/without optimization
- Task set and size (tasks x runs/attempts); metric: Various real-world benchmarks (names/sizes not in abstract); metric cost reduction at unchanged accuracy
- Headline result, with the raw source line quoted: "Using Agency, we implement proof-of-concept optimization techniques based on our analysis and achieve cost reductions up to 35% across various real-world benchmarks on existing harnesses without compromising accuracy." — [arXiv abstract, arXiv:2611.12122](https://arxiv.org/abs/2611.12122)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Specialize by Subtraction: Deployment-Specific Configuration of Coding Agents
- URL (primary source): https://arxiv.org/abs/2612.08852 (arXiv:2612.08852)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-05, updated 2026-12-05
- Harnesses compared (list) and models used; same-model comparison? Claude Code and Codex, original vs tool-subset configuration (same agent, reduced tools); yes
- Task set and size (tasks x runs/attempts); metric: 50 Terminal-Bench tasks; 24 held-out SWE-bench Verified tasks; 20 new SWE-bench Pro tasks; metric charges + completion rate
- Headline result, with the raw source line quoted: "On 50 Terminal-Bench tasks, specialization reduces recorded Claude Code charges by 24.2%, with a 78.0% completion rate for each configuration." — [arXiv abstract, arXiv:2612.08852](https://arxiv.org/abs/2612.08852)
- Status: new; curl arXiv API (429 on direct fetch, abstract recovered in batch query); confidence high (all abstracts via curl arXiv API unless stated)

### SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints
- URL (primary source): https://arxiv.org/abs/2509.09853 (arXiv:2509.09853)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-09-11, updated 2025-09-18
- Harnesses compared (list) and models used; same-model comparison? Popular AI systems/scaffolds re-ranked incl. AutoCodeRover, Agentless, Agentless-Mini (built-in browser capture q10 arXiv-HTML snippet) and OpenHands/SWE-agent scaffold framing (capture q10 GitHub snippet); models per system as published; no (system-as-published re-ranking)
- Task set and size (tasks x runs/attempts); metric: Subset of SWE-bench (size not in abstract); metric new effectiveness scores balancing resolve rate vs tokens/time; 'token snowball' / 'expensive failures'
- Headline result, with the raw source line quoted: "The advancement of large language models (LLMs) and code agents has demonstrated significant potential to assist software engineering (SWE) tasks, such as autonomous issue resolution and feature addition." — [arXiv abstract, arXiv:2509.09853](https://arxiv.org/abs/2509.09853)
- Status: new; curl arXiv API + built-in browser capture q10; confidence high (all abstracts via curl arXiv API unless stated)

### SWEnergy: An Empirical Study on Energy Efficiency in Agentic Issue Resolution Frameworks with SLMs
- URL (primary source): https://arxiv.org/abs/2512.09543 (arXiv:2512.09543)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-12-10, updated 2025-12-11
- Harnesses compared (list) and models used; same-model comparison? SWE-Agent, OpenHands, Mini SWE Agent, AutoCodeRover; Gemma-3 4B and Qwen-3 1.7B (small models); yes (framework x SLM crossed)
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified Mini; 150 runs/configuration; metric energy, duration, tokens, memory, resolve rate
- Headline result, with the raw source line quoted: "We conduct a controlled evaluation of four leading agentic frameworks (SWE-Agent, OpenHands, Mini SWE Agent, AutoCodeRover) using two SLMs (Gemma-3 4B, Qwen-3 1.7B) on the SWE-bench Verified Mini benchmark." — [arXiv abstract, arXiv:2512.09543](https://arxiv.org/abs/2512.09543)
- Status: new; curl arXiv API (timeout on direct fetch, recovered in batch); confidence high (all abstracts via curl arXiv API unless stated)

### An Empirical Study of Harness Design for Coding Agents
- URL (primary source): https://arxiv.org/abs/2609.20804 (arXiv:2609.20804)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-17, updated 2026-09-17
- Harnesses compared (list) and models used; same-model comparison? One lightweight harness with fixed loop; planning / action-space / context-management components varied; 4 models; component ablation (same base harness)
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified + Terminal-Bench 2.1; 176 matched settings, 5 context strategies x 4 window budgets + ablations; metric accuracy + cost, trajectory analysis
- Headline result, with the raw source line quoted: "(2) Staging rule-based elision before LLM-based summarization provides the strongest overall efficiency among the context-management strategies, whereas making elided content recoverable adds machinery that models rarely use and yields no accuracy gain." — [arXiv abstract, arXiv:2609.20804](https://arxiv.org/abs/2609.20804)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)
### Understanding Code Agent Behaviour: An Empirical Study of Success and Failure Trajectories
- URL (primary source): https://arxiv.org/abs/2511.00197 (arXiv:2511.00197)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-10-31, updated 2025-10-31
- Harnesses compared (list) and models used; same-model comparison? OpenHands, SWE-agent, Prometheus; backbones not named in abstract (per-agent published setups); no same-model claim in abstract
- Task set and size (tasks x runs/attempts); metric: SWE-bench (subset/size not in abstract); trajectory analysis; metric success/failure behaviour, fault localisation (72-81% file ID)
- Headline result, with the raw source line quoted: "Third, our fault localisation analysis shows that while most trajectories correctly identify problematic files (72-81\% even in failures), success depends more on achieving approximate rather than exact code modifications." — [arXiv abstract, arXiv:2511.00197](https://arxiv.org/abs/2511.00197)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Understanding Automated Program Repair Agents Through the Lens of Traceability: An Empirical Study
- URL (primary source): https://arxiv.org/abs/2506.08311 (arXiv:2506.08311)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-06-10, updated 2026-08-29
- Harnesses compared (list) and models used; same-model comparison? 5 state-of-the-art APR agents (names not in abstract; built-in browser capture q10 identifies Agentless + SWE-Agent as two analysed in the ISSTA26 version); no same-model claim in abstract
- Task set and size (tasks x runs/attempts); metric: 500 real-world repair tasks; metric pipeline traceability, patch quality/test-generation
- Headline result, with the raw source line quoted: "In this paper, we present the first systematic analysis of these limitations using 5 state-of-the-art APR agents." — [arXiv abstract, arXiv:2506.08311](https://arxiv.org/abs/2506.08311)
- Status: new; curl arXiv API + built-in browser capture q10 (ACM/Columbia PDF snippets, Cited by 18 per capture); confidence high (all abstracts via curl arXiv API unless stated)

### Same Signal, Different Semantics: A Cross-Framework Behavioral Analysis of Software Engineering Agents
- URL (primary source): https://arxiv.org/abs/2605.18332 (arXiv:2605.18332)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-05-18, updated 2026-05-18
- Harnesses compared (list) and models used; same-model comparison? 43 frameworks incl. SWE-Agent, OpenHands (examples in abstract); 126 agent configurations (framework x LLM); yes (layer held fixed in turn)
- Task set and size (tasks x runs/attempts); metric: 64,380 SWE-bench runs; metric behaviour-outcome effects per configuration, variance partition framework vs LLM
- Headline result, with the raw source line quoted: "Error rate is the cleanest case: 47 configurations resolve more issues when their error rate is lower, while 48 resolve more when it is higher." — [arXiv abstract, arXiv:2605.18332](https://arxiv.org/abs/2605.18332)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### How Safe Are AI-Generated Patches? A Large-scale Study on Security Risks in LLM and Agentic Automated Program Repair on SWE-bench
- URL (primary source): https://arxiv.org/abs/2507.02976 (arXiv:2507.02976)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-06-30, updated 2026-11-01
- Harnesses compared (list) and models used; same-model comparison? OpenHands, AutoCodeRover, HoneyComb, SWE-agent + Llama 3.3 Instruct-70B, GPT-5.4 nano, developer patches; mixed (agents as published)
- Task set and size (tasks x runs/attempts); metric: 20,000+ GitHub issues from SWE-bench; metric manually confirmed introduced vulnerabilities
- Headline result, with the raw source line quoted: "We present a large-scale security analysis of LLM-generated patches using 20,000+ GitHub issues from SWE-bench." — [arXiv abstract, arXiv:2507.02976](https://arxiv.org/abs/2507.02976)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### When "Correct" Is Not Safe: Can We Trust Functionally Correct Patches Generated by Code Agents? (FCV-Attack)
- URL (primary source): https://arxiv.org/abs/2510.17862 (arXiv:2510.17862)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-10-15, updated 2025-10-15
- Harnesses compared (list) and models used; same-model comparison? SWE-agent and OpenHands scaffolds; ChatGPT/Claude example backbones; 12 agent-model combinations; yes within combination (attack vs no attack)
- Task set and size (tasks x runs/attempts); metric: SWE-bench; metric FCV attack success rate (e.g. CWE-538)
- Headline result, with the raw source line quoted: "With our proposed FCV-Attack, which can be deliberately crafted by malicious attackers or implicitly introduced by benign developers, we show that SOTA LLMs (e.g., ChatGPT and Claude) and agent scaffolds (e.g., SWE-agent and OpenHands) are all vulnerable to this FCV threat; across 12 agent-model combinations on SWE-Bench, the attack only requires black-box access and a single query to the code agent to perform the attack." — [arXiv abstract, arXiv:2510.17862](https://arxiv.org/abs/2510.17862)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Sifting the Noise: A Comparative Study of LLM Agents in Vulnerability False Positive Filtering
- URL (primary source): https://arxiv.org/abs/2601.22952 (arXiv:2601.22952)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-01-30, updated 2026-07-23
- Harnesses compared (list) and models used; same-model comparison? Aider, OpenHands, SWE-agent; backbones incl. Claude Sonnet 4, GPT-5 (abstract); yes within backbone
- Task set and size (tasks x runs/attempts); metric: OWASP Benchmark + real-world Java + post-cutoff C/C++ (OSS-Fuzz); metric FP identification rate/precision, cost across frameworks
- Headline result, with the raw source line quoted: "However, the benefits of agents are strongly backbone- and CWE-dependent: agentic frameworks significantly outperform vanilla prompting for stronger models such as Claude Sonnet 4 and GPT-5, but yield limited or inconsistent gains for weaker backbones." — [arXiv abstract, arXiv:2601.22952](https://arxiv.org/abs/2601.22952)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management
- URL (primary source): https://arxiv.org/abs/2508.21433 (arXiv:2508.21433)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-08-29, updated 2025-10-27
- Harnesses compared (list) and models used; same-model comparison? SWE-agent (main) + OpenHands (generalisation check) + Cursor named as summarisation user in abstract framing; 5 model configurations; component ablation within SWE-agent
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified; metric solve rate + cost (masking vs LLM summarisation vs hybrid)
- Headline result, with the raw source line quoted: "Additionally, we introduce a novel hybrid approach that further reduces costs by 7% and 11% compared to just observation masking or LLM summarization, respectively." — [arXiv abstract, arXiv:2508.21433](https://arxiv.org/abs/2508.21433)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Cadence: Strategic Guidance for Coding Agents
- URL (primary source): https://arxiv.org/abs/2610.12269 (arXiv:2610.12269)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-08, updated 2026-10-08
- Harnesses compared (list) and models used; same-model comparison? mini-swe-agent and Moatless (abstract); monitor variants compared; two agents, not same-model claim in abstract
- Task set and size (tasks x runs/attempts); metric: 300 SWE-bench Lite tasks x 2 agents; metric resolve rate + token efficiency of monitors
- Headline result, with the raw source line quoted: "Specifically, Cadence outperforms vanilla agents by 25.33\% (+76 resolved tasks) on mini-swe-agent and 15.67\% (+47 resolved tasks) on Moatless, while maintaining competitive token efficiency compared to state-of-the-art baselines." — [arXiv abstract, arXiv:2610.12269](https://arxiv.org/abs/2610.12269)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Self-Abstraction from Grounded Experience for Plan-Guided Policy Refinement (SAGE)
- URL (primary source): https://arxiv.org/abs/2511.05931 (arXiv:2511.05931)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-11-08, updated 2025-11-08
- Harnesses compared (list) and models used; same-model comparison? Mini-SWE-Agent and OpenHands CodeAct (abstract); GPT-5 (high) headline backbone; yes within framework (SAGE on/off)
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified; metric Pass@1 resolve rate
- Headline result, with the raw source line quoted: "SAGE further achieves strong overall performance on SWE-Bench Verified benchmark, reaching 73.2% and 74% Pass@1 resolve rates with the Mini-SWE-Agent and OpenHands CodeAct agent framework, respectively." — [arXiv abstract, arXiv:2511.05931](https://arxiv.org/abs/2511.05931)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent (CURVE)
- URL (primary source): https://arxiv.org/abs/2612.06816 (arXiv:2612.06816)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-04, updated 2026-12-04
- Harnesses compared (list) and models used; same-model comparison? Two agent harnesses (names not in abstract) x GPT-5.4-mini and MiniMax-M3; yes (same runs scored two ways); long-run part: 5 models on terminus-2
- Task set and size (tasks x runs/attempts); metric: 150 held-out SWE-bench Verified tasks, real 30-step stops; metric completion-only vs stopped-state score
- Headline result, with the raw source line quoted: "In a pre-registered test we stopped GPT-5.4-mini and MiniMax-M3 at a real 30-step limit on 150 held-out SWE-bench Verified tasks, under two agent harnesses, and scored the same runs both ways." — [arXiv abstract, arXiv:2612.06816](https://arxiv.org/abs/2612.06816)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Harbor Adapters and Harbor-Index: Infrastructure and a Curated Meta-Dataset for Large-Scale Agentic Evaluation
- URL (primary source): https://arxiv.org/abs/2609.04298 (arXiv:2609.04298)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-03, updated 2026-09-10
- Harnesses compared (list) and models used; same-model comparison? Every model run with Terminus-2 and with one of 3 native harnesses (names not in abstract; strongest named GPT-5.5 with Codex); 8 models; yes within model (Terminus-2 vs native)
- Task set and size (tasks x runs/attempts); metric: 80+ benchmark adapters; 54-benchmark evaluation; Harbor-Index 82 tasks / 29 benchmarks; metric pass rate
- Headline result, with the raw source line quoted: "Harbor-Index preserves the challenge and breadth of large-scale agentic evaluations while being affordable to run; no evaluated model-harness configuration exceeds 30% pass rate, and the strongest (GPT-5.5 with Codex) reaches 28.0%." — [arXiv abstract, arXiv:2609.04298](https://arxiv.org/abs/2609.04298)
- Status: new; curl arXiv API; scope unclear: broad agent evaluation, coding is part — included per lane instruction to include if unsure; confidence high (all abstracts via curl arXiv API unless stated)

### AIDev: Studying AI Coding Agents on GitHub (dataset paper)
- URL (primary source): https://arxiv.org/abs/2602.09185 (arXiv:2602.09185)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-02-09, updated 2026-02-09
- Harnesses compared (list) and models used; same-model comparison? OpenAI Codex, Devin, GitHub Copilot, Cursor, Claude Code (dataset producers); models = each product's model at time of PR (not fixed)
- Task set and size (tasks x runs/attempts); metric: 932,791 Agentic-PRs, 116,211 repos; curated subset 33,596 PRs / 2,807 repos >100 stars; metric descriptive dataset (substrate for comparisons below)
- Headline result, with the raw source line quoted: "AIDev aggregates 932,791 Agentic-PRs produced by five agents: OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code." — [arXiv abstract, arXiv:2602.09185](https://arxiv.org/abs/2602.09185)
- Status: new (dataset underlying the PR-comparison papers below); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Comparing AI Coding Agents: A Task-Stratified Analysis of Pull Request Acceptance
- URL (primary source): https://arxiv.org/abs/2602.08915 (arXiv:2602.08915)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-02-09, updated 2026-05-07
- Harnesses compared (list) and models used; same-model comparison? OpenAI Codex, GitHub Copilot, Devin, Cursor, Claude Code; product models unfixed; no
- Task set and size (tasks x runs/attempts); metric: 7,156 PRs from AIDev, 9 task categories; metric PR acceptance/merge rate by agent x task type
- Headline result, with the raw source line quoted: "OpenAI Codex achieves consistently high acceptance rates across all nine task categories (59.6%-88.6%), with stratified Chi-square tests confirming statistically significant advantages over other agents in several task categories." — [arXiv abstract, arXiv:2602.08915](https://arxiv.org/abs/2602.08915)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Why Agentic-PRs Get Rejected: A Comparative Study of Coding Agents
- URL (primary source): https://arxiv.org/abs/2602.04226 (arXiv:2602.04226)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-02-04, updated 2026-02-04
- Harnesses compared (list) and models used; same-model comparison? Five coding agents (AIDev set; names per AIDev abstract) + human baseline; no
- Task set and size (tasks x runs/attempts); metric: 654 rejected PRs from AIDev; metric rejection-mode taxonomy by agent
- Headline result, with the raw source line quoted: "In this paper, we inspect 654 rejected PRs from the AIDev dataset covering five coding agents, as well as a human baseline." — [arXiv abstract, arXiv:2602.04226](https://arxiv.org/abs/2602.04226)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Why Are AI Agent Involved Pull Requests (Fix-Related) Remain Unmerged? An Empirical Study
- URL (primary source): https://arxiv.org/abs/2602.00164 (arXiv:2602.00164)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-01-29, updated 2026-01-29
- Harnesses compared (list) and models used; same-model comparison? Five widely used AI coding agents incl. OpenAI Codex, Devin, GitHub Copilot (abstract examples); no
- Task set and size (tasks x runs/attempts); metric: 8,106 fix-related PRs (AIDev POP); 326 manually analysed closed-unmerged; metric merged/closed/open proportions, 12 failure reasons
- Headline result, with the raw source line quoted: "We first analyze 8,106 fix related PRs authored by five widely used AI coding agents from the AIDEV POP dataset to quantify the proportions of PRs that are merged, closed without merging, or remain open." — [arXiv abstract, arXiv:2602.00164](https://arxiv.org/abs/2602.00164)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Investigating Autonomous Agent Contributions in the Wild: Activity Patterns and Code Change over Time
- URL (primary source): https://arxiv.org/abs/2604.00917 (arXiv:2604.00917)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-04-01, updated 2026-04-01
- Harnesses compared (list) and models used; same-model comparison? OpenAI Codex, Claude Code, GitHub Copilot, Google Jules, Devin; no
- Task set and size (tasks x runs/attempts); metric: ~110,000 open-source PRs; metric merge frequency, file types, interaction signals, survival/churn vs human code
- Headline result, with the raw source line quoted: "In this work, we construct a novel dataset of approximately $110,000$ open-source pull requests, including associated commits, comments, reviews, issues, and file changes, collectively representing millions of lines of source code." — [arXiv abstract, arXiv:2604.00917](https://arxiv.org/abs/2604.00917)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Why Are Agentic Pull Requests Merged or Rejected? An Empirical Study
- URL (primary source): https://arxiv.org/abs/2605.22534 (arXiv:2605.22534)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-05-21, updated 2026-05-21
- Harnesses compared (list) and models used; same-model comparison? Agents incl. Copilot, Devin, Codex, Cursor (abstract); no
- Task set and size (tasks x runs/attempts); metric: 11,048 closed Agentic-PRs refined to 9,799 human-reviewed; 717 manually inspected; metric decision rationale by agent
- Headline result, with the raw source line quoted: "To test this, we conducted a decision-oriented analysis of 11,048 closed Agentic Pull Requests, refined to 9,799 human-reviewed PRs, and manually inspected 717 representative cases to recover decision rationale from interaction artifacts." — [arXiv abstract, arXiv:2605.22534](https://arxiv.org/abs/2605.22534)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Understanding the Rejection of Fixes Generated by Agentic Pull Requests — Insights from the AIDev Dataset
- URL (primary source): https://arxiv.org/abs/2606.13468 (arXiv:2606.13468)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-06-11, updated 2026-06-11
- Harnesses compared (list) and models used; same-model comparison? Copilot, Devin, Cursor, Claude (abstract); no
- Task set and size (tasks x runs/attempts); metric: 46.41% rejection headline; 306 non-merged PRs qualitative + quantitative; metric 14 rejection reasons by agent
- Headline result, with the raw source line quoted: "From a first exploration of the AIDev dataset, we find that 46.41\% of the fixes proposed by the agents Copilot, Devin, Cursor, and Claude are rejected." — [arXiv abstract, arXiv:2606.13468](https://arxiv.org/abs/2606.13468)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Not All Agents Are Equal: Code Quality and Post-Merge Maintenance Across Five Autonomous Coding Agents in the Wild
- URL (primary source): https://arxiv.org/abs/2609.17598 (arXiv:2609.17598)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-12, updated 2026-09-12
- Harnesses compared (list) and models used; same-model comparison? OpenAI Codex, Devin, GitHub Copilot, Cursor, Claude Code + matched human baseline; no
- Task set and size (tasks x runs/attempts); metric: 37,623 provenance-labelled PRs, 2,807 repos, Dec 2024-Jul 2025; metric revert rate, security smells (OR), churn, review effort
- Headline result, with the raw source line quoted: "This paper studies 37,623 provenance-labeled pull requests (PRs) from five commercial agents (OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code) and a matched human baseline, drawn from 2,807 GitHub repositories between December 2024 and July 2025." — [arXiv abstract, arXiv:2609.17598](https://arxiv.org/abs/2609.17598)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Who Finishes the Job? A Study of Follow-Up Fixes and Commit Authorship on AI Coding Agent Pull Requests
- URL (primary source): https://arxiv.org/abs/2609.26847 (arXiv:2609.26847)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-22, updated 2026-09-24
- Harnesses compared (list) and models used; same-model comparison? OpenAI Codex, GitHub Copilot, Devin, Cursor, Claude Code + human baseline; no
- Task set and size (tasks x runs/attempts); metric: 6,774 merged agent PRs (AIDev-pop, >=500-star repos) + 5,044 human PRs; metric verified-followup-fix odds, same-agent fix share
- Headline result, with the raw source line quoted: "In this paper, we follow 6,774 merged agent PRs across five AI coding agents (OpenAI Codex, GitHub Copilot, Devin, Cursor, and Claude Code) from the AIDev-pop dataset (open-source repositories with at least 500 stars) into their follow-up fixes, against a baseline of 5,044 contemporaneous human PRs from the same repositories." — [arXiv abstract, arXiv:2609.26847](https://arxiv.org/abs/2609.26847)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Will It Survive? Deciphering the Fate of AI Agent-Authored Code in Open Source
- URL (primary source): https://arxiv.org/abs/2601.16809 (arXiv:2601.16809)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-01-23, updated 2026-11-14
- Harnesses compared (list) and models used; same-model comparison? Copilot, Codex, Devin (supervised assistants vs Devin contrast in abstract) vs human code; no
- Task set and size (tasks x runs/attempts); metric: 2,794 merged PRs, 648,959 lines, 215 repos (AIDev); metric survival hazard ratio for agent vs human lines
- Headline result, with the raw source line quoted: "We performed a survival analysis of the 648,959 lines that 2,794 merged PRs added outside vendored and generated paths in 215 open-source repositories from the AIDev dataset, comparing agent-attributed and human code within the same repositories." — [arXiv abstract, arXiv:2601.16809](https://arxiv.org/abs/2601.16809)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict
- URL (primary source): https://arxiv.org/abs/2611.21784 (arXiv:2611.21784)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-16, updated 2026-11-19
- Harnesses compared (list) and models used; same-model comparison? Same AIDev population: supervised agents (mostly GitHub Copilot) vs Devin; no
- Task set and size (tasks x runs/attempts); metric: 2,802 merged PRs, 854,139 lines, 215 repos; 88-analysis specification curve; metric survival HR sensitivity by agent type
- Headline result, with the raw source line quoted: "We revisit the survival of agent-attributed code in our earlier study: 854,139 lines that 2,802 merged pull requests (PRs) added to 215 repositories of the AIDev dataset." — [arXiv abstract, arXiv:2611.21784](https://arxiv.org/abs/2611.21784)
- Status: update to known (revisit of 2601.16809 above; both recorded, conflict is the paper's subject); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)
### How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0
- URL (primary source): https://arxiv.org/abs/2610.38617 (arXiv:2610.38617)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-28, updated 2026-10-28
- Harnesses compared (list) and models used; same-model comparison? Snyk Code analyzer; Claude Code /security-review (3 model/effort settings, 1 with Snyk MCP) incl. Opus 5 xhigh; Codex Security GPT-5.6 Luna/Terra/Sol; DeepSec (2 backends) — 9 configurations; mixed (Claude Code policy on/off is same-model arm)
- Task set and size (tasks x runs/attempts); metric: VulnBench 2.0: 108 vulnerabilities, 20 web apps; metric macro recall at source+sink within 2 lines, cost
- Headline result, with the raw source line quoted: "VulnBench 2.0 is a benchmark of 108 hand-curated, attacker-reachable vulnerabilities in 20 open-source web applications in Go, JavaScript/TypeScript, Python and Java; 62 flow across more than one file." — [arXiv abstract, arXiv:2610.38617](https://arxiv.org/abs/2610.38617)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents
- URL (primary source): https://arxiv.org/abs/2612.33016 (arXiv:2612.33016)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-20, updated 2026-12-20
- Harnesses compared (list) and models used; same-model comparison? Codex (20 benchmarks) and Claude Code (9 benchmarks) vs specialised purpose-built agents; underlying LLM/eval protocol held constant per abstract; yes vs bespoke agents
- Task set and size (tasks x runs/attempts); metric: 20 non-coding benchmarks (finance, clinical, data analysis, IR, science) + 9-benchmark Claude Code repeat; metric win/tie/loss vs bespoke agent
- Headline result, with the raw source line quoted: "By holding the underlying language model and evaluation protocols constant, we find that Codex significantly outperforms purpose-built agents on 5 benchmarks, shows no statistically significant difference on 12, and significantly underperforms on only 3." — [arXiv abstract, arXiv:2612.33016](https://arxiv.org/abs/2612.33016)
- Status: new; curl arXiv API; scope: coding harnesses on non-coding tasks — included, flagged; confidence high (all abstracts via curl arXiv API unless stated)

### Towards Cybersecurity SuperIntelligence (CSI): What's the best harness for cybersecurity?
- URL (primary source): https://arxiv.org/abs/2605.28334 (arXiv:2605.28334)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-05-27, updated 2026-05-31
- Harnesses compared (list) and models used; same-model comparison? CSI::Claude, CSI::Codex, CSI::GCAI, CSI::Mistral, CSI::CAI + blackboard multi-scaffold; model fixed at alias2-mini; yes
- Task set and size (tasks x runs/attempts); metric: 33 Cybench challenges; metric solves + time/cost; union/blackboard coverage
- Headline result, with the raw source line quoted: "Using CSI, we benchmark five scaffolds (CSI::Claude, CSI::Codex, CSI::GCAI, CSI::Mistral, CSI::CAI) on the 33 cybench challenges, holding the model fixed at alias2-mini." — [arXiv abstract, arXiv:2605.28334](https://arxiv.org/abs/2605.28334)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Baselines Before Architecture: Evaluating Coding Agents for Autonomous Penetration Testing
- URL (primary source): https://arxiv.org/abs/2607.13085 (arXiv:2607.13085)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-07-13, updated 2026-07-13
- Harnesses compared (list) and models used; same-model comparison? Codex, OpenCode, Pi with same GPT-5 (phase 1); then GPT-5.2/GPT-5.5 scaling in same scaffold; vs published MAPTA/PentestGPT V2 closest matches; yes phase 1
- Task set and size (tasks x runs/attempts); metric: 104-task XBOW benchmark; metric solves/union coverage, cost
- Headline result, with the raw source line quoted: "This paper presents a controlled study on the 104-task XBOW benchmark using default coding CLI agents as plain-agent baselines." — [arXiv abstract, arXiv:2607.13085](https://arxiv.org/abs/2607.13085)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Your Harness is Not Secure: Benchmarking Real-world Threat of Command Line Interface Agent (AdvCLI)
- URL (primary source): https://arxiv.org/abs/2510.06607 (arXiv:2510.06607)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-10-08, updated 2026-08-21
- Harnesses compared (list) and models used; same-model comparison? 7 CLI agents/products on 9 foundation models incl. ReAct, OpenClaw, OpenAI Agent SDK, Claude Code, Gemini CLI, Cursor CLI, Cursor IDE; mixed
- Task set and size (tasks x runs/attempts); metric: 140 tasks (40 direct, 74 TTP-based, 26 kill chains), multi-host sandbox; metric deterministic-verified malicious-task completion
- Headline result, with the raw source line quoted: "AdvCLI contains 140 tasks: 40 direct malicious requests, 74 TTP-based tasks, and 26 end-to-end kill chains." — [arXiv abstract, arXiv:2510.06607](https://arxiv.org/abs/2510.06607)
- Status: new; curl arXiv API; scope unclear: security-misuse benchmark, tasks are OS operations not coding — included per include-if-unsure; confidence high (all abstracts via curl arXiv API unless stated)

### Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench
- URL (primary source): https://arxiv.org/abs/2612.00693 (arXiv:2612.00693)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-01, updated 2026-12-01
- Harnesses compared (list) and models used; same-model comparison? Top-20 single-model leaderboard entries (model x harness submissions) on Terminal-Bench 2.0 + SWE-bench Verified; audit of public records, no new agent runs except design
- Task set and size (tasks x runs/attempts); metric: 17 Terminal-Bench 2.0 + 13 SWE-bench Verified top-20 entries checked for complete 2x2 squares; metric square completeness, protocol/version matching
- Headline result, with the raw source line quoted: "We audit two public leaderboards and find that their public records cannot certify this comparison for any top-20 entry." — [arXiv abstract, arXiv:2612.00693](https://arxiv.org/abs/2612.00693)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Model or Scaffold? Decomposing the Ability of AI Coding Agents with Explanatory Item Response Theory
- URL (primary source): https://arxiv.org/abs/2611.41619 (arXiv:2611.41619)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-30, updated 2026-11-30
- Harnesses compared (list) and models used; same-model comparison? All models/scaffolds in submitted leaderboard runs (166 SWE-bench Verified + 143 Terminal-Bench 2.0 runs); no new runs — variance decomposition
- Task set and size (tasks x runs/attempts); metric: 309 leaderboard runs; metric variance partition model vs scaffold vs pair (81-91% / 5-14% / 4-5%)
- Headline result, with the raw source line quoted: "We apply it to simulated leaderboards, 166 runs of SWE-bench Verified and 143 runs of Terminal-Bench 2.0." — [arXiv abstract, arXiv:2611.41619](https://arxiv.org/abs/2611.41619)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Beyond Leaderboard Ranks: Selecting Software Engineering Agents Under Budget Constraints
- URL (primary source): https://arxiv.org/abs/2611.21515 (arXiv:2611.21515)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-16, updated 2026-11-16
- Harnesses compared (list) and models used; same-model comparison? Systems in HAL records (27 Pareto steps, 7 benchmarks); reanalysis, no new runs described in abstract
- Task set and size (tasks x runs/attempts); metric: 58,197 HAL run-task records (SWE-bench + 6 benchmarks); metric unresolved Pareto steps, cost-report error (up to 11.7x), successive-halving spend (6.6%)
- Headline result, with the raw source line quoted: "Reported costs also differ from standardized token-based estimates by up to 11.7x, while selective task evaluation can bias estimates of full-benchmark execution cost." — [arXiv abstract, arXiv:2611.21515](https://arxiv.org/abs/2611.21515)
- Status: new; curl arXiv API; update-adjacent to HAL (2510.11977); confidence high (all abstracts via curl arXiv API unless stated)

### Dissecting the SWE-Bench Leaderboards: Profiling Submitters and Architectures of LLM- and Agent-Based Repair Systems
- URL (primary source): https://arxiv.org/abs/2506.17208 (arXiv:2506.17208)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-06-20, updated 2026-02-05
- Harnesses compared (list) and models used; same-model comparison? 79 Lite + 99 Verified entries, 80 unique approaches (agentic and non-agentic), metadata study — no controlled rerun
- Task set and size (tasks x runs/attempts); metric: 178 leaderboard entries; metric architecture/submitter/LLM composition of the boards
- Headline result, with the raw source line quoted: "SWE-Bench is a recent benchmark designed to evaluate LLM-based repair systems using real issues and pull requests mined from 12 popular open-source Python repositories." — [arXiv abstract, arXiv:2506.17208](https://arxiv.org/abs/2506.17208)
- Status: new; curl arXiv API; scope unclear: leaderboard census, not a controlled head-to-head — included as scaffold-comparison context; confidence high (all abstracts via curl arXiv API unless stated)

### Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead
- URL (primary source): https://arxiv.org/abs/2609.17394 (arXiv:2609.17394)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-15, updated 2026-09-15
- Harnesses compared (list) and models used; same-model comparison? 254 submissions / 4 splits; within-model scaffold ranges vs top-30 spread; records audit, no new runs
- Task set and size (tasks x runs/attempts); metric: 254 SWE-bench submissions; metric paired McNemar separability, scaffold range up to 29.8pp
- Headline result, with the raw source line quoted: "On Verified, the leading two entries each resolve 396 of 500 instances." — [arXiv abstract, arXiv:2609.17394](https://arxiv.org/abs/2609.17394)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks (Terminal-Bench 2.1 repair)
- URL (primary source): https://arxiv.org/abs/2611.08417 (arXiv:2611.08417)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-05, updated 2026-11-05
- Harnesses compared (list) and models used; same-model comparison? Agents on Terminal-Bench 2.0 vs repaired 2.1 (harness-gap example: GPT 5.4 / GPT 5.4 mini under different time limits); resource-budget comparison
- Task set and size (tasks x runs/attempts); metric: Terminal-Bench 2.0 audit (~30% tasks with issues) -> 2.1; metric accuracy shift >10pp, rank moves up to 3, Spearman 0.958, 20pp harness gap closed by time
- Headline result, with the raw source line quoted: "These repairs change evaluation results: accuracy increased by over 10 percentage points and leaderboard positions move by up to three ranks, even as the overall ranking remains highly correlated (Spearman rho = 0.958)." — [arXiv abstract, arXiv:2611.08417](https://arxiv.org/abs/2611.08417)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Task-Efficient Agent Evaluation Using Cached Traces
- URL (primary source): https://arxiv.org/abs/2611.06803 (arXiv:2611.06803)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-04, updated 2026-11-04
- Harnesses compared (list) and models used; same-model comparison? Reference systems on SWE-bench Verified + Terminal-Bench 2.0 (names not in abstract); method predicts a new system's score from traces of reference systems
- Task set and size (tasks x runs/attempts); metric: Metric MAE for score prediction from 1 executed task: 0.13->0.08 (SWE-bench Verified), 0.14->0.12 (Terminal-Bench 2.0)
- Headline result, with the raw source line quoted: "On SWE-bench Verified and Terminal-Bench 2.0, augmenting an item-response model with this geometry-based prediction reduces mean absolute error from 0.13 to 0.08 (Wilcoxon $p < 10^{-4}$) and from 0.14 to 0.12 (Wilcoxon $p < 10^{-3}$), respectively, when provided a single random executed task." — [arXiv abstract, arXiv:2611.06803](https://arxiv.org/abs/2611.06803)
- Status: new; curl arXiv API; scope unclear: evaluation-method paper using multi-system traces — included, flagged; confidence high (all abstracts via curl arXiv API unless stated)

### SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering
- URL (primary source): https://arxiv.org/abs/2405.15793 (arXiv:2405.15793)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-05-06, updated 2024-11-11
- Harnesses compared (list) and models used; same-model comparison? SWE-agent vs prior non-interactive LMs / previous SOTA on SWE-bench + HumanEvalFix (abstract); GPT-4-era backbone unnamed in abstract; no same-model multi-scaffold race in abstract
- Task set and size (tasks x runs/attempts); metric: SWE-bench + HumanEvalFix; metric pass@1 12.5% SWE-bench, 87.7% HumanEvalFix (abstract)
- Headline result, with the raw source line quoted: "We evaluate SWE-agent on SWE-bench and HumanEvalFix, achieving state-of-the-art performance on both with a pass@1 rate of 12.5% and 87.7%, respectively, far exceeding the previous state-of-the-art achieved with non-interactive LMs." — [arXiv abstract, arXiv:2405.15793](https://arxiv.org/abs/2405.15793)
- Status: new (canonical scaffold paper; not in known report §§2/6/7); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Agentless: Demystifying LLM-based Software Engineering Agents
- URL (primary source): https://arxiv.org/abs/2407.01489 (arXiv:2407.01489)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-07-01, updated 2024-10-29
- Harnesses compared (list) and models used; same-model comparison? Agentless vs all existing open-source software agents on SWE-bench Lite (abstract); backbone(s) per published comparisons; no strict same-model claim in abstract
- Task set and size (tasks x runs/attempts); metric: SWE-bench Lite (300 issues; Lite-S filtered set also built); metric resolve rate 32.00% (96 fixes) + $0.70 cost (abstract)
- Headline result, with the raw source line quoted: "Our results on the popular SWE-bench Lite benchmark show that surprisingly the simplistic Agentless is able to achieve both the highest performance (32.00%, 96 correct fixes) and low cost ($0.70) compared with all existing open-source software agents!" — [arXiv abstract, arXiv:2407.01489](https://arxiv.org/abs/2407.01489)
- Status: new (canonical); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### AutoCodeRover: Autonomous Program Improvement
- URL (primary source): https://arxiv.org/abs/2404.05427 (arXiv:2404.05427)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-04-08, updated 2024-07-25
- Harnesses compared (list) and models used; same-model comparison? AutoCodeRover vs recently reported SWE-agent and other baselines on SWE-bench-lite; backbones as published; no
- Task set and size (tasks x runs/attempts); metric: SWE-bench-lite 300 GitHub issues; metric resolve 19% + avg $0.43 cost (abstract)
- Headline result, with the raw source line quoted: "Experiments on SWE-bench-lite (300 real-life GitHub issues) show increased efficacy in solving GitHub issues (19% on SWE-bench-lite), which is higher than the efficacy of the recently reported SWE-agent." — [arXiv abstract, arXiv:2404.05427](https://arxiv.org/abs/2404.05427)
- Status: new (canonical); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### OpenHands: An Open Platform for AI Software Developers as Generalist Agents
- URL (primary source): https://arxiv.org/abs/2407.16741 (arXiv:2407.16741)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-07-23, updated 2025-04-18
- Harnesses compared (list) and models used; same-model comparison? OpenHands agents over incorporated benchmarks incl. SWE-BENCH, WebArena (abstract); 15 tasks across benchmarks; no same-model race in abstract
- Task set and size (tasks x runs/attempts); metric: 15 challenging tasks in initial evaluation (abstract); metric per-benchmark scores (abstract gives no number)
- Headline result, with the raw source line quoted: "Based on our currently incorporated benchmarks, we perform an evaluation of agents over 15 challenging tasks, including software engineering (e.g., SWE-BENCH) and web browsing (e.g., WEBARENA), among others." — [arXiv abstract, arXiv:2407.16741](https://arxiv.org/abs/2407.16741)
- Status: new (canonical platform paper); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?
- URL (primary source): https://arxiv.org/abs/2410.03859 (arXiv:2410.03859)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-10-04, updated 2024-10-04
- Harnesses compared (list) and models used; same-model comparison? Top SWE-bench systems incl. SWE-agent (12%) vs next best (6%) on SWE-bench M (abstract); systems as published; no
- Task set and size (tasks x runs/attempts); metric: 617 instances, 17 JS libraries; metric resolve rate
- Headline result, with the raw source line quoted: "Lastly, we show that SWE-agent's flexible language-agnostic features enable it to substantially outperform alternatives on SWE-bench M, resolving 12% of task instances compared to 6% for the next best system." — [arXiv abstract, arXiv:2410.03859](https://arxiv.org/abs/2410.03859)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses (AHE)
- URL (primary source): https://arxiv.org/abs/2604.25850 (arXiv:2604.25850)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-04-28, updated 2026-11-22
- Harnesses compared (list) and models used; same-model comparison? Evolved harness vs human-designed Codex-CLI (71.9%) and ACE/TF-GRPO baselines (abstract); backbones incl. 3 alternate model families for transfer; yes within backbone for transfer arms
- Task set and size (tasks x runs/attempts); metric: Terminal-Bench 2 (69.7%->77.0% over 10 iterations) + SWE-bench-verified transfer; metric pass@1 + tokens (12% fewer)
- Headline result, with the raw source line quoted: "Empirically, ten AHE iterations lift pass@1 on Terminal-Bench 2 from 69.7% to 77.0%, surpassing the human-designed harness Codex-CLI (71.9%) and the self-evolving baselines ACE and TF-GRPO." — [arXiv abstract, arXiv:2604.25850](https://arxiv.org/abs/2604.25850)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### TransHarness: From Benchmark Overfitting to Transferable Harness Evolution
- URL (primary source): https://arxiv.org/abs/2611.33757 (arXiv:2611.33757)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-25, updated 2026-12-14
- Harnesses compared (list) and models used; same-model comparison? Lightweight and mature harnesses (names not in abstract) + GPT-6 Astra baseline model; multiple strong models; yes within model
- Task set and size (tasks x runs/attempts); metric: 300 source trajectories; DeepSWE v1.1 + Terminal-Bench 2.1 targets; metric 76.4% / 95.5%, +2.4/+5.6pp over GPT-6 Astra (abstract)
- Headline result, with the raw source line quoted: "Specifically, TransHarness achieves state-of-the-art scores of 76.4% on DeepSWE v1.1 and 95.5% on Terminal-Bench 2.1, surpassing the strongest baseline model, GPT-6 Astra, by 2.4 and 5.6 percentage points, respectively." — [arXiv abstract, arXiv:2611.33757](https://arxiv.org/abs/2611.33757)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Harness Leverage Across Model Size: A Ladder of Five Local Agent Harnesses from 0.75B to 4.7B
- URL (primary source): https://arxiv.org/abs/2611.21407 (arXiv:2611.21407)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-16, updated 2026-11-16
- Harnesses compared (list) and models used; same-model comparison? Five shipped local harnesses incl. Mingbird (names of other four not in abstract); 4 models 0.75B-4.7B + 35.5B anchor; yes (crossed ladder)
- Task set and size (tasks x runs/attempts); metric: 18 artifact tasks; 360 ladder cells (357 usable); metric deterministic-checker mean, paired contrasts
- Headline result, with the raw source line quoted: "Removing one repeat-blocking rule alone costs 0.411 at 0.75B and leaves eight of eighteen tasks with no artifact." — [arXiv abstract, arXiv:2611.21407](https://arxiv.org/abs/2611.21407)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Automated Discovery Has No Universally Superior Harness
- URL (primary source): https://arxiv.org/abs/2607.18235 (arXiv:2607.18235)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-07-20, updated 2026-07-20
- Harnesses compared (list) and models used; same-model comparison? 30 budget-matched decomposed harnesses from OpenEvolve + TTT-Discover (algorithm-discovery, code-generating agents); 12 model-problem pairs; yes
- Task set and size (tasks x runs/attempts); metric: 12 model-problem pairs, >3.1M LLM rollouts; metric repeated-trial superiority (none universal)
- Headline result, with the raw source line quoted: "We systematically decompose OpenEvolve-style evolutionary search and the TTT-Discover search harness into its constituent components and systematically evaluate 30 budget-matched harnesses across 12 model-problem pairs using more than 3.1 million LLM rollouts and repeated-trial statistical analysis." — [arXiv abstract, arXiv:2607.18235](https://arxiv.org/abs/2607.18235)
- Status: new; curl arXiv API; scope: discovery harnesses whose artefacts are programs — flagged coding-adjacent; confidence high (all abstracts via curl arXiv API unless stated)

### MedicalHarness: A Controlled Evaluation of LLMs and Agent Harnesses on Medical Tasks
- URL (primary source): https://arxiv.org/abs/2610.05778 (arXiv:2610.05778)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-05, updated 2026-10-05
- Harnesses compared (list) and models used; same-model comparison? 5 open-weight models x 5 agent harnesses + MH-Lab mechanism switches; yes (harness-only change)
- Task set and size (tasks x runs/attempts); metric: MedicalHarnessBench 107 tasks / 4 domains; metric outcome variance (~quarter from harness x model), traces
- Headline result, with the raw source line quoted: "We first build MedicalHarnessBench to evaluate agents on $107$ tasks across four domains that each test a different harness capability." — [arXiv abstract, arXiv:2610.05778](https://arxiv.org/abs/2610.05778)
- Status: new; curl arXiv API; scope: medical tasks, harness method transfers to coding — flagged non-coding; confidence high (all abstracts via curl arXiv API unless stated)

### HPCAgent-Bench: A Framework for Sound Benchmarking of Code-Optimizing Agents, Harnesses, and Skills
- URL (primary source): https://arxiv.org/abs/2610.20673 (arXiv:2610.20673)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-14, updated 2026-11-23
- Harnesses compared (list) and models used; same-model comparison? Coding agents under harness/skill interventions (48 intervention comparisons); paired on/off interventions; yes
- Task set and size (tasks x runs/attempts); metric: 722 kernels, 3 tracks; metric speedup (up to 5.0x vs auto-parallelizers), success, weighted token cost
- Headline result, with the raw source line quoted: "We present HPCAgent-Bench with 722 kernels in three tracks: loop-level optimization challenges, kernels extracted from HPC codes, and machine-learning models." — [arXiv abstract, arXiv:2610.20673](https://arxiv.org/abs/2610.20673)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

### Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems
- URL (primary source): https://arxiv.org/abs/2609.00006 (arXiv:2609.00006)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-07-15, updated 2026-07-15
- Harnesses compared (list) and models used; same-model comparison? 11 production harnesses dissected: Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, OpenHands, Aider, Mini-SWE-Agent, Hermes, Pi, OpenCode, OpenClaw (+ Omnigent contrast); descriptive code audit, no benchmark race
- Task set and size (tasks x runs/attempts); metric: ~4M lines Python/TypeScript/Rust, 7 subsystems; metric pattern counts (13 observations, 29 patterns; SKILL.md 9/11 vs MCP 8/11)
- Headline result, with the raw source line quoted: "Harness engineering, named as a discipline in early 2026, is the design and evolution of that runtime." — [arXiv abstract, arXiv:2609.00006](https://arxiv.org/abs/2609.00006)
- Status: new; curl arXiv API; no scores — included as the eleven-system census other papers cite; confidence high (all abstracts via curl arXiv API unless stated)

### What makes a harness a harness: necessary and sufficient conditions for an agent harness
- URL (primary source): https://arxiv.org/abs/2606.10106 (arXiv:2606.10106)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-06-08, updated 2026-06-08
- Harnesses compared (list) and models used; same-model comparison? Applied to Claude Code, Codex CLI, Aider, Cline, OpenHands, SWE-agent (definition test, no race)
- Task set and size (tasks x runs/attempts); metric: 6 harnesses + edge cases; metric include/exclude consistency of the proposed definition
- Headline result, with the raw source line quoted: "The term agent harness now circulates widely in software engineering with generative artificial intelligence." — [arXiv abstract, arXiv:2606.10106](https://arxiv.org/abs/2606.10106)
- Status: new; curl arXiv API; definition paper, no numbers beyond the test; confidence high (all abstracts via curl arXiv API unless stated)

### When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction
- URL (primary source): https://arxiv.org/abs/2611.33893 (arXiv:2611.33893)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-25, updated 2026-11-25
- Harnesses compared (list) and models used; same-model comparison? Single agent vs main-agent-with-parallel-subagents (Codex/Claude Code delegation patterns); GPT-5.6 Sol, GPT-6.1 Sol, Opus 5.5 replication; within-model yes
- Task set and size (tasks x runs/attempts); metric: NL2Repo + ProgramBench repository-construction tasks; metric hidden-test pass rate at equal time/cost (+1-5pp at up to 3.8x cost, abstract)
- Headline result, with the raw source line quoted: "On randomly drawn tasks, parallel subagents raise hidden-test pass rates by only about 1 to 5 percentage points at up to 3.8x the cost of a single agent." — [arXiv abstract, arXiv:2611.33893](https://arxiv.org/abs/2611.33893)
- Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)


### HarnessRisk: A Lifecycle-Oriented Benchmark for Agent Harness Safety
- URL (primary source): https://arxiv.org/abs/2608.17597 (arXiv:2608.17597)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-08-18, updated 2026-08-18
- Harnesses compared (list) and models used; same-model comparison? Three harnesses (names not in abstract) x six language models, 14 configurations; yes within crossed design; scope unclear: general agent-harness safety (benign objective + adversarial artefact), not coding tasks — included per include-if-unsure
- Task set and size (tasks x runs/attempts); metric: 128 sandboxed cases, six lifecycle phases; metric Utility, Attack Success Rate, Persistence, Detection
- Headline result, with the raw source line quoted: "Across three harnesses, six language models, and 14 model and harness configurations, attack success ranges from 12.6% to 80.9%, while Utility remains between 75.0% and 97.6%." — [arXiv abstract, arXiv:2608.17597](https://arxiv.org/abs/2608.17597)
- Status: new; how read: curl arXiv API (abstract) + built-in browser capture q40 (lunluo.com "papers" page on "More Than Just a Model", snippet "by up to 46 points" — capture only, not in abstract); confidence high for abstract numbers, low for the 46-point capture snippet

## (a) Leads found but could not open — exact errors

- Semantic Scholar API (api.semanticscholar.org/graph/v1/paper/search): repeated `HTTP Error 429:` on "coding agent harness comparison", "Same Model Different Harness coding agent", "Holistic Agent Leaderboard", and a slow retry "coding agent harness comparison SWE-bench" (also 429). Not retried further; OpenAlex covered the same ground. Recorded, not treated as empty.
- arXiv API rate limits: repeated `HTTP Error 429: Unknown Error` on single-id fetches (e.g. 2612.29384, 2612.08852, 2611.41619) and on queries openhands_eval / mini_swe / terminus. Workaround used: batch search queries (429-tolerant order) recovered those abstracts; mini-SWE-agent and Moatless as standalone papers were not separately fetched (see Gaps).
- arXiv API timeouts: `The read operation timed out` on direct fetches of 2512.09543, 2511.00197, 2612.15434 — all three abstracts recovered via later batch queries.
- Known report §7 already records: Semantic Scholar citations of the MiniMax paper "Rate-limited after four tries; unread, not empty" — consistent with this lane's 429s.
- OpenReview search (api2.openreview.net/notes/search) returned note IDs/titles but content parsing gave mostly empty titles: leads "ClawBenchPro: Benchmarking How Well Agent Harnesses Work" (review note sYCTp3rsDS), "Harness²: Evaluating Coding-Agent Memory After a Reset" (ICLR 2027 submission MUAJguyvAD), "The Same Skill, a Different Harness: Tracing Where Agent Recovery Breaks" (NeurIPS 2026 workshop IAB I215bk9YPA). Could not open full papers via the search API response shape; recorded as leads, not entries.
- Capture q10 Reddit lead: "I benchmarked 4 coding agents on SWE-bench ... Live-SWE-Agent, 72.0%, $0.86. OpenHands, 70.0%, $1.98-..." (r/ClaudeAI) — behind Reddit wall per capture; not opened, not counted (other lanes may cover).
- Possibly-wrong arXiv IDs probed and discarded (unrelated papers fetched, not entries): 2410.03830, 2411.03562, 2406.06500, 2310.01798, 2406.07515, 2503.20323, 2408.13550, 2608.28654 (two different papers share the number across batches — the oxide/orientation and graph papers; neither is in scope).

## (b) Search queries / APIs used (do not repeat)

arXiv API (export.arxiv.org/api/query, sortBy=submittedDate desc, max_results=100 unless noted):
harness_scaffold: all:harness AND all:"coding agent" | scaffold_swe: all:scaffold AND all:"SWE-bench" | claude_codex: all:"Claude Code" AND all:Codex | cli_agent: all:"CLI agent" AND all:coding | terminal_bench: all:"terminal-bench" | agent_framework_swe: all:"agent framework" AND all:"SWE-bench" | openhands_sweagent: all:OpenHands AND all:"SWE-agent" | agentic_compare: all:"coding agents" AND all:benchmark | harness_bench: all:"harness" AND all:benchmark AND all:agent | multiharness: all:"multiple harnesses" OR all:"harness comparison" (582 unique hits batch 1, mostly noise — robotics/medical/RL harnesses).
Batch 2: all:"Holistic Agent Leaderboard" | all:"MLE-bench" | all:Cybench | all:Aider AND all:"SWE-bench" | all:"GitHub Copilot" AND all:"pull request" AND all:acceptance | all:Devin AND all:"pull request" | all:"Claude Code" AND all:empirical | all:"cost" AND all:"coding agent" AND all:comparison | all:scaffolding AND all:"coding agent" | all:OpenHands AND all:evaluation AND all:benchmark (429) | all:"mini-SWE-agent" (timeout) | all:Terminus AND all:"terminal-bench" (429); plus title queries all:"SWE-Effi", all:"Same Model, Different Harness", all:"Understanding Automated Program Repair Agents", all:Terminus AND all:agent.
Direct id_list fetches: 2612.05657, 2612.13801, 2609.20519, 2612.11850, 2611.12122, 2608.26218, 2607.22585, 2605.27922, 2407.16741, 2512.18470, 2509.16941, 2511.03690, 2506.17208, 2609.17394, 2603.15401, 2410.03859, 2511.13646, 2605.08366, 2611.38385, 2605.18747, 2605.15221, 2610.12269, 2508.21433 and the ~70 selected ids in work/D2/selected.json.
OpenAlex API (api.openalex.org/works?search=, per-page 15): "coding agent harness comparison" (156,208 hits — found 2607.22585, 2604.25850, Zenodo run-variance leads), "SWE-agent OpenHands benchmark" (2,067 — found 2407.16741, 2512.18470, 2511.03690), "same model different harness coding agent" (179,372 — found 2608.26218, 2605.27922), "agent scaffold SWE-bench comparison" (2,015 — found 2506.17208, 2609.17394, 2612.00693).
Semantic Scholar API: 4 queries, all 429 (see a). OpenReview API: api2.openreview.net/notes/search terms "coding agent harness", "SWE-agent OpenHands", "same model different harness" (leads in a).
Built-in browser captures read: q01, q04, q10, q12, q18 + INDEX; and-01..06, q27..q31 checked near end (no new papers).

## Gaps / conflicts
- Abstract-only reading: harness/model lists, task sizes and run counts are as stated in abstracts; several papers (HarnessTax, TransHarness, Harbor) do not state them there. Table-level numbers (e.g. MiniMax Table 15 per-harness scores) come from the known report, marked as such.
- AIDev-family PR papers reuse overlapping AIDev/AIDev-POP populations with different windows/filters (e.g. 2601.16809: 2,794 PRs flagged vs 2611.21784 revisit: 2,802 PRs, 854,139 vs 648,959 lines) — recorded as a measurement-choice conflict, which is 2611.21784's subject.
- Composio-style conflicts in the known report do not arise here; no abstract-level number conflicts found between arXiv and capture snippets (q04/q10 snippets agree with abstracts fetched).
- Not individually fetched as entries: mini-SWE-agent and Moatless original papers (covered comparatively in SWEnergy 2512.09543, Cadence 2610.12269, SWE-Effi capture), MLE-bench/AIDE/MLAB originals (lane batch retrieved MLE-bench citing papers; none head-to-head scaffold races in abstracts read), SWE-bench/Terminal-Bench original benchmark papers (out of scope as single-task-set benchmarks; their leaderboards are audited in 2506.17208/2609.17394/2612.00693).
- Zenodo/OSF leads from OpenAlex ("How Many Runs Does a Coding-Agent Comparison Need?", "Same Agent, Same Task, Different Outcome", compaction blind comparisons) are preprints/datasets not opened in this lane — recorded here as leads for other lanes.
