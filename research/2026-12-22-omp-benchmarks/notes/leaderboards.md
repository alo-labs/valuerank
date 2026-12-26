# Pi and Oh My Pi (OMP) on public coding-agent leaderboards and benchmark boards

Research date: 2026-12-22. Scope: public boards, leaderboards and benchmark studies that list Pi or OMP as an agent/harness entry, and the numbers they show against other agents.

Naming used here:
- "Pi" = the minimal terminal coding agent by Mario Zechner (npm `@mariozechner/pi-coding-agent`, repo badlogic/pi-mono, site pi.dev). HarnessTax links its Pi reference to the earendil-works/pi repo.
- "OMP" = Oh My Pi, repo can1357/oh-my-pi (repo description reads "Coding agent with the IDE wired in. Built by Stencil Labs."; npm scope `@oh-my-pi/pi-coding-agent`).
- pi-freehand was not seen on any board. "Freehand" appears once, as an aside in a secondary write-up of the Niklaus board, described as a Microsoft harness; it is not on that board and no link to pi-freehand was established.

---

## KQ1. Which public boards or studies list Pi and/or OMP as a harness entry?

### Takeaway
Plain Pi is a named harness on five public boards or studies with usable numbers (Vals.ai Harness Benchmark, FrontierHarness Eval v1.1, Composio Bench, the Niklaus Harness Leaderboard (secondary source only), and the HarnessTax arXiv paper), and on one Fizeau page where its only row has zero valid runs. OMP appears on one board I could read (FrontierHarness Eval v1.1) and in one vendor blog head-to-head (Composio). No official Terminal-Bench, SWE-bench, Scale SWE-Bench Pro, Letta or Vals TB 4.1 board showed a Pi or OMP row in the text I could retrieve.

### Cited Findings

- **Vals.ai Harness Benchmark** (Vals AI). Harnesses: Claude Code 2.1.332, Codex 0.163.0, Antigravity 1.4.2 (lab-native); Pi 1.5.0 and OpenCode 1.18.29 (third-party). OMP absent. Models: Claude Opus 5.5, GPT-6.2 Sol, Gemini 4 Neon. 155 coding tasks drawn from Code Migration, ProgramBench, SWE-bench Multimodal, Terminal-Bench 4 and Vibe Code Bench, at medium reasoning effort. Page header "Updated 12/9/2026"; changelog entry dated 12/17/2026 says Vibe Code Bench was regraded with a stricter grader (overall scores lowered 1 to 3 points), and the page does not clearly say whether the tables reflect the regrade. Source: [Vals.ai Harness Benchmark](https://www.vals.ai/benchmarks/harness-benchmark) (accessed 2026-12-22, stored copy 08:22 UTC). Numbers come from one WebFetch extraction; re-verify exact decimals before quoting.
- **FrontierHarness Eval v1.1** (run by Runta, which sells sandbox runtimes; write-up dated 2026-11-17). Includes "Pi" 1.4.0 and "Oh My Pi" 18.12.6 among 22 harness configurations across 18 names (also Codex CLI 0.164.0, Claude Code 2.1.308, OpenCode v1 and v2, Hermes Agent, mini-SWE-agent, Antigravity CLI and others). 62 terminal tasks, 4 attempts per cell, 110 harness-model cells, five open-weight models served by Baseten. Source for the board: [FrontierHarness Eval v1.1 write-up](https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/?amp=1) (accessed 2026-12-22). The article links the dashboard (frontierharness.org) and Runta's blog (runta.com/blog/introducing-frontierharness-eval-v1-1/); neither was fetched. Pi and OMP are named without package names.
- **Composio Bench, harness comparison** (Composio). "Pi Agent" (vendor listed as pi.dev) on DeepSeek V4 Pro and GPT-6 Astra; OMP absent. 30 stateful SaaS tool-use tasks, not code editing. Vendor-run; no date beyond "(c) Composio 2026". Source: [composio.dev/bench/compare/harnesses](https://composio.dev/bench/compare/harnesses) (accessed 2026-12-22).
- **Composio blog "Pi vs OMP (Oh My Pi Agent)"** (published 2026-09-01). One-off eval, not a standing board. Pi and OMP both named. Source: [composio.dev/blog/pi-vs-omp](https://composio.dev/blog/pi-vs-omp) (stored copy 2026-12-21 18:54 UTC). Details in KQ2.
- **Harness Leaderboard, Hugging Face Space** (credited to Joel Niklaus in a secondary write-up; v0.1.0 on 2026-11-05, 0.1.1 the next day). "Pi" row present; OMP absent. Primary Space: [huggingface.co/spaces/joelniklaus/harness-leaderboard](https://huggingface.co/spaces/joelniklaus/harness-leaderboard) (stored copy 2026-12-21 19:41 UTC): JavaScript-only, Space restarting, no rows captured. Numbers therefore come only from the secondary write-up, [Pasquale Pillitteri, "Harness Leaderboard" (published 2026-11-07)](https://pasqualepillitteri.it/en/news/30849/harness-leaderboard-coding-agent-harness-ranking) (accessed 2026-12-22). The Space's page title reads "Harness Leaderboard - a Hugging Face Space by harness-hub" while the write-up credits Joel Niklaus at the joelniklaus path; not reconciled.
- **HarnessTax**, arXiv:2612.05657, "How Much Does the Harness Matter for Coding Agents?" Main comparison is Claude Code, Codex CLI and Pi ("Pi coding agent", linked to the earendil-works/pi repo); Cursor CLI is run on a subset only. OMP absent. Paper gives no publication date; arXiv prefix 2612 suggests a December 2026 submission (inference). Source: [arxiv.org/pdf/2612.05657](https://arxiv.org/pdf/2612.05657) (stored copy 2026-12-15 09:30 UTC).
- **Fizeau, Terminal-Bench 2.1 "Harnesses" page** (publisher: Fizeau project, GitHub easel/fizeau; snapshot 2026-05-13). Row "Pi (wrapped by fiz)", gpt-5-4-mini: 0 of 3 on canary, 0 of 3 in each tier, 22 attempts and 0 real (graded) reps. No valid score. Pi version not stated. OMP absent. Source: [easel.github.io/fizeau/benchmarks/terminal-bench-2-1/harnesses/](https://easel.github.io/fizeau/benchmarks/terminal-bench-2-1/harnesses/) (accessed 2026-12-22).
- **Pi Terminal-Bench adapter** (badlogic/pi-terminal-bench). Not a board. A Harbor adapter (import path `pi_terminal_bench:PiAgent`) that runs Pi on Terminal-Bench 2.0. The repo contains no results. Submission route in the README is to send the jobs folder to the maintainers. 30 stars, 7 forks (stored copy 2026-10-05). Source: [github.com/badlogic/pi-terminal-bench](https://github.com/badlogic/pi-terminal-bench) (accessed 2026-12-22).
- **Artificial Analysis (brief; not retrieved)**. Search results show a Pi coding-agent page, "Pi: Coding Agent Index Score, Performance & Price" at https://artificialanalysis.ai/agents/coding-agents/pi, and comparison pages against OpenCode, Codex, Claude Code, mini-SWE-agent, Muse Code and Devin/Fusion CLI. The Pi page fetch failed (client error), so no AA score was retrieved. No OMP page appeared in search. Unverified.
- **GitHub search** (gh CLI, 2026-12-22). Query "oh-my-pi" returned tools and GUIs (for example can1357/oh-my-pi, updated 2026-12-22; nornzach/oh-my-pi-gui; apoc/omp-desktop), no leaderboard repo. Query "pi-coding-agent benchmark" returned one single-machine benchmark, not a leaderboard: [github.com/Danmoreng/qwen3-8-27b-iq3-xxs-vs-bonsai](https://github.com/Danmoreng/qwen3-8-27b-iq3-xxs-vs-bonsai) ("local Pi coding-agent benchmark on an RTX 5080 laptop", updated 2026-10-10). Not examined in detail.

### Inferences
- Pi is a common named harness on third-party and vendor boards. OMP is rare: among the sources read, it appears only on FrontierHarness and in one Composio blog. A broad OMP ranking on public boards is therefore not possible from this evidence.
- Boards name the entry only "Pi" or "Pi Agent"; none names a package. Identity with the Zechner project is likely for Vals, FrontierHarness, Composio, Niklaus and Fizeau, but not confirmed by those pages. HarnessTax does link the Pi repo.
- Version strings differ by board (Pi 1.5.0 on Vals, 1.4.0 on FrontierHarness), so Pi configurations are not interchangeable across boards.

### Gaps
- Official tbench.ai pages (https://tbench.ai/leaderboard and https://www.tbench.ai/leaderboard/terminal-bench/2.1) are client-rendered. WebFetch captured blank table rows with no entry names. Whether Pi or OMP appears there is unknown.
- Snorkel's archived Terminal-Bench 2.0 page says it has 142 entries, but only the top 10 are in the text (no Pi or OMP among them). The other 132 are unseen.
- SWE-bench: swebench.com/bash-only.html returned no rows; swebench.com/verified was not fetched. The SWE-bench/experiments GitHub repo returned HTTP 403 to gh in this session, so its submission folders could not be listed.
- Artificial Analysis Pi page not retrieved.
- Niklaus Hugging Face Space not retrievable; its numbers rest on one secondary write-up.
- FrontierHarness dashboard and Runta's primary blog not fetched.

---

## KQ2. OMP vs plain Pi: direct head-to-head results

### Takeaway
Only two sources compare OMP and Pi directly. Composio's one-off eval (2026-09-01, SaaS tool-use tasks, DeepSeek V4 Flash) has Pi ahead, 20/30 vs 17/30, at about 3.7x lower cost per passing task and about half the median runtime. FrontierHarness Eval v1.1 (2026-11-17, terminal tasks, five open-weight models) shows a tie on pass rate (57.7% vs 57.3%) and near-identical cost per task, with OMP about 3 minutes slower on average. Neither is independent of its vendor, and OMP's own token-savings claims are unverified.

### Cited Findings

- **Composio blog, Pi vs OMP** (published 2026-09-01; Composio ran "our eval"; [composio.dev/blog/pi-vs-omp](https://composio.dev/blog/pi-vs-omp), stored copy 2026-12-21 18:54 UTC).
  - Design: 30 workflows against live apps (for example Slack action items, Sheets approval update, Errand intake, Reimbursement audit, GCal free/busy batch) through Composio's hosted MCP router; DeepSeek V4 Flash for every harness; 900-second timeout; one trial per task; verifier-based grading.
  - Results (Pi vs OMP): passed 20/30 (66.7%) vs 17/30 (56.7%); median runtime 132.2 s vs 272.4 s; mean tokens per task 558,885 vs 742,283; total spend $0.56 vs $1.75; cost per passing task $0.028 vs $0.103. Both passed 16 tasks, both failed 9, Pi alone passed 4, OMP alone passed 1 (16 + 9 + 4 + 1 = 30).
  - Other harnesses in the same eval: Claude Code 16/30, Codex 16/30, DeepAgents 16/30, Hermes 15/30, OpenCode 14/30; an eighth harness is not named. The article ranks OMP second of eight.
  - Article caveats: Pi ran at "high" reasoning, not "max"; 24 of 30 Pi trials used DeepSeek's first-party API rather than OpenRouter; OMP's reasoning and routing settings are not stated. The article describes the result as "genuinely not a crazy win either way." Built-in tools: Pi 4, OMP 31+ (the NeuralTrust relay gives 32).
  - Independent check: [NeuralTrust, "Pi vs OMP" (2026-11-20)](https://neuraltrust.ai/blog/pi-vs-omp) (accessed 2026-12-22) restates the same Composio numbers and says its authors ran no tests. The two summaries agree on every number I compared.
- **OMP project claim, relayed (unverified)**: 61% fewer output tokens than a baseline on matching work with Grok 4 Fast. Baseline not stated. Relayed by NeuralTrust from i-SCOOP (dated 2026-07-07, updated 2026-11-01): https://www.i-scoop.eu/omp-the-terminal-coding-agent-that-turns-your-cli-into-an-ide/ (not fetched).
- **FrontierHarness Eval v1.1** (write-up dated 2026-11-17; [mer.vin](https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/?amp=1), accessed 2026-12-22).
  - Design: 62 terminal tasks (limits from 15 minutes to 8 hours), 4 attempts per cell, so 248 scored trials per model and 1,240 per harness. Harnesses run at defaults with reasoning effort at maximum. Five open-weight models: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3. Trials scheduled with Harbor; each trial in a fresh Runta sandbox. A pass requires the verifier to pass and no reward-hacking flag.
  - Overall: Pi 1.4.0 57.7% (716/1240), $0.563 per task, $0.976 per pass, 31.2 min average. OMP 18.12.6 57.3% (711/1240), $0.564 per task, $0.983 per pass, 34.0 min average. The 5-trial gap is 0.4 points.
  - Per model, pass rate Pi vs OMP: GLM-5.3 56.5 vs 54.4; GLM-5.3-Flash 58.1 vs 58.1; DeepSeek-V4.1-Flash-1017 61.3 vs 57.7; Muse Spark Open 52.0 vs 58.9; Kimi-K3 60.9 vs 57.7.
  - Per model, cost per pass Pi vs OMP: GLM-5.3 $1.551 vs $1.736; GLM-5.3-Flash $0.223 vs $0.273; DeepSeek $0.210 vs $0.250; Muse $1.468 vs $1.212; Kimi-K3 $1.540 vs $1.455.
  - Note: the article's "rank" column is sorted by cost per pass, not pass rate. On pass rate, ZCode (61.9%) and Codex CLI (61.1%) lead.
  - Article caveats: the eval runs on Runta's own sandbox runtime, which the article itself says makes it not independent; 216 trials flagged for reward hacking were scored zero. The article has internal inconsistencies: it calls Claude Code's cost "second-highest" where its table makes it highest; it gives a 6.5-point Alma vs OMP gap where the table gives 6.4; its "76x" scale claim cannot be reproduced from the page; and its section B ("best value per model") names Alma for Kimi-K3 and ZCode for DeepSeek, while the bolded cells in its cost-per-pass table name OMP ($1.455) and OpenCode v1 ($0.177) as cheaper. Treat section B as unreliable.
- **Boards without OMP**: Vals (Pi only), HarnessTax (Pi only), Composio Bench (Pi Agent only), Niklaus (Pi only), Fizeau (Pi row invalid). No public board found that runs OMP and Pi on the same coding tasks with confidence intervals.

### Inferences
- Pass rate: no meaningful separation. FrontierHarness is a 0.4-point tie. Composio's 3-task gap comes from one trial per task on 30 tasks with no intervals; that is within the noise such a design can resolve (my inference).
- Time and tokens: OMP was slower in both sources (Composio median runtime about 2.1x Pi; FrontierHarness about 2.8 minutes more per task on average). OMP used more tokens in Composio (about 33% more per task).
- Cost per pass: Pi was cheaper in both, by about 3.7x in Composio and about 1% in FrontierHarness (where OMP was cheaper on Muse and Kimi-K3 per pass).
- Confounds: Composio's Pi reasoning level and routing differ from OMP's (not controlled). The NeuralTrust relay notes that the Composio workflows test SaaS tool use, so OMP's LSP, debugger and hash-anchored edit features were not exercised. Whether the direction holds for code editing is untested here.

### Gaps
- No public board runs OMP and Pi on the same code-editing tasks with confidence intervals.
- No independent (non-vendor) replication of either result found.
- OMP's token-savings claims (including the Grok 4 Fast figure) are unverified. Composio's separate hashline test, cited in its blog, was not fetched.

---

## KQ3. Pi and OMP vs Claude Code, Codex CLI and other agents: same-model numbers

### Takeaway
Where a board runs Pi next to Claude Code and Codex CLI, Pi is near parity rather than clearly ahead or behind, and the ordering changes with benchmark mix. The clearest Pi lead is Vals' Claude Opus 5.5 row (Pi 63.6% vs Claude Code 58.6%, one model, one board). Pi was among the cheapest harnesses per test or per pass on Vals and FrontierHarness, while Claude Code was the most expensive on FrontierHarness. Boards that run Claude Code and Codex on open-weight models route them through non-native backends.

### Cited Findings

**(a) Vals.ai Harness Benchmark** (fixed model per row; 155 tasks; medium effort; overall = equal-weight mean of five benchmarks; [source](https://www.vals.ai/benchmarks/harness-benchmark), accessed 2026-12-22; single extraction, re-verify)

| Model | Harness | Overall score | Cost per test | Duration per test |
|---|---|---|---|---|
| Claude Opus 5.5 | Pi 1.5.0 | 63.60% (rank 1) | $19.95 | 1h03m |
| Claude Opus 5.5 | OpenCode 1.18.29 | 60.75% | $24.48 | 56m27s |
| Claude Opus 5.5 | Claude Code 2.1.332 | 58.63% | $26.29 | 50m34s |
| GPT-6.2 Sol | OpenCode 1.18.29 | 60.62% (rank 1) | $3.18 | 25m49s |
| GPT-6.2 Sol | Codex 0.163.0 | 59.28% | $1.61 | 17m51s |
| GPT-6.2 Sol | Pi 1.5.0 | 58.29% | $1.33 | 17m37s |
| Gemini 4 Neon | Antigravity 1.4.2 | 54.87% (rank 1) | $7.12 | 42m57s |
| Gemini 4 Neon | OpenCode 1.18.29 | 53.64% | $4.73 | 22m06s |
| Gemini 4 Neon | Pi 1.5.0 | 53.01% | $5.08 | 37m03s |

Vals' headline: for a given model, scores differ by under 6 points across harnesses, but cost per test varies by up to about 2.4x. Pi and OpenCode ran all three models; the lab-native harnesses ran one each.

**(b) HarnessTax** (arXiv:2612.05657; success rate %, Table 6; [source](https://arxiv.org/pdf/2612.05657), stored copy 2026-12-15). Transcribed from PDF text by one WebFetch extraction; verify cells before quoting. Each harness locked to one release per benchmark (Table 40, not visible). Point estimates only; intervals omitted in the extraction.

| Model | SWE-bench Lite (CC / Codex / Pi) | TB2 (CC / Codex / Pi) | TB4 (CC / Codex / Pi) | TB-Science (CC / Codex / Pi) |
|---|---|---|---|---|
| Claude Fable 5 | 97.8 / 96.7 / 96.7 | 75.6 / 72.2 / 71.1 | 28.6 / 42.9 / 33.3 | 14.3 / 21.4 / 25.7 |
| Claude Opus 5.5 | 94.4 / 96.7 / 94.4 | 78.9 / 85.6 / 78.9 | 57.1 / 60.3 / 57.1 | 64.3 / 60.0 / 54.3 |
| Claude Opus 4.8 | 86.7 / 88.9 / 82.2 | 68.9 / 72.2 / 72.2 | 20.6 / 28.6 / 11.1 | 5.7 / 7.1 / 10.0 |
| Claude Sonnet 4.6 | 66.7 / 68.9 / 64.4 | 62.2 / 63.3 / 65.6 | 3.2 / 1.6 / 3.2 | not run |
| Claude Haiku 4.5 | 52.2 / 57.8 / 60.0 | 41.1 / 37.8 / 47.8 | 0.0 / 0.0 / 0.0 | not run |
| GPT-5.6 Sol | 77.8 / 73.3 / 74.4 | 76.7 / 78.9 / 83.3 | 31.7 / 38.1 / 41.3 | 30.0 [21.4] / 17.1 / 20.0 |
| GPT-5.6 Luna | 55.6 / 55.6 / 53.3 | 74.4 / 72.2 / 76.7 | 12.7 / 9.5 / 7.9 | 4.3 [2.9] / 4.3 / 4.3 |
| Kimi K3 | 76.7 / 72.2 / 72.2 | 72.2 / 71.1 / 73.3 | 30.2 / 25.4 / 25.4 | 8.6 / 8.6 / 5.7 |

- Bracketed TB-Science values for Claude Code count benchmark-fetching passes as failures. "Not run" = skipped for budget.
- Unweighted means across the eight model rows (my arithmetic, not the paper's metric): SWE-bench Lite Codex 76.3, Claude Code 76.0, Pi 74.7; TB2 Pi 71.1, Codex 69.2, Claude Code 68.8; TB4 Codex 25.8, Claude Code 23.0, Pi 22.4.
- Method: model held fixed, harness varied; mostly default settings; one harness release per benchmark. Pi has four tools, no subagent feature and no default bash timeout. A refused request ends a Pi run immediately; a refused request ends a Claude Code run unless fallback is set. Headline: median harness tax 1.33x cost across 36 pairings with similar success, reaching 5.1x.
- The paper's own date is not stated. The newest reference access date is 2026-10-30.

**(c) Composio Bench, harness comparison** (vendor-run; 30 stateful SaaS tool-use tasks; one pass fraction per cell; no intervals; [source](https://composio.dev/bench/compare/harnesses), accessed 2026-12-22)

| Harness | DeepSeek V4 Pro | GPT-6 Astra |
|---|---|---|
| Pi Agent (pi.dev) | 56.7% (17/30) | 69.0% (20/29) |
| Claude Code | 50.0% (15/30) | 72.4% (21/29) |
| Codex | 53.3% (16/30) | 75.9% (22/29) |
| OpenCode | 50.0% (15/30) | 69.0% (20/29) |
| Hermes Agent | 56.7% (17/30) | 75.9% (22/29) |
| Command Code | 60.0% (18/30) | 75.9% (22/29) |
| Cline | 56.7% (17/30) | 79.3% (23/29) |
| DeepSeek official harness | 53.3% (16/30) | not shown |

Caveats: the "Overall" block shows 0.0% for every entry and appears unpopulated; denominators are 30 and 29 with no explanation; no trial counts or intervals.

**(d) Harness Leaderboard, Hugging Face** (secondary source only; [Pillitteri write-up](https://pasqualepillitteri.it/en/news/30849/harness-leaderboard-coding-agent-harness-ranking), 2026-11-07, accessed 2026-12-22). Scores average three open models (GLM-5.3-Flash; DeepSeek-V4.1-Flash at low and high reasoning; Recursive's Flint). Benchmarks: Terminal-Bench 2.1 (87 tasks) and DeepSWE v1.1 (111 tasks), three tries per task. No Claude or GPT models.
- mini-swe-agent 51.4%; Kimi Code 50.5%; Hermes Agent 50.3%; **Pi 49.4%**; **Claude Code 49.2%**; Qwen Code 44.7%; **Codex 44.5%**; OpenCode 35.5%; OpenClaw 27.3% (provisional).
- Cost column (header not captured): Pi $0.29, Claude Code $0.52, Codex $0.71, OpenCode $3.35.
- Article caveats: only one operator runs the trials, and no outside party has reproduced them; Claude Code ran with requests translated to the Chat Completions format; Codex ran with web search and multi-agent switched off; OpenClaw's score is provisional because an 8,192-token response limit cut off answers.

**(e) FrontierHarness Eval v1.1** (five open-weight models; 1,240 scored trials per harness; [source](https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/?amp=1), accessed 2026-12-22; secondary write-up)

| Harness | Pass % overall | Pass % by model: GLM-5.3 / GLM-5.3-Flash / DeepSeek-V4.1-Flash / Muse Spark Open / Kimi-K3 | Cost per task | Cost per pass | Avg time |
|---|---|---|---|---|---|
| Codex CLI 0.164.0 | 61.1 | 57.7 / 59.3 / 67.3 / 57.7 / 63.7 | $0.573 | $0.937 | 26.8 min |
| Claude Code 2.1.308 | 58.9 | 54.4 / 56.9 / 68.1 / 52.8 / 62.1 | $0.915 | $1.555 | 41.3 min |
| Pi 1.4.0 | 57.7 | 56.5 / 58.1 / 61.3 / 52.0 / 60.9 | $0.563 | $0.976 | 31.2 min |
| Oh My Pi 18.12.6 | 57.3 | 54.4 / 58.1 / 57.7 / 58.9 / 57.7 | $0.564 | $0.983 | 34.0 min |

- Codex CLI has the highest pass rate of the four on the average and is ahead of Pi on all five models.
- The article notes these are open-weight models served through Baseten, so Claude Code and Codex are not running their native models here.
- Caveats as in KQ2 (Runta's own runtime; article says not independent; 216 flagged trials scored zero).

**(f) Context boards without Pi or OMP** (for scale only, not same-model Pi comparisons): Terminal-Bench 4.0 copy on Developers Digest (23 entries, copied from tbench.ai, "last verified 2026-11-07"): Claude Code Opus 5.5 64.8% ±3.1 (rank 1), Claude Code Sonnet 5.5 61.8%, Codex GPT-6 Astra 58.2% ±2.8, no Pi or OMP. Source: [developersdigest.tech/benchmarks/terminal-bench](https://www.developersdigest.tech/benchmarks/terminal-bench) (stored copy 2026-12-16).

### Inferences
- Pi vs Claude Code flips with the benchmark mix. Vals (Opus 5.5): Pi +5.0 points. HarnessTax (Opus 5.5): tie on SWE-bench Lite (94.4) and TB4 (57.1), tie on TB2 (78.9), and Claude Code +10.0 on TB-Science (64.3 vs 54.3). Vals includes non-terminal tasks (Code Migration, ProgramBench, Vibe Code Bench) that HarnessTax does not.
- Pi vs Codex CLI: Codex ahead on FrontierHarness (all five models; +3.4 on average) and on Vals GPT-6.2 Sol (+1.0). Pi ahead on HarnessTax TB2 average (+1.9 over Codex, my arithmetic) and TB2 GPT-5.6 Sol (83.3 vs 78.9), behind on SWE-bench Lite and TB4 averages.
- Pi vs Claude Code on open models: FrontierHarness Pi -1.2 on average; Niklaus Pi +0.2; Composio Pi +2 tasks over Claude Code on DeepSeek V4 Pro (17 vs 15 of 30) and -1 on GPT-6 Astra (20 vs 21 of 29).
- Cost: Pi cost $0.563 per task against Claude Code $0.915 on FrontierHarness, and $19.95 against $26.29 per test on Vals (Opus 5.5). Claude Code was the most expensive harness in both.
- Every same-model comparison here uses a different task set, model version or harness version, so the numbers should be quoted per board, not pooled.

### Gaps
- No board runs Pi or OMP beside Claude Code and Codex on the same native model with official Terminal-Bench or SWE-bench tasks. FrontierHarness and Composio have all four harnesses, but on open or DeepSeek models.
- OMP has no same-model comparison against Claude Code or Codex on any board read here. OMP appears only in FrontierHarness.
- HarnessTax Table 7 (cost) and Table 40 (release pins) were not visible in the extraction.
- Vals numbers rest on one extraction; HarnessTax cells rest on PDF text extraction; FrontierHarness and Niklaus rest on secondary write-ups.

---

## KQ4. Boards checked with NO Pi or OMP entry, and coverage

### Takeaway
Checked with no Pi or OMP entry in the retrieved text: Vals Terminal-Bench 4.1, Scale SWE-Bench Pro, Letta Context-Bench, Harness-Bench (arXiv 2605.27922), the Developers Digest Terminal-Bench 4.0 copy, the Aider polyglot YAML, the visible top 10 of Snorkel's Terminal-Bench 2.0, and the Harbor TB 2.0 Hugging Face dataset (partial). Could not be checked from the retrieved text: the official tbench.ai pages, the SWE-bench Bash Only rows, the SWE-bench experiments repo, the Artificial Analysis Pi page and the Niklaus Space. Many named boards on the task list were not checked at all (see Gaps).

### Cited Findings

- **Vals.ai Terminal-Bench 4.1** ([source](https://www.vals.ai/benchmarks/terminal-bench-4-1), updated 2026-12-20; stored copy 2026-12-21 13:38 UTC). 66 tasks, avg@3, 8-hour limit per task. Only one harness appears: Mini-SWE-agent, with 46 model rows. Pi, OMP, Claude Code, Codex, OpenCode, Gemini CLI, Cursor, Factory Droid and Antigravity appear only in background text, with no rows. Top row: Mini-SWE-agent with GPT-6.3 Astra at 71.72%, $5.53 per test.
- **Scale Labs SWE-Bench Pro** ([labs.scale.com/leaderboard/swe_bench_pro](https://labs.scale.com/leaderboard/swe_bench_pro); redirected from scale.com/leaderboard/swe_bench_pro_public; accessed 2026-12-22). 25 rows with rank, model and score only. Harness appears as a footnote ("Run with mini-swe-agent harness") on starred rows. No date. Top: Muse Spark 1.1 61.50 ±3.10; gpt-5.4 (xHigh) 59.10 ±3.56; Muse Spark 55.00 ±3.60; claude-opus-4-6 (thinking) 51.90 ±3.61. No Pi or OMP.
- **Letta Context-Bench** ([leaderboard.letta.com](https://leaderboard.letta.com/), last updated Mar 13, 2026; stored copy 2026-12-21 18:34 UTC). Rows are model names only, with no harness column. Filesystem table top: gpt-5.2-codex-xhigh 93%. Letta Code appears only in navigation and in a Feb 17 log entry. No Pi or OMP. Not to be confused with ContextBench (arXiv 2602.05892), which was not checked.
- **Harness-Bench** (arXiv:2605.27922; [source](https://arxiv.org/pdf/2605.27922), stored copy 2026-10-20). Seven harnesses: Claude Code 2.1.220, Codex 0.145.0, OpenCode 1.18.8, OpenClaw 2026.5.26, Hermes 2026.7.20, Goose 1.44.0, Nanobot 0.3.0. No Pi, OMP, Gemini CLI, Cursor or Aider. The arXiv prefix (2605) suggests May 2026, but the text cites August 2026 references, so the fetched version is probably a later revision (inference).
- **Developers Digest Terminal-Bench 4.0 copy** (see KQ3f). No Pi or OMP.
- **Snorkel Terminal-Bench 2.0, archived** ([snorkel.ai/leaderboard/terminal-bench-2-0/](https://snorkel.ai/leaderboard/terminal-bench-2-0/); stored copy 2026-12-21 18:26 UTC; page metadata modified 2026-12-10). 142 entries per the page text; only the top 10 are in the text: NexAU-AHE (GPT-5.5) 84.7 ±2.1; LemonHarness (Multiple) 84.5 ±2.6; Capy (GPT-5.5) 83.1 ±2.1; Codex CLI (GPT-5.5) 82.2 ±2.2; Polaris (Multiple) 82.2 ±2.8; WOZCODE (Claude Opus 4.7) 80.2 ±2.1; TongAgents (Gemini 3.1 Pro) 80.2 ±2.6; LemonHarness 79.9 ±3; SageAgent (GPT-5.3-Codex) 78.4 ±2.2; Droid (GPT-5.3-Codex) 77.3 ±2.2. No Pi or OMP visible. No Claude Code entry visible. Version 2.0; footer lists 2.1, 3.0, 4.0 and 4.1.
- **Harbor Terminal-Bench 2.0 leaderboard dataset** ([huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard](https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard), stored copy 2026-12-16). 445 rows, 89 tasks, one record per task trial; no agent or harness column. Visible submission path "Wecode__GPT-5.5". No Pi or OMP in the roughly 61 rows read. The Hugging Face datasets-server API was refused by the proxy (403), so the full table could not be read.
- **SWE-bench Bash Only** ([swebench.com/bash-only.html](https://swebench.com/bash-only.html), stored copy, timestamp unknown). The page text has no result rows. No Pi or OMP named. mini-SWE-agent is named as the harness for the set.
- **Aider polyglot leaderboard** (raw YAML from github.com/Aider-AI/aider, aider/website/_data/polyglot_leaderboard.yml, 1,856 lines, fetched 2026-12-22). Zero matches for Pi or OMP.
- **tbench.ai official pages** ([tbench.ai/leaderboard](https://tbench.ai/leaderboard), heading "TERMINAL-BENCH 4.1"; [tbench.ai/leaderboard/terminal-bench/2.1](https://www.tbench.ai/leaderboard/terminal-bench/2.1), captions for 4.1 and 2.1), accessed 2026-12-22. Both tables render with blank rows in the text. No entry names are readable, so these boards are unverified, not negative.

### Inferences
- Pi and OMP entries sit mainly on third-party and vendor boards (Vals, Composio, FrontierHarness, Niklaus, HarnessTax). The benchmark-owner boards that could be read (Vals TB 4.1, Scale SWE-Bench Pro, Letta, Snorkel TB 2.0 top 10, Harness-Bench) show no Pi or OMP. "Pi on Terminal-Bench" therefore remains unverified.
- The badlogic Pi adapter for Harbor shows that Pi can be run on Terminal-Bench 2.0 and that a submission path exists, but no published Pi submission was found.

### Gaps

**Named on the task list but not checked (no fetch):** SWE-Lancer; Multi-SWE-bench; SWE-PolyBench; LiveCodeBench-agent; VulcanBench; Argo-Bench; GSO; KernelBench; ReCode; "Bug Hunt" boards; Exgentic; Laude Institute / Harbor registry board; SWE-bench Multilingual; SWE-bench Verified official board (swebench.com/verified, not fetched; the SWE-bench/experiments repo returned 403).

**Surfaced in search but not checked:** Snorkel's Agents Last Exam (computer use); Epoch AI Terminal-Bench and SWE-bench Bash Only hubs; Codesota, llm-stats and benchlm aggregators; Developers Digest SWE-bench aggregator (49 entries on 2 boards); Vals archived SWE-bench pages; Princeton HAL SWE-bench page; imec "harness cost" blog (aistack.imec-int.com/blog/harness-cost); github.com/minghinmatthewlam/openbench; the Medium "coding agent harness comparison 2026" and dev.to comparison posts (blogs, not boards); deepakness.com "Pi agent is just better" (opinion).

**Not retrieved:** Artificial Analysis Pi page; Snorkel TB 2.0 entries beyond the top 10; official SWE-bench rows; Niklaus Space rows; FrontierHarness dashboard and Runta blog; the OMP README benchmark claims (github.com/can1357/oh-my-pi); the i-SCOOP OMP article.

#### Access notes
- gh CLI repo search: worked. `gh api` on SWE-bench/experiments: HTTP 403 ("GitHub access to this repository is not enabled for this session").
- Hugging Face datasets-server API: proxy refused the connection (403) for all five requests.
- Artificial Analysis Pi page: WebFetch client error.
- scale.com: 302 redirect to labs.scale.com, followed.
- Fetches marked "stored copy" are cached copies with the timestamp the tool reported; others were fetched live on 2026-12-22.
- Items resting on one extraction or a secondary source: Vals numbers, HarnessTax PDF cells, FrontierHarness numbers, Niklaus numbers, and Composio board numbers (which I checked for internal arithmetic, not against a second source).
