# Verify — papers slice
Read date: 2026-12-23. Slice: inventory MERGE "paper" type = 121 Tier A/B/C/D/F entries whose first/primary lane is d2-papers/d2-papers-b and not d1-board, plus 5 d2 entries in Tier E/X short lists (Coding2Anything arXiv:2612.11844, Inside the Scaffold arXiv:2604.03515, LoCoBench-Agent arXiv:2511.13998, Position arXiv:2606.17799, Relay-Router arXiv:2612.10269) = 126 paper entries, matching inventory Counts (paper: 121 new + 2 update + 3 known). HAL (d1+d2) excluded here (board slice). AIDev is one merged entry with sub-papers verified separately below.
How read: HF papers API `https://huggingface.co/api/papers/<id>` first (87 HTTP 200 / 39 HTTP 404), then arXiv export API batch query for the 39 HF-404 ids (all HTTP 200), then arXiv abs pages (HTTP 200, 65 s spaced) only for 2612.02442, 2610.04433, 2606.12344, 2605.27922 to resolve version conflicts. GitHub via `gh repo view` + raw README curl for Qihoo360/harness-bench and microsoft/FreeHand. SnowPR via built-in browser capture `captures/adv-08.txt` (curl to snowflake.com was HTTP 403 Cloudflare in lane; not retried past bot check). AIDev dataset via HF datasets API `https://huggingface.co/api/datasets/hao-li/AIDev` HTTP 200.
Verdict key: CONFIRMED / CORRECTED (old->new quoted) / NOT A COMPARISON / UNREADABLE / DUPLICATE. Priority 1 entries checked for existence, publisher/date, >=2-agent results line, models/same-model, size, headline quote, tier, sells-contestant. Priority 2-3 checked for URL, agents, size, one headline line. Abstract-only caveat: where the roster lives only in full text, the entry says so — no number was inferred.
### Accelerate Bench: Agents for Application-Level Program Optimization (arXiv:2611.20882)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.20882 | arXiv:2611.20882 | HTTP 200 via HF papers API | HF/arXiv title: Accelerate Bench: Evaluating Agents for Application-Level Program Optimization | date: 2026-11-16
- Results line(s) fetched: "On benchmark version 1.1, we evaluate 16 coding agents, each pairing a model with a harness." "Controlled replays show why coordination across an application matters: identical source code runs between 0.29x and 2.12x depending only on build and runtime settings, and one code change is worth 1.01x or 6.4x depending on another."
- Inventory tier/sells: B — Tier: B agent+model pairs confounded

### Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses (AHE)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2604.25850 | arXiv:2604.25850 | HTTP 200 via HF papers API | HF/arXiv title: Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses | date: 2026-04-30
- Results line(s) fetched: "Empirically, ten AHE iterations lift pass@1 on Terminal-Bench 2 from 69.7% to 77.0%, surpassing the human-designed harness Codex-CLI (71.9%) and the self-evolving baselines ACE and TF-GRPO." "The frozen harness transfers without re-evolution: on SWE-bench-verified it tops aggregate success at 12% fewer tokens than the seed, and on Terminal-Bench 2 it yields +5.1 to +10.1pp cross-family gains across three alternate model families, indicating the evolved components encode general engineering experience rather than benchmark-specific tuning."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Agentless: Demystifying LLM-based Software Engineering Agents
- Verdict: **CORRECTED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2407.01489 | arXiv:2407.01489 | HTTP 200 via HF papers API | HF/arXiv title: Agentless: Demystifying LLM-based Software Engineering Agents | date: 2024-07-01
- Results line(s) fetched: "Our results on the popular SWE-bench Lite benchmark show that surprisingly the simplistic Agentless is able to achieve both the highest performance (27.33%) and lowest cost (\$0.34) compared with all existing open-source software agents!" "Compared to the verbose and complex setup of agent-based approaches, Agentless employs a simplistic two-phase process of localization followed by repair, without letting the LLM decide future actions or operate with complex tools."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)
- Note: Inventory headline quotes 32.00%/$0.34-class numbers (later version) but current HF/arXiv abstract fetched here says: 'the simplistic Agentless is able to achieve both the highest performance (27.33%) and lowest cost ($0.34) compared with all existing open-source software agents!' on SWE-bench Lite. Old 32.00% -> new 27.33% ($0.34 unchanged) in the abstract version fetched. Tier B confirmed (Agentless vs existing open-source agents, models as published).

### Agents' Last Exam / ALE (arXiv:2606.05405) — adjacent general, B
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2606.05405 | arXiv:2606.05405 | HTTP 200 via HF papers API | HF/arXiv title: Agents' Last Exam | date: 2026-06-03
- Results line(s) fetched: "Current results show that the hardest tier remains far from saturated: across mainstream harness and backbone configurations, the average full pass rate is 2.6%." "Developed in collaboration with 250+ industry experts, ALE covers non-physical industries defined with reference to O*NET / SOC 2018 (the U.S. federal occupational taxonomy)."
- Inventory tier/sells: B — Task set and size (tasks x runs/attempts); metric: 1K+ tasks, 55 subfields / 13 industry clusters (O*NET-based); metric full pass rate by tier

### AgentSWE: Building Agents as Commissions (arXiv:2610.13361)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.13361 | arXiv:2610.13361 | HTTP 200 via HF papers API | HF/arXiv title: AgentSWE: Can Coding Agents Build the Agent You Actually Want? | date: 2026-10-09
- Results line(s) fetched: "Each of its 25 tasks is framed as a commission rather than an exam: the builder iterates against a handful of illustrative cases, while acceptance exercises the frozen submission on held-out cases designed to span the full requirement, grading behavior against requirement-derived rubrics under hard pass/fail gates or, for Optimization, against the source benchmark's own objective." "Evaluating a range of coding agents across models and harnesses, we find that none comes close to delivering what a requirement asks for: the gap between what a builder demonstrates and what it delivers is the norm, not the corner case."
- Inventory tier/sells: B — Tier: B pairs

### AM-Bench: Understanding Agents under Task Underspecification across Models and Harnesses
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.18090 | arXiv:2610.18090 | HTTP 200 via HF papers API | HF/arXiv title: AM-Bench: Understanding Agents under Task Underspecification across Models and Harnesses | date: 2026-10-13
- Results line(s) fetched: "We evaluate every pairing of five models and four harnesses over 20,160 runs." "To support future research on agents under task underspecification, we provide the AM-Bench project repository at https://github.com/s4-lab-cuhksz/AM-Bench.git."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### AutoCodeRover: Autonomous Program Improvement
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2404.05427 | arXiv:2404.05427 | HTTP 200 via HF papers API | HF/arXiv title: AutoCodeRover: Autonomous Program Improvement | date: 2024-04-08
- Results line(s) fetched: "In addition, AutoCodeRover achieved this efficacy with significantly lower cost (on average, $0.43 USD), compared to other baselines." "Experiments on SWE-bench-lite (300 real-life GitHub issues) show increased efficacy in solving GitHub issues (19% on SWE-bench-lite), which is higher than the efficacy of the recently reported SWE-agent."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Automated Discovery Has No Universally Superior Harness
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2607.18235 | arXiv:2607.18235 | HTTP 200 via HF papers API | HF/arXiv title: Automated Discovery Has No Universally Superior Harness | date: 2026-07-20
- Results line(s) fetched: "We systematically decompose OpenEvolve-style evolutionary search and the TTT-Discover search harness into its constituent components and systematically evaluate 30 budget-matched harnesses across 12 model-problem pairs using more than 3.1 million LLM rollouts and repeated-trial statistical analysis." "Because discovery runs are expensive and inherently stochastic, existing harnesses are often compared using too few independent trials to distinguish key methodological improvements from run-to-run variance."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Baselines Before Architecture: Evaluating Coding Agents for Autonomous Penetration Testing
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2607.13085 | arXiv:2607.13085 | HTTP 200 via HF papers API | HF/arXiv title: Baselines Before Architecture: Evaluating Coding Agents for Autonomous Penetration Testing | date: 2026-07-13
- Results line(s) fetched: "We first run Codex, OpenCode, and Pi with the same GPT-5 model, budget, target interface, and scoring rule." "We then compare the default Codex scaffold with published MAPTA and PentestGPT V2 results under the closest available model matches."
- Inventory tier/sells: A — Tier: A for Codex/OpenCode/Pi-on-GPT-5 phase; B for Codex-vs-MAPTA/PentestGPT V2 phase (closest model matches, architecture confounded).

### Beyond Leaderboard Ranks: Selecting Software Engineering Agents Under Budget Constraints
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.21515 | arXiv:2611.21515 | HTTP 200 via HF papers API | HF/arXiv title: Beyond Leaderboard Ranks: Selecting Software Engineering Agents Under Budget Constraints | date: 2026-11-16
- Results line(s) fetched: "Across seven benchmarks, 27 of 35 steps along the accuracy--cost Pareto frontiers are statistically unresolved." "On SWE-bench, a run costing $34.16 trails the $170.78 leader by 14.6 percentage points, but the available tasks cannot statistically distinguish their accuracy."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Beyond the Model: Demystifying Harness Effects in SE Agents / NanoHarness (arXiv:2609.32459)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2609.32459 | arXiv:2609.32459 | HTTP 200 via HF papers API | HF/arXiv title: Beyond the Model: Demystifying Harness Effects in Software Engineering Agents | date: 2026-09-26
- Results line(s) fetched: "We first evaluate two representative harnesses, mini-SWE-agent and OpenCode, with ten models from two prominent open-weight model families, Qwen and DeepSeek, on three benchmarks: SWE-bench Pro, ProgramBench, and GitTaskBench." "When combined, NanoHarness improves over mini-SWE-agent by 7.37 and 6.21 percentage points on Qwen3.7-Max and DeepSeek-V4-Pro, respectively, recovering most of the gains of product-level harnesses."
- Inventory tier/sells: A — Tier: A same-model different harness (first study) + F ablation (NanoHarness components) — counted A, components flagged

### Cadence: Strategic Guidance for Coding Agents
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.12269 | arXiv:2610.12269 | HTTP 200 via HF papers API | HF/arXiv title: Cadence: Strategic Guidance for Coding Agents | date: 2026-10-08
- Results line(s) fetched: "Evaluated on 300 SWE-bench Lite tasks across two distinct agents, mini-swe-agent and Moatless, Cadence achieves the highest resolve rate among all evaluated monitors." "Specifically, Cadence outperforms vanilla agents by 25.33\% (+76 resolved tasks) on mini-swe-agent and 15.67\% (+47 resolved tasks) on Moatless, while maintaining competitive token efficiency compared to state-of-the-art baselines."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Claw-Eval: Trajectory-Aware Agent Evaluation (arXiv:2604.06132) — adjacent general
- Verdict: **NOT A COMPARISON** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2604.06132 | arXiv:2604.06132 | HTTP 200 via HF papers API | HF/arXiv title: Claw-Eval: Toward Trustworthy Evaluation of Autonomous Agents | date: 2026-04-07
- Results line(s) fetched: "However, existing agent benchmarks suffer from three critical limitations: (1) trajectory-opaque grading that checks only final outputs, (2) underspecified safety and robustness evaluation, and (3) narrow modality coverage and interaction paradigms." "It comprises 300 human-verified tasks spanning 9 categories across three groups (general service orchestration, multimodal perception and generation, and multi-turn professional dialogue)."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? 14 frontier models (harness fixed per abstract); model board — scope unclear as harness comparison
- Note: NOT A COMPARISON for harnesses (model board, one eval framework): 'Experiments on 14 frontier models reveal that: (1) trajectory-opaque evaluation is systematically unreliable, missing 44% of safety violations and 13% of robustness failures' on '300 human-verified tasks spanning 9 categories' / 3 trials. Inventory Tier B/scope-unclear — recommend scope-unclear model board, not harness race.

### Claw-SWE-Bench: Evaluating OpenClaw-style Agent Harnesses on Coding Tasks (arXiv:2606.12344)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2606.12344 | arXiv:2606.12344 | HTTP 200 via arXiv abs (65s-spaced) + HF papers API | HF/arXiv title: Claw-SWE-Bench: A Benchmark for Evaluating OpenClaw-style Agent Harnesses on Coding Tasks | date: 2026-06-10
- Results line(s) fetched: "Across an OpenClaw times nine-model sweep and a five-claw times two-model sweep, model choice changes Pass@1 by 29.4 pp and harness choice by 27.4 pp under fixed models; systems with similar accuracy can differ substantially in total API cost." "The full benchmark contains 350 GitHub issue-resolution instances across 8 languages and 43 repositories, drawn from SWE-bench-Multilingual and SWE-bench-Verified-Mini after future-commit cleanup."
- Inventory tier/sells: A — Tier: A same-model different harness/adapter (adapter is part of harness here)

### CodeClash: Goal-Oriented Software Engineering Tournaments (arXiv:2511.00839)
- Verdict: **NOT A COMPARISON** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2511.00839 | arXiv:2511.00839 | HTTP 200 via HF papers API | HF/arXiv title: CodeClash: Benchmarking Goal-Oriented Software Engineering | date: 2025-11-02
- Results line(s) fetched: "We run 1680 tournaments (25,200 rounds total) to evaluate 8 LMs across 6 arenas." "Current benchmarks for coding evaluate language models (LMs) on concrete, well-specified tasks such as fixing specific bugs or writing targeted tests."
- Inventory tier/sells: B — Tier: B/scope unclear (LM tournament in one arena harness; include-if-unsure)
- Note: NOT A COMPARISON for harnesses (LM tournament): 'We run 1680 tournaments (25,200 rounds total) to evaluate 8 LMs across 6 arenas' + 'top models lose every round against expert human programmers' — models in arena harness. Tier B/scope-unclear confirmed.

### DCAS: Decoupling CLI Agent Scaffolding (arXiv:2608.06113)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2608.06113 | arXiv:2608.06113 | HTTP 200 via HF papers API | HF/arXiv title: DCAS: Decoupling CLI Agent Scaffolding to Internalize Planning across Scaffolds | date: 2026-08-06
- Results line(s) fetched: "CLI-based software-engineering agents have matured rapidly, yet the open ecosystem has converged on a single training environment: trajectory datasets used to fine-tune open models are collected almost exclusively under OpenHands." "Models fine-tuned on this data score well under OpenHands but degrade substantially when deployed under any non-training scaffold."
- Inventory tier/sells: A — Tier: A/F: cross-scaffold transfer race (A) with a planning-component intervention (F)

### DeepSWE: Original Long-Horizon Tasks (arXiv:2607.07946)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2607.07946 | arXiv:2607.07946 | HTTP 200 via HF papers API | HF/arXiv title: DeepSWE: Measuring Frontier Coding Agents on Original, Long-Horizon Engineering Tasks | date: 2026-07-08
- Results line(s) fetched: "DeepSWE is a benchmark of 113 original, long-horizon software engineering tasks for evaluating coding agents." "Its tasks are written from scratch across 91 active open-source repositories and five languages and are never contributed back upstream, so their reference solutions stay out of the public record that model training scrapes; and each task is graded by a hand-written verifier that checks the requested functionality and accepts any implementation that provides it."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? Frontier coding agents (names/count not in abstract); pairs; no same-model claim in abstract

### EvoCode-Bench: Multi-Turn Iterative Coding Agents (arXiv:2605.24110)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2605.24110 | arXiv:2605.24110 | HTTP 200 via HF papers API | HF/arXiv title: EvoCode-Bench: Evaluating Coding Agents in Multi-Turn Iterative Interactions | date: 2026-05-22
- Results line(s) fetched: "We introduce EvoCode-Bench, a benchmark of 26 stateful coding tasks and 227 evaluated rounds." "We evaluate 13 coding agents with two metrics: MT@4, a four-attempt fail-stop multi-round score, and SR, a single-round score from a reference-completed prior state."
- Inventory tier/sells: B — Tier: B agent+model pairs confounded (ranking-reversal benchmark)

### FeatureBench: Complex Feature Development (arXiv:2602.10975)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2602.10975 | arXiv:2602.10975 | HTTP 200 via HF papers API | HF/arXiv title: FeatureBench: Benchmarking Agentic Coding for Complex Feature Development | date: 2026-02-11
- Results line(s) fetched: "Using this framework, we curated 200 challenging evaluation tasks and 3825 executable environments from 24 open-source repositories in the first version of our benchmark." "Empirical evaluation reveals that the state-of-the-art agentic model, such as Claude 4.5 Opus, which achieves a 74.4% resolved rate on SWE-bench, succeeds on only 11.0% of tasks, opening new opportunities for advancing agentic coding."
- Inventory tier/sells: B — Tier: B board (single-model headline; other agents in paper not named in abstract)

### Finding the Right Fit: Model-Harness Interactions across Agent Tasks
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.00917 | arXiv:2610.00917 | HTTP 200 via HF papers API | HF/arXiv title: Finding the Right Fit: Model-Harness Interactions across Agent Tasks | date: 2026-10-01
- Results line(s) fetched: "We evaluate 66 configurations: four configurable harnesses (OpenHands, DeepSeek Harness, PI, and openJiuwen) paired with five models on TUA-Bench, ALE-CLI, and Terminal-Bench 4, plus the native Codex-GPT and Claude Code-Claude pairings." "On Terminal-Bench 4, Claude leads GPT by 7.94 points in OpenHands but trails it by 30.16 points in PI."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### FormulaCode: Agentic Optimization on Large Codebases (arXiv:2603.16011) — scope unclear
- Verdict: **NOT A COMPARISON** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2603.16011 | arXiv:2603.16011 | HTTP 200 via HF papers API | HF/arXiv title: Evaluating Agentic Optimization on Large Codebases | date: 2026-03-16
- Results line(s) fetched: "FormulaCode comprises 957 performance bottlenecks mined from scientific Python repositories on GitHub, each paired with expert-authored patches and, on average, 264.6 community-maintained performance workloads per task, enabling the holistic ability of LLM agents to optimize codebases under realistic correctness and performance constraints." "Large language model (LLM) coding agents increasingly operate at the repository level, motivating benchmarks that evaluate their ability to optimize entire codebases under realistic constraints."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? Frontier LLM agents (names/count not in abstract); performance-optimization board; harness split not in abstract — scope unclear
- Note: NOT A COMPARISON for harnesses in abstract: benchmark paper ('FormulaCode comprises 957 performance bottlenecks') + 'repository-scale, multi-objective optimization remains a major challenge for frontier LLM agents' — agent roster/results not in abstract. Inventory Tier B/scope-unclear; keep scope unclear.

### Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv:2612.02442; microsoft/FreeHand)
- Verdict: **CORRECTED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2612.02442 | arXiv:2612.02442 | HTTP 200 via arXiv abs (65s-spaced) + HF papers API | HF/arXiv title: Freehand: The Bitter Lesson Comes to Agent Harnesses | date: 2026-12-01
- Results line(s) fetched: "It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 49% lower cost, and runs fastest on average: in a controlled side-by-side rerun, each of the other harnesses takes 17-62% longer." "It also outperforms OpenCode, Pi, DeepSeek Harness, and a bash-only harness that still fixes its workflow and timeouts, while with lower-tier models the first-party harnesses win again."
- Inventory tier/sells: A — Harnesses compared (list) and models used; same-model comparison? Freehand vs first-party Codex, Claude Code, Gemini CLI; also OpenCode, Pi, DeepSeek Harness, and a bash-only harness; three frontier model families + 
- Note: HF papers API (v1 abstract) says 49% lower cost; arXiv abs v2 (this fetch, HTTP 200, 65s-spaced) says 45%. Inventory headline quotes v2 (45%) correctly but also records the v1/social 49% — verdict CORRECTED only for source-version attribution, numbers both seen. Publisher-sells-contestant: inventory says yes (Microsoft/FreeHand) — CONFIRMED via gh microsoft/FreeHand (updatedAt 2026-12-22). Tier A confirmed.

### Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.33016 | arXiv:2612.33016 | HTTP 200 via HF papers API | HF/arXiv title: Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents | date: 2026-12-20
- Results line(s) fetched: "Using this methodology, we present the first controlled evaluation of Codex -- a frontier general-purpose coding agent -- against specialized agents across 20 non-coding benchmarks in areas such as finance, clinical reasoning, data analysis, information retrieval, and scientific research." "By holding the underlying language model and evaluation protocols constant, we find that Codex significantly outperforms purpose-built agents on 5 benchmarks, shows no statistically significant difference on 12, and significantly underperforms on only 3."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Harbor Adapters and Harbor-Index: Infrastructure and a Curated Meta-Dataset for Large-Scale Agentic Evaluation
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2609.04298 | arXiv:2609.04298 | HTTP 200 via HF papers API | HF/arXiv title: Harbor Adapters and Harbor-Index: Infrastructure and a Curated Meta-Dataset for Large-Scale Agentic Evaluation | date: 2026-09-09
- Results line(s) fetched: "Second, we conduct a large-scale evaluation of 8 models spanning capability tiers across 54 benchmarks; every model is run with Terminus-2 and with one of 3 native harnesses." "Harbor-Index preserves the challenge and breadth of large-scale agentic evaluations while being affordable to run; no evaluated model-harness configuration exceeds 30% pass rate, and the strongest (GPT-5.5 with Codex) reaches 28.0%."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems
- Verdict: **NOT A COMPARISON** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2609.00006 | arXiv:2609.00006 | HTTP 200 via HF papers API | HF/arXiv title: Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents -- A Source-Code Study of Eleven Systems | date: 2026-07-15
- Results line(s) fetched: "This paper gives the young discipline its most comprehensive empirical foundation to date: a source-code anatomy of eleven production coding harnesses (Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, OpenHands, Aider, Mini-SWE-Agent, Hermes, Pi, OpenCode, OpenClaw), plus Omnigent, the first meta-harness, analyzed as a contrast point." "Harness engineering, named as a discipline in early 2026, is the design and evolution of that runtime."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)
- Note: NOT A COMPARISON as a race: fetched abstract is a source-code anatomy/taxonomy of eleven harnesses ('a source-code anatomy of eleven production coding harnesses (Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, OpenHands, Aider, Mini-SWE-Agent, Hermes, Pi, OpenCode, OpenClaw)') with pattern counts, no scored winner. Inventory tiers it B — recommend reclassify as census/no-results (Tier E-like / descriptive). Existence, roster, date (2026-07-15 HF) confirmed.

### Harness Leverage Across Model Size: A Ladder of Five Local Agent Harnesses from 0.75B to 4.7B
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.21407 | arXiv:2611.21407 | HTTP 200 via HF papers API | HF/arXiv title: Harness Leverage Across Model Size: A Ladder of Five Local Agent Harnesses from 0.75B to 4.7B | date: 2026-11-16
- Results line(s) fetched: "Thirteen of sixteen paired intervals exclude zero under the deployment reading, with leads from 0.075 over the strongest rival to 0.819 over the weakest." "We vary both: five shipped harnesses, 18 artifact-producing tasks, four locally deployable open-weight models from 0.75B to 4.7B and a 35.5B anchor, with one deterministic checker scoring all 360 ladder cells."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Harness or Model? Isolating the Harness Effect with a Private Suite (arXiv:2609.11987)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2609.11987 | arXiv:2609.11987 | HTTP 200 via HF papers API | HF/arXiv title: Harness or Model? Isolating the Harness Effect in Agentic Coding with a Contamination-Controlled Private Suite | date: 2026-09-08
- Results line(s) fetched: "The same 80 tasks ran under claude-agent-sdk and under deepagents on claude-opus-4-8, and under the openai-codex SDK and deepagents on gpt-5.5, with gemini-3.5-flash and deepseek-v3.2 as side cells." "Neither contrast resolves an average advantage for either harness: -1.25 pp for Opus 4.8 (48.8% vs 50.0%, task-bootstrap 95% CI [-10.0, +7.5]) and +1.25 pp for GPT-5.5 (55.6% vs 54.4%, CI [-4.4, +6.9])."
- Inventory tier/sells: A — Tier: A same-model different harness (private suite — reproducibility limited to released orchestrator/oracle/code, tasks stay private)

### Harness-Bench: Evaluating Agent Harnesses across Models and Realistic Workflows
- Verdict: **CORRECTED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://github.com/Qihoo360/harness-bench | arXiv:2605.27922 | HTTP 200 via arXiv abs (65s-spaced) + HF papers API | HF/arXiv title: Harness-Bench: Measuring Harness Effects across Models in Realistic Agent Workflows | date: 2026-05-27
- Results line(s) fetched: "Across 5,194 execution trajectories, we observe substantial variation in completion, process quality, efficiency, and failure behavior across model-harness pairings." "The benchmark contains 106 sandboxed offline tasks constructed from practical agent-use patterns and manually reviewed for realism, solvability, oracle-checkability, and integrity."
- Inventory tier/sells: A — Tier: As in D2
- Note: Three-way version split confirmed: (1) arXiv abs v2 (HTTP 200, fetched after 65s wait): 'The benchmark contains 106 sandboxed offline tasks' + 'Across 5,194 execution trajectories' + submitted 27 May 2026 / last revised 15 Oct 2026 (v2). (2) HF title differs: 'Harness-Bench: Measuring Harness Effects across Models in Realistic Agent Workflows' vs arXiv title. (3) GitHub README (raw, HTTP 200): '| **Tasks** | 300 sandboxed offline workflow tasks: 274 general and 26 multimodal (browser-verified frontend) |' and '| **Harnesses** | OpenClaw, Claude Code, Codex, Hermes, Nanobot, Goose, OpenCode, each in its own Docker image |' (gh: Qihoo360/harness-bench, 151 stars, updatedAt 2026-12-21). Inventory quotes 'OpenCode exceeds Codex by 13.5 percentage points ... with GLM-5.3' from arXiv HTML v2 — NOT in fetched abs or README; not seen this fetch (full-text only). Old (paper abstract 106) vs new (repo 300) must stay separate.

### HarnessRisk: A Lifecycle-Oriented Benchmark for Agent Harness Safety
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2608.17597 | arXiv:2608.17597 | HTTP 200 via HF papers API | HF/arXiv title: HarnessRisk: A Lifecycle-Oriented Benchmark for Agent Harness Safety | date: 2026-08-18
- Results line(s) fetched: "Across three harnesses, six language models, and 14 model and harness configurations, attack success ranges from 12.6% to 80.9%, while Utility remains between 75.0% and 97.6%." "HarnessRisk contains 128 sandboxed cases, each pairing a benign user objective with an adversarial instruction embedded in an untrusted workflow artifact."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.38617 | arXiv:2610.38617 | HTTP 200 via HF papers API | HF/arXiv title: How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0 | date: 2026-10-28
- Results line(s) fetched: "We evaluate nine productized configurations under one blind protocol: the Snyk Code static analyzer, Claude Code's /security-review with three model and effort settings (one with the Snyk MCP server), Codex Security with GPT-5.6 Luna, Terra and Sol, and the DeepSec scanner with two model backends." "What an AI engine misses depends on its harness as much as on its model: without Claude Code's built-in review policy, the same model matched 16 instead of 9 of the 20 vulnerabilities in the classes that policy excludes or restricts (supplementary run on 19 of 20 applications); Codex Security with GPT-5.6 Sol located 80 vulnerabilities at file level but 34 at line level; DeepSec's model-free file selection kept a file from only 56 of the 108 flows."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### How Safe Are AI-Generated Patches? A Large-scale Study on Security Risks in LLM and Agentic Automated Program Repair on SWE-bench
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2507.02976 | arXiv:2507.02976 | HTTP 200 via HF papers API | HF/arXiv title: How Safe Are AI-Generated Patches? A Large-scale Study on Security Risks in LLM and Agentic Automated Program Repair on SWE-bench | date: 2025-06-30
- Results line(s) fetched: "We evaluate developer-written patches, two standalone LLMs (Llama 3.3 Instruct-70B and GPT-5.4 nano), and four agentic frameworks (OpenHands, AutoCodeRover, HoneyComb, and SWE-agent)." "OpenHands had the highest retained count, with 44 vulnerabilities across 11 issue instances."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### HPCAgent-Bench: A Framework for Sound Benchmarking of Code-Optimizing Agents, Harnesses, and Skills
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.20673 | arXiv:2610.20673 | HTTP 200 via HF papers API | HF/arXiv title: HPCAgent-Bench: A Framework for Sound Benchmarking of Code-Optimizing Agents, Harnesses, and Skills | date: 2026-11-23
- Results line(s) fetched: "We present HPCAgent-Bench with 722 kernels in three tracks: loop-level optimization challenges, kernels extracted from HPC codes, and machine-learning models." "Agents reach up to 5.0times speedup over automatic parallelizers, and their optimizations transfer to another machine: 93--99% of answers without device-specific code remain correct, and per-kernel speedups keep a rank correlation of r_s ge 0.84."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Identical Runs, Different Results: Benchmarking AI Coding Agents on Open-Weight Models
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2609.33812 | arXiv:2609.33812 | HTTP 200 via HF papers API | HF/arXiv title: Identical Runs, Different Results: Benchmarking AI Coding Agents on Open-Weight Models | date: 2026-09-27
- Results line(s) fetched: "Across 584 runs, we compare six agents on six open-weight model endpoints, run six agent-model pairings 52 times each under fixed settings, and repeat three of them on a larger model from the same family." "Runs on the larger model scored clearly higher, but by less than one run-to-run standard deviation, and the gap was more than twice as large with one agent as with the others."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### ISO-Bench: Coding Agents Optimize Inference Workloads (arXiv:2602.19594)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2602.19594 | arXiv:2602.19594 | HTTP 200 via HF papers API | HF/arXiv title: ISO-Bench: Can Coding Agents Optimize Real-World Inference Workloads? | date: 2026-02-23
- Results line(s) fetched: "We curated 54 tasks from merged pull requests with measurable performance improvements." "Each task provides an agent with a codebase and bottleneck description, whereby the agent must produce an optimization patch evaluated against expert human solutions."
- Inventory tier/sells: A — Tier: A/B mixed (same-model subset A, full board B)

### JoyFrontBench: Front-End Coding Agents through Goal-Oriented Acceptance Contracts (arXiv:2611.14952)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2611.14952 | arXiv:2611.14952 | HTTP 200 via HF papers API | HF/arXiv title: JoyFrontBench: Evaluating Front-End Coding Agents through Goal-Oriented Acceptance Contracts | date: 2026-11-11
- Results line(s) fetched: "We evaluate five coding models under two agent harnesses, OpenHands and OpenCode, on the 70-problem test set; the remaining 30 problems form a public set for validation and diagnostic analyses." "Under OpenHands, the mean Average Task Score (ATS) across models is 87.69%, while the mean Application Success Rate (ASR) is 51.52%."
- Inventory tier/sells: A — Tier: A same-model different harness

### kw-bench: Breaking Frontier Harnesses on Real-World Tasks
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.36405 | arXiv:2610.36405 | HTTP 200 via HF papers API | HF/arXiv title: kw-bench: Breaking Frontier Harnesses on Real-World Tasks | date: 2026-10-26
- Results line(s) fetched: "We ran four harnesses -- Claude Code, Codex, OpenCode and micro-cc -- on the same model, DeepSeek v4.1 Flash, for two hours." "The two independent, model-agnostic harnesses delivered (OpenCode 0.542, micro-cc 0.528); the two lab harnesses, away from their home model, delivered nothing (0.00 each)."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? Claude Code, Codex, OpenCode, micro-cc; DeepSeek v4.1 Flash (same-model arm) + Claude Opus 5.5 frontier arm; yes

### LongHarness Bench (arXiv:2609.38137) — adjacent long-context, A-structure
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2609.38137 | arXiv:2609.38137 | HTTP 200 via HF papers API | HF/arXiv title: LongHarness Bench: Stress-Testing Language Model Harnesses for Long-Context Reasoning | date: 2026-09-29
- Results line(s) fetched: "Our benchmarks remain challenging even for strong model--harness combinations: the best reaches 68\% macro-average accuracy across four evaluation suites." "However, existing long-context evaluations are insufficient for distinguishing modern harnesses, reflected by saturated accuracy across harnesses and largely similar evaluation costs."
- Inventory tier/sells: A — Harnesses compared (list) and models used; same-model comparison? Frontier LM families x four long-context harnesses; yes (‘same underlying model can exhibit markedly different efficiency under different harnesses’)

### LoopsBench: From Harness Engineering to Loop Engineering (arXiv:2608.00267)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2608.00267 | arXiv:2608.00267 | HTTP 200 via HF papers API | HF/arXiv title: LoopsBench: From Harness Engineering to Loop Engineering in Coding Agent Evaluation | date: 2026-07-31
- Results line(s) fetched: "The strongest configuration, Opus-4.7 with Claude Code and outer continuation, resolves 25.00% of tasks." "LOOPSBENCH comprises 112 tasks from authentic sources spanning 8 programming languages and 9 domains."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? Frontier coding agents paired with 'widely used loop implementations' (names/profiles not in abstract beyond the winner); strongest config named; no c

### Markdown Is Not a Firewall: four coding agents, one rules file, four boundaries
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2611.27112 | arXiv:2611.27112 | HTTP 200 via HF papers API | HF/arXiv title: Markdown Is Not a Firewall: four coding agents, one rules file, four boundaries | date: 2026-11-20
- Results line(s) fetched: "Claude Code, Codex CLI, Gemini CLI and OpenCode with DeepSeek worked through 20 small repositories with hidden tests, 12 for three of them." "The file cost one agent a third of its score: Codex CLI fell from 99.0 to 67.7 percent on hidden tests, and in 11 of its 36 steps reported the task complete with all tests passing while under half of the hidden tests passed."
- Inventory tier/sells: A — Tier: A/B mixed — harnesses compared on same tasks and same rules file, but models not stated as fixed; security-behaviour dimension. Record as Tier A for harness comparison with model caveat (verify lane to confirm 

### MedicalHarness: A Controlled Evaluation of LLMs and Agent Harnesses on Medical Tasks
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.05778 | arXiv:2610.05778 | HTTP 200 via HF papers API | HF/arXiv title: MedicalHarness: A Controlled Evaluation of LLMs and Agent Harnesses on Medical Tasks | date: 2026-10-05
- Results line(s) fetched: "We first build MedicalHarnessBench to evaluate agents on $107$ tasks across four domains that each test a different harness capability." "Each such score, however, comes from a model running inside an agent harness, the system that controls the loop between the model and its environment."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing (arXiv:2612.02506)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.02506 | arXiv:2612.02506 | HTTP 200 via HF papers API | HF/arXiv title: MergeReady-Bench: Evaluating and Improving Coding Agents Beyond Test Passing | date: 2026-11-30
- Results line(s) fetched: "Evaluating six agents (three models each in Claude Code and Codex) over three runs, we find that (i) the merge-ready rate is far below the solve rate: of 900 attempts, 400 are solved but only 172 are merge-ready; (ii) merge-readiness does not track cost: mean cost per attempt varies 13-fold across agents, while merge-ready rates stay between 11% and 26%, and GPT-6.1 Terra matches GPT-6.2 Sol at half the cost; (iii) merge-ready rates vary more across repositories than across agents, from 3% to 40%; and (iv) merge-ready outcomes are poorly reproducible: even the top agent is merge-ready at least once on 20 tasks but in all three runs on only 6." "Finally, the benchmark can guide improvement without changing the model: using agent-eval-loop, our open-source plugin, a coding agent revised the setup of Claude Code with Claude Opus 5.5 on seven Vue tasks, adding a bug-fixing workflow file and a read-only reviewer subagent that raised the merge-ready rate from 23% to 49% and the trustworthy rate from 77% to 96%."
- Inventory tier/sells: B — Tier: B agent+model pairs confounded (harness varies only between the two vendors, models nested)

### Model or Scaffold? Decomposing the Ability of AI Coding Agents with Explanatory Item Response Theory
- Verdict: **CORRECTED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.41619 | arXiv:2611.41619 | HTTP 200 via HF papers API | HF/arXiv title: Model or Scaffold? Decomposing the Ability of AI Coding Agents with Explanatory Item Response Theory | date: 2026-11-30
- Results line(s) fetched: "Ability is not strictly additive, but the departure is small: A held-out run is predicted from its model and scaffold within 4 to 7 percentage points." "We apply it to simulated leaderboards, 166 runs of SWE-bench Verified and 143 runs of Terminal-Bench 2.0."
- Inventory tier/sells: B — Tier: As tiered in D2 (observational/audit)
- Note: Inventory headline attributes 'observed within-model scaffold ranges reach 29.8 percentage points, compared with the 8.8-point spread' and 'Exact paired McNemar tests separate none of the 29 adjacent Verified top-thirty pairs' to this paper (arXiv:2611.41619). Those exact lines are in arXiv:2609.17394's abstract (fetched: 'observed within-model scaffold ranges reach 29.8 percentage points, compared with the 8.8-point spread of the top thirty'). This paper's own abstract says: 'Where models and scaffolds cross, the model carries 81% to 91% of the ability variance, the scaffold 5% to 14% and the pair 4% to 5%' on '166 runs of SWE-bench Verified and 143 runs of Terminal-Bench 2.0'.

### MT-Web2Code: Multi-Turn Regional Reconstruction (arXiv:2608.03474)
- Verdict: **NOT A COMPARISON** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2608.03474 | arXiv:2608.03474 | HTTP 200 via HF papers API | HF/arXiv title: MT-Web2Code: Benchmarking Coding Agents on Multi-Turn Regional Reconstruction and Localized Modification | date: 2026-08-04
- Results line(s) fetched: "We further propose a dual-axis evaluation protocol that measures target-region fidelity and the preservation of unaffected content, where regional reconstruction is assessed by a 5-dimensional VLM-based rubric and localized modification by deterministic pixel-grounded alignment." "To bridge this gap, we introduce MT-Web2Code, the first multimodal coding benchmark for multi-turn Macro-Level Regional Reconstruction and Micro-Level Localized Modification, which contains 102 tasks spanning 16 vertical domains."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? 13 frontier coding agents (names not in abstract); pairs; no
- Note: NOT A COMPARISON for harnesses in abstract: 'Experiments on 13 frontier coding agents reveal that current agents struggle to faithfully reconstruct target regions' — 13 agents named only as count, models-vs-harness confounded, no same-model line. Tier B scope-unclear confirmed (inventory).

### MTAC-IFBench: Instruction-Following in Multi-Turn Agentic Coding (arXiv:2609.14992)
- Verdict: **NOT A COMPARISON** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2609.14992 | arXiv:2609.14992 | HTTP 200 via HF papers API | HF/arXiv title: MTAC-IFBench: Benchmarking Instruction-Following in Multi-Turn Agentic Coding | date: 2026-09-14
- Results line(s) fetched: "It features multi-turn progressive software development instructions with diverse constraints spanning 6 primary and 18 secondary categories." "With an average of 7.04 turns and 91.33 constraints per instance, it poses a rigorous challenge to current LLMs."
- Inventory tier/sells: B — Tier: B (agent board on compliance metric)
- Note: NOT A COMPARISON for harnesses in abstract: 'MTAC-IFBench identifies significant deficiencies in existing code agents in multi-turn instruction-following' — no agent roster/count in fetched abstract beyond 7.04 turns / 91.33 constraints per instance. Scope unclear confirmed.

### OctoBench: Scaffold-Aware Instruction Following (arXiv:2601.10343)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2601.10343 | arXiv:2601.10343 | HTTP 200 via HF papers API | HF/arXiv title: OctoBench: Benchmarking Scaffold-Aware Instruction Following in Repository-Grounded Agentic Coding | date: 2026-01-15
- Results line(s) fetched: "OctoBench includes 34 environments and 217 tasks instantiated under three scaffold types, and is paired with 7,098 objective checklist items." "Modern coding scaffolds turn LLMs into capable software agents, but their ability to follow scaffold-specified instructions remains under-examined, especially when constraints are heterogeneous and persist across interactions."
- Inventory tier/sells: A — Tier: A/F boundary: scaffold-type comparison (A structure) scored on instruction-following (F-like compliance metric)

### OpenHands: An Open Platform for AI Software Developers as Generalist Agents
- Verdict: **NOT A COMPARISON** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2407.16741 | arXiv:2407.16741 | HTTP 200 via HF papers API | HF/arXiv title: OpenDevin: An Open Platform for AI Software Developers as Generalist
  Agents | date: 2024-07-23
- Results line(s) fetched: "Released under the permissive MIT license, OpenDevin is a community project spanning academia and industry with more than 1.3K contributions from over 160 contributors and will improve going forward." "Based on our currently incorporated benchmarks, we perform an evaluation of agents over 15 challenging tasks, including software engineering (e.g., SWE-Bench) and web browsing (e.g., WebArena), among others."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)
- Note: NOT A COMPARISON with a harness winner in abstract: platform paper ('OpenDevin: An Open Platform...') evaluating agents over '15 challenging tasks, including software engineering (e.g., SWE-Bench) and web browsing (e.g., WebArena)' — title drift OpenHands (inventory) vs OpenDevin (HF/arXiv fetched) noted. No two-harness results line in abstract; Tier B inventory overstates — recommend descriptive/platform, scope unclear.

### PERFOPT-Bench: Performance Optimization Loop (arXiv:2607.07744)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2607.07744 | arXiv:2607.07744 | HTTP 200 via HF papers API | HF/arXiv title: PERFOPT-Bench: Evaluating Coding Agents on Software Performance Optimization | date: 2026-07-08
- Results line(s) fetched: "We evaluate 7 agent stacks with different LLMs and agent frameworks on 7 long-horizon optimization tasks." "The benchmark and our evaluation are available at: https://anonymous.4open.science/r/Dataset-D3CC."
- Inventory tier/sells: B — Tier: B confounded overall, A claim for framework-change subset; small-n flag

### Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code (TPR-Bench)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.01056 | arXiv:2612.01056 | HTTP 200 via HF papers API | HF/arXiv title: Proceeding After Seeing: When Coding Agents Act on Users' False Claims About the Code | date: 2026-12-01
- Results line(s) fetched: "Codex CLI with three GPT models and DeepSeek Harness act on 96-100% of false claims and 99.6-100% of true mirrors, whereas Claude Code repairs 46% of false claims with Sonnet and 86% with Opus." "The Codex and DeepSeek systems proceed after seeing: in 85-100% of false-claim items, the refuting line was in their own tool output before their first edit."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### ProgramBench Pro: Rebuild Real-World GUI Applications (arXiv:2612.33947)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.33947 | arXiv:2612.33947 | HTTP 200 via HF papers API | HF/arXiv title: ProgramBench Pro: Can Coding Agents Rebuild Real-World GUI Applications? | date: 2026-12-21
- Results line(s) fetched: "Across 21 model-effort combinations of 11 frontier models, the best score is 69.1, and 7 models score below 35 at their best configurations, indicating that current models still fall well short of independently developing complete software." "To close this gap, we introduce ProgramBench Pro, a benchmark of 37 mature applications spanning 5 categories: full-stack web, browser front-end, desktop document, desktop media, and terminal TUI."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? 21 model-effort combinations of 11 frontier models; harness fixed/varied via multi-agent orchestration ablation (names not in abstract); mostly model 

### ProjDevBench: End-to-End Project Development (arXiv:2602.01655)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2602.01655 | arXiv:2602.01655 | HTTP 200 via HF papers API | HF/arXiv title: ProjDevBench: Benchmarking AI Coding Agents on End-to-End Project Development | date: 2026-02-09
- Results line(s) fetched: "Combining Online Judge (OJ) testing with LLM-assisted code review, the benchmark evaluates agents on (1) system architecture design, (2) functional correctness, and (3) iterative solution refinement." "We curate 20 programming problems across 8 categories, covering both concept-oriented tasks and real-world application scenarios, and evaluate six coding agents built on different LLM backends."
- Inventory tier/sells: B — Tier: B agent+model pairs confounded (small-n: 20 tasks)

### Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent (CURVE)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.06816 | arXiv:2612.06816 | HTTP 200 via HF papers API | HF/arXiv title: Same Runs, Different Winner: Step-Limit Leaderboards Can Pick the Wrong Coding Agent | date: 2026-12-04
- Results line(s) fetched: "In a pre-registered test we stopped GPT-5.4-mini and MiniMax-M3 at a real 30-step limit on 150 held-out SWE-bench Verified tasks, under two agent harnesses, and scored the same runs both ways." "Our measurement system, CURVE (Cap-Unaware Replay for Validated Evaluation), snapshots the repository after every step or replays logs, so one long run gives the stopped-state score at every smaller limit; it matched real 30-step runs in three of four model-harness cells, for an extra third of the agents' container time."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Same Signal, Different Semantics: A Cross-Framework Behavioral Analysis of Software Engineering Agents
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2605.18332 | arXiv:2605.18332 | HTTP 200 via HF papers API | HF/arXiv title: Same Signal, Different Semantics: A Cross-Framework Behavioral Analysis of Software Engineering Agents | date: 2026-05-18
- Results line(s) fetched: "We address this at ecosystem scale: 64,380 SWE-bench runs from 126 agent configurations spanning 43 frameworks, where each configuration pairs an LLM with a framework (e.g., SWE-Agent, OpenHands) that supplies its tools and workflow." "Framework identity accounts for more of this variation than LLM family: for mean turns, framework explains 64% of the between-configuration variance against the LLM's 10%."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Search-Engine Bench (arXiv:2612.16984, inside 'Can Coding Agents Build Search Engines?')
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.16984 | arXiv:2612.16984 | HTTP 200 via HF papers API | HF/arXiv title: Can Coding Agents Build Search Engines? | date: 2026-12-10
- Results line(s) fetched: "Search-Engine Bench comprises 47 realistic tasks spanning the modern search stack, including building and optimizing search pipelines, training backbone models, and developing retrieval-augmented generation systems." "To systematically investigate this question, we introduce Search-Engine Bench, the first benchmark for evaluating coding agents' capabilities in search engine development and optimization."
- Inventory tier/sells: B — Tier: B pairs confounded
- Note: CONFIRMED as benchmark with pairs: 'We further evaluate representative proprietary and open-weight LLMs paired with widely used coding-agent harnesses' on '47 realistic tasks' — roster not in abstract (inventory correctly says names not in abstract). Tier B confirmed.

### Self-Abstraction from Grounded Experience for Plan-Guided Policy Refinement (SAGE)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2511.05931 | arXiv:2511.05931 | HTTP 200 via HF papers API | HF/arXiv title: Self-Abstraction from Grounded Experience for Plan-Guided Policy Refinement | date: 2025-11-08
- Results line(s) fetched: "SAGE further achieves strong overall performance on SWE-Bench Verified benchmark, reaching 73.2% and 74% Pass@1 resolve rates with the Mini-SWE-Agent and OpenHands CodeAct agent framework, respectively." "Notably, it yields a 7.2% relative performance improvement over the strong Mini-SWE-Agent baseline when paired with the GPT-5 (high) backbone."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Self-Induced Livelock in LLM Agent Harnesses
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.29384 | arXiv:2612.29384 | HTTP 200 via HF papers API | HF/arXiv title: Self-Induced Livelock in LLM Agent Harnesses | date: 2026-12-17
- Results line(s) fetched: "In one run the Hermes harness sent 132 million input tokens (word fragments) without a result." "Across 20 harnesses, a language model classified 2,452 of 6,011 issue reports as loop-related."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### ShellBench: Models or Harness for Everyday Tasks (arXiv:2611.32946) — adjacent general agents
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2611.32946 | arXiv:2611.32946 | HTTP 200 via HF papers API | HF/arXiv title: ShellBench: What Matters More for AI Agents, Models, or Harness for Everyday Tasks | date: 2026-11-24
- Results line(s) fetched: "We also found that harness choice had little effect on either performance or safety with all harnesses scoring between 42.9 (Claude Code) and 45.2 (OpenClaw) for pass@1." "We evaluate 12 models across 5 agent harnesses at 3 reasoning levels for a total of 53,100 rollouts, 20% of which are on tasks designated for public release."
- Inventory tier/sells: A — Tier: A same-model different harness on everyday (not purely coding) tasks — flagged adjacent-general; coding-adjacent per OpenClaw rule in common.md scope note

### Sifting the Noise: A Comparative Study of LLM Agents in Vulnerability False Positive Filtering
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2601.22952 | arXiv:2601.22952 | HTTP 200 via HF papers API | HF/arXiv title: Sifting the Noise: A Comparative Study of LLM Agents in Vulnerability False Positive Filtering | date: 2026-01-30
- Results line(s) fetched: "In this paper, we present a comparative study of three state-of-the-art LLM-based agent frameworks, i.e., Aider, OpenHands, and SWE-agent, for vulnerability FP filtering." "However, the benefits of agents are strongly backbone- and CWE-dependent: agentic frameworks significantly outperform vanilla prompting for stronger models such as Claude Sonnet 4 and GPT-5, but yield limited or inconsistent gains for weaker backbones."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.15434 | arXiv:2612.15434 | HTTP 200 via HF papers API | HF/arXiv title: Six Pitfalls in Measuring the Cost of Coding Agents: Evidence from a Cross-provider Study of Code Mode | date: 2026-12-09
- Results line(s) fetched: "We compared code mode (programmatic tool calling) against native tool calling across six models from five providers, plus four other open-source harnesses, on two task suites (8,520 planned cells), under a pre-registered protocol." "On the second suite, code mode was cheaper per task for DeepSeek (-21.8%) and gpt-6-luna (-16.6%); both intervals exclude zero, both survive Holm correction, and a counterbalanced re-run reproduced them."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### SLUMP / Emergent Specification (arXiv:2603.17104)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2603.17104 | arXiv:2603.17104 | HTTP 200 via HF papers API | HF/arXiv title: When the Specification Emerges: Benchmarking Faithfulness Loss in Long-Horizon Coding Agents | date: 2026-03-17
- Results line(s) fetched: "Evaluated on Claude Code and Codex, the single-shot specification control achieves higher overall implementation fidelity on 16/20 and 14/20 papers, respectively." "Structural integration degrades under emergent specification on both platforms, while seman- tic faithfulness loss is substantial on Claude Code and small on Codex."
- Inventory tier/sells: A — Tier: A/F: two-harness condition comparison (A) with mitigation ablation (F)

### SnowPR / Snowflake Cortex Code benchmark (built-in browser capture only, no arXiv id) — update/lead
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://www.snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ | arXiv:- | HTTP ? via capture | HF/arXiv title:  | date: 
- Results line(s) fetched: (no >=2-agent sentence in fetched abstract — roster in full text)
- Inventory tier/sells: A — Tier: A same-model different harness (vendor-run, own harness included)
- Note: Built-in browser capture adv-08 (full text): 'SnowPR has 65 tasks across 11 product areas' ; 'We used it to compare Cortex Code's two modes, code mode and REM mode, with Cursor, OpenAI's Codex and Anthropic's Claude Code, on the same models where we could' ; 'With opus-5, all four harnesses pass 84.1% to 85.1% of trials ... Per trial, REM mode cost $6.34, Claude Code $6.51, Cursor $6.93 and code mode $8.19' ; 'Figure 1: Pass@3 against cost per trial for seven agents: opus-5 in four harnesses and haiku-5.5 in three, on 65 tasks with three trials each'. Publisher sells contestant: yes (Snowflake Cortex Code). Tier A confirmed. Direct curl not used (403 bot check in lane, not bypassed).

### Spec2Repo: Coding Agents from Behavioral Specifications (arXiv:2612.13254)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2612.13254 | arXiv:2612.13254 | HTTP 200 via HF papers API | HF/arXiv title: Spec2Repo: Benchmarking Coding Agents on Software Generation from Behavioral Specifications | date: 2026-12-09
- Results line(s) fetched: "We introduce Spec2Repo to evaluate the ability of language models to generate code for a software repository across 150 tasks in five programming languages from a behavioral specification and an empty workspace." "The test suite contains a total of 16,597 test cases to verify the correctness of a submission through the declared public interface alone, checking requirements individually and across components."
- Inventory tier/sells: A — Harnesses compared (list) and models used; same-model comparison? Six frontier language models each under two agent scaffolds (scaffold names not in abstract); yes within model

### Specialize by Subtraction: Deployment-Specific Configuration of Coding Agents
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2612.08852 | arXiv:2612.08852 | HTTP 200 via HF papers API | HF/arXiv title: Specialize by Subtraction: Deployment-Specific Configuration of Coding Agents | date: 2026-12-05
- Results line(s) fetched: "On 24 held-out SWE-bench Verified tasks, it reduces Codex charges by 23.2%, with a 56.3% completion rate compared with 54.2% for the original configuration." "On 20 new SWE-bench Pro tasks, a Claude Code configuration generated from terminal-task records and fixed after development validation records 15.0% lower charges and completes 95.0% of runs compared with 97.5% for the original."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2610.30571 | arXiv:2610.30571 | HTTP 200 via HF papers API | HF/arXiv title: Stale Instruction Files Override the Code in Coding Agents: A One-Sentence Fix | date: 2026-10-22
- Results line(s) fetched: "Claude Code and Codex CLI added a feature to each project, with and without a sentence in the user-level instruction file that gives the existing code precedence, in 320 runs." "Codex CLI rewrote the existing code to match the file in 20 of 80 runs, and the project's own tests then failed in 17 of them."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### StaminaBench: 100-Turn Coding Sessions (arXiv:2606.19613)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2606.19613 | arXiv:2606.19613 | HTTP 200 via HF papers API | HF/arXiv title: StaminaBench: Stress-Testing Coding Agents over 100 Interaction Turns | date: 2026-06-17
- Results line(s) fetched: "In StaminaBench, agents implement a REST API server and modify it across a tunable number of procedurally generated follow-up change requests - 100 in our experiments, resulting in codebases of up to 6,000 lines." "We evaluate six agent harnesses paired with seven open-source LLMs across 20 scenarios of 100 turns each and find that: (1) all the tested models fail within 5-6 turns, confirming that vibe-coding-style programming without thorough testing produces bugs; (2) passing test feedback back to the agent and allowing it to retry improves passed turn count by up to 12x; and (3) a good harness is required for strong performance: stronger models exhibit up to a 6x gap between their best and worst harness, while weaker models fail with any harness."
- Inventory tier/sells: A — Tier: A same-model different harness (crossed)

### SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2405.15793 | arXiv:2405.15793 | HTTP 200 via HF papers API | HF/arXiv title: SWE-agent: Agent-Computer Interfaces Enable Automated Software
  Engineering | date: 2024-05-06
- Results line(s) fetched: "We evaluate SWE-agent on SWE-bench and HumanEvalFix, achieving state-of-the-art performance on both with a pass@1 rate of 12.5% and 87.7%, respectively, far exceeding the previous state-of-the-art achieved with non-interactive LMs." "As a result of this exploration, we introduce SWE-agent: a system that facilitates LM agents to autonomously use computers to solve software engineering tasks."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2410.03859 | arXiv:2410.03859 | HTTP 200 via HF papers API | HF/arXiv title: SWE-bench Multimodal: Do AI Systems Generalize to Visual Software
  Domains? | date: 2024-10-04
- Results line(s) fetched: "Lastly, we show that SWE-agent's flexible language-agnostic features enable it to substantially outperform alternatives on SWE-bench M, resolving 12% of task instances compared to 6% for the next best system." "These systems are commonly evaluated on SWE-bench (Jimenez et al., 2024a), which assesses their ability to solve software issues from GitHub repositories."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### SWE-Bench ProMax: Multilingual Refactoring (arXiv:2608.09802)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2608.09802 | arXiv:2608.09802 | HTTP 200 via HF papers API | HF/arXiv title: SWE-Bench ProMax: Benchmarking Agents on Large-Scale Multilingual Code Refactoring | date: 2026-08-10
- Results line(s) fetched: "As AI coding agents take on increasingly complex, long-horizon software engineering tasks, existing benchmarks are rapidly saturating and their evaluation quality has come under serious scrutiny: a recent audit found that nearly 60% of unsolved SWE-bench Verified instances contain flawed tests -- either overly narrow tests that reject correct solutions or overly broad tests that check unstated requirements -- and that frontier models can verbatim reproduce gold patches from training data." "We introduce SWE-Bench ProMax, an expert-curated, multilingual code refactoring benchmark of 170 instances drawn from real commits across seven programming languages (Python, Java, TypeScript, Go, C, C++, and Rust)."
- Inventory tier/sells: A — Harnesses compared (list) and models used; same-model comparison? Frontier models under two agent scaffolds (names not in abstract); yes within model for the two-scaffold arm

### SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2509.09853 | arXiv:2509.09853 | HTTP 200 via HF papers API | HF/arXiv title: SWE-Effi: Re-Evaluating Software AI Agent System Effectiveness Under Resource Constraints | date: 2025-09-11
- Results line(s) fetched: "To address this gap, we introduce SWE-Effi, a set of new metrics to re-evaluate AI systems in terms of holistic effectiveness scores." "We define effectiveness as the balance between the accuracy of outcome (e.g., issue resolve rate) and the resources consumed (e.g., token and time)."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### SWE-Interact: User-Driven Long-Horizon Sessions (arXiv:2606.30573)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2606.30573 | arXiv:2606.30573 | HTTP 200 via HF papers API | HF/arXiv title: SWE-INTERACT: Reimagining SWE Benchmarks as User-Driven Long-Horizon Coding Sessions | date: 2026-06-29
- Results line(s) fetched: "Across a suite of frontier and open-weight models, we find that strong performance on single-turn SWE tasks does not reliably transfer to multi-turn, user-driven workflows: the best-performing models solve roughly 50% of single-turn baseline tasks but only 25% of the corresponding SWE-Interact tasks." "The strongest models in our evaluation, including Opus 4.8 and GPT 5.5, start strong even in the face of vague initial instructions, persevere until all the requirements are surfaced by the user, integrate them better and write clean code."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? Frontier + open-weight models under user simulator (names in findings: Opus 4.8, GPT 5.5 as strongest); single-turn baseline vs interactive arm; mostl

### SWE-Together: Interactive User Sessions (arXiv:2606.29957)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2606.29957 | arXiv:2606.29957 | HTTP 200 via HF papers API | HF/arXiv title: SWE-Together: Evaluating Coding Agents in Interactive User Sessions | date: 2026-06-29
- Results line(s) fetched: "To make real interactions verifiable, we curate 109 repository-level tasks from 11,260 recorded sessions, selecting sessions with recoverable repository states, clear user goals, and observable outcomes." "To replay these interactions across agents, we build a reactive LLM-based user simulator that preserves the original users' intents and provides feedback when the coding agent's progress requires it."
- Inventory tier/sells: B — Harnesses compared (list) and models used; same-model comparison? Frontier coding agents replayed with LLM user simulator (names not in abstract); pairs as published; no

### SWEnergy: An Empirical Study on Energy Efficiency in Agentic Issue Resolution Frameworks with SLMs
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2512.09543 | arXiv:2512.09543 | HTTP 200 via HF papers API | HF/arXiv title: SWEnergy: An Empirical Study on Energy Efficiency in Agentic Issue Resolution Frameworks with SLMs | date: 2025-12-10
- Results line(s) fetched: "We conduct a controlled evaluation of four leading agentic frameworks (SWE-Agent, OpenHands, Mini SWE Agent, AutoCodeRover) using two SLMs (Gemma-3 4B, Qwen-3 1.7B) on the SWE-bench Verified Mini benchmark." "The most energy-intensive framework, AutoCodeRover (Gemma), consumed 9.4x more energy on average than the least energy-intensive, OpenHands (Gemma)."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### System Optimizations for Cost-Efficient Agent Harnesses (Agency)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.12122 | arXiv:2611.12122 | HTTP 200 via HF papers API | HF/arXiv title: System Optimizations for Cost-Efficient Agent Harnesses | date: 2026-11-09
- Results line(s) fetched: "Using Agency, we implement proof-of-concept optimization techniques based on our analysis and achieve cost reductions up to 35% across various real-world benchmarks on existing harnesses without compromising accuracy." "Based on this analysis, we design Agency, a harness interposition platform that provides a unified abstraction and allows easy and portable implementation of harness-side system optimizations on existing off-the-shelf harnesses such as Claude Code or OpenAI Codex."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Task-Efficient Agent Evaluation Using Cached Traces
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.06803 | arXiv:2611.06803 | HTTP 200 via HF papers API | HF/arXiv title: Task-Efficient Agent Evaluation Using Cached Traces | date: 2026-11-04
- Results line(s) fetched: "On SWE-bench Verified and Terminal-Bench 2.0, augmenting an item-response model with this geometry-based prediction reduces mean absolute error from 0.13 to 0.08 (Wilcoxon $p &lt; 10^{-4}$) and from 0.14 to 0.12 (Wilcoxon $p &lt; 10^{-3}$), respectively, when provided a single random executed task." "Standard approaches rely solely on the binary correctness of executions from a collection of already-evaluated reference systems."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Tencent WorkBuddy Bench (arXiv:2607.20911) — seen-only lead opened
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2607.20911 | arXiv:2607.20911 | HTTP 200 via HF papers API | HF/arXiv title: Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction | date: 2026-07-23
- Results line(s) fetched: "All are packaged in a uniform task-directory format and run, under a uniform and reproducible protocol, on two agent harnesses (CodeBuddy Code and Claude Code); the full open release makes the benchmark reproducible end to end and directly auditable, since any third party can re-run each task and inspect its content." "We introduce Tencent WorkBuddy Bench, a multi-domain evaluation suite for coding agents; this report documents its construction methodology, scoring protocol, and a cross-model leaderboard."
- Inventory tier/sells: A — Tier: A/B boundary: same two harnesses crossed with models (A structure) but abstract gives no per-harness score line; count as A-structure, unverified outcome

### The Complexity Trap: Simple Observation Masking Is as Efficient as LLM Summarization for Agent Context Management
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2508.21433 | arXiv:2508.21433 | HTTP 200 via HF papers API | HF/arXiv title: The Complexity Trap: Simple Observation Masking Is as Efficient as LLM
  Summarization for Agent Context Management | date: 2025-08-29
- Results line(s) fetched: "While state-of-the-art Software Engineering ( SE) agents like OpenHands or Cursor use LLM-based summarization to tackle this issue, it is unclear whether the increased complexity offers tangible performance benefits compared to simply omitting older observations." "We present a systematic comparison of these strategies within SWE-agent on SWE-bench Verified across five diverse model configurations."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2607.22585 | arXiv:2607.22585 | HTTP 200 via HF papers API | HF/arXiv title: The Scaffold Effect in Coding Agents: Harness Choice as a Hidden Variable in Coding-Agent Evaluation | date: 2026-06-08
- Results line(s) fetched: "We evaluate Qwen 3.6 Plus and MiniMax M2.5 across three open-source harnesses (Goose, OpenCode, OpenHands-SDK) on a stratified 50-task subset of Terminal-Bench Pro." "Failure fingerprints replicate across models (REASON for Goose, VERIFY/MAX_TURNS for OpenHands-SDK, idle-loop/TIME for OpenCode), indicating harness-level biases that are largely model-independent."
- Inventory tier/sells: A — Tier: A (already tiered in D2)

### The Scaffolding Matters More Than the Interface: MCP vs CLI (arXiv:2608.08654; mcp-vs-cli-bench Zenodo 21851991)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2608.08654 | arXiv:2608.08654 | HTTP 200 via HF papers API | HF/arXiv title: The Scaffolding Matters More Than the Interface: A Controlled Comparison of MCP and CLI Tool Use Across Seven Agent Scaffoldings, Five Language Models, and One Software Task | date: 2026-08-09
- Results line(s) fetched: "Two of the seven ship no MCP support at all; they completed every run using only the CLI, which shows that MCP is unnecessary for this class of work, and they were 5.0x to 28x cheaper than the five scaffoldings that do support MCP, comparing CLI runs alone with no MCP server attached anywhere." "The effect was largest for a small 27-billion-parameter model running locally, whose cost varied 139x across scaffoldings while it completed the task under all of them."
- Inventory tier/sells: A — Tier: A same-model different harness for cost; task size 1 workflow (mark small-n) — tier A/D boundary, counted A with size flag

### Towards Cybersecurity SuperIntelligence (CSI): What's the best harness for cybersecurity?
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2605.28334 | arXiv:2605.28334 | HTTP 200 via HF papers API | HF/arXiv title: Towards Cybersecurity SuperIntelligence (CSI): What's the best harness for cybersecurity? | date: 2026-05-27
- Results line(s) fetched: "Using CSI, we benchmark five scaffolds (CSI::Claude, CSI::Codex, CSI::GCAI, CSI::Mistral, CSI::CAI) on the 33 cybench challenges, holding the model fixed at alias2-mini." "The best individual scaffolds solve 15/33 (45.5%); the four-scaffold union solves 17/33 (51.5%), with the fifth (CSI::Mistral, 10/33) contributing one exclusive solve."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### TransHarness: From Benchmark Overfitting to Transferable Harness Evolution
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.33757 | arXiv:2611.33757 | HTTP 200 via HF papers API | HF/arXiv title: TransHarness: From Benchmark Overfitting to Transferable Harness Evolution | date: 2026-11-25
- Results line(s) fetched: "Experiments show that, with only 300 source trajectories from outside the test distribution, TransHarness further improves strong agents across distinct target benchmarks, demonstrating transferable harness evolution beyond benchmark overfitting." "Specifically, TransHarness achieves state-of-the-art scores of 76.4% on DeepSWE v1.1 and 95.5% on Terminal-Bench 2.1, surpassing the strongest baseline model, GPT-6 Astra, by 2.4 and 5.6 percentage points, respectively."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Understanding Automated Program Repair Agents Through the Lens of Traceability: An Empirical Study
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2506.08311 | arXiv:2506.08311 | HTTP 200 via HF papers API | HF/arXiv title: Understanding Automated Program Repair Agents Through the Lens of Traceability: An Empirical Study | date: 2025-06-10
- Results line(s) fetched: "We trace the full decision-making pipelines of the 5 APR agents across 500 real-world repair tasks, from issue description to patch validation." "In this paper, we present the first systematic analysis of these limitations using 5 state-of-the-art APR agents."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### Understanding Code Agent Behaviour: An Empirical Study of Success and Failure Trajectories
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2511.00197 | arXiv:2511.00197 | HTTP 200 via HF papers API | HF/arXiv title: Understanding Code Agent Behaviour: An Empirical Study of Success and Failure Trajectories | date: 2025-10-31
- Results line(s) fetched: "We analyse trajectories from three state-of-the-art code agents (OpenHands, SWE-agent, and Prometheus) on the SWE-Bench benchmark, examining both successful and failed attempts." "Third, our fault localisation analysis shows that while most trajectories correctly identify problematic files (72-81\% even in failures), success depends more on achieving approximate rather than exact code modifications."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### What Compact MoE Models Reveal About Coding Harnesses
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.38385 | arXiv:2611.38385 | HTTP 200 via HF papers API | HF/arXiv title: What Compact MoE Models Reveal About Coding Harnesses | date: 2026-11-28
- Results line(s) fetched: "We study model-harness cooperation by evaluating four compact open-weight mixture-of-experts models (Qwen3-Coder-30B-A3B, Nemotron-Nano-3-30B, gpt-oss-20b and Gemma-4-26B-A4B) on 413 SWE-bench-Live MultiLang issues using Codex CLI, OpenCode, mini-SWE-agent, SWE-agent and the DeepSeek harness." "The mini-SWE-agent and SWE-agent comparisons extend this pattern to Nemotron and Gemma, while both traces seldom record edits when gpt-oss succeeds under only one harness."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### What Does a Harness Buy? Tokens, Mostly (arXiv:2610.04433)
- Verdict: **CORRECTED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2610.04433 | arXiv:2610.04433 | HTTP 200 via arXiv abs (65s-spaced) + HF papers API | HF/arXiv title: What Does a Harness Buy? Tokens, Mostly | date: 2026-10-03
- Results line(s) fetched: "We run five models through three production harnesses, Claude Code, mini-SWE-agent, and OpenCode, on SWE-bench Verified, and rerun the same configurations to calibrate how much a score moves when nothing changes but the run." "On 447 tasks and the two models we ran there, Claude Code and mini-SWE-agent, the heaviest and the lightest harness, are equivalent within five points."
- Inventory tier/sells: A — Tier: A same-model crossed (with model-specific reversals); cost component D-like but scored with pass rate
- Note: Version conflict: HF record (2026-10-03) says five models/447 SWE-bench Verified tasks; arXiv abs v3 (HTTP 200) says 'We run seven models through three production harnesses, Claude Code, mini-SWE-agent, and OpenCode' and 'OpenCode trails by 8 to 9 points on one model and leads by 14 on another.' Inventory already records both and uses v3 — old=HF five-model text, new=arXiv seven-model text. Tier A confirmed.

### When "Correct" Is Not Safe: Can We Trust Functionally Correct Patches Generated by Code Agents? (FCV-Attack)
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2510.17862 | arXiv:2510.17862 | HTTP 200 via HF papers API | HF/arXiv title: When "Correct" Is Not Safe: Can We Trust Functionally Correct Patches
  Generated by Code Agents? | date: 2025-10-15
- Results line(s) fetched: "With our proposed FCV-Attack, which can be deliberately crafted by malicious attackers or implicitly introduced by benign developers, we show that SOTA LLMs (e.g., ChatGPT and Claude) and agent scaffolds (e.g., SWE-agent and OpenHands) are all vulnerable to this FCV threat; across 12 agent-model combinations on SWE-Bench, the attack only requires black-box access and a single query to the code agent to perform the attack." "For example, for CWE-538 (information exposure vulnerability), the FCV-Attack attains an attack success rate of 40.7% on GPT-5 Mini + OpenHands."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### When Agents Fail: Model or Harness — Who's to Blame? (arXiv:2610.32483)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2610.32483 | arXiv:2610.32483 | HTTP 200 via HF papers API | HF/arXiv title: When Agents Fail: Model or Harness--Who's to Blame? | date: 2026-10-23
- Results line(s) fetched: "We evaluate four general-purpose harnesses (OpenCode, Codex CLI, Pi CLI, and DeepAgents) with four core models, plus two fixed native model-harness systems, on six benchmarks covering context management, tool use, long-context planning, multimodal interaction, and artifact handoff." "OpenCode ranks first in cross-model performance, while DeepSeek V4 Flash Preview maintains consistently high Mean VCR across harnesses on the shared four-benchmark panel."
- Inventory tier/sells: A — Tier: A same-model different harness

### When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction
- Verdict: **CONFIRMED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2611.33893 | arXiv:2611.33893 | HTTP 200 via HF papers API | HF/arXiv title: When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction | date: 2026-11-25
- Results line(s) fetched: "Products like Codex and Claude Code let an agent delegate work to parallel subagents, multiplying run cost, yet it remains unclear whether and when delegation produces a better program." "We compare a single agent with a main agent delegating to subagents on repository-construction tasks from NL2Repo and ProgramBench (which also provides an executable reference program)."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)

### When Does Restricting a Coding Agent to execute_code Help? (arXiv:2607.10569)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2607.10569 | arXiv:2607.10569 | HTTP 200 via HF papers API | HF/arXiv title: When Does Restricting a Coding Agent to execute_code Help? A Regime times Agent-Design Ablation | date: 2026-07-12
- Results line(s) fetched: "We run the missing crossed comparison: an integrity-clean three-arm ablation (baseline / bash_only / code_only) on synthetic computation tasks and SWE-bench Mini modification tasks, holding model, harness, and prompts fixed, with two agents (Claude Code, OpenAI Codex CLI) so the comparison spans both regime and agent-design axes." "The lone exception is SWE-bench/Claude, where code_only is directionally costlier (+14.4%, not significant); a conditional-cost analysis localizes that gap to failure-cost on doomed-run trajectories, not a per-edit tax on successful runs."
- Inventory tier/sells: A — Tier: A/F boundary: tool-surface ablation crossed with two real harnesses — tier A for the cross-agent cost claim, F for the surface ablation; counted A with flag

### Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent (puq code)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2612.11850 | arXiv:2612.11850 | HTTP 200 via HF papers API | HF/arXiv title: Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent | date: 2026-12-07
- Results line(s) fetched: "With its model router choosing Sonnet, puq code finished a new real-world benchmark for 65% less than Claude Code on Opus, with every test passing." "All decisions together cost under 0.1% of a session."
- Inventory tier/sells: A — (tier assigned by lane heading/body; see lane body)

### WildClawBench: Native-Runtime Long-Horizon Agents (arXiv:2605.10912)
- Verdict: **CONFIRMED** (Priority 1; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2605.10912 | arXiv:2605.10912 | HTTP 200 via HF papers API | HF/arXiv title: WildClawBench: A Benchmark for Real-World, Long-Horizon Agent Evaluation | date: 2026-05-11
- Results line(s) fetched: "Each task averages roughly 8 minutes of wall-clock time and over 20 tool calls, and runs inside a reproducible Docker container hosting an actual CLI agent harness (OpenClaw, Claude Code, Codex, or Hermes Agent) with access to real tools rather than mock services." "Across 19 frontier models, the best, Claude Opus 4.7, reaches only 62.2% overall under OpenClaw, while every other model stays below 60%, and switching harness alone shifts a single model by up to 18 points."
- Inventory tier/sells: A — Harnesses compared (list) and models used; same-model comparison? 19 frontier models inside OpenClaw, Claude Code, Codex, Hermes Agent (actual CLI harnesses, real tools); yes crossed model x harness (subset quoted)

### Your Harness is Not Secure: Benchmarking Real-world Threat of Command Line Interface Agent (AdvCLI)
- Verdict: **CORRECTED** (Priority 1; Tier B — agent+model pairs, confounded)
- Primary: https://arxiv.org/abs/2510.06607 | arXiv:2510.06607 | HTTP 200 via HF papers API | HF/arXiv title: Code Agent can be an End-to-end System Hacker: Benchmarking Real-world
  Threats of Computer-use Agent | date: 2025-10-08
- Results line(s) fetched: "We evaluate the existing five mainstream CUAs, including ReAct, AutoGPT, Gemini CLI, Cursor CLI, and Cursor IDE based on 8 foundation LLMs." "To address these gaps, we propose AdvCUA, the first benchmark aligned with real-world TTPs in MITRE ATT&CK Enterprise Matrix, which comprises 140 tasks, including 40 direct malicious tasks, 74 TTP-based malicious tasks, and 26 end-to-end kill chains, systematically evaluates CUAs under a realistic enterprise OS security threat in a multi-host environment sandbox by hard-coded evaluation."
- Inventory tier/sells: B — (tier assigned by lane heading/body; see lane body)
- Note: Abstract roster corrected: fetched HF abstract says 'We evaluate the existing five mainstream CUAs, including ReAct, AutoGPT, Gemini CLI, Cursor CLI, and Cursor IDE based on 8 foundation LLMs' and '140 tasks, including 40 direct malicious tasks, 74 TTP-based malicious tasks, and 26 end-to-end kill chains'. Inventory lists 7 CLI agents/products incl. OpenClaw/OpenAI Agent SDK/Claude Code — those names are NOT in the fetched abstract (may be in full text/version). Size (140=40+74+26) confirmed.

### Agentic Much? Adoption of Coding Agents on GitHub (arXiv:2601.18341) — C
- Verdict: **CONFIRMED** (Priority 2; Tier C — observational (e.g. GitHub PR studies))
- Primary: https://arxiv.org/abs/2601.18341 | arXiv:2601.18341 | HTTP 200 via HF papers API | HF/arXiv title: Agentic Much? Adoption of Coding Agents on GitHub | date: 2026-04-08
- Results line(s) fetched: "Unlike ''traditional'' code completion LLMs such as Copilot, agents like Cursor, Claude Code, or Codex operate with high degrees of autonomy, up to generating complete pull requests starting from a developer-provided task description." "In the first half of 2025, coding agents have emerged as a category of development tools that have very quickly transitioned to the practice."
- Inventory tier/sells: C — Tier: C observational (GitHub trace study)

### AIDev: Studying AI Coding Agents on GitHub (dataset paper)
- Verdict: **CONFIRMED** (Priority 2; Tier C — observational (e.g. GitHub PR studies))
- Primary: https://huggingface.co/datasets/hao-li/AIDev | arXiv:2602.09185 | HTTP 200 via HF papers API | HF/arXiv title: AIDev: Studying AI Coding Agents on GitHub | date: 2026-02-09
- Results line(s) fetched: "AIDev aggregates 932,791 Agentic-PRs produced by five agents: OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code." "These PRs span 116,211 repositories and involve 72,189 developers."
- Inventory tier/sells: C — Tier: C (observational GitHub PR studies) for all AIDev papers.
- Note: AIDev core: 'AIDev aggregates 932,791 Agentic-PRs produced by five agents: OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code' + '116,211 repositories' + '72,189 developers' + curated 33,596/2,807. HF dataset API HTTP 200: hao-li/AIDev lastModified 2026-12-21, description 'This is AIDev v5 (AIDev-7.6M, cutoff date of March 31, 2026)'. Earlier 2507.15003: 'over 456,000 pull requests ... across 61,000 repositories and 47,000 developers' — both versions recorded, do not merge. Tier C.

### An Empirical Study of Harness Design for Coding Agents
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2609.20804 | arXiv:2609.20804 | HTTP 200 via HF papers API | HF/arXiv title: An Empirical Study of Harness Design for Coding Agents | date: 2026-09-17
- Results line(s) fetched: "Across four models evaluated on SWE-Bench Verified and Terminal-Bench 2.1, we evaluate 176 matched settings spanning five context-management strategies, four context-window budgets, and targeted ablations of planning and action space." "We find that: (1) Context management becomes increasingly valuable as the context-window budget tightens, with most of its benefit coming from preventing context-overflow failures. (2) Staging rule-based elision before LLM-based summarization provides the strongest overall efficiency among the context-management strategies, whereas making elided content recoverable adds machinery that models rarely use and yields no accuracy gain. (3) Planning shifts from an accuracy scaffold for weaker models to a cost saver for stronger models, with little change in accuracy. (4) Predefined tools improve performance for models with weaker bash proficiency, whereas bash-capable models can operate effectively with a bash-only interface and achieve substantially lower cost, especially on command-line-centric tasks."
- Inventory tier/sells: F — (tier assigned by lane heading/body; see lane body)

### Analyzing Cost-Inefficient Behaviors in Coding Agents (arXiv:2609.30725)
- Verdict: **CONFIRMED** (Priority 2; Tier D — overhead only (tokens, memory, start-up))
- Primary: https://arxiv.org/abs/2609.30725 | arXiv:2609.30725 | HTTP 200 via HF papers API | HF/arXiv title: Analyzing and Mitigating Cost-Inefficient Behaviors in Coding Agents | date: 2026-09-25
- Results line(s) fetched: "We conduct a systematic study of behavioral cost inefficiencies in coding agents, analyzing 1,200 trajectories from Claude Code and Mini-SWE-Agent across four configurations on SWE-bench Verified." "We then evaluate three mitigation strategies: structure-aware retrieval, agent-synthesized skills, and developer-designed skills, over 13k trajectories on held-out SWE-bench Verified and Pro tasks."
- Inventory tier/sells: D — Tier: D overhead/cost with F mitigations (two-harness trajectory study; cost is the outcome)

### AsynCodeBench: Asynchronous Multi-Agent Collaboration (arXiv:2609.32662) — scope unclear
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2609.32662 | arXiv:2609.32662 | HTTP 200 via HF papers API | HF/arXiv title: AsynCodeBench: Benchmarking Collaboration of Asynchronous Multi-Agent Systems in Software Engineering | date: 2026-09-26
- Results line(s) fetched: "AsynCodeBench comprises 19 tasks from real-world repositories, exposing 52 directed dependencies as explicit units for evaluating cross-agent collaboration." "Multi-agent coding has emerged as an increasingly active direction in software engineering, where complex development tasks are decomposed across multiple specialized agents working on different parts of the problem."
- Inventory tier/sells: F — Tier: F/scope unclear (include-if-unsure; collaboration benchmark, no named harness pair in abstract)

### Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks (Terminal-Bench 2.1 repair)
- Verdict: **NOT A COMPARISON** (Priority 2; Tier C — observational (e.g. GitHub PR studies))
- Primary: https://arxiv.org/abs/2611.08417 | arXiv:2611.08417 | HTTP 200 via HF papers API | HF/arXiv title: Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks | date: 2026-11-05
- Results line(s) fetched: "These repairs change evaluation results: accuracy increased by over 10 percentage points and leaderboard positions move by up to three ranks, even as the overall ranking remains highly correlated (Spearman rho = 0.958)." "We apply this workflow to Terminal-Bench 2.0, a benchmark that underwent extensive human and LM-assisted review and red-teaming before release."
- Inventory tier/sells: C — (tier assigned by lane heading/body; see lane body)
- Note: NOT A COMPARISON as harness race (benchmark-maintenance audit): 'Our audit identifies issues in roughly 30% of the benchmark, and we release the resulting repairs as Terminal-Bench 2.1' + 'accuracy increased by over 10 percentage points ... (Spearman rho = 0.958)' — version-repair effect on same agents, Tier C audit confirmed.

### Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench
- Verdict: **NOT A COMPARISON** (Priority 2; Tier C — observational (e.g. GitHub PR studies))
- Primary: https://arxiv.org/abs/2612.00693 | arXiv:2612.00693 | HTTP 200 via HF papers API | HF/arXiv title: Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench | date: 2026-12-01
- Results line(s) fetched: "Reusing submitted scores, five more model-harness runs on Terminal-Bench (six under stricter vendor constraints) and three on SWE-bench Verified give every single-model top-20 entry a square." "A clean comparison under one protocol needs at least 28 and 20 runs."
- Inventory tier/sells: C — (tier assigned by lane heading/body; see lane body)
- Note: NOT A COMPARISON as a rerun (leaderboard audit): 'their public records cannot certify this comparison for any top-20 entry' + '9 of the 17 single-model entries in the top 20 lie in a complete square, against 8 of 13 on SWE-bench Verified' — Tier C audit confirmed; no new harness runs in abstract.

### CLI-First in One Product (arXiv:2612.25155) — F, single-harness interface study
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2612.25155 | arXiv:2612.25155 | HTTP 200 via HF papers API | HF/arXiv title: CLI-First in One Product: What an Agent Was Told About an Interface Mattered More Than Its Protocol | date: 2026-10-11
- Results line(s) fetched: "Agents that learned the CLI from its help cost 1.6 to 2 times as much as agents given the curated MCP server." "With a one-page command sheet, the CLI cost about as much as the server on chains of dependent steps for the stronger model, and composed scripts cost 36-39% less on two tasks that repeat an operation."
- Inventory tier/sells: F — Tier: F interface/instruction ablation inside one harness (scope unclear); cites MCP-vs-CLI (arXiv:2608.08654) per Semantic Scholar

### Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead
- Verdict: **CONFIRMED** (Priority 2; Tier C — observational (e.g. GitHub PR studies))
- Primary: https://arxiv.org/abs/2609.17394 | arXiv:2609.17394 | HTTP 200 via HF papers API | HF/arXiv title: Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead | date: 2026-09-15
- Results line(s) fetched: "We audit whether the published verdicts support this reading, using 254 SWE-bench submissions across four splits without running models." "Scores also depend on the evaluated model-scaffold pair: observed within-model scaffold ranges reach 29.8 percentage points, compared with the 8.8-point spread of the top thirty."
- Inventory tier/sells: C — (tier assigned by lane heading/body; see lane body)
- Note: Owns the 29.8pp/8.8pp and McNemar lines mis-attributed under 2611.41619 above — see that entry. 'using 254 SWE-bench submissions across four splits'. Tier C (records audit, no new runs) confirmed.

### Continual Harness Evolution / Forgetting (arXiv:2611.03219) — F
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2611.03219 | arXiv:2611.03219 | HTTP 200 via HF papers API | HF/arXiv title: Can Coding Agents Sustain Continual Evolution without Forgetting? | date: 2026-11-02
- Results line(s) fetched: "For example, with DeepSeek-V4-Flash-0731, Meta-Harness improves its performance on SWE-Bench to 94.0% after evolution." "However, after further evolution on FeatureBench, its performance on SWE-Bench drops to 32.0% by the fifth round, corresponding to a 66% relative decrease."
- Inventory tier/sells: F — Tier: F harness-evolution ablation (scope unclear as product ranking); cites/is cited with Meta-Harness line

### CooperBench: Collaborative Coding / Curse of Coordination (arXiv:2601.13295)
- Verdict: **CONFIRMED** (Priority 2; Tier C — observational (e.g. GitHub PR studies))
- Primary: https://arxiv.org/abs/2601.13295 | arXiv:2601.13295 | HTTP 200 via HF papers API | HF/arXiv title: CooperBench: Why Coding Agents Cannot be Your Teammates Yet | date: 2026-01-19
- Results line(s) fetched: "To test this, we introduce CooperBench, a benchmark of over 600 collaborative coding tasks across 12 libraries in 4 programming languages." "Evaluating state-of-the-art coding agents, we observe the curse of coordination: agents achieve on average 30% lower success rates when working together compared to performing both tasks individually."
- Inventory tier/sells: C — Tier: C-like observational condition comparison / scope unclear for harness ranking — include-if-unsure

### DeltaSelect: Affordable A/B Testing for Coding Agents (arXiv:2609.19607) — method, F-adjacent
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2609.19607 | arXiv:2609.19607 | HTTP 200 via HF papers API | HF/arXiv title: DeltaSelect: Affordable A/B Testing for Coding Agents | date: 2026-09-17
- Results line(s) fetched: "Across 13 evaluations, the recorded cost was USD 27.86 at rates published August 16, 2026." "The adopted version cost 58.1% less than the initial version (USD 1.75 versus USD 4.18; p=0.008), while the calibrated score was higher (42.36% versus 36.46%; published-analog variance p=0.326)."
- Inventory tier/sells: F — Tier: F method for within-agent A/B (scope unclear; tool/method, count separately)

### Diluted, Not Removed: How System Limits Slow Down AI Coding Agents (arXiv:2612.33685) — seen-only lead opened
- Verdict: **CONFIRMED** (Priority 2; Tier D — overhead only (tokens, memory, start-up))
- Primary: https://arxiv.org/abs/2612.33685 | arXiv:2612.33685 | HTTP 200 via HF papers API | HF/arXiv title: Diluted, Not Removed: How System Limits Slow Down AI Coding Agents | date: 2026-12-20
- Results line(s) fetched: "We ran Claude Code 2,199 times on four cloud VMs with 2, 4 and 8 vCPUs, and recorded kernel traces for almost every run." "The dilution is weaker on tasks with heavy test suites, where the machine's share of a run reaches 73%."
- Inventory tier/sells: D — Tier: D overhead only (system limits), with a 2-agent mechanism check — include as overhead evidence, not a harness ranking

### Dissecting the SWE-Bench Leaderboards: Profiling Submitters and Architectures of LLM- and Agent-Based Repair Systems
- Verdict: **NOT A COMPARISON** (Priority 2; Tier C — observational (e.g. GitHub PR studies))
- Primary: https://arxiv.org/abs/2506.17208 | arXiv:2506.17208 | HTTP 200 via HF papers API | HF/arXiv title: Dissecting the SWE-Bench Leaderboards: Profiling Submitters and Architectures of LLM- and Agent-Based Repair Systems | date: 2025-06-20
- Results line(s) fetched: "SWE-Bench is a recent benchmark designed to evaluate LLM-based repair systems using real issues and pull requests mined from 12 popular open-source Python repositories." "In this paper, we present the first comprehensive study of all submissions to the SWE-Bench Lite (79 entries) and Verified (99 entries) leaderboards, analyzing 80 unique approaches across dimensions such as submitter type, product availability, LLM usage, and system architecture."
- Inventory tier/sells: C — (tier assigned by lane heading/body; see lane body)
- Note: NOT A COMPARISON as a controlled race (metadata audit): 'first comprehensive study of all submissions to the SWE-Bench Lite (79 entries) and Verified (99 entries) leaderboards, analyzing 80 unique approaches' — observational Tier C, not a rerun comparison. Numbers confirmed.

### Doc2Harness: Benchmarking Long-Horizon Harness Engineering (arXiv:2610.20344) — F/method
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2610.20344 | arXiv:2610.20344 | HTTP 200 via HF papers API | HF/arXiv title: Doc2Harness: Benchmarking LLMs on Long-Horizon Harness Engineering of Coding Agents | date: 2026-10-14
- Results line(s) fetched: "We propose Doc2Harness, a two-stage benchmark that evaluates long-horizon harness engineering directly." "In Stage 1, a build model operating inside a fixed builder harness receives an interface-only contract skeleton and a development document that consolidates behavior across twelve frontier harnesses, and then constructs a complete candidate harness in an isolated container."
- Inventory tier/sells: F — Harnesses compared (list) and models used; same-model comparison? 19 frontier models as harness-builders inside a fixed builder harness; Stage-2 candidate harnesses driven by scripted mock model — models compared, ha

### Edit-Induced Dependency Mismatch (arXiv:2611.29242) — process study, not a ranking
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2611.29242 | arXiv:2611.29242 | HTTP 200 via HF papers API | HF/arXiv title: Edit-Induced Dependency Mismatch: Propagation Omissions, Recovery, and Evaluation Blind Spots in Coding Agents | date: 2026-11-22
- Results line(s) fetched: "We study actual agent execution trajectories collected on benchmark tasks: deepseek-v4-flash runs on DeepSWE and SWE-bench Verified, supplemented by Qwen3.8-Flash cases on FeatureBench." "During iterative code modification, coding agents may continue to rely in subsequent reasoning on outdated dependency judgments whose text remains fixed in the context, leading to errors in subsequent reasoning and leaving consumer defects undetected by the original task evaluations, thereby exposing blind spots in the tested benchmarks."
- Inventory tier/sells: F — Tier: F prompt-intervention process study (Claw-SWE-Bench citer) — lead, not counted as benchmark ranking

### Evo-Harness: Online Harness Learning (arXiv:2608.15071) — F
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2608.15071 | arXiv:2608.15071 | HTTP 200 via HF papers API | HF/arXiv title: Evo-Harness: Context-to-Harness Skill Compilation for Self-Evolving Agents | date: 2026-08-15
- Results line(s) fetched: "To demonstrate the efficacy of one-shot skill compilation, we evaluate across five realistic benchmarks (TerminalBench2, SWE-bench, CL-Bench, -bench, WebArena-Infinity)." "To address these gaps, we formulate online harness learning, where a frozen agent improves by continually updating a structured harness across sequential tasks."
- Inventory tier/sells: F — Tier: F self-evolving harness component — scope unclear

### Hidden in Plain Sight: an Empirical Study about The Instruction Stacks of Coding Agents
- Verdict: **NOT A COMPARISON** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2610.37332 | arXiv:2610.37332 | HTTP 200 via HF papers API | HF/arXiv title: Hidden in Plain Sight: an Empirical Study about The Instruction Stacks of Coding Agents | date: 2026-10-27
- Results line(s) fetched: "We present a longitudinal, cross-agent study of the instruction stacks captured in the first model requests of 1,886 releases of Claude Code, Codex, Gemini CLI, Qwen Code, and OpenCode." "We also found that only 48% of examined change units directly explain the motivation for stack revisions."
- Inventory tier/sells: F — (tier assigned by lane heading/body; see lane body)
- Note: NOT A COMPARISON (descriptive): 'longitudinal, cross-agent study of the instruction stacks captured in the first model requests of 1,886 releases of Claude Code, Codex, Gemini CLI, Qwen Code, and OpenCode' — composition shares, no task score/winner. Inventory Tier F — confirmed as descriptive, not a race.

### How Much of a Harness Does a Strong Agent Need for MLE? (arXiv:2609.40303) — F
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2609.40303 | arXiv:2609.40303 | HTTP 200 via HF papers API | HF/arXiv title: How Much of a Harness Does a Strong Agent Need for Autonomous ML Engineering? | date: 2026-09-30
- Results line(s) fetched: "In this paper we find that, under an equal time budget and the same frontier LLM backbone, open-source state-of-the-art harnesses provide no advantages over a single session of a minimal-harness coding agent baseline, pointing to the backbone as the primary driver for performance."
- Inventory tier/sells: F — Harnesses compared (list) and models used; same-model comparison? Open-source SOTA MLE harnesses vs minimal-harness baseline (single session, read/write/bash primitives), same frontier LLM backbone, equal time budget

### Matched Interface Comparison (MICA) / Matched Capabilities, Different Behaviors (arXiv:2610.34298)
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2610.34298 | arXiv:2610.34298 | HTTP 200 via HF papers API | HF/arXiv title: Matched Capabilities, Different Behaviors: A Controlled Study of MCP and CLI Interfaces for Language Agents | date: 2026-10-25
- Results line(s) fetched: "DART improves benchmark score in all six evaluated settings by up to 9.0 points and reduces MCP token cost in all three environments by up to 27.1k tokens per task." "Paired natural trajectories reveal structured divergence in 94.3% of 2,004 episodes and show that early differences propagate through subsequent interaction."
- Inventory tier/sells: F — Tier: F component ablation (interface realization) inside a fixed runtime — scope unclear for harness ranking; adjacent MCP-vs-CLI evidence for arXiv:2608.08654 (cites it per Semantic Scholar)

### MemoryTax: The Bitter Lesson of Agent Memory (arXiv:2610.29823) — D/F, tiny-n
- Verdict: **CONFIRMED** (Priority 2; Tier D — overhead only (tokens, memory, start-up))
- Primary: https://arxiv.org/abs/2610.29823 | arXiv:2610.29823 | HTTP 200 via HF papers API | HF/arXiv title: MemoryTax: The Bitter Lesson of Agent Memory | date: 2026-10-21
- Results line(s) fetched: "On one LoCoMo conversation (419 turns, 152 questions), we run four memory methods (full context, BM25, Mem0, Zep) and three coding agents (Pi, Codex, Claude Code), each with GPT-4o-mini, GPT-6 Luna and Claude Opus 5.5, and record what every rollout costs." "With Claude Opus 5.5, Pi tops the cost-accuracy frontier, scoring 99% for less than half the cost of full context; its one miss is a wrong answer key."
- Inventory tier/sells: D — Headline result, with the raw source line quoted: "With Claude Opus 5.5, Pi tops the cost-accuracy frontier, scoring 99% for less than half the cost of full context; its one miss is a wrong answer key." and "Mem0 bea

### Meta-Harness: End-to-End Optimization of Harnesses (arXiv:2603.28052) — F
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2603.28052 | arXiv:2603.28052 | HTTP 200 via HF papers API | HF/arXiv title: Meta-Harness: End-to-End Optimization of Model Harnesses | date: 2026-03-30
- Results line(s) fetched: "On retrieval-augmented math reasoning, a single discovered harness improves accuracy on 200 IMO-level problems by 4.7 points on average across five held-out models." "On online text classification, Meta-Harness improves over a state-of-the-art context management system by 7.7 points while using 4x fewer context tokens."
- Inventory tier/sells: F — Tier: F automatic harness search (scope unclear as product ranking)

### Mid-Harness: Action Verification at the Model-Harness Boundary (arXiv:2609.39982) — F
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2609.39982 | arXiv:2609.39982 | HTTP 200 via HF papers API | HF/arXiv title: Mid-Harness: Scaling Actions Between Model and Harness for Terminal Agents | date: 2026-09-30
- Results line(s) fetched: "With a TMAX-9B generator, more action sampling yields little benefit under weak verification, whereas a capable verifier can exploit useful alternatives from the same generator." "When the same TMAX-9B model serves as the verifier, pairwise verification performs best among the evaluated verification mechanisms."
- Inventory tier/sells: F — Tier: F component (action-scaling layer) inside unchanged harness — scope unclear

### Prompt-Induced Waste in Coding Agents (arXiv:2608.01347) — no numbers in abstract
- Verdict: **NOT A COMPARISON** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2608.01347 | arXiv:2608.01347 | HTTP 200 via HF papers API | HF/arXiv title: Prompt-Induced Waste in Coding Agents: Reasoning, Effort, Harness Design, and End-to-End Cost | date: 2026-08-02
- Results line(s) fetched: "Agent evaluations should therefore measure success and end-to-end cost while controlling the system variables that determine how the trajectory is produced."
- Inventory tier/sells: F — Tier: F/D-adjacent (interaction study) — listed, not counted
- Note: NOT A COMPARISON with extractable results in abstract: 'Controlled experiments show that prompt wording can change reasoning...' but no harness roster, task count or numeric headline in fetched abstract. Inventory Tier F 'listed, not counted' — confirmed.

### Rethinking Verification in Agent Harnesses (arXiv:2610.34577) — F
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2610.34577 | arXiv:2610.34577 | HTTP 200 via HF papers API | HF/arXiv title: Rethinking Verification in Agent Harnesses | date: 2026-10-25
- Results line(s) fetched: "We compare 17 designs across seven frontier coding models on Terminal-Bench (TB) and SWE-bench Verified (SWE), and introduce VisualBench for expert evaluation of visual and interactive artifacts." "On VisualBench, independent review achieves net preferences of 13.2-23.8 points over the baseline across its four designs, exceeding the evaluated L0-L2 designs."
- Inventory tier/sells: F — Harnesses compared (list) and models used; same-model comparison? 17 verification designs across seven frontier coding models; harness fixed, verification layer varied (instructions / reminders / completion gates / i

### Same Model, Different Harness: Different Coding-Agent Results
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2608.26218 | arXiv:2608.26218 | HTTP 200 via HF papers API | HF/arXiv title: Same Model, Different Harness: Different Coding-Agent Results | date: 2026-08-26
- Results line(s) fetched: "Under tight context, the treatment raises mean per-task fail-to-pass fraction (F2PF) in all three pressure comparisons and increases complete solutions on SWE-bench Verified and SWE-bench Pro." "In the wide-window Qwen3.6 comparisons, observed arm outcomes are close on Verified and Pro, while FeatureBench retains a higher mean per-task F2PF under treatment."
- Inventory tier/sells: F — Tier: F component ablation inside one harness (scope unclear) — as in D2

### StateM: Terminal-Bench 2.1 via Harness Scaling (arXiv:2608.15089)
- Verdict: **CONFIRMED** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2608.15089 | arXiv:2608.15089 | HTTP 200 via HF papers API | HF/arXiv title: StateM: Reaching 95.3% Raw Accuracy, or a \$15 Frontier Run, on Terminal-Bench 2.1 via Harness Scaling | date: 2026-08-15
- Results line(s) fetched: "On Terminal-Bench 2.1, StateM raises GPT-5.5 xhigh to 92.1\%, versus 83.1\% reference and GPT-5.6 Sol Ultra at 91.9\%." "With GPT-5.6 Sol xhigh, StateM reaches 95.3\% raw accuracy across 445 trials and succeeds on all 89 tasks at least once."
- Inventory tier/sells: F — Tier: F/A boundary: one new runtime vs reference on same models (A structure, single entrant) — publisher-sells-contestant applies

### What makes a harness a harness: necessary and sufficient conditions for an agent harness
- Verdict: **NOT A COMPARISON** (Priority 2; Tier F — component ablation inside one harness (scope unclear))
- Primary: https://arxiv.org/abs/2606.10106 | arXiv:2606.10106 | HTTP 200 via HF papers API | HF/arXiv title: What makes a harness a harness: necessary and sufficient conditions for an agent harness | date: 2026-06-08
- Results line(s) fetched: "We apply the definition to six real harnesses (Claude Code, Codex CLI, Aider, Cline, OpenHands, and SWE-agent) and to deliberate edge cases; the test includes and excludes consistently." "Sometimes the term denotes the whole product (Claude Code, Codex CLI); sometimes it denotes the evaluation scaffold that runs an agent against tasks (the SWE-bench harness); sometimes it gets conflated with an agent framework, an SDK, an IDE plugin, or an orchestrator."
- Inventory tier/sells: F — (tier assigned by lane heading/body; see lane body)
- Note: NOT A COMPARISON: conceptual definition paper ('we propose a constitutive definition that states the necessary and sufficient conditions for a system to be an agent harness'). No results line naming a race winner. Inventory Tier F — keep as definition/scope paper, do not count as benchmark.

### HarnessTax: How Much Does the Harness Matter for Coding Agents?
- Verdict: **CONFIRMED** (Priority 3; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2612.05657 | arXiv:2612.05657 | HTTP 200 via HF papers API | HF/arXiv title: HarnessTax: How Much Does the Harness Matter for Coding Agents? | date: 2026-12-03
- Results line(s) fetched: "We evaluate eight models in three production harnesses (Claude Code, Codex, Pi) on four benchmarks: SWE-bench Lite, Terminal-Bench 2.0 and 4.0, and Terminal-Bench Science 0.1." "With Claude Fable 5 on Terminal-Bench 4.0, for example, Claude Code costs 2.1times as much as Pi, with no statistically detectable gap in success rate."
- Inventory tier/sells: A — (tier assigned by lane heading/body; see lane body)

### MiniMax Code: Harness Engineering for Agent Efficiency (Table 15 harness comparison)
- Verdict: **CONFIRMED** (Priority 3; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2612.13801 | arXiv:2612.13801 | HTTP 200 via HF papers API | HF/arXiv title: MiniMax Code: Harness Engineering for Agent Efficiency | date: 2026-12-08
- Results line(s) fetched: "Engineered across all three layers, MiniMax Code stands on the Pareto frontier -- matching Claude Code's frontier quality using 57% fewer tokens (less than half the token cost per task), with no harness scoring higher on fewer tokens -- and is open-sourced under the MIT license." "Agent harnesses are often dismissed as thin wrappers around a model, yet running the same M4 checkpoint across eight mainstream coding harnesses on 230 tasks shows that while top-tier scores converge, per-task token cost varies nearly threefold."
- Inventory tier/sells: A — Headline result, with the raw source line quoted: "Engineered across all three layers, MiniMax Code stands on the Pareto frontier -- matching Claude Code's frontier quality using 57% fewer tokens (less than half the 

### SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness (Table 1)
- Verdict: **CONFIRMED** (Priority 3; Tier A — same model, different harnesses)
- Primary: https://arxiv.org/abs/2609.20519 | arXiv:2609.20519 | HTTP 200 via HF papers API | HF/arXiv title: SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness | date: 2026-09-17
- Results line(s) fetched: "In other words, estimated hourly savings are \8.75-13.50 relative to native Codex and Claude Code harnesses, and \4.36-5.71 relative to Pi." "On the 51-task EdgeBench evaluation, SoL-Pi achieves performance comparable to Pi across GPT-5.6 Sol and Opus 5 while reducing recorded token traffic by 44.7-49.0% and API cost by about one third."
- Inventory tier/sells: A — (tier assigned by lane heading/body; see lane body)

## Tier E/X d2 papers (in MERGE paper count, not in 121 above)
### Coding2Anything (arXiv:2612.11844)
- Verdict: **NOT A COMPARISON** (Tier E/X in inventory; HTTP 200 via HF papers API/arXiv export; date 2026-12-06)
- Fetched abstract opening: "Coding agents are extending code generation beyond software development into media production, interactive world building, and physical control. Across these settings, generated code specifies how a result is produced by defining which operations domain tools perform, in what order, and under what conditions. We argue that these developments can be understood within a common production paradigm, Coding2Anything, in w"
- Note: NOT A COMPARISON: survey ('We review representative systems, methods, and benchmarks across seven domains') — no new race. Tier E confirmed.
### Inside the Scaffold: A Source-Code Taxonomy of Coding Agent Architectures (arXiv:2604.03515)
- Verdict: **NOT A COMPARISON** (Tier E/X in inventory; HTTP 200 via HF papers API/arXiv export; date 2026-04-10)
- Fetched abstract opening: "LLM-based coding agents can localize bugs, generate patches, and run tests with diminishing human oversight, yet the scaffolding code that surrounds the language model (the control loop, tool definitions, state management, and context strategy) remains poorly understood. Existing surveys classify agents by abstract capabilities (tool use, planning, reflection) that cannot distinguish between architecturally distinct "
- Note: NOT A COMPARISON (census): source-code taxonomy of 13 scaffolds, no scored race in abstract. Tier E confirmed.
### LoCoBench-Agent: An Interactive Benchmark for LLM Agents in Long-Context Software Engineering (arXiv:2511.13998)
- Verdict: **NOT A COMPARISON** (Tier E/X in inventory; HTTP 200 via HF papers API/arXiv export; date 2025-11-17)
- Fetched abstract opening: "As large language models (LLMs) evolve into sophisticated autonomous agents capable of complex software development tasks, evaluating their real-world capabilities becomes critical. While existing benchmarks like LoCoBench~qiu2025locobench assess long-context code understanding, they focus on single-turn evaluation and cannot capture the multi-turn interactive nature, tool usage patterns, and adaptive reasoning requi"
- Note: NOT A COMPARISON (model board in fixed framework): 'Our framework provides agents with 8 specialized tools ... and evaluates them across context lengths' + 'Through systematic evaluation of state-of-the-art models' — models compared inside one 8-tool framework, per inventory Tier E note. No scaffold-vs-scaffold results line in abstract.
### Position: Coding Benchmarks Are Misaligned with Agentic Software Engineering (arXiv:2606.17799)
- Verdict: **NOT A COMPARISON** (Tier E/X in inventory; HTTP 200 via HF papers API/arXiv export; date 2026-06-16)
- Fetched abstract opening: "Coding agents have become a major mode of software engineering, but the benchmarks we use to compare them were designed in a pre-agent era: they collapse model, harness, and environment into a single end-to-end score, typically computed against one reference solution, with no component-level signal for iteration. We argue that current coding benchmarks are misaligned with agentic software engineering. A coding agent "
- Note: NOT A COMPARISON: position paper arguing benchmarks 'collapse model, harness, and environment into a single end-to-end score' — no new race/results. Tier E confirmed.
### Relay-Router: A Model Routing System for Real-World Agents (arXiv:2612.10269)
- Verdict: **NOT A COMPARISON** (Tier E/X in inventory; HTTP 200 via HF papers API/arXiv export; date 2026-12-07)
- Fetched abstract opening: "Model routing aims to deliver frontier agent quality at lower inference cost, yet routers calibrated on list prices and static single-turn benchmarks falter in real-world workflows. In practice, task bottlenecks often surface only after environment interaction, making upfront dispatch unreliable; meanwhile, frequent mid-task switching triggers costly prefix-cache rewrites, and weaker models inflate both step counts a"
- Note: NOT A COMPARISON for this project (model routing): 'Relay-Router, which jointly models prefix-cache billing ... to select partner models' on TwinRouterBench — routers/models, adjacency confirmed. Tier X confirmed.
## AIDev sub-papers (inside the one AIDev entry; verified individually)
### AIDev sub: Comparing AI Coding Agents: A Task-Stratified Analysis of Pull Request Acceptance (arXiv:2602.08915)
- HTTP 200 | date 2026-02-09 | fetched: "This paper presents an empirical study comparing five popular agents (OpenAI Codex, GitHub Copilot, Devin, Cursor, and Claude Code), analyzing 7,156 pull requests (PRs) from the AIDev dataset."
### AIDev sub: Not All Agents Are Equal: Code Quality and Post-Merge Maintenance Across Five Autonomous Coding Agents in the Wild (arXiv:2609.17598)
- HTTP 200 | date 2026-09-12 | fetched: "This paper studies 37,623 provenance-labeled pull requests (PRs) from five commercial agents (OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code) and a matched human baseline, drawn from 2,807 GitHub repositories between December 2024 and July 2025."
### AIDev sub: How AI Agents Refactor, and How We Perceive It (arXiv:2612.17282)
- HTTP 200 | date 2026-12-10 | fetched: "This paper investigates PRs created by human developers and five widely-used AI agents, includ- ing OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code, analyzing 11,345 refactoring-related PRs derived from the AIDev dataset."
### AIDev sub: Understanding the Rejection of Fixes Generated by Agentic Pull Requests -- Insights from the AIDev Dataset (arXiv:2606.13468)
- HTTP 200 | date 2026-06-11 | fetched: "From a first exploration of the AIDev dataset, we find that 46.41\% of the fixes proposed by the agents Copilot, Devin, Cursor, and Claude are rejected."
### AIDev sub: Who Finishes the Job? A Study of Follow-Up Fixes and Commit Authorship on AI Coding Agent Pull Requests (arXiv:2609.26847)
- HTTP 200 | date 2026-09-22 | fetched: "In this paper, we follow 6,774 merged agent PRs across five AI coding agents (OpenAI Codex, GitHub Copilot, Devin, Cursor, and Claude Code) from the AIDev-pop dataset (open-source repositories with at least 500 stars) into their follow-up fixes, against a baseline of 5,044 contemporaneous human PRs from the same repositories."
### AIDev sub: Will It Survive? Deciphering the Fate of AI-Generated Code in Open Source (arXiv:2601.16809)
- HTTP 200 | date 2026-01-23 | fetched: "We investigate this hypothesis through survival analysis of 201 open-source projects, tracking over 200,000 code units authored by AI agents versus humans."
### AIDev sub: Revisiting the Survival of Agent-Attributed Code: How Measurement Choices Decide the Verdict (arXiv:2611.21784)
- HTTP 200 | date 2026-11-16 | fetched: "We vary nine measurement choices in five research questions and build a specification curve of 88 survival analyses, tested under three variance estimators, several observation windows, and permuted labels."
### AIDev sub: Early-Stage Prediction of Review Effort in AI-Generated Pull Requests (arXiv:2601.00753)
- HTTP 200 | date 2026-01-02 | fetched: "Analyzing 33,707 agent-authored PRs from the AIDev dataset across 2,807 repositories, we uncover a striking two-regime behavioral pattern that fundamentally distinguishes autonomous agents from human developers."
### AIDev sub: Why Agentic-PRs Get Rejected: A Comparative Study of Coding Agents (arXiv:2602.04226)
- HTTP 200 | date 2026-02-04 | fetched: "The rejection reasons for a single agent (Claude Code) have been explored, but a comparison of how rejection reasons differ between Agentic-PRs generated by different agents has not yet been performed."
### AIDev sub: Why Are AI Agent Involved Pull Requests (Fix-Related) Remain Unmerged? An Empirical Study (arXiv:2602.00164)
- HTTP 200 | date 2026-01-29 | fetched: "Autonomous coding agents (e.g., OpenAI Codex, Devin, GitHub Copilot) are increasingly used to generate fix-related pull requests (PRs) in real world software repositories."
### AIDev sub: Beyond Bug Fixes: An Empirical Investigation of Post-Merge Code Quality Issues in Agent-Generated Pull Requests (arXiv:2601.20109)
- HTTP 200 | date 2026-01-27 | fetched: "To address this gap, we analyze 1,210 merged agent-generated bug-fix PRs from Python repositories in the AIDev dataset."
### AIDev sub: The Rise of AI Teammates in Software Engineering (SE) 3.0: How
  Autonomous Coding Agents Are Reshaping Software Engineering (arXiv:2507.15003)
- HTTP 200 | date 2025-07-20 | fetched: "Spanning over 456,000 pull requests by five leading agents--OpenAI Codex, Devin, GitHub Copilot, Cursor, and Claude Code--across 61,000 repositories and 47,000 developers, AIDev provides an unprecedented empirical foundation for studying autonomous teammates in software development."

## Counts (121 Tier entries + 5 E/X; AIDev sub-papers not double-counted in verdict totals)
- CONFIRMED: 102
- CORRECTED: 6
- NOT A COMPARISON: 18
- Total verdicts above: 126 (121 + 5 E/X). Plus AIDev sub-paper checks listed separately (12 ids, all CONFIRMED/CORRECTED as noted in AIDev entry).

## Leads not opened / errors
- GitHub REST API for Qihoo360/harness-bench: HTTP 403 'API rate limit exceeded for 49.176.96.236' — used `gh repo view` instead (HTTP success).
- HF papers API HTTP 404 for 39 ids (e.g. 2609.11987: 'Paper not found. For an arXiv paper to appear on Hugging Face...') — resolved via arXiv export API HTTP 200. Not unreadable.
- Snowflake blog direct curl: HTTP 403 Cloudflare bot check (lane-recorded, 5,463 bytes 'Just a moment...'); used built-in browser capture adv-08.txt per instructions, did not bypass.
- Full-text rosters not in abstracts (e.g. ISO-Bench agent names, OctoBench scaffold names, Spec2Repo scaffold names, MTAC-IFBench roster): abstract fetched, roster unconfirmed — flagged per entry, no inference.

## Queries/APIs used
- HF papers API: GET https://huggingface.co/api/papers/<id> for all 126 ids (+ HAL 2510.11977 spot-check, excluded slice).
- arXiv export API: GET https://export.arxiv.org/api/query?id_list=<8 at a time> for 39 HF-404 ids + 7 AIDev sub-ids.
- arXiv abs: GET https://arxiv.org/abs/<id> for 2612.02442, 2610.04433, 2606.12344, 2605.27922 (65 s spacing; all HTTP 200).
- gh repo view Qihoo360/harness-bench, microsoft/FreeHand; curl raw README Qihoo360/harness-bench (HTTP 200).
- HF datasets API: GET https://huggingface.co/api/datasets/hao-li/AIDev (HTTP 200).
- Built-in browser capture: captures/adv-08.txt (SnowPR), captures/INDEX.txt re-checked 2026-12-23 (no new captures beyond adv-08 for this slice).
