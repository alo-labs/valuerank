# D4 — Independent / community tests (English)

Lane D4: personal blogs, Substack, Medium, dev.to, Hashnode (none found separate from dev.to — see Queries), Hacker News, YouTube, personal GitHub benchmark repos.
Known items in `../omp-benchmarks/report-final.md` §§2, 6, 7 are marked **known** and not re-researched, except updates marked **update to known**.
Every number below is quoted from the raw source line as fetched (curl raw HTML, HN Algolia API, dev.to API, gh, or built-in browser capture). Where no number was seen, that is stated — nothing is inferred. "How read" distinguishes primary page text from search-result/title-only evidence.

### 8090 Labs — Same Model, Different Harness (DeepSWE v1.1)
- URL: https://www.8090.ai/research/same-model-different-harness (found via built-in browser capture q04)
- Publisher / who ran it; date: 8090 Labs research team; "Published: Oct 9, 2026"
- Harnesses compared: Codex, Claude Code, OpenCode, Pi, DeepSeek harness. Models: GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna, Claude Fable 5.1, Grok 4.6, GLM 5.3 Flash, DeepSeek V4 Flash 0731. Same-model comparison? **Yes** — "We kept each model and its reasoning setting fixed and changed only the harness."
- Task set and size: Datacurve DeepSWE v1.1, "113 real coding tasks"; "Every model ran every task twice in each harness" (113 × 2 × 7 × 5 = 7,900 runs; per pairing "about 226 runs"). Metric: share of graded runs passed; cost per success.
- Headline result, raw source lines: "In the worst case, GLM 5.3 Flash's score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness." / "Claude Fable 5.1 … passed 41% of its runs in Claude Code but 61% in Codex." / "In the DeepSeek harness, GLM passed both runs on 51 of 113 tasks; in Codex, it managed that on only 16." / Cost: "GLM's runs were cheapest in Codex, at $0.22 each, but only 24% of them passed, so each success cost $0.93. In Pi, its runs cost a little more at $0.25, but 58% passed, which brought the cost per success down to $0.43." / Noise rule as printed: "a gap of 9 points or less between two pairings is within run-to-run noise (95% interval)"
- Status: **new**; how read: curl raw HTML; confidence **high**

### HarnessMark by FARISZR — What's the best coding-agent harness?
- URL: https://fariszr.com/benchmarks/ (HN story 50824390, 2026-12-09, 1 point)
- Publisher / who ran it; date: FARISZR (personal site); runs dated 20–28 Nov 2026 in the table
- Harnesses compared: Claude Code, Codex, OpenCode V2, Pi. Models (6): DeepSeek V4.1 Flash 10-17 max, GLM-5.3-Flash max, GPT-6 Luna max, GPT-6.2 Sol xhigh, Haiku 5.5 xhigh, Opus 5.5 medium. Same-model comparison? **Yes** — "holds the model fixed"
- Task set and size: "the same ten DeepSWE v1.1 tasks"; "the mean of three runs for DeepSeek, GLM, Luna and Sol, one run for Haiku and Opus" — 10 tasks × (4 models×3 + 2 models×1) × 4 harnesses. Page claims a downloadable "per-trial dataset (JSON, 560 trials)" (560 = my arithmetic from the stated runs). Metric: tasks passed /10; ten-task cost; cost per solved task.
- Headline result, raw source lines: "DeepSeek V4.1 Flash · 10-17 · max: OpenCode V2 solved the most (8.0 of 10, $1.73). Pi cost the least ($1.49, 7.7 of 10). Claude Code cost ×1.55 the cheapest." / "GPT-6.2 Sol · xhigh: Pi solved the most (8.3 of 10) and cost the least ($13.65 for ten tasks). Claude Code cost ×2.09 the cheapest." / "Haiku 5.5 · xhigh: Claude Code solved the most (6 of 10) and cost the least ($23.56 for ten tasks)." / "Scores varied across runs — DeepSeek · OpenCode V2 solved 10, 8, 6 of ten tasks across three runs."
- Status: **new**; how read: curl raw HTML; confidence **high**

### Surge AI — We Benchmarked Coding Agent Harnesses. Thinking Harder Beat All of Them
- URL: https://surgehq.ai/blog/benchmarking-coding-agent-harnesses (HN 50371340, 2026-11-04)
- Publisher / who ran it; date: Surge AI blog (Nick Heiner, VP of Product). Page shows both "December 18, 2026" and "November 3, 2026" — **conflict recorded, not resolved**; built-in browser capture q01/q02 dates it 3 Nov 2026.
- Harnesses compared: vanilla Claude Code (medium), vanilla Claude Code xhigh, Claude Code + Superpowers plugin, Claude Code + Compound Engineering, Claude Code + built-in /goal + /code-review. I.e. harness/workflow setups around one agent, not different CLIs. Model: Opus 5.5 fixed. Same-model comparison? **Yes** ("We held the underlying model fixed at Opus 5.5, with medium thinking effort for the harness comparisons and xhigh for the additional vanilla run").
- Task set and size: "100 real software engineering tasks" from Surge's sudo L7 benchmark; runs per task not stated in the fetched text. Metric: rubric/task score (0–100, eight dimensions), cost.
- Headline result, raw source lines: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code." / "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions." / "Superpowers improved performance by 2.4 points while increasing cost by just 10%." / "Compound Engineering cost 8× as much as vanilla, without a statistically clear improvement"
- Status: **new** (scope note: same CLI, different harness setups/effort — in scope as harness comparison); how read: curl raw HTML; confidence **high** for quoted lines, **medium** for date

### octomind / octobench — Coding Agent Benchmark: AI Coding Agents on 25 Real Pull Requests
- URL: https://octomind.run/blog/coding-agent-benchmark-real-prs (HN 50219161, 2026-10-24)
- Publisher / who ran it; date: octomind (Don Karter); "July 31, 2026 · updated October 22, 2026"
- Harnesses compared: octomind + glm-5.2, Claude Code + claude-opus-5, Codex + gpt-5.6-sol, OpenCode + glm-5.2. Same-model comparison? **Partly** — octomind vs OpenCode share GLM-5.2; the other two pair vendor models.
- Task set and size: "25 real 2026 pull requests in five languages, graded by project tests" (python, php, rust, c++, js); 1 run per agent per task as presented (25 × 4). Metric: solved (held-out project tests), judge Σ/2500, cost, wall time.
- Headline result, raw source line (scoreboard as printed): "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h" / Summary line: "Octomind with an open model solved 24/25 at half the cost."
- Status: **new**; how read: curl raw HTML; confidence **high**

### imec / aistack — Coding agent harness vs model: token cost
- URL: https://aistack.imec-int.com/blog/harness-cost (HN 49639415, 2026-09-10)
- Publisher / who ran it; date: imec aistack team; "September 2026"
- Harnesses compared: Claude Code, Codex, Pi ("we compared 3 well-known coding harnesses: Claude Code , Codex , and Pi"). Models (2, self-hosted): Qwen3.8-27B (FP8) on 1×H200; GLM-5.3-Flash (FP8) on 4×H200. Same-model comparison? **Yes** — "We ran each harness with its default settings and kept the inference engine configuration identical across all three."
- Task set and size: "We reused the same benchmark of 64 coding tasks we curated from SWE-Bench Pro" — 64 tasks × 1 sweep per harness×model (6 sweeps). Metric: resolved tasks, tokens, wall time, GPU cost.
- Headline result, raw source lines: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models." / Table as printed: "Claude Code Qwen3.8-27B 33/64 (52%) … Codex Qwen3.8-27B 31/64 (48%) … Pi Qwen3.8-27B 28/64 (44%) … Claude Code GLM-5.3-Flash 32/64 (50%) … Codex GLM-5.3-Flash 33/64 (52%) … Pi GLM-5.3-Flash 32/64 (50%)" / Cost: "Using Codex you'd pay $22.8, but using Claude Code as a harness that increases to $45. Pi: $45 as well." (GLM sweep, GPU rental)
- Status: **update to known** — report-final.md §7 lists "The imec blog was not located"; this is that blog post, now read in full. Not previously scored. How read: curl raw HTML; confidence **high**

### Systima — Claude Code Sends 4.7x More Tokens Than OpenCode Before Reading Your Prompt
- URL: https://systima.ai/blog/claude-code-vs-opencode-token-overhead (HN story in Algolia hits; 706 points, 2026-07-12 — highest-scored relevant HN story)
- Publisher / who ran it; date: Systima blog; 12 July 2026
- Harnesses compared: Claude Code 2.1.207 vs OpenCode 1.17.18. Models: "both pinned to claude-sonnet-4-5 , July 2026", reduced matrix re-run on claude-fable-5, "cross-checked on a second model family". Same-model comparison? **Yes**
- Task set and size: T1 "Reply with exactly: OK" (three runs per harness); T2 seeded-file summary; T3 FizzBuzz write-run-test-fix loop; plus "A separate ten-lane benchmark, five runs per harness against a seeded, hash-verified test suite" (quality numbers not extracted — see Gaps). Metric: first-request tokens, cache tokens, whole-task tokens/cost.
- Headline result, raw source lines: "Claude Code used roughly 33,000 tokens of system prompt, tool schemas, and injected scaffolding before the prompt even arrived. OpenCode used about 7,000." / "First-turn payload (calibrated) ~32,800 tokens ~6,900 tokens" (Claude Code / OpenCode) / "on the same task wrote up to 54x more cache tokens than OpenCode" / "A small task that cost 121,000 tokens done directly cost 513,000 tokens when fanned out to two subagents." / Re-run reversal: "the same task took twice the requests and cost roughly 298,000 tokens against OpenCode's 133,000."
- Status: **new**; how read: curl raw HTML; confidence **high**

### TestDino — Harness Overhead Benchmark: 11 Coding Agents Measured (2026)
- URL: https://testdino.com/blog/harness-overhead-benchmark (HN 50099898, 2026-10-15)
- Publisher / who ran it; date: TestDino; "we ran on 11 coding agents in one clean Playwright repo on 8 October 2026"; "Updated Nov 21, 2026"
- Harnesses compared (11): Claude Code, Codex CLI, Cursor, Copilot CLI, Kiro, Cline, Gemini CLI, Qwen Code, OpenCode, Pi, Aider — each with its **default model** (versions/default models in its results table, not extracted in full). Same-model comparison? **No** (each harness's default model).
- Task set and size: 1 trivial prompt × 3 runs ("Each agent ran 3 times and the table reports the median"); prompt "reply with the single word OK". Metric: first-call input tokens (uncached + cache writes + cache reads).
- Headline result, raw source lines: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." / "Pi sent 1,894 tokens on its first call, followed by Aider at about 2,500 and Cline at 5,382. Kiro CLI and Claude Code sent the most at 31,798 and 31,480."  **Conflict recorded**: some secondary summaries (and the page's own earlier framing) give the top figure to Claude Code; the FAQ text as fetched assigns 31,798 to Kiro CLI and 31,480 to Claude Code. Both figures are recorded as printed.
- Status: **new**; how read: curl raw HTML; confidence **high** for quoted FAQ lines, **medium** for per-agent table beyond those quoted

### Trent AI — Claude Code, Codex, Semgrep, CodeQL & Trent vs 28 CWE-Bench CVEs
- URL: https://trent.ai/blog/claude-code-codex-semgrep-codeql-trent-vs-cwe-bench-cve/ (HN 48308084, 2026-05-28)
- Publisher / who ran it; date: Trent AI (Brammert Ottens); May 25, 2026; "Update, November 2026: in part two we ran Cursor with Grok 4.7 on the same CVEs" (part-two numbers not seen)
- Harnesses/tools compared: Semgrep, CodeQL, Claude Code Opus 4.7, OpenAI Codex GPT-5.3, Trent agent. Same-model comparison? **No**
- Task set and size: "28 production vulnerabilities from CWE-Bench" across "21 repositories and 4 vulnerability classes"; "Each tool ran three times." Metric: Detection Rate (right bug type in right file), Category Detection Rate (right type anywhere).
- Headline result, raw source lines: "Right bug type in the right file (Detection Rate): Trent 25%, Claude Code 8.7%, CodeQL 3.7%, Semgrep 3.6%, Codex 1.8%." / "Right bug type anywhere in the repo (Category Detection Rate): Claude Code 65%, Trent 64.3%, Semgrep 42.9%, Codex 17.9%, CodeQL 11.1%."
- Status: **new**; how read: curl raw HTML; confidence **high**

### IBM Research (HF blog) — Same Model, Different Harness: CUGA, Hermes, and Deep Agents
- URL: https://huggingface.co/blog/ibm-research/cuga-harness (HN 50353899, 2026-11-03)
- Publisher / who ran it; date: IBM Research authors on Hugging Face blog; "Published November 3, 2026" (community article)
- Harnesses compared: CUGA, Hermes (Harbor default), Deep Agents. Model: GLM-5.3-flash for all. Same-model comparison? **Yes** — "Every harness used the same open-weight model, GLM-5.3-flash, on the same 90 tasks in 30 scenarios, with one attempt per task." Note setups were not identical (different configs) — authors state this themselves.
- Task set and size: AppWorld, 90 tasks × 1 attempt × 3 harnesses. Metric: TGC (tasks passed), SGC (scenarios fully passed).
- Headline result, raw source lines: "We gave three of them the same open-weight model and 90 AppWorld tasks, and changing the harness moved task completion from 30% to 81%." / Table: "CUGA 81.1 (73/90) 66.7 (20/30) / Hermes 46.7 (42/90) 26.7 (8/30) / Deep Agents 30.0 (27/90) 6.7 (2/30)"
- Status: **new** (scope note: AppWorld agent tasks, not pure coding tasks — included as general agent-harness comparison); how read: curl raw HTML; confidence **high**

### Endor Labs Agent Security League — Claude Fable 5 under Cursor vs Claude Code
- URL: https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result (HN 48578547, 2026-06-17)
- Publisher / who ran it; date: Endor Labs (Luca Compagna); "Updated on June 17, 2026"
- Harnesses compared: Cursor agent vs Claude Code, both with Claude Fable 5. Same-model comparison? **Yes**
- Task set and size: "same 200 real-world vulnerability-fixing tasks"; "We run each combo once per task" (200 × 1 × 2). Metric: FuncPass %, SecPass %.
- Headline result, raw source lines: "72.6% on functional solves and 29% on security solves" (Cursor) / companion Claude Code run: "59.8% FuncPass, 19.0% SecPass" / "The same Fable 5 model is +12.8pp FuncPass and +10pp SecPass under Cursor versus Claude Code."
- Status: **new** (vendor's own Agent Security League board; only this same-model pair quoted here); how read: curl raw HTML; confidence **high**

### FutureOS — Context compaction, measured: FutureOS vs Codex vs OpenCode
- URL: https://future-os-blog.github.io/posts/context-compaction-measured.html (HN 49795948, 2026-09-22)
- Publisher / who ran it; date: FutureOS engineering blog; 2026-08-04
- Harnesses compared: FutureOS (own), OpenCode 1.18.31, Codex (pinned commits given). Same model for all ("on the same model, the same questions, the same call shape" — model name not in fetched headline text).
- Task set and size: 1 long-session compaction scenario per system; "Ask 178 questions that can only be answered from memory" incl. "Eight questions are decoys". Metric: questions still answerable after compaction.
- Headline result, raw source line: "FutureOS retained 147 (83%). OpenCode retained 83 (47%). Codex retained 68 (38%). None fell for a decoy."
- Status: **new**; how read: curl raw HTML; confidence **high**

### Charles Azam — I benchmarked 4 CLI coding agents on an NP-hard optimization problem
- URL: https://charlesazam.com/blog/kiro-benchmark/ (HN 46989453, 2026-02-12)
- Publisher / who ran it; date: Charles Azam personal blog; February 8, 2026 ("AI-edited")
- Harnesses compared: Claude Code (Opus 4.6), Codex (GPT-5.3-Codex xhigh), Gemini CLI (Gemini-3-Pro-Preview), Mistral (Devstral-2) — each with its default model. Same-model comparison? **No**
- Task set and size: 1 unpublished fiber-network optimization problem (532 towers/11 hubs Paris case scored); "Three trials per condition"; "Each agent ran under five conditions" (Base 30 min, Keep improving, Target hint, Go variant, 1-hour variant) → 4 agents × 5 conditions × 3 trials as described. Metric: total fiber length (lower better), valid/invalid output.
- Headline result, raw source lines: "Claude Code (best: 34,061) Codex (best: 37,586) Gemini CLI (best: 41,119) Mistral (best: 53,616)" / "My best after days of C++ was 34,123; given one hour, Claude Code (Opus 4.6) reached 34,061." / "A 7-word target hint improved every agent by 18-30%, and about 15% of all trials produced invalid output."
- Status: **new**; how read: curl raw HTML; confidence **high**

### CogniX (dev.to) — AI CLI Coding Tool Execution Accuracy Benchmark: Claude Code vs Aider vs Cognix on the Same LLM
- URL: https://dev.to/cognix-dev/ai-cli-coding-tool-execution-accuracy-benchmark-claude-code-vs-aider-vs-cognix-on-the-same-llm-3j9f
- Publisher / who ran it; date: cognix-dev (vendor of one contestant, Cognix); "Posted on Feb 23" (2026 in context of tag harvest)
- Harnesses compared: Claude Code, Aider, Cognix. Model: "claude-sonnet-4-5-20250929" for all. Same-model comparison? **Yes**
- Task set and size: 1 task ("add a feature to an existing Python project") × 3 runs each ("run 3 times each"; "n=3 average"). Metric: execution accuracy, lint errors/100 lines, speed.
- Headline result, raw source lines: table "Execution Accuracy 100% / 87.5% / 100%" (Claude Code / Aider / Cognix) and "Code Quality * 4.79 / 1.69 / 0.0" and "Speed 391s / 191s / 864s"; summary "Execution accuracy: Cognix=100%, Claude Code=100%, Aider=87.5%"
- Status: **new** (vendor-run, 1 task — size marked honestly); how read: curl raw HTML; confidence **high** for quoted table

### Orbi (dev.to) — OpenCode vs Claude Code: same model, headless
- URL: https://dev.to/xqliu/opencode-vs-claude-code-same-model-headless-2i0m (author Lawrence Liu, Orbi)
- Publisher / who ran it; date: personal test, "measured … on 2 November 2026"; posted Dec 10 (2026 harvest)
- Harnesses compared: OpenCode 2.2.5, Claude Code 2.1.281 (default) and Claude Code --bare. Model: DeepSeek V4.1 Flash (deepseek-flash) via respective APIs. Same-model comparison? **Yes**
- Task set and size: 27 controlled coding runs total ("all 27 controlled coding runs passed the supplied tests") + 2 one-off permission scenarios tried once each ("Each setting was tried once"). Metric: pass/fail, input tokens per run.
- Headline result, raw source line: "Default Claude Code used 1.9-3.0× OpenCode's input tokens per run; Claude Code --bare used 0.21-0.36× as many."
- Status: **new** (distinct from known Orbi Pi-vs-OMP micro-test, report §2; same author, different test). How read: curl raw HTML; confidence **high**

### 135 coding-agent runs on my own code (dev.to, cross-posted from cybersapien.xyz)
- URL: https://dev.to/thecybersapien/135-coding-agent-runs-on-my-own-code-which-model-which-harness-1fdo ("Originally published at cybersapien.xyz on Dec 10")
- Publisher / who ran it; date: Aditya Aggarwal personal post; Dec 11 (2026 harvest)
- Harnesses compared: Claude Code (with Sonnet 5.5 and Opus 5.5), Pi, OpenCode (latter three with Qwen 4 35B-A3B local). Same-model comparison? **Yes for the Qwen trio** (Pi/OpenCode/Claude Code, same 3-bit model on RTX 5070 Ti)
- Task set and size: "nine fixes I'd merged in October and November 2026"; "I ran each setup three times … That gives each setup 27 attempts and the benchmark 135 in total." Metric: resolved attempts, rubric score, output tokens, minutes per resolved task.
- Headline result, raw source lines (table): "Opus 5.5, Claude Code 78.4 21/27 185,870 6.1 / Sonnet 5.5, Claude Code 77.4 21/27 91,495 3.0 / Qwen 4, Pi 71.3 19/27 258,627 7.1 / Qwen 4, OpenCode 70.4 19/27 633,590 13.6 / Qwen 4, Claude Code 70.0 19/27 777,515 11.6" / "Local Qwen resolved 19 attempts with each harness, but Claude Code used about three times as many output tokens per run as Pi."
- Status: **new**; how read: curl raw HTML; confidence **high**

### Sineframe M3 via dev.to — Same Haiku 5.5 Scores 82% or 65% on MCP Servers: The Harness Decides
- URL (secondary): https://dev.to/madnessbrains_i/same-haiku-55-scores-82-or-65-on-mcp-servers-the-harness-decides-26jj — primary Sineframe M3 publication **not opened** (see leads)
- Publisher / who ran it; date: Sineframe (per dev.to post, Nov 2, 2026 harvest; "On 1 November 2026 Sineframe published numbers from their M3 evaluation suite")
- Harnesses compared: OpenCode 1.19.5, Claude Code 2.1.312, Codex/GPT-6 Luna. Model: Claude Haiku 5.5 (Codex row uses GPT-6 Luna, so not fully same-model). Same-model comparison? **Yes for OpenCode vs Claude Code pair**
- Task set and size: 21 MCP servers (11 non-overlapping + 10 overlapping); attempts per server not stated in the dev.to text fetched. Metric: % passed.
- Headline result, raw source lines: "the same Claude Haiku 5.5 scored 82.0% across 21 MCP servers when driven by OpenCode 1.19.5 and only 65.4% when driven by Claude Code 2.1.312" / "Across the full 21 the totals were 82.0% / 65.4% / 56.5%." / Overlapping set: "OpenCode dropped to 66.3% while Claude Code collapsed to 34.5% and Codex to 17.2%."
- Status: **new**, secondary source; how read: curl raw HTML of dev.to article; confidence **medium**

### Hangar Harness / Model Tests (alvins82.github.io)
- URL: https://alvins82.github.io/hangar-harness-model-tests/ (HN story 2026-09-08, 126 points: "I tested 10 model/harness combinations on the same Three.js task")
- Publisher / who ran it; date: personal GitHub Pages test; date not printed in fetched text (HN date 2026-09-08)
- Harnesses compared: Codex, OMP, OpenCode, DSH / PTC, DSH, Antigravity. Models vary by row (GLM 5.3 Flash Max, Luna 5.6/6 Max, SOL 5.6 Max, Astra 6.0 Max, Qwen 3.8 27B x-high, MiMo v2.6 Pro, Gemini 3.8 Flash High, SOL 6.1 Max). Same-model comparison? **Only for the GLM 5.3 Flash subset** (Codex/OMP/OpenCode rows)
- Task set and size: 1 prompt ("Build a single-page Three.js sci-fi hangar…") × 1 run per combination; page table as fetched has 14 rows — **conflict with HN title's "10 combinations" recorded; table count is what was seen**. Metric: duration, TTFT, tokens, cost, tool calls/errors, opened-in-browser / screenshot-checked (yes/no).
- Headline result, raw source lines: "I've been testing a simple prompt with different model and harness combinations to work out which one produces best results. I do this in /goal mode." / Example row: "GLM 5.3 Flash Max Codex … 9m 0.232s … 457,685 [input] … $0.015278 … Blocked No" vs "GLM 5.3 Flash Max OMP … 30m 14.979s … 1,678,509 … $0.062639 … Yes Yes" (no overall winner printed in fetched text)
- Status: **new**; how read: curl raw HTML; confidence **high** for setup/rows quoted, **low** for any ranking (none printed)

### Ship Harness Bench (grigio) — Same prompt, same model, different harnesses
- URL: https://grigio.github.io/ship-harness-bench/ (+ YouTube https://www.youtube.com/watch?v=tvr_Ii88e_w)
- Publisher / who ran it; date: Luigi (grigio.org / Luigi Tech); HN 2026-09-06; video 2026-08-21
- Harnesses compared: site lists agents incl. Codex, DSH, Jcode and others ("26 agents"); video title: "Ship benchmark with codex, jcode, pi, opencode, dsh". Model: DeepSeek V4 Flash 0731 (site header). Same-model comparison? **Yes** ("Same model, same prompt, different tools")
- Task set and size: 1 prompt (3D ship simulator) × 1 run per agent as presented. Metric: qualitative (live simulators judged in video/site).
- Headline result, raw source lines: "26 agents · same prompt · different results" / Prompt: "Create a beautiful, relaxing, 3D ship simulator for the browser with the sun in the horizon alternating day and night and when you click on the sea the water makes a wave" / Takeaway as printed: "Browser-use is key — A good browser-use tool is one of the most useful skills."
- Status: **new**; how read: curl raw HTML (site) + YouTube watch-page meta (title/author/date/description); confidence **medium** (no numeric scores seen)

### grigio — Same Prompt, Same Model, Wildly Different Results: 5 AI Coding Harnesses
- URL: https://grigio.org/same-prompt-same-model-wildly-different-results-i-put-5-ai-coding-harnesses-to-the-test/ (13 Aug 2026)
- Harnesses compared: Codex, Pi, Jcode, OpenCode, Reasonix. Model: DeepSeek V4 for all ("All of them drove DeepSeek V4"). Same-model? **Yes**
- Task set and size: 1 prompt (jelly-blob browser toy) × 1 run each, YOLO/sandboxed, headless-Chromium checked where available. Metric: qualitative verdicts per harness (no scores in fetched text).
- Headline result, raw source lines: "Each harness was given this identical prompt and set loose in a sandboxed environment, running in "YOLO" mode" / "Five harnesses were tested: Codex … PI agent … Jcode OpenCode Reasonix"
- Status: **new**; how read: curl raw HTML; confidence **medium**

### grigio — Which is the BEST Coding harness for Deepseek V4? opencode vs pi vs jcode vs reasonix
- URL: https://grigio.org/which-is-the-best-coding-harness-for-deepseek-v4-opencode-vs-pi-vs-jcode-vs-reasonix/ (08 Aug 2026)
- Harnesses compared: OpenCode, Pi, Jcode, Reasonix. Model: DeepSeek V4 Flash 0731. Same-model? **Yes**
- Task set and size: 1 task (per fetched summary line); runs not stated. Metric: solved/valid solution, RAM use (video-led; numbers not in fetched text).
- Headline result, raw source line: "Same model Deepseek V4 Flash 0731 tested with different AI harnesses, huge RAM usage difference and only 2 harness were able to find a valid solution for the task."
- Status: **new**; how read: curl raw HTML; confidence **low** (summary line only, body is video embed)
- Related grigio items (same author, lower detail): "Opencode vs Pi: Local LLM Benchmark Results" (15 Mar 2026, https://grigio.org/opencode-vs-pi-local-llm-benchmark-results/) — models Nemotron-3-Nano-30B-A3B, Qwen3.5-35B-A3B, bu-30b-a3b, gpt-oss-20b; "Models with the llamacpp/* prefix were tested with Opencode, while those without it were tested with Pi" (i.e. **not** same-model across harnesses); no numeric table in fetched text. And "Jcode: … vs. OpenCode and Pi" (https://grigio.org/jcode-the-coding-agent-that-raises-the-skill-ceiling-vs-opencode-and-pi/).

### Carlo Capocasa — 3code benches 75% lower token use vs opencode on 10-task SWE-Bench subset
- URL: https://capocasa.dev/3code-benches-75-lower-token-use-vs-opencode-on-10-task-swe-bench-subset (22 July 2026; HN 49002476)
- Harnesses compared: 3code (author's own) vs OpenCode. Model: GLM 5.2 both runs. Same-model? **Yes** — "Same model both runs: GLM 5.2"
- Task set and size: "Small benchmark: 10 tasks, 1 model. I picked 10 SWE-bench tasks"; runs per task not stated. Metric: tokens (via lightllm proxy), solved/failed.
- Headline result, raw source lines: "3code used 75% fewer tokens and solved a task opencode failed." / "3code runs on a quarter of the tokens"
- Status: **new** (vendor-author test); how read: curl raw HTML; confidence **high** for quoted lines

### Voratiq Agent Leaderboard — Which coding agent wins on real work?
- URL: https://voratiq.com/leaderboard/ (HN 46858021, 2026-02-02: "Codex vs. Claude Code vs. Gemini CLI – Agent Leaderboard")
- Publisher / who ran it; date: Voratiq; "Nov 13, 2025 – Jul 31, 2026 · 665 runs · 26 agents" (as printed on page at fetch)
- Harnesses compared: 26 agent rows = model+harness combos (e.g. gpt-5-6-sol-xhigh [Codex], claude-fable-5-xhigh [Claude Code], glm-5-2-max-pi, deepseek-v4-pro-high-pi, kimi-k2-7-code-pi). Same-model comparison? **No** (different models; Pi appears as host for open models)
- Task set and size: 665 runs on "real engineering work" in production codebases; tasks per agent not printed in fetched text. Metric: rating from whose code gets merged, duration, cost.
- Headline result, raw source lines: "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged." / Top rows as printed: "1 gpt-5-6-sol-xhigh 2413 … 31.0m $11.20 / 2 claude-fable-5-xhigh 2292 … 28.9m $23.73 / 9 glm-5-2-max-pi 1821 … 16.8m $1.62"
- Status: **new**; how read: curl raw HTML; confidence **high** for header/table lines quoted

### Daniel Tenner — Claude Code vs Codex, a small test
- URL: https://danieltenner.com/claude-code-vs-codex-a-small-test/ (HN 45395028, 2025-09-27)
- Publisher / who ran it; date: Daniel Tenner personal blog; 27 Sep 2025
- Harnesses compared: Codex vs Claude Code, "same prompt" (models not named in fetched extract). Same-model? **No** (vendor pairings)
- Task set and size: 1 real bug (message ordering in HelixKit) × 1 run each. Metric: qualitative (which found root cause/fix).
- Headline result, raw source lines: "They both got the same prompt:" / "This is not a huge difference, but I have seen this pattern repeat a few times now, and I suspect this is why people are saying Codex has an edge over Claude Code (at least for now…)" — no numeric score seen.
- Status: **new** (1-task test, size as stated); how read: curl raw HTML; confidence **medium**

### Build.ms — Codex vs. Claude Code (Today)
- URL: https://build.ms/2025/12/22/codex-vs-claude-code-today/ (HN 46362178, 104 points, Dec 2025)
- Publisher / who ran it; date: personal blog; Dec 22, 2025
- Harnesses compared: Claude Code (Opus 4.5) vs Codex (codex-5.2-high) — "based on the quality of outputs from Opus 4.5 and codex-5.2-high". Same-model? **No**
- Task set and size: author's ongoing real work (30 min–2 h prompting, 15–20 min runs described); no fixed task set / no repeated-run benchmark in fetched text. Metric: qualitative workflow/productivity judgment.
- Headline result, raw source line: "This post is about the Claude Code and Codex, on December 22, 2025." — **no numeric result seen; not a scored benchmark as fetched**
- Status: **new**, scope unclear (experience comparison, not a measured test); how read: curl raw HTML; confidence **low**

### Andrew Keenan Richardson (Mechanistic Mind, Substack) — Claude Code vs Aider
- URL: https://mechanisticmind.substack.com/p/claude-code-vs-aider (Show HN 43419077, 2025-03-20)
- Publisher / who ran it; date: Substack post; Mar 20, 2025
- Harnesses compared: Aider vs Claude Code, both with Claude 3.7 ("they both allow me to get Claude 3.7's help"). Same-model? **Yes as described**
- Task set and size: author's real codebase use; no task count / repeated runs stated in fetched text. Metric: qualitative review.
- Headline result, raw source lines: "Aider responds faster, and streams its thoughts in real time. Claude Code behaves more like a reasoning model, with multiple steps of internal thinking. Winner: Aider."
- Status: **new**; how read: curl raw HTML; confidence **medium**

### Matt Wigdahl (Substack) — Claude Code vs Codex CLI: Head to Head
- URL: https://mattwigdahl.substack.com/p/claude-code-vs-codex-cli-head-to (HN 45463494, 2025-10-03)
- Publisher / who ran it; date: Substack; Oct 03, 2025
- Harnesses compared: Codex with GPT-5-Codex-high vs Claude Code 2 with Sonnet 4.5. Same-model? **No**
- Task set and size: same spec/prompt templates across runs; runs numbered in text (e.g. "Run 4: Codex CLI with GPT-5-Codex-high"); total task/run count not stated in fetched extracts. Metric: qualitative completion/debugging judgment.
- Headline result, raw source lines: "This is a qualitative evaluation, not a quantitative benchmark analysis. It is, however, a valid apples-to-apples comparison." / "I dusted off the mechanisms I used to do the test and ran them against Codex using GPT-5-Codex-high and Claude Code 2 using Sonnet 4.5."
- Status: **new**; how read: curl raw HTML; confidence **medium**

### Andrea Grandi — Comparing Claude Code vs OpenCode (and testing different models)
- URL: https://www.andreagrandi.it/posts/comparing-claude-code-vs-opencode-testing-different-models/ (HN 44598352, 2025-07-17)
- Publisher / who ran it; date: personal blog; Jul 17, 2025
- Harnesses compared: Claude Code vs OpenCode, subtitle: "(using Sonnet-4, Gemini Pro 2.5, and GPT-4.1)". Same-model? **Unclear** (model×harness pairing not resolved in fetched text)
- Task set and size: 1 real work task ("a simple to medium difficulty" task) given to both. Metric: reliability, code-generation quality, workflow integration (qualitative).
- Headline result, raw source line: "after work I decided to give the same task to Claude Code and OpenCode" — no winner/score in fetched extract beyond subtitle framing.
- Status: **new** (1-task test); how read: curl raw HTML; confidence **low**

### Simon Shine — Benchmarking Claude Code vs. OpenCode on AutoAgents
- URL: https://simonshine.dk/articles/autoagents-claude-vs-opencode/ (22 Feb 2026; via built-in browser capture q07)
- Publisher / who ran it; date: Simon Shine personal blog; Feb 22, 2026
- Harnesses compared: OpenCode CLI vs Claude Code CLI; models GLM-5 vs Claude Opus 4.5 (pairing as tested: "I'm testing both the OpenCode CLI vs. Claude Code CLI, and Z.ai's GLM-5 against Claude Opus 4.5"). Same-model? **No as described** (harness+model both vary)
- Task set and size: 1 integration task (extend AutoAgents with Z.ai support) × 1 run per combo as presented. Metric: speed, test quality (end-to-end vs not).
- Headline result, raw source line (tl;dr): "Claude is considerably faster, but neglects testing. OpenCode's tests were not end-to-end."
- Status: **new** (1-task test); how read: curl raw HTML; confidence **medium**

### Builder.io head-to-head via Nimbalyst — OpenCode vs Claude Code (2026)
- URL (secondary, vendor blog repeating Builder.io): https://nimbalyst.com/blog/opencode-vs-claude-code/ (26 Apr 2026; via built-in browser capture q07) — Builder.io primary **not opened**
- Harnesses compared: Claude Code vs OpenCode. Model: Claude Sonnet 4.5 both. Same-model? **Yes** — "using Claude Sonnet 4.5 on identical tasks across both tools"
- Task set and size: 3 identical tasks (cross-file rename, bug fix, test writing) + total session; 1 run each as presented. Metric: time, tests written.
- Headline result, raw source lines: table "Cross-file rename 3m 6s / 3m 13s; Bug fix ~40s / ~40s; Test writing 73 tests in 3m 12s / 94 tests in 9m 11s; Total session 9m 9s / 16m 20s" / "OpenCode took 78 percent longer overall." / "Speed (same model) 78% slower than Claude Code" (OpenCode column)
- Status: **new**, secondary; how read: curl raw HTML; confidence **medium**

### Pawel Jozefiak (thoughts.jock.pl, Substack) — Claude Code vs Codex CLI vs Aider vs OpenCode vs Pi vs Cursor (2026)
- URL: https://thoughts.jock.pl/p/ai-coding-harness-agents-2026 (HN 50117908, 2026-10-16; "Updated 3 October 2026")
- Publisher / who ran it; date: personal Substack; Apr 15, 2026, updated Oct 3, 2026
- Harnesses compared: Claude Code, Codex CLI, Aider, OpenCode, Pi, Cursor (documented capabilities + dated usage notes)
- Task set and size: **no benchmark run for the update** — raw line: "I have not run a new six-tool benchmark for this update." Original April notes are usage experience, not a scored task set in fetched text.
- Headline result, raw source line: "For the setup described in my original article, Claude Code was my choice for longer agent tasks." — **no numeric result; recorded to prevent recounting as a benchmark**
- Status: **new** (negative result: not a test); how read: curl raw HTML; confidence **high**

### cli-arena (dev.to, littlepig) — Why Most AI Coding CLI Benchmarks Are Broken
- URL: https://dev.to/p12bbbb/why-most-ai-coding-cli-benchmarks-are-broken-and-how-i-built-cli-arena-to-fix-mine-2ld7 (Dec 7, 2026 harvest)
- Publisher / who ran it; date: personal dev.to post; Dec 7 (2026)
- Harnesses compared: Codex CLI, Claude Code, Antigravity (agy) (+ custom adapters). Models pinned per-competitor in arena.toml (not a single shared model).
- Task set and size: tool announcement; motivating failure was 1 bug-fix task run with mismatched tiers. No results table in fetched text. Metric: (tool enforces) explicit CLI·model·effort flags, fresh git repo per run.
- Headline result, raw source lines: "Halfway through checking the logs, I realized Codex had quietly picked up gpt-6-luna from my local ~/.codex/config.toml while the other two were running flagship models." / "cli-arena is a pure Python 3.11+ standard-library tool"
- Status: **new** (benchmark tool, results not seen); how read: curl raw HTML; confidence **medium**

### YouTube (known) — Pi vs OpenCode vs Oh My Pi: Same Model, Who Wins? [ZCODER]
- URL: https://www.youtube.com/watch?v=aDHajKImwEw
- Publisher / who ran it; date: ZCODER; uploadDate "2026-12-10T05:42:14-08:00" (page meta)
- Harnesses compared: Pi, OpenCode, Oh My Pi (OMP). Model: DeepSeek V4.1 Flash. Same-model? **Yes**
- Task set and size: per report-final.md §2: "3 jobs, 37 checks, 1 run each" — not re-verified here beyond meta. Metric: checks passed, time, cost, tokens (per known report).
- Headline result, raw source line (this lane, watch-page meta description): "Pi vs OpenCode vs Oh My Pi (pi agent / pi coding agent / oh-my-pi / omp / opencode / open code) on the same model, DeepSeek V4.1 Flash: all three passed all …" (truncated in meta)
- Status: **known** (report §2, YouTube race); update only: title/author/date above. How read: curl YouTube watch page (JS shell; meta only); confidence **medium**

### YouTube — Qwen 3.8 Flash in 8 Coding Harnesses: The Fair Retest [Otis's AI Lab]
- URL: https://www.youtube.com/watch?v=V8M9uXxAsP0
- Publisher / who ran it; date: Otis's AI Lab; uploadDate "2026-11-13T12:18:32-08:00"
- Harnesses compared: 8 coding harnesses (title); description adds: "NEW: I gave 14 AI coding harnesses the same Q…" (truncated in meta — **8 vs 14 conflict in title/description as fetched**). Model: Qwen 3.8 Flash. Same-model? **Yes per title/description**
- Task set and size: **not seen** (no transcript/timestamps extracted; watch page is JS shell). Metric: unknown from meta.
- Headline result, raw source line (title): "Qwen 3.8 Flash in 8 Coding Harnesses: The Fair Retest"
- Status: **new**, title-only evidence; how read: curl raw HTML meta; confidence **low**

### YouTube — Claude Code vs Codex: The Decision That Compounds… [Nate B Jones]
- URL: https://www.youtube.com/watch?v=09sFAO7pklo (HN 47281009, 2026-03-06)
- Publisher / who ran it; date: AI News & Strategy Daily / Nate B Jones; uploadDate "2026-03-06T07:00:02-08:00"
- Harnesses compared: Claude Code vs Codex. Same-model? **No** (vendor pairings implied)
- Task set and size: **not seen**; description links a Substack piece whose slug reads "same-model-78-vs-42-the-harness-made" (URL slug only — **not** treated as a verified number).
- Headline result, raw source line (title): "Claude Code vs Codex: The Decision That Compounds Every Week You Delay That Nobody Is Talking About"
- Status: **new**, title-only; how read: curl meta + HN Algolia; confidence **low**

### YouTube search results (title-only leads, no numbers seen)
For the following, evidence in this lane is **YouTube search-results HTML only** (videoId + title parsed by curl); no watch-page numbers, task counts, or transcripts were read. Each is a lead for other lanes/captures, not a verified benchmark entry:
- "Harness Arena (Fully Tested): This NEW Benchmark TESTED Every AGENT HARNESS" — aL4eepffdjM
- "Claude Code vs Codex vs Pi: Which Coding Agent Wins?" — 4R8qZGtEnAE
- "Cursor vs Claude Code vs Codex AI Coding Agents: 10-Round SHOWDOWN" — fGDZybX81Pk ("Round 1: Price to start" chapter seen in one search scrape)
- "Pi Agent vs OpenCode: Same Qwen 3.8 Model, Completely Different Results" — fvIVGmwgk4w
- "Codex vs OpenCode vs Pi Agent: Who Wins?" — csqd5H6Oyrs
- "Claude Code vs Codex - Real Cost & Performance Test (2026)" — qcEkQEZdEyM
- "100 Hours Testing Deepseek Harness vs. Claude Code. What You Need to Know." — UsfCe5fJK6A (chapters incl. "Speed Test: Deepseek vs Claude", "Quality Test: Same Model" seen in search scrape)
- "BEST Harness for AI Agents - Claude Code vs Codex vs OpenCode vs Hermes vs Pi" — 90IwFt9w088
- Status: **new** (discovery leads); how read: curl https://www.youtube.com/results?search_query=…; confidence **low**

### GitHub repo — tufantunc/harness-benchmark
- URL: https://github.com/tufantunc/harness-benchmark (gh: 2 stars, pushed 2026-10-30)
- Publisher / who ran it; date: repo owner; leaderboard at https://tufantunc.github.io/harness-benchmark/ (not fetched)
- Harnesses compared: "Benchmark coding agent harnesses (opencode, pi, and more) against each other using an identical LLM" (README). Default model GLM 5.2 via ZAI. Same-model? **Yes by design**
- Task set and size: Aider Polyglot; "MVP scope Python (34 exercises) + JavaScript (49 exercises)"; "Repetitions 3 (configurable)"; Docker per (harness × task × repetition); inspect-ai. Metric: success, tokens/USD, tool/API calls, duration, diff/lint.
- Headline result, raw source line (README): "Two agent harnesses run the **same model** on the **same tasks** in **isolated Docker containers**. The only variable is the harness itself" — **no results numbers seen** (leaderboard page not fetched)
- Status: **new**; how read: gh api repos/.../readme (base64-decoded); confidence **medium**

### GitHub repo — usamadar/coding-agent-benchmark
- URL: https://github.com/usamadar/coding-agent-benchmark (gh: 6 stars, pushed 2026-03-07 per API `pushed_at` in search listing dated 2026-09-24 — **date conflict between search-index updatedAt and repo pushed_at as displayed; pushed_at preferred**)
- Publisher / who ran it; date: repo owner
- Harnesses compared: "Default agents: Claude Code (`claude-opus-4-6`) and Codex CLI (`gpt-5.4`)" (configurable). Same-model? **No by default**
- Task set and size: "11 tasks spanning multiple languages and categories" (bugfix/feature/scratch/refactor/multifile; listed 00–10 in README); hidden tests per task. Metric: "Test pass rate (correctness)", "Wall-clock time".
- Headline result, raw source line (README): "The harness runs each configured agent against a set of isolated coding tasks, then executes hidden test suites to score the results. Agents work in temporary workspaces and never see the tests" — **no results numbers in README as fetched**
- Status: **new**; how read: gh api readme; confidence **medium**

### GitHub repo — mrexodia/harness-benchmark (fishing game, blind rating)
- URL: https://github.com/mrexodia/harness-benchmark (gh: 2 stars, pushed 2026-11-22; "[Slop] Blindly compare harnesses with a pixel-art fishing game")
- Publisher / who ran it; date: repo owner; idea credited in README to "Otis' AI Lab, in this video" (youtube.com/watch?v=V8M9uXxAsP0 — cross-ref above)
- Harnesses compared: pluggable `harnesses/<name>/` (example: `./hc run --harness pi`); providers pluggable. Same-model? **By configuration** (provider sets model) — no fixed pairing seen.
- Task set and size: 1 task (pixel-art fishing game); schedule example "blocks 8" interleaved; blind human rating after runs (`rating/prepare.py`, `rating/report.py --functional-only`). Metric: functional evaluator (Playwright) + blind ratings.
- Headline result, raw source line (README): "The idea of comparing coding agents on a pixel-art fishing game comes from Otis' AI Lab" — **no scores seen**
- Status: **new**; how read: gh api readme; confidence **medium**

### GitHub repo — HangYu8123/MiHaCoBench
- URL: https://github.com/HangYu8123/MiHaCoBench (gh: 42 stars, pushed 2026-07-19)
- Publisher / who ran it; date: repo owner
- Harnesses compared: any harness command via `--run-harness "claude -p 'Read TASK.md and implement it' …"` (example). Scores "model–harness configurations, not models in isolation" — i.e. a task suite + grader for others to run harnesses on. Same-model? **Depends on operator**
- Task set and size: "It ships 95 tasks across 11 categories, each graded by an independent pytest grader" (badge: "tasks-95"). Metric: weighted pytest pass score (RUBRIC.md authoritative, not fetched).
- Headline result, raw source line (README): "**A Python coding benchmark that scores model–harness configurations, not models in isolation.**" — **no comparative results seen**
- Status: **new**, scope unclear (task suite enabling harness comparison; no published multi-harness results seen); how read: gh api readme; confidence **medium**

### GitHub repo — Prism-Shadow/penguin-harness-benchmark
- URL: https://github.com/Prism-Shadow/penguin-harness-benchmark (gh: 20 stars, pushed 2026-12-17; "PenguinHarness Benchmarks + Leaderboards")
- Harnesses compared: PenguinHarness (single harness) vs published baselines per benchmark package. Same-model? Varies by package.
- Task set and size (README table): SWE-bench Lite "300 tasks", SWE-bench Verified "500 tasks", DeepSWE v1.1 subset, Terminal-Bench-Science 0.1 CPU subset, Data Analysis Bench subset, AutomationBench subset — Harbor adapter.
- Headline result, raw source line: "This repository holds the Evaluation Center's packages, shared Harbor adapter and experiments for PenguinHarness" — **no comparative numbers extracted**
- Status: **new**, scope unclear (single-scaffold track with upstream comparisons; include per brief rule); how read: gh api readme; confidence **low**

### GitHub repo — d1-m4ss/harness-benchmark
- URL: https://github.com/d1-m4ss/harness-benchmark
- Status: **known** (report §6: "Codex, Pi, Claude Code and OpenCode on 2 to 4 tasks", marked not re-checked there). This lane only confirms via gh search listing: "Benchmarking AI coding agent harnesses (Codex, Pi, Claude Code, OpenCode) while holding the model constant." No new numbers read; do not double-count.

### Capture-only / secondary leads (built-in browser capture; primary not successfully opened in this lane)
These have numbers **only as capture snippets claim them**; each is recorded with its source as "built-in browser capture qNN" and confidence low. They must not be cited as verified until the primary is read:
- **Kimchi — Same Model, Different Results** (capture q04): "Same model, same 89 tasks, same benchmark. The harness made a 13-point difference." Primary kimchi.dev blog URL guessed in this lane returned 404 ("This page has fermented away"); exact URL unknown.
- **Gabriel (dev.to) — Same Model, Different Coding-Agent Harness: Scores Mostly Held, Cost Moved Up to 3x** (capture q04, dated 25 Oct 2026). Slug guessed in this lane → 404; author article list via dev.to API did not surface it in first 20 (author publishes hourly).
- **benchgen.com — Best Coding Agent Harness 2026: Same Model, 14 Harnesses, Up to 11 Points Apart** (capture q04). Guessed URL → 404; likely vendor/SEO content — verify primary before use. Also capture q01: "Harness-Bench | 106 oracle-checkable tasks × 6 harnesses × 8 models = 5,088 trajectories | 23.8-point gap between best harness (…" (truncated in capture; Harness-Bench itself is likely another lane's item).
- **Medium (Aditya Inamdar) — Same Model. Different Harness. 68% to 88%.** (capture q04): "Eight different harnesses, the same 25 tasks, the same model underneath. The success rate went from 68% to 88%." Primary Medium URL not retrieved in this lane.
- **Morph — Aider vs Claude Code** (capture q08): "Claude Code scored 55.5% but required 745 seconds and 397K tokens" and "Claude Code uses 4.2x more tokens than Aider on the same tasks, but its code works without human edits 78% of the time (vs. 71% for Aider)." Primary returned HTTP 429 in this lane; underlying task set unknown — treat as unverified secondary claim, possibly repeating another test.
- **Efraingaray — Claude Code, Codex, OpenCode, OpenClaw, Hermes, mini…** (capture q06): "No difference between two harnesses survives the multiple-comparison correction. OpenCode was the cheapest and fastest; Raven, the most…" (truncated). Homepage fetched; article URL not located.
- **LogRocket — I benchmarked Claude Code and OpenCode on a heavy…** (capture q07): "OpenCode had the cleaner run in this benchmark. It finished faster…" Guessed slug → 404.
- **PR Arena** (capture q05): "#1 OpenAI Codex 9,992,845 ready / 10,426,521 all PRs 91.2% Success Rate" — large-scale PR-merge leaderboard lead; not opened in this lane (likely other lanes' territory).
- **Sineframe M3 primary** (see dev.to entry above): numbers reported second-hand; sineframe primary not opened.

---

### Addendum from captures q09–q12 (arrived during this run; primaries not opened except where stated)

- **Bito AI — Claude Code vs Cursor/Grok Build vs Codex: same Opus** (built-in browser capture q09): "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89…" — task set/runs/model-effort not in capture; primary bito.ai page not fetched in this lane. Status: new (capture-only); confidence low.
- **aimec.io — AI Coding Agent Benchmarks: Cursor vs Claude Code vs Codex** (built-in browser capture q09, 22 Sept 2026): "Codex completed 47 autonomously for an 87.0% success rate, compared with 33 for Claude Code, or 61.1%." (47/54 and 33/54 implied by the percentages as printed — task count itself not in capture.) Status: new (capture-only); confidence low.
- **Reddit r/AI_Agents benchmark thread** (built-in browser capture q09, snippet only): "The highest combined score was achieved by Cursor + Claude Opus 4.6 (0.75). GPT-Codex-5.2, reached 0.677." Reddit behind login wall — **not opened**; recorded as capture snippet only.
- **gabrielanhaia (dev.to) — Coding Agents Pass Up to 91% of Tasks** (built-in browser capture q11, 14 Oct 2026): "LSCBench gave six coding agents 450 tasks that never mention security. Up to 91.3% of tasks got working code. At most 25.1% got secure code." Exact dev.to URL not located (author publishes hourly; pages 2–3 of `/api/articles?username=gabrielanhaia` searched in this lane without a match). Status: new (capture-only); confidence low.
- **Elith — Coding Agent Costs Depend on the Harness** (built-in browser capture q12, 9 Dec 2026): snippet is garbled/truncated ("On all four benchmarks, Pi sat no other setup beat it on both cost from USD 0.93 to USD 2.84, or 3.0×. The success rate went from 63.3% to 60.0…") — **numbers not usable as quoted**; recorded as lead only, primary not opened.
- **Codesota — SWE-bench side-by-side of 14 autonomous coding agents** (built-in browser capture q10): "Side-by-side comparison of 14 autonomous coding agents on SWE-bench Verified: cost per task, headline score, sandbox model, iteration loop, license." Aggregator page; not opened in this lane; likely overlaps other lanes' SWE-bench items — trace to primaries before counting.
- **AI Engineering from Scratch — The Autonomous Coding Agent Landscape (2026)** (built-in browser capture q10): "Claude Sonnet 4.5 on SWE-agent v1 scored 43.2% on SWE-bench Verified; the same model inside Cline's autonomous scaffold scored 59.8%." Secondary claim, primary not opened.

## (a) Leads found but could not open, with exact errors

- https://github.com/dorukardahan/benchmark-gap — curl: `HTTP Error 404: Not Found` (HN 47901387: "The Benchmark Gap: 1,472 runs show coding-agent context changes outcomes"). Repo may be renamed/private; 1,472-run claim is therefore **unverified**.
- https://github.com/promptdriven/pdd/blob/main/research/omlx-qwen38-pi-deepseek-harness-2026-08-23/README.md — curl: `HTTP Error 404: Not Found` (HN 49432433: Pi vs DeepSeek Harness, Qwen3.8-27B). Branch/path as linked did not resolve via curl.
- https://harnessindex.dev (HN 50990549: "Harness Index (264 Docker runs across 8 coding agent harnesses)") — HTTP 200 but JS-only: stripped text 71 chars ("Which coding agent actually fixes broken repos?"); no numbers readable by curl.
- https://www.morphllm.com/comparisons/aider-vs-claude-code — `HTTP Error 429: Too Many Requests`.
- https://blog.logrocket.com/benchmarked-claude-opencode-heavy-refactor/ (guessed slug) — `HTTP Error 404: Not Found`.
- Guessed capture-lead URLs (slugs were guessed because captures truncate URLs): dev.to gabrielanhaia slug, kimchi.dev/blog/same-model-different-harness-89-tasks (site returned its own 404 page), benchgen.com slug, prompt2bot.com/blog/the-harness-tax-bench, agentconn.com slug — all HTTP 404 as fetched. Exact URLs remain unknown.
- YouTube watch pages (curl): HTML is a JS shell (~200 chars of stripped text); only `<meta og:title/description>`, uploadDate, author extracted. No transcripts/descriptions beyond meta were read. Search pages (results?search_query=) **did** answer (1.7 MB HTML, titles+IDs parsed).
- dev.to search endpoint `https://dev.to/search/feed_content?per_page=60&search_fields=<q>&class_name=Article` returned **13 bytes** for every query attempted (empty/unusable); dev.to tag API was used instead.
- GitHub code search for Harbor/Terminal-Bench adapters returned mostly single-agent submissions (e.g. BitterSecurity/Decepticon `benchmark/terminal_bench/run_full.sh`, PraisonAI example, ROMA installer) — no multi-harness comparative results read from code search in this lane.
- Reddit/X/Lobsters: not attempted beyond capture snippets (login/bot walls per report §7; captures q03/q05/q07 contain Reddit snippets only).
- Floatboat harness-benchmark news page (HN 49256231) fetched but is a Chinese vendor media brief recycling other blogs' percentages ("57.1×", "+23.6%" DeepSWE etc. without primary task data in fetched text) — **not entered as a benchmark** to avoid double-counting recycled claims.
- Systima quality section: the "ten-lane benchmark, five runs per harness" pass rates exist in the article ("reported in the quality section") but were not extracted in this lane — numbers unseen, not inferred.

## (b) Search queries / APIs used (do not repeat)

- **HN Algolia** `https://hn.algolia.com/api/v1/search` and `/search_by_date` with `tags=story&hitsPerPage=100` for each of: "coding agent benchmark", "harness benchmark", "claude code vs codex", "codex vs claude code benchmark", "gemini cli vs", "opencode vs", "aider vs claude code", "cursor vs claude code benchmark", "terminal-bench", "swe-bench agent", "agent harness", "same model harness", "coding agents compared", "I tested coding agents", "claude code vs gemini", "coding agents benchmark", "agent shootout", "harness comparison coding" → 1,149 unique stories (work/D4/hn_all.json; filtered list work/D4/hn_filtered.json). All returned HTTP 200.
- **dev.to API** `https://dev.to/api/articles?tag=<t>&per_page=100` for tags: claudecode, codex, aider, opencode, agents, ai, benchmark, codingagents, geminicli, cursor → 797 unique articles (work/D4/devto.json). Search endpoint above failed (13 bytes). Also `/api/articles?username=gabrielanhaia`.
- **Medium RSS** `https://medium.com/feed/tag/<tag>` for: claude-code, ai-agents, coding-agents, llm, codex, opencode, aider, benchmarking → HTTP 200 each; only latest ~10 items/feed, mostly non-benchmark; the one relevant Medium item in this lane came via captures/HN (Cursor vs Claude Code vs Codex Medium post HN 49268187 was not separately fetched).
- **gh** (read-only): `gh search repos` for "coding agent benchmark", "harness benchmark", "coding harness benchmark", "agent-bench", "harness-index", "claude code vs codex benchmark", "harness leaderboard coding", "terminal-bench harness"; `gh search code` for "harbor terminal-bench" and Terminal-Bench harness code; `gh api repos/<owner>/<repo>/readme` for tufantunc/harness-benchmark, usamadar/coding-agent-benchmark, mrexodia/harness-benchmark, HangYu8123/MiHaCoBench, Prism-Shadow/penguin-harness-benchmark (+ metadata for d1-m4ss/harness-benchmark). Note: `gh search repos --json` errored in this shell (empty stdout → JSON decode error); plain-text listing form worked.
- **YouTube** (curl): `results?search_query=` for "coding agent harness benchmark", "claude code vs codex benchmark", "pi vs opencode vs codex benchmark" (titles+IDs parsed); watch pages for aDHajKImwEw, tvr_Ii88e_w, 3DklR44DHnM, 09sFAO7pklo, V8M9uXxAsP0, WKBzcpU88zo (meta only).
- **Built-in browser captures**: captures/q01–q12 read in full (INDEX.txt re-checked near end; q05–q08 and q09–q12 arrived during this run). Capture-sourced claims are marked "built-in browser capture" above.
- Scratch/raw fetches: work/D4/ (hn_all.json, devto.json, medium_*.xml, raw_*.html, txt_*.txt, yt.html, yt_search_*.html).
