# Oh My Pi (OMP) and Pi project benchmarks

Scope: benchmark results published by the OMP author (can1357, credited as Can Bölük) and the Pi author (Mario Zechner, GitHub handle badlogic), plus their projects, as of 2026-12-22. Sources were reached through WebSearch and WebFetch only. WebFetch returns a small model's extraction of each page, not raw HTML, so all numbers below are as extracted and were not re-checked against raw pages. GitHub API calls for can1357/oh-my-pi and badlogic/pi-mono were refused for this session ("GitHub access to this repository is not enabled for this session"), so repo contents come only from public github.com pages. Search on hn.algolia.com was blocked by the network proxy (HTTP 403). X/Twitter was not searched. No memory was used.

## KQ1: What benchmarks did the OMP author (can1357 / Can Bölük) run, and what do they show?

### Takeaway
The only substantive OMP-side benchmark is the react-edit-benchmark described in Can Bölük's post "The Harness Problem" (dated 2026-02-12). It covers 16 models on 180 synthetic React bug-fix tasks, three runs each, and compares edit formats (patch, replace, hashline, hashline v2). It is an edit-format test inside one harness, not an agent-versus-agent test. Most results are deltas against patch. Only a few absolute scores appear in the post text, and the per-model table could not be read in full.

### Cited Findings
- Author and date: the post is credited to Can Bölük and dated 2026-02-12. It never names oh-my-pi or Pi. Its only tie to the project is an "omp" link to github.com/can1357/omp. [Can Bölük, "The Harness Problem"](https://stencil.so/blog/the-harness-problem), reached from https://blog.can.ac/2026/02/12/the-harness-problem through a 302 redirect.
- Opening sentence (per extraction): "We improved 15 LLMs at coding in one afternoon." The table lists 16 models. [Can's post](https://stencil.so/blog/the-harness-problem)
- Task set: a random React file gets one synthetic bug (swapped operators, flipped booleans, off-by-one errors, removed optional chains, renamed identifiers) plus a plain-English description. 180 tasks per run, each run three times in fresh sessions (3 x 180 = 540 attempts per model per format, per the extraction's arithmetic). Metric: pass rate per model per edit format. Success is judged by comparing the edited file with the original before mutation; the author argues most fixes simply revert the mutation. [Can's post](https://stencil.so/blog/the-harness-problem)
- Harness: temporary workspace; the prompt is passed in and the comparison runs after the agent stops. Hashline gives each line a short content hash; edits cite those tags, and a changed file makes the edit fail. [Can's post](https://stencil.so/blog/the-harness-problem)
- Cost: "About $300 for benchmarking." Not stated in the post: temperature, model provider, step or time limits, seeds, confidence intervals, significance tests. [Can's post](https://stencil.so/blog/the-harness-problem)
- Stated limitation: "we don't expect 100% success rate here," because a model may write a fix that is not the exact original file. [Can's post](https://stencil.so/blog/the-harness-problem)
- Code and data: the post says "All code, benchmarks, and per-run reports" are at github.com/can1357/omp (packages/react-edit-benchmark). Per-run numbers are not in the post text. [Can's post](https://stencil.so/blog/the-harness-problem)
- Headline and footnote (per extraction): a headline reads "+15pts avg over patch, 16 models." Footnote: "hashline beats patch in 14/16 models; the v2 revision improves further in 12/16"; largest gain GPT-5.1 Codex Mini, 60.0% to 77.5%. [Can's post](https://stencil.so/blog/the-harness-problem)
- Table as extracted. Δ PATCH and Δ REPL are reported as point deltas; TOK as output-token change. The extraction could not confirm the column definitions. "—" means blank in the extraction.

| # | Model | Δ PATCH | Δ REPL | TOK |
|---|---|---|---|---|
| 01 | Grok Code Fast 1 | +64.6 | +4.6 | −49% |
| 02 | MiniMax M2.1 | +41.7 | +10 | −42% |
| 03 | Devstral Medium | +40.5 | +3.8 | — |
| 04 | GLM-4.5 Air | +27 | +0.4 | −17% |
| 05 | GLM-4.7 | +23.3 | +8.3 | −32% |
| 06 | GPT-5.1 Codex Mini | +20.3 | +4.2 | — |
| 07 | Grok-4.1 Fast | +19.2 | +2.5 | −20% |
| 08 | Grok 4 Fast | +17.4 | −0.4 | −61% |
| 09 | Qwen Turbo | +16.6 | −1.7 | — |
| 10 | Claude Sonnet 4.5 | +14.4 | +3.3 | −24% |
| 11 | Claude Haiku 4.5 | +13 | +11.3 | −22% |
| 12 | Gemini 2.5 Flash Lite | +10 | ±0 | — |
| 13 | Kimi K2.5 | +10 | +5 | −26% |
| 14 | Gemini 3 Flash | +8 | +11.3 | −21% |
| 15 | GPT-5.2 Codex | +4.6 | −0.4 | +26% |
| 16 | DeepSeek V3.2 | −5 | −8.3 | +20% |

Source for table: [Can's post](https://stencil.so/blog/the-harness-problem)

- Absolute scores in the prose (per extraction): Grok Code Fast 1 went from 6.7% to 68.3%, which the post ties to patch failures. Gemini 3 Flash reached 78.3% with the technique, 5.0 pp above Google's best attempt. Patch failure rates: Grok 4 50.7%, GLM-4.7 46.2%. MiniMax "more than doubled," with no base number. Grok 4 Fast output tokens fell 61%. [Can's post](https://stencil.so/blog/the-harness-problem)
- Other work the post cites (not run by the author): Aider (a format change moved GPT-4 Turbo from 26% to 59%; GPT-3.5 reached 19% with that format); Cursor (full-file rewrites beat aider-like diffs for files under 400 lines); Diff-XYZ (JetBrains, arXiv 2510.12487: "no single edit format dominates"); EDIT-Bench (arXiv 2511.04486: "only one model achieves over 60% pass@1 on realistic editing tasks"). [Can's post](https://stencil.so/blog/the-harness-problem). The arXiv abstract page https://arxiv.org/abs/2511.04486 appeared in search results; I did not open it.
- oh-my-pi README, under the heading "Every tool, benchmaxxed.": Grok Code Fast 1 "6.7% → 68.3%" (edit format, "Tenfold lift"); Gemini 3 Flash "+5 pp" over str_replace; Grok 4 Fast "−61% tokens"; MiniMax "2.1×" pass rate. It links to the full post and names no task set, sample size, date, or metric definition. [oh-my-pi README](https://github.com/can1357/oh-my-pi)
- Other README performance claims carry no numbers: "fastest in the west" (grep), searches that "return instantly," in-process utilities with "zero fork/exec." [oh-my-pi README](https://github.com/can1357/oh-my-pi)
- The README describes the project as "a fork of Pi by Mario Zechner, rewritten as a coding-first surface," and says "Originally built on Mario Zechner's wonderful Pi, omp adds everything you're missing." [oh-my-pi README](https://github.com/can1357/oh-my-pi)

### Inferences
- The benchmark measures how reliably models produce edits through one edit tool, on one task family (synthetic React bugs with a plain-English prompt). It does not measure end-to-end agent quality, and it does not compare OMP with Pi or other agents.
- The README and the post agree on Grok Code Fast 1 (6.7% to 68.3%) and Grok 4 Fast (−61% output tokens). Both are the author's own claims, so the agreement shows internal consistency, not independent confirmation.
- The post's figures do not reconcile on the extraction's reading. The Δ PATCH column averages about +20 over 16 rows and is positive in 15 of 16, against a headline of "+15pts avg" and a footnote of 14/16. The 6.7 to 68.3 gain is +61.6, not the +64.6 in the table. The README's "+5 pp over str_replace" for Gemini 3 Flash does not match the table's Δ REPL of +11.3. The extraction also notes that the text says "three edit tools" and "four tools (read, edit, write)" while naming three, and the post's first sentence says 15 LLMs while the table has 16. Likely causes are different baselines or hashline v1 vs v2, but the post does not say. Treat the averages and deltas as unresolved.
- Identity: the blog author (Can Bölük), the blog domain (blog.can.ac redirecting to stencil.so), the README footer naming Can Bölük for 2025–2026, the README naming Stencil Labs as builder, and the blog's link to can1357 point to one author. The README does not explicitly tie the name to the GitHub account. The blog links to github.com/can1357/omp rather than can1357/oh-my-pi, probably an alias; not checked.

### Gaps
- Per-model absolute pass rates are missing for most models in the extraction. Only the delta table is available, and its column definitions are unconfirmed. The raw post or the per-run reports are needed.
- The react-edit-benchmark folder (https://github.com/can1357/oh-my-pi/tree/main/packages/react-edit-benchmark) could not be fetched; the fetch tool reported robots_disallowed. Per-run reports, the task list, and harness details are unverified.
- No OMP-side Terminal-Bench, SWE-bench, or other agent-level benchmark result was found in the README or post. The README's other benchmark packages (see KQ4) suggest more suites exist, but I found no results for them.
- Whether the runs used language-server feedback is not in the extracted post text. A third-party summary says Can's setup uses LSP type-error feedback (see KQ5); not verified.
- No release or commit date for the OMP repo appears in the extraction.

## KQ2: What did the Pi author (Mario Zechner) benchmark, and what did he report?

### Takeaway
Mario Zechner's only documented benchmark run is Terminal-Bench 2.0: pi with Claude Opus 4.5, five runs per task for the full run, with results.json sent to the Terminal-Bench maintainers. The post is dated 2025-11-30 and says the run was unfinished. The leaderboard snapshot it shows is dated 2025-12-02 per the extraction. The score and placement appear only in images I could not read, so Pi's leaderboard number is unverified.

### Cited Findings
- Post dated 2025-11-30, titled "What I learned building an opinionated and minimal coding agent." [Mario Zechner's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- The only benchmark in the post is Terminal-Bench 2.0, with pi running Claude Opus 4.5. Rivals are Codex, Cursor, Windsurf, and other harnesses, each running its own model. The rivals' models are not named. [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Full run: five runs per task. The author says this makes the results "eligible for submission to the leaderboard." The task count and scoring method are not described. [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Second run: limited to CET hours, because the author found error rates (and so results) worsen during PST hours. [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Status: unfinished when posted ("This is going to take another day or so to complete."). [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Submission: results.json (linked gist) sent to the Terminal-Bench maintainers. The runner code is in the pi-terminal-bench repo. The gist URL is not in the extraction. [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Scores appear only as images: terminal-bench.png (first run), results.jpeg (pi's leaderboard placement), results2.png (partial CET-only run). The text gives no numeric score for pi. It also does not score Terminus 2, Terminal-Bench's minimal baseline, which the author says is "holding its own against agents with far more sophisticated tooling." [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Cost advice: "I suggest you use your Claude plan instead of pay-as-you-go." Caveat: "Obviously, we all know benchmarks aren't representative of real-world performance." [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Overhead figures (not coding-success benchmarks): pi's system prompt plus tool definitions come in under 1,000 tokens. Playwright MCP is 21 tools and 13.7k tokens; Chrome DevTools MCP is 26 tools and 18k tokens. The author puts these two at "7-9% of your context window." [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Unmeasured comparisons, in the author's words: Claude Code "has turned into a spaceship with 80% of functionality I have no use for"; pi "still flickers less than Claude Code"; pi handles "hundreds of exchanges" in one session, which he "couldn't do with Claude Code without compaction"; Codex tool definitions are "similarly minimal to pi's"; opencode's are "clearly derived from Claude Code's." [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- Repo: "Harbor agent adapter for pi coding agent to run Terminal-Bench evaluations." MIT; 3 commits, 30 stars, 7 forks (as cached). Examples use terminal-bench@2.0 and claude-sonnet-4-5. The owner is named only as "badlogic." [pi-terminal-bench](https://github.com/badlogic/pi-terminal-bench)

### Inferences
- Pi's one documented benchmark result is a single model (Opus 4.5) on Terminal-Bench 2.0, from a run that was still in progress when posted. It cannot be compared with OMP, which has no Terminal-Bench result in these sources.
- Identity: the post at mariozechner.at names pi-terminal-bench as its runner repo and links pi-mono. The npm scope @mariozechner/pi-coding-agent appears in search results. No fetched page states that the GitHub handle badlogic belongs to Mario Zechner, so the link is strong but inferred.

### Gaps
- Pi's Terminal-Bench 2.0 score, rank, and trial count are not in the text. They are in the images and on the leaderboard, which I did not fetch.
- The results.json gist and the leaderboard snapshot were not opened.
- I did not search for later Pi benchmark posts, X/Twitter threads, or the pi-mono repo itself (https://github.com/badlogic/pi-mono). Later Pi benchmark claims are therefore unknown.

## KQ3: Direct comparisons: OMP vs plain Pi, and vs Claude Code, Codex CLI, and OpenCode

### Takeaway
No fetched source compares oh-my-pi with plain Pi on a benchmark, and none runs Claude Code, Codex CLI, or OpenCode as agents. The closest items are Can's edit-format test, which tests models inside one harness (GPT-5.x Codex and Claude models appear as models, not products), and Mario's Terminal-Bench run, which reports pi alone. Statements about Claude Code and Codex from both authors are anecdotal.

### Cited Findings
- OMP README: "omp is a fork of Pi by Mario Zechner, rewritten as a coding-first surface." It gives no benchmark comparison with Pi. [oh-my-pi README](https://github.com/can1357/oh-my-pi)
- OMP README: Claude Code appears only as a `.claude` config folder that omp reads. Codex appears as a `.codex` config import, a provider, and a search backend. No comparison is made. [oh-my-pi README](https://github.com/can1357/oh-my-pi)
- Can's post tests GPT-5.1 Codex Mini, GPT-5.2 Codex, Claude Sonnet 4.5, and Claude Haiku 4.5 as models. It does not name pi, OMP, Claude Code, or the Codex CLI as products. OpenCode appears only in a vendor-policy section. Pi is not mentioned. [Can's post](https://stencil.so/blog/the-harness-problem)
- Mario's Terminal-Bench rivals (Codex, Cursor, Windsurf, other harnesses) are not scored in the text; their figures are in images. [Mario's post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)
- nwyin's study compares replace and hashline edits using gpt-4.1-mini, gemini-3-flash-preview, and qwen3.5-397b. It does not test OMP, Pi, Claude Code, or Codex as products. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)

### Inferences
- "OMP vs plain Pi" has no measured answer in these sources. OMP's own README claims features, not benchmark gains over Pi.
- Extraction-side suggestion, not a claim by the author: Can's patch format resembles Codex's apply_patch, and replace resembles str_replace. Unverified.
- If OMP's measured gains hold, they come from the edit tool and output-token behaviour, which OMP changed, rather than from the whole agent. This follows from the design of the test.

### Gaps
- No OMP-vs-Pi benchmark on SWE-bench, Terminal-Bench, or any other suite was found. The search was limited (three WebSearch queries and seven WebFetch calls, with HN blocked), so absence is not proof.
- No Claude Code, Codex CLI, or OpenCode results from these authors exist beyond the anecdotes above, as far as I found.
- The Terminal-Bench leaderboard was not fetched. It may list Pi next to other agents; I could not check.

## KQ4: Benchmark scripts and data in the two repos

### Takeaway
The OMP repo has benchmark packages (react-edit-benchmark, typescript-edit-benchmark, metaharness with Harbor run storage, and snapcompact with a SQuAD eval suite), and the post says per-run reports are published there. I could not open that folder or list either repo's tree, so no result files were verified. pi-terminal-bench holds runner code and a results viewer but no result data. badlogic/pi-mono was not examined.

### Cited Findings
- OMP README lists: packages/typescript-edit-benchmark ("Edit benchmark suite built on TypeScript source mutations"); packages/metaharness ("Unified benchmark runners, Harbor run storage, REST/SSE API, live dashboard"); packages/snapcompact ("Bitmap-frame context compression package and SQuAD eval suite"); crates/pi-edit (edit engine, code only). None of these links point to result files. [oh-my-pi README](https://github.com/can1357/oh-my-pi)
- The post says "All code, benchmarks, and per-run reports" are at github.com/can1357/omp (packages/react-edit-benchmark). [Can's post](https://stencil.so/blog/the-harness-problem)
- pi-terminal-bench's show-results.js reads a pi-tbench-results/ folder that is not in the repo listing. The README says leaderboard results are sent by emailing the jobs directory to two addresses listed in the README; the repo has no public results archive. [pi-terminal-bench](https://github.com/badlogic/pi-terminal-bench)
- pi-terminal-bench needs a patch to Harbor's installed code before runs: "The fix must be applied before running evaluations." Without it, runs where pi creates /tests may be scored as verifier failures. Harbor is installed unpinned, and no pi version is stated. [pi-terminal-bench](https://github.com/badlogic/pi-terminal-bench)

### Inferences
- metaharness' Harbor run storage suggests OMP runs Terminal-Bench through Harbor, as pi-terminal-bench does. Unverified.
- Because pi-terminal-bench depends on a Harbor patch and unpinned installs, Pi's Terminal-Bench numbers may depend on which Harbor version was used.

### Gaps
- GitHub API access to both repos was refused for this session, so I could not list trees or read files. The fetch tool refused the react-edit-benchmark folder (robots_disallowed).
- badlogic/pi-mono was not examined.
- I found no result data files in any source I could reach.

## KQ5: Has anyone reproduced or disputed the results?

### Takeaway
The one independent test I found is nwyin's edit-bench, posted on DEV on "Mar 23" (the year is not shown; most likely 2026). It partly qualifies Can's hashline claim. On three languages with 20 tasks each and three models, hashline did not reliably beat replace, and it trailed on Python for all three models. The author flags small n and single attempts, and the setup differs from Can's. I found no public reply from Can Bölük or Mario Zechner to this or any other critique.

### Cited Findings
- Post: "Hashline vs Replace: Does the Edit Format Matter?" by nwyin, on DEV, also on nwyin.com. Per the extraction, the author finds neither format reliably better and says hashline is worse on Python and roughly even on TypeScript and Rust. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2); canonical article per the extraction: https://nwyin.com/blogs/hashline-vs-replace-edit-bench/
- Setup: the author's edit-bench uses mutation-based tasks (removed statements, flipped booleans, argument swaps) on Python (hive), TypeScript (oh-my-pi), and Rust (irradiate) code. Models: gpt-4.1-mini, google/gemini-3-flash-preview, qwen/qwen3.5-397b-a17b. 20 tasks per language, one one-shot attempt each. Harness: the author's tau. No LSP feedback. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)
- Results, % pass, replace / hashline, as extracted:

| Model | Python | TypeScript | Rust |
|---|---|---|---|
| gemini-3-flash | 95 / 70 | 80 / 85 | 95 / 90 |
| qwen3.5-397b | 90 / 85 | 85 / 85 | 85 / 90 |
| gpt-4.1-mini | 65 / 50 | 75 / 70 | 45 / 55 |

Source for table: [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)

- My arithmetic from that table: across all nine cells, replace averages 79.4% and hashline 75.6%. By language: Python 83.3% vs 68.3%; TypeScript 80% vs 80%; Rust 75% vs 78.3%. Each cell is 20 tasks, so one task is 5 points.
- Fuzzy matching: across 114 successful and 20 failed replace-mode edits, the fuzzy trim cascade never fired. Of the 20 failures, one was trailing whitespace, about 8 had line numbers inside old_string, and about 11 had made-up content. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)
- Author's conclusions (quoted in the extraction): "Fuzzy matching is a non-problem for current models," and "edit format is not the bottleneck." The Python gap is largest for gemini (95% to 70%). [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)
- Author's caveats: "small n, not statistically rigorous, treat accordingly"; one attempt per task; the hashline numbers come from earlier runs (issue #13), and the settings may not match. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)
- How the article describes Can's work: Can found hashline beating replace-style edits. Can's react-edit-benchmark is JavaScript-only and uses language-server feedback such as type errors. The author adds that "The LSP feedback loop in particular likely confounds." The author did not run Can's benchmark. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2). The extracted text of Can's post does not mention LSP, so this is unconfirmed.
- Data: https://github.com/nwyin/edit-bench (data in issues #13 and #14); tau at https://github.com/nwyin/tau; trace analysis at https://github.com/nwyin/edit-bench/issues/13#issuecomment-4108661427. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)
- Identity flag: the nwyin article links its TypeScript source "oh-my-pi" as https://github.com/nicepkg/oh-my-pi, not can1357/oh-my-pi. Which repo was used is unverified. [nwyin article](https://dev.to/nwyin/hashline-vs-replace-does-the-edit-format-matter-15n2)
- Extraction note: the summarizer says the article's prose ranges (gemini "90%+", gpt-4.1-mini "55-65%") do not match its own table (gemini 70–95%, gpt-4.1-mini 45–75%). Not checked against the raw article.

### Inferences
- The two studies differ in task source, language, LSP feedback, model set, and sample size (180 tasks x 3 runs for Can, vs 20 tasks per cell x 1 run for nwyin). They do not directly contradict each other. The nwyin results do cut against a general hashline advantage and suggest that any advantage depends on language and model.
- Neither study tests agent-level performance (Pi or OMP as products).

### Gaps
- No public response from can1357 / Can Bölük or badlogic / Mario Zechner to nwyin or any other critique was found. GitHub issues, X, and HN threads about Can's post were not checked.
- No independent reproduction of Can's react-edit-benchmark was found.
- Unfetched leads from search results (relevance and numbers unverified): kebbbnnn/hashline (https://github.com/kebbbnnn/hashline); "Hashline Edit Format: How 2-Character Hashes Fixed AI File Editing" (https://oss-website-sigma.vercel.app/blog/hashline-file-editing); "The harness problem is real and the edit tool is where it starts," dev.to (https://dev.to/alexchen31337/the-harness-problem-is-real-and-the-edit-tool-is-where-it-starts-nff); "Model Harness: Edit Format Selection" (https://nirvaxstiel.github.io/Tachikoma-Agent-Skills/research/model-harness.html); arXiv 2604.05100 (https://arxiv.org/html/2604.05100v1); arXiv 2601.11868 (https://arxiv.org/pdf/2601.11868), returned for the Pi Terminal-Bench query, relevance unknown; the Pi docs page (https://agentic-ai.readthedocs.io/en/latest/AgentHarness/pi-dev/); a Pi deep dive (https://flaviocopes.com/pi/); a post titled "Pi: A Better AI Coding Tool, Locked Out" (https://yage.ai/share/pi-coding-agent-locked-out-en-20260518.md), known from its title only.
- Excluded as unrelated: the @dannote/pi-agent npm package (socket.dev result). It is not Mario's pi.
