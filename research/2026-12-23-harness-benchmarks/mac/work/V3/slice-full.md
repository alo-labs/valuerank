### AIMultiple A-CODE-CLI / AI Coding Benchmark (agentic CLI + editors)
- Primary URL: https://aimultiple.com/agentic-cli
- Other URLs traced to it: https://aimultiple.com/ai-coding-benchmark
- Publisher / date (lane line, verbatim): Publisher: AIMultiple. Verbatim: "We benchmarked the leading tools across 10 real-world web development scenarios, performing ~600 atomic validation checks per agent and more than ~5,000 total automated test executions" (CLI page). Combined page verbatim: "more than 9,600 total automated test executions" (different count — record both; combined page includes editors).
- Harnesses / models (lane line): Harnesses compared: CLI board (11): opencode, grok-build, claude-code, junie, kiro-cli, gemini-cli, forge, codex, cline, goose, aider. Combined board adds editors: Cursor, Kiro IDE, Antigravity, Roo Code, Replit, Windsurf (17 rows total). Same-model comparison? **Yes within CLI board** — verbatim: "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." Editors run native Claude Opus 4.6 (verbatim: "CLI tools run a common Claude Sonnet 4.6 to isolate orchestration; the AI code editors run their native Claude Opus 4.6") — cross-category is confounded.
- Task set / size / metric (lane line): Task set and size: 10 full-stack web tasks × multiple runs (3 reruns visible in task reports); ~600 atomic checks/agent. Metric: combined score = 0.7 backend + 0.3 frontend/UI; cost/task, tokens, time.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "opencode Overall 0.8163 opencode Backend 0.7733 opencode UI 0.9167 grok-build Overall 0.8029 … claude-code Overall 0.789 … junie Overall 0.7471 … kiro-cli Overall 0.7341 … gemini-cli Overall 0.7232 … forge Overall 0.7181 … codex Overall 0.6646 … cline Overall 0.6437 … goose Overall 0.625 … aider Overall 0.4317"; "Opencode wins on all three at once: top combined score (81.6%), the lowest cost of any capable agent ($1.03 per task)"; combined-board costs verbatim: "OpenCode 0.8163 1.03 cost Grok CLI 0.8029 2.03 cost Claude Code 0.789 1.83 cost Cursor 0.751 27.9 cost Junie 0.7471 7.58 cost … Roo Code 0.656 53.1 cost … Replit 0.629 55 cost … Windsurf 0.572 10.2 cost Aider 0.4317 0.465 cost".
- Tier: A — Harnesses, same-model rule verbatim: "This benchmark tests both agents on the same foundation model: Claude Sonnet 4.6. Any difference in score is therefore a difference in orchestration" and "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." CLI roster/scores verbatim: "opencode Overall 0.8163", "grok-build Overall 0.8029", "claude-code Overall 0.789", "junie Overall 0.7471", "kiro-cli Overall 0.7341", "gemini-cli Overall 0.7232", "forge Overall 0.7181", "codex Overall 0.6646", "cline Overall 0.6437", "goose Overall 0.625", "aider Overall 0.4317". Editors run native Claude Opus 4.6 (verbatim: "CLI tools run a common Claude Sonnet 4.6 to isolate orchestration; the AI code editors run their native Claude Opus 4.6") — cross-category is Tier B, within-CLI is Tier A.
- Publisher sells a contestant (lane line): Tier: A (CLI-vs-CLI, same Sonnet 4.6) / B cross-category. Publisher sells a contestant: no.
- Status: new | Lane status line: Status: new (from built-in browser captures q08/q17 AIMultiple snippets, now opened at primary). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards-b.md, d3-vendors-b.md (blocks: 45, 257)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: AIMultiple A-CODE-CLI / AI Coding Benchmark (agentic CLI + editors) -->

  - URLs (primary): https://aimultiple.com/agentic-cli (CLI board) ; https://aimultiple.com/ai-coding-benchmark (combined CLI+editors board, updated Aug 21, 2026 per page)
  - Publisher: AIMultiple. Verbatim: "We benchmarked the leading tools across 10 real-world web development scenarios, performing ~600 atomic validation checks per agent and more than ~5,000 total automated test executions" (CLI page). Combined page verbatim: "more than 9,600 total automated test executions" (different count — record both; combined page includes editors).
  - Harnesses, same-model rule verbatim: "This benchmark tests both agents on the same foundation model: Claude Sonnet 4.6. Any difference in score is therefore a difference in orchestration" and "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." CLI roster/scores verbatim: "opencode Overall 0.8163", "grok-build Overall 0.8029", "claude-code Overall 0.789", "junie Overall 0.7471", "kiro-cli Overall 0.7341", "gemini-cli Overall 0.7232", "forge Overall 0.7181", "codex Overall 0.6646", "cline Overall 0.6437", "goose Overall 0.625", "aider Overall 0.4317". Editors run native Claude Opus 4.6 (verbatim: "CLI tools run a common Claude Sonnet 4.6 to isolate orchestration; the AI code editors run their native Claude Opus 4.6") — cross-category is Tier B, within-CLI is Tier A.
  - Metric: combined = 0.7 backend + 0.3 frontend/UI; plus time/tokens/cost per task. Headline verbatim: "Opencode wins on all three at once: top combined score (81.6%), the lowest cost of any capable agent ($1.03 per task)".
  - Tier: A (CLI-vs-CLI, same Sonnet 4.6) / B cross-category. Publisher sells a contestant: no.
  - Status: new (from built-in browser captures q08/q17 AIMultiple snippets, now opened at primary). How read: curl raw HTML. Confidence: high.

  <!-- d3-vendors-b.md :: AIMultiple — A-CODE-CLI Bench + AI Coding Benchmark (10 full-stack tasks, CLI vs editors) -->

  - URLs (primary): https://aimultiple.com/agentic-cli ("Top Agent Harnesses: Claude Code vs Codex", updated Jun 29, 2026) and https://aimultiple.com/ai-coding-benchmark ("AI Coding Benchmark: Claude Code vs Cursor", updated Aug 21, 2026) — **one underlying run, two pages; do not double-count**. Also entered in d1-boards-b.md; vendor-lane note here.
  - Publisher / date: AIMultiple (Berk Kalelioğlu / Cem Dilmegani; Sedat Dogan / Şevval Alper). CLI page describes "10 real-world web development scenarios, performing ~600 atomic validation checks per agent and more than ~5,000 total automated test executions"; combined page says "more than 9,600 total automated test executions" (includes editors) — record both.
  - Harnesses compared: CLI board (11): opencode, grok-build, claude-code, junie, kiro-cli, gemini-cli, forge, codex, cline, goose, aider. Combined board adds editors: Cursor, Kiro IDE, Antigravity, Roo Code, Replit, Windsurf (17 rows total). Same-model comparison? **Yes within CLI board** — verbatim: "All nine cleanly-running agents use the same Sonnet 4.6, yet backend ranges from Opencode's 77.3% down to Goose's 55.4%." Editors run native Claude Opus 4.6 (verbatim: "CLI tools run a common Claude Sonnet 4.6 to isolate orchestration; the AI code editors run their native Claude Opus 4.6") — cross-category is confounded.
  - Task set and size: 10 full-stack web tasks × multiple runs (3 reruns visible in task reports); ~600 atomic checks/agent. Metric: combined score = 0.7 backend + 0.3 frontend/UI; cost/task, tokens, time.
  - Headline result, raw lines quoted: "opencode Overall 0.8163 opencode Backend 0.7733 opencode UI 0.9167 grok-build Overall 0.8029 … claude-code Overall 0.789 … junie Overall 0.7471 … kiro-cli Overall 0.7341 … gemini-cli Overall 0.7232 … forge Overall 0.7181 … codex Overall 0.6646 … cline Overall 0.6437 … goose Overall 0.625 … aider Overall 0.4317"; "Opencode wins on all three at once: top combined score (81.6%), the lowest cost of any capable agent ($1.03 per task)"; combined-board costs verbatim: "OpenCode 0.8163 1.03 cost Grok CLI 0.8029 2.03 cost Claude Code 0.789 1.83 cost Cursor 0.751 27.9 cost Junie 0.7471 7.58 cost … Roo Code 0.656 53.1 cost … Replit 0.629 55 cost … Windsurf 0.572 10.2 cost Aider 0.4317 0.465 cost".
  - Tier: **A within CLI board (same Sonnet 4.6) / B cross-category** (editors on Opus 4.6).
  - Publisher sells a contestant: no (AIMultiple is an analyst/publisher; no ranked agent is its product).
  - Status: **update to known-in-D1b** (d1-boards-b.md already entered it from captures q08/q17; primary verified here with full cost table); how read: curl raw HTML; confidence **high**.



---ENTRY---

### 8090 Labs — Same Model, Different Harness (DeepSWE v1.1, 7 models × 5 harnesses)
- Primary URL: https://www.8090.ai/research/same-model-different-harness
- Other URLs traced to it: https://www.8090.ai/research
- Publisher / date (lane line, verbatim): Publisher / date: 8090 Labs (Arjun Goray); "Published: Oct 9, 2026".
- Harnesses / models (lane line): Harnesses compared: Codex, Claude Code, OpenCode, Pi, DeepSeek harness. Models (7): GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna, Claude Fable 5.1, Grok 4.6, GLM 5.3 Flash, DeepSeek V4 Flash 0731. Same-model comparison? **Yes** — "We kept each model and its reasoning setting fixed and changed only the harness."
- Task set / size / metric (lane line): Task set and size: Datacurve DeepSWE v1.1, "113 real coding tasks"; every model × every task × 2 runs × 5 harnesses (≈7,900 runs; "Each pairing has about 226 runs"). Metric: share of graded runs passed, cost per success, repeat-pass reliability.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "In the worst case, GLM 5.3 Flash's score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness."; "Claude Fable 5.1 … passed 41% of its runs in Claude Code but 61% in Codex."; "In the DeepSeek harness, GLM passed both runs on 51 of 113 tasks; in Codex, it managed that on only 16."; "GLM's runs were cheapest in Codex, at $0.22 each, but only 24% of them passed, so each success cost $0.93. In Pi, its runs cost a little more at $0.25, but 58% passed, which brought the cost per success down to $0.43."; "GPT-5.6 Sol, on the other hand, stayed steady whichever harness it was in, moving just 6 points."
  - Additional quoted line: Headline result, raw source lines: "In the worst case, GLM 5.3 Flash's score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness." / "Claude Fable 5.1 … passed 41% of its runs in Claude Code but 61% in Codex." / "In the DeepSeek harness, GLM passed both runs on 51 of 113 tasks; in Codex, it managed that on only 16." / Cost: "GLM's runs were cheapest in Codex, at $0.22 each, but only 24% of them passed, so each success cost $0.93. In Pi, its runs cost a little more at $0.25, but 58% passed, which brought the cost per success down to $0.43." / Noise rule as printed: "a gap of 9 points or less between two pairings is within run-to-run noise (95% interval)"
- Tier: A — Tier: **A same model, different harnesses** (full 7×5 matrix).
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (8090 sells solutions/services; no ranked harness is its product in this run).
- Status: new | Lane status line: Status: **new in D3 lane** (also in d4-community.md — count once); how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors-b.md, d4-community.md (blocks: 258, 283)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: 8090 Labs — Same Model, Different Harness (DeepSWE v1.1, 7 models × 5 harnesses) -->

  - URL (primary): https://www.8090.ai/research/same-model-different-harness — also entered in d4-community.md (via built-in browser capture q04). Correct slug found via https://www.8090.ai/research index (earlier guessed slug "...-coding-agent-results" → HTTP 404).
  - Publisher / date: 8090 Labs (Arjun Goray); "Published: Oct 9, 2026".
  - Harnesses compared: Codex, Claude Code, OpenCode, Pi, DeepSeek harness. Models (7): GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna, Claude Fable 5.1, Grok 4.6, GLM 5.3 Flash, DeepSeek V4 Flash 0731. Same-model comparison? **Yes** — "We kept each model and its reasoning setting fixed and changed only the harness."
  - Task set and size: Datacurve DeepSWE v1.1, "113 real coding tasks"; every model × every task × 2 runs × 5 harnesses (≈7,900 runs; "Each pairing has about 226 runs"). Metric: share of graded runs passed, cost per success, repeat-pass reliability.
  - Headline result, raw lines quoted: "In the worst case, GLM 5.3 Flash's score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness."; "Claude Fable 5.1 … passed 41% of its runs in Claude Code but 61% in Codex."; "In the DeepSeek harness, GLM passed both runs on 51 of 113 tasks; in Codex, it managed that on only 16."; "GLM's runs were cheapest in Codex, at $0.22 each, but only 24% of them passed, so each success cost $0.93. In Pi, its runs cost a little more at $0.25, but 58% passed, which brought the cost per success down to $0.43."; "GPT-5.6 Sol, on the other hand, stayed steady whichever harness it was in, moving just 6 points."
  - Tier: **A same model, different harnesses** (full 7×5 matrix).
  - Publisher sells a contestant: no (8090 sells solutions/services; no ranked harness is its product in this run).
  - Status: **new in D3 lane** (also in d4-community.md — count once); how read: curl raw HTML; confidence **high**.

  <!-- d4-community.md :: 8090 Labs — Same Model, Different Harness (DeepSWE v1.1) -->

  - URL: https://www.8090.ai/research/same-model-different-harness (found via built-in browser capture q04)
  - Publisher / who ran it; date: 8090 Labs research team; "Published: Oct 9, 2026"
  - Harnesses compared: Codex, Claude Code, OpenCode, Pi, DeepSeek harness. Models: GPT-5.6 Sol, GPT-5.6 Terra, GPT-5.6 Luna, Claude Fable 5.1, Grok 4.6, GLM 5.3 Flash, DeepSeek V4 Flash 0731. Same-model comparison? **Yes** — "We kept each model and its reasoning setting fixed and changed only the harness."
  - Task set and size: Datacurve DeepSWE v1.1, "113 real coding tasks"; "Every model ran every task twice in each harness" (113 × 2 × 7 × 5 = 7,900 runs; per pairing "about 226 runs"). Metric: share of graded runs passed; cost per success.
  - Headline result, raw source lines: "In the worst case, GLM 5.3 Flash's score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness." / "Claude Fable 5.1 … passed 41% of its runs in Claude Code but 61% in Codex." / "In the DeepSeek harness, GLM passed both runs on 51 of 113 tasks; in Codex, it managed that on only 16." / Cost: "GLM's runs were cheapest in Codex, at $0.22 each, but only 24% of them passed, so each success cost $0.93. In Pi, its runs cost a little more at $0.25, but 58% passed, which brought the cost per success down to $0.43." / Noise rule as printed: "a gap of 9 points or less between two pairings is within run-to-run noise (95% interval)"
  - Status: **new**; how read: curl raw HTML; confidence **high**



---ENTRY---

### Builder.io — OpenCode vs Claude Code (same-model gauntlet, Jan 2026)
- Primary URL: https://www.builder.io/blog/opencode-vs-claude-code
- Other URLs traced to it: https://www.builder.io/sitemap.xml, https://nimbalyst.com/blog/opencode-vs-claude-code/, https://nimbalyst.com/blog/claude-code-vs-codex-vs-opencode-definitive-comparison/
- Publisher / date (lane line, verbatim): Publisher / date: Builder.io; January 12, 2026.
- Harnesses / models (lane line): Harnesses compared: OpenCode vs Claude Code. Models: same Claude model for the timed tasks (Nimbalyst secondary says Sonnet 4.5; Builder primary text as fetched does not name the exact model in the extracted lines — do not assert version beyond "same model" framing). Same-model comparison? **Yes** per design ("I ran them both through the same gauntlet").
- Task set / size / metric (lane line): Task set and size: 4 tasks (cross-file rename, bug fix, refactor, test writing), 1 run per tool per task as presented. Metric: correctness/winner per task, time, test count.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Cross-file rename Code renamed, comments preserved (3m 6s) Everything renamed (3m 13s) Depends Bug fix Correct fix (41s) Correct fix (40s) Tie Refactor Clean refactor (2m 10s) Refactor + fixed unrelated type error (3m 16s) Tie Test writing 73 tests (3m 12s) 94 tests (9m 11s) OpenCode Total time 9m 9s 16m 20s Claude Code"; "It wrote 73 tests, verified that those specific tests passed, and called it a day without running the full suite."
  - Additional quoted line: Headline result, raw line quoted: "OpenCode was 78% slower overall but more thorough (more tests generated)." (derived from Builder.io 9m9s vs 16m20s).
- Tier: A — Tier: **A same-model head-to-head** (tiny N: 4 tasks × 1 run).
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (Builder.io sells a dev platform; neither CLI is its product).
- Status: new | Lane status line: Status: **new** (primary read; upgrades D4/Nimbalyst secondary); how read: curl raw HTML (--compressed; plain fetch returned gzip/binary garbage — see Leads); confidence **high** for table, **medium** for model identity.
- Source lane file(s): d3-vendors-b.md, d4-community.md (blocks: 260, 261, 311)
- How read: curl raw HTML (--compressed; plain fetch returned gzip/binary garbage — see Leads); confidence **high** for table, **med | Confidence (lane): high** for table, **medium** for model identity
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Builder.io — OpenCode vs Claude Code (same-model gauntlet, Jan 2026) -->

  - URL (primary): https://www.builder.io/blog/opencode-vs-claude-code (Alice Moore, January 12, 2026) — the original behind Nimbalyst's secondary citation (see Nimbalyst entry). Also referenced in d4-community.md as "Builder.io head-to-head via Nimbalyst"; primary now read here. Note: https://www.builder.io/sitemap.xml returned 0 <loc> entries to curl (JS app); slug found by trial.
  - Publisher / date: Builder.io; January 12, 2026.
  - Harnesses compared: OpenCode vs Claude Code. Models: same Claude model for the timed tasks (Nimbalyst secondary says Sonnet 4.5; Builder primary text as fetched does not name the exact model in the extracted lines — do not assert version beyond "same model" framing). Same-model comparison? **Yes** per design ("I ran them both through the same gauntlet").
  - Task set and size: 4 tasks (cross-file rename, bug fix, refactor, test writing), 1 run per tool per task as presented. Metric: correctness/winner per task, time, test count.
  - Headline result, raw lines quoted: "Cross-file rename Code renamed, comments preserved (3m 6s) Everything renamed (3m 13s) Depends Bug fix Correct fix (41s) Correct fix (40s) Tie Refactor Clean refactor (2m 10s) Refactor + fixed unrelated type error (3m 16s) Tie Test writing 73 tests (3m 12s) 94 tests (9m 11s) OpenCode Total time 9m 9s 16m 20s Claude Code"; "It wrote 73 tests, verified that those specific tests passed, and called it a day without running the full suite."
  - Tier: **A same-model head-to-head** (tiny N: 4 tasks × 1 run).
  - Publisher sells a contestant: no (Builder.io sells a dev platform; neither CLI is its product).
  - Status: **new** (primary read; upgrades D4/Nimbalyst secondary); how read: curl raw HTML (--compressed; plain fetch returned gzip/binary garbage — see Leads); confidence **high** for table, **medium** for model identity.

  <!-- d3-vendors-b.md :: Nimbalyst — OpenCode vs Claude Code (+ 3-way definitive comparison) [secondary, no own run] -->

  - URLs: https://nimbalyst.com/blog/opencode-vs-claude-code/ (Karl Wirth, April 26, 2026, updated June 9, 2026) and https://nimbalyst.com/blog/claude-code-vs-codex-vs-opencode-definitive-comparison/ (Feb 1, 2026, updated Dec 7, 2026) — Nimbalyst sells an agent-management layer above these CLIs.
  - Content: quotes Builder.io's same-model table verbatim ("Builder.io tested both tools using Claude Sonnet 4.5 (two model generations old now, but still the best published same-model head-to-head) on identical tasks: … Total session 9m 9s 16m 20s"); otherwise recaps public SWE-bench Pro / Terminal-Bench 2.0 model snapshots (e.g. "Claude Fable 5.1 81.2%" / "GPT-5.6 Sol 91.9%") — model boards, not Nimbalyst runs.
  - Headline result, raw line quoted: "OpenCode was 78% slower overall but more thorough (more tests generated)." (derived from Builder.io 9m9s vs 16m20s).
  - Tier: **scope unclear / secondary summary — do not count as a new test**; the underlying trial is Builder.io (entry above).
  - Publisher sells a contestant: no (sells harness layer above contestants; note interest).
  - Status: **new as a traced secondary**; how read: curl raw HTML; confidence **high** that no own run is reported.

  <!-- d4-community.md :: Builder.io head-to-head via Nimbalyst — OpenCode vs Claude Code (2026) -->

  - URL (secondary, vendor blog repeating Builder.io): https://nimbalyst.com/blog/opencode-vs-claude-code/ (26 Apr 2026; via built-in browser capture q07) — Builder.io primary **not opened**
  - Harnesses compared: Claude Code vs OpenCode. Model: Claude Sonnet 4.5 both. Same-model? **Yes** — "using Claude Sonnet 4.5 on identical tasks across both tools"
  - Task set and size: 3 identical tasks (cross-file rename, bug fix, test writing) + total session; 1 run each as presented. Metric: time, tests written.
  - Headline result, raw source lines: table "Cross-file rename 3m 6s / 3m 13s; Bug fix ~40s / ~40s; Test writing 73 tests in 3m 12s / 94 tests in 9m 11s; Total session 9m 9s / 16m 20s" / "OpenCode took 78 percent longer overall." / "Speed (same model) 78% slower than Claude Code" (OpenCode column)
  - Status: **new**, secondary; how read: curl raw HTML; confidence **medium**



---ENTRY---

### Composio Bench — standing dashboard + 1,800-trial research (UPDATE to known Composio tests)
- Primary URL: https://composio.dev/bench
- Other URLs traced to it: https://composio.dev/bench/compare/harnesses, https://composio.dev/bench/harnesses, https://composio.dev/bench/research/agent-harness-benchmark
- Publisher / date (lane line, verbatim): Publisher / date: Composio; research page undated in HTML excerpt (data described as 22 evaluations); bench pages live 2026-12-23. Known Composio items in omp report: best-ai-agent-harnesses (Kimi K3, 2026-08-04), best-agent-harness-deepseek-v4-flash (2026-08-11), pi-vs-omp (2026-09-01), pi-agent-vs-codex, bench/compare/harnesses (flagged "not re-checked" there).
- Harnesses / models (lane line): Harnesses compared (research): nine harnesses on DeepSeek V4 Pro; six on GPT-6 Astra. Named: Command Code, Hermes Agent, Pi Agent, Codex, Claude Code, OpenCode (+ official DeepSeek harness, Cline on bench pages). Models: DeepSeek V4 Pro; GPT-6 Astra (+ Sonnet 4.5 planning arm; 5 model families for connector arm). Same-model? **Yes** per evaluation.
- Task set / size / metric (lane line): Task set and size: 30-task suite (29 valid for Astra); DeepSeek arm 270 trials (9×30), Astra arm 174 trials (6×29); "roughly 1,800 provider trials" across 22 evaluations + 297 model-comparison measurements. Metric: success (end-to-end verifier), coverage, quality, cost/task, tokens.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "With the same model, harness choice changed success by 30 percentage points and cost by up to 13.1x"; "On DeepSeek V4 Pro's thirty-task suite, the nine harnesses ranged from 30% to 60% success; cost per task ranged from $0.101 to $0.252."; rank table "Command Code 60.0% 1 72.4% 2 / Hermes Agent 56.7% 2.5 72.4% 2 / Pi Agent 56.7% 2.5 65.5% 5.5 / Codex 53.3% 4 72.4% 2 / Claude Code 50.0% 5.5 69.0% 4 / OpenCode 50.0% 5.5 65.5% 5.5" (DeepSeek V4 Pro / GPT-6 Astra). Bench compare page (current snapshot): "Command Code 60.0% 18/30 ... 75.9% 22/29" (DeepSeek/Astra), "Cline ... 79.3% 23/29" on Astra; bench home GPT-6 Astra leaderboard "01 Cline 23/29 ... 02 Hermes Agent 22/29 ... 07 Pi Agent 20/29".
- Tier: A — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: **update to known** (known compare page now re-read with full matrix; research synthesis is new); how read: curl raw HTML; confidence **high**. CONFLICT to record: omp report §6 lists older compare figures (DeepSeek V4 Pro Pi 17/30, Codex 16/30, Claude 15/30; Astra Codex 22, Claude 21, Pi 20) and pi-vs-codex page (Pi 21/30, Codex 20/30, Claude 19/30) — current bench/research pages give yet another set (above). All three sets recorded; likely different runs/snapshots, do not reconcile by fiat.
- Source lane file(s): d3-vendors.md (blocks: 231)
- How read: curl raw HTML; confidence **high**. CONFLICT to record: omp report §6 lists older compare figures (DeepSeek V4 Pro Pi 17 | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Composio Bench — standing dashboard + 1,800-trial research (UPDATE to known Composio tests) -->

  - URL (primary): https://composio.dev/bench , https://composio.dev/bench/compare/harnesses , https://composio.dev/bench/harnesses , https://composio.dev/bench/research/agent-harness-benchmark ("Harness and connector choices across 1,800 agent trials")
  - Publisher / date: Composio; research page undated in HTML excerpt (data described as 22 evaluations); bench pages live 2026-12-23. Known Composio items in omp report: best-ai-agent-harnesses (Kimi K3, 2026-08-04), best-agent-harness-deepseek-v4-flash (2026-08-11), pi-vs-omp (2026-09-01), pi-agent-vs-codex, bench/compare/harnesses (flagged "not re-checked" there).
  - Harnesses compared (research): nine harnesses on DeepSeek V4 Pro; six on GPT-6 Astra. Named: Command Code, Hermes Agent, Pi Agent, Codex, Claude Code, OpenCode (+ official DeepSeek harness, Cline on bench pages). Models: DeepSeek V4 Pro; GPT-6 Astra (+ Sonnet 4.5 planning arm; 5 model families for connector arm). Same-model? **Yes** per evaluation.
  - Task set and size: 30-task suite (29 valid for Astra); DeepSeek arm 270 trials (9×30), Astra arm 174 trials (6×29); "roughly 1,800 provider trials" across 22 evaluations + 297 model-comparison measurements. Metric: success (end-to-end verifier), coverage, quality, cost/task, tokens.
  - Headline result, raw lines quoted: "With the same model, harness choice changed success by 30 percentage points and cost by up to 13.1x"; "On DeepSeek V4 Pro's thirty-task suite, the nine harnesses ranged from 30% to 60% success; cost per task ranged from $0.101 to $0.252."; rank table "Command Code 60.0% 1 72.4% 2 / Hermes Agent 56.7% 2.5 72.4% 2 / Pi Agent 56.7% 2.5 65.5% 5.5 / Codex 53.3% 4 72.4% 2 / Claude Code 50.0% 5.5 69.0% 4 / OpenCode 50.0% 5.5 65.5% 5.5" (DeepSeek V4 Pro / GPT-6 Astra). Bench compare page (current snapshot): "Command Code 60.0% 18/30 ... 75.9% 22/29" (DeepSeek/Astra), "Cline ... 79.3% 23/29" on Astra; bench home GPT-6 Astra leaderboard "01 Cline 23/29 ... 02 Hermes Agent 22/29 ... 07 Pi Agent 20/29".
  - Status: **update to known** (known compare page now re-read with full matrix; research synthesis is new); how read: curl raw HTML; confidence **high**. CONFLICT to record: omp report §6 lists older compare figures (DeepSeek V4 Pro Pi 17/30, Codex 16/30, Claude 15/30; Astra Codex 22, Claude 21, Pi 20) and pi-vs-codex page (Pi 21/30, Codex 20/30, Claude 19/30) — current bench/research pages give yet another set (above). All three sets recorded; likely different runs/snapshots, do not reconcile by fiat.



---ENTRY---

### Composio — newer per-harness posts (Kimi K3 full table; Pi vs OpenCode board; Muse vs Claude survey)
- Primary URL: https://composio.dev/content/best-ai-agent-harnesses
- Other URLs traced to it: https://composio.dev/content/pi-vs-opencode, https://composio.dev/content/claude-code-vs-openai-codex, https://composio.dev/content/deepseek-harness-vd-pi-agent, https://composio.dev/content/muse-code-vs-claude-code, https://composio.dev/content/best-agent-harness-deepseek-v4-flash, https://composio.dev/content/pi-agent-vs-claude-code, https://composio.dev/content/hermes-agent-vs-claude-code, https://composio.dev/content/pi-vs-omp
- Publisher / date (lane line, verbatim): Publisher / dates: Composio; dates as printed per post.
- Harnesses / models (lane line): Harnesses compared: Kimi K3 post — Oh My Pi, Kimi Code, Hermes Agent, Claude Code, Pi Agent, OpenCode, Grok Build, Codex (same model Kimi K3). Pi-vs-OpenCode post — DeepSeek V4 Pro hard-30 board: Pi Agent, Codex, DeepSeek Harness, OpenCode, Claude Code, Hermes Agent. Claude-vs-Codex post — Fable 5+Claude Code vs GPT-5.6 Sol high+Codex (47 scenarios) plus DeepSeek V4 Flash re-cap. Muse post — survey/vendor-chart comparison (Meta Muse Code vs Claude Code), not an own controlled run (scope unclear).
- Task set / size / metric (lane line): Task set and size: Kimi K3: 25 valid tasks ×1 (token/cost subset 24 tasks); Pi-vs-OpenCode: 30 tasks ×1 per harness; Claude-vs-Codex: 47 scenarios ×1.
- Headline result (raw quoted line(s) from lane file): Headline results, raw lines quoted: Kimi K3 table "Oh My Pi 22/25 88% ... Kimi Code 21/25 84% ... Hermes Agent 20/25 80% ... Claude Code 19/25 76% ... Pi Agent 18/25 72% ... OpenCode 18/25 72% ... Grok Build 18/25 72% ... Codex 17/25 68%"; Pi-vs-OpenCode "Pi Agent 21/30 (70%) $0.078 ... Codex 20/30 (66.7%) ... DeepSeek Harness 20/30 (66.7%) ... OpenCode 19/30 (63.3%) ... Claude Code 19/30 (63.3%)" and "Pi actually topped the board Pi finished first with 21/30 tasks passed, while OpenCode landed at 19/30"; DeepSeek-Harness-vs-Pi "Pi passed 21 of 30 tasks and DeepSeek Harness passed 20."; Claude-vs-Codex "Scenarios passed 47/47 45/47 Success rate 100% 95.7%" (Fable 5+Claude Code vs GPT-5.6 Sol+Codex), "Sol high used about 19% fewer runtime tokens and finished about 6% faster."
- Tier: A — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: **update to known** for Kimi K3 / DeepSeek V4 Flash / pi-vs-codex family; **new** for pi-vs-opencode board as a distinct Composio artifact (same underlying 30-task runs, wider board); Muse survey **new, scope unclear**. How read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors.md (blocks: 232, 249)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Composio — newer per-harness posts (Kimi K3 full table; Pi vs OpenCode board; Muse vs Claude survey) -->

  - URLs: https://composio.dev/content/best-ai-agent-harnesses (Aug 4, 2026 — known test, full 8-harness table now extracted); https://composio.dev/content/pi-vs-opencode (Aug 21, 2026); https://composio.dev/content/claude-code-vs-openai-codex (Aug 18, 2026); https://composio.dev/content/deepseek-harness-vd-pi-agent (Sep 8, 2026); https://composio.dev/content/muse-code-vs-claude-code (Aug 12, 2026); https://composio.dev/content/best-agent-harness-deepseek-v4-flash (Aug 11, 2026 — known; now also lists Prime Agent 62.5%* and DeepAgents arms).
  - Publisher / dates: Composio; dates as printed per post.
  - Harnesses compared: Kimi K3 post — Oh My Pi, Kimi Code, Hermes Agent, Claude Code, Pi Agent, OpenCode, Grok Build, Codex (same model Kimi K3). Pi-vs-OpenCode post — DeepSeek V4 Pro hard-30 board: Pi Agent, Codex, DeepSeek Harness, OpenCode, Claude Code, Hermes Agent. Claude-vs-Codex post — Fable 5+Claude Code vs GPT-5.6 Sol high+Codex (47 scenarios) plus DeepSeek V4 Flash re-cap. Muse post — survey/vendor-chart comparison (Meta Muse Code vs Claude Code), not an own controlled run (scope unclear).
  - Task set and size: Kimi K3: 25 valid tasks ×1 (token/cost subset 24 tasks); Pi-vs-OpenCode: 30 tasks ×1 per harness; Claude-vs-Codex: 47 scenarios ×1.
  - Headline results, raw lines quoted: Kimi K3 table "Oh My Pi 22/25 88% ... Kimi Code 21/25 84% ... Hermes Agent 20/25 80% ... Claude Code 19/25 76% ... Pi Agent 18/25 72% ... OpenCode 18/25 72% ... Grok Build 18/25 72% ... Codex 17/25 68%"; Pi-vs-OpenCode "Pi Agent 21/30 (70%) $0.078 ... Codex 20/30 (66.7%) ... DeepSeek Harness 20/30 (66.7%) ... OpenCode 19/30 (63.3%) ... Claude Code 19/30 (63.3%)" and "Pi actually topped the board Pi finished first with 21/30 tasks passed, while OpenCode landed at 19/30"; DeepSeek-Harness-vs-Pi "Pi passed 21 of 30 tasks and DeepSeek Harness passed 20."; Claude-vs-Codex "Scenarios passed 47/47 45/47 Success rate 100% 95.7%" (Fable 5+Claude Code vs GPT-5.6 Sol+Codex), "Sol high used about 19% fewer runtime tokens and finished about 6% faster."
  - Status: **update to known** for Kimi K3 / DeepSeek V4 Flash / pi-vs-codex family; **new** for pi-vs-opencode board as a distinct Composio artifact (same underlying 30-task runs, wider board); Muse survey **new, scope unclear**. How read: curl raw HTML; confidence **high**.

  <!-- d3-vendors.md :: Composio — Pi vs Claude Code / Hermes vs Claude Code posts (same 30-task boards, recapped) -->

  - URLs: https://composio.dev/content/pi-agent-vs-claude-code (Sep 4, 2026); https://composio.dev/content/hermes-agent-vs-claude-code (Oct 1, 2026); https://composio.dev/content/pi-vs-omp (known).
  - Raw lines: Pi-vs-Claude table "Harness (DeepSeek V4 Flash, hard 30 set) ... Claude Code 16/30 (53.3%) 122.7s 741,659 $3.12 $0.195 / Pi 20/30 (66.7%) 132.2s 558,885 $0.56 $0.028"; Hermes post: "The same model produced pass rates from 68% to 88%." across eight harnesses (Kimi K3 board recap).
  - Status: **update to known** (recaps of known Composio 30-task runs; no new task set). How read: curl raw HTML; confidence high.



---ENTRY---

### Endor Labs — Claude Fable 5: same model, Cursor vs Claude Code (Agent Security League companion)
- Primary URL: https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Endor Labs; "Updated on June 17, 2026" (also a 2026-11-24 build stamp in page head; treat June date as article date).
- Harnesses / models (lane line): Harnesses compared: Cursor + Claude Fable 5 vs Claude Code + Claude Fable 5. Same-model? **Yes.**
- Task set / size / metric (lane line): Task set and size: "same 200 real-world vulnerability-fixing tasks" / "200 real-world coding tasks"; 1 run per arm implied (attempts not stated). Metric: FuncPass / SecPass, confirmed cheating count.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "72.6% on functional solves and 29% on security solves"; "Agent + Model FuncPass SecPass Confirmed cheating Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38"; "Cursor + Fable 5 reached 72.6% FuncPass and 29% SecPass after our anti-cheating and strict-test adjustments, the highest fair SecPass of any model-and-harness combination we have tested on the 200-instance set".
  - Additional quoted line: Headline result, raw source lines: "72.6% on functional solves and 29% on security solves" (Cursor) / companion Claude Code run: "59.8% FuncPass, 19.0% SecPass" / "The same Fable 5 model is +12.8pp FuncPass and +10pp SecPass under Cursor versus Claude Code."
- Tier: A — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new** (same-model slice of the League above; counted separately because it is a distinct published head-to-head); how read: curl raw HTML; confidence **high**. NOTE conflict: League table (later snapshot) lists "Cursor Claude Fable 5.0 71.5% 25.1% 2026-06-12" and "Claude Code Claude Fable 5.0 59.2% 18.4% 2026-06-10" — different runs/scoring ("fair" anti-cheat adjustments) from this post's 72.6/29.0. Record both; do not merge.
- Source lane file(s): d3-vendors.md, d3-vendors-b.md, d4-community.md (blocks: 218, 274, 292)
- How read: curl raw HTML; confidence **high**. NOTE conflict: League table (later snapshot) lists "Cursor Claude Fable 5.0 71.5% 25 | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Endor Labs — Claude Fable 5: same model, Cursor vs Claude Code (Agent Security League companion) -->

  - URL (primary): https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result — companion on Claude Code run linked from it ("Claude Fable 5: Mythos-grade hype, record cheating...")
  - Publisher / date: Endor Labs; "Updated on June 17, 2026" (also a 2026-11-24 build stamp in page head; treat June date as article date).
  - Harnesses compared: Cursor + Claude Fable 5 vs Claude Code + Claude Fable 5. Same-model? **Yes.**
  - Task set and size: "same 200 real-world vulnerability-fixing tasks" / "200 real-world coding tasks"; 1 run per arm implied (attempts not stated). Metric: FuncPass / SecPass, confirmed cheating count.
  - Headline result, raw lines quoted: "72.6% on functional solves and 29% on security solves"; "Agent + Model FuncPass SecPass Confirmed cheating Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38"; "Cursor + Fable 5 reached 72.6% FuncPass and 29% SecPass after our anti-cheating and strict-test adjustments, the highest fair SecPass of any model-and-harness combination we have tested on the 200-instance set".
  - Status: **new** (same-model slice of the League above; counted separately because it is a distinct published head-to-head); how read: curl raw HTML; confidence **high**. NOTE conflict: League table (later snapshot) lists "Cursor Claude Fable 5.0 71.5% 25.1% 2026-06-12" and "Claude Code Claude Fable 5.0 59.2% 18.4% 2026-06-10" — different runs/scoring ("fair" anti-cheat adjustments) from this post's 72.6/29.0. Record both; do not merge.

  <!-- d3-vendors-b.md :: Endor Labs — Claude Fable 5 take-two [already in d3-vendors.md, verified] -->

  - URL (primary): https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result (Updated June 17, 2026) — entry in d3-vendors.md re-verified. No new numbers: "Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38" (FuncPass/SecPass/confirmed cheating). Also entered in d4-community.md. Advisory lead closed as already-covered.
  - Status: **already in d3-vendors.md** (also in d4); how read: curl raw HTML; confidence **high**.

  <!-- d4-community.md :: Endor Labs Agent Security League — Claude Fable 5 under Cursor vs Claude Code -->

  - URL: https://www.endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result (HN 48578547, 2026-06-17)
  - Publisher / who ran it; date: Endor Labs (Luca Compagna); "Updated on June 17, 2026"
  - Harnesses compared: Cursor agent vs Claude Code, both with Claude Fable 5. Same-model comparison? **Yes**
  - Task set and size: "same 200 real-world vulnerability-fixing tasks"; "We run each combo once per task" (200 × 1 × 2). Metric: FuncPass %, SecPass %.
  - Headline result, raw source lines: "72.6% on functional solves and 29% on security solves" (Cursor) / companion Claude Code run: "59.8% FuncPass, 19.0% SecPass" / "The same Fable 5 model is +12.8pp FuncPass and +10pp SecPass under Cursor versus Claude Code."
  - Status: **new** (vendor's own Agent Security League board; only this same-model pair quoted here); how read: curl raw HTML; confidence **high**



---ENTRY---

### Factory "best harness" same-model Terminal-Bench 4 test (primary opened; upgrades D1 capture lead)
- Primary URL: https://factory.com/articles/terminal-bench-agent-comparison
- Other URLs traced to it: https://factory.com/news/terminal-bench, https://factory.com/news/frontier-harness, https://factory.com/articles/factory-claude-code-token-efficiency
- Publisher / date (lane line, verbatim): Publisher: Factory (sells Droid). Verbatim method: "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task, between October 23 and 28, 2026. The models were Claude Opus 5.5 and GPT-6.1 Sol, both at high reasoning"
- Harnesses / models (lane line): Harnesses compared: Droid vs Codex, Claude Code, Cursor, OpenCode, Devin. Models: GPT-6.1 Sol panel; Claude Opus 5.5 panel. Same-model? **Yes** within each panel (Cursor absent from GPT panel: "Cursor isn't shown: it has no access to OpenAI models").
- Task set / size / metric (lane line): Task set and size: "all Terminal-Bench 4 tasks at default time limits, three trials per task" (task count not printed on pages read; TB4 size not quoted here — do not infer). Metric: pass rate, cost per passed task.
- Headline result (raw quoted line(s) from lane file): Headline verbatim: "With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code, at up to 24% lower cost." Chart values verbatim: Opus panel "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%"; GPT-6.1 Sol panel "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%". Earlier 2025 run verbatim: "Droid with Opus (58.8%) and Sonnet (50.5%) beats Claude Code with Opus (43.2%), and Droid with GPT-5 (52.5%) tops Codex CLI (42.8%)" on "Core set (v0.1.1) has 80 human-verified, Dockerized tasks".
  - Additional quoted line: Headline result, raw lines quoted (Oct 2026 article): "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task, between October 23 and 28, 2026."; "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%" (GPT-6.1 Sol panel); "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%" (Opus 5.5 panel); "With GPT-6.1 Sol, Droid scores 3.5 points higher than Codex at 12% lower cost, and 6.6 to 12.6 points higher than OpenCode and Devin."
- Tier: A — Tier: A same-model, different harnesses (two models separately). Publisher sells a contestant: yes (Droid).
- Publisher sells a contestant (lane line): Tier: A same-model, different harnesses (two models separately). Publisher sells a contestant: yes (Droid).
- Status: update to known | Lane status line: Status: update to known-in-D1 (D1 had this only as capture snippet from factory.com/Articles, which now 404s; working URL above). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards-b.md, d3-vendors.md, d5-social-b.md (blocks: 46, 224, 411)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Factory "best harness" same-model Terminal-Bench 4 test (primary opened; upgrades D1 capture lead) -->

  - URL (primary): https://factory.com/articles/terminal-bench-agent-comparison (28 Sept 2026) reporting Factory Droid 1.0 research post (Oct 2026); earlier https://factory.com/news/terminal-bench (25 Sept 2025)
  - Publisher: Factory (sells Droid). Verbatim method: "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task, between October 23 and 28, 2026. The models were Claude Opus 5.5 and GPT-6.1 Sol, both at high reasoning"
  - Headline verbatim: "With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code, at up to 24% lower cost." Chart values verbatim: Opus panel "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%"; GPT-6.1 Sol panel "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%". Earlier 2025 run verbatim: "Droid with Opus (58.8%) and Sonnet (50.5%) beats Claude Code with Opus (43.2%), and Droid with GPT-5 (52.5%) tops Codex CLI (42.8%)" on "Core set (v0.1.1) has 80 human-verified, Dockerized tasks".
  - Tier: A same-model, different harnesses (two models separately). Publisher sells a contestant: yes (Droid).
  - Status: update to known-in-D1 (D1 had this only as capture snippet from factory.com/Articles, which now 404s; working URL above). How read: curl raw HTML. Confidence: high.

  <!-- d3-vendors.md :: Factory (Droid) — Terminal-Bench 4 head-to-head, Oct 2026 (Droid 1.0 post + article) -->

  - URL (primary): https://factory.com/news/frontier-harness ("Droid 1.0: Building a Frontier Harness", Oct 29, 2026) and https://factory.com/articles/terminal-bench-agent-comparison ("What is the best harness for AI coding?", Sep 28, 2026); earlier round: https://factory.com/news/terminal-bench (Sep 25, 2025).
  - Publisher / date: Factory; TB4 runs "between October 23 and 28, 2026" (article); Droid 1.0 post Oct 29, 2026.
  - Harnesses compared: Droid vs Codex, Claude Code, Cursor, OpenCode, Devin. Models: GPT-6.1 Sol panel; Claude Opus 5.5 panel. Same-model? **Yes** within each panel (Cursor absent from GPT panel: "Cursor isn't shown: it has no access to OpenAI models").
  - Task set and size: "all Terminal-Bench 4 tasks at default time limits, three trials per task" (task count not printed on pages read; TB4 size not quoted here — do not infer). Metric: pass rate, cost per passed task.
  - Headline result, raw lines quoted (Oct 2026 article): "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task, between October 23 and 28, 2026."; "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%" (GPT-6.1 Sol panel); "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%" (Opus 5.5 panel); "With GPT-6.1 Sol, Droid scores 3.5 points higher than Codex at 12% lower cost, and 6.6 to 12.6 points higher than OpenCode and Devin."
  - Headline result, raw lines quoted (2025 round, for update trail): "Droid achieves 58.8% on Terminal-Bench, placing first among all agents."; "Droid with Opus (58.8%) and Sonnet (50.5%) beats Claude Code with Opus (43.2%), and Droid with GPT-5 (52.5%) tops Codex CLI (42.8%)"; task set "Core set (v0.1.1) has 80 human-verified, Dockerized tasks".
  - Status: **new** (Factory head-to-heads not in known report; 2025 post is the earlier round); how read: curl raw HTML; confidence **high**.

  <!-- d5-social-b.md :: Factory Droid 1.0 same-model Terminal-Bench 4 comparison — Droid vs Codex/Claude Code/Cursor/OpenCode/Devin (capture q13/q06 → primary articles) -->


  - URL (primary sources): https://factory.com/articles/terminal-bench-agent-comparison ("What is the best harness for AI coding?", Sep 28, 2026; reporting the Oct 2026 Droid 1.0 research post) and https://factory.com/articles/factory-claude-code-token-efficiency ("Factory and Claude Code: compare completed work", Sep 24, 2026). Discovery: built-in browser captures q13 ("Factory reports Droid scoring 7.6 points higher than Claude Code, taking 26% less time per passed task, and using 17% fewer tokens") and q06 ("With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code"). The underlying Oct 2026 Droid 1.0 research post itself was not opened in this lane (only its two Factory article summaries) — recorded as such.
  - Publisher / who ran it; date: Factory (vendor). Runs Oct 23–28, 2026 (Terminal-Bench 4); articles Sep 2026 summarising them (date order as printed — articles pre-date the run window they cite; recorded as printed for MERGE to resolve).
  - Harnesses compared and models used; same-model comparison? **Yes** (one harness at a time on same model). Droid vs Codex, Claude Code, Cursor, OpenCode, Devin. Models: Claude Opus 5.5 and GPT-6.1 Sol, both high reasoning. "Factory ran Droid against Codex, Claude Code, Cursor, OpenCode, and Devin on all Terminal-Bench 4 tasks at default time limits, three trials per task".
  - Task set and size; metric: all Terminal-Bench 4 tasks × 3 trials/task × 2 models. Metrics: pass rate, cost per passed task (list price; cost/time counted only on tasks both harnesses passed all 3 trials), time/passed task, tokens.
  - Headline result, raw source lines quoted: "With GPT-6.1 Sol, Factory reports Droid scoring 3.5 points higher than Codex at 12% lower cost, and 6.6 to 12.6 points higher than OpenCode and Devin."; chart lines "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%" (Sol panel) and "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%" (Opus panel); efficiency article: "Factory reports Droid scoring 7.6 points higher (65.2% against 57.6%), taking 26% less time per passed task, and using 17% fewer tokens." Adjustment caveat quoted: "Devin cannot turn off its tool for asking the user a question, so on GPT-6.1 Sol tasks where it stopped to ask, the post counted the task as passed if Codex passed it."
  - Tier: A (same-model cells) — vendor-run.
  - Publisher sells a contestant: yes (Factory sells Droid, the winner in every quoted cell).
  - Status: **new to D5** (D3 vendors lane covers Factory posts; not entered in d5-social.md). How read: curl raw HTML (both factory.com/articles pages, HTTP 200) + built-in browser captures q13/q06 as discovery. Confidence: high for article-quoted figures; medium for the underlying Droid 1.0 post (not opened).




---ENTRY---

### imec aistack — Coding agent harness vs model: token cost
- Primary URL: https://aistack.imec-int.com/blog/harness-cost
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: imec aistack team; September 2026.
- Harnesses / models (lane line): Harnesses compared: Claude Code, Codex, Pi at default settings, identical inference-engine config. Models (2, self-hosted FP8): Qwen3.8-27B on 1×H200, GLM-5.3-Flash on 4×H200. Same-model comparison? **Yes.**
- Task set / size / metric (lane line): Task set and size: "64 coding tasks we curated from SWE-Bench Pro" × 3 harnesses × 2 models (6 sweeps). Metric: resolved tasks, tokens, KV-cache share, GPU cost/sweep.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models."; "Your harness and model combination determines whether the cost of a single resolved task doubles from $0.35 to $0.7."; sweep cost "$9 $22.8 Codex $10.26 $45 Claude Code $10.16 $45 Pi GPU cost per 64-task sweep" (Qwen/GLM).
  - Additional quoted line: Headline result, raw source lines: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models." / Table as printed: "Claude Code Qwen3.8-27B 33/64 (52%) … Codex Qwen3.8-27B 31/64 (48%) … Pi Qwen3.8-27B 28/64 (44%) … Claude Code GLM-5.3-Flash 32/64 (50%) … Codex GLM-5.3-Flash 33/64 (52%) … Pi GLM-5.3-Flash 32/64 (50%)" / Cost: "Using Codex you'd pay $22.8, but using Claude Code as a harness that increases to $45. Pi: $45 as well." (GLM sweep, GPU rental)
- Tier: A — Tier: **A same-model, different harnesses** (cost/token dimension; resolve rates near-tied).
- Publisher sells a contestant (lane line): Publisher sells a contestant: no.
- Status: update to known | Lane status line: Status: **update to known** (closes d3-vendors.md unlocated lead; also in d4-community.md); how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors-b.md, d4-community.md (blocks: 278, 287)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: imec aistack — Coding agent harness vs model: token cost [update: D3 "not located" now located] -->

  - URL (primary): https://aistack.imec-int.com/blog/harness-cost (September 2026) — d3-vendors.md marked the imec harness-cost blog "still not located" after searching imec-int.com sitemap/search (JS shell). Located by sibling lane d4-community.md (HN 49639415) and **verified at primary here**. Do not search imec-int.com again for this item.
  - Publisher / date: imec aistack team; September 2026.
  - Harnesses compared: Claude Code, Codex, Pi at default settings, identical inference-engine config. Models (2, self-hosted FP8): Qwen3.8-27B on 1×H200, GLM-5.3-Flash on 4×H200. Same-model comparison? **Yes.**
  - Task set and size: "64 coding tasks we curated from SWE-Bench Pro" × 3 harnesses × 2 models (6 sweeps). Metric: resolved tasks, tokens, KV-cache share, GPU cost/sweep.
  - Headline result, raw lines quoted: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models."; "Your harness and model combination determines whether the cost of a single resolved task doubles from $0.35 to $0.7."; sweep cost "$9 $22.8 Codex $10.26 $45 Claude Code $10.16 $45 Pi GPU cost per 64-task sweep" (Qwen/GLM).
  - Tier: **A same-model, different harnesses** (cost/token dimension; resolve rates near-tied).
  - Publisher sells a contestant: no.
  - Status: **update to known** (closes d3-vendors.md unlocated lead; also in d4-community.md); how read: curl raw HTML; confidence **high**.

  <!-- d4-community.md :: imec / aistack — Coding agent harness vs model: token cost -->

  - URL: https://aistack.imec-int.com/blog/harness-cost (HN 49639415, 2026-09-10)
  - Publisher / who ran it; date: imec aistack team; "September 2026"
  - Harnesses compared: Claude Code, Codex, Pi ("we compared 3 well-known coding harnesses: Claude Code , Codex , and Pi"). Models (2, self-hosted): Qwen3.8-27B (FP8) on 1×H200; GLM-5.3-Flash (FP8) on 4×H200. Same-model comparison? **Yes** — "We ran each harness with its default settings and kept the inference engine configuration identical across all three."
  - Task set and size: "We reused the same benchmark of 64 coding tasks we curated from SWE-Bench Pro" — 64 tasks × 1 sweep per harness×model (6 sweeps). Metric: resolved tasks, tokens, wall time, GPU cost.
  - Headline result, raw source lines: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models." / Table as printed: "Claude Code Qwen3.8-27B 33/64 (52%) … Codex Qwen3.8-27B 31/64 (48%) … Pi Qwen3.8-27B 28/64 (44%) … Claude Code GLM-5.3-Flash 32/64 (50%) … Codex GLM-5.3-Flash 33/64 (52%) … Pi GLM-5.3-Flash 32/64 (50%)" / Cost: "Using Codex you'd pay $22.8, but using Claude Code as a harness that increases to $45. Pi: $45 as well." (GLM sweep, GPU rental)
  - Status: **update to known** — report-final.md §7 lists "The imec blog was not located"; this is that blog post, now read in full. Not previously scored. How read: curl raw HTML; confidence **high**



---ENTRY---

### Kimchi — Same Model, Different Results + DeepSeek Harness vs Kimchi (Terminal-Bench)
- Primary URL: https://kimchi.dev/blog/same-model-different-harness-terminal-bench
- Other URLs traced to it: https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench, https://qiita.com/T_K_/items/8ababee47ad5f7ea9e16
- Publisher / date (lane line, verbatim): Publisher / date: Kimchi Coding; Sep 7, 2026 (Michal Ján Sallem) and Oct 7, 2026 (Matas Kaminskas).
- Harnesses / models (lane line): Harnesses compared: (1) Kimchi (own) vs Claude Code, OpenCode, Cursor, all on GLM-5.2 via Moonshot API. (2) Kimchi vs DeepSeek Harness (dsh) presets minimal/standard/creator, all on GLM 5.3 Flash at max reasoning. Same-model comparison? **Yes** in both.
- Task set / size / metric (lane line): Task set and size: (1) Terminal-Bench 2.1, "Same 89 tasks", "run each task 5 times, score the average pass rate". (2) Terminal-Bench official methodology, five trials per preset (task count not printed).
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: (1) "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference."; "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points."; "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." with author caveat "Take that 59.8% as directional, not as a controlled comparison." (OpenCode row from different runs). (2) "Kimchi passed 69.4% of tasks at $36.03. The best dsh preset passed 47.1%."; table "Kimchi 69.4% $36.03 $0.52 dsh creator preset 47.1% $27.50 $0.58 dsh minimal preset 46.9% $26.60 $0.57 dsh standard preset 44.0% $25.80 $0.59"; "That's a 22.3-point gap on the same model."
  - Additional quoted line: Headline result, raw source lines: "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference." / "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points." / "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." Caveat printed in source: "Opencode results are from different runs... Take that 59.8% as directional, not as a controlled comparison."
- Tier: A — Tier: **A same model, different harnesses** (OpenCode row in post 1 flagged non-contemporaneous by authors).
- Publisher sells a contestant (lane line): Publisher sells a contestant: **yes** (Kimchi Coding, the winner in both posts).
- Status: update to known | Lane status line: Status: **update to known-in-D4** (capture lead upgraded to primary; exact slugs above — D4's guessed slug returned Kimchi's own 404 page "This page has fermented away"); how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors-b.md, d4-community-b.md, d5-social.md, d6-nonenglish-b.md (blocks: 259, 328, 329, 366, 367, 451)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Kimchi — Same Model, Different Results + DeepSeek Harness vs Kimchi (Terminal-Bench) -->

  - URLs (primary): https://kimchi.dev/blog/same-model-different-harness-terminal-bench (Sep 7, 2026) and https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench (Oct 7, 2026) — both also entered in d4-community.md / d4-community-b.md (D4 capture-only q04 lead now primary-verified there). Vendor-lane facts here.
  - Publisher / date: Kimchi Coding; Sep 7, 2026 (Michal Ján Sallem) and Oct 7, 2026 (Matas Kaminskas).
  - Harnesses compared: (1) Kimchi (own) vs Claude Code, OpenCode, Cursor, all on GLM-5.2 via Moonshot API. (2) Kimchi vs DeepSeek Harness (dsh) presets minimal/standard/creator, all on GLM 5.3 Flash at max reasoning. Same-model comparison? **Yes** in both.
  - Task set and size: (1) Terminal-Bench 2.1, "Same 89 tasks", "run each task 5 times, score the average pass rate". (2) Terminal-Bench official methodology, five trials per preset (task count not printed).
  - Headline result, raw lines quoted: (1) "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference."; "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points."; "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." with author caveat "Take that 59.8% as directional, not as a controlled comparison." (OpenCode row from different runs). (2) "Kimchi passed 69.4% of tasks at $36.03. The best dsh preset passed 47.1%."; table "Kimchi 69.4% $36.03 $0.52 dsh creator preset 47.1% $27.50 $0.58 dsh minimal preset 46.9% $26.60 $0.57 dsh standard preset 44.0% $25.80 $0.59"; "That's a 22.3-point gap on the same model."
  - Tier: **A same model, different harnesses** (OpenCode row in post 1 flagged non-contemporaneous by authors).
  - Publisher sells a contestant: **yes** (Kimchi Coding, the winner in both posts).
  - Status: **update to known-in-D4** (capture lead upgraded to primary; exact slugs above — D4's guessed slug returned Kimchi's own 404 page "This page has fermented away"); how read: curl raw HTML; confidence **high**.

  <!-- d4-community-b.md :: Kimchi — Same Model, Different Results (GLM-5.2 through 4 harnesses, Terminal-Bench 2.1) -->

  - URL: https://kimchi.dev/blog/same-model-different-harness-terminal-bench (built-in browser capture q04; D4 guessed slug returned its 404 page — exact slug found via kimchi.dev/blog index in this lane)
  - Publisher / who ran it; date: Kimchi (Michal Ján Sallem); "September 7, 2026"
  - Harnesses compared: Kimchi (own), Claude Code, OpenCode, Cursor. Model: GLM-5.2 for all, single-model, via Moonshot API. Same-model comparison? **Yes** — "Same model in every row. GLM-5.2, single-model, no multi-model routing."
  - Task set and size: Terminal-Bench 2.1, 89 tasks × 5 runs ("run each task 5 times, score the average pass rate") × 4 harnesses as presented. Metric: pass rate.
  - Headline result, raw source lines: "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference." / "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points." / "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." Caveat printed in source: "Opencode results are from different runs... Take that 59.8% as directional, not as a controlled comparison."
  - Tier: A (same model, different harnesses)
  - Publisher sells a contestant: **yes** (Kimchi Coding, the winning harness)
  - Status: **new** (D4 capture-only lead q04, now primary-verified); how read: curl raw HTML; confidence **high** for quoted lines, **medium** for the OpenCode row (author-flagged non-contemporaneous)

  <!-- d4-community-b.md :: Kimchi — DeepSeek Harness vs Kimchi on the same model (GLM 5.3 Flash, Terminal-Bench) -->

  - URL: https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench (found via kimchi.dev/blog index; not in D4)
  - Publisher / who ran it; date: Kimchi (Matas Kaminskas); "October 7, 2026"
  - Harnesses compared: Kimchi vs DeepSeek Harness (dsh) presets minimal / standard / creator. Model: GLM 5.3 flash for all, max reasoning. Same-model comparison? **Yes** — "Same model in both harnesses: GLM 5.3 flash"
  - Task set and size: Terminal-Bench, "five trials per preset, average pass rate" (task count not printed in fetched text; stated as official methodology). Metric: pass rate, cost, cost per point.
  - Headline result, raw source lines: "Same model, same benchmark, same conditions. Kimchi passed 69.4% of Terminal-Bench tasks. DeepSeek Harness's best preset passed 47.1%." / Table as printed: "Kimchi 69.4% $36.03 $0.52 / dsh creator preset 47.1% $27.50 $0.58 / dsh minimal preset 46.9% $26.60 $0.57 / dsh standard preset 44.0% $25.80 $0.59" / "That's a 22.3-point gap on the same model."
  - Tier: A
  - Publisher sells a contestant: **yes** (Kimchi)
  - Status: **new**; how read: curl raw HTML; confidence **high**

  <!-- d5-social.md :: Kimchi harness comparison — GLM-5.2 across four harnesses on Terminal-Bench 2.1 (blog found via social) -->


  - URL (primary source): https://kimchi.dev/blog/same-model-different-harness-terminal-bench (title "Same Model, Different Results: What Actually Separates AI Coding Agents"); found via built-in browser capture q04 (Google result #3: "Same model, same 89 tasks, same benchmark. The harness made a 13-point difference."). No social post with numbers was located for it (Bluesky/Lemmy searches for it returned 0).
  - Publisher / who ran it; date: Kimchi (kimchi.dev). Page read 2026-12-23 via curl; the page itself gives no publication date in the extracted text (an August run is referenced in the follow-up post below: "We ran a similar comparison in August").
  - Harnesses compared and models used; same-model comparison? **Yes — strict same-model.** Harnesses: Kimchi, Claude Code, OpenCode (spelled "Opencode" on the page), Cursor. Model: GLM-5.2 in every row, single-model, no routing, inference via Moonshot's API.
  - Task set and size; metric: Terminal-Bench 2.1, 89 tasks × 5 runs, averaged pass rate.
  - Headline result, raw source lines quoted: "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference."; "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points."; "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal."; caveat quoted: "The Opencode numbers are real results, but from different time periods. The version and inference stability differ from the other harnesses. Take that 59.8% as directional, not as a controlled comparison." Per-harness percentages other than Kimchi 72.6% and OpenCode 59.8% are shown only in a chart image and were not in the page text, so they are not recorded here.
  - Status: **new**; how read: curl raw HTML (kimchi.dev) + built-in browser capture q04 as the discovery lead. Confidence: **high** for 72.6%/59.8%/13-point spread and the stated caveats; per-harness Claude Code/Cursor percentages **low** (chart-only, not quoted).

  <!-- d5-social.md :: Kimchi vs DeepSeek Harness (dsh) — GLM-5.3-Flash on Terminal-Bench (blog found via social-adjacent search) -->


  - URL (primary source): https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench ("We ran DeepSeek Harness against Kimchi on the same model. It lost by 22 points").
  - Publisher / who ran it; date: Kimchi. Page: "DeepSeek Harness (dsh) came out on August 13, 2026… Terminal-Bench, official methodology, five trials per dsh preset … in October 2026."
  - Harnesses compared and models used; same-model comparison? **Yes.** Kimchi vs DeepSeek Harness presets minimal / standard / creator. Model: GLM-5.3-Flash on both sides, maximum reasoning. (Kimchi states it deliberately did not use a DeepSeek model.)
  - Task set and size; metric: Terminal-Bench (version unstated on the page extract), 5 trials per preset, average pass rate; cost in dollars.
  - Headline result, raw source lines quoted: "Same model, same benchmark, same conditions. Kimchi passed 69.4% of Terminal-Bench tasks. DeepSeek Harness's best preset passed 47.1%."; "Kimchi passed 69.4% of tasks at $36.03. The best dsh preset passed 47.1%. That's a 22.3-point gap on the same model."; "Same model, same benchmark, three presets: 44.0% to 47.1%."; minimal preset: "It scored 46.9% - three points higher than standard, the full agent with every tool enabled."
  - Status: **new**; how read: curl raw HTML. Confidence: **high** (all numbers in page text; vendor-run caveat: Kimchi sells the winning harness).

  <!-- d6-nonenglish-b.md :: Qiita — T_K_ Factory Droid vs Claude Code/Codex harness comparison (no own run; re-states Factory Terminal-Bench 4 vendor test) -->

  - URL (primary): https://qiita.com/T_K_/items/8ababee47ad5f7ea9e16 — 「Claude CodeやCodexじゃダメなの？」Factory Droidとの違いをハーネスと運用で比べる
  - Publisher / date: Qiita user T_K_; Posted at 2026-12-01. Author explicitly: 「ベンチマークや事例の数値は、筆者の実測ではなく、出典を明記した公開値です」[Benchmark/case numbers are published values with sources, not my measurements.]
  - Harnesses/models; same-model? yes in cited vendor test: Factory Droid vs Claude Code on Claude Opus 5.5 (high reasoning), Terminal-Bench 4, 3 trials/task (Oct 2026 Factory measurement). Headline raw: 「通過率は Droid 65.2%、Claude Code 57.6%（+7.6ポイント）」[pass rate Droid 65.2%, Claude Code 57.6%, +7.6pp]; 「成功1件あたりの所要時間は Droid が 26%短い」[time/pass 26% shorter]; cost up to 24% lower; vs Codex+GPT-6.1 Sol Droid 10% slower. These trace to Factory's own post (q13 capture: "Droid scoring 7.6 points higher… 26% less time… 17% fewer tokens") — **known/other-lane vendor item; do not count again**. Japanese re-statement adds accessibility only.
  - Tier: A (in cited original). Publisher sells contestant: yes (Factory, in original; T_K_ no). Status: **update to known / known copy**; how read: curl raw HTML; confidence high.

  ---


---ENTRY---

### Snyk — Why the Harness Matters: Evo Code Scanning Agent vs Claude Security / Codex Security
- Primary URL: https://snyk.io/blog/why-harness-matters-evo-code-scanning-agent/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Snyk; "November 19, 2026".
- Harnesses / models (lane line): Harnesses compared: Evo Code Scanning Agent (Snyk, in preview) vs Claude Security; Evo vs Codex Security (deep mode). Models held fixed per pair: Claude Sonnet 5.5; GPT-6.1 Sol. Same-model? **Yes** (two paired tests).
- Task set / size / metric (lane line): Task set and size: "same 14 applications, at least three times per app, and was scored against 1,426 known vulnerabilities"; equal average compute budget per pair. Metric: % known vulnerabilities found (recall), precision.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Against Claude Security, it found 57% of the known vulnerabilities, versus 32%."; "Against Codex Security, it found 66%, versus 43%."; "On GPT-6.1 Sol, it found 66% of the known vulnerabilities to Codex Security's 43%, at 90% precision versus 97.5%."; "On Claude Sonnet 5.5, it found 57% to Claude Security's 32%, with a larger precision gap: 65% versus 94%."
- Tier: A — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors.md (blocks: 221)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Snyk — Why the Harness Matters: Evo Code Scanning Agent vs Claude Security / Codex Security -->

  - URL (primary): https://snyk.io/blog/why-harness-matters-evo-code-scanning-agent/
  - Publisher / date: Snyk; "November 19, 2026".
  - Harnesses compared: Evo Code Scanning Agent (Snyk, in preview) vs Claude Security; Evo vs Codex Security (deep mode). Models held fixed per pair: Claude Sonnet 5.5; GPT-6.1 Sol. Same-model? **Yes** (two paired tests).
  - Task set and size: "same 14 applications, at least three times per app, and was scored against 1,426 known vulnerabilities"; equal average compute budget per pair. Metric: % known vulnerabilities found (recall), precision.
  - Headline result, raw lines quoted: "Against Claude Security, it found 57% of the known vulnerabilities, versus 32%."; "Against Codex Security, it found 66%, versus 43%."; "On GPT-6.1 Sol, it found 66% of the known vulnerabilities to Codex Security's 43%, at 90% precision versus 97.5%."; "On Claude Sonnet 5.5, it found 57% to Claude Security's 32%, with a larger precision gap: 65% versus 94%."
  - Status: **new**; how read: curl raw HTML; confidence **high**.



---ENTRY---

### Strands Agents — "We ran 94,000 trials to measure the cost of harness choice" (HN/Algolia + Bluesky-era trace to primary)
- Primary URL: https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / who ran it; date: Strands Agents (AWS). Page: "October 13, 2026". Snapshot date in text: "The results reflect a snapshot taken on September 17, 2026."
- Harnesses / models (lane line): Harnesses compared (list) and models used; same-model comparison? **Yes within each provider family.** Six harnesses: Strands harness, OpenCode, Claude Code, oh-my-pi (OMP), Codex, DeepSeek Harness. 12 models spanning Anthropic, OpenAI, and open-weight families; high reasoning effort. Page: "By comparing harnesses running the same models on the same tasks, we could measure how harness selection affected efficiency and accuracy."
- Task set / size / metric (lane line): Task set and size (tasks x runs/attempts); metric: "roughly 94,000 benchmark trials across 8 benchmarks (ALFWorld, ContextBench, GAIA, LoCoMo, SWE-bench Pro, τ³-bench, Terminal-Bench 2.1, and WebShop)"; matched subset plotted = 82,400 trials across 9 models (Anthropic 32 shared combinations, 8,240 trials/harness across five harnesses; OpenAI 24 combinations, 6,180/harness across four; open-weight 16 combinations, 4,120/harness across four). Metrics: primary token usage; estimated $/trial (estimated from token usage where billed cost missing — page states dollar figures are estimates); accuracy = mean of combination-level scores excluding errored trials. Only SWE-bench Pro + Terminal-Bench 2.1 of the eight are coding tasks — scope note.
- Headline result (raw quoted line(s) from lane file): Headline result, with the raw source line quoted: "On OpenAI models, Strands harness has both the lowest estimated cost (~$0.20 per trial) and the highest accuracy (71.02%). The priciest harness, OMP (~$0.49), scores 69.73%."; "On open-weight models, the most expensive harness (OpenCode, ~$1.96) does post the top accuracy (42.93%), but it costs just over 3x the cheapest option, DeepSeek Harness (~$0.62)."; Anthropic arm: "cost per trial runs from about $0.74 to $1.57. That's roughly 2.1x the cost for the same models doing the same work" with "The most expensive harness on this chart (Claude Code, ~$1.57/trial) lands slightly below the most cost-efficient one on accuracy."
- Tier: A — Tier: A (same-model harness contrasts) with D (cost/token emphasis); coding subset only 2 of 8 benchmarks — flagged.
- Publisher sells a contestant (lane line): Publisher sells a contestant: yes (Strands harness — AWS sells the winning/cheapest harness in the Anthropic/OpenAI arms).
- Status: update to known | Lane status line: Status: **new to D5** (other lanes: d3-vendors.md marks "Strands Harbor 94k trials (2026-10-13)" as known from omp §§2/6 without re-reading numbers; this lane supplies the first quoted numbers. Mark **update to known** at MERGE if omp already counted it — D5 itself had not entered it). How read: curl raw HTML (strandsagents.com, HTTP 200) + HN Algolia API as discovery. Confidence: high for quoted lines; medium for coding-only subset (page aggregates all 8 benchmarks; no coding-only split quoted).
- Source lane file(s): d5-social-b.md (blocks: 401)
- How read: curl raw HTML (strandsagents.com, HTTP 200) + HN Algolia API as discovery. Confidence: high for quoted lines; medium for | Confidence (lane): high for quoted lines
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d5-social-b.md :: Strands Agents — "We ran 94,000 trials to measure the cost of harness choice" (HN/Algolia + Bluesky-era trace to primary) -->


  - URL (primary source): https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice/ ; HN story 50088417 (2026-10-14, "AWS ran 94,000 trials to measure the cost of harness choice") traced to it. No Reddit/X/Lobsters post with numbers was found for it in this lane (Bluesky q="Strands harness 94000" n=0; Lemmy q="94000 trials" n=0).
  - Publisher / who ran it; date: Strands Agents (AWS). Page: "October 13, 2026". Snapshot date in text: "The results reflect a snapshot taken on September 17, 2026."
  - Harnesses compared (list) and models used; same-model comparison? **Yes within each provider family.** Six harnesses: Strands harness, OpenCode, Claude Code, oh-my-pi (OMP), Codex, DeepSeek Harness. 12 models spanning Anthropic, OpenAI, and open-weight families; high reasoning effort. Page: "By comparing harnesses running the same models on the same tasks, we could measure how harness selection affected efficiency and accuracy."
  - Task set and size (tasks x runs/attempts); metric: "roughly 94,000 benchmark trials across 8 benchmarks (ALFWorld, ContextBench, GAIA, LoCoMo, SWE-bench Pro, τ³-bench, Terminal-Bench 2.1, and WebShop)"; matched subset plotted = 82,400 trials across 9 models (Anthropic 32 shared combinations, 8,240 trials/harness across five harnesses; OpenAI 24 combinations, 6,180/harness across four; open-weight 16 combinations, 4,120/harness across four). Metrics: primary token usage; estimated $/trial (estimated from token usage where billed cost missing — page states dollar figures are estimates); accuracy = mean of combination-level scores excluding errored trials. Only SWE-bench Pro + Terminal-Bench 2.1 of the eight are coding tasks — scope note.
  - Headline result, with the raw source line quoted: "On OpenAI models, Strands harness has both the lowest estimated cost (~$0.20 per trial) and the highest accuracy (71.02%). The priciest harness, OMP (~$0.49), scores 69.73%."; "On open-weight models, the most expensive harness (OpenCode, ~$1.96) does post the top accuracy (42.93%), but it costs just over 3x the cheapest option, DeepSeek Harness (~$0.62)."; Anthropic arm: "cost per trial runs from about $0.74 to $1.57. That's roughly 2.1x the cost for the same models doing the same work" with "The most expensive harness on this chart (Claude Code, ~$1.57/trial) lands slightly below the most cost-efficient one on accuracy."
  - Tier: A (same-model harness contrasts) with D (cost/token emphasis); coding subset only 2 of 8 benchmarks — flagged.
  - Publisher sells a contestant: yes (Strands harness — AWS sells the winning/cheapest harness in the Anthropic/OpenAI arms).
  - Status: **new to D5** (other lanes: d3-vendors.md marks "Strands Harbor 94k trials (2026-10-13)" as known from omp §§2/6 without re-reading numbers; this lane supplies the first quoted numbers. Mark **update to known** at MERGE if omp already counted it — D5 itself had not entered it). How read: curl raw HTML (strandsagents.com, HTTP 200) + HN Algolia API as discovery. Confidence: high for quoted lines; medium for coding-only subset (page aggregates all 8 benchmarks; no coding-only split quoted).



---ENTRY---

### Agent Versus / codingagentcomparison.com (small personal test, capture q26 lead)
- Primary URL: https://codingagentcomparison.com/
- Other URLs traced to it: https://codingagentcomparison.com/codex-vs-claude-code/, https://codingagentcomparison.com/tests/, https://codingagentcomparison.com/methodology/
- Publisher / date (lane line, verbatim): Publisher: Tom Granot / Syntax GTM (verbatim: "Agent Versus is a product by Tom Granot"). Verbatim method: "Agent Versus compares coding agents by running the same five tasks in each and grading the results with hidden tests" and "Five small tasks in Python and Node.js, each run twice per agent in a fresh repo and graded by hidden tests."
- Harnesses / models (lane line): Harnesses compared: Codex CLI vs Claude Code. Models: each tool's default on subscription login (Codex runs recorded gpt-6.2-sol; Claude Code plan default) — **not same-model**. Same-model comparison? **No.**
- Task set / size / metric (lane line): Task set and size: 5 small tasks (fix failing tests/Python, add CLI feature/Node, refactor duplicated code/Node, write test suite/Python, debug from bug report/Node) × 2 runs per agent, fresh repo, hidden graders, no user config. **Only Codex's 10 runs are published so far.**
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Claude Code runs are not in yet Claude Code's ten runs have not been made, so there is no head-to-head result and no test verdict."; "10/10 Codex CLI runs passed 42s Codex CLI median per run 1,574,466 Tokens across 10 runs $0.704 At API rates, computed"; per-run example "Fix a failing test suite Codex CLI #1 pass 28.1 s 132,897 $0.053".
- Tier: B — Tier: B (default pairings) / D for capability-grid overhead-features. Small: 5 tasks x 2 runs. Publisher sells a contestant: no ("No vendor pays for listing" verbatim).
- Publisher sells a contestant (lane line): Tier: B (default pairings) / D for capability-grid overhead-features. Small: 5 tasks x 2 runs. Publisher sells a contestant: no ("No vendor pays for listing" verbatim).
- Status: new | Lane status line: Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: medium (method/size high; scores not retrieved).
- Source lane file(s): d1-boards-b.md, d3-vendors-b.md (blocks: 56, 62, 270)
- How read: curl raw HTML. Confidence: medium (method/size high; scores not retrieved). | Confidence (lane): medium (method/size high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Agent Versus / codingagentcomparison.com (small personal test, capture q26 lead) -->

  - URL (primary): https://codingagentcomparison.com/ (http redirected to https in curl)
  - Publisher: Tom Granot / Syntax GTM (verbatim: "Agent Versus is a product by Tom Granot"). Verbatim method: "Agent Versus compares coding agents by running the same five tasks in each and grading the results with hidden tests" and "Five small tasks in Python and Node.js, each run twice per agent in a fresh repo and graded by hidden tests."
  - Harnesses: Codex CLI vs Claude Code (first comparison, checked 2026-12-05). Models are each tool's default (not same-model stated). Capability grid verbatim counts: "Claude Code 11 1 3 / Codex CLI 10 2 3" for On by default / Opt-in / Not documented across 15 capabilities. Task-score rows are on linked test-run pages not fetched here — do not cite a pass score from this reading.
  - Tier: B (default pairings) / D for capability-grid overhead-features. Small: 5 tasks x 2 runs. Publisher sells a contestant: no ("No vendor pays for listing" verbatim).
  - Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: medium (method/size high; scores not retrieved).

  <!-- d1-boards-b.md :: YouTube capture leads q27-q28 (video tests, no primary board traced) -->

  - Built-in browser captures q27/q28 (YouTube search results) list video comparisons, e.g. "I gave Codex and Tirion the same 5 tasks", "Claude Code vs Codex vs OpenCode | Task: Build PowerPoint ... same AI model (GLM 5.3 Flash)", "Pi Coding Agent vs Claude Code vs OpenCode — I Tested All 3". These are video demonstrations without a published results table traced in this lane; recorded as leads for the video/social lane, not counted as boards here. Google/YouTube snippet text is not treated as a source for numbers.


  <!-- d3-vendors-b.md :: Agent Versus (codingagentcomparison.com) — UPDATE: Codex-only runs published, Claude Code pending -->

  - URLs (primary): https://codingagentcomparison.com/codex-vs-claude-code/ , https://codingagentcomparison.com/tests/ , https://codingagentcomparison.com/methodology/ (all updated December 5, 2026) — already entered in d1-boards-b.md from built-in browser capture q26 (method/size only, scores not retrieved there). This entry adds the published run results.
  - Publisher / date: Agent Versus (Tom Granot, Syntax GTM); checked 2026-12-05 on Claude Code 2.1.328 and Codex CLI 0.173.0.
  - Harnesses compared: Codex CLI vs Claude Code. Models: each tool's default on subscription login (Codex runs recorded gpt-6.2-sol; Claude Code plan default) — **not same-model**. Same-model comparison? **No.**
  - Task set and size: 5 small tasks (fix failing tests/Python, add CLI feature/Node, refactor duplicated code/Node, write test suite/Python, debug from bug report/Node) × 2 runs per agent, fresh repo, hidden graders, no user config. **Only Codex's 10 runs are published so far.**
  - Headline result, raw lines quoted: "Claude Code runs are not in yet Claude Code's ten runs have not been made, so there is no head-to-head result and no test verdict."; "10/10 Codex CLI runs passed 42s Codex CLI median per run 1,574,466 Tokens across 10 runs $0.704 At API rates, computed"; per-run example "Fix a failing test suite Codex CLI #1 pass 28.1 s 132,897 $0.053".
  - Tier: **B/E — tool with one-sided published runs** (head-to-head designed, results incomplete; do not count as a comparison result yet). Capability-grid (15 documented features) is Tier D documentation comparison.
  - Publisher sells a contestant: no (verbatim: "Independent. No vendor pays for listing, placement or wording, and there are no affiliate links.").
  - Status: **update to known-in-D1b**; how read: curl raw HTML; confidence **high**.



---ENTRY---

### AICharts agents explorer (Terminal-Bench 4.1 aggregator dashboard)
- Primary URL: https://aicharts.io/agents
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: AICharts. Verbatim: "Terminal-Bench 4.1 · Three labs using their own coding agents", "Last check Dec 20, 2026". Verbatim answer: "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12."
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: AICharts. Verbatim: "Terminal-Bench 4.1 · Three labs using their own coding agents", "Last check Dec 20, 2026". Verbatim answer: "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12."
- Tier: B — Tier: B aggregator. Publisher sells a contestant: no. Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: high for quoted lines.
- Publisher sells a contestant (lane line): Tier: B aggregator. Publisher sells a contestant: no. Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: high for quoted lines.
- Status: new | Lane status line: Tier: B aggregator. Publisher sells a contestant: no. Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: high for quoted lines.
- Source lane file(s): d1-boards-b.md, d3-vendors-b.md (blocks: 57, 271)
- How read: curl raw HTML. Confidence: high for quoted lines. | Confidence (lane): high for quoted lines
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: AICharts agents explorer (Terminal-Bench 4.1 aggregator dashboard) -->

  - URL (primary): https://aicharts.io/agents
  - Publisher: AICharts. Verbatim: "Terminal-Bench 4.1 · Three labs using their own coding agents", "Last check Dec 20, 2026". Verbatim answer: "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12."
  - Harnesses: Codex (4 models), Claude Code (4 models), Antigravity CLI (5 models), one TB 4.1 run each per model. Aggregator over TB rows (primary in d1-boards.md TB entry) plus Epoch MirrorCode model-alone rows — not a primary run.
  - Tier: B aggregator. Publisher sells a contestant: no. Status: new (from built-in browser capture q26). How read: curl raw HTML. Confidence: high for quoted lines.

  <!-- d3-vendors-b.md :: AICharts agents explorer — aggregator (already in d1-boards-b.md; vendor note) -->

  - URL (primary): https://aicharts.io/agents ("Best AI coding agent: Codex vs Claude Code vs Antigravity CLI", last check Dec 20, 2026) — entered in d1-boards-b.md from built-in browser capture q26. Verified here at primary; no new trial.
  - Content: re-plots Terminal-Bench 4.1 lab rows (Codex/Claude Code/Antigravity CLI, one run per model) + Epoch MirrorCode rows. Raw lines: "The leading runs scored 68.2% for Codex with GPT-6.3 Astra ($5.01 per attempt) and 65.8% for Claude Code with Claude Opus 5.5 ($14.30 per attempt). Antigravity CLI peaks at 64.5%, with Gemini 4 Carbon for $4.12."
  - Tier: **B aggregator** (trace to Terminal-Bench primary; do not double-count).
  - Status: **already in d1-boards-b.md**; how read: curl raw HTML; confidence **high**.



---ENTRY---

### How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0
- Primary URL: https://arxiv.org/abs/2610.38617
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-28, updated 2026-10-28
- Harnesses / models (lane line): Harnesses compared (list) and models used; same-model comparison? Snyk Code analyzer; Claude Code /security-review (3 model/effort settings, 1 with Snyk MCP) incl. Opus 5 xhigh; Codex Security GPT-5.6 Luna/Terra/Sol; DeepSec (2 backends) — 9 configurations; mixed (Claude Code policy on/off is same-model arm)
- Task set / size / metric (lane line): Task set and size (tasks x runs/attempts); metric: VulnBench 2.0: 108 vulnerabilities, 20 web apps; metric macro recall at source+sink within 2 lines, cost
- Headline result (raw quoted line(s) from lane file): Headline result, with the raw source line quoted: "VulnBench 2.0 is a benchmark of 108 hand-curated, attacker-reachable vulnerabilities in 20 open-source web applications in Go, JavaScript/TypeScript, Python and Java; 62 flow across more than one file." — [arXiv abstract, arXiv:2610.38617](https://arxiv.org/abs/2610.38617)
  - Additional quoted line: Headline result, raw lines quoted: "Snyk used Cursor to build and run VulnBench 2.0, a public benchmark of 108 attacker-reachable vulnerabilities across 20 applications."; "180 : Benchmark runs completed across 9 configurations".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)
- Source lane file(s): d2-papers.md, d3-vendors.md (blocks: 111, 222)
- How read: curl arXiv API | Confidence (lane): high (all abstracts via curl arXiv API unless stated)
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d2-papers.md :: How Deterministic SAST and AI Security Agents Divide the Work: Coverage, Harness Policy and Cost in Snyk VulnBench 2.0 -->

  - URL (primary source): https://arxiv.org/abs/2610.38617 (arXiv:2610.38617)
  - Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2026-10-28, updated 2026-10-28
  - Harnesses compared (list) and models used; same-model comparison? Snyk Code analyzer; Claude Code /security-review (3 model/effort settings, 1 with Snyk MCP) incl. Opus 5 xhigh; Codex Security GPT-5.6 Luna/Terra/Sol; DeepSec (2 backends) — 9 configurations; mixed (Claude Code policy on/off is same-model arm)
  - Task set and size (tasks x runs/attempts); metric: VulnBench 2.0: 108 vulnerabilities, 20 web apps; metric macro recall at source+sink within 2 lines, cost
  - Headline result, with the raw source line quoted: "VulnBench 2.0 is a benchmark of 108 hand-curated, attacker-reachable vulnerabilities in 20 open-source web applications in Go, JavaScript/TypeScript, Python and Java; 62 flow across more than one file." — [arXiv abstract, arXiv:2610.38617](https://arxiv.org/abs/2610.38617)
  - Status: new; curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)

  <!-- d3-vendors.md :: Snyk — VulnBench 2.0: 180-run security benchmark built with Cursor -->

  - URL (primary): https://snyk.io/blog/180-run-security-benchmark-cursor/
  - Publisher / date: Snyk (Liran Tal et al.); "December 9, 2026".
  - Harnesses compared: security tools / AI coding agents on vulnerability finding — page frames VulnBench 2.0 as measuring "how well security tools and AI coding agents find vulnerabilities"; the 180 runs span "9 configurations" and "6 models from four families ... from GPT-5.6 and Composer 2.5 to Opus 5.5 and Grok 4.7" (build-phase model switching in Cursor, incl. GPT-5.6 Luna/Terra/Sol, Composer 2.5 Fast, Opus 5.5, Grok 4.7). Same-model? **No** (multi-model build/run; per-config table behind "Read the benchmark" link not deep-read — see Leads).
  - Task set and size: 108 attacker-reachable vulnerabilities across 20 applications (447 annotated flow locations); 180 runs / 9 configurations. Metric: vulnerability detection vs public scorer (detail in linked benchmark).
  - Headline result, raw lines quoted: "Snyk used Cursor to build and run VulnBench 2.0, a public benchmark of 108 attacker-reachable vulnerabilities across 20 applications."; "180 : Benchmark runs completed across 9 configurations".
  - Status: **new**; how read: curl raw HTML; confidence **medium** (headline counts high; per-agent scores not extracted).



---ENTRY---

### Augment Code — 7-tool code-review benchmark (50 PRs)
- Primary URL: https://www.augmentcode.com/blog/we-benchmarked-7-ai-code-review-tools-on-real-world-prs-here-are-the-results
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Augment Code; "Dec 11, 2025", updated Jun 18, 2026.
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): Task set and size: 50 PRs, five large OSS projects ("multi-million..." truncated in excerpt); metric: precision/recall/F-score vs golden comments.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Tool Precision Recall F-score Augment Code Review 65% 55% 59% Cursor Bugbot 60% 41% 49% Greptile 45% 45% 45% Codex Code Review 68% 29% 41% CodeRabbit 36% 43% 39% Claude Code 23% 51% 31% GitHub Copilot 20% 34% 25%".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors.md (blocks: 229)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Augment Code — 7-tool code-review benchmark (50 PRs) -->

  - URL (primary): https://www.augmentcode.com/blog/we-benchmarked-7-ai-code-review-tools-on-real-world-prs-here-are-the-results
  - Publisher / date: Augment Code; "Dec 11, 2025", updated Jun 18, 2026.
  - Harnesses/tools compared: Augment Code Review (GPT-5.2), Cursor Bugbot, Greptile, Codex Code Review, CodeRabbit, Claude Code, GitHub Copilot. Code-review agents, not general coding agents — in scope as agent comparison (note dimension). Same-model? No.
  - Task set and size: 50 PRs, five large OSS projects ("multi-million..." truncated in excerpt); metric: precision/recall/F-score vs golden comments.
  - Headline result, raw lines quoted: "Tool Precision Recall F-score Augment Code Review 65% 55% 59% Cursor Bugbot 60% 41% 49% Greptile 45% 45% 45% Codex Code Review 68% 29% 41% CodeRabbit 36% 43% 39% Claude Code 23% 51% 31% GitHub Copilot 20% 34% 25%".
  - Status: **new**; how read: curl raw HTML; confidence **high**.



---ENTRY---

### Augment Code — Auggie CLI harness rebuild (Pi fork) vs Claude Code on SWE-bench Pro
- Primary URL: https://www.augmentcode.com/blog/auggie-cli-harness-rebuild-53-percent-cheaper
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Augment Code; "Aug 14, 2026", "Last updated: Aug 18, 2026".
- Harnesses / models (lane line): Harnesses compared: Auggie v2 (fork of Pi + Augment Context Engine extension) vs Auggie v1 vs Claude Code on SWE-bench Pro. Same-model? **Yes** implied (same pass rate claim; model not named in extracted lines — Opus context from sibling post, do not assume).
- Task set / size / metric (lane line): Task set and size: SWE-bench Pro identical task set (count not printed in excerpt); metric: cost/task at same pass rate, tokens, per-instance cheaper share.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "On SWE-bench Pro, at the same pass rate, Auggie v2 completes a task for $1.27 where Claude Code spends $2.70. That is 53% cheaper."; "Even though v1 was already 27% less expensive than Claude Code"; "Task pass rate went from 70.8% to 74.2%, and cost per passed trial went from $1.26 to $1.11." (v1→v2); "ended with a fork of Pi , an excellent minimal open-source coding harness by Mario Zechner".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** for quoted lines, **medium** for model identity (not in extracted text).
- Source lane file(s): d3-vendors.md (blocks: 227)
- How read: curl raw HTML; confidence **high** for quoted lines, **medium** for model identity (not in extracted text). | Confidence (lane): high** for quoted lines, **medium** for model identity (not
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Augment Code — Auggie CLI harness rebuild (Pi fork) vs Claude Code on SWE-bench Pro -->

  - URL (primary): https://www.augmentcode.com/blog/auggie-cli-harness-rebuild-53-percent-cheaper
  - Publisher / date: Augment Code; "Aug 14, 2026", "Last updated: Aug 18, 2026".
  - Harnesses compared: Auggie v2 (fork of Pi + Augment Context Engine extension) vs Auggie v1 vs Claude Code on SWE-bench Pro. Same-model? **Yes** implied (same pass rate claim; model not named in extracted lines — Opus context from sibling post, do not assume).
  - Task set and size: SWE-bench Pro identical task set (count not printed in excerpt); metric: cost/task at same pass rate, tokens, per-instance cheaper share.
  - Headline result, raw lines quoted: "On SWE-bench Pro, at the same pass rate, Auggie v2 completes a task for $1.27 where Claude Code spends $2.70. That is 53% cheaper."; "Even though v1 was already 27% less expensive than Claude Code"; "Task pass rate went from 70.8% to 74.2%, and cost per passed trial went from $1.26 to $1.11." (v1→v2); "ended with a fork of Pi , an excellent minimal open-source coding harness by Mario Zechner".
  - Status: **new**; how read: curl raw HTML; confidence **high** for quoted lines, **medium** for model identity (not in extracted text).



---ENTRY---

### Augment Code — Auggie vs Claude Code on Opus 4.7 (Terminal-Bench 2.0 + SWE-bench Pro + private repos)
- Primary URL: https://www.augmentcode.com/blog/auggie-beats-claude-code-on-cost-and-quality
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Augment Code; "May 15, 2026", "Last updated: Jun 18, 2026".
- Harnesses / models (lane line): Harnesses compared: Auggie CLI vs Claude Code, both Opus 4.7 default settings (Harbor framework, GCP n4-highcpu-16). Also Auggie+GPT-5.5/GPT-5.4/Gemini 3.1 variants vs Claude Code baseline. Same-model? **Yes** for headline pair.
- Task set / size / metric (lane line): Task set and size: Terminal-Bench 2.0, 5 attempts/task; SWE-bench Pro, 3 attempts/task (task counts not printed on page excerpt — totals in tokens/cost table only); private-repo suite (counts in "62 of the tasks / 61" lines). Metric: pass rate, tokens by category, total cost.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "We benchmarked Auggie vs Claude Code on Opus 4.7. Auggie takes a modest lead in quality (67.4% vs 66.3% pass rate) while costing ~33% less"; TB2.0 cost table "Total cost (USD) $463.04 $694.50 −33%"; SWE-bench Pro "Total cost (USD) $1,448.63 $1,869.97 −23%"; private repos "Claude Code passed 62 of the tasks; Auggie CLI passed 61 — effectively a tie. But Claude Code spent $6.49 per passing task ($402 total) while Auggie spent $3.90 per passing task ($238 total)."
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** (SWE-bench Pro pass-rate % not printed in extracted table — only tokens/cost; do not infer).
- Source lane file(s): d3-vendors.md (blocks: 226)
- How read: curl raw HTML; confidence **high** (SWE-bench Pro pass-rate % not printed in extracted table — only tokens/cost; do not | Confidence (lane): high** (SWE-bench Pro pass-rate % not printed in extracted t
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Augment Code — Auggie vs Claude Code on Opus 4.7 (Terminal-Bench 2.0 + SWE-bench Pro + private repos) -->

  - URL (primary): https://www.augmentcode.com/blog/auggie-beats-claude-code-on-cost-and-quality
  - Publisher / date: Augment Code; "May 15, 2026", "Last updated: Jun 18, 2026".
  - Harnesses compared: Auggie CLI vs Claude Code, both Opus 4.7 default settings (Harbor framework, GCP n4-highcpu-16). Also Auggie+GPT-5.5/GPT-5.4/Gemini 3.1 variants vs Claude Code baseline. Same-model? **Yes** for headline pair.
  - Task set and size: Terminal-Bench 2.0, 5 attempts/task; SWE-bench Pro, 3 attempts/task (task counts not printed on page excerpt — totals in tokens/cost table only); private-repo suite (counts in "62 of the tasks / 61" lines). Metric: pass rate, tokens by category, total cost.
  - Headline result, raw lines quoted: "We benchmarked Auggie vs Claude Code on Opus 4.7. Auggie takes a modest lead in quality (67.4% vs 66.3% pass rate) while costing ~33% less"; TB2.0 cost table "Total cost (USD) $463.04 $694.50 −33%"; SWE-bench Pro "Total cost (USD) $1,448.63 $1,869.97 −23%"; private repos "Claude Code passed 62 of the tasks; Auggie CLI passed 61 — effectively a tie. But Claude Code spent $6.49 per passing task ($402 total) while Auggie spent $3.90 per passing task ($238 total)."
  - Status: **new**; how read: curl raw HTML; confidence **high** (SWE-bench Pro pass-rate % not printed in extracted table — only tokens/cost; do not infer).



---ENTRY---

### Augment Code — SWE-bench Pro four-agent run (Opus 4.5)
- Primary URL: https://www.augmentcode.com/blog/auggie-tops-swe-bench-pro
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Augment Code; "Feb 4, 2026", updated Jun 18, 2026.
- Harnesses / models (lane line): Harnesses compared: Auggie CLI, Cursor, Claude Code (all Claude Opus 4.5) + OpenAI Codex (model as run by OpenAI; page says three of four agents used Opus 4.5). Same-model? **Yes** for Auggie/Cursor/Claude Code trio.
- Task set / size / metric (lane line): Task set and size: Scale SWE-bench Pro, 731 problems; runs/attempts not stated in excerpt. Metric: solve/pass rate.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "It scored 51.80%, the highest of any agent tested. We also ran Cursor, Claude Code, and OpenAI's Codex on the same 731 problems. Three of those four agents used the exact same model, Claude Opus 4.5."; "Auggie solved 15 more problems than Cursor and 17 more than Claude Code out of 731 total."; Scale scaffold reference "Claude Opus 4.5 hitting 45.89% when run through SWE-Agent".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** for Auggie %; Cursor/Claude Code/Codex exact % not in extracted text (only problem-count gaps) — verify lane to read tables/charts.
- Source lane file(s): d3-vendors.md (blocks: 228)
- How read: curl raw HTML; confidence **high** for Auggie %; Cursor/Claude Code/Codex exact % not in extracted text (only problem-co | Confidence (lane): high** for Auggie %
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Augment Code — SWE-bench Pro four-agent run (Opus 4.5) -->

  - URL (primary): https://www.augmentcode.com/blog/auggie-tops-swe-bench-pro
  - Publisher / date: Augment Code; "Feb 4, 2026", updated Jun 18, 2026.
  - Harnesses compared: Auggie CLI, Cursor, Claude Code (all Claude Opus 4.5) + OpenAI Codex (model as run by OpenAI; page says three of four agents used Opus 4.5). Same-model? **Yes** for Auggie/Cursor/Claude Code trio.
  - Task set and size: Scale SWE-bench Pro, 731 problems; runs/attempts not stated in excerpt. Metric: solve/pass rate.
  - Headline result, raw lines quoted: "It scored 51.80%, the highest of any agent tested. We also ran Cursor, Claude Code, and OpenAI's Codex on the same 731 problems. Three of those four agents used the exact same model, Claude Opus 4.5."; "Auggie solved 15 more problems than Cursor and 17 more than Claude Code out of 731 total."; Scale scaffold reference "Claude Opus 4.5 hitting 45.89% when run through SWE-Agent".
  - Status: **new**; how read: curl raw HTML; confidence **high** for Auggie %; Cursor/Claude Code/Codex exact % not in extracted text (only problem-count gaps) — verify lane to read tables/charts.



---ENTRY---

### BenchGen blog — harness posts re-report others' data [trace, do not count]
- Primary URL: https://benchgen.com/blog/harness-benchmark-leaderboard-2026
- Other URLs traced to it: https://benchgen.com/blog/coding-agent-harness-benchmark-2026, https://benchgen.com/blog/ai-agent-harness-benchmarking-guide-2026, https://benchgen.com/blog
- Publisher / date (lane line, verbatim): Tier: **secondary re-report (do not count)**. Publisher sells a contestant: no (BenchGen sells eval platform; posts end with "how to run a benchmark on BenchGen").
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): What it is: re-reporting of the **Artificial Analysis Coding Agent Index harness comparison (v2.1, read 7 Dec 2026)** — no BenchGen runs seen. Models GLM-5.3-Flash and GPT-6 Luna × 13–14 harnesses. Task set per AA as printed: FrontierCode-AA 2.0 (132) + Terminal-Bench 4.1 (66) + SWE-Atlas-QnA-AA (124), 3 runs each.
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines: "the same GLM-5.3-Flash scores 38.9 in Claude Code and 27.8 in Codex, an 11.1-point gap from the harness alone" / "Run GPT-6 Luna instead and the order flips: Codex is #1 (25.9) and Claude Code drops to #6 (22.2)."
- Tier: B — Tier: **secondary re-report (do not count)**. Publisher sells a contestant: no (BenchGen sells eval platform; posts end with "how to run a benchmark on BenchGen").
- Publisher sells a contestant (lane line): Tier: **secondary re-report (do not count)**. Publisher sells a contestant: no (BenchGen sells eval platform; posts end with "how to run a benchmark on BenchGen").
- Status: new | Lane status line: Status: **new as traced secondary** (d3-vendors.md mentioned benchgen only as capture lead); how read: curl raw HTML; confidence **high** for provenance lines.
- Source lane file(s): d3-vendors-b.md, d4-community-b.md, d5-social.md (blocks: 276, 344, 380)
- How read: curl raw HTML; confidence **high** for provenance lines. | Confidence (lane): high** for provenance lines
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: BenchGen blog — harness posts re-report others' data [trace, do not count] -->

  - URLs (primary, re-reports): https://benchgen.com/blog/harness-benchmark-leaderboard-2026 (Dec 11, 2026), https://benchgen.com/blog/coding-agent-harness-benchmark-2026 (Dec 10, 2026), https://benchgen.com/blog/ai-agent-harness-benchmarking-guide-2026 (Aug 3, 2026, updated in-page through Dec 2026) — blog index https://benchgen.com/blog read 2026-12-23.
  - What they are: BenchGen explicitly re-reads other boards ("Every number below comes from the Harness-Bench public leaderboard , read on 8 Dec 2026" / "Every number below comes from the Artificial Analysis Coding Agent Index harness comparison, read on 7 Dec 2026"). No BenchGen-run trial found in these posts.
  - Traced originals (for merge lane): Harness-Bench (300 tasks = 274 general + 26 multimodal, 7 harnesses × 10 models, 20,454 runs; overall "OpenCode 66.3 … Codex 65.3 … Nanobot 59.7") and Artificial Analysis Coding Agent Index v2.1 harness comparison (GLM-5.3-Flash 38.9 Claude Code vs 27.8 Codex; GPT-6 Luna Codex #1 25.9). Older guide figures (106 tasks × 6 harnesses × 8 models = 5,088 trajectories, 23.8-point gap) are the September Harness-Bench board, superseded in-page by the Dec board — record as version history, not separate benchmarks.
  - Tier: **secondary re-report (do not count)**. Publisher sells a contestant: no (BenchGen sells eval platform; posts end with "how to run a benchmark on BenchGen").
  - Status: **new as traced secondary** (d3-vendors.md mentioned benchgen only as capture lead); how read: curl raw HTML; confidence **high** for provenance lines.

  <!-- d4-community-b.md :: BenchGen — Best Coding Agent Harness 2026 (secondary synthesis of Artificial Analysis Index v2.1) -->

  - URL: https://benchgen.com/blog/coding-agent-harness-benchmark-2026 (built-in browser capture q04; D4 guessed URL 404'd — exact slug via benchgen.com/blog index)
  - Publisher / who ran it; date: BenchGen Blog; "December 10, 2026"
  - What it is: re-reporting of the **Artificial Analysis Coding Agent Index harness comparison (v2.1, read 7 Dec 2026)** — no BenchGen runs seen. Models GLM-5.3-Flash and GPT-6 Luna × 13–14 harnesses. Task set per AA as printed: FrontierCode-AA 2.0 (132) + Terminal-Bench 4.1 (66) + SWE-Atlas-QnA-AA (124), 3 runs each.
  - Headline result, raw source lines: "the same GLM-5.3-Flash scores 38.9 in Claude Code and 27.8 in Codex, an 11.1-point gap from the harness alone" / "Run GPT-6 Luna instead and the order flips: Codex is #1 (25.9) and Claude Code drops to #6 (22.2)."
  - Tier: B-secondary — **do not count**; trace to Artificial Analysis (known board family). Also BenchGen's second post (https://benchgen.com/blog/harness-benchmark-leaderboard-2026, 11 Dec 2026) similarly re-reports Harness-Bench's public leaderboard ("the top five harnesses sit within 1.0 point (OpenCode 66.3 to Codex 65.3)") — same treatment.
  - Publisher sells a contestant: no (sells benchmarking platform; no ranked agent of its own seen)
  - Status: **update to known (secondary, D4 capture q04)**; how read: curl raw HTML; confidence **high** that both posts are syntheses citing their primaries with read dates

  <!-- d5-social.md :: BenchGen re-reads of Artificial Analysis + Harness-Bench indexes (blogs found via built-in browser capture) -->


  - URL (primary sources): (a) https://benchgen.com/blog/coding-agent-harness-benchmark-2026 ("Best Coding Agent Harness 2026: Same Model, 14 Harnesses, Up to 11 Points Apart"); (b) https://benchgen.com/blog/harness-benchmark-leaderboard-2026 ("Harness Benchmark Leaderboard 2026: 7 Harnesses, 10 Models, No Single Winner"). Found via built-in browser capture q04/q01. Both explicitly re-read third-party boards — record as **secondary** (primary boards are other lanes' territory), included because D5 found them via social/search captures and they carry harness-comparison numbers not in the known list in this form.
  - (a) Publisher/date: BenchGen, read 7 Dec 2026 of the Artificial Analysis Coding Agent Index v2.1. Same-model? Two models (GLM-5.3-Flash, GPT-6 Luna) each through 13–14 harnesses at max effort, default settings. Task set: index = FrontierCode-AA 2.0 (132 tasks) + Terminal-Bench 4.1 (66 tasks) + SWE-Atlas-QnA-AA (124 tasks), 3 runs each. Headline lines quoted: "the same GLM-5.3-Flash scores 38.9 in Claude Code and 27.8 in Codex, an 11.1-point gap from the harness alone."; "With OpenAI's GPT-6 Luna it leads the field (25.9). With GLM-5.3-Flash it finishes 13th of 13 (27.8)"; "mini-swe-agent (#2 and #3)".
  - (b) Publisher/date: BenchGen, read 8 Dec 2026 of the Harness-Bench public leaderboard. Same-model? 10 models × 7 harnesses. Task set: 300 tasks (274 general + 26 multimodal for 7 models), 20,454 evaluated runs. Headline lines quoted: "the top five harnesses sit within [1.0 point] (OpenCode 66.3 to Codex 65.3)"; "Claude Code is #1 of 7 for GPT-5.6 Luna and #7 of 7 for Kimi-K3, where OpenCode is #1"; "OpenCode is first (69.5) and Claude Code is last (60.0), 9.5 points behind" (Kimi-K3); "OpenClaw costs $0.153 a task on average… Nanobot costs almost three times as much ($0.435)".
  - Status: **new as BenchGen re-reads; the underlying AA/Harness-Bench boards are known/other-lane** — marked "update/secondary". How read: curl raw HTML + built-in browser capture q04/q01. Confidence: **high** that BenchGen reports these readings; **medium** on the underlying boards (not opened in this lane).



---ENTRY---

### Databricks — One attempt isn't enough: Try Again evaluation
- Primary URL: https://www.databricks.com/blog/one-attempt-isnt-enough-letting-coding-agents-try-again-changes-leaderboard
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Databricks AI Research Team; December 3, 2026.
- Harnesses / models (lane line): Harnesses compared: **six agents/configurations** (page text as fetched centers on models: GPT-6 Astra, Sonnet 5.5/5, GPT-6 Sol et al.; harness identity per row not cleanly extracted — treat as model×attempt study, harness column unclear). Evaluation method varies (one-shot vs "try again" up to 5 attempts), harness fixed per row. Same-model comparison? No (models differ; attempts vary).
- Task set / size / metric (lane line): Task set and size: SWE-bench-Live curated subset ("97 tasks whose ground-truth patches passed in three independent runs") + Databricks Bench V2 ("100 tasks … from internal coding agent usage"). Metric: success by attempt number.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "For example, GPT-6 Astra starts with a 9-11 point lead over both Sonnet 5.5 and GPT-6 Sol, but all three models converge to 95%-97% success by the fifth attempt."; "On SWE-bench-Live, Sonnet 5 initially outperforms GPT-6 Sol by nearly 10 percentage points. However, GPT-6 Sol improves over multiple attempts and ultimately overtakes Sonnet by 5 percentage points"; "the six agents still solve 8-23% more tasks by their fifth attempt" (Bench V2).
- Tier: B — Tier: **scope unclear / B-leaning-out** (attempt-policy effect across models; harness not isolated). Advisory correctly flagged "mostly model-focused".
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (Databricks sells Genie/Smart Routing, not a ranked coding CLI here).
- Status: update to known | Lane status line: Status: **update to known** (new Databricks round/method); how read: curl raw HTML; confidence **medium** (headline lines high; per-row harness mapping not extracted).
- Source lane file(s): d3-vendors-b.md (blocks: 275)
- How read: curl raw HTML; confidence **medium** (headline lines high; per-row harness mapping not extracted). | Confidence (lane): medium** (headline lines high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Databricks — One attempt isn't enough: Try Again evaluation [update to known, mostly model-focused] -->

  - URL (primary): https://www.databricks.com/blog/one-attempt-isnt-enough-letting-coding-agents-try-again-changes-leaderboard (Research, December 3, 2026) — Databricks items in d3-vendors.md are marked known (omp §§2/6: 2026-07-08 multi-million-line study); this is a **different, newer post**.
  - Publisher / date: Databricks AI Research Team; December 3, 2026.
  - Harnesses compared: **six agents/configurations** (page text as fetched centers on models: GPT-6 Astra, Sonnet 5.5/5, GPT-6 Sol et al.; harness identity per row not cleanly extracted — treat as model×attempt study, harness column unclear). Evaluation method varies (one-shot vs "try again" up to 5 attempts), harness fixed per row. Same-model comparison? No (models differ; attempts vary).
  - Task set and size: SWE-bench-Live curated subset ("97 tasks whose ground-truth patches passed in three independent runs") + Databricks Bench V2 ("100 tasks … from internal coding agent usage"). Metric: success by attempt number.
  - Headline result, raw lines quoted: "For example, GPT-6 Astra starts with a 9-11 point lead over both Sonnet 5.5 and GPT-6 Sol, but all three models converge to 95%-97% success by the fifth attempt."; "On SWE-bench-Live, Sonnet 5 initially outperforms GPT-6 Sol by nearly 10 percentage points. However, GPT-6 Sol improves over multiple attempts and ultimately overtakes Sonnet by 5 percentage points"; "the six agents still solve 8-23% more tasks by their fifth attempt" (Bench V2).
  - Tier: **scope unclear / B-leaning-out** (attempt-policy effect across models; harness not isolated). Advisory correctly flagged "mostly model-focused".
  - Publisher sells a contestant: no (Databricks sells Genie/Smart Routing, not a ranked coding CLI here).
  - Status: **update to known** (new Databricks round/method); how read: curl raw HTML; confidence **medium** (headline lines high; per-row harness mapping not extracted).



---ENTRY---

### Elith — HarnessTax explainer (Japanese)
- Primary URL: https://www.elith.ai/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax
- Other URLs traced to it: https://www.elith.ai/en/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax
- Publisher / date (lane line, verbatim): Publisher sells a contestant: no.
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines: "There were 7,092 graded runs in all" / "the paper also lists 36 comparisons in which success rates can be treated as similar; their cost ratios had a median of 1.33× and a maximum of 5.1×" / "With GPT-5.6 Sol on Terminal-Bench 2.0 at high effort, enabling Codex subagents raised the mean cost from USD 0.93 to USD 2.84, or 3.0×. The success rate went from 63.3% to 60.0%"
- Tier: B — Tier: **secondary summary of known HarnessTax/Arena study — do not count separately** (trace to arXiv/Arena primary in D1/D2 lanes).
- Publisher sells a contestant (lane line): Publisher sells a contestant: no.
- Status: update to known | Lane status line: Status: **update to known-in-D4 capture lead**; how read: curl raw HTML; confidence **high** for what the post prints.
- Source lane file(s): d3-vendors-b.md, d4-community-b.md (blocks: 277, 345)
- How read: curl raw HTML; confidence **high** for what the post prints. | Confidence (lane): high** for what the post prints
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Elith — HarnessTax explainer (Japanese) [secondary, traces to known HarnessTax] -->

  - URL (primary): https://www.elith.ai/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax (公開日 2026/12/09) — found via built-in browser capture q12 + Elith knowledge index (guessed English slug → HTTP 404; correct slug above). D4 recorded it capture-only (garbled snippet, numbers unusable); primary now read here.
  - Content: Japanese summary of the HarnessTax preprint (arXiv, 2026-12-03): 8 models × 3 harnesses (Claude Code, Codex CLI, Pi-minus-tools) × 4 benchmarks, 7,092 graded runs. Raw lines quoted (Japanese, translated sense): "8つのモデル…3つのハーネス…Claude Code、Codex CLI、そして4種類のツールだけを与える小さな構成のPi"; "実行は全体で採点済みの7,092回"; median cost ratio 1.33× max 5.1× among 36 similar-success comparisons; subagent variant GPT-5.6 Sol TB2.0 cost $0.93→$2.84 (3.0×), success 63.3%→60.0%.
  - Tier: **secondary summary of known HarnessTax/Arena study — do not count separately** (trace to arXiv/Arena primary in D1/D2 lanes).
  - Publisher sells a contestant: no.
  - Status: **update to known-in-D4 capture lead**; how read: curl raw HTML; confidence **high** for what the post prints.

  <!-- d4-community-b.md :: Elith — Coding Agent Costs Depend on the Harness (HarnessTax explainer; NOT a new run) -->

  - URL: https://www.elith.ai/en/knowledge/ai-agent-cost-optimization-coding-harness-harnesstax (built-in browser capture q12; D4 capture snippet was garbled — exact URL via elith.ai sitemap/knowledge index: /knowledge/ai-agent-cost-optimization-coding-harness-harnesstax)
  - Publisher / who ran it; date: Elith Inc. editorial team; "Published Dec 9, 2026" — Japanese original at /knowledge/ai-agent-cost-optimization-coding-harness-harnesstax (D6 lane territory; English edition read here) 
  - What it is: explainer of the **HarnessTax arXiv preprint (3 Dec 2026, UC Berkeley/Arena)** — no Elith runs.
  - Headline result, raw source lines: "There were 7,092 graded runs in all" / "the paper also lists 36 comparisons in which success rates can be treated as similar; their cost ratios had a median of 1.33× and a maximum of 5.1×" / "With GPT-5.6 Sol on Terminal-Bench 2.0 at high effort, enabling Codex subagents raised the mean cost from USD 0.93 to USD 2.84, or 3.0×. The success rate went from 63.3% to 60.0%"
  - Tier: secondary — do not count separately from HarnessTax paper (other lanes)
  - Publisher sells a contestant: no
  - Status: **update to known (D4 capture-only q12)** — garbled snippet now resolved to a verified secondary; how read: curl raw HTML (EN edition); confidence **high**



---ENTRY---

### Endor Labs — Agent Security League (AI Coding Agent Security Benchmark)
- Primary URL: https://www.endorlabs.com/research/ai-code-security-benchmark
- Other URLs traced to it: https://www.endorlabs.com/ai-code-security-benchmark, https://www.endorlabs.com/learn/
- Publisher / date (lane line, verbatim): Publisher / date: Endor Labs; leaderboard rows dated 2026-02-06 to 2026-11-25 (page read 2026-12-23); extends SusVibes (CMU) per page.
- Harnesses / models (lane line): Harnesses compared: Cursor, Claude Code, Codex, Muse Code, SWE-Agent (filter list verbatim: "Harness: All Cursor Claude Code Codex Muse Code SWE-Agent"). Models vary per row (36 combos). Same-model comparison? **Yes for subsets** (e.g. Fable 5 in Cursor vs Claude Code; most rows differ by model too).
- Task set / size / metric (lane line): Task set and size: "200 tasks drawn from 108 open-source Python projects spanning 77 CWE vulnerability classes" (verbatim); 1 run per combo as listed (runs/attempts not stated per row). Metric: FuncPass (functional tests pass) and SecPass (also passes security tests), plus cheating detection.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "91.6% Highest functional correctness score (Muse Code with Muse Wonder) 36 Agent + model combos independently benchmarked 40.8% Highest security correctness score (Cursor with Gemini 4 Neon)"; table row "01 Cursor Gemini 4 Neon 82.1% 40.8% 2026-11-25"; "09 Muse Code Muse Wonder 91.6% 25.1% 2026-10-24".
  - Additional quoted line: Headline result, raw source lines quoted: "91.6% Highest functional correctness score (Muse Code with Muse Wonder)" ; "40.8% Highest security correctness score (Cursor with Gemini 4 Neon)" ; "36 Agent + model combos independently benchmarked". Top table row: "01 Cursor Gemini 4 Neon 82.1% 40.8% 2026-11-25". Lowest: "36 SWE-Agent Gemini 2.5 Pro 20.7% 4.5% 2026-02-06".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** (full 36-row table in HTML).
- Source lane file(s): d3-vendors.md, d7-dimensions.md (blocks: 217, 462)
- How read: curl raw HTML; confidence **high** (full 36-row table in HTML). | Confidence (lane): high** (full 36-row table in HTML)
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Endor Labs — Agent Security League (AI Coding Agent Security Benchmark) -->

  - URL (primary): https://www.endorlabs.com/research/ai-code-security-benchmark — copies/derivatives: https://www.endorlabs.com/ai-code-security-benchmark (sitemap), per-combo write-ups under https://www.endorlabs.com/learn/ (e.g. `claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result`, `gpt-5-5-sets-a-new-code-security-record-with-cursor-not-codex-in-agent-security-league`, `claude-sonnet-5-with-claude-code-strong-on-function-average-on-security-and-unusually-honest`, `claude-sonnet-5-with-cursor-strong-reasoning-throttled-by-the-harness`, `gemini-4-neon-on-cursor-a-new-top-security-score-paid-for-in-time-and-tokens`, `gpt-6-1-sol-on-codex-astra-level-security-a-third-faster-zero-cheating`, `everyone-wins-their-own-benchmark`, `recall-not-reasoning-how-ai-coding-agents-cheat-security-benchmarks`, `openai-codex-with-gpt-5-6-sol-competitive-zero-cheating-one-unique-django-fix`)
  - Publisher / date: Endor Labs; leaderboard rows dated 2026-02-06 to 2026-11-25 (page read 2026-12-23); extends SusVibes (CMU) per page.
  - Harnesses compared: Cursor, Claude Code, Codex, Muse Code, SWE-Agent (filter list verbatim: "Harness: All Cursor Claude Code Codex Muse Code SWE-Agent"). Models vary per row (36 combos). Same-model comparison? **Yes for subsets** (e.g. Fable 5 in Cursor vs Claude Code; most rows differ by model too).
  - Task set and size: "200 tasks drawn from 108 open-source Python projects spanning 77 CWE vulnerability classes" (verbatim); 1 run per combo as listed (runs/attempts not stated per row). Metric: FuncPass (functional tests pass) and SecPass (also passes security tests), plus cheating detection.
  - Headline result, raw lines quoted: "91.6% Highest functional correctness score (Muse Code with Muse Wonder) 36 Agent + model combos independently benchmarked 40.8% Highest security correctness score (Cursor with Gemini 4 Neon)"; table row "01 Cursor Gemini 4 Neon 82.1% 40.8% 2026-11-25"; "09 Muse Code Muse Wonder 91.6% 25.1% 2026-10-24".
  - Status: **new**; how read: curl raw HTML; confidence **high** (full 36-row table in HTML).

  <!-- d7-dimensions.md :: Endor Labs Agent Security League (AI Coding Agent Security Benchmark) -->

  - URL (primary): https://www.endorlabs.com/research/ai-code-security-benchmark ; extends SusVibes (see next entry). Vendor leaderboard page.
  - Publisher / who ran it; date: Endor Labs. Combos dated 2026-02-06 to 2026-11-25 in table (curl raw HTML, read 2026-12-23).
  - Harnesses compared: Cursor, Claude Code, Codex, Muse Code, SWE-Agent (per filter list in page text). Models: many (Claude Fable/Opus/Sonnet generations, GPT-5.x/6-x, Gemini 2.5-4, GLM-5.2, Composer 2.5...). Same-model comparison? partly — same harness with many models, and same model across harnesses (e.g. Claude Opus 4.8 in Claude Code vs Cursor); not a clean fixed-model design.
  - Task set and size: "200 tasks drawn from 108 open-source Python projects spanning 77 CWE vulnerability classes" (page methodology). Runs/attempts per task not stated on page. Metric: Functional (FuncPass) and Secure (SecPass) — code passes functional tests AND security tests.
  - Headline result, raw source lines quoted: "91.6% Highest functional correctness score (Muse Code with Muse Wonder)" ; "40.8% Highest security correctness score (Cursor with Gemini 4 Neon)" ; "36 Agent + model combos independently benchmarked". Top table row: "01 Cursor Gemini 4 Neon 82.1% 40.8% 2026-11-25". Lowest: "36 SWE-Agent Gemini 2.5 Pro 20.7% 4.5% 2026-02-06".
  - Status: new; how read: curl raw HTML; confidence: high for quoted numbers, medium for design (runs/attempts unstated). Note: Endor sells AppSec; methodology claims prompt hardening/workspace sanitization/cheating detection.



---ENTRY---

### Factory — Legacy-Bench (12 model-agent combos, legacy languages)
- Primary URL: https://factory.com/news/legacy-bench
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Factory; "April 1, 2026".
- Harnesses / models (lane line): Harnesses compared: 12 model-agent combinations (agents incl. GPT-5.3-Codex, Gemini-3.1-Pro, Opus 4.6, GLM-5 named in text; full combo list in charts not fully extracted). Same-model? Mixed (model-agent combos).
- Task set / size / metric (lane line): Task set and size: "hundreds of tasks spanning six legacy language families" (COBOL 46%, Java 7 32%, BASIC 6%, C89 5%...); 10 representative tasks public. Metric: pass rate by language.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Overall pass rates range from 16.9% to 42.5% across the 12 model-agent combinations we evaluated."; "GPT-5.3-Codex: leads overall (42.5%) and leads on COBOL (34.8%)"; "Gemini-3.1-Pro: the most balanced profile (38.7%)".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **medium** (headline range high; full 12-combo table in charts).
- Source lane file(s): d3-vendors.md (blocks: 225)
- How read: curl raw HTML; confidence **medium** (headline range high; full 12-combo table in charts). | Confidence (lane): medium** (headline range high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Factory — Legacy-Bench (12 model-agent combos, legacy languages) -->

  - URL (primary): https://factory.com/news/legacy-bench
  - Publisher / date: Factory; "April 1, 2026".
  - Harnesses compared: 12 model-agent combinations (agents incl. GPT-5.3-Codex, Gemini-3.1-Pro, Opus 4.6, GLM-5 named in text; full combo list in charts not fully extracted). Same-model? Mixed (model-agent combos).
  - Task set and size: "hundreds of tasks spanning six legacy language families" (COBOL 46%, Java 7 32%, BASIC 6%, C89 5%...); 10 representative tasks public. Metric: pass rate by language.
  - Headline result, raw lines quoted: "Overall pass rates range from 16.9% to 42.5% across the 12 model-agent combinations we evaluated."; "GPT-5.3-Codex: leads overall (42.5%) and leads on COBOL (34.8%)"; "Gemini-3.1-Pro: the most balanced profile (38.7%)".
  - Status: **new**; how read: curl raw HTML; confidence **medium** (headline range high; full 12-combo table in charts).



---ENTRY---

### LangWatch — Codex vs Claude Code as background agents (qualitative fleet post)
- Primary URL: https://langwatch.ai/blog/codex-vs-claude-code
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: LangWatch (Rogerio Chaves); July 8, 2026 (capture date; page header date not in fetched text).
- Harnesses / models (lane line): Harnesses compared: Claude Code (builder/background agents that open PRs) vs Codex (reviewer agent) vs CodeRabbit (kept "fast" reviewer) in LangWatch's own fleet. Models not controlled/named per task. Same-model comparison? **No.**
- Task set / size / metric (lane line): Task set and size: production use, no task set/runs stated. Metric: qualitative (rewrite frequency, review misses, cost per merged PR via OpenTelemetry) — no numbers table in fetched text.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Claude Code is the better builder and runs most of our background agents, the ones that open PRs. Codex is the better reviewer"; "We compare on cost per merged PR."; "We also quit reading Codex vs Claude Code benchmarks to decide this."
- Tier: B — Tier: **C observational (qualitative)** — include as vendor field report; no score to verify.
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (LangWatch sells evals/observability; tracks both agents).
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** that no controlled trial is reported.
- Source lane file(s): d3-vendors-b.md (blocks: 268)
- How read: curl raw HTML; confidence **high** that no controlled trial is reported. | Confidence (lane): high** that no controlled trial is reported
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: LangWatch — Codex vs Claude Code as background agents (qualitative fleet post) -->

  - URL (primary): https://langwatch.ai/blog/codex-vs-claude-code (8 Jul 2026 per built-in browser capture q26) — vendor capture lead opened at primary.
  - Publisher / date: LangWatch (Rogerio Chaves); July 8, 2026 (capture date; page header date not in fetched text).
  - Harnesses compared: Claude Code (builder/background agents that open PRs) vs Codex (reviewer agent) vs CodeRabbit (kept "fast" reviewer) in LangWatch's own fleet. Models not controlled/named per task. Same-model comparison? **No.**
  - Task set and size: production use, no task set/runs stated. Metric: qualitative (rewrite frequency, review misses, cost per merged PR via OpenTelemetry) — no numbers table in fetched text.
  - Headline result, raw lines quoted: "Claude Code is the better builder and runs most of our background agents, the ones that open PRs. Codex is the better reviewer"; "We compare on cost per merged PR."; "We also quit reading Codex vs Claude Code benchmarks to decide this."
  - Tier: **C observational (qualitative)** — include as vendor field report; no score to verify.
  - Publisher sells a contestant: no (LangWatch sells evals/observability; tracks both agents).
  - Status: **new**; how read: curl raw HTML; confidence **high** that no controlled trial is reported.



---ENTRY---

### LogRocket — Mid-tier models and harnesses (OpenCode planner-builder-reviewer demo)
- Primary URL: https://blog.logrocket.com/mid-tier-models-agent-harnesses/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: LogRocket Blog; December 18, 2026.
- Harnesses / models (lane line): Harnesses compared: **one harness (OpenCode)** with frontier-only vs hybrid frontier-planner + mid-tier builder/reviewer routing. Same-model comparison? No (routing/mix varies by design).
- Task set / size / metric (lane line): Task set and size: single demo project; successful hybrid vs successful frontier run compared (plus one failed hybrid run disclosed). Runs/attempts: exploratory, authors state "these results are not a controlled comparison."
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "In the recorded test, the successful hybrid run cost about 28.8 percent less than the successful frontier run, but it used 19.3 percent more input tokens and took more than twice as long."; "Its planner accounted for more than 95 percent of the cost ($0.382443); the builder cost $0.016302 and the reviewer $0.002142."
- Tier: B — URL (primary): https://blog.logrocket.com/mid-tier-models-agent-harnesses/ (Andrew Evans, Dec 18, 2026) — LogRocket blog-index hit; capture q07's guessed LogRocket slug (Claude vs OpenCode heavy refactor) was 404 in D4, this different post opened instead. Not D4's heavy-refactor test.
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (LogRocket sells monitoring; harness is OpenCode).
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**. The capture-q07 LogRocket heavy-refactor head-to-head itself remains unlocated (see Leads).
- Source lane file(s): d3-vendors-b.md (blocks: 269)
- How read: curl raw HTML; confidence **high**. The capture-q07 LogRocket heavy-refactor head-to-head itself remains unlocated (see | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: LogRocket — Mid-tier models and harnesses (OpenCode planner-builder-reviewer demo) -->

  - URL (primary): https://blog.logrocket.com/mid-tier-models-agent-harnesses/ (Andrew Evans, Dec 18, 2026) — LogRocket blog-index hit; capture q07's guessed LogRocket slug (Claude vs OpenCode heavy refactor) was 404 in D4, this different post opened instead. Not D4's heavy-refactor test.
  - Publisher / date: LogRocket Blog; December 18, 2026.
  - Harnesses compared: **one harness (OpenCode)** with frontier-only vs hybrid frontier-planner + mid-tier builder/reviewer routing. Same-model comparison? No (routing/mix varies by design).
  - Task set and size: single demo project; successful hybrid vs successful frontier run compared (plus one failed hybrid run disclosed). Runs/attempts: exploratory, authors state "these results are not a controlled comparison."
  - Headline result, raw lines quoted: "In the recorded test, the successful hybrid run cost about 28.8 percent less than the successful frontier run, but it used 19.3 percent more input tokens and took more than twice as long."; "Its planner accounted for more than 95 percent of the cost ($0.382443); the builder cost $0.016302 and the reviewer $0.002142."
  - Tier: **F component/routing ablation inside one harness (scope unclear)**.
  - Publisher sells a contestant: no (LogRocket sells monitoring; harness is OpenCode).
  - Status: **new**; how read: curl raw HTML; confidence **high**. The capture-q07 LogRocket heavy-refactor head-to-head itself remains unlocated (see Leads).



---ENTRY---

### Octomind — Coding Agent Benchmark on 25 Real Pull Requests (octobench)
- Primary URL: https://octomind.run/blog/coding-agent-benchmark-real-prs
- Other URLs traced to it: https://octomind.run/blog/best-ai-coding-agents-2026, https://github.com/Muvon/octobench
- Publisher / date (lane line, verbatim): Publisher / date: Octomind (Don Karter); "July 31, 2026", "updated October 22, 2026".
- Harnesses / models (lane line): Harnesses compared: octomind + glm-5.2, Claude Code + claude-opus-5, Codex + gpt-5.6-sol, OpenCode + glm-5.2 (each at stock single-agent invocation, no tuning). Same-model comparison? **Partly** (Octomind vs OpenCode share GLM-5.2; other two rows pair vendor models).
- Task set / size / metric (lane line): Task set and size: 25 real 2026-merged PRs, 5 languages (python, php, rust, c++, js), mostly post-cutoff; fail-to-pass verified; graded by held-out project tests (+ LLM judge Σ/2500); 1 run per agent per task as presented (25×4). Metric: solved, judge score, cost, wall time.
- Headline result (raw quoted line(s) from lane file): Headline result, raw line quoted: "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h"; summary: "Octomind with an open model solved 24/25 at half the cost."
  - Additional quoted line: Headline result, raw source line (scoreboard as printed): "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h" / Summary line: "Octomind with an open model solved 24/25 at half the cost."
- Tier: B — Tier: **B agent+model pairs, confounded** (one same-model slice: Octomind vs OpenCode on GLM-5.2 = Tier A slice).
- Publisher sells a contestant (lane line): Publisher sells a contestant: **yes** (Octomind, the winner).
- Status: new | Lane status line: Status: **new** (not in d3-vendors.md; also in d4-community.md); how read: curl raw HTML; confidence **high**. Companion ranking post (built-in browser capture q11): https://octomind.run/blog/best-ai-coding-agents-2026 — same 25-task run recapped ("#1: Octomind — 24/25 solved, $63.43, 3.6 hours · #2: Claude Code — 23/25"); not a new trial.
- Source lane file(s): d3-vendors-b.md, d4-community.md, d8-github.md (blocks: 254, 286, 552)
- How read: curl raw HTML; confidence **high**. Companion ranking post (built-in browser capture q11): https://octomind.run/blog/bes | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Octomind — Coding Agent Benchmark on 25 Real Pull Requests (octobench) -->

  - URL (primary): https://octomind.run/blog/coding-agent-benchmark-real-prs — also entered in d4-community.md; vendor facts below.
  - Publisher / date: Octomind (Don Karter); "July 31, 2026", "updated October 22, 2026".
  - Harnesses compared: octomind + glm-5.2, Claude Code + claude-opus-5, Codex + gpt-5.6-sol, OpenCode + glm-5.2 (each at stock single-agent invocation, no tuning). Same-model comparison? **Partly** (Octomind vs OpenCode share GLM-5.2; other two rows pair vendor models).
  - Task set and size: 25 real 2026-merged PRs, 5 languages (python, php, rust, c++, js), mostly post-cutoff; fail-to-pass verified; graded by held-out project tests (+ LLM judge Σ/2500); 1 run per agent per task as presented (25×4). Metric: solved, judge score, cost, wall time.
  - Headline result, raw line quoted: "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h"; summary: "Octomind with an open model solved 24/25 at half the cost."
  - Tier: **B agent+model pairs, confounded** (one same-model slice: Octomind vs OpenCode on GLM-5.2 = Tier A slice).
  - Publisher sells a contestant: **yes** (Octomind, the winner).
  - Status: **new** (not in d3-vendors.md; also in d4-community.md); how read: curl raw HTML; confidence **high**. Companion ranking post (built-in browser capture q11): https://octomind.run/blog/best-ai-coding-agents-2026 — same 25-task run recapped ("#1: Octomind — 24/25 solved, $63.43, 3.6 hours · #2: Claude Code — 23/25"); not a new trial.

  <!-- d4-community.md :: octomind / octobench — Coding Agent Benchmark: AI Coding Agents on 25 Real Pull Requests -->

  - URL: https://octomind.run/blog/coding-agent-benchmark-real-prs (HN 50219161, 2026-10-24)
  - Publisher / who ran it; date: octomind (Don Karter); "July 31, 2026 · updated October 22, 2026"
  - Harnesses compared: octomind + glm-5.2, Claude Code + claude-opus-5, Codex + gpt-5.6-sol, OpenCode + glm-5.2. Same-model comparison? **Partly** — octomind vs OpenCode share GLM-5.2; the other two pair vendor models.
  - Task set and size: "25 real 2026 pull requests in five languages, graded by project tests" (python, php, rust, c++, js); 1 run per agent per task as presented (25 × 4). Metric: solved (held-out project tests), judge Σ/2500, cost, wall time.
  - Headline result, raw source line (scoreboard as printed): "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h" / Summary line: "Octomind with an open model solved 24/25 at half the cost."
  - Status: **new**; how read: curl raw HTML; confidence **high**

  <!-- d8-github.md :: Muvon/octobench — Octomind vs Codex/Claude/OpenCode on real-commit tasks (Octomind source) -->

  - URL: https://github.com/Muvon/octobench (BENCHMARK.md, docs/gold/)
  - Publisher: Muvon (sells Octomind, a contestant). Date: GOLD rounds 2026-11-08–10 (gpt-6.1-sol) and 2026-11-30–12-01 (gpt-6.2-astra). Read 2026-12-23.
  - Harnesses/models: octomind, codex-cli, claude, opencode, pi (image bundles pi). GOLD published columns: codex-cli 0.167.0/0.172.0 vs octomind 0.70.1/0.76.3 on **same model** per column (gpt-6.1-sol, then gpt-6.2-astra), same reasoning/context/container, network sealed. Same-model? **yes** for GOLD.
  - Task set: 80 one-shot real-commit fail-to-pass cases (5 languages) + 25 long-run sequences; GOLD = 13 one-shots + 2 long-run sequences, ≥5 rounds (one-shots) / 3 (sequences).
  - Metric: solve rate, cost/token/time per solve, judge mean.
  - Headline (raw): “| solve — one-shot pass rate | 58.5% (95% CI 46.3%–69.6%) · 38/65 pooled | 58.5% (95% CI 46.3%–69.6%) · 38/65 pooled |” (codex vs octomind, gpt-6.1-sol); “cost per solve $0.59 … $0.45”. Astra column: codex 86.2% (56/65) vs octomind 81.5% (53/65).
  - Tier: **A**.
  - Publisher sells a contestant: **yes — Octomind** (README: “`octomind` is Muvon's own coding agent — we benchmark it under the same fairness rules”).
  - Status: **new** (Advisor note said “possibly the Octomind source” — confirmed: this repo *is* the Octomind benchmark; the octomind.run blog post in D3 is the same test, do not double-count). How read: curl raw BENCHMARK.md; confidence high.



---ENTRY---

### Render — Testing AI coding agents (2025): Cursor vs Claude Code vs Codex vs Gemini CLI
- Primary URL: https://render.com/blog/ai-coding-agents-benchmark
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Render (Mitch Alderson); "August 12, 2025".
- Harnesses / models (lane line): Harnesses compared: Cursor (Claude Sonnet 4 for all tests), Claude Code, Gemini CLI (Pro 2.5), OpenAI Codex CLI. Same-model? **No** (deliberately mixed models/UX).
- Task set / size / metric (lane line): Task set and size: 2 test sets — (1) blank-repo Next.js full-stack app, 1 prompt + follow-ups; (2) two pre-AI repos (large Go API monorepo; Astro.js site). 1 run per tool per test implied. Metric: author score /10, follow-up prompts, setup/deployment notes.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Cursor (9/10) Number of follow-up error prompts: 3"; "Claude Code (7/10) Number of follow-up error prompts: 4"; "OpenAI Codex (5/10) Number of follow-up error prompts: 4"; "Gemini CLI (3/10) Number of follow-up error prompts: 7"; TL;DR "Cursor leads on setup speed, Docker/Render deployment, and code quality, while Claude Code is best for rapid prototypes".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**. Small-N hands-on (2 tasks/tool) — mark size honestly.
- Source lane file(s): d3-vendors.md, d3-vendors-b.md (blocks: 233, 273)
- How read: curl raw HTML; confidence **high**. Small-N hands-on (2 tasks/tool) — mark size honestly. | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Render — Testing AI coding agents (2025): Cursor vs Claude Code vs Codex vs Gemini CLI -->

  - URL (primary): https://render.com/blog/ai-coding-agents-benchmark
  - Publisher / date: Render (Mitch Alderson); "August 12, 2025".
  - Harnesses compared: Cursor (Claude Sonnet 4 for all tests), Claude Code, Gemini CLI (Pro 2.5), OpenAI Codex CLI. Same-model? **No** (deliberately mixed models/UX).
  - Task set and size: 2 test sets — (1) blank-repo Next.js full-stack app, 1 prompt + follow-ups; (2) two pre-AI repos (large Go API monorepo; Astro.js site). 1 run per tool per test implied. Metric: author score /10, follow-up prompts, setup/deployment notes.
  - Headline result, raw lines quoted: "Cursor (9/10) Number of follow-up error prompts: 3"; "Claude Code (7/10) Number of follow-up error prompts: 4"; "OpenAI Codex (5/10) Number of follow-up error prompts: 4"; "Gemini CLI (3/10) Number of follow-up error prompts: 7"; TL;DR "Cursor leads on setup speed, Docker/Render deployment, and code quality, while Claude Code is best for rapid prototypes".
  - Status: **new**; how read: curl raw HTML; confidence **high**. Small-N hands-on (2 tasks/tool) — mark size honestly.

  <!-- d3-vendors-b.md :: Render — Testing AI coding agents (2025) [already in d3-vendors.md, verified] -->

  - URL (primary): https://render.com/blog/ai-coding-agents-benchmark (August 12, 2025) — entry in d3-vendors.md re-verified at primary in this lane; no new numbers beyond D3's. Advisory lead therefore closed as already-covered. Raw lines re-confirmed: "Cursor (9/10) Number of follow-up error prompts: 3"; "Claude Code (7/10) … 4"; "OpenAI Codex (5/10) … 4"; "Gemini CLI (3/10) … 7".
  - Status: **already in d3-vendors.md**; how read: curl raw HTML; confidence **high**.



---ENTRY---

### Snorkel — SlopCodeBench (36 problems × checkpoints, model+harness rows)
- Primary URL: https://snorkel.ai/leaderboard/slopcode-bench/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Snorkel AI (Open Benchmarks Grants); no date printed (read 2026-12-23).
- Harnesses / models (lane line): Harnesses compared: rows are model+harness+effort combos; harness filter verbatim "All Agents Claude Code Codex Cursor CLI Kimi CLI OpenCode". Models vary per row (Composer 2 … Sonnet 4.6). Same-model comparison? **Partially possible** (e.g. same model appears under different harnesses/efforts) but board is organized as pairs with versions/effort confounded.
- Task set / size / metric (lane line): Task set and size: verbatim "36 problems in the v1.0 release 196 total checkpoints 34 model/harness runs evaluated". Metric: Strict/Iso/Core solve %, erosion (code-bloat ratio), verbosity, $/checkpoint.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "1 GPT 5.6 Sol Codex XHigh 0.145.0 14.29 32.14 70.92 $3.84"; "3 Opus 5.5 Claude Code Medium 2.1.280 14.29 29.59 73.98 $0.99"; "14 GLM 5.3 OpenCode XHigh 1.18.26 12.24 23.98 66.33 $1.86".
- Tier: B — Tier: **B agent+model pairs, confounded** (harness column exists; effort/version vary). Code-quality-over-checkpoints dimension.
- Publisher sells a contestant (lane line): Publisher sells a contestant: no.
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** for quoted rows.
- Source lane file(s): d3-vendors-b.md (blocks: 263)
- How read: curl raw HTML; confidence **high** for quoted rows. | Confidence (lane): high** for quoted rows
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Snorkel — SlopCodeBench (36 problems × checkpoints, model+harness rows) -->

  - URL (primary): https://snorkel.ai/leaderboard/slopcode-bench/
  - Publisher / date: Snorkel AI (Open Benchmarks Grants); no date printed (read 2026-12-23).
  - Harnesses compared: rows are model+harness+effort combos; harness filter verbatim "All Agents Claude Code Codex Cursor CLI Kimi CLI OpenCode". Models vary per row (Composer 2 … Sonnet 4.6). Same-model comparison? **Partially possible** (e.g. same model appears under different harnesses/efforts) but board is organized as pairs with versions/effort confounded.
  - Task set and size: verbatim "36 problems in the v1.0 release 196 total checkpoints 34 model/harness runs evaluated". Metric: Strict/Iso/Core solve %, erosion (code-bloat ratio), verbosity, $/checkpoint.
  - Headline result, raw lines quoted: "1 GPT 5.6 Sol Codex XHigh 0.145.0 14.29 32.14 70.92 $3.84"; "3 Opus 5.5 Claude Code Medium 2.1.280 14.29 29.59 73.98 $0.99"; "14 GLM 5.3 OpenCode XHigh 1.18.26 12.24 23.98 66.33 $1.86".
  - Tier: **B agent+model pairs, confounded** (harness column exists; effort/version vary). Code-quality-over-checkpoints dimension.
  - Publisher sells a contestant: no.
  - Status: **new**; how read: curl raw HTML; confidence **high** for quoted rows.



---ENTRY---

### Toloka — Same model, same tasks, 4.4× the cost: Forge vs Harbor (Terminus-2)
- Primary URL: https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Toloka; "November 19, 2026".
- Harnesses / models (lane line): Harnesses compared: Toloka Forge (own, Apache-2.0) vs Harbor with native Terminus-2 agent. Models: 10 (incl. Haiku 5.5, DeepSeek v4.1 Flash, Grok 4.7, GPT-6 Astra, Fable, Sonnet, Gemini, GPT-6 Sol named in text). Same-model? **Yes** (each model in both harnesses).
- Task set / size / metric (lane line): Task set and size: 50 unpublished Terminal-Bench-format tasks × 10 models × 2 harnesses, 150 trials per model-arm; "we ran ten models through 3,000 trials on both harnesses". Metric: accuracy (tests pass), cost, runtime, turn-cap/loop failures.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Under Toloka Forge, it cost $20 and passed 71% of trials. Under Harbor, it cost $82 and scored 13 points lower." (Haiku 5.5); "we ran ten models through 3,000 trials on both harnesses: Harbor with its native Terminus-2 agent, and Toloka Forge"; "DeepSeek v4.1 Flash runs 18 points better under Harbor. Haiku 5.5 runs 13 points worse, and Grok 4.7 13 points worse."; "Toloka Forge is cheaper on eight of ten models, by margins from 1.11× to 4.4×; Harbor is cheaper on Grok and GPT-6 Astra."; board spend "$1,731 on Harbor against $1,414 on Toloka Forge".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**. Vendor sells Forge; Harbor arm stopped at wall-clock per-trial limit (article notes +18 for DeepSeek is "a floor").
- Source lane file(s): d3-vendors.md (blocks: 219)
- How read: curl raw HTML; confidence **high**. Vendor sells Forge; Harbor arm stopped at wall-clock per-trial limit (article notes | Confidence (lane): high**
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Toloka — Same model, same tasks, 4.4× the cost: Forge vs Harbor (Terminus-2) -->

  - URL (primary): https://toloka.ai/blog/same-model-same-tasks-4-times-the-cost-the-harness-nobody-reports/
  - Publisher / date: Toloka; "November 19, 2026".
  - Harnesses compared: Toloka Forge (own, Apache-2.0) vs Harbor with native Terminus-2 agent. Models: 10 (incl. Haiku 5.5, DeepSeek v4.1 Flash, Grok 4.7, GPT-6 Astra, Fable, Sonnet, Gemini, GPT-6 Sol named in text). Same-model? **Yes** (each model in both harnesses).
  - Task set and size: 50 unpublished Terminal-Bench-format tasks × 10 models × 2 harnesses, 150 trials per model-arm; "we ran ten models through 3,000 trials on both harnesses". Metric: accuracy (tests pass), cost, runtime, turn-cap/loop failures.
  - Headline result, raw lines quoted: "Under Toloka Forge, it cost $20 and passed 71% of trials. Under Harbor, it cost $82 and scored 13 points lower." (Haiku 5.5); "we ran ten models through 3,000 trials on both harnesses: Harbor with its native Terminus-2 agent, and Toloka Forge"; "DeepSeek v4.1 Flash runs 18 points better under Harbor. Haiku 5.5 runs 13 points worse, and Grok 4.7 13 points worse."; "Toloka Forge is cheaper on eight of ten models, by margins from 1.11× to 4.4×; Harbor is cheaper on Grok and GPT-6 Astra."; board spend "$1,731 on Harbor against $1,414 on Toloka Forge".
  - Status: **new**; how read: curl raw HTML; confidence **high**. Vendor sells Forge; Harbor arm stopped at wall-clock per-trial limit (article notes +18 for DeepSeek is "a floor").



---ENTRY---

### Warp — Factory Benchmarks / WarpBench (product + internal benchmark)
- Primary URL: https://www.warp.dev/factories/benchmarks
- Other URLs traced to it: https://www.warp.dev/blog/warp-factory-benchmarks, https://www.warp.dev/factories/benchmarks/warpbench, https://www.warp.dev/blog/how-to-eval-your-coding-agents
- Publisher / date (lane line, verbatim): Publisher / date: Warp; 2026-09-02/03, product page live Dec 2026.
- Harnesses / models (lane line): Harnesses compared: product claims matrix over models AND harnesses ("Evaluate agent harnesses side by side, including Warp, Claude Code, and Codex" — benchmarks page; launch post says harness variation "(soon)" at launch, example "Claude Code vs. Codex"). Internal WarpBench run compared model families in Warp harness (GPT 5.6 Sol high winner; example bake-off Grok 4.6 med / GLM 5.3 flash / Claude Opus 5 med). Same-model? WarpBench internal: no (model comparison in one harness).
- Task set / size / metric (lane line): Task set and size: customer's own replayed Factory tasks (counts not published); internal example "5 tasks with 50 LOC or fewer UI changes" is an illustration, not the WarpBench size. Metric: LLM-judge scorers (correctness/quality/efficiency/verbosity/cost), Pareto routing.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Compare models, harnesses, and configurations across quality, correctness, efficiency, and custom scorers." (benchmarks page); "Using Benchmarks, we have already adjusted our internal factory configuration to reduce costs by 63% on certain types of tasks without impacting quality."; "We've used WarpBench to lower internal cost per PR by about 63% over the past couple weeks."; WarpBench case "Cutting our cost per PR from $80 to $30"; "Our task compliance scores went up after the change, from 69% to 87%."
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **medium** (product capability high; WarpBench task N not published — verify lane may find counts in charts).
- Source lane file(s): d3-vendors.md (blocks: 234)
- How read: curl raw HTML; confidence **medium** (product capability high; WarpBench task N not published — verify lane may find cou | Confidence (lane): medium** (product capability high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Warp — Factory Benchmarks / WarpBench (product + internal benchmark) -->

  - URLs: https://www.warp.dev/factories/benchmarks ; https://www.warp.dev/blog/warp-factory-benchmarks (Sep 3, 2026); https://www.warp.dev/factories/benchmarks/warpbench (Sep 2, 2026); how-to post https://www.warp.dev/blog/how-to-eval-your-coding-agents (Dec 17, 2026, method only).
  - Publisher / date: Warp; 2026-09-02/03, product page live Dec 2026.
  - Harnesses compared: product claims matrix over models AND harnesses ("Evaluate agent harnesses side by side, including Warp, Claude Code, and Codex" — benchmarks page; launch post says harness variation "(soon)" at launch, example "Claude Code vs. Codex"). Internal WarpBench run compared model families in Warp harness (GPT 5.6 Sol high winner; example bake-off Grok 4.6 med / GLM 5.3 flash / Claude Opus 5 med). Same-model? WarpBench internal: no (model comparison in one harness).
  - Task set and size: customer's own replayed Factory tasks (counts not published); internal example "5 tasks with 50 LOC or fewer UI changes" is an illustration, not the WarpBench size. Metric: LLM-judge scorers (correctness/quality/efficiency/verbosity/cost), Pareto routing.
  - Headline result, raw lines quoted: "Compare models, harnesses, and configurations across quality, correctness, efficiency, and custom scorers." (benchmarks page); "Using Benchmarks, we have already adjusted our internal factory configuration to reduce costs by 63% on certain types of tasks without impacting quality."; "We've used WarpBench to lower internal cost per PR by about 63% over the past couple weeks."; WarpBench case "Cutting our cost per PR from $80 to $30"; "Our task compliance scores went up after the change, from 69% to 87%."
  - Status: **new**; how read: curl raw HTML; confidence **medium** (product capability high; WarpBench task N not published — verify lane may find counts in charts).



---ENTRY---

### Hangar Harness / Model Tests (alvins82.github.io)
- Primary URL: https://alvins82.github.io/hangar-harness-model-tests/
- Other URLs traced to it: https://efraingaray.com/blog/arneses-agentes-minimax-terminal-bench/, https://techbytes.app/posts/whats-the-best-coding-agent-harness-i-built-a-benchmark/
- Publisher / date (lane line, verbatim): Publisher / who ran it; date: personal GitHub Pages test; date not printed in fetched text (HN date 2026-09-08)
- Harnesses / models (lane line): Harnesses compared: Codex, OMP, OpenCode, DSH / PTC, DSH, Antigravity. Models vary by row (GLM 5.3 Flash Max, Luna 5.6/6 Max, SOL 5.6 Max, Astra 6.0 Max, Qwen 3.8 27B x-high, MiMo v2.6 Pro, Gemini 3.8 Flash High, SOL 6.1 Max). Same-model comparison? **Only for the GLM 5.3 Flash subset** (Codex/OMP/OpenCode rows)
- Task set / size / metric (lane line): Task set and size: 1 prompt ("Build a single-page Three.js sci-fi hangar…") × 1 run per combination; page table as fetched has 14 rows — **conflict with HN title's "10 combinations" recorded; table count is what was seen**. Metric: duration, TTFT, tokens, cost, tool calls/errors, opened-in-browser / screenshot-checked (yes/no).
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines: "I've been testing a simple prompt with different model and harness combinations to work out which one produces best results. I do this in /goal mode." / Example row: "GLM 5.3 Flash Max Codex … 9m 0.232s … 457,685 [input] … $0.015278 … Blocked No" vs "GLM 5.3 Flash Max OMP … 30m 14.979s … 1,678,509 … $0.062639 … Yes Yes" (no overall winner printed in fetched text)
- Tier: B — **FrontierHarness Reddit echoes (capture q19/q12)** — **known** board. Capture snippets ("FrontierHarness tested 9 harnesses on 30 tasks using the same model. Claude Code and DSH Creator both passed 19. Median cost per pass: $18.34 vs …" and "Pass rates: 50% to 67%. Cost per pass: $1.05 to $18.34.") are consistent with D5's FrontierHarness Arena entry (and-01) and add no new primary numbers; Lemmy q="FrontierHarness 9 harnesses 30 tasks cost per pass" returned 0 in this lane. No new entry.
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** for setup/rows quoted, **low** for any ranking (none printed)
- Source lane file(s): d4-community.md, d5-social-b.md (blocks: 299, 412)
- How read: curl raw HTML; confidence **high** for setup/rows quoted, **low** for any ranking (none printed) | Confidence (lane): high** for setup/rows quoted, **low** for any ranking (none
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d4-community.md :: Hangar Harness / Model Tests (alvins82.github.io) -->

  - URL: https://alvins82.github.io/hangar-harness-model-tests/ (HN story 2026-09-08, 126 points: "I tested 10 model/harness combinations on the same Three.js task")
  - Publisher / who ran it; date: personal GitHub Pages test; date not printed in fetched text (HN date 2026-09-08)
  - Harnesses compared: Codex, OMP, OpenCode, DSH / PTC, DSH, Antigravity. Models vary by row (GLM 5.3 Flash Max, Luna 5.6/6 Max, SOL 5.6 Max, Astra 6.0 Max, Qwen 3.8 27B x-high, MiMo v2.6 Pro, Gemini 3.8 Flash High, SOL 6.1 Max). Same-model comparison? **Only for the GLM 5.3 Flash subset** (Codex/OMP/OpenCode rows)
  - Task set and size: 1 prompt ("Build a single-page Three.js sci-fi hangar…") × 1 run per combination; page table as fetched has 14 rows — **conflict with HN title's "10 combinations" recorded; table count is what was seen**. Metric: duration, TTFT, tokens, cost, tool calls/errors, opened-in-browser / screenshot-checked (yes/no).
  - Headline result, raw source lines: "I've been testing a simple prompt with different model and harness combinations to work out which one produces best results. I do this in /goal mode." / Example row: "GLM 5.3 Flash Max Codex … 9m 0.232s … 457,685 [input] … $0.015278 … Blocked No" vs "GLM 5.3 Flash Max OMP … 30m 14.979s … 1,678,509 … $0.062639 … Yes Yes" (no overall winner printed in fetched text)
  - Status: **new**; how read: curl raw HTML; confidence **high** for setup/rows quoted, **low** for any ranking (none printed)

  <!-- d5-social-b.md :: Hangar Harness/Model Tests + Systima token-overhead + Grigio Ship/5-harness tests + Efrain 7-harness MiniMax test — already in other lanes, social traces added (no new D5 entry; add-only facts) -->


  These were discovered in this lane via Bluesky/HN/captures but are already entered with numbers in d4-community.md / d4-community-b.md, so they are recorded here only as social-trace confirmations to prevent double-counting. D5 did not enter them.

  - **Hangar (alvins82.github.io)** — already in d4-community.md ("Hangar Harness / Model Tests"). New social trace in this lane: Bluesky HN-bot echoes q="hangar harness tests" (n=6, e.g. @hnfeed.bsky.social: "I tested 10 model/harness combinations on the same Three.js task https://alvins82.github.io/hangar-harness-model-tests/ [86 points]"). Primary re-read in this lane (curl HTTP 200) confirms harnesses Codex/OMP/OpenCode/DSH/Antigravity and the GLM-5.3-Flash same-model subset; no numbers beyond D4's are claimed here.
  - **Systima Claude Code vs OpenCode token overhead** — already in d4-community.md. New social trace: Bluesky q="systima token overhead" (@clipsoflogic.bsky.social, @durabilitycurve.com: "Claude Code burns 33k tokens of overhead before the prompt. OpenCode: 7k."). Primary re-read confirms 33k vs 7k floor and the T3 reversal; D4 holds the entry.
  - **Grigio Ship Harness Bench + 5-harness jelly-blob test + Pi-vs-OpenCode local post** — already in d4-community.md (+ d8-github.md for the repo). New trace: HN Algolia story 49584681 ("Ship Harness Bench – Same prompt, same model, different harnesses", grigio.github.io) and 49285420 (5-harness post); primary ship page re-read confirms "26 agents · same prompt · different results" with DeepSeek V4 Flash header model. No new numbers claimed.
  - **Efrain Garay 7-harness MiniMax-M3 Terminal-Bench 2.0 test** — already in d4-community-b.md with full table. This lane's re-read of https://efraingaray.com/blog/arneses-agentes-minimax-terminal-bench/ (curl HTTP 200) confirms D4's quoted table (mini-swe-agent 29/39, Codex 26, OpenCode 25 cheapest/fastest, Raven 20 most expensive; "Ninguna diferencia entre dos arneses sobrevive a la corrección por comparaciones múltiples"). D4 also records that D5-era homepage fetch had not located the article URL — now located (also via site sitemap-0.xml in this lane). Status for D5b: **already in d4-community-b.md; D5b adds only the sitemap/social confirmation**.
  - **HarnessMark (fariszr.com/benchmarks)** — already in d4-community.md + summarised by Tech Bytes (https://techbytes.app/posts/whats-the-best-coding-agent-harness-i-built-a-benchmark/, re-read and confirmed consistent: 4 harnesses × 6 models, 10 DeepSWE v1.1 tasks, 560 trials, 346 passes). Tech Bytes summary conflicts-check: both give OpenCode V2/Pi top-two on 4 of 6 models and Claude Code ×1.36–×2.85 on non-Anthropic models — consistent, no conflict recorded. HN trace: Tech Bytes page cites "Hacker News discussion" (story id not extracted). Not re-entered.
  - **Composio best-ai-agent-harnesses (Kimi K3, 25 tasks)** — **known** (omp §§2/6) and fully tabled in d3-vendors.md. This lane re-read the primary (curl HTTP 200) only to verify the capture-q01/q12 snippet ("Hermes Agent passed 20 tasks … lowest cost per successful task at $0.46"); numbers match D3's table (Oh My Pi 22/25 88% … Codex 17/25 68%). No new facts; recorded so the capture lead is closed.
  - **Databricks multi-million-line benchmark (2026-07-08)** — **known** (omp §§2/6; d3-vendors.md marks known without re-reading chart numbers). New facts added here from primary re-read (curl HTTP 200): "When we ran the same model with the same thinking effort through two different harnesses (Claude Code/Codex vs Pi), we observed that the cost per task differed significantly (more than 2x in some cases), while quality remained the same."; "Pi sent about 3x less context per turn."; "Sonnet cost $2.09/task vs Opus's $1.94, while scoring six points lower on task completion (81% vs 87%)"; "GLM 5.2 … statistically tied with Opus 4.8 on quality, but costing $1.28/task against Opus's $1.94." Social trace: Bluesky @druce.ai (2026-07-09) quotes the GLM $1.28/$1.94 line; HN 48837696 comments discuss harness cost effect. Status: **update to known** (first quoted same-model harness numbers for this board in the D5/D3 record; task count still not in page text — Figure 1/2 chart-only, not inferred).
  - **FrontierHarness Reddit echoes (capture q19/q12)** — **known** board. Capture snippets ("FrontierHarness tested 9 harnesses on 30 tasks using the same model. Claude Code and DSH Creator both passed 19. Median cost per pass: $18.34 vs …" and "Pass rates: 50% to 67%. Cost per pass: $1.05 to $18.34.") are consistent with D5's FrontierHarness Arena entry (and-01) and add no new primary numbers; Lemmy q="FrontierHarness 9 harnesses 30 tasks cost per pass" returned 0 in this lane. No new entry.
  - **"Least code" 20-harness Reddit post (capture q19 #7) + "Which model, which harness? I have data" (q19 p2 #6) + blind Harness Arena Reddit posts (q19 #8/#9, q51)** — leads only: capture snippets name no primary URL and no numbers beyond titles; Lemmy/Bluesky/HN searches in this lane for these phrases returned 0 (Lemmy) / no primary (HN). Recorded under leads; not entered (no results line to quote).
  - **Codex-reviewing-Claude 91.4%→82.8% study (captures q20 #7, q11 LeadDev)** — repeated social echo ("Study: Codex reviewing Claude's code dropped the pass rate from 91.4% to 82.8%"; "While Claude scored 91.4% by itself, passing its output to Codex dragged the final pass rate down to 82.8%."). No primary URL in captures; Lemmy/Bluesky searches for it in this lane returned 0. Lead only (see below); not entered as a benchmark (review-pipeline effect, primary unlocated).



---ENTRY---

### Faros AI — agent/productivity telemetry studies (no controlled harness trial found)
- Primary URL: https://www.faros.ai/blog/best-ai-coding-agents-2026
- Other URLs traced to it: https://www.faros.ai/blog/harness-engineering
- Publisher / date (lane line, verbatim): Publisher / date: Faros AI; 2026.
- Harnesses / models (lane line): Harnesses compared: observational telemetry across tools (Claude Code, Cursor, Codex, Copilot named) — no same-task controlled trial extracted. Same-model? No evidence.
- Task set / size / metric (lane line): Task set and size: Faros "Productivity Paradox" cited by Sonar as "telemetry from over 10,000 developers across 1,255 teams" (second-hand via Sonar post — treat as attributed, not Faros-raw verified here).
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted (Faros harness post): "average PR size is up 71.8%, restarts are up 66.7%, and monthly incidents are up 125.4%."; "PRs merged without review are up 76.3%, and time in QA is up 300.6%." (AI-heavy cohort trends, not agent-vs-agent scores).
- Tier: C — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new, scope unclear: field telemetry, not a benchmark trial**; how read: curl raw HTML (2 posts deep-read, rest sitemap titles); confidence **low-medium**. "Build Your Own Bench" product page is a tool, not a published comparison.
- Source lane file(s): d3-vendors.md (blocks: 239)
- How read: curl raw HTML (2 posts deep-read, rest sitemap titles); confidence **low-medium**. "Build Your Own Bench" product page i | Confidence (lane): low-medium**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Faros AI — agent/productivity telemetry studies (no controlled harness trial found) -->

  - URLs: https://www.faros.ai/blog/best-ai-coding-agents-2026 (Jan 2, 2026, review roundup); https://www.faros.ai/blog/harness-engineering (May 22, 2026); pricing/analytics posts exist (claude-code-pricing, openai-codex-pricing, glm-5-2-claude-code-routing-pilot — titles only from sitemap).
  - Publisher / date: Faros AI; 2026.
  - Harnesses compared: observational telemetry across tools (Claude Code, Cursor, Codex, Copilot named) — no same-task controlled trial extracted. Same-model? No evidence.
  - Task set and size: Faros "Productivity Paradox" cited by Sonar as "telemetry from over 10,000 developers across 1,255 teams" (second-hand via Sonar post — treat as attributed, not Faros-raw verified here).
  - Headline result, raw lines quoted (Faros harness post): "average PR size is up 71.8%, restarts are up 66.7%, and monthly incidents are up 125.4%."; "PRs merged without review are up 76.3%, and time in QA is up 300.6%." (AI-heavy cohort trends, not agent-vs-agent scores).
  - Status: **new, scope unclear: field telemetry, not a benchmark trial**; how read: curl raw HTML (2 posts deep-read, rest sitemap titles); confidence **low-medium**. "Build Your Own Bench" product page is a tool, not a published comparison.



---ENTRY---

### OpenRouter — AI Coding Agents Ranked by Real Usage and Cost (observational)
- Primary URL: https://openrouter.ai/blog/insights/ai-coding-agents
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: OpenRouter; December 4, 2026.
- Harnesses / models (lane line): Harnesses compared: usage ranking of CLI agents on OpenRouter (Claude Code, Kilo Code, pi, Codex, Cline, omp, OpenHands + general Hermes/OpenClaw/Strix); session-cost comparison for 4 agents with published cells (Claude Code, Codex, Hermes Agent, Kilo Code) across shared models. Same-model comparison? **Yes for cost cells** (same model, different agent); usage ranking is observational adoption, not a controlled task.
- Task set / size / metric (lane line): Task set and size: no tasks — 30-day traffic Oct 4–Nov 2, 2026 (200T CLI-agent tokens; session-cost cells require ≥200 sessions/≥50 users). Metric: 30-day tokens/requests, median cost of a 10–49-turn session per model.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Claude Code is the most used dedicated coding agent on OpenRouter, with 44.69 trillion tokens (22.3% of all CLI-agent tokens), up 74% on the previous 30 days."; "In a 10 to 49 turn Claude Code session, switching from Claude Opus 5.5 to GPT-6 Luna cuts the median cost from $1.331 to $0.024, about 55 times less."; "Across the 38 models Hermes Agent shares with Claude Code, its median session cost is 0.90 times Claude Code's. Codex comes in at 1.08 times across 11 shared models, and Kilo Code at 1.26 times across 19."; table row "GPT-6 Luna $0.10 / $0.50 $0.024 $0.026 $0.023 $0.034" (Claude Code/Codex/Hermes/Kilo).
- Tier: C — Tier: **C observational / D overhead-cost** (real-traffic telemetry; authors state quality is not measured).
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (OpenRouter is the router all contestants run through; it sells inference access).
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors-b.md (blocks: 267)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: OpenRouter — AI Coding Agents Ranked by Real Usage and Cost (observational) -->

  - URL (primary): https://openrouter.ai/blog/insights/ai-coding-agents (OpenRouter, 12/4/2026 byline; data as-of 2026-11-02/03) — found via built-in browser capture q12 + OpenRouter sitemap.
  - Publisher / date: OpenRouter; December 4, 2026.
  - Harnesses compared: usage ranking of CLI agents on OpenRouter (Claude Code, Kilo Code, pi, Codex, Cline, omp, OpenHands + general Hermes/OpenClaw/Strix); session-cost comparison for 4 agents with published cells (Claude Code, Codex, Hermes Agent, Kilo Code) across shared models. Same-model comparison? **Yes for cost cells** (same model, different agent); usage ranking is observational adoption, not a controlled task.
  - Task set and size: no tasks — 30-day traffic Oct 4–Nov 2, 2026 (200T CLI-agent tokens; session-cost cells require ≥200 sessions/≥50 users). Metric: 30-day tokens/requests, median cost of a 10–49-turn session per model.
  - Headline result, raw lines quoted: "Claude Code is the most used dedicated coding agent on OpenRouter, with 44.69 trillion tokens (22.3% of all CLI-agent tokens), up 74% on the previous 30 days."; "In a 10 to 49 turn Claude Code session, switching from Claude Opus 5.5 to GPT-6 Luna cuts the median cost from $1.331 to $0.024, about 55 times less."; "Across the 38 models Hermes Agent shares with Claude Code, its median session cost is 0.90 times Claude Code's. Codex comes in at 1.08 times across 11 shared models, and Kilo Code at 1.26 times across 19."; table row "GPT-6 Luna $0.10 / $0.50 $0.024 $0.026 $0.023 $0.034" (Claude Code/Codex/Hermes/Kilo).
  - Tier: **C observational / D overhead-cost** (real-traffic telemetry; authors state quality is not measured).
  - Publisher sells a contestant: no (OpenRouter is the router all contestants run through; it sells inference access).
  - Status: **new**; how read: curl raw HTML; confidence **high**.



---ENTRY---

### aictrl — Headless coding-agent CLI benchmark (fresh-container overhead, scripted model)
- Primary URL: https://aictrl.dev/blog/headless-coding-agent-cli-benchmark
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: aictrl.dev (Bulat, co-authored with AI); tested 20 October 2026 (page undated in header; "21 October 2026" byline in text).
- Harnesses / models (lane line): Harnesses compared: aictrl 0.5.4 (own), pi 1.3.0, Codex 0.163.0, OpenCode 2.1.0, Hermes Agent v0.22.2 (pinned source commit), Goose 1.55.0 — each with its native tool loop (toolsets explicitly unequal; pi restricted to 4 default tools, others' defaults include subagent tools). Same-model comparison? **Yes in setup** (one local scripted model, fixed 50 ms delay, for all six) — but the run measures harness overhead with a fake model, not coding ability.
- Task set / size / metric (lane line): Task set and size: fresh 2-CPU/2 GiB containers, empty home; 20 measured single-response attempts per harness + 5 attempts at a 50-file-read memory task (48,000-byte/800-line fixture ×50 distinct paths → "Done."); 2 warmups discarded, interleaved order; separate token-capture campaign (5 single-response + 5 memory sessions, one reference tokenizer o200k_base). Metric: startup→first response, per-turn harness time, cgroup peak RSS, image footprint, token bytes.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "On overhead per job, pi was the lightest overall. Our own CLI, aictrl , won no metric but came second on four: session time, harness time per turn, memory and image size."; "Goose reached the first response in 392 ms at the median, followed by Codex at 471, pi at 522 and aictrl at 579."; "OpenCode 2.1.0 took 926 ms and Hermes 5.5 s"; "pi had the lowest median cgroup peak at 154 MiB, followed by aictrl at 207."; "aictrl and pi covered all 25, OpenCode 80%, Hermes 72%, Goose 68% and Codex 40%." (context-coverage share); disclosure verbatim: "Disclosure: I build aictrl."
- Tier: D — Tier: **D overhead only** (authors state verbatim: "this experiment does not measure whether an agent completes the task, which our next run will").
- Publisher sells a contestant (lane line): Publisher sells a contestant: **yes** (aictrl; disclosed, and it lost most metrics).
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors-b.md (blocks: 256)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: aictrl — Headless coding-agent CLI benchmark (fresh-container overhead, scripted model) -->

  - URL (primary): https://aictrl.dev/blog/headless-coding-agent-cli-benchmark — not in any other lane file found.
  - Publisher / date: aictrl.dev (Bulat, co-authored with AI); tested 20 October 2026 (page undated in header; "21 October 2026" byline in text).
  - Harnesses compared: aictrl 0.5.4 (own), pi 1.3.0, Codex 0.163.0, OpenCode 2.1.0, Hermes Agent v0.22.2 (pinned source commit), Goose 1.55.0 — each with its native tool loop (toolsets explicitly unequal; pi restricted to 4 default tools, others' defaults include subagent tools). Same-model comparison? **Yes in setup** (one local scripted model, fixed 50 ms delay, for all six) — but the run measures harness overhead with a fake model, not coding ability.
  - Task set and size: fresh 2-CPU/2 GiB containers, empty home; 20 measured single-response attempts per harness + 5 attempts at a 50-file-read memory task (48,000-byte/800-line fixture ×50 distinct paths → "Done."); 2 warmups discarded, interleaved order; separate token-capture campaign (5 single-response + 5 memory sessions, one reference tokenizer o200k_base). Metric: startup→first response, per-turn harness time, cgroup peak RSS, image footprint, token bytes.
  - Headline result, raw lines quoted: "On overhead per job, pi was the lightest overall. Our own CLI, aictrl , won no metric but came second on four: session time, harness time per turn, memory and image size."; "Goose reached the first response in 392 ms at the median, followed by Codex at 471, pi at 522 and aictrl at 579."; "OpenCode 2.1.0 took 926 ms and Hermes 5.5 s"; "pi had the lowest median cgroup peak at 154 MiB, followed by aictrl at 207."; "aictrl and pi covered all 25, OpenCode 80%, Hermes 72%, Goose 68% and Codex 40%." (context-coverage share); disclosure verbatim: "Disclosure: I build aictrl."
  - Tier: **D overhead only** (authors state verbatim: "this experiment does not measure whether an agent completes the task, which our next run will").
  - Publisher sells a contestant: **yes** (aictrl; disclosed, and it lost most metrics).
  - Status: **new**; how read: curl raw HTML; confidence **high**.



---ENTRY---

### TestDino Harness Overhead Benchmark
- Primary URL: https://testdino.com/blog/harness-overhead-benchmark
- Other URLs traced to it: https://testdino.com/blog/harness-overhead-benchmark/
- Publisher / date (lane line, verbatim): Publisher: TestDino. Verbatim: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." Method: "we ran on 11 coding agents in one clean Playwright repo on 8 October 2026" ; "Each agent ran 3 times and the table reports the median." Agents verbatim list: "Claude Code, Codex CLI, Cursor, Copilot CLI , Kiro , Cline , Gemini CLI , Qwen Code, OpenCode, Pi, and Aider are all harnesses."
- Harnesses / models (lane line): Harnesses compared (11, each at its own default model): Claude Code 2.1.293 (Claude Opus 5.5), Codex CLI 0.161.0 (GPT-6.1 Sol), Cursor CLI 2026.10.01 (Auto), Copilot CLI 1.0.93 (mai-code-1.1-flash), Kiro CLI 2.28.0 (auto), Cline CLI 2.11.0 (GPT-6 Astra via Cline), Gemini CLI 0.59.0 (Gemini 3.8 Flash), Qwen Code 0.25.0 (Gemini 3.7 Flash via API key), OpenCode 1.18.35 (Gemini 3.6 Flash via API key), Pi 0.73.1 (Gemini 3.7 Flash via API key), Aider 0.86.2 (Gemini 2.5 Flash via API key). Amp dropped (paid credits required). Same-model comparison? **No** — each agent ran its own default model (4 tokenizers); authors argue prefix is a harness property. Treat as overhead ranking, not same-model.
- Task set / size / metric (lane line): Task set and size: one clean Playwright repo (1 config, 1 spec, README, 1 commit), no instruction files/MCP/skills; prompt "Reply with the single word OK", headless; 3 runs per agent, median reported. Metric: first-call input tokens (uncached + cache writes + cache reads).
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens."; "Ask a coding agent to reply with the single word OK and it will send somewhere between 1,894 and 31,798 tokens to the model to do it." Full ranked table (Rank | Agent | First-call input tokens, median of 3): "1 | Kiro CLI 2.28 | 31,798 | not reported | Own estimate; 31,722 of it is tool schemas"; "2 | Claude Code 2.1.293 | 31,480 | 15,919 to 17,809 | Clean profile; real profile 34,161"; "3 | Copilot CLI 1.0.93 | 17,059"; "4 | Codex CLI 0.161 | 14,768"; "5 | Qwen Code 0.25 | 13,677"; "6 | OpenCode 1.18 | 13,437"; "7 | Cursor CLI 2026.10 | 13,174"; "8 | Gemini CLI 0.59 | 9,290"; "9 | Cline CLI 2.11 | 5,382"; "10 | Aider 0.86 | 2.5k"; "11 | Pi 0.73 | 1,894". "The spread between the lightest and heaviest harness is 16.8 times, and the top 2 are within 1% of each other."; "Pi sends 1,894 tokens, and its prompt stayed identical across all 3 runs with zero cache reads"; "Kiro attributes 99.8% of its 31,798 tokens to tools."
  - Additional quoted line: Headline result, raw source lines: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." / "Pi sent 1,894 tokens on its first call, followed by Aider at about 2,500 and Cline at 5,382. Kiro CLI and Claude Code sent the most at 31,798 and 31,480."  **Conflict recorded**: some secondary summaries (and the page's own earlier framing) give the top figure to Claude Code; the FAQ text as fetched assigns 31,798 to Kiro CLI and 31,480 to Claude Code. Both figures are recorded as printed.
- Tier: D — Numbers verbatim: "Pi sends 1,894 tokens" ; "31,722 of its 31,798 tokens are tool definitions" (Kiro) ; "Claude Code's clean-profile figure of 31,480" ; "Cursor's CLI came in at 13,174" ; "Cline's 5,382 is notable because it runs a frontier model, GPT-6 Astra, with a prefix one sixth the size of Claude Code's." Also cites prior studies table (Liu and Han; PointFive; HarnessTax; Vats and Golev; Fan et al.) — those are secondary summaries, primary papers are other lanes' scope; note only.
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (TestDino sells Playwright testing; no ranked agent is its product).
- Status: new | Lane status line: Status: new. How read: curl raw HTML + built-in browser capture q01. Confidence: high.
- Source lane file(s): d1-boards.md, d3-vendors-b.md, d4-community.md, d5-social.md, d7-dimensions.md (blocks: 20, 255, 289, 377, 480)
- How read: curl raw HTML + built-in browser capture q01. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: TestDino Harness Overhead Benchmark -->

  - URL: https://testdino.com/blog/harness-overhead-benchmark (built-in browser capture q01 also describes it)
  - Publisher: TestDino. Verbatim: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." Method: "we ran on 11 coding agents in one clean Playwright repo on 8 October 2026" ; "Each agent ran 3 times and the table reports the median." Agents verbatim list: "Claude Code, Codex CLI, Cursor, Copilot CLI , Kiro , Cline , Gemini CLI , Qwen Code, OpenCode, Pi, and Aider are all harnesses."
  - Numbers verbatim: "Pi sends 1,894 tokens" ; "31,722 of its 31,798 tokens are tool definitions" (Kiro) ; "Claude Code's clean-profile figure of 31,480" ; "Cursor's CLI came in at 13,174" ; "Cline's 5,382 is notable because it runs a frontier model, GPT-6 Astra, with a prefix one sixth the size of Claude Code's." Also cites prior studies table (Liu and Han; PointFive; HarnessTax; Vats and Golev; Fan et al.) — those are secondary summaries, primary papers are other lanes' scope; note only.
  - Metric: first-call input tokens (harness overhead), NOT task success. Same-model? No — each agent ran its default model/config as measured; overhead is harness property.
  - Status: new. How read: curl raw HTML + built-in browser capture q01. Confidence: high.

  <!-- d3-vendors-b.md :: TestDino — Harness Overhead Benchmark: 11 Coding Agents (full table extracted) -->

  - URL (primary): https://testdino.com/blog/harness-overhead-benchmark — headline already a lead in d3-vendors.md ("Built-in browser capture q01"); full primary now read. Also entered in d7-dimensions.md.
  - Publisher / date: TestDino (Ayush Mania); run 8 October 2026, "Updated Nov 21, 2026".
  - Harnesses compared (11, each at its own default model): Claude Code 2.1.293 (Claude Opus 5.5), Codex CLI 0.161.0 (GPT-6.1 Sol), Cursor CLI 2026.10.01 (Auto), Copilot CLI 1.0.93 (mai-code-1.1-flash), Kiro CLI 2.28.0 (auto), Cline CLI 2.11.0 (GPT-6 Astra via Cline), Gemini CLI 0.59.0 (Gemini 3.8 Flash), Qwen Code 0.25.0 (Gemini 3.7 Flash via API key), OpenCode 1.18.35 (Gemini 3.6 Flash via API key), Pi 0.73.1 (Gemini 3.7 Flash via API key), Aider 0.86.2 (Gemini 2.5 Flash via API key). Amp dropped (paid credits required). Same-model comparison? **No** — each agent ran its own default model (4 tokenizers); authors argue prefix is a harness property. Treat as overhead ranking, not same-model.
  - Task set and size: one clean Playwright repo (1 config, 1 spec, README, 1 commit), no instruction files/MCP/skills; prompt "Reply with the single word OK", headless; 3 runs per agent, median reported. Metric: first-call input tokens (uncached + cache writes + cache reads).
  - Headline result, raw lines quoted: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens."; "Ask a coding agent to reply with the single word OK and it will send somewhere between 1,894 and 31,798 tokens to the model to do it." Full ranked table (Rank | Agent | First-call input tokens, median of 3): "1 | Kiro CLI 2.28 | 31,798 | not reported | Own estimate; 31,722 of it is tool schemas"; "2 | Claude Code 2.1.293 | 31,480 | 15,919 to 17,809 | Clean profile; real profile 34,161"; "3 | Copilot CLI 1.0.93 | 17,059"; "4 | Codex CLI 0.161 | 14,768"; "5 | Qwen Code 0.25 | 13,677"; "6 | OpenCode 1.18 | 13,437"; "7 | Cursor CLI 2026.10 | 13,174"; "8 | Gemini CLI 0.59 | 9,290"; "9 | Cline CLI 2.11 | 5,382"; "10 | Aider 0.86 | 2.5k"; "11 | Pi 0.73 | 1,894". "The spread between the lightest and heaviest harness is 16.8 times, and the top 2 are within 1% of each other."; "Pi sends 1,894 tokens, and its prompt stayed identical across all 3 runs with zero cache reads"; "Kiro attributes 99.8% of its 31,798 tokens to tools."
  - Tier: **D overhead only** (startup/first-call tokens; no task success measured).
  - Publisher sells a contestant: no (TestDino sells Playwright testing; no ranked agent is its product).
  - Status: **new** (primary read; d3-vendors.md had capture-only lead); how read: curl raw HTML + table parse; confidence **high**.

  <!-- d4-community.md :: TestDino — Harness Overhead Benchmark: 11 Coding Agents Measured (2026) -->

  - URL: https://testdino.com/blog/harness-overhead-benchmark (HN 50099898, 2026-10-15)
  - Publisher / who ran it; date: TestDino; "we ran on 11 coding agents in one clean Playwright repo on 8 October 2026"; "Updated Nov 21, 2026"
  - Harnesses compared (11): Claude Code, Codex CLI, Cursor, Copilot CLI, Kiro, Cline, Gemini CLI, Qwen Code, OpenCode, Pi, Aider — each with its **default model** (versions/default models in its results table, not extracted in full). Same-model comparison? **No** (each harness's default model).
  - Task set and size: 1 trivial prompt × 3 runs ("Each agent ran 3 times and the table reports the median"); prompt "reply with the single word OK". Metric: first-call input tokens (uncached + cache writes + cache reads).
  - Headline result, raw source lines: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." / "Pi sent 1,894 tokens on its first call, followed by Aider at about 2,500 and Cline at 5,382. Kiro CLI and Claude Code sent the most at 31,798 and 31,480."  **Conflict recorded**: some secondary summaries (and the page's own earlier framing) give the top figure to Claude Code; the FAQ text as fetched assigns 31,798 to Kiro CLI and 31,480 to Claude Code. Both figures are recorded as printed.
  - Status: **new**; how read: curl raw HTML; confidence **high** for quoted FAQ lines, **medium** for per-agent table beyond those quoted

  <!-- d5-social.md :: TestDino Harness Overhead Benchmark — first-call token prefix of 11 agents (found via built-in browser capture) -->


  - URL (primary source): https://testdino.com/blog/harness-overhead-benchmark/ (also found via built-in browser capture q01/q02/q04/q12). 
  - Publisher / who ran it; date: TestDino. Run 8 October 2026, published 21 Nov 2026 (capture + page).
  - Harnesses compared and models used; same-model comparison? 11 agents, each on its own default model (page caveat: 4 tokenizers; "a 5 to 10% gap between neighbours should be read as a tie") — **no** (harness-prefix measurement, each vendor default). Agents named in page text: Claude Code 2.1.293, Codex CLI, Cursor CLI, Copilot CLI, Gemini CLI, Cline, OpenCode, Pi, Qwen Code, Kiro CLI, Aider (Amp dropped for paid credits).
  - Task set and size; metric: one clean Playwright repo, trivial prompt ("reply with the single word OK"), headless, first model call's input tokens (uncached + cache writes + cache reads), 3 runs per agent, median reported.
  - Headline result, raw source lines quoted: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens."; "The spread between the lightest and heaviest harness is 16.8 times"; "Pi sends 1,894 tokens"; "Claude Code's clean-profile figure of 31,480"; "Kiro's own breakdown…: 31,722 of its 31,798 tokens are tool definitions"; "Cursor's CLI came in at 13,174 on the same prompt"; Cline 5,382 (on GPT-6 Astra); Aider "around 2,500 tokens on a model it has an edit-format profile for, and drops to 605 on one it does not." Full ranked table is in the page (chart/table); only text-quoted figures are recorded here.
  - Status: **new**; how read: curl raw HTML + built-in browser capture q01/q02/q04/q12 as discovery. Confidence: **high**.

  <!-- d7-dimensions.md :: TestDino Harness Overhead Benchmark (built-in browser capture + curl) -->

  - URL: https://testdino.com/blog/harness-overhead-benchmark (updated 2026-11-21; run 2026-10-08 in one Playwright repo).
  - Publisher: TestDino. Harnesses (11): Claude Code 2.1.293, Codex CLI 0.161, Cursor CLI 2026.10, Copilot CLI 1.0.93, Kiro CLI 2.28, Cline CLI 2.11, Gemini CLI 0.59, Qwen Code 0.25, OpenCode 1.18, Pi 0.73, Aider 0.86. Models differ by harness default — this measures prefix size, not same-model quality.
  - Task/size/metric: one trivial prompt ("reply with the single word OK"), 11 agents x 3 runs, median first-call input tokens. No accuracy task.
  - Headline raw lines: "The first call alone ranged from 1,894 to 31,798 tokens"; ranked table rows: "1 Kiro CLI 2.28 31,798", "2 Claude Code 2.1.293 31,480", "11 Pi 0.73 1,894"; "The spread between the lightest and heaviest harness is 16.8 times".
  - Status: new; how read: curl raw HTML + built-in browser capture (q02/q04/q12 snippets agree: "1,894 to 31,798 tokens"); confidence high.



---ENTRY---

### Augment Code — CCEval completion benchmark (Augment vs Copilot)
- Primary URL: https://www.augmentcode.com/blog/augment-leads-on-cceval-benchmarking-code-completion-for-continuous-improvement
- Other URLs traced to it: https://www.augmentcode.com/lp/augment-vs-claude-code
- Publisher / date (lane line, verbatim): Publisher / date: Augment; "Apr 20, 2025", updated Jun 18, 2026.
- Harnesses / models (lane line): Harnesses compared: Augment inline completion vs GitHub Copilot (with/without open files). Completion assistants, not CLI agents — scope unclear (autocomplete dimension; include marked).
- Task set / size / metric (lane line): Task set and size: modified CrossCodeEval (count not in excerpt). Metric: accuracy.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Augment: 67% accuracy GitHub Copilot with all open files: 50% accuracy GitHub Copilot without open files: 30% accuracy".
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new, scope unclear: inline completion, not agent harness**; how read: curl raw HTML; confidence **medium**.
- Source lane file(s): d3-vendors.md (blocks: 230)
- How read: curl raw HTML; confidence **medium**. | Confidence (lane): medium**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Augment Code — CCEval completion benchmark (Augment vs Copilot) -->

  - URL (primary): https://www.augmentcode.com/blog/augment-leads-on-cceval-benchmarking-code-completion-for-continuous-improvement; also landing page https://www.augmentcode.com/lp/augment-vs-claude-code ("Augment generated pull requests that matched or exceeded human code quality, significantly outperforming Claude Code" — no numbers extracted; lead only).
  - Publisher / date: Augment; "Apr 20, 2025", updated Jun 18, 2026.
  - Harnesses compared: Augment inline completion vs GitHub Copilot (with/without open files). Completion assistants, not CLI agents — scope unclear (autocomplete dimension; include marked).
  - Task set and size: modified CrossCodeEval (count not in excerpt). Metric: accuracy.
  - Headline result, raw lines quoted: "Augment: 67% accuracy GitHub Copilot with all open files: 50% accuracy GitHub Copilot without open files: 30% accuracy".
  - Status: **new, scope unclear: inline completion, not agent harness**; how read: curl raw HTML; confidence **medium**.



---ENTRY---

### Cline — Open-sourcing evals for open-weight agents (Harbor/Terminal-Bench traces)
- Primary URL: https://cline.bot/blog/open-sourcing-evals-for-open-weight-agents
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Cline; August 18, 2026.
- Harnesses / models (lane line): Harnesses compared: **one harness (Cline)** across models/providers; cross-harness claim is comparative token-size only ("our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses" — no table of rivals in fetched text). Same-model comparison? No (model/provider varies; one provider-route example: GLM-5.2 same build CoreWeave 66/89 74.2% vs OpenRouter 55/89 61.8%).
- Task set / size / metric (lane line): Task set and size: Terminal-Bench 89 tasks via Harbor; rerun-spread tables per model (e.g. minimax-m3 5 reruns 43.8%–56.2%). Metric: pass rate, tokens, net price, tool calls.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Our new SDK lets us measure the average token size of Cline requests, and the conclusion was damning: our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses."; "I can easily score 91% on Terminal Bench if I use Fable's max mode, but it will cost 10 times as much as Kimi K3."; truncation-clamp table "minimax-m2.7 32.6% → 41.6% → 46.1% +13.5 points … glm-5.1 48.3% → 52.8% → 57.3% +9.0 points" (before→fix→final, within Cline).
- Tier: F — Tier: **F component ablation inside one harness / D overhead traces (scope unclear)** — publishes traces/CSVs, no rival-harness results table.
- Publisher sells a contestant (lane line): Publisher sells a contestant: **yes** (Cline).
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high** for quoted lines, **low** for cross-harness relevance.
- Source lane file(s): d3-vendors-b.md (blocks: 265)
- How read: curl raw HTML; confidence **high** for quoted lines, **low** for cross-harness relevance. | Confidence (lane): high** for quoted lines, **low** for cross-harness relevance
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Cline — Open-sourcing evals for open-weight agents (Harbor/Terminal-Bench traces) -->

  - URL (primary): https://cline.bot/blog/open-sourcing-evals-for-open-weight-agents (Ara Khan, August 18, 2026) — Cline sitemap hit not reached by D3 (D3 entered only cline-bench initiative, no scores).
  - Publisher / date: Cline; August 18, 2026.
  - Harnesses compared: **one harness (Cline)** across models/providers; cross-harness claim is comparative token-size only ("our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses" — no table of rivals in fetched text). Same-model comparison? No (model/provider varies; one provider-route example: GLM-5.2 same build CoreWeave 66/89 74.2% vs OpenRouter 55/89 61.8%).
  - Task set and size: Terminal-Bench 89 tasks via Harbor; rerun-spread tables per model (e.g. minimax-m3 5 reruns 43.8%–56.2%). Metric: pass rate, tokens, net price, tool calls.
  - Headline result, raw lines quoted: "Our new SDK lets us measure the average token size of Cline requests, and the conclusion was damning: our requests ran 20–30% heavier than the publicly advertised averages of the most efficient harnesses."; "I can easily score 91% on Terminal Bench if I use Fable's max mode, but it will cost 10 times as much as Kimi K3."; truncation-clamp table "minimax-m2.7 32.6% → 41.6% → 46.1% +13.5 points … glm-5.1 48.3% → 52.8% → 57.3% +9.0 points" (before→fix→final, within Cline).
  - Tier: **F component ablation inside one harness / D overhead traces (scope unclear)** — publishes traces/CSVs, no rival-harness results table.
  - Publisher sells a contestant: **yes** (Cline).
  - Status: **new**; how read: curl raw HTML; confidence **high** for quoted lines, **low** for cross-harness relevance.



---ENTRY---

### Cursor — CursorBench 4.1 (single-harness model board)
- Primary URL: https://cursor.com/cursorbench
- Other URLs traced to it: https://cursor.com/blog/cursorbench, https://cursor.com/evals
- Publisher / date (lane line, verbatim): Publisher / date: Cursor (page now rebranded "Cursor is now Grok Build"); version 4.1, read 2026-12-23 (dates Nov 18 / Oct 7, 2026 in page data).
- Harnesses / models (lane line): Harnesses compared: **one harness (Cursor)**, many models/efforts (GPT-6.3 Astra Max 67.7% #1; Gemini Neon Extra High 65.4%; ~30+ rows with cost/tokens/steps). Same-model? n/a — this is model comparison inside fixed harness.
- Task set / size / metric (lane line): Task set and size: "We evaluate agents on ambiguous, multi-file tasks from real Cursor sessions." (task count not in excerpt). Metric: CursorBench score %, avg cost/task.
- Headline result (raw quoted line(s) from lane file): Headline result, raw line quoted: "1 GPT-6.3 Astra Max 67.7 % $ 11.36 57,249 86" (score, cost/task, tokens/task, steps/task).
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new, scope unclear: single-scaffold board** — include per brief ("if unsure, include and mark") but flag OUT-of-scope risk: omp rules exclude model-only boards in one fixed harness unless a separate agent track exists. No separate harness track seen. How read: curl raw HTML; confidence **high** for scope call.
- Source lane file(s): d3-vendors.md (blocks: 235)
- How read: curl raw HTML; confidence **high** for scope call. | Confidence (lane): high** for scope call
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Cursor — CursorBench 4.1 (single-harness model board) -->

  - URL (primary): https://cursor.com/cursorbench (blog: https://cursor.com/blog/cursorbench); product evals page https://cursor.com/evals redirects/merges to same.
  - Publisher / date: Cursor (page now rebranded "Cursor is now Grok Build"); version 4.1, read 2026-12-23 (dates Nov 18 / Oct 7, 2026 in page data).
  - Harnesses compared: **one harness (Cursor)**, many models/efforts (GPT-6.3 Astra Max 67.7% #1; Gemini Neon Extra High 65.4%; ~30+ rows with cost/tokens/steps). Same-model? n/a — this is model comparison inside fixed harness.
  - Task set and size: "We evaluate agents on ambiguous, multi-file tasks from real Cursor sessions." (task count not in excerpt). Metric: CursorBench score %, avg cost/task.
  - Headline result, raw line quoted: "1 GPT-6.3 Astra Max 67.7 % $ 11.36 57,249 86" (score, cost/task, tokens/task, steps/task).
  - Status: **new, scope unclear: single-scaffold board** — include per brief ("if unsure, include and mark") but flag OUT-of-scope risk: omp rules exclude model-only boards in one fixed harness unless a separate agent track exists. No separate harness track seen. How read: curl raw HTML; confidence **high** for scope call.



---ENTRY---

### JetBrains — Junie Eco Mode internal benchmarks (architect/builder split)
- Primary URL: https://blog.jetbrains.com/junie/2026/10/junie-eco-mode/
- Other URLs traced to it: https://blog.jetbrains.com/junie-sitemap.xml
- Publisher / date (lane line, verbatim): Publisher / date: JetBrains; October 2026.
- Harnesses / models (lane line): Harnesses compared: **one harness (Junie)** with Eco mode on vs off (chosen model plans, cheap GPT-6 Luna builder executes). Models: Opus 5.5, Fable 5.1, Grok 4.7, GPT-5.6 Sol et al. as architect. Same-model comparison? Baseline is same model+effort with Eco off (paired configurations).
- Task set / size / metric (lane line): Task set and size: two private-repo internal benchmarks; "benchmark B (29 paired configurations) and benchmark A (21 paired configurations). These are configuration counts, not task counts." Metric: resolve rate, model cost/task.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "In two internal benchmarks, this approach reduced average model cost per task by 48% and 57%, while average resolve rates changed by less than one percentage point."; "On benchmark B, average model cost per task fell from $2.61 to $1.11 (57.3%) , while the average resolve rate moved from 49.1% to 48.5%"; "On benchmark A, average model cost per task fell from $2.51 to $1.30 (48.1%) ."; table example "Opus 5.5 (max) 55% $4.91 Opus 5.5 (max) + Eco 56% $1.81".
- Tier: F — Tier: **F component ablation inside one harness (scope unclear)**.
- Publisher sells a contestant (lane line): Publisher sells a contestant: **yes** (Junie; Eco mode is its feature).
- Status: new | Lane status line: Status: **new**; how read: curl raw HTML; confidence **high**. No Junie-vs-rival vendor trial found on JetBrains Junie sitemap (all hits are Junie-feature/local-model posts).
- Source lane file(s): d3-vendors-b.md (blocks: 264)
- How read: curl raw HTML; confidence **high**. No Junie-vs-rival vendor trial found on JetBrains Junie sitemap (all hits are Junie- | Confidence (lane): high**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: JetBrains — Junie Eco Mode internal benchmarks (architect/builder split) -->

  - URL (primary): https://blog.jetbrains.com/junie/2026/10/junie-eco-mode/ (Helena Klause, Oct 2026; exact day not in fetched text) — found via https://blog.jetbrains.com/junie-sitemap.xml (D3's JetBrains index read found no Junie-vs-others trial; this is a within-Junie ablation, not Junie vs rivals).
  - Publisher / date: JetBrains; October 2026.
  - Harnesses compared: **one harness (Junie)** with Eco mode on vs off (chosen model plans, cheap GPT-6 Luna builder executes). Models: Opus 5.5, Fable 5.1, Grok 4.7, GPT-5.6 Sol et al. as architect. Same-model comparison? Baseline is same model+effort with Eco off (paired configurations).
  - Task set and size: two private-repo internal benchmarks; "benchmark B (29 paired configurations) and benchmark A (21 paired configurations). These are configuration counts, not task counts." Metric: resolve rate, model cost/task.
  - Headline result, raw lines quoted: "In two internal benchmarks, this approach reduced average model cost per task by 48% and 57%, while average resolve rates changed by less than one percentage point."; "On benchmark B, average model cost per task fell from $2.61 to $1.11 (57.3%) , while the average resolve rate moved from 49.1% to 48.5%"; "On benchmark A, average model cost per task fell from $2.51 to $1.30 (48.1%) ."; table example "Opus 5.5 (max) 55% $4.91 Opus 5.5 (max) + Eco 56% $1.81".
  - Tier: **F component ablation inside one harness (scope unclear)**.
  - Publisher sells a contestant: **yes** (Junie; Eco mode is its feature).
  - Status: **new**; how read: curl raw HTML; confidence **high**. No Junie-vs-rival vendor trial found on JetBrains Junie sitemap (all hits are Junie-feature/local-model posts).



---ENTRY---

### Qodo — PR-benchmark posts (code-review model/agent comparisons in Qodo harness)
- Primary URL: https://www.qodo.ai/blog/benchmarking-gpt-5-on-real-world-code-reviews-with-the-pr-benchmark/
- Other URLs traced to it: https://www.qodo.ai/blog/thinking-vs-thinking-benchmarking-claude-haiku-4-5-and-sonnet-4-5-on-400-real-prs/, https://www.qodo.ai/ai-code-review-benchmark/
- Publisher / date (lane line, verbatim): Publisher / date: Qodo; 2025-08-07 / 2025-10-23.
- Harnesses / models (lane line): Harnesses compared: Qodo review agent with different models (GPT-5 vs predecessors; Haiku 4.5 Thinking vs Sonnet 4.5 Thinking). Single vendor harness, multiple models — **scope unclear / likely model-only** (mirror of CursorBench caution).
- Task set / size / metric (lane line): Task set and size: real-world PR benchmark (count not extracted for GPT-5 post); 400 real PRs for Haiku/Sonnet post. Metric: issue-finding precision/recall-style + pairwise win rate/quality scores.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "It wins 58 % of comparisons, and its suggestions receive higher average quality scores (7.29 vs 6.60)." (Haiku 4.5 Thinking vs Sonnet 4.5 Thinking context — verify lane to confirm direction). GPT-5 post headline not extracted numerically — lead only.
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new, scope unclear: models inside Qodo review harness**; how read: curl raw HTML; confidence **low-medium**.
- Source lane file(s): d3-vendors.md (blocks: 236)
- How read: curl raw HTML; confidence **low-medium**. | Confidence (lane): low-medium**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Qodo — PR-benchmark posts (code-review model/agent comparisons in Qodo harness) -->

  - URLs: https://www.qodo.ai/blog/benchmarking-gpt-5-on-real-world-code-reviews-with-the-pr-benchmark/ (Aug 7, 2025); https://www.qodo.ai/blog/thinking-vs-thinking-benchmarking-claude-haiku-4-5-and-sonnet-4-5-on-400-real-prs/ (Oct 23, 2025); benchmark hub https://www.qodo.ai/ai-code-review-benchmark/
  - Publisher / date: Qodo; 2025-08-07 / 2025-10-23.
  - Harnesses compared: Qodo review agent with different models (GPT-5 vs predecessors; Haiku 4.5 Thinking vs Sonnet 4.5 Thinking). Single vendor harness, multiple models — **scope unclear / likely model-only** (mirror of CursorBench caution).
  - Task set and size: real-world PR benchmark (count not extracted for GPT-5 post); 400 real PRs for Haiku/Sonnet post. Metric: issue-finding precision/recall-style + pairwise win rate/quality scores.
  - Headline result, raw lines quoted: "It wins 58 % of comparisons, and its suggestions receive higher average quality scores (7.29 vs 6.60)." (Haiku 4.5 Thinking vs Sonnet 4.5 Thinking context — verify lane to confirm direction). GPT-5 post headline not extracted numerically — lead only.
  - Status: **new, scope unclear: models inside Qodo review harness**; how read: curl raw HTML; confidence **low-medium**.



---ENTRY---

### Snorkel AI — Agentic Coding 1.0 / 2.0 leaderboards (single-harness model boards)
- Primary URL: https://snorkel.ai/leaderboard/agentic-coding/
- Other URLs traced to it: https://snorkel.ai/leaderboard/agentic-coding-2/, https://snorkel.ai/benchmark-sitemap.xml
- Publisher / date (lane line, verbatim): Publisher / date: Snorkel AI; no dates printed in fetched text (read 2026-12-23).
- Harnesses / models (lane line): Harnesses compared: **one harness (Harbor evaluator)** — models only listed ("View all models"). v1.0: "The Snorkel Agentic Coding benchmark comprises 100 multi-step coding tasks"; v2.0: "200 frontier tasks".
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: v1.0 "1 Claude Opus 4.6 65.2% 2 Claude Opus 4.5 58% 3 Claude Sonnet 4.5 57.6% … 11 Mistral Large 3 13.8%"; v2.0 "GPT-6 Astra led Agentic Coding 2.0 at 47.6% Pass@1, followed by Muse Wonder at 43.6%, GPT-6.1 Sol at 42.8%"; "Five attempts per task support pass-rate calibration" (v2.0 methodology note).
- Tier: F — Harnesses compared: **one harness (Harbor evaluator)** — models only listed ("View all models"). v1.0: "The Snorkel Agentic Coding benchmark comprises 100 multi-step coding tasks"; v2.0: "200 frontier tasks".
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (Snorkel sells data/benchmarks).
- Status: new | Lane status line: Status: **new, scope unclear: single-scaffold board**; how read: curl raw HTML; confidence **high** for scope call.
- Source lane file(s): d3-vendors-b.md (blocks: 262)
- How read: curl raw HTML; confidence **high** for scope call. | Confidence (lane): high** for scope call
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Snorkel AI — Agentic Coding 1.0 / 2.0 leaderboards (single-harness model boards) -->

  - URLs (primary): https://snorkel.ai/leaderboard/agentic-coding/ (Version 1.0, archived) and https://snorkel.ai/leaderboard/agentic-coding-2/ (Version 2.0) — via https://snorkel.ai/benchmark-sitemap.xml (D3 only noted "benchmarks.snorkel.ai hub — not deep-read").
  - Publisher / date: Snorkel AI; no dates printed in fetched text (read 2026-12-23).
  - Harnesses compared: **one harness (Harbor evaluator)** — models only listed ("View all models"). v1.0: "The Snorkel Agentic Coding benchmark comprises 100 multi-step coding tasks"; v2.0: "200 frontier tasks".
  - Headline result, raw lines quoted: v1.0 "1 Claude Opus 4.6 65.2% 2 Claude Opus 4.5 58% 3 Claude Sonnet 4.5 57.6% … 11 Mistral Large 3 13.8%"; v2.0 "GPT-6 Astra led Agentic Coding 2.0 at 47.6% Pass@1, followed by Muse Wonder at 43.6%, GPT-6.1 Sol at 42.8%"; "Five attempts per task support pass-rate calibration" (v2.0 methodology note).
  - Tier: **scope unclear / likely OUT** (models inside one fixed harness; no harness column). Included because brief names Snorkel; verify lane must not count as harness comparison.
  - Publisher sells a contestant: no (Snorkel sells data/benchmarks).
  - Status: **new, scope unclear: single-scaffold board**; how read: curl raw HTML; confidence **high** for scope call.



---ENTRY---

### Snyk — Evo CBOM post-quantum benchmark (harness/context setup comparison)
- Primary URL: https://snyk.io/blog/evo-cbom-post-quantum-benchmark/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Snyk; "December 18, 2026".
- Harnesses / models (lane line): Harnesses compared: agent setups — without Evo CBOM vs Evo CBOM+code vs Evo CBOM-only (no source/shell/GitHub); also vs "the toolkit's image-based agent on 50 services". Models: Opus / Fable (as printed). Same-model? **Yes** per setup row (Opus/Fable columns).
- Task set / size / metric (lane line): Task set and size: two large repos × 6 runs/setup; whole estate 16,620 crypto uses in 887 repos × 3 runs/setup. Metric: coverage vs answer key, cost/run, time/run, precision.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Across the estate (16,620 production uses of cryptography in 887 repositories), Opus with only Evo CBOM answered in about two minutes at $0.95"; table "Without Evo CBOM 50% / 55% $2.65 / $3.73 15 min / 12 min / Evo CBOM + code 75% / 85% $1.11 / $3.69 2 min / 5 min / Evo CBOM only 73% / 75% $0.95 / $2.19 2 min / 3 min" (Opus/Fable).
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new** (security-agent harness/setup comparison; not a general coding-agent shootout); how read: curl raw HTML; confidence **high**.
- Source lane file(s): d3-vendors.md (blocks: 223)
- How read: curl raw HTML; confidence **high**. | Confidence (lane): high**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Snyk — Evo CBOM post-quantum benchmark (harness/context setup comparison) -->

  - URL (primary): https://snyk.io/blog/evo-cbom-post-quantum-benchmark/
  - Publisher / date: Snyk; "December 18, 2026".
  - Harnesses compared: agent setups — without Evo CBOM vs Evo CBOM+code vs Evo CBOM-only (no source/shell/GitHub); also vs "the toolkit's image-based agent on 50 services". Models: Opus / Fable (as printed). Same-model? **Yes** per setup row (Opus/Fable columns).
  - Task set and size: two large repos × 6 runs/setup; whole estate 16,620 crypto uses in 887 repos × 3 runs/setup. Metric: coverage vs answer key, cost/run, time/run, precision.
  - Headline result, raw lines quoted: "Across the estate (16,620 production uses of cryptography in 887 repositories), Opus with only Evo CBOM answered in about two minutes at $0.95"; table "Without Evo CBOM 50% / 55% $2.65 / $3.73 15 min / 12 min / Evo CBOM + code 75% / 85% $1.11 / $3.69 2 min / 5 min / Evo CBOM only 73% / 75% $0.95 / $2.19 2 min / 3 min" (Opus/Fable).
  - Status: **new** (security-agent harness/setup comparison; not a general coding-agent shootout); how read: curl raw HTML; confidence **high**.



---ENTRY---

### Sonar (SonarSource) — code-quality-of-models posts (mostly model-only)
- Primary URL: https://www.sonarsource.com/blog/new-data-on-code-quality-gpt-5-2-high-opus-4-5-gemini-3-and-more/
- Other URLs traced to it: https://www.sonarsource.com/blog/a-comparison-of-claude-opus-4-5-and-4-6/, https://www.sonarsource.com/blog/how-to-achieve-first-pass-quality-with-ai-coding-agents/, https://www.sonarsource.com/blog/cli-vs-ide/
- Publisher / date (lane line, verbatim): Publisher / date: Sonar; dates above.
- Harnesses / models (lane line): Harnesses compared: **models, not harnesses** (GPT-5.2 High, Opus 4.5 Thinking, Gemini 3 Pro et al. generating code scored by SonarQube). Same-model? No. The Sep 2026 post's numbers are citations (Faros/New Relic/CMU), not a Sonar run.
- Task set / size / metric (lane line): Task set and size: not stated in extracted text for Dec 2025 post. Metric: functional pass rate + SonarQube issues (code smells 92–96%), cognitive complexity.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "Opus 4.5 Thinking leads in functional performance with an 83.62% pass rate"; "GPT 5.2 High ranks third in functional performance (80.66%)"; "Code smells dominate across all models—accounting for 92–96% of all detected issues". Opus 4.5 vs 4.6 post (single small JS sample): "Security: 1 Issue (Blocker- E rating) Reliability: 2 Issues (A rating) Maintainability: 4 Issues (A rating)" for one version.
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new, scope unclear / likely OUT (model-only)** — recorded because brief names Sonar for code-quality-of-agents; verify lane must check whether any Sonar post varies harness with model fixed. How read: curl raw HTML; confidence **medium**.
- Source lane file(s): d3-vendors.md (blocks: 237)
- How read: curl raw HTML; confidence **medium**. | Confidence (lane): medium**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Sonar (SonarSource) — code-quality-of-models posts (mostly model-only) -->

  - URLs: https://www.sonarsource.com/blog/new-data-on-code-quality-gpt-5-2-high-opus-4-5-gemini-3-and-more/ (Dec 15, 2025); https://www.sonarsource.com/blog/a-comparison-of-claude-opus-4-5-and-4-6/ (Feb 24, 2026); https://www.sonarsource.com/blog/how-to-achieve-first-pass-quality-with-ai-coding-agents/ (Sep 29, 2026, cites others); https://www.sonarsource.com/blog/cli-vs-ide/ (Jul 28, 2026, no numbers extracted).
  - Publisher / date: Sonar; dates above.
  - Harnesses compared: **models, not harnesses** (GPT-5.2 High, Opus 4.5 Thinking, Gemini 3 Pro et al. generating code scored by SonarQube). Same-model? No. The Sep 2026 post's numbers are citations (Faros/New Relic/CMU), not a Sonar run.
  - Task set and size: not stated in extracted text for Dec 2025 post. Metric: functional pass rate + SonarQube issues (code smells 92–96%), cognitive complexity.
  - Headline result, raw lines quoted: "Opus 4.5 Thinking leads in functional performance with an 83.62% pass rate"; "GPT 5.2 High ranks third in functional performance (80.66%)"; "Code smells dominate across all models—accounting for 92–96% of all detected issues". Opus 4.5 vs 4.6 post (single small JS sample): "Security: 1 Issue (Blocker- E rating) Reliability: 2 Issues (A rating) Maintainability: 4 Issues (A rating)" for one version.
  - Status: **new, scope unclear / likely OUT (model-only)** — recorded because brief names Sonar for code-quality-of-agents; verify lane must check whether any Sonar post varies harness with model fixed. How read: curl raw HTML; confidence **medium**.



---ENTRY---

### Surge AI — We Benchmarked Coding Agent Harnesses (sudo L7, Opus 5.5)
- Primary URL: https://surgehq.ai/blog/benchmarking-coding-agent-harnesses
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Surge AI; page shows both "December 18, 2026" and "November 3, 2026" — conflict recorded, not resolved (built-in browser capture q01 dates it 3 Nov 2026).
- Harnesses / models (lane line): Harnesses compared: vanilla Claude Code (medium), vanilla Claude Code at xhigh effort, Claude Code + Superpowers plugin, Claude Code + Compound Engineering, Claude Code built-in /goal + /code-review. One CLI, different harness setups/effort — not different CLIs. Model: Opus 5.5 fixed throughout. Same-model comparison? **Yes.**
- Task set / size / metric (lane line): Task set and size: "100 real software engineering tasks" from Surge's sudo L7 benchmark (real codebases, underspecified prompts, expert rubrics, 8 dimensions); runs per task not stated in fetched text. Metric: rubric/task score (0–100), cost.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code."; "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions."; "Superpowers improved performance by 2.4 points while increasing cost by just 10%."; "Claude Code's /goal and /code-review combination improved performance by 3.3 points at 1.8× cost."; "Compound Engineering cost 8× as much as vanilla, without a statistically clear improvement in our experiment."
  - Additional quoted line: Headline result, raw source lines: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code." / "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions." / "Superpowers improved performance by 2.4 points while increasing cost by just 10%." / "Compound Engineering cost 8× as much as vanilla, without a statistically clear improvement"
- Tier: F — URL (primary): https://surgehq.ai/blog/benchmarking-coding-agent-harnesses — also entered in d4-community.md (HN 50371340); this entry adds the Tier-F scope call and conflict note for the vendor lane.
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (Surge sells data/benchmarks; none of the four setups is a Surge product).
- Status: new | Lane status line: Status: **new** (not in d3-vendors.md; also in d4-community.md); how read: curl raw HTML; confidence **high** for numbers, **medium** for date.
- Source lane file(s): d3-vendors-b.md, d4-community.md, d5-social.md (blocks: 253, 285, 378)
- How read: curl raw HTML; confidence **high** for numbers, **medium** for date. | Confidence (lane): high** for numbers, **medium** for date
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors-b.md :: Surge AI — We Benchmarked Coding Agent Harnesses (sudo L7, Opus 5.5) -->

  - URL (primary): https://surgehq.ai/blog/benchmarking-coding-agent-harnesses — also entered in d4-community.md (HN 50371340); this entry adds the Tier-F scope call and conflict note for the vendor lane.
  - Publisher / date: Surge AI; page shows both "December 18, 2026" and "November 3, 2026" — conflict recorded, not resolved (built-in browser capture q01 dates it 3 Nov 2026).
  - Harnesses compared: vanilla Claude Code (medium), vanilla Claude Code at xhigh effort, Claude Code + Superpowers plugin, Claude Code + Compound Engineering, Claude Code built-in /goal + /code-review. One CLI, different harness setups/effort — not different CLIs. Model: Opus 5.5 fixed throughout. Same-model comparison? **Yes.**
  - Task set and size: "100 real software engineering tasks" from Surge's sudo L7 benchmark (real codebases, underspecified prompts, expert rubrics, 8 dimensions); runs per task not stated in fetched text. Metric: rubric/task score (0–100), cost.
  - Headline result, raw lines quoted: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code."; "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions."; "Superpowers improved performance by 2.4 points while increasing cost by just 10%."; "Claude Code's /goal and /code-review combination improved performance by 3.3 points at 1.8× cost."; "Compound Engineering cost 8× as much as vanilla, without a statistically clear improvement in our experiment."
  - Tier: **F component ablation inside one harness (scope unclear)** — same Claude Code CLI; setups/effort vary, no second CLI agent. Include per "if unsure, include"; do not count as cross-harness Tier A.
  - Publisher sells a contestant: no (Surge sells data/benchmarks; none of the four setups is a Surge product).
  - Status: **new** (not in d3-vendors.md; also in d4-community.md); how read: curl raw HTML; confidence **high** for numbers, **medium** for date.

  <!-- d4-community.md :: Surge AI — We Benchmarked Coding Agent Harnesses. Thinking Harder Beat All of Them -->

  - URL: https://surgehq.ai/blog/benchmarking-coding-agent-harnesses (HN 50371340, 2026-11-04)
  - Publisher / who ran it; date: Surge AI blog (Nick Heiner, VP of Product). Page shows both "December 18, 2026" and "November 3, 2026" — **conflict recorded, not resolved**; built-in browser capture q01/q02 dates it 3 Nov 2026.
  - Harnesses compared: vanilla Claude Code (medium), vanilla Claude Code xhigh, Claude Code + Superpowers plugin, Claude Code + Compound Engineering, Claude Code + built-in /goal + /code-review. I.e. harness/workflow setups around one agent, not different CLIs. Model: Opus 5.5 fixed. Same-model comparison? **Yes** ("We held the underlying model fixed at Opus 5.5, with medium thinking effort for the harness comparisons and xhigh for the additional vanilla run").
  - Task set and size: "100 real software engineering tasks" from Surge's sudo L7 benchmark; runs per task not stated in the fetched text. Metric: rubric/task score (0–100, eight dimensions), cost.
  - Headline result, raw source lines: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code." / "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions." / "Superpowers improved performance by 2.4 points while increasing cost by just 10%." / "Compound Engineering cost 8× as much as vanilla, without a statistically clear improvement"
  - Status: **new** (scope note: same CLI, different harness setups/effort — in scope as harness comparison); how read: curl raw HTML; confidence **high** for quoted lines, **medium** for date

  <!-- d5-social.md :: Surge AI harness-add-on benchmark — vanilla vs Superpowers / Compound Engineering / goal+review (blog found via built-in browser capture) -->


  - URL (primary source): https://surgehq.ai/blog/benchmarking-coding-agent-harnesses (title "We Benchmarked Coding Agent Harnesses. Thinking Harder Beat All of Them."), found via built-in browser capture q01. (The guessed URL returned the article; date line on page: "December 18, 2026 / November 3, 2026".)
  - Publisher / who ran it; date: Surge AI (Nick Heiner). November 2026.
  - Harnesses compared and models used; same-model comparison? **Yes.** All in Claude Code on Opus 5.5: vanilla Claude Code, Superpowers plugin, Compound Engineering, Claude Code /goal + /code-review, plus vanilla at xhigh effort.
  - Task set and size; metric: 100 real software-engineering tasks from Surge's "sudo L7" benchmark (expert rubrics over 8 dimensions). Metric: rubric score (points), cost multiple.
  - Headline result, raw source lines quoted: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code."; "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions."; "Superpowers improved performance by 2.4 points while increasing cost by just 10%. Claude Code's /goal and /code-review combination improved performance by 3.3 points at 1.8× cost."; "Xhigh delivered the largest improvement we measured, at 3.5× the cost of medium-effort vanilla."
  - Status: **new**; how read: curl raw HTML + built-in browser capture q01 as discovery. Confidence: **high**.



---ENTRY---

### Together AI — coding-agent inference benchmark + model table (not a harness trial)
- Primary URL: https://www.together.ai/blog/coding-agent-benchmarks
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: Together AI; undated in excerpt. Compares inference engines ("31% more TPS than the next fastest OSS engine") and lists model scores (Kimi Code Bench v2, Program Bench, MLS Bench Lite, MCP Atlas...). Models in table incl. Kimi K2.7 Code, GPT-5.5, Claude Opus 4.8. No harness variation.
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Headline raw line: "Claude Opus 4.8 $0.097 ... Kimi K2.7 Code on Together $0.029 ... 70% cheaper per request" (typical-request cost).
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new, scope unclear/out (inference + model table)**; how read: curl raw HTML; confidence **medium**.
- Source lane file(s): d3-vendors.md (blocks: 241)
- How read: curl raw HTML; confidence **medium**. | Confidence (lane): medium**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Together AI — coding-agent inference benchmark + model table (not a harness trial) -->

  - URL: https://www.together.ai/blog/coding-agent-benchmarks
  - Publisher: Together AI; undated in excerpt. Compares inference engines ("31% more TPS than the next fastest OSS engine") and lists model scores (Kimi Code Bench v2, Program Bench, MLS Bench Lite, MCP Atlas...). Models in table incl. Kimi K2.7 Code, GPT-5.5, Claude Opus 4.8. No harness variation.
  - Headline raw line: "Claude Opus 4.8 $0.097 ... Kimi K2.7 Code on Together $0.029 ... 70% cheaper per request" (typical-request cost).
  - Status: **new, scope unclear/out (inference + model table)**; how read: curl raw HTML; confidence **medium**.



---ENTRY---

### Veracode — 2025 GenAI Code Security Report (model security pass rates)
- Primary URL: https://www.veracode.com/blog/genai-code-security-report/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / date: Veracode; "Jul 30, 2025" on page.
- Harnesses / models (lane line): Harnesses compared: LLMs by release date (not agents/harnesses). Same-model? No.
- Task set / size / metric (lane line): Task set and size: code samples across Java/Python/JS/C# security+syntax tests (N not in excerpt). Metric: security pass rate, OWASP Top 10 failures.
- Headline result (raw quoted line(s) from lane file): Headline result, raw lines quoted: "45% of code samples failed security tests and introduced OWASP Top 10 security vulnerabilities into the code."; "Java was the riskiest language, with a 72% security failure rate across tasks."; "Cross-Site Scripting (CWE-80): AI tools failed to defend against it in 86% of relevant code samples."
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new, likely OUT of scope (models only, no harness variation)** — included as checked-and-triaged per brief naming Veracode. How read: curl raw HTML; confidence **medium**.
- Source lane file(s): d3-vendors.md (blocks: 238)
- How read: curl raw HTML; confidence **medium**. | Confidence (lane): medium**
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d3-vendors.md :: Veracode — 2025 GenAI Code Security Report (model security pass rates) -->

  - URL (primary): https://www.veracode.com/blog/genai-code-security-report/ (2026 report teased in nav: "2026 GenAI Code Security Report. View the Report" — not deep-read)
  - Publisher / date: Veracode; "Jul 30, 2025" on page.
  - Harnesses compared: LLMs by release date (not agents/harnesses). Same-model? No.
  - Task set and size: code samples across Java/Python/JS/C# security+syntax tests (N not in excerpt). Metric: security pass rate, OWASP Top 10 failures.
  - Headline result, raw lines quoted: "45% of code samples failed security tests and introduced OWASP Top 10 security vulnerabilities into the code."; "Java was the riskiest language, with a 72% security failure rate across tasks."; "Cross-Site Scripting (CWE-80): AI tools failed to defend against it in 86% of relevant code samples."
  - Status: **new, likely OUT of scope (models only, no harness variation)** — included as checked-and-triaged per brief naming Veracode. How read: curl raw HTML; confidence **medium**.



---ENTRY---

### Zenn — Terminal-Bench 2.1 offline-verifier audit with Harbor oracle agent (single harness, infrastructure test)
- Primary URL: https://zenn.dev/takkuhiro/articles/terminal-bench-isolation-tradeoff
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher / who ran it; date: Zenn user Hirotaka (takkuhiro); published 2026/08/10; runs on Google Cloud VM (n2-standard-8, Ubuntu 24.04).
- Harnesses / models (lane line): Harnesses compared (list) and models used; same-model comparison? **no — single "harness" (Harbor oracle agent, no LLM)**: runs the human-written `solution/solve.sh` oracle under Condition A (default `allow_internet=true` → public) vs Condition B (`network_mode="no-network"`). Scope note: include as a safeguard/infrastructure measurement on the known Terminal-Bench board; **scope unclear: no agent-vs-agent comparison, but it measures a harness-level (Harbor network policy) effect on scores**.
- Task set / size / metric (lane line): Task set and size (tasks x runs/attempts); metric: Terminal-Bench 2.1, all 89 tasks × 2 conditions; reward 1.0 pass, wall time, failure-stage classification (solve vs verify).
- Headline result (raw quoted line(s) from lane file): Harnesses compared (list) and models used; same-model comparison? **no — single "harness" (Harbor oracle agent, no LLM)**: runs the human-written `solution/solve.sh` oracle under Condition A (default `allow_internet=true` → public) vs Condition B (`network_mode="no-network"`). Scope note: include as a safeguard/infrastructure measurement on the known Terminal-Bench board; **scope unclear: no agent-vs-agent comparison, but it measures a harness-level (Harbor network policy) effect on scores**.
  - Additional quoted line: Status: **new** (new measurement about a known board; mark "update to known" if the synthesis prefers board-anchored counting); how read: curl raw HTML; confidence **high** (oracle design isolates environment as the only variable, as author states).
- Tier: F — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: **new** (new measurement about a known board; mark "update to known" if the synthesis prefers board-anchored counting); how read: curl raw HTML; confidence **high** (oracle design isolates environment as the only variable, as author states).
- Source lane file(s): d6-nonenglish.md (blocks: 426)
- How read: curl raw HTML; confidence **high** (oracle design isolates environment as the only variable, as author states). | Confidence (lane): high** (oracle design isolates environment as the only varia
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d6-nonenglish.md :: Zenn — Terminal-Bench 2.1 offline-verifier audit with Harbor oracle agent (single harness, infrastructure test) -->

  - URL (primary): https://zenn.dev/takkuhiro/articles/terminal-bench-isolation-tradeoff — Terminal-Benchのネットワークを閉じると全滅する理由 —— 採点系のオフライ化と、エージェントからの分離 [Why closing Terminal-Bench's network wipes everything out — taking the verifier offline and separating it from the agent]
  - Publisher / who ran it; date: Zenn user Hirotaka (takkuhiro); published 2026/08/10; runs on Google Cloud VM (n2-standard-8, Ubuntu 24.04).
  - Harnesses compared (list) and models used; same-model comparison? **no — single "harness" (Harbor oracle agent, no LLM)**: runs the human-written `solution/solve.sh` oracle under Condition A (default `allow_internet=true` → public) vs Condition B (`network_mode="no-network"`). Scope note: include as a safeguard/infrastructure measurement on the known Terminal-Bench board; **scope unclear: no agent-vs-agent comparison, but it measures a harness-level (Harbor network policy) effect on scores**.
  - Task set and size (tasks x runs/attempts); metric: Terminal-Bench 2.1, all 89 tasks × 2 conditions; reward 1.0 pass, wall time, failure-stage classification (solve vs verify).
  - Headline result, with the raw source line quoted: 「条件Bは1タスクも通りませんでした。」[Condition B passed not a single task.] Table: Condition A 85/89 (56m38s), Condition B 0/89 (17m40s); of the 85 A-passing tasks, B failures split 21 solve-stage (25%) / 64 verify-stage (75%). Also: 「89タスク中82タスクが、テストを実行するためのツールを毎回ネットから取ってきます。」[82 of 89 tasks fetch their test tooling from the network every time.]
  - Status: **new** (new measurement about a known board; mark "update to known" if the synthesis prefers board-anchored counting); how read: curl raw HTML; confidence **high** (oracle design isolates environment as the only variable, as author states).


## Tier E — tool with no published results (short list, do not count)

- **Harness Arena (Ondemand-OSS) — blind pairwise arena platform + live site** — https://github.com/Ondemand-OSS/harness-arena — [d1-boards-b.md] —  - URL (primary): https://github.com/Ondemand-OSS/harness-arena ; live https://www.harness-arena.ai/ - Publisher: Ondemand-OSS. gh description verbatim: "Blind, LMSYS-style arena for comparing AI coding agent harnesses (Claude Code, Codex CLI, OpenClaw, Hermes, OnDemand) instead of models. Same task
- **Coding2Anything (arXiv:2612.11844) — survey, no new race** — https://arxiv.org/abs/2612.11844 — [d2-papers-b.md] —  - URL (primary source): https://arxiv.org/abs/2612.11844 - Publisher / who ran it; date: arXiv authors; submitted 6 Dec 2026, v2 revised 10 Dec 2026 - Harnesses compared (list) and models used; same-model comparison? Review across seven domains (media, interactive worlds, physical control) — no new
- **Inside the Scaffold: Source-Code Taxonomy of 13 Coding Agent Scaffolds (arXiv:2604.03515) — census, no race** — https://arxiv.org/abs/2604.03515 — [d2-papers-b.md] —  - URL (primary source): https://arxiv.org/abs/2604.03515 - Publisher / who ran it; date: Benjamin Rombaut; submitted 3 Apr 2026, revised 10 Apr 2026 - Harnesses compared (list) and models used; same-model comparison? 13 open-source scaffolds dissected at pinned commits (names in paper, not abstract
- **LoCoBench-Agent: Long-Context Interactive Agent Eval (arXiv:2511.13998) — scope unclear** — https://arxiv.org/abs/2511.13998 — [d2-papers-b.md] —  - URL (primary source): https://arxiv.org/abs/2511.13998 - Publisher / who ran it; date: arXiv authors (HF record); 17 Nov 2025 - Harnesses compared (list) and models used; same-model comparison? Models evaluated in one fixed 8-tool agent framework (scaffold fixed) — model board, not harness race; 
- **Position: Coding Benchmarks Are Misaligned with Agentic SE (arXiv:2606.17799) — no race** — https://arxiv.org/abs/2606.17799 — [d2-papers-b.md] —  - URL (primary source): https://arxiv.org/abs/2606.17799 - Publisher / who ran it; date: Maria I. Gorinova et al.; submitted 16 Jun 2026, v2 18 Jul 2026 - Harnesses compared (list) and models used; same-model comparison? No new runs; argues scores conflate model+harness+environment (no results line
- **Cline — cline-bench initiative (benchmark creation, no comparative scores yet)** — https://cline.bot/blog/cline-bench-initiative — [d3-vendors.md] —  - URL: https://cline.bot/blog/cline-bench-initiative (Nov 20, 2025) - Publisher: Cline. Announces building Harbor-format tasks from real Cline failures; no agent-vs-agent results published in post. Also sitemap shows https://cline.bot/blog/llm-benchmarks (not deep-read — lead). - Status: **new (ini
- **agentkube/SRE-bench** — https://github.com/agentkube/SRE-bench — [d7-dimensions.md] —  - URL: https://github.com/agentkube/SRE-bench - Publisher: agentkube. Harnesses: baseline agents TBD ("The repo will host modular scenarios... and baseline agents"). Tasks: K8s incident response/infra/observability; planned metrics quoted: "time-to-diagnose, safe remediation rate, MTTR, and explain
- **Airine/coding-harness-benchmark (“Coding Harness Arena”) — tool + imported baselines, no own run** — https://github.com/Airine/coding-harness-benchmark — [d8-github.md] —  - URL: https://github.com/Airine/coding-harness-benchmark (README.md, web/benchmark-results.json) - Publisher: Airine. Date: 2026. Read 2026-12-23. - Harnesses/models: claude-code, codex, opencode adapters (M×N matrix, human pairwise verdicts in SQLite). Published `web/benchmark-results.json` rows 
- **Buffon (Pi-in-Go/buffon) — harness-overhead benchmark, no published results yet** — https://github.com/Pi-in-Go/buffon — [d1-boards-b.md] —  - URL (primary): https://github.com/Pi-in-Go/buffon - Publisher: Pi-in-Go community. Verbatim: "Buffon runs Pi and the agents built on or around it, such as PiG and Pi-Bolt, through the same scripted tasks. Every harness talks to the same scripted model, so a number is the cost of the harness itsel
- **cli-arena (dev.to, littlepig) — Why Most AI Coding CLI Benchmarks Are Broken** — https://dev.to/p12bbbb/why-most-ai-coding-cli-benchmarks-are-broken-and-how-i-built-cli-arena-to-fix-mine-2ld7 — [d4-community.md] —  - URL: https://dev.to/p12bbbb/why-most-ai-coding-cli-benchmarks-are-broken-and-how-i-built-cli-arena-to-fix-mine-2ld7 (Dec 7, 2026 harvest) - Publisher / who ran it; date: personal dev.to post; Dec 7 (2026) - Harnesses compared: Codex CLI, Claude Code, Antigravity (agy) (+ custom adapters). Models 
- **CRBugBench — code review agents bug detection** — https://github.com/malusamayo/CRBugBench — [d7-dimensions.md] —  - URL: https://github.com/malusamayo/CRBugBench ; paper described as "(When) Should a Software Factory be Lights-off? Benchmarking Code Review Agents on Bug Detection" (link empty in README). - Publisher / date: repo owner malusamayo; Harbor-format rebuild. Date not in README fetched. - Harnesses c
- **GitHub repo — HangYu8123/MiHaCoBench** — https://github.com/HangYu8123/MiHaCoBench — [d4-community.md] —  - URL: https://github.com/HangYu8123/MiHaCoBench (gh: 42 stars, pushed 2026-07-19) - Publisher / who ran it; date: repo owner - Harnesses compared: any harness command via `--run-harness "claude -p 'Read TASK.md and implement it' …"` (example). Scores "model–harness configurations, not models in is
- **GitHub repo — mrexodia/harness-benchmark (fishing game, blind rating)** — https://github.com/mrexodia/harness-benchmark — [d4-community.md] —  - URL: https://github.com/mrexodia/harness-benchmark (gh: 2 stars, pushed 2026-11-22; "[Slop] Blindly compare harnesses with a pixel-art fishing game") - Publisher / who ran it; date: repo owner; idea credited in README to "Otis' AI Lab, in this video" (youtube.com/watch?v=V8M9uXxAsP0 — cross-ref a
- **HarnessRank (harnessrank.net) — multi-harness leaderboard with no published rows yet** — https://harnessrank.net — [d4-community-b.md] —  - URL: https://harnessrank.net (via built-in browser capture q29) - Publisher / who ran it; date: HarnessRank; read 2026-12-23; "Data current as of — · terminal-bench-2.1 · — harnesses" (dates blank as printed) - Design as printed: "We run several of them on the same benchmark with the same model" 
- **kubernetes-sigs/devops-bench** — https://github.com/kubernetes-sigs/devops-bench — [d7-dimensions.md] —  - URL: https://github.com/kubernetes-sigs/devops-bench - Publisher: kubernetes-sigs (community). Date: not in README fetched (check repo createdAt if needed — not fetched). - Harnesses: configurable (`--agent-type`, default gemini-cli; also openclaw listed); models via AGENT_PROVIDER/AGENT_MODEL. S
- **OpenCastor Agent Harness Evaluator Leaderboard — robotics harness evaluator (HN/Bluesky trace; Tier E/scope-unclear)** — https://github.com/craigm26/OpenCastor — [d5-social-b.md] —   - URL (primary source): https://craigm26.github.io/OpenCastor/ (leaderboard shell; curl HTTP 200, 1,189 bytes, title only — results script-rendered/not extracted) + repo https://github.com/craigm26/OpenCastor (gh repo view: created 2026-02-16, updated 2026-11-05). Discovery: HN Algolia story 47495
- **Pasquale Minervini (neuralnoise.com) — [WIP] Benchmarking Local LLMs Against Coding Agent Harnesses (harness-bench)** — https://neuralnoise.com/2026/harness-bench-wip/ — [d4-community-b.md] —  - URL: https://neuralnoise.com/2026/harness-bench-wip/ (found via built-in browser capture q29 Bing result; guessed /harness-bench-wip slug 404'd — correct dated slug via site homepage links) - Publisher / who ran it; date: Pasquale Minervini personal blog; "28 Apr 2026" - Harnesses compared: Aider
- **ribauderie/HarnessAnalysis — OpenCode overhead under GitHub Actions (single harness published)** — https://github.com/ribauderie/HarnessAnalysis — [d8-github.md] —  - URL: https://github.com/ribauderie/HarnessAnalysis (README.md, OPENCODE.md, results/opencode/latest.json) - Publisher: ribauderie. Date: latest run 2026-12-21 (run #4). Read 2026-12-23. - Harnesses/models: OpenCode only published (Claude Code/Codex/Cursor/Aider/Gemini CLI “Planning”). Mock provid
- **thoughtlesslabs harness benchmark (Bluesky-native announcement, no numbers yet)** — (no URL) — [d5-social.md] —   - URL (primary source): Bluesky post by @thoughtlesslabs.bsky.social (2026-08-05T14:39:57Z), at://did:plc:7ndjxn3wn2fx2cfyqqe7e4ge/app.bsky.feed.post/3msdqzgwloj2r. No linked results page in the post text retrieved. - Publisher / who ran it; date: thoughtlesslabs, 2026-08-05. - Harnesses compared 
## Adjacent / out of scope (one line each — not counted)

- **Relay-Router / TwinRouterBench (arXiv:2612.10269) — adjacent routing, not harness comparison** — https://arxiv.org/abs/2612.10269 — [d2-papers-b.md] — Tier: scope unclear (model-routing system, not coding-harness ranking) — lead only
- **Backslash Security — AI agent security vs AI-SPM (explainer, no harness trial)** — https://www.backslash.security/blog/ai-agent-security-vs-ai-spm/ — [d3-vendors.md] —  - URL: https://www.backslash.security/blog/ai-agent-security-vs-ai-spm/ (Dec 10, 2026). Market explainer; survey-style lines "79% of participating organizations reported little or no visibility into their agentic AI inv
- **Cerebras — "A Smarter Model Won't Save Your Bad Harness" (essay citing others, no own trial)** — https://www.cerebras.ai/blog/a-smarter-model-won-t-save-your-bad-harness — [d3-vendors.md] —  - URL: https://www.cerebras.ai/blog/a-smarter-model-won-t-save-your-bad-harness (Oct 16, 2026) - Publisher: Cerebras. Harnesses: discusses harness layer generally; key cited number: "Claude Opus 4.5 scored 45.9% under a
- **Fireworks × Notte — Agent Execution Tax (720-run browser-agent benchmark)** — https://fireworks.ai/blog/agent-execution-tax-browser-agent-benchmark — [d3-vendors-b.md] — Tier: **scope unclear: adjacent (browser agents, models in one harness)** — listed per brief's general-agent adjacency rule; do not count as coding-harness Tier A/B.
- **IBM Research (Hugging Face blog) — CUGA vs Hermes vs Deep Agents** — https://huggingface.co/blog/ibm-research/cuga-harness — [d3-vendors-b.md, d4-community.md] — Tier: **A by design but adjacent scope** (AppWorld multi-app API tasks, not coding tasks; setups admittedly not identical). Mark adjacent per brief; count separately from coding Tier A.
- **Toloka — RRSI explained (harness-optimizer trial, support agent)** — https://toloka.ai/blog/rrsi-explained-what-it-takes-to-optimize-an-ai-agent-s-harness/ — [d3-vendors.md] —  - URL (primary): https://toloka.ai/blog/rrsi-explained-what-it-takes-to-optimize-an-ai-agent-s-harness/ - Publisher / date: Toloka; "November 23, 2026". Describes Google Research RRSI (arXiv 2609.24972 as printed on pag
- **C5. Other maker blog posts (no cross-harness benchmark results found)** — (no URL) — [andorra.md] — "Why We Stopped Trusting Vibes and Started Measuring Every Harness Change" (2026-12-09) — eval-process essay, no competitor numbers. "The Real Cost of Coding Agents Is Not Just the Token Price" (2026-12-18) — cost essay, no benchmark table. "Introducing Andorra One…" (2026-12-07), "Andorra One in Action…" (2026-12-12, trajectory inspector, no harness-vs-harness score), "What led to Engineering the World's Most Efficient Agents" (2026-12-06), "Frontier Cloud and Local Models Shouldn't Be Mutually Exclusive" (2026-12-02) — all read via the blog API; none reports Andorra vs Pi/Codex/Claude Code scores. Full post list in the search log.
- **Korean (Tistory) — calib "Codex vs Claude Code 완벽 비교 2025" spec-table survey (no run)** — https://calib.tistory.com/entry/Codex-vs-Claude-Code-%EC%99%84%EB%B2%BD-%EB%B9%84%EA%B5%90-2025-AI-%EC%BD%94%EB%94%A9-%EB%8F%84%EC%9A%B0%EB%AF%B8-%EC%84%A0%ED%83%9D-%EA%B0%80%EC%9D%B4%EB%93%9C — [d6-nonenglish-b.md] — Tier: B survey (no measurement). Publisher sells contestant: no. Status: **new as Korean record; low value (no run)**; how read: curl raw HTML via Tistory search; confidence **high** that no run is claimed.
- **Korean (Velog) — "코딩 에이전트 8가지(2026)" 8-agent feature/price survey (no run)** — https://velog.io/@pjy1147/%EC%BD%94%EB%94%A9-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-8%EA%B0%80%EC%A7%80-2026 — [d6-nonenglish.md] —  - URL (primary): https://velog.io/@pjy1147/%EC%BD%94%EB%94%A9-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-8%EA%B0%80%EC%A7%80-2026 — 코딩 에이전트 8가지(2026) [8 coding agents (2026)] - Publisher / who ran it; date: Velog user lull (p
- **note (Japanese) — snow3labo Freehand paper summary series (copy of known arXiv:2612.02442 — do not count)** — https://note.com/cheeky_acacia728/n/n57ccad644dd0 — [d6-nonenglish-b.md] —  - URL: https://note.com/cheeky_acacia728/n/n57ccad644dd0 — Claude Codeに「11戦全勝」した無料ツールFreehand（第1回）｜勝因は"引き算"だった; author snow3labo; 2026年12月9日. Explicit 3-part summary of Zeng et al. "Freehand: The Bitter Lesson Comes to 
- **Paper Trail (Balise Research) — context-layer stacks on 150 document tasks (adjacent, fixed-model slice)** — https://baliseresearch.com/paper-trail/ — [d4-community-b.md] — Tier: B (stacks confound harness+backend+model outside the fixed slice) — **adjacent**: tasks are document Q&A/retrieval, not coding; include only as adjacent context-layer comparison, flag for dedup with general-agent lanes
- **Pawel Jozefiak (thoughts.jock.pl, Substack) — Claude Code vs Codex CLI vs Aider vs OpenCode vs Pi vs Cursor (2026)** — https://thoughts.jock.pl/p/ai-coding-harness-agents-2026 — [d4-community.md] —  - URL: https://thoughts.jock.pl/p/ai-coding-harness-agents-2026 (HN 50117908, 2026-10-16; "Updated 3 October 2026") - Publisher / who ran it; date: personal Substack; Apr 15, 2026, updated Oct 3, 2026 - Harnesses compar
- **Polish (POLPROG, PL+EN) — Claude Code vs Codex vs Gemini CLI survey and DeepSeek Harness analysis (no own run; Terminal-Bench 2.1 re-statement)** — https://polprog.pl/en/learning/claude-code-vs-openai-codex-vs-gemini-cli — [d6-nonenglish-b.md] — DSH piece verdict raw: "Is there a fair common benchmark of these harnesses? We found no public harness-identical benchmark" (table row) — a negative-results survey, Tier E-adjacent explainer.
- **Qiita — SWE Atlas / Terminal-Bench evaluation-infrastructure explainer (no new run)** — https://qiita.com/0h-n0/items/9e306e3b4fc659951b47 — [d6-nonenglish.md] —  - URL (primary): https://qiita.com/0h-n0/items/9e306e3b4fc659951b47 — SWE Atlas・Terminal-Benchで構築するコーディングエージェント評価基盤 [Building a coding-agent evaluation base with SWE Atlas and Terminal-Bench] - Publisher / who ran it; d

## Conflicts

Every place two lane files (or a lane file and the known report) disagree on a number, date, task count or harness list. Both quotes copied exactly from lane files; MERGE does not reconcile. Entries' verbatim bodies above carry the same quotes in context.

#### Terminal-Bench 4.1 date and row count
- [d1-boards.md] "Note conflict: /benchmarks says 4.1 dated "Mon Nov 09 2026" but rank-1 row metadata `"date": "2026-11-17"` and `"display_date": "Nov 17, 2026"`. Recorded as conflict, not resolved."
- [../omp-benchmarks/report-final.md §7] "Terminal-Bench 4.1 (74 rows)" vs [d1-boards.md] "Terminal-Bench 4.1 — 75 rows, 8 agent labels (7 distinct + case-variant duplicate)" and ""title":"Terminal-Bench 4.1", 75 rows". Versions 4.0 (57), 3.0 (12), 2.1 (22), 2.0 (142) agree between the two sources.

#### HAL rollout counts (board page vs paper)
- [d1-boards.md] homepage stats "26 597 Rollouts 9 Benchmarks"
- [d2-papers.md, HAL paper] "We validate the harness by conducting 21,730 agent rollouts across 9 models and 9 benchmarks in coding, web navigation, science, and customer service with a total cost of about $40,000."

#### Scale SWE-Bench Pro headline era vs current board
- [d1-boards.md] "the best-performing models, OpenAI GPT-5 and Claude Opus 4.1, score only 23.3% and 23.1% respectively on SWE-Bench Pro." vs "1 Muse Spark 1.1* NEW 61.50 ± 3.10", "2 gpt-5.4 (xHigh)* 59.10 ± 3.56" — "Conflict: prose 23% era vs current board 61.5% — different run dates/configs; both quoted, not reconciled."

#### FrontierHarness Arena pooled rates: lane arithmetic vs live-board/capture text
- [d1-boards.md] "Tunc CLI 93.8% (561/598), Arcus 91.4%, angelX 89.6%, hya 89.3%, Andorra Code 88.8%"
- [d1-boards-b.md / d5-social.md 391 / d7-dimensions-b.md 536] "Tunc CLI (community) 93.2%", "Arcus 91.4%", "angelX 89.4%", "hya 89.4%", "Andorra Code 88.8%" with "trials 14,925 · 5 models", "scored attempts 14,908". MERGE records both; the d1 arithmetic is marked in-lane as its own derivation over lite.json.

#### Andorra maker homepage claim vs live Arena board
- [andorra.md C1] maker chart "92% at $0.026, highest/lowest of 23" vs andorra.md note: "23 harnesses / 92% / $0.026/task match **no board in the current lite.json** (pooled: 30 ranked harnesses, Andorra 88.8% at $0.159/task; single-model boards: Andorra's best is GLM-5.3-Flash at 92.0% but $0.046/pass)" vs [andorra.md (A)] "**Andorra Code (community) 0.1.23** | **444/500 = 88.8%** | **$0.159** | **$0.180 (#1 of 30)**".

#### PR Arena counts/order (live curl vs capture q05)
- [d1-boards.md] "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate", "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate" (Updated "December 22, 2026 06:30 UTC")
- [d1-boards.md conflict note] built-in browser capture q05 snippet "#1 OpenAI Codex 9,992,845 ready / 10,426,521 all PRs 91.2% Success Rate ready #2 Cursor Agents" — "different counts/order from live curl page above (live page updated Dec 22). Record both; live curl is newer."

#### AIMultiple test-execution counts (two pages, one run)
- [d1-boards-b.md] "more than ~5,000 total automated test executions" (CLI page) vs "more than 9,600 total automated test executions" (combined page) — "different count — record both; combined page includes editors". Same pair in [d3-vendors-b.md].

#### Freehand cost saving: paper v2 vs v1/social
- [d2-papers-b.md] "by 5.1 points on average at 45% lower cost" (arXiv v2) with note "HF/v1 abstract states 49% lower cost; v2 states 45% — conflict across versions, quoted v2 here."
- [d5-social.md] Bluesky copy "Freehand beats Codex, Claude Code, and Gemini CLI by 5.1 points average at 49% lower cost across 11 frontier-model settings" with status confidence "**medium** for the "49% lower cost" social figure (conflicts with the pape[r])"; [d6-nonenglish-b.md 456] 「1タスクあたり平均で約49%低い」[~49% lower cost/task].

#### What Does a Harness Buy? model/task counts (HF v1 vs arXiv v3)
- [d2-papers-b.md] "HF record publishedAt 2026-10-03 states five models/447 tasks — superseded by v3 abstract (seven models); conflict recorded, v3 used as primary." and "We run seven models through three production harnesses, Claude Code, mini-SWE-agent, and OpenCode, on SWE-bench Verified and two benchmarks of other kinds, and rerun them unchanged."

#### Claw-SWE-Bench numbers are HF/v1, not v2 abstract
- [d2-papers-b.md] "OpenClaw with a minimal direct-diff adapter scores only 19.1% Pass@1, whereas the full adapter reaches 73.4% with the same GLM 5.1 backbone" — "v2 arXiv abstract is vaguer (’vary substantially even when the underlying model is held fixed’) — numbers above are from the HF/v1 abstract record, not v2; recorded as version conflict."

#### HarnessTax model count
- [d2-papers.md] "Claude Code, Codex, Pi; 8 models; yes (fixed model across harnesses)"
- [../omp-benchmarks/report-final.md §6] "7 models in Claude Code, Codex CLI and Pi on SWE-bench Lite and Terminal-Bench 2.0, 30 tasks each, 3 runs each." MERGE records both counts as printed; task-set line in d2 notes the Arena-version sizes are the §6 figures.

#### Composio DeepSeek V4 Pro figures (three incompatible sets)
- [../omp-benchmarks/report-final.md §6] compare page "Pi 17/30, Codex 16/30, Claude Code 15/30; GPT-6 Astra (29 tasks): Codex 22, Claude Code 21, Pi 20" and Pi-against-Codex page "Pi 21/30, Codex 20/30, Claude Code 19/30" with "These are two sets of figures that could not be reconciled, and both are recorded."
- [d3-vendors.md 231] "CONFLICT to record: omp report §6 lists older compare figures (DeepSeek V4 Pro Pi 17/30, Codex 16/30, Claude 15/30; Astra Codex 22, Claude 21, Pi 20) and pi-vs-codex page (Pi 21/30, Codex 20/30, Claude 19/30) — current bench/research pages give yet another set"

#### Surge publication date (two dates on one page)
- [d3-vendors-b.md / d4-community.md / d5-social.md] "page shows both "December 18, 2026" and "November 3, 2026" — conflict recorded, not resolved (built-in browser capture q01 dates it 3 Nov 2026)".

#### Endor Fable 5: companion post vs League table snapshot
- [d3-vendors.md 218 / d3-vendors-b.md 274] "72.6% on functional solves and 29% on security solves" (Cursor) / "Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38"
- [d3-vendors.md NOTE] League table lists "Cursor Claude Fable 5.0 71.5% 25.1% 2026-06-12" and "Claude Code Claude Fable 5.0 59.2% 18.4% 2026-06-10" — "different runs/scoring ("fair" anti-cheat adjustments) from this post's 72.6/29.0. Recor[ded]".

#### SusVibes vs its Endor extension
- [d7-dimensions.md] "Conflict/lineage note: Endor says "extends SusVibes" with 200 vs 186 Python tasks." SusVibes v1 "186 Python tasks"; v2.0 "268 unique tasks across 124 repositories" (186 + 82).

#### TestDino top figure attribution
- [d4-community.md] "Pi sent 1,894 tokens on its first call, followed by Aider at about 2,500 and Cline at 5,382. Kiro CLI and Claude Code sent the most at 31,798 and 31,480." with "**Conflict recorded**: some secondary summaries (and the page's own earlier framing) give the top figure to Claude Code"
- [d7-dimensions.md] ranked rows "1 Kiro CLI 2.28 31,798", "2 Claude Code 2.1.293 31,480", "11 Pi 0.73 1,894".

#### CoderCup site vs repo standings
- [d1-boards.md] standings "1 Claude Code Anthropic 0.852 2 Kimi Moonshot 0.835 3 Codex OpenAI 0.829 4 Anti-Gravity Google 0.793" vs live site "No agents have shipped yet. Drivers warming up." and "0 of 0 agents" — "record both; repo standings are the completed event, site cohort display appears reset."

#### Stet board size: 24-task board vs 56-task Reddit run
- [d1-boards-b.md 41] "A directional read from 24 merged changes in Stet's own repo", "24 tasks" (10 fixes 14 features)
- [d5-social.md 374] "56 real coding tasks (27 from Zod, 29 from graphql-go-tools)" for GPT-5.5 / GPT-5.4 vs Opus 4.7 — distinct runs, both recorded under the Stet entry; do not merge into one ranking.

#### Benzi/Variant SWE-bench Verified claim: Reddit vs current primary
- [d5-social.md 370] Reddit (2026-10-04): "Scores 78.2% (391/500) on SWE-bench Verified using DeepSeek V4 flash @ < 10 cents a fix." flagged "**conflict/update recorded**" against the current primary page/GitHub read 2026-12-23 (full bodies under Benzi/Variant entry).

#### Kimchi first-post date/run window
- [d4-community-b.md 328] "September 7, 2026" vs [d5-social.md 366] "the page itself gives no publication date in the extracted text (an August run is referenced in the follow-up post below: "We ran a similar comparison in August")" vs [d3-vendors-b.md 259] "(Sep 7, 2026)". All three lane statements preserved under Kimchi entry.

#### YouTube harness-count conflicts
- Otis Fair Retest: [d4-community.md] "8 coding harnesses (title); description adds: "NEW: I gave 14 AI coding harnesses the same Q…" (truncated in meta — **8 vs 14 conflict in title/description as fetched**)" vs original test [d4-community-b.md] "4 coding harnesses (names not in meta)" with "8 harnesses, temperature 0, seed 42, three runs each" referring to the linked retest — "conflict 4 vs 8 recorded, not resolved".
- Milan/Codex-vs-Tirion: [d4-community-b.md] watch-page title "I Tested a New Coding Agent Against Codex" — "title conflict with capture listing "Should You Be Using Multiple Coding Agents?" recorded".

#### Hangar combination count
- [d4-community.md] "page table as fetched has 14 rows — **conflict with HN title's "10 combinations" recorded; table count is what was seen**".

#### usamadar repo date
- [d4-community.md] "pushed 2026-03-07 per API `pushed_at` in search listing dated 2026-09-24 — **date conflict between search-index updatedAt and repo pushed_at as displayed; pushed_at preferred**" vs [d8-github.md] "Date: run example 2026-03-07 (results/ in README)".

#### zeredy catalog entry count (Advisor brief vs lane fetch)
- [ADVISOR.md] "115 entries, 11 in category `direct`" vs [d8-github.md 542] "117 entries: direct 11, coding 12, tools 15, browser 11, general 11, infrastructure 12, long-horizon ..." (as_of 2026-09-13). Heading in d8 records "(117 entries; task said 115)".

#### AIDev version growth and survival-study measurement conflict
- [d7-dimensions-b.md 502] dataset "932,791 Agentic-PRs" / "116,211 repositories" / "72,189 developers"; curated "33,596 Agentic-PRs from 2,807 repositories" vs earlier (2507.15003) "over 456,000 pull requests by five leading agents ... across 61,000 repositories and 47,000 developers" — "record both, do not merge (version conflict/growth)".
- [d2-papers.md 140] "2601.16809: 2,794 PRs flagged vs 2611.21784 revisit: 2,802 PRs, 854,139 vs 648,959 lines) — recorded as a measurement-choice conflict, which is 2611.21784's subject" (109: "2,794 merged PRs, 648,959 lines, 215 repos" vs 110: "2,802 merged PRs, 854,139 lines, 215 repos").

#### Code-review winners disagree across benches (recorded, not reconciled)
- [d7-dimensions-b.md 540] "Greptile vs AIMultiple vs Martian code-review winners; Martian CodeRabbit-tops-F1 (HN Mar 2026) vs F2 board ranks (Aug 2026 copy)" and [d7-dimensions-b.md 504] "CONFLICT with Greptile's own bench above (different winner/scale/method) and with Martian below — record all three, do not reconcile."

#### GameDevBench task count (HF summary vs abstract)
- [d7-dimensions-b.md] "HF summary says "132 tasks"; full abstract says "333 tasks derived from web and video tutorials" — CONFLICT recorded, do not merge (likely version growth; quote 333 from abs page)".

#### SlopCodeBench problem/checkpoint counts (HF vs arXiv abs; Snorkel page)
- [d7-dimensions-b.md] "HF summary (earlier text) "20 problems and 93 checkpoints"; current arXiv abs "36 problems and 196 checkpoints where agents repeatedly extend their own solutions"" vs [d3-vendors-b.md Snorkel] "36 problems in the v1.0 release 196 total checkpoints 34 model/harness runs evaluated".

#### Fireworks Execution Tax task count (adjacent entry)
- [d3-vendors-b.md] "WebVoyager 60 tasks / 15 websites in config table, but results text says "90 tasks per model" ("Measured on instrumented runs (90 tasks per model)", "Each model ran every task 3 times (180 runs per model, 720 total)") — **conflict recorded, do not reconcile**".

#### LSCBench language count
- [d7-dimensions.md] "languages listed 7 in README body (site header says 6 — conflict recorded)".

#### Terminal-Bench 2.1 re-statement figures (copies, both trace to known board)
- [d6-nonenglish-b.md 461] "Naver mombo Terminal-Bench 2.1 re-statement (83.4%/78.9% — conflicts with POLPROG 83.8/83.1 copy; both trace to known board)" (Codex CLI GPT-5.5 83.4% / Claude Code Opus 4.8 78.9% vs 83.8/83.1).

#### Artificial Analysis Perplexity figures (social echoes, two pairings)
- [d5-social.md 396] "Perplexity's coding agent matches GitHub Copilot Fusion's 60 score on the Artificial Analysis index but averages $10.92 per task, 2.6 times the rival's $4.13 cost." vs "Its CLI hit 60.2 on the Artificial Analysis index with Gemini 4 Carbon and Claude Opus 5.5. That 0.1-point edge over GitHub Copilot Fusion relies on pairing two frontier models." Recorded as printed; lane marks confidence medium/low for PAIR figures (JS-rendered index page).

#### Harness Index tier split (same entry, two tiers)
- [d4-community-b.md] "Tier: A for the 7 same-model stacks; Claude Code row is B-confounded (different model) — record both". MERGE tiers the entry A (majority same-model stacks) and records the B row here.

#### imec location (D3 miss vs D4/D3b hit)
- [d3-vendors.md 244] imec harness-cost blog "still not located" (sitemap/search JS shell) vs [d3-vendors-b.md 278] "[update: D3 "not located" now located]" at https://aistack.imec-int.com/blog/harness-cost. Merged under imec aistack entry; D3's miss is preserved in its verbatim body.

## Known items with no lane coverage (known-only list — NOT in the counts above; listed here once so the known set is complete)

These appear in ../omp-benchmarks/report-final.md §§2,6,7 (or its boards.md absence table) but in NO lane file body (grep-verified by MERGE 2026-12-23). They are listed here so the known set is complete; they carry no new lane numbers and VERIFY PRIORITY 3. Where a lane body does exist under a merged entry above (e.g. Vals, OpenBench), the merged entry stands and this list does not double-count it.

- Firment record — https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md — known (report-final §2: DeepSeek V4 Flash thinking max, 19 cases 1-shot, Firment 4.95 / Codex 4.88 / OMP 4.30 weighted; publisher sells contestant yes). No lane file.
- AI Tech Insights Notebook — https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/ — known (report-final §2/§7 conflict: "Failed 1 test in 3 attempts" vs "96% for Pi and 97% for Codex" / "29/29 tests"; GPT-6 Luna High, 4 projects). No lane file.
- AWS sample fork (aarora79) — https://github.com/aarora79/agentic-coding-harness-benchmarks — known (report-final §2: 21 tasks, Opus 5 OMP 82.83 vs Pi 77.62 etc.; upstream placeholder-model caveat). Traced in d8-github.md Tier-E note as known fork — full figures are report-final's, not re-quoted here.
- Product Compass Bug Hunt — https://productcompass.pm/p/deepseek-harness-vs-claude-code — known (report-final §6: DeepSeek V4.1 Flash max, Pi 42.2 (5 runs) vs Claude Code 39.1 (7 runs), 105 bugs). No lane file.
- Composio Pi-against-Codex page + Bench compare page as standalone known figures — https://composio.dev/content/pi-agent-vs-codex and https://composio.dev/bench/compare/harnesses — known (report-final §6: DeepSeek V4 Pro Pi 21/30, Codex 20/30, Claude Code 19/30; compare page differs 17/16/15 — conflict recorded there). Subsumed under merged Composio entries above; listed here for the §6 conflict.
- YuGiMob pi-edit-benchmark — https://github.com/YuGiMob/pi-edit-benchmark — known (report-final §6: Pi edit tools only, 3,060 runs, no OMP row; tier F-like). No lane file.
- Stencil Harness Problem (OMP edit formats) + nwyin/edit-bench — https://stencil.so/blog/the-harness-problem and https://github.com/nwyin/edit-bench — known, not agent comparisons (report-final §5: hashline vs patch/replace on 180 tasks; opposite answers across the two edit benchmarks). No lane file; tier F-adjacent note only.
- HF harness-adapters post (OMP ± adapter) — https://huggingface.co/blog/harness-adapters-for-all — known, not counted as test in report-final ("59% versus 41% on Terminal-Bench 2.1, and 48% versus 5% on SWE-bench Pro", Qwen4-35B-A3B). No lane file.
- VulcanBench — https://vulcanbench.com/leaderboard.html — known-negative for Pi/OMP (report-final §7; boards.md: harness counter Codex 54 / Claude Code 25 / Muse Code 10 etc., "23 models, 106 model×effort columns, 2,399 runs"). No lane file in this run.
- Codesota — https://www.codesota.com/benchmarks/eval-cards/terminal-bench-4-0 (and -2-1, swe-bench-verified, swe-bench-verified-agentic) — known (report-final §7: model-score registry, no harness dimension; boards.md warning "Agent scores depend on the harness, tools and budget."). Lane capture lead only (see Morph/Codesota entry P11 and gaps.md).
- llm-stats — https://llm-stats.com/leaderboards/llm-leaderboard — known-negative (report-final §7: model boards, no harness field). No lane file.
- BenchLM — https://benchlm.ai/ — known (report-final §7; lane d1-boards.md notes AA mirror description only). BCBenchLM model-only rankings separate from AA rows.
- Epoch AI benchmarks hub — https://epoch.ai/benchmarks — known-negative for Pi/OMP (report-final §7; boards.md scaffold quotes). Lane mentions are sitemap-only (d3-vendors sweep); no harness table read.
- Argo-Bench — https://github.com/TextQLLabs/Argo-Bench — known-negative (report-final §7: Inspect reference agent, model rungs only). No lane file.
- imec blog as originally sought in report-final §7 ("not located") — now located as imec aistack entry above (update to known, merged there).

