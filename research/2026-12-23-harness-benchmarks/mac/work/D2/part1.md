### HarnessTax: How Much Does the Harness Matter for Coding Agents?
- URL (primary source): https://arxiv.org/abs/2612.05657 (arXiv:2612.05657); copy traced: arena.ai/blog/coding-agents-harness-tax (built-in browser capture)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-03, updated 2026-12-03
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex, Pi; 8 models; yes (fixed model across harnesses) + 5 component ablations
- Task set and size (tasks x runs/attempts); metric: SWE-bench Lite, Terminal-Bench 2.0 and 4.0, Terminal-Bench Science 0.1; sizes/runs per benchmark not stated in abstract (known report §6: SWE-bench Lite + Terminal-Bench 2.0, 30 tasks each, 3 runs each for the Arena version); metric success rate + cost
- Headline result, with the raw source line quoted: "With Claude Fable 5 on Terminal-Bench 4.0, for example, Claude Code costs $2.1\times$ as much as Pi, with no statistically detectable gap in success rate." — [arXiv abstract, arXiv:2612.05657](https://arxiv.org/abs/2612.05657)
- Status: known (report-final §6); how read: curl arXiv API + built-in browser capture q01/q04/q12/q18 (Arena blog copy) + known report; how read: curl arXiv API (abstract); confidence high

### MiniMax Code: Harness Engineering for Agent Efficiency (Table 15 harness comparison)
- URL (primary source): https://arxiv.org/abs/2612.13801 (arXiv:2612.13801)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-08, updated 2026-12-08
- Harnesses compared (list) and models used; same-model comparison? 8 mainstream coding harnesses incl. Claude Code, Codex, Pi, OMP/Oh My Pi (known report §2 versions), MiniMax Code; single M4 checkpoint; yes
- Task set and size (tasks x runs/attempts); metric: 230 tasks x 1 run each (known report §2); metric quality/pass + tokens/cost, whole-system efficiency
- Headline result, with the raw source line quoted: "Engineered across all three layers, MiniMax Code stands on the Pareto frontier -- matching Claude Code's frontier quality using 57% fewer tokens (less than half the token cost per task), with no harness scoring higher on fewer tokens -- and is open-sourced under the MIT license." — [arXiv abstract, arXiv:2612.13801](https://arxiv.org/abs/2612.13801)
- Status: known (report-final §2); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness (Table 1)
- URL (primary source): https://arxiv.org/abs/2609.20519 (arXiv:2609.20519)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-17, updated 2026-09-17
- Harnesses compared (list) and models used; same-model comparison? SoL-Pi vs Pi, native Codex, native Claude Code (per abstract); GPT-5.6 Sol and Opus 5; yes for headline pairings
- Task set and size (tasks x runs/attempts); metric: EdgeBench 51 public tasks; runs/task not stated in abstract; metric avg score + tokens/API cost
- Headline result, with the raw source line quoted: "On the 51-task EdgeBench evaluation, SoL-Pi achieves performance comparable to Pi across GPT-5.6 Sol and Opus 5 while reducing recorded token traffic by 44.7-49.0% and API cost by about one third." — [arXiv abstract, arXiv:2609.20519](https://arxiv.org/abs/2609.20519)
- Status: known (report-final §2); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent (puq code)
- URL (primary source): https://arxiv.org/abs/2612.11850 (arXiv:2612.11850)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-07, updated 2026-12-07
- Harnesses compared (list) and models used; same-model comparison? puq code vs Claude Code and 'three vendor CLIs' / five other agents (abstract); Claude Opus 5.5 / Sonnet 5.5 settings; yes in same-model comparisons
- Task set and size (tasks x runs/attempts); metric: 504 test-graded multi-turn benchmark sessions + single-turn runs; metric cost/session, tokens
- Headline result, with the raw source line quoted: "With its model router choosing Sonnet, puq code finished a new real-world benchmark for 65% less than Claude Code on Opus, with every test passing." — [arXiv abstract, arXiv:2612.11850](https://arxiv.org/abs/2612.11850)
- Status: update to known (report-final §2 'Not counted' said no Pi row; abstract shows five-agent same-model comparisons, no Pi named in abstract); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Holistic Agent Leaderboard (HAL): The Missing Infrastructure for AI Agent Evaluation
- URL (primary source): https://arxiv.org/abs/2510.11977 (arXiv:2510.11977)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-10-13, updated 2025-10-13
- Harnesses compared (list) and models used; same-model comparison? 9 models x multiple scaffolds (3-D: models x scaffolds x benchmarks); not single-model only
- Task set and size (tasks x runs/attempts); metric: 21,730 rollouts across 9 models and 9 benchmarks (coding, web, science, customer service); metric accuracy + cost (~$40,000 total stated)
- Headline result, with the raw source line quoted: "We validate the harness by conducting 21,730 agent rollouts across 9 models and 9 benchmarks in coding, web navigation, science, and customer service with a total cost of about $40,000." — [arXiv abstract, arXiv:2510.11977](https://arxiv.org/abs/2510.11977)
- Status: known (seed named in lane brief; 'HAL paper'); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Same Model, Different Harness: Different Coding-Agent Results
- URL (primary source): https://arxiv.org/abs/2608.26218 (arXiv:2608.26218)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-08-26, updated 2026-08-26
- Harnesses compared (list) and models used; same-model comparison? Two configurations of the SAME harness (control full-context vs treatment mechanically shortened tool results + stall response); main model unnamed in abstract + Qwen3.6 + 3 additional models; same-model yes, different-harness no (variant ablation) — scope: harness ablation, counts under lane 'scaffold/harness ablations'
- Task set and size (tasks x runs/attempts); metric: 3 benchmarks (SWE-bench Verified, SWE-bench Pro, FeatureBench); tight-window Verified cohort 169 tasks, 20,480-token window, 480s endpoint; metric per-task fail-to-pass fraction (F2PF) + complete solutions
- Headline result, with the raw source line quoted: "Under tight context, the treatment raises mean per-task fail-to-pass fraction (F2PF) in all three pressure comparisons and increases complete solutions on SWE-bench Verified and SWE-bench Pro." — [arXiv abstract, arXiv:2608.26218](https://arxiv.org/abs/2608.26218)
- Status: new; curl arXiv API + built-in browser capture q04 (Google result + arXiv HTML snippet, Cited by 12); how read: curl arXiv API (abstract); confidence high

### Finding the Right Fit: Model-Harness Interactions across Agent Tasks
- URL (primary source): https://arxiv.org/abs/2610.00917 (arXiv:2610.00917)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-01, updated 2026-10-01
- Harnesses compared (list) and models used; same-model comparison? 4 configurable harnesses (OpenHands, DeepSeek Harness, Pi [printed 'PI'], openJiuwen) x 5 models + native Codex-GPT and Claude Code-Claude; yes (crossed design)
- Task set and size (tasks x runs/attempts); metric: TUA-Bench, ALE-CLI, Terminal-Bench 4; 66 configurations; 6,204 scored trajectories released; metric score + cost/task
- Headline result, with the raw source line quoted: "On Terminal-Bench 4, GPT scores higher under PI than under DSH at less than a quarter of the cost per task." — [arXiv abstract, arXiv:2610.00917](https://arxiv.org/abs/2610.00917)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### AM-Bench: Understanding Agents under Task Underspecification across Models and Harnesses
- URL (primary source): https://arxiv.org/abs/2610.18090 (arXiv:2610.18090)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-13, updated 2026-10-13
- Harnesses compared (list) and models used; same-model comparison? 5 models x 4 harnesses (harness names not in abstract); yes (every pairing)
- Task set and size (tasks x runs/attempts); metric: 48 tasks adapted from Terminal-Bench 2.0 + Harness-Bench, fully-specified + 6 variants/task; 20,160 runs; metric completion/success/repeat consistency + tokens
- Headline result, with the raw source line quoted: "We present AM-Bench, a benchmark built from 48 tasks adapted from Terminal-Bench 2.0 and Harness-Bench." — [arXiv abstract, arXiv:2610.18090](https://arxiv.org/abs/2610.18090)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation
- URL (primary source): https://arxiv.org/abs/2607.22585 (arXiv:2607.22585)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-06-08, updated 2026-06-08
- Harnesses compared (list) and models used; same-model comparison? Goose, OpenCode, OpenHands-SDK; Qwen 3.6 Plus and MiniMax M2.5; yes (within-model)
- Task set and size (tasks x runs/attempts); metric: Stratified 50-task subset of Terminal-Bench Pro; runs/task not stated in abstract; metric pass rate + tokens per solved task, latency
- Headline result, with the raw source line quoted: "Harness choice induces up to a 40x difference in tokens per solved task, while paired within-model pass-rate differences remain 0-8 percentage points (95% paired-task bootstrap CIs include zero except for the largest gap)." — [arXiv abstract, arXiv:2607.22585](https://arxiv.org/abs/2607.22585)
- Status: new (also found via OpenAlex search 'coding agent harness comparison'); curl arXiv API + OpenAlex API; how read: curl arXiv API (abstract); confidence high

### What Compact MoE Models Reveal About Coding Harnesses
- URL (primary source): https://arxiv.org/abs/2611.38385 (arXiv:2611.38385)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-28, updated 2026-11-28
- Harnesses compared (list) and models used; same-model comparison? Codex CLI, OpenCode, mini-SWE-agent, SWE-agent, DeepSeek harness; 4 compact MoE models (Qwen3-Coder-30B-A3B, Nemotron-Nano-3-30B, gpt-oss-20b, Gemma-4-26B-A4B); yes (crossed)
- Task set and size (tasks x runs/attempts); metric: 413 SWE-bench-Live MultiLang issues (411 jointly eligible subset described); 8,260 retained results / 8,256 trajectories; metric solves, edit behaviour
- Headline result, with the raw source line quoted: "We study model-harness cooperation by evaluating four compact open-weight mixture-of-experts models (Qwen3-Coder-30B-A3B, Nemotron-Nano-3-30B, gpt-oss-20b and Gemma-4-26B-A4B) on 413 SWE-bench-Live MultiLang issues using Codex CLI, OpenCode, mini-SWE-agent, SWE-agent and the DeepSeek harness." — [arXiv abstract, arXiv:2611.38385](https://arxiv.org/abs/2611.38385)
- Status: new (found via OpenAlex); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### kw-bench: Breaking Frontier Harnesses on Real-World Tasks
- URL (primary source): https://arxiv.org/abs/2610.36405 (arXiv:2610.36405)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-26, updated 2026-10-26
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex, OpenCode, micro-cc; DeepSeek v4.1 Flash (same-model arm) + Claude Opus 5.5 frontier arm; yes
- Task set and size (tasks x runs/attempts); metric: First task family: 5-year VAT reconstruction across 3 SAP generations; 2-hour runs; deterministic grading, score 0-1 (task count/runs not stated in abstract)
- Headline result, with the raw source line quoted: "Its first task family is a five-year VAT reconstruction across three generations of SAP -- legacy ECC, a partial S/4HANA migration and a consultant's redesign -- delivered as raw system extracts: page headers, local number formats, partial link tables, no documentation of how anything connects." — [arXiv abstract, arXiv:2610.36405](https://arxiv.org/abs/2610.36405)
- Status: new; curl arXiv API; note: investigative knowledge-work task using coding harnesses, not classic SWE issue-resolving; how read: curl arXiv API (abstract); confidence high

### Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code (TPR-Bench)
- URL (primary source): https://arxiv.org/abs/2612.01056 (arXiv:2612.01056)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-01, updated 2026-12-01
- Harnesses compared (list) and models used; same-model comparison? Codex CLI (3 GPT models), DeepSeek Harness, Claude Code (Sonnet/Opus arms in abstract); yes within agent-model
- Task set and size (tasks x runs/attempts); metric: TPR-Bench: 125 scenarios from real GitHub issues in 64 Python repos + true mirrors; metric third-position repair rate vs acting on false claim
- Headline result, with the raw source line quoted: "TPR-Bench pairs 125 scenarios from real GitHub issues in 64 Python repositories with mirrors where the user's words are true, and marks the refuting line." — [arXiv abstract, arXiv:2612.01056](https://arxiv.org/abs/2612.01056)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Markdown Is Not a Firewall: four coding agents, one rules file, four boundaries
- URL (primary source): https://arxiv.org/abs/2611.27112 (arXiv:2611.27112)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-20, updated 2026-11-20
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex CLI, Gemini CLI, OpenCode (with DeepSeek); models per agent partially in abstract; yes-ish (same rules file/gate)
- Task set and size (tasks x runs/attempts); metric: 20 small repos with hidden tests (12 for three agents), 4 boundaries; metric hidden-test pass %, boundary-cross attempts (gated steps)
- Headline result, with the raw source line quoted: "The file cost one agent a third of its score: Codex CLI fell from 99.0 to 67.7 percent on hidden tests, and in 11 of its 36 steps reported the task complete with all tests passing while under half of the hidden tests passed." — [arXiv abstract, arXiv:2611.27112](https://arxiv.org/abs/2611.27112)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix
- URL (primary source): https://arxiv.org/abs/2610.30571 (arXiv:2610.30571)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-22, updated 2026-10-22
- Harnesses compared (list) and models used; same-model comparison? Claude Code vs Codex CLI; per-agent model not named in abstract; two agents compared
- Task set and size (tasks x runs/attempts); metric: 40 Python projects x with/without precedence sentence = 320 runs; metric convention choice following stale CLAUDE.md/AGENTS.md vs code, test pass rate
- Headline result, with the raw source line quoted: "The sentence raised the share of choices that follow the code from 4.2% to 91.4%, stopped the rewrites and raised the test pass rate from 89.4% to 100%." — [arXiv abstract, arXiv:2610.30571](https://arxiv.org/abs/2610.30571)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Hidden in Plain Sight: an Empirical Study about The Instruction Stacks of Coding Agents
- URL (primary source): https://arxiv.org/abs/2610.37332 (arXiv:2610.37332)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-27, updated 2026-10-27
- Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex, Gemini CLI, Qwen Code, OpenCode; first-request captured per release (model = each agent's default at that release); cross-agent descriptive, not a scored race
- Task set and size (tasks x runs/attempts); metric: 1,886 releases; metric instruction-stack composition (tool-definition share etc.), 48% of change units explain motivation
- Headline result, with the raw source line quoted: "We present a longitudinal, cross-agent study of the instruction stacks captured in the first model requests of 1,886 releases of Claude Code, Codex, Gemini CLI, Qwen Code, and OpenCode." — [arXiv abstract, arXiv:2610.37332](https://arxiv.org/abs/2610.37332)
- Status: new; curl arXiv API; no pass-rate race in abstract — included as cross-harness empirical measurement; how read: curl arXiv API (abstract); confidence high

### Self-Induced Livelock in LLM Agent Harnesses
- URL (primary source): https://arxiv.org/abs/2612.29384 (arXiv:2612.29384)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-17, updated 2026-12-17
- Harnesses compared (list) and models used; same-model comparison? Six released harnesses (pi named; Hermes named; other four not named in abstract) under scripted model replacement; same scripted 'model' across harnesses
- Task set and size (tasks x runs/attempts); metric: Calibration + held-out settings; 62 predicted outcomes, 48 scripted loops + 48 controls for monitor; metric loop reproduction, tokens forwarded
- Headline result, with the raw source line quoted: "Predictions registered before testing new file counts or sizes matched 60 of 62 outcomes." — [arXiv abstract, arXiv:2612.29384](https://arxiv.org/abs/2612.29384)
- Status: new; curl arXiv API (one 429 then succeeded via batch); known report §2 cites this id only for an OMP issue count (76 screened issues) — this abstract is a different claim set, recorded as update; how read: curl arXiv API (abstract); confidence high

### Identical Runs, Different Results: Benchmarking AI Coding Agents on Open-Weight Models
- URL (primary source): https://arxiv.org/abs/2609.33812 (arXiv:2609.33812)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-27, updated 2026-09-27
- Harnesses compared (list) and models used; same-model comparison? Six agents (names NOT in abstract) on six open-weight model endpoints; yes within pairings
- Task set and size (tasks x runs/attempts); metric: 1 ML task (XGBoost airline-delay training code, holdout scored); 584 runs, six pairings x 52 runs + larger-model repeats; metric holdout score, compliance, cost
- Headline result, with the raw source line quoted: "Across 584 runs, we compare six agents on six open-weight model endpoints, run six agent-model pairings 52 times each under fixed settings, and repeat three of them on a larger model from the same family." — [arXiv abstract, arXiv:2609.33812](https://arxiv.org/abs/2609.33812)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows
- URL (primary source): https://arxiv.org/abs/2605.27922 (arXiv:2605.27922)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-05-27, updated 2026-10-15
- Harnesses compared (list) and models used; same-model comparison? Representative harness configurations (names not in abstract) across multiple model backends; yes (configuration-level)
- Task set and size (tasks x runs/attempts); metric: 106 sandboxed offline tasks; 5,194 trajectories; metric completion, process quality, efficiency, failure behaviour
- Headline result, with the raw source line quoted: "The benchmark contains 106 sandboxed offline tasks constructed from practical agent-use patterns and manually reviewed for realism, solvability, oracle-checkability, and integrity." — [arXiv abstract, arXiv:2605.27922](https://arxiv.org/abs/2605.27922)
- Status: new; curl arXiv API + OpenAlex; how read: curl arXiv API (abstract); confidence high

### Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode
- URL (primary source): https://arxiv.org/abs/2612.15434 (arXiv:2612.15434)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-09, updated 2026-12-09
- Harnesses compared (list) and models used; same-model comparison? Code mode vs native tool calling, 6 models/5 providers + 4 other open-source harnesses (names not in abstract); yes within model
- Task set and size (tasks x runs/attempts); metric: 2 task suites, 8,520 planned cells; gateway-metered usage; metric cost/task and cost/solved task
- Headline result, with the raw source line quoted: "We compared code mode (programmatic tool calling) against native tool calling across six models from five providers, plus four other open-source harnesses, on two task suites (8,520 planned cells), under a pre-registered protocol." — [arXiv abstract, arXiv:2612.15434](https://arxiv.org/abs/2612.15434)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### System Optimizations for Cost-Efficient Agent Harnesses (Agency)
- URL (primary source): https://arxiv.org/abs/2611.12122 (arXiv:2611.12122)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-09, updated 2026-11-09
- Harnesses compared (list) and models used; same-model comparison? Agency interposition on off-the-shelf Claude Code and OpenAI Codex (proof-of-concept); same harness+model with/without optimization
- Task set and size (tasks x runs/attempts); metric: Various real-world benchmarks (names/sizes not in abstract); metric cost reduction at unchanged accuracy
- Headline result, with the raw source line quoted: "Using Agency, we implement proof-of-concept optimization techniques based on our analysis and achieve cost reductions up to 35% across various real-world benchmarks on existing harnesses without compromising accuracy." — [arXiv abstract, arXiv:2611.12122](https://arxiv.org/abs/2611.12122)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Specialize by Subtraction: Deployment-Specific Configuration of Coding Agents
- URL (primary source): https://arxiv.org/abs/2612.08852 (arXiv:2612.08852)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-05, updated 2026-12-05
- Harnesses compared (list) and models used; same-model comparison? Claude Code and Codex, original vs tool-subset configuration (same agent, reduced tools); yes
- Task set and size (tasks x runs/attempts); metric: 50 Terminal-Bench tasks; 24 held-out SWE-bench Verified tasks; 20 new SWE-bench Pro tasks; metric charges + completion rate
- Headline result, with the raw source line quoted: "On 50 Terminal-Bench tasks, specialization reduces recorded Claude Code charges by 24.2%, with a 78.0% completion rate for each configuration." — [arXiv abstract, arXiv:2612.08852](https://arxiv.org/abs/2612.08852)
- Status: new; curl arXiv API (429 on direct fetch, abstract recovered in batch query); how read: curl arXiv API (abstract); confidence high

### SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints
- URL (primary source): https://arxiv.org/abs/2509.09853 (arXiv:2509.09853)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-09-11, updated 2025-09-18
- Harnesses compared (list) and models used; same-model comparison? Popular AI systems/scaffolds re-ranked incl. AutoCodeRover, Agentless, Agentless-Mini (built-in browser capture q10 arXiv-HTML snippet) and OpenHands/SWE-agent scaffold framing (capture q10 GitHub snippet); models per system as published; no (system-as-published re-ranking)
- Task set and size (tasks x runs/attempts); metric: Subset of SWE-bench (size not in abstract); metric new effectiveness scores balancing resolve rate vs tokens/time; 'token snowball' / 'expensive failures'
- Headline result, with the raw source line quoted: "The advancement of large language models (LLMs) and code agents has demonstrated significant potential to assist software engineering (SWE) tasks, such as autonomous issue resolution and feature addition." — [arXiv abstract, arXiv:2509.09853](https://arxiv.org/abs/2509.09853)
- Status: new; curl arXiv API + built-in browser capture q10; how read: curl arXiv API (abstract); confidence high

### SWEnergy: An Empirical Study on Energy Efficiency in Agentic Issue Resolution Frameworks with SLMs
- URL (primary source): https://arxiv.org/abs/2512.09543 (arXiv:2512.09543)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-12-10, updated 2025-12-11
- Harnesses compared (list) and models used; same-model comparison? SWE-Agent, OpenHands, Mini SWE Agent, AutoCodeRover; Gemma-3 4B and Qwen-3 1.7B (small models); yes (framework x SLM crossed)
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified Mini; 150 runs/configuration; metric energy, duration, tokens, memory, resolve rate
- Headline result, with the raw source line quoted: "We conduct a controlled evaluation of four leading agentic frameworks (SWE-Agent, OpenHands, Mini SWE Agent, AutoCodeRover) using two SLMs (Gemma-3 4B, Qwen-3 1.7B) on the SWE-bench Verified Mini benchmark." — [arXiv abstract, arXiv:2512.09543](https://arxiv.org/abs/2512.09543)
- Status: new; curl arXiv API (timeout on direct fetch, recovered in batch); how read: curl arXiv API (abstract); confidence high

### An Empirical Study of Harness Design for Coding Agents
- URL (primary source): https://arxiv.org/abs/2609.20804 (arXiv:2609.20804)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-17, updated 2026-09-17
- Harnesses compared (list) and models used; same-model comparison? One lightweight harness with fixed loop; planning / action-space / context-management components varied; 4 models; component ablation (same base harness)
- Task set and size (tasks x runs/attempts); metric: SWE-bench Verified + Terminal-Bench 2.1; 176 matched settings, 5 context strategies x 4 window budgets + ablations; metric accuracy + cost, trajectory analysis
- Headline result, with the raw source line quoted: "(2) Staging rule-based elision before LLM-based summarization provides the strongest overall efficiency among the context-management strategies, whereas making elided content recoverable adds machinery that models rarely use and yields no accuracy gain." — [arXiv abstract, arXiv:2609.20804](https://arxiv.org/abs/2609.20804)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high
