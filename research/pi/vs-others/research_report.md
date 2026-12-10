# Pi versus Claude Code and Codex: shared-task benchmark evidence

Research cutoff: 9 December 2026. Window: 9 June–9 December 2026 inclusive.

## Executive Summary

Pi can be a cost-effective coding-agent harness, but the evidence does not support declaring it the universally best agent. The clearest large controlled comparison, HarnessTax, tested the same models in Pi, Claude Code and Codex across four benchmark suites. Its authors found many success rates statistically similar while costs varied widely, and observed Pi on the measured cost–success frontier for each suite. That is a property of those tested configurations, not a promise that every Pi configuration wins. The study also documents task-answer retrieval, refusal handling and failures on long tasks that complicate interpretation. [1]

There are meaningful counterexamples. On a 63-task Terminal-Bench 4 subset, one research group observed Pi with Claude Opus 5 solve 30.16% while Claude Code with the same model solved 49.21%; with GPT-6 Astra, Pi scored 60.32% against Codex’s 55.56%. These are separate model-specific comparisons and are not a head-to-head comparison of Codex with Claude Code on the same model. [7]

This research identified multiple independent experiments, plus several named suites reused by different researchers. The inventory distinguishes the **benchmark suite** from the **study running it**: four HarnessTax suites, DeepSWE, Terminal-Bench 2.1, private real-repository work, and several custom task sets appear repeatedly. An observation from one study must not be treated as an independent replication merely because it is republished elsewhere.

The main practical advice is to evaluate the exact model, reasoning effort, agent version, tasks, permissions and budget you intend to use. Report correctness, cost per attempt and cost per success separately. A cheaper failed attempt is not necessarily a cheaper completed task. Cost figures below are source-reported API-equivalent estimates under the study’s pricing and exclusions; they are not subscription bills.

The inventory is a best-effort search of accessible public sources, not proof that every benchmark in the world was found. Some results have small samples, proprietary tasks, changing leaderboards, incomplete dates, model-routing differences or conflicts of interest. No benchmark was independently rerun for this report.

## Introduction

The question concerns Pi the coding-agent harness compared with Anthropic’s Claude Code and OpenAI’s Codex coding agent, on identical task instances. A model is the underlying inference system; an agent or harness supplies the tools, context, execution loop and configuration around it. Comparison of Pi running Opus with Claude Code running Opus can isolate harness effects more closely than Pi with one model versus Codex with another, although routing, settings and environment may still differ. “Same task” does not imply “same model.”

The dates refer to publication, a dated run, or a documented update within the six-month window. A source with an undated later change is flagged instead of silently attributing the new result to its original date. “Both native pairs” means the study compared Pi with Claude Code on an Anthropic model and separately with Codex on an OpenAI model. It does not mean all three ran the same model.

## Main Analysis

### 1. HarnessTax: broad matched-model evidence across four suites

HarnessTax, a 3 December preprint from Berkeley and Arena researchers, reports 7,092 main comparison runs across Pi, Claude Code and Codex and up to eight models. The named suites are SWE-bench Lite, Terminal-Bench 2.0, Terminal-Bench 4.0 and Terminal-Bench Science 0.1; Science uses six models. Its authors report that Pi appears on the observed cost–success Pareto frontier on all four benchmark suites. This does not mean all Pi points were on the frontier. [1]

One example shows why correctness and cost must be read together. On Terminal-Bench 4, with Claude Fable 5, Claude Code scored 28.6% at $26.26 per run; Codex 42.9% at $23.32; and Pi 33.3% at $12.24. The authors found no statistically detectable success-rate gap in this example; that does not establish that the methods are equally capable. Codex’s reported outcome includes five passes after refused requests were retried, a behavior of that experimental setup. [1]

The study says the model-provider harness cost more than Pi in 17 of 21 comparisons across SWE-bench Lite, TB2 and TB4. Yet results depend on model and task: the authors identify cases where Pi cost more than Claude Code. They also found that subagents sometimes retrieved benchmark material, and that request-size limits or hung commands could harm Pi on long tasks. The paper’s contamination-adjusted analyses and per-model tables matter more than a single aggregate headline. [1]

### 2. DeepSWE: 8090 and HarnessMark

8090 Labs ran DeepSWE v1.1 on 113 real coding tasks, two attempts per task, for seven models across five harnesses including all three agents. Models and requested reasoning settings were held fixed within a comparison. For GLM-5.3 Flash, the authors report 58% pass and $0.43 per success with Pi versus 24% and $0.93 with Codex; these are estimates derived from the study’s recorded usage and rates. The report calls gaps of nine points or less within its reported noise range. It does not imply the GLM result applies to Claude or GPT models. [2]

HarnessMark tested a deliberately token-intensive ten-task DeepSWE v1.1 subset on six models. It reports 560 trials: three repetitions for each of four models and one each for Haiku 5.5 and Opus 5.5. A pass required all target tests and no regressions. The following table gives average tasks passed out of ten followed by estimated cost for ten tasks. [8]

| Fixed model and effort | Pi | Claude Code | Codex |
|---|---:|---:|---:|
| DeepSeek V4.1 Flash, max | 7.7; $1.49 | 5.7; $2.31 | 4.3; $1.73 |
| GPT-6 Luna, max | 5.7; $4.05 | 2.3; $9.44 | 3.3; $3.31 |
| GPT-6.2 Sol, xhigh | 8.3; $13.65 | 8.0; $28.54 | 7.7; $16.07 |
| Haiku 5.5, xhigh | 4; $28.03 | 6; $23.56 | 5; $33.07 |
| Opus 5.5, medium | 6; $39.69 | 6; $36.09 | 6; $40.19 |

This is a clear counterexample to a blanket claim that Pi is always cheaper: Claude Code was least expensive on both Anthropic models in that experiment. Ten tasks make one task worth ten percentage points; the author reports scores varying by as many as four tasks between runs. Some interrupted streams have incomplete usage accounting, and concurrency varied. The Anthropic-model rows have only one repetition. [8]

The separate Harness Leaderboard uses DeepSWE v1.1 and Terminal-Bench 2.1 with all three agents. Its changelog documents reruns for missing images, changes in model serving, and disqualification or rerun of answer-retrieving trajectories. Its live results should be consulted at a dated snapshot, not mixed with earlier captures. [9]

### 3. Native harness comparisons and private code

In “Finding the Right Fit,” Pi, Codex and Claude Code appear on the same fixed TUA-Bench, ALE-CLI and Terminal-Bench 4 task sets; native Claude Code runs only Claude and native Codex only GPT. On the 63-task TB4 subset, Pi with GPT-6 Astra recorded 60.32%, versus Codex with the same model at 55.56%. With Claude Opus 5, Pi recorded 30.16%, versus Claude Code’s 49.21%. These are observed scores, not proof that a future run will reproduce the gaps. [7]

The Freehand paper provides another independent comparison of Pi against the respective native harness. On the same 63 TB4 tasks over five rounds at high effort, its GPT-6 Astra rows report Pi 51.1% and $3.89 per task versus Codex 54.6% and $5.88. With Claude Opus 5.5, Pi is 57.1% and $5.23 versus Claude Code 54.9% and $4.91. The authors propose Freehand, another harness, so their claims about their own system are interested claims; the rows still provide useful recorded comparisons. [6]

Databricks’ 8 July internal benchmark used real engineering changes from its multi-million-line proprietary codebase and held-out tests, including Scala, Rust, Go and Python. The company says that same-model, same-effort comparisons of Pi with Claude Code or Codex sometimes differed by more than 2× in cost while quality remained similar. It describes sealing Git history after early runs revealed recoverable solutions. The source does not supply all underlying task-level evidence in the text available for independent reproduction. [3]

The November g-harness-evals rerun compares Pi with Claude Code on Opus 5.5 and separately with Codex on GPT-6.1 Sol over 52 Terminal-Bench 2.1 tasks, two attempts per task per cell. On Sol the corrected reported values are 80.4% and $0.23 per solved task for Pi, versus 83.7% and $0.31 for Codex. The authors’ non-inferiority margin was 15 points; an alternative outage classification changes the Pi-on-Sol conclusion to inconclusive. A GitHub outage affected other cells, and a Pi adapter failed on some instruction forms. [5]

The September SoL-Pi preprint also reports native-pair baselines on 51 public EdgeBench tasks. With GPT-5.6 Sol, Pi’s average score was 44.833 and total estimated API cost $1,339, versus Codex at 34.738 and $1,787. This is the public subset of a larger suite; the researchers promote a Pi-derived harness, and scores are not pass percentages. Claude Code versus Pi is separately run with Opus 5, so cross-provider native rows are not a controlled harness comparison. [18]

### 4. Smaller and practitioner comparisons

OpenBench’s July 21 GPT-5.6 Sol release has a subsequently published matched-denominator view of 42 common task/trial cells: Pi and Claude Code each solved 32/42, Codex 31/42. The historical per-arm release and a third-party cost analysis use different countable denominators, so their 32/44 figures should not be pasted into this matched table. The site discloses version-stamping and image-provenance caveats, and intervals are wide. [4]

A practitioner’s “Same Model, Different Harness” study used an isolated repository regression with Muse Spark 1.2 Contributor. Pi, Codex and Claude Code each passed two out of two attempts; mean elapsed times were 104.0, 110.4 and 112.5 seconds respectively, with 267k, 446k and 444k cumulative input tokens. This is one task and two repetitions, under customized daily-use configurations. Initial Claude runs silently used a different model; the author later reran the relevant tasks with verified routing. Do not combine the original fallback runs into same-model conclusions. [10]

Verdict’s own four-task scorecard added Pi after preregistration. With GLM-5.3-flash and two attempts per task, it reports Pi 7/8, Claude Code 8/8 and Codex 7/8. Estimated list-price cost was $0.051, $0.283 and $0.122 respectively. The test is vendor-run, the sample is tiny, and the site says the differences are not statistically significant. The precise date of the later Pi addition was not established. [11]

Personal Coding Evals lists ten personal engineering tasks with three runs per configuration. On its 17 October snapshot, Pi and Codex both show 100% with GPT-6.1 Sol at medium, at $0.0704 and $0.1375 per task respectively; Pi and Claude Code both show 100% with Sonnet 5.5 high, at $0.0971 and $0.1473. Ceiling results on ten tasks are weak evidence about harder work. [12]

A September practitioner evaluation compares all three on eight public coding tasks repeated five times per configuration, plus four private tasks; some model pairings differ. On the public same-Qwen model rows, Pi passed all hidden tests on 38/40 runs and Claude Code 39/40. Native Codex rows use different models, and the study records earlier runner and patch-capture problems. Its composite score includes subjective quality, so it should not be read as pure pass rate. [15]

A one-run-per-configuration Rust project comparison used GPT-6 Sol with Pi and Codex and Opus 5.5 with Claude Code. Its post-hoc checklist recorded 62/81 for Sol/Pi and 58/81 for Sol/Codex, but all four configurations left work unfinished; Pi’s timing began after a restart, and the agents did not use identical context or tools. Treat this as an illustration, not a completed-task benchmark ranking. [19]

### 5. Related but narrower evidence

Tensorlake compared all three agents on 30 hard tool-use tasks with DeepSeek V4 Flash: Pi 20/30, Claude Code and Codex 16/30 each. These are agentic tasks against real applications, not an established repository-coding benchmark; the result belongs in adjacent evidence, not a coding score table. [13]

ShellBench compares the three harnesses on 100 everyday assistant tasks across models and effort settings, with 84,600 attempts reported in its revised preprint. It is useful for studying harness effects but is not a coding benchmark. The authors report a median 8.3-point harness spread across models tested in all five harnesses. [14]

A personal-agent repository reports Pi, Claude Code and Codex on 24 tasks with GPT-5.6 variants, three attempts per cell, including coding, review and writing. Its corrected Pi result is 154/208 and Claude Code 158/214; its corrected Codex result is 158/215. It documents exclusions, a corrected false positive and withheld raw session logs. The dated publication of the present version was not verified, so it is a lead rather than a dated confirmed inclusion. [16]

FrontierHarness reports 62 tasks across coding, science, systems, security and other categories and includes Pi, Claude Code and Codex. The accessible live page is mutable; date-specific model settings, per-task overlap and archived results need further inspection before its current scores can be used as a reproducible comparison. [17]

## Synthesis & Insights

There is no defensible universal ranking across these studies. The sources disagree for reasons that include model choice, harness defaults, proxy and provider routing, benchmark selection, tool behavior, refusal handling, grading, and sampling noise. The TB4 Opus counterexample and HarnessMark’s Anthropic-model costs are particularly important checks against an overgeneralization from Pi’s many low-cost results. [1] [6] [7] [8]

Task suites overlap across studies. DeepSWE in 8090, HarnessMark and the Harness Leaderboard is not three independent task populations; separate runs still add evidence about different settings. Terminal-Bench versions are different datasets or configurations and should not be merged simply because they share a name. A statistically undetectable difference is not evidence of equivalence unless an equivalence or non-inferiority test with a stated margin supports that conclusion. [1] [2] [5] [8] [9]

## Limitations & Caveats

Search indexing cannot establish completeness. Private studies, unindexed posts, non-English results, revised pages, and removed datasets may be missing. Some sources are preprints, vendor studies or practitioner reports; an API price estimate does not include human review, infrastructure or every subscription cost. The research checked source statements rather than rerunning model calls, auditing all trajectories or reproducing every table.

Where full transcripts or code were unavailable, factual claims are attributed to their authors. Dates attached to the original scorecard cannot safely be applied to a later addition without evidence. Exact model variants, effort labels and effective budgets should not be treated as interchangeable.

## Recommendations

Use HarnessTax and the 8090 study as starting points for same-model controlled evaluation, then inspect the version-specific rows and the task-level limitations. Use Finding the Right Fit and Freehand as counterexamples to a single-winner story, and Databricks as evidence for testing on a real codebase. For a purchase or deployment decision, run a blinded, repeatable task sample from your own work with fixed versions and models, meaningful hidden tests, recorded infrastructure failures and full usage accounting.

For future refreshes, archive the exact source versions and dated leaderboard outputs, record which task/trial pairs are common to all arms, and disclose confidence intervals and exclusions. In particular, preserve Pi as distinct from the Oh My Pi fork and avoid treating tool-use or personal-assistant evaluations as software engineering benchmarks.

## Bibliography

[1] Pan et al. (2026). “HarnessTax: How Much Does the Harness Matter for Coding Agents?” https://arxiv.org/html/2612.05657v1 (retrieved 2026-12-09).

[2] 8090 Labs (2026). “Same Model, Different Harness.” https://www.8090.ai/research/same-model-different-harness (retrieved 2026-12-09).

[3] Databricks (2026). “Benchmarking Coding Agents on Databricks’ Multi-Million Line Codebase.” https://www.databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase (retrieved 2026-12-09).

[4] OpenBench (2026). “OpenBench leaderboards.” https://openbench.run/openbench/ (retrieved 2026-12-09).

[5] g-harness-evals (2026). “Frontier harness rerun report.” https://github.com/garrytan/g-harness-evals/blob/main/docs/benchmarks/2026-11-07-frontier-harness/report.md (retrieved 2026-12-09).

[6] Freehand authors (2026). “Freehand: The Bitter Lesson Comes to Agent Harnesses.” https://arxiv.org/html/2612.02442 (retrieved 2026-12-09).

[7] Li et al. (2026). “Finding the Right Fit: Model–Harness Interactions across Agent Tasks.” https://arxiv.org/html/2610.00917v1 (retrieved 2026-12-09).

[8] FARISZR (2026). “HarnessMark.” https://fariszr.com/benchmarks/ (retrieved 2026-12-09).

[9] Harness Hub (2026). “Harness Leaderboard changelog.” https://huggingface.co/spaces/harness-hub/harness-leaderboard/blob/main/CHANGELOG.md (retrieved 2026-12-09).

[10] d1-m4ss (2026). “Same Model, Different Harness.” https://github.com/d1-m4ss/harness-benchmark (retrieved 2026-12-09).

[11] Verdict (2026). “Agent Showdown Scorecard.” https://verdictide.com/en/agent-benchmarks (retrieved 2026-12-09).

[12] Ibragim Badertdinov (2026). “Personal Coding Evals.” https://ibragim.dev/leaderboard/ (retrieved 2026-12-09).

[13] Tensorlake (2026). “Best AI Coding Agents in 2026.” https://www.tensorlake.ai/blog/best-ai-coding-agents-2026 (retrieved 2026-12-09).

[14] Koc et al. (2026). “ShellBench.” https://arxiv.org/abs/2611.32946v2 (retrieved 2026-12-09).

[15] Ann.Dev (2026). “Benchmarking Terminal Coding Agents: 920 Public Trials and 460 Private Trials.” https://anttdev.com/posts/2026-09-11-benchmarking-terminal-coding-agents-520-trials/ (retrieved 2026-12-09).

[16] Trey Goff (date not established). “Personal agent benchmark.” https://github.com/treygoff24/personal-agent-benchmark (retrieved 2026-12-09).

[17] FrontierHarness (2026). “FrontierHarness Eval: latest run.” https://frontierharness.org/live/ (retrieved 2026-12-09).

[18] Liu et al. (2026). “SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness.” https://arxiv.org/html/2609.20519v1 (retrieved 2026-12-09).

[19] Designer-Seaweed4661 (2026). “I gave Astra, Sol, and Opus 5.5 the same Rust task.” https://www.reddit.com/r/codex/comments/1wnx8i9/i_gave_astra_sol_and_opus_55_the_same_rust_task/ (retrieved 2026-12-09).

## Methodology Appendix

Searches combined Pi, pi-mono, coding agent, Claude Code, Codex, harness, same model, same tasks, benchmark, leaderboard and named benchmark variants, followed by primary-source page reads and citation chasing. The search included academic preprints, benchmark owners, repositories, vendor reports and practitioner experiments. We screened for actual agent identities, same-task overlap, run or publication date, model pairing, evaluation method and whether the task was coding. A shared source or reanalysis was not counted as a new experiment.

The working folder contains a source registry, short source-identity evidence anchors and run manifest. The evidence file is an index into sources, not a full transcript or a line-by-line independent audit. The claim ledger records the principal numerical claims verified directly against source text; it is not an exhaustive sentence-level audit. Live source pages can change after retrieval.
