# Freehand with Sonnet, Haiku and other smaller coding models

Research date: 10 December 2026. Status: evidence review and proposed experiment; no model runs were performed for this report.

## Executive Summary

**The promising idea is to add just enough task-specific guidance to a lean harness, but there is not yet a validated public prompt that reliably makes Freehand with Sonnet or Haiku both more accurate and cheaper than the native agent.** We found real community experiments, shared prompts and several relevant negative results. They point toward a controlled test rather than a universal prompt or a single model intelligence cutoff.

Microsoft's Freehand authors observed Claude Code beating Freehand on Terminal-Bench 4 with Sonnet 5.5, 41.6% versus 34.9%, and Codex beating it with GPT-6 Sol, 34.9% versus 29.2%. The same paper reports the opposite ordering on the tested Opus 5.5 and GPT-6 Astra configurations. Its result shows a model-by-harness interaction for those task and model pairs; it does not establish a universal intelligence threshold or a Haiku result. The lower-tier comparison changes the entire harness, not only the prompt. [1]

Independent work illustrates why the threshold should be treated as a hypothesis. On 89 Terminal-Bench 2.1 tasks with Haiku 5.5, one evaluator reports Freehand 69.3 tasks passed versus Claude Code 72.7, for $2.88 versus $5.15 per full run. Runs were separated by a month and most gaps are described as within run-to-run noise. On a separate bug-finding task the same evaluator reports Freehand ahead of Codex on **GPT-6.2 Sol**, a different version and benchmark from Microsoft's GPT-6 Sol test. [2][3]

A practitioner reports that a Bash-only Claude Code setup with a Freehand-style prompt cut Sonnet's median cost by 54% on one ticket, with all eight checks passing across six runs per arm. In contrast, another practitioner found that a long eight-step procedure did not help Sonnet or Haiku on eight relatively easy tasks and increased cost. Neither result proves what a compact, carefully targeted addition will do on harder work. [4][5]

The best next step is a paired, held-out experiment comparing stock Freehand, the native agent, and separate small guidance additions while holding tools and runtime fixed. The candidate prompt below is an original research proposal, not a community-tested recipe.

## Introduction and methodology

The question is whether lightweight additions to Freehand's approximately 200-word prompt can improve Sonnet and Haiku's task completion without surrendering cost advantages, and what practitioners have already shared or measured. We searched Freehand's paper and repository, primary community benchmark reports and their published code, experiment write-ups, source files, preprints and discussion threads available by 10 December 2026. Exact model versions, efforts, task sets, comparator harnesses, cost units and publication dates are retained where available.

We distinguish (a) Freehand's actual runtime from other harnesses using its prompt, (b) prompt-only comparisons from combined prompt/tool/memory changes, and (c) a model's name from a specific version and effort. This is an evidence review; no community experiment was independently rerun. The user reports observing an intelligence threshold beginning with Opus 5.5; that observation is context for the hypothesis, not independently inspected evidence here. Search results may omit private conversations, unindexed posts and unpublished forks.

## Main Analysis

### 1. What Microsoft tested, and what the result does not isolate

On Terminal-Bench 4, Microsoft's authors tested 63 tasks for five rounds per arm. With GPT-6 Sol high, Freehand averaged 29.2% at $0.97 per attempted task versus Codex's 34.9% at $2.42. With Claude Sonnet 5.5 high, Freehand averaged 34.9% at $1.75 versus Claude Code's 41.6% at $1.70. Their tested DeepSeek V4.1 Flash configuration also favored its native harness in observed score. Freehand's Sol score difference has a 95% bootstrap interval from -13.0 to +1.3 percentage points relative to Codex. Sonnet's difference has an interval of -13.7 to +0.3; the paper also reports a significant paired permutation result after adjustment across its two registered lower-tier pairs. These statistics are not interchangeable and do not eliminate uncertainty. [1]

The same benchmark's GPT-6 Astra and Claude Opus 5.5 comparisons favored Freehand in observed scores, and the authors report a pooled model-family-by-harness interaction. This is evidence of an interaction in the tested pairs, not a measurement of an Intelligence Index boundary. Microsoft did not include Haiku in its reported lower-tier comparison. Different versions, model training, reasoning effort, task distribution, tool proficiency, timeout behavior and context handling can all matter. [1]

Importantly, native Claude Code versus Freehand changes the prompt, action interfaces, context handling, runtime reminders and potentially other implementation details together. It cannot tell us whether an extra paragraph alone would close Sonnet's deficit. Even Microsoft's own Astra ablation that reintroduces the Codex prompt and tools changes both at once; the increased cost cannot be assigned to the prompt alone. Its memory ablation also changes several components together. [1]

### 2. A documented Haiku comparison and a Sol counterexample

Paweł Huryn's published Terminal-Bench 2.1 experiment used all 89 tasks, three runs per harness, Claude Haiku 5.5 high and the Anthropic API. His per-task trial records and summary are linked from the benchmark report. These are **mean tasks passed out of 89**, not percentages. [2]

| Harness | Mean passed / 89 | Cost per full 89-task run |
|---|---:|---:|
| Kilo Code 7.8.18 | 74.0 | $2.39 |
| Claude Code 2.1.317 | 72.7 | $5.15 |
| Mini Harness 1.0.3 | 72.0 | $3.28 |
| Pi 1.5.0 | 70.3 | $4.75 |
| Freehand 0.1.3 | 69.3 | $2.88 |

Freehand's observed cost was about 44% lower than Claude Code's, with 3.4 fewer tasks passed on average. It did not win on either metric against every alternative: Kilo Code's reported mean was higher and its cost lower. The original nine harnesses ran in November and Freehand in December on fresh machines of the same size; version drift and time are confounders. The author notes that most differences are within run-to-run noise. This is an independent evaluator who maintains Mini Harness; the table supports a useful lead, not a precise causal ranking of prompts. [2]

The evaluator separately reports a Bug Hunt Bench experiment on GPT-6.2 Sol high: Freehand fixed a mean of 56.0 bugs for $3.07 per run versus Codex at 49.7 for $4.14, across three runs on two repositories with 105 planted bugs. Codex plan use was priced from token counts, and the evaluator used a model judge; the post does not provide the same level of public audit evidence as the Haiku benchmark table. It compares a newer Sol and a different task distribution with Microsoft's test, so neither result invalidates the other. It does disprove our earlier broad characterization that Freehand is useful only with Opus/Astra/Carbon. [3]

### 3. A Sonnet saving on one ticket and an independent prompt-only counterexample

Stanislav Sorokin reports testing one bank-statement importer ticket with eight hidden checks, six runs per arm, using Claude Code 2.1.332. He compared the standard 23-tool setup with Bash plus a Freehand-style minimal prompt. For Sonnet 5.5, both conditions passed all 48 checks across their six runs; median reported cost fell from $0.082 to $0.038 and median time from 25.9 to 19.2 seconds. This is a concrete community result, but not full Freehand: prompt and tool set changed together, the task is one ceiling-scoring ticket, and the post does not expose the exact prompt or underlying run bundle. [4]

Hans Scharler reports a more direct prompt-only Freehand experiment: stock Freehand in fresh containers on eight custom tasks, using either the bare task or the same task with an eight-step procedure that includes planning, exploration and tests. Five cloud models including Sonnet 5.5 and Haiku 5.5 each ran both conditions three times per task. The report says 238 of 240 cloud runs passed all hidden tests, leaving little room to detect an accuracy increase. It reports cost per solved task rising 24% for Sonnet and 251% for Haiku with the procedure. The author describes a timing-grader correction and reruns after a runner timeout bug, so this is an informative practitioner experiment rather than a clean proof that all short guidance is harmful. The eight-step procedure is much broader than the proposed targeted prompt. [5]

Together, these studies support a more nuanced hypothesis: **a lean setup can save money for some Sonnet or Haiku tasks, but more instructions can also cost more without increasing success**. Neither study measures whether one small targeted instruction applied to full Freehand improves difficult Sonnet/Haiku tasks.

### 4. The actual prompts and projects the community is sharing

Microsoft publishes the [official runtime prompt](https://github.com/microsoft/FreeHand/blob/main/src/freehand/prompt.md). It describes the Bash loop, editable transcript, usage meter and end-of-task behavior. Current interactive Freehand can add environment data, project instruction files and skill descriptions, so approximately 200 words is the core prompt, not necessarily the complete context sent in a real session. The documentation says Claude models require API credentials in Freehand. [6][7]

The independently maintained [Mini Harness v1.0.3 prompt](https://github.com/phuryn/mini-harness/blob/v1.0.3/src/mini/context.py) asks the agent to inspect before changing files, use precise edits, search and run tests, check work and keep replies short. Its public Haiku result is in the table above. Mini has multiple tools, permissions and compaction: its result does not prove those prompt sentences alone improve Freehand. [2][8]

The [Chisle skill](https://github.com/JayPokale/Chisle/blob/main/skills/chisle/SKILL.md) shares directions for concise output, reusing existing code, narrowing reads and tool output, and conserving reasoning. In its author's corrected, tools-off test, Sonnet 5.5 used 61% of baseline billed output tokens across 39 standalone answers; Haiku 4.5 used 91%, with a 95% interval of 78–106%, compatible with no saving. The maintainer's agentic Haiku 4.5 tests do not establish a general saving; one seven-fixture comparison reports equal 31/35 pass counts and Chisle at $0.0510 versus $0.0487 per run. These are Claude Code experiments, not Freehand prompt ablations. Shorter responses are not the same as lower full-agent cost; extra reasoning and turns can offset them. [9][10]

Two Pi ports demonstrate different design choices. [seandavi/pi-freehand](https://github.com/seandavi/pi-freehand) adapts the Freehand core prompt, uses Bash plus configured MCP by default, tracks nested usage and deliberately keeps history append-only partly to preserve prompt caching. [xiyanzhou/pi-freehand](https://github.com/xiyanzhou/pi-freehand) exposes an editable transcript and lets users print its active prompt. Both describe themselves as suited to frontier models; neither cited README establishes a Sonnet/Haiku improvement. They share a flag name but are different packages. [11][12]

The [dsh-freehand port](https://github.com/overboming/dsh-freehand) supplies a roughly 300-word descriptive prompt, one shell and editable context within DeepSeek Harness. Its documented tests are offline implementation tests, not evidence of improved model performance. [13]

### 5. Useful information may matter more than generic instructions

A separate preprint evaluates task-specific skills in Claude Code on 12 SWE-bench Lite issues and 12 constructed QuixBugs repositories with Haiku 4.5 and Sonnet 5. Its authors report a large lift on the SWE-bench subset, largely from directing the agent to the file requiring repair; no measurable gain appeared on the constructed tasks whose issues already named the affected package. This is a very small, task-specific setting, on older model versions, not a Freehand result. It supports testing accurate repository-specific guidance and warns against treating issue-specific hints as a deployable universal prompt or hiding oracle information in a benchmark. [14]

Another harness study reports that planning had different accuracy and cost effects across its tested models and that specialized tools helped some models less proficient with Bash. Another finds that task-specific harness components can help even capable models on complex repository work. These studies use different models and benchmarks; they are counterexamples to any universal rule that more scaffolding always helps smaller models or always harms stronger ones. [15][16]

## Synthesis & Insights

The available evidence supports a conditional, testable proposition: an inexpensive model might benefit from short, targeted guidance on a hard task, but the useful guidance will depend on its actual failure modes and tool environment. A broad workflow mandate can create additional work, while targeted knowledge can save exploration. A prompt cannot compensate for unavailable tools, a failed test environment or insufficient privileges.

There are at least three separate optimization questions: which task information to load, what tool interface to offer, and how to manage conversation history and caching. They must be varied separately to find the cause of an improvement. The cache tradeoff is especially important: a smaller transcript may reduce context yet invalidate reusable prefixes. Measure billed cache reads, writes, output, retries and total task cost rather than relying on the word count of a system prompt. [10][11]

No source found establishes that “Opus 5.5 intelligence” is a portable numeric boundary. Microsoft presents evidence of a crossover within particular tested model pairs; the GPT-6.2 Sol practitioner result and Haiku-specific results show the practical outcome also depends on model version and workload. [1][2][3]

## Recommendations

### An experimental prompt addition, not a community-proven prompt

Append this to the stock Freehand prompt in a controlled test. It is our proposed synthesis, not quoted from any one community source:

> For coding tasks, first identify the requested outcome and inspect the relevant code and project instructions. Make the smallest change that addresses the cause. For new or changed behavior, follow the project's test requirements; where TDD is required, demonstrate the relevant test failing before implementation, then rerun it after. Run focused checks appropriate to the change, inspect failures, and report what passed or remains unverified. Read only the context needed, but read the exact region before editing. Do not replace required tests, error handling, security or accessibility with shortcuts.

The addition intentionally avoids mandatory planning lists, repeated full-suite runs after every edit, artificial brevity, blanket suppression of reasoning, and “never re-read” rules that could conflict with project instructions. It should be tested, not installed as a universal default. Its wording and applicable TDD rule should follow the governing project, not override it.

### Proposed evaluation

1. Freeze exact Freehand commit, provider, model ID, effort, runtime configuration, tools, permissions, cache pricing and task inputs. Include Sonnet 5.5 and Haiku 5.5; include Opus 5.5 as a reference. Retain versioned native Claude Code comparisons at matching model and effort.
2. Use an untouched, representative task set: easy and hard repository bugs, multi-file changes, constrained long-running tasks and tasks requiring reliable verification. Hold out tasks for final evaluation; do not put solutions or exact target paths in generic instructions unless they would be available in real use.
3. Randomize and pair arms by task, repeat runs, use isolated environments and blinded independent checks. At minimum compare stock Freehand; Freehand plus the candidate addition; and native Claude Code. Add short, single-purpose variants (context discovery, verification, precise editing) to identify what helps. Change only the prompt across Freehand arms.
4. Predefine acceptable completion rate and non-inferiority margin, then evaluate **cost per attempted task and per independently successful task**, including failed attempts, retries, hidden reasoning, tool/API calls, cache writes and any human intervention. Report intervals and per-task wins/losses, not only average score. A pilot can guide sample-size planning; it cannot by itself establish general superiority.
5. Only after prompt comparisons, test extra read/edit tools or compaction as separate factors. When running real code, use a suitable container or VM and protect credentials and network access: Freehand's authors warn the current alpha itself does not sandbox commands. [6]

## Limitations & Caveats

The Freehand paper and several community projects evaluate their own systems. Results are early, task-specific, sometimes post-hoc and not all supported by inspectable run traces. Model names, versions and effort settings differ across studies. The primary Haiku task counts are not percentages, and the direct Sonnet ticket is not a controlled full-Freehand experiment. Scharler's cloud suite saturates, while his longer procedure does not answer whether a shorter addition works. The hypothetical prompt has not been run or measured. We cannot guarantee that public search covered every community conversation.

## Bibliography

[1] Zeng et al., “Freehand: The Bitter Lesson Comes to Agent Harnesses,” v1, 2026. https://arxiv.org/html/2612.02442v1
[2] Huryn, “Terminal-Bench 2.1 · Claude Haiku 5.5,” Mini Harness benchmark and trial links. https://github.com/phuryn/mini-harness/blob/main/benchmarks/terminal-bench-2.1--claude-haiku-5.5/README.md
[3] Huryn, GPT-6.2 Sol Bug Hunt self-report, 7 December 2026. https://teapawt.org/PawelHuryn/status/2129898380646027420
[4] Sorokin, Sonnet and Opus Bash-only ticket experiment, 7 December 2026. https://www.teapawt.org/stas_sorokin_/status/2129952774603317401
[5] Scharler, “The Bitter Lesson for Agent Harnesses,” 7 December 2026; updated 8 December. https://nothans.com/bitter-lesson-agent-harness-freehand
[6] Microsoft, FreeHand repository and safety notes. https://github.com/microsoft/FreeHand
[7] Microsoft, FreeHand usage documentation. https://github.com/microsoft/FreeHand/blob/main/docs/usage.md
[8] Huryn, Mini Harness v1.0.3 prompt source. https://github.com/phuryn/mini-harness/blob/v1.0.3/src/mini/context.py
[9] Pokale, Chisle skill instructions. https://github.com/JayPokale/Chisle/blob/main/skills/chisle/SKILL.md
[10] Pokale, Chisle benchmark report and corrections. https://github.com/JayPokale/Chisle/blob/main/docs/benchmarks.md
[11] Davis, pi-freehand extension. https://github.com/seandavi/pi-freehand
[12] Zhou, pi-freehand extension. https://github.com/xiyanzhou/pi-freehand
[13] Zhang, dsh-freehand DeepSeek Harness port. https://github.com/overboming/dsh-freehand
[14] Pasha et al., “What Makes an Agent Skill Effective?” 8 December 2026. https://arxiv.org/abs/2612.12725
[15] “An Empirical Study of Harness Design for Coding Agents,” 2026. https://arxiv.org/html/2609.20804v1
[16] “Beyond the Model: Demystifying Harness Effects in Software Engineering Agents,” 2026. https://arxiv.org/html/2609.32459v1

## Methodology Appendix

Searches combined the paper and repository name with Sonnet, Haiku, smaller models, prompt, benchmarks, community experiments, GitHub and Reddit; follow-up searches pursued shared prompt implementations and negative findings. Sources were inspected through the research web search and LeanCTX URL reader. Source identities and selected exact evidence anchors are recorded in the accompanying JSONL files; the claim ledger covers the principal quantitative and source-specific findings, not every sentence. Titles and URLs were checked against accessible source pages. Numerical studies were not rerun or independently recalculated from raw trials. Research is a best-effort survey through 10 December 2026, not proof of exhaustive coverage.
