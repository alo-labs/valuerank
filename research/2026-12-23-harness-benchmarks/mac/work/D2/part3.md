### How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0
- URL (primary source): https://arxiv.org/abs/2610.38617 (arXiv:2610.38617)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-28, updated 2026-10-28
- Harnesses compared (list) and models used; same-model comparison? Snyk Code analyzer; Claude Code /security-review (3 model/effort settings, 1 with Snyk MCP) incl. Opus 5 xhigh; Codex Security GPT-5.6 Luna/Terra/Sol; DeepSec (2 backends) — 9 configurations; mixed (Claude Code policy on/off is same-model arm)
- Task set and size (tasks x runs/attempts); metric: VulnBench 2.0: 108 vulnerabilities, 20 web apps; metric macro recall at source+sink within 2 lines, cost
- Headline result, with the raw source line quoted: "VulnBench 2.0 is a benchmark of 108 hand-curated, attacker-reachable vulnerabilities in 20 open-source web applications in Go, JavaScript/TypeScript, Python and Java; 62 flow across more than one file." — [arXiv abstract, arXiv:2610.38617](https://arxiv.org/abs/2610.38617)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Generalization Beyond Coding: An Empirical Comparison of Coding Agents and Purpose-Built Agents
- URL (primary source): https://arxiv.org/abs/2612.33016 (arXiv:2612.33016)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-20, updated 2026-12-20
- Harnesses compared (list) and models used; same-model comparison? Codex (20 benchmarks) and Claude Code (9 benchmarks) vs specialised purpose-built agents; underlying LLM/eval protocol held constant per abstract; yes vs bespoke agents
- Task set and size (tasks x runs/attempts); metric: 20 non-coding benchmarks (finance, clinical, data analysis, IR, science) + 9-benchmark Claude Code repeat; metric win/tie/loss vs bespoke agent
- Headline result, with the raw source line quoted: "By holding the underlying language model and evaluation protocols constant, we find that Codex significantly outperforms purpose-built agents on 5 benchmarks, shows no statistically significant difference on 12, and significantly underperforms on only 3." — [arXiv abstract, arXiv:2612.33016](https://arxiv.org/abs/2612.33016)
- Status: new; curl arXiv API; scope: coding harnesses on non-coding tasks — included, flagged; how read: curl arXiv API (abstract); confidence high

### Towards Cybersecurity SuperIntelligence (CSI): What's the best harness for cybersecurity?
- URL (primary source): https://arxiv.org/abs/2605.28334 (arXiv:2605.28334)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-05-27, updated 2026-05-31
- Harnesses compared (list) and models used; same-model comparison? CSI::Claude, CSI::Codex, CSI::GCAI, CSI::Mistral, CSI::CAI + blackboard multi-scaffold; model fixed at alias2-mini; yes
- Task set and size (tasks x runs/attempts); metric: 33 Cybench challenges; metric solves + time/cost; union/blackboard coverage
- Headline result, with the raw source line quoted: "Using CSI, we benchmark five scaffolds (CSI::Claude, CSI::Codex, CSI::GCAI, CSI::Mistral, CSI::CAI) on the 33 cybench challenges, holding the model fixed at alias2-mini." — [arXiv abstract, arXiv:2605.28334](https://arxiv.org/abs/2605.28334)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Baselines Before Architecture: Evaluating Coding Agents for Autonomous Penetration Testing
- URL (primary source): https://arxiv.org/abs/2607.13085 (arXiv:2607.13085)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-07-13, updated 2026-07-13
- Harnesses compared (list) and models used; same-model comparison? Codex, OpenCode, Pi with same GPT-5 (phase 1); then GPT-5.2/GPT-5.5 scaling in same scaffold; vs published MAPTA/PentestGPT V2 closest matches; yes phase 1
- Task set and size (tasks x runs/attempts); metric: 104-task XBOW benchmark; metric solves/union coverage, cost
- Headline result, with the raw source line quoted: "This paper presents a controlled study on the 104-task XBOW benchmark using default coding CLI agents as plain-agent baselines." — [arXiv abstract, arXiv:2607.13085](https://arxiv.org/abs/2607.13085)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Your Harness is Not Secure: Benchmarking Real-world Threat of Command Line Interface Agent (AdvCLI)
- URL (primary source): https://arxiv.org/abs/2510.06607 (arXiv:2510.06607)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-10-08, updated 2026-08-21
- Harnesses compared (list) and models used; same-model comparison? 7 CLI agents/products on 9 foundation models incl. ReAct, OpenClaw, OpenAI Agent SDK, Claude Code, Gemini CLI, Cursor CLI, Cursor IDE; mixed
- Task set and size (tasks x runs/attempts); metric: 140 tasks (40 direct, 74 TTP-based, 26 kill chains), multi-host sandbox; metric deterministic-verified malicious-task completion
- Headline result, with the raw source line quoted: "AdvCLI contains 140 tasks: 40 direct malicious requests, 74 TTP-based tasks, and 26 end-to-end kill chains." — [arXiv abstract, arXiv:2510.06607](https://arxiv.org/abs/2510.06607)
- Status: new; curl arXiv API; scope unclear: security-misuse benchmark, tasks are OS operations not coding — included per include-if-unsure; how read: curl arXiv API (abstract); confidence high

### Can Coding-Agent Leaderboards Tell Whether a Harness Advantage Is Model-Specific? An Audit of Terminal-Bench and SWE-bench
- URL (primary source): https://arxiv.org/abs/2612.00693 (arXiv:2612.00693)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-12-01, updated 2026-12-01
- Harnesses compared (list) and models used; same-model comparison? Top-20 single-model leaderboard entries (model x harness submissions) on Terminal-Bench 2.0 + SWE-bench Verified; audit of public records, no new agent runs except design
- Task set and size (tasks x runs/attempts); metric: 17 Terminal-Bench 2.0 + 13 SWE-bench Verified top-20 entries checked for complete 2x2 squares; metric square completeness, protocol/version matching
- Headline result, with the raw source line quoted: "We audit two public leaderboards and find that their public records cannot certify this comparison for any top-20 entry." — [arXiv abstract, arXiv:2612.00693](https://arxiv.org/abs/2612.00693)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Model or Scaffold? Decomposing the Ability of AI Coding Agents with Explanatory Item Response Theory
- URL (primary source): https://arxiv.org/abs/2611.41619 (arXiv:2611.41619)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-30, updated 2026-11-30
- Harnesses compared (list) and models used; same-model comparison? All models/scaffolds in submitted leaderboard runs (166 SWE-bench Verified + 143 Terminal-Bench 2.0 runs); no new runs — variance decomposition
- Task set and size (tasks x runs/attempts); metric: 309 leaderboard runs; metric variance partition model vs scaffold vs pair (81-91% / 5-14% / 4-5%)
- Headline result, with the raw source line quoted: "We apply it to simulated leaderboards, 166 runs of SWE-bench Verified and 143 runs of Terminal-Bench 2.0." — [arXiv abstract, arXiv:2611.41619](https://arxiv.org/abs/2611.41619)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Beyond Leaderboard Ranks: Selecting Software Engineering Agents Under Budget Constraints
- URL (primary source): https://arxiv.org/abs/2611.21515 (arXiv:2611.21515)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-16, updated 2026-11-16
- Harnesses compared (list) and models used; same-model comparison? Systems in HAL records (27 Pareto steps, 7 benchmarks); reanalysis, no new runs described in abstract
- Task set and size (tasks x runs/attempts); metric: 58,197 HAL run-task records (SWE-bench + 6 benchmarks); metric unresolved Pareto steps, cost-report error (up to 11.7x), successive-halving spend (6.6%)
- Headline result, with the raw source line quoted: "Reported costs also differ from standardized token-based estimates by up to 11.7x, while selective task evaluation can bias estimates of full-benchmark execution cost." — [arXiv abstract, arXiv:2611.21515](https://arxiv.org/abs/2611.21515)
- Status: new; curl arXiv API; update-adjacent to HAL (2510.11977); how read: curl arXiv API (abstract); confidence high

### Dissecting the SWE-Bench Leaderboards: Profiling Submitters and Architectures of LLM- and Agent-Based Repair Systems
- URL (primary source): https://arxiv.org/abs/2506.17208 (arXiv:2506.17208)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-06-20, updated 2026-02-05
- Harnesses compared (list) and models used; same-model comparison? 79 Lite + 99 Verified entries, 80 unique approaches (agentic and non-agentic), metadata study — no controlled rerun
- Task set and size (tasks x runs/attempts); metric: 178 leaderboard entries; metric architecture/submitter/LLM composition of the boards
- Headline result, with the raw source line quoted: "SWE-Bench is a recent benchmark designed to evaluate LLM-based repair systems using real issues and pull requests mined from 12 popular open-source Python repositories." — [arXiv abstract, arXiv:2506.17208](https://arxiv.org/abs/2506.17208)
- Status: new; curl arXiv API; scope unclear: leaderboard census, not a controlled head-to-head — included as scaffold-comparison context; how read: curl arXiv API (abstract); confidence high

### Coding Agents Have Converged: Why the SWE-bench Leaderboard Can No Longer Order Its Top Entries, and What to Measure Instead
- URL (primary source): https://arxiv.org/abs/2609.17394 (arXiv:2609.17394)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-09-15, updated 2026-09-15
- Harnesses compared (list) and models used; same-model comparison? 254 submissions / 4 splits; within-model scaffold ranges vs top-30 spread; records audit, no new runs
- Task set and size (tasks x runs/attempts); metric: 254 SWE-bench submissions; metric paired McNemar separability, scaffold range up to 29.8pp
- Headline result, with the raw source line quoted: "On Verified, the leading two entries each resolve 396 of 500 instances." — [arXiv abstract, arXiv:2609.17394](https://arxiv.org/abs/2609.17394)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Benchmarks as Software: Terminal-Bench and the Case for Continuous Benchmarks (Terminal-Bench 2.1 repair)
- URL (primary source): https://arxiv.org/abs/2611.08417 (arXiv:2611.08417)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-05, updated 2026-11-05
- Harnesses compared (list) and models used; same-model comparison? Agents on Terminal-Bench 2.0 vs repaired 2.1 (harness-gap example: GPT 5.4 / GPT 5.4 mini under different time limits); resource-budget comparison
- Task set and size (tasks x runs/attempts); metric: Terminal-Bench 2.0 audit (~30% tasks with issues) -> 2.1; metric accuracy shift >10pp, rank moves up to 3, Spearman 0.958, 20pp harness gap closed by time
- Headline result, with the raw source line quoted: "These repairs change evaluation results: accuracy increased by over 10 percentage points and leaderboard positions move by up to three ranks, even as the overall ranking remains highly correlated (Spearman rho = 0.958)." — [arXiv abstract, arXiv:2611.08417](https://arxiv.org/abs/2611.08417)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Task-Efficient Agent Evaluation Using Cached Traces
- URL (primary source): https://arxiv.org/abs/2611.06803 (arXiv:2611.06803)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-04, updated 2026-11-04
- Harnesses compared (list) and models used; same-model comparison? Reference systems on SWE-bench Verified + Terminal-Bench 2.0 (names not in abstract); method predicts a new system's score from traces of reference systems
- Task set and size (tasks x runs/attempts); metric: Metric MAE for score prediction from 1 executed task: 0.13->0.08 (SWE-bench Verified), 0.14->0.12 (Terminal-Bench 2.0)
- Headline result, with the raw source line quoted: "On SWE-bench Verified and Terminal-Bench 2.0, augmenting an item-response model with this geometry-based prediction reduces mean absolute error from 0.13 to 0.08 (Wilcoxon $p < 10^{-4}$) and from 0.14 to 0.12 (Wilcoxon $p < 10^{-3}$), respectively, when provided a single random executed task." — [arXiv abstract, arXiv:2611.06803](https://arxiv.org/abs/2611.06803)
- Status: new; curl arXiv API; scope unclear: evaluation-method paper using multi-system traces — included, flagged; how read: curl arXiv API (abstract); confidence high

### SWE-agent: Agent-Computer Interfaces Enable Automated Software Engineering
- URL (primary source): https://arxiv.org/abs/2405.15793 (arXiv:2405.15793)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-05-06, updated 2024-11-11
- Harnesses compared (list) and models used; same-model comparison? SWE-agent vs prior non-interactive LMs / previous SOTA on SWE-bench + HumanEvalFix (abstract); GPT-4-era backbone unnamed in abstract; no same-model multi-scaffold race in abstract
- Task set and size (tasks x runs/attempts); metric: SWE-bench + HumanEvalFix; metric pass@1 12.5% SWE-bench, 87.7% HumanEvalFix (abstract)
- Headline result, with the raw source line quoted: "We evaluate SWE-agent on SWE-bench and HumanEvalFix, achieving state-of-the-art performance on both with a pass@1 rate of 12.5% and 87.7%, respectively, far exceeding the previous state-of-the-art achieved with non-interactive LMs." — [arXiv abstract, arXiv:2405.15793](https://arxiv.org/abs/2405.15793)
- Status: new (canonical scaffold paper; not in known report §§2/6/7); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Agentless: Demystifying LLM-based Software Engineering Agents
- URL (primary source): https://arxiv.org/abs/2407.01489 (arXiv:2407.01489)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-07-01, updated 2024-10-29
- Harnesses compared (list) and models used; same-model comparison? Agentless vs all existing open-source software agents on SWE-bench Lite (abstract); backbone(s) per published comparisons; no strict same-model claim in abstract
- Task set and size (tasks x runs/attempts); metric: SWE-bench Lite (300 issues; Lite-S filtered set also built); metric resolve rate 32.00% (96 fixes) + $0.70 cost (abstract)
- Headline result, with the raw source line quoted: "Our results on the popular SWE-bench Lite benchmark show that surprisingly the simplistic Agentless is able to achieve both the highest performance (32.00%, 96 correct fixes) and low cost ($0.70) compared with all existing open-source software agents!" — [arXiv abstract, arXiv:2407.01489](https://arxiv.org/abs/2407.01489)
- Status: new (canonical); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### AutoCodeRover: Autonomous Program Improvement
- URL (primary source): https://arxiv.org/abs/2404.05427 (arXiv:2404.05427)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-04-08, updated 2024-07-25
- Harnesses compared (list) and models used; same-model comparison? AutoCodeRover vs recently reported SWE-agent and other baselines on SWE-bench-lite; backbones as published; no
- Task set and size (tasks x runs/attempts); metric: SWE-bench-lite 300 GitHub issues; metric resolve 19% + avg $0.43 cost (abstract)
- Headline result, with the raw source line quoted: "Experiments on SWE-bench-lite (300 real-life GitHub issues) show increased efficacy in solving GitHub issues (19% on SWE-bench-lite), which is higher than the efficacy of the recently reported SWE-agent." — [arXiv abstract, arXiv:2404.05427](https://arxiv.org/abs/2404.05427)
- Status: new (canonical); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### OpenHands: An Open Platform for AI Software Developers as Generalist Agents
- URL (primary source): https://arxiv.org/abs/2407.16741 (arXiv:2407.16741)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-07-23, updated 2025-04-18
- Harnesses compared (list) and models used; same-model comparison? OpenHands agents over incorporated benchmarks incl. SWE-BENCH, WebArena (abstract); 15 tasks across benchmarks; no same-model race in abstract
- Task set and size (tasks x runs/attempts); metric: 15 challenging tasks in initial evaluation (abstract); metric per-benchmark scores (abstract gives no number)
- Headline result, with the raw source line quoted: "Based on our currently incorporated benchmarks, we perform an evaluation of agents over 15 challenging tasks, including software engineering (e.g., SWE-BENCH) and web browsing (e.g., WEBARENA), among others." — [arXiv abstract, arXiv:2407.16741](https://arxiv.org/abs/2407.16741)
- Status: new (canonical platform paper); curl arXiv API; how read: curl arXiv API (abstract); confidence high

### SWE-bench Multimodal: Do AI Systems Generalize to Visual Software Domains?
- URL (primary source): https://arxiv.org/abs/2410.03859 (arXiv:2410.03859)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2024-10-04, updated 2024-10-04
- Harnesses compared (list) and models used; same-model comparison? Top SWE-bench systems incl. SWE-agent (12%) vs next best (6%) on SWE-bench M (abstract); systems as published; no
- Task set and size (tasks x runs/attempts); metric: 617 instances, 17 JS libraries; metric resolve rate
- Headline result, with the raw source line quoted: "Lastly, we show that SWE-agent's flexible language-agnostic features enable it to substantially outperform alternatives on SWE-bench M, resolving 12% of task instances compared to 6% for the next best system." — [arXiv abstract, arXiv:2410.03859](https://arxiv.org/abs/2410.03859)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Agentic Harness Engineering: Observability-Driven Automatic Evolution of Coding-Agent Harnesses (AHE)
- URL (primary source): https://arxiv.org/abs/2604.25850 (arXiv:2604.25850)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-04-28, updated 2026-11-22
- Harnesses compared (list) and models used; same-model comparison? Evolved harness vs human-designed Codex-CLI (71.9%) and ACE/TF-GRPO baselines (abstract); backbones incl. 3 alternate model families for transfer; yes within backbone for transfer arms
- Task set and size (tasks x runs/attempts); metric: Terminal-Bench 2 (69.7%->77.0% over 10 iterations) + SWE-bench-verified transfer; metric pass@1 + tokens (12% fewer)
- Headline result, with the raw source line quoted: "Empirically, ten AHE iterations lift pass@1 on Terminal-Bench 2 from 69.7% to 77.0%, surpassing the human-designed harness Codex-CLI (71.9%) and the self-evolving baselines ACE and TF-GRPO." — [arXiv abstract, arXiv:2604.25850](https://arxiv.org/abs/2604.25850)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### TransHarness: From Benchmark Overfitting to Transferable Harness Evolution
- URL (primary source): https://arxiv.org/abs/2611.33757 (arXiv:2611.33757)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-25, updated 2026-12-14
- Harnesses compared (list) and models used; same-model comparison? Lightweight and mature harnesses (names not in abstract) + GPT-6 Astra baseline model; multiple strong models; yes within model
- Task set and size (tasks x runs/attempts); metric: 300 source trajectories; DeepSWE v1.1 + Terminal-Bench 2.1 targets; metric 76.4% / 95.5%, +2.4/+5.6pp over GPT-6 Astra (abstract)
- Headline result, with the raw source line quoted: "Specifically, TransHarness achieves state-of-the-art scores of 76.4% on DeepSWE v1.1 and 95.5% on Terminal-Bench 2.1, surpassing the strongest baseline model, GPT-6 Astra, by 2.4 and 5.6 percentage points, respectively." — [arXiv abstract, arXiv:2611.33757](https://arxiv.org/abs/2611.33757)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Harness Leverage Across Model Size: A Ladder of Five Local Agent Harnesses from 0.75B to 4.7B
- URL (primary source): https://arxiv.org/abs/2611.21407 (arXiv:2611.21407)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-16, updated 2026-11-16
- Harnesses compared (list) and models used; same-model comparison? Five shipped local harnesses incl. Mingbird (names of other four not in abstract); 4 models 0.75B-4.7B + 35.5B anchor; yes (crossed ladder)
- Task set and size (tasks x runs/attempts); metric: 18 artifact tasks; 360 ladder cells (357 usable); metric deterministic-checker mean, paired contrasts
- Headline result, with the raw source line quoted: "Removing one repeat-blocking rule alone costs 0.411 at 0.75B and leaves eight of eighteen tasks with no artifact." — [arXiv abstract, arXiv:2611.21407](https://arxiv.org/abs/2611.21407)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Automated Discovery Has No Universally Superior Harness
- URL (primary source): https://arxiv.org/abs/2607.18235 (arXiv:2607.18235)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-07-20, updated 2026-07-20
- Harnesses compared (list) and models used; same-model comparison? 30 budget-matched decomposed harnesses from OpenEvolve + TTT-Discover (algorithm-discovery, code-generating agents); 12 model-problem pairs; yes
- Task set and size (tasks x runs/attempts); metric: 12 model-problem pairs, >3.1M LLM rollouts; metric repeated-trial superiority (none universal)
- Headline result, with the raw source line quoted: "We systematically decompose OpenEvolve-style evolutionary search and the TTT-Discover search harness into its constituent components and systematically evaluate 30 budget-matched harnesses across 12 model-problem pairs using more than 3.1 million LLM rollouts and repeated-trial statistical analysis." — [arXiv abstract, arXiv:2607.18235](https://arxiv.org/abs/2607.18235)
- Status: new; curl arXiv API; scope: discovery harnesses whose artefacts are programs — flagged coding-adjacent; how read: curl arXiv API (abstract); confidence high

### MedicalHarness: A Controlled Evaluation of LLMs and Agent Harnesses on Medical Tasks
- URL (primary source): https://arxiv.org/abs/2610.05778 (arXiv:2610.05778)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-05, updated 2026-10-05
- Harnesses compared (list) and models used; same-model comparison? 5 open-weight models x 5 agent harnesses + MH-Lab mechanism switches; yes (harness-only change)
- Task set and size (tasks x runs/attempts); metric: MedicalHarnessBench 107 tasks / 4 domains; metric outcome variance (~quarter from harness x model), traces
- Headline result, with the raw source line quoted: "We first build MedicalHarnessBench to evaluate agents on $107$ tasks across four domains that each test a different harness capability." — [arXiv abstract, arXiv:2610.05778](https://arxiv.org/abs/2610.05778)
- Status: new; curl arXiv API; scope: medical tasks, harness method transfers to coding — flagged non-coding; how read: curl arXiv API (abstract); confidence high

### HPCAgent-Bench: A Framework for Sound Benchmarking of Code-Optimizing Agents, Harnesses, and Skills
- URL (primary source): https://arxiv.org/abs/2610.20673 (arXiv:2610.20673)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-14, updated 2026-11-23
- Harnesses compared (list) and models used; same-model comparison? Coding agents under harness/skill interventions (48 intervention comparisons); paired on/off interventions; yes
- Task set and size (tasks x runs/attempts); metric: 722 kernels, 3 tracks; metric speedup (up to 5.0x vs auto-parallelizers), success, weighted token cost
- Headline result, with the raw source line quoted: "We present HPCAgent-Bench with 722 kernels in three tracks: loop-level optimization challenges, kernels extracted from HPC codes, and machine-learning models." — [arXiv abstract, arXiv:2610.20673](https://arxiv.org/abs/2610.20673)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high

### Harness Engineering: Anatomy, Architecture, and Evolution of Coding Agents — A Source-Code Study of Eleven Systems
- URL (primary source): https://arxiv.org/abs/2609.00006 (arXiv:2609.00006)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-07-15, updated 2026-07-15
- Harnesses compared (list) and models used; same-model comparison? 11 production harnesses dissected: Claude Code, Codex CLI, Gemini CLI, Mistral Vibe, OpenHands, Aider, Mini-SWE-Agent, Hermes, Pi, OpenCode, OpenClaw (+ Omnigent contrast); descriptive code audit, no benchmark race
- Task set and size (tasks x runs/attempts); metric: ~4M lines Python/TypeScript/Rust, 7 subsystems; metric pattern counts (13 observations, 29 patterns; SKILL.md 9/11 vs MCP 8/11)
- Headline result, with the raw source line quoted: "Harness engineering, named as a discipline in early 2026, is the design and evolution of that runtime." — [arXiv abstract, arXiv:2609.00006](https://arxiv.org/abs/2609.00006)
- Status: new; curl arXiv API; no scores — included as the eleven-system census other papers cite; how read: curl arXiv API (abstract); confidence high

### What makes a harness a harness: necessary and sufficient conditions for an agent harness
- URL (primary source): https://arxiv.org/abs/2606.10106 (arXiv:2606.10106)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-06-08, updated 2026-06-08
- Harnesses compared (list) and models used; same-model comparison? Applied to Claude Code, Codex CLI, Aider, Cline, OpenHands, SWE-agent (definition test, no race)
- Task set and size (tasks x runs/attempts); metric: 6 harnesses + edge cases; metric include/exclude consistency of the proposed definition
- Headline result, with the raw source line quoted: "The term agent harness now circulates widely in software engineering with generative artificial intelligence." — [arXiv abstract, arXiv:2606.10106](https://arxiv.org/abs/2606.10106)
- Status: new; curl arXiv API; definition paper, no numbers beyond the test; how read: curl arXiv API (abstract); confidence high

### When Are Parallel Subagents Effective for Coding? An Empirical Study on Repository Construction
- URL (primary source): https://arxiv.org/abs/2611.33893 (arXiv:2611.33893)
- Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-11-25, updated 2026-11-25
- Harnesses compared (list) and models used; same-model comparison? Single agent vs main-agent-with-parallel-subagents (Codex/Claude Code delegation patterns); GPT-5.6 Sol, GPT-6.1 Sol, Opus 5.5 replication; within-model yes
- Task set and size (tasks x runs/attempts); metric: NL2Repo + ProgramBench repository-construction tasks; metric hidden-test pass rate at equal time/cost (+1-5pp at up to 3.8x cost, abstract)
- Headline result, with the raw source line quoted: "On randomly drawn tasks, parallel subagents raise hidden-test pass rates by only about 1 to 5 percentage points at up to 3.8x the cost of a single agent." — [arXiv abstract, arXiv:2611.33893](https://arxiv.org/abs/2611.33893)
- Status: new; curl arXiv API; how read: curl arXiv API (abstract); confidence high
