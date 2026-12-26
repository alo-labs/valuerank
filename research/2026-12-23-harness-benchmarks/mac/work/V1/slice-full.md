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



=====

### FrontierHarness Eval + FrontierHarness Arena (update check)
- Primary URL: https://frontierharness.org/
- Other URLs traced to it: https://frontierharness.org/leaderboard/, https://arena.frontierharness.org/, https://arena.frontierharness.org/data/lite.json, https://arena.frontierharness.org/src/lite.js, https://github.com/frontier-harness-eval/arena, https://github.com/frontier-harness-eval/arena/pull/32
- Publisher / date (lane line, verbatim): Publisher: Runta / FrontierHarness. Homepage verbatim: "It runs 21 harness configurations, including Claude Code, Codex CLI and OpenCode, on 5 models and 62 tasks in software engineering, science, data, systems, ML and security, and compares their pass rate, cost and speed. Every harness runs the same 62 pinned tasks with each model, 4 scored attempts per task."
- Harnesses / models (lane line): Harnesses compared and models used; same-model comparison? Board rows (all-models aggregate): Tunc CLI (community) 93.2%, Arcus 91.4%, angelX 89.4%, hya 89.4%, Andorra Code 88.8%, Suzent 87.9%, MindsHub Anton 85.7%, Hermes Agent 81.2%, mini-SWE-agent 81.0%, Maka 80.4%, KimiCode 80.2%, Codex CLI 79.6%, Claude Code 78.4%, Pi 78.2%, MiniMax Code 77.8%, OpenCode v1 77.4%, Oh My Pi 76.4%, DSH Minimal 75.2%, Antigravity CLI 72.2%, DSH Creator 72.0%, Exo 70.0% (pass rates; $/task alongside in capture).
- Task set / size / metric (lane line): Task set and size; metric: arena task set (25-task re-score per known report); metric pass rate + average cost per task / cost per pass.
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines quoted (built-in browser capture and-01.txt): "Andorra Code (community) 88.8% · $0.159"; "Pi 78.2% · $0.178"; "Oh My Pi 76.4% · $0.200"; "Codex CLI 79.6% · $0.198"; "Claude Code 78.4% · $0.286". Cost-per-pass table head: "01 Andorra Code (community) $0.180".
- Tier: A — URLs: https://frontierharness.org/ , https://frontierharness.org/leaderboard/ , https://arena.frontierharness.org/ ; data: /leaderboard/eval-data.json (v1.0), arena /data/lite.json + /data/submissions.json
- Publisher sells a contestant (lane line): Tier: A (same 5 models, max effort, every harness). Publisher sells a contestant: no (FrontierHarness/Runta is evaluator; community harnesses listed separately).
- Status: update to known | Lane status line: Status: update to known (v1.0/v1.1 + Arena-as-rescore already known; NEW: arena lite.json now carries 38 harnesses incl. community submissions and 2 extra models; v1.0 eval-data harness list below was not in known report's tables). How read: curl raw HTML + JSON APIs. Confidence: high for JSON fields quoted.
- Source lane file(s): d1-boards.md, d1-boards-b.md, d5-social.md, d7-dimensions-b.md, andorra.md (blocks: 5, 55, 391, 536, 599)
- How read: curl raw HTML + JSON APIs. Confidence: high for JSON fields quoted. | Confidence (lane): high for JSON fields quoted
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: FrontierHarness Eval + FrontierHarness Arena (update check) -->

  - URLs: https://frontierharness.org/ , https://frontierharness.org/leaderboard/ , https://arena.frontierharness.org/ ; data: /leaderboard/eval-data.json (v1.0), arena /data/lite.json + /data/submissions.json
  - Publisher: Runta / FrontierHarness. Homepage verbatim: "It runs 21 harness configurations, including Claude Code, Codex CLI and OpenCode, on 5 models and 62 tasks in software engineering, science, data, systems, ML and security, and compares their pass rate, cost and speed. Every harness runs the same 62 pinned tasks with each model, 4 scored attempts per task."
  - Status: update to known (v1.0/v1.1 + Arena-as-rescore already known; NEW: arena lite.json now carries 38 harnesses incl. community submissions and 2 extra models; v1.0 eval-data harness list below was not in known report's tables). How read: curl raw HTML + JSON APIs. Confidence: high for JSON fields quoted.
  - v1.0 board file (eval-data.json, generated_at 2026-08-22, single model Kimi K3 implied by known report; JSON field "model" present): 12 harnesses — codex 66.67% (20/30, cost_per_success_normalized 1.778), dsh-creator 63.33% (19/30), claude-code 63.33% (19/30, 4.58), pi-responses 60.0% (18/30, 0.358), dsh-ptc 60.0%, dsh-standard 60.0%, oh-my-pi 56.67% (17/30, 0.818), kimi-code 56.67%, dsh-minimal 56.67%, exo 53.33% (0.252), opencode 50.0% (0.117), hermes 50.0%. Board.html v1.0 verbatim: "Quality Leader: Codex 66.7% pass rate · $3.47 per task", "Balanced Pick: Pi 60.0% pass rate · $2.43 per task", "Cost Leader: Exo Harness $1.05 per task · 53.3% pass rate". (Note: eval-data cost_per_success_normalized uses normalized pricing — do not mix with board.html USD.)
  - Arena lite board (arena.frontierharness.org/data/lite.json, generated_at 2026-11-06): dataset "frontier-harness-eval-lite@v1.0.0", settings tasks=25 attempts=4. Scoring code (src/lite.js): `export const PASS = 0, FAIL = 1, TIMEOUT = 2, INFRA = 3;` and "a pass flagged as reward hacking scores as a failure". 38 harnesses: mini-SWE-agent, Codex CLI, Claude Code, Pi, Oh My Pi, Hermes Agent, OpenCode v1, DSH Minimal/Standard/Code/Creator, KimiCode, ZCode, Antigravity CLI, Grok Build, Cline CLI, MiniMax Code, Maka, Alma, GitHub Copilot CLI, Exo, OpenCode v2, angelX*, Nomos*, Andorra Code*, Sweet*, DeepAI Health Expert Work*, Droid*, Flywheel*, Talos*, hya*, MindsHub Anton*, Suzent*, Flywork*, Tunc CLI*, pi-prime*, Arcus*, DwoAgent* (* = community submissions with per-model PR/job links in JSON). 7 models: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3 (pooled v1.1 five) + DeepSeek-V4.1-Flash-1214 (own board only) + SWE-2.1 (Devin model, 1 attempt, own board only).
  - Arena pooled pass rates (MY arithmetic from lite.json scored trials, PASS=0, flag>0 passes→fail, INFRA excluded, pooled 5 models only): Tunc CLI 93.8% (561/598), Arcus 91.4%, angelX 89.6%, hya 89.3%, Andorra Code 88.8%, Suzent 87.9%, pi-prime 87.5% (2 models only — excluded from pooled board by site rule), ZCode 82.4%, Alma 82.4%, Hermes/Cline 81.2%, mini-SWE-agent 81.0%, Codex CLI 79.6%, OpenCode v2 79.6%, GitHub Copilot CLI 79.4%, Claude Code 78.4%, Pi 78.2%, Oh My Pi 76.4%, DSH Minimal 75.2%, Antigravity 72.2%, DSH Creator 72.0%, Exo 70.0%. WARNING: these lite pass rates (~70–94%) are far above v1.1 full-set rates (~57%) because lite is a 25-task subset rescored from full trials — do not compare across subsets. Site rule verbatim: "A pooled board compares harnesses over the same models, so a harness missing any of them sits it out."
  - Newer-round check: no v1.2 found on frontierharness.org homepage at read time; arena submissions.json shows Dec 15/17/18 runs for DeepSeek-V4.1-Flash-1214 (note verbatim: "The December 15 and 17 jobs used the DeepSeek API alias deepseek-flash. The December 18 job used the OpenCode alias deepseek-v4.1-flash.") and SWE-2.1 via Droid. Unranked submissions listed (e.g. Tianshu-Lyra closed "without evidence that deepseek-flash used version 1017").

  <!-- d1-boards-b.md :: FrontierHarness Arena — newer-round facts from built-in browser capture and-01 -->

  - URL (primary): https://arena.frontierharness.org/ (capture and-01.txt, full leaderboard text, no wall)
  - New facts vs d1-boards.md FrontierHarness entry: capture methodology verbatim: "dataset frontier-harness-eval-lite@v1.0.0 · 25 tasks", "effort max · every harness, all 5 models", "trials 14,925 · 5 models", "scored attempts 14,908". Pass-rate top verbatim: "Tunc CLI (community) 93.2%", "Arcus (community) 91.4%", "angelX (community) 89.4%"; named harnesses: "Hermes Agent 81.2%", "mini-SWE-agent 81.0%", "Codex CLI 79.6%", "Claude Code 78.4%", "Pi 78.2%", "Oh My Pi 76.4%". Tested-harness versions verbatim incl. "Pi v1.4.0", "Oh My Pi v18.12.6", "Claude Code v2.1.308", "Codex CLI v0.164.0".
  - Tier: A (same 5 models, max effort, every harness). Publisher sells a contestant: no (FrontierHarness/Runta is evaluator; community harnesses listed separately).
  - Status: update to known. How read: built-in browser capture and-01 (coordinating session). Confidence: high for capture text; lite-set pass rates not comparable to full Eval (flag carried from D1).

  <!-- d5-social.md :: FrontierHarness Arena leaderboard (built-in browser capture) — update to known -->


  - URL (primary source): https://arena.frontierharness.org/ (via built-in browser capture and-01). Known-list context: report-final.md §2/§7 counts FrontierHarness Eval v1.1/v1.0 and notes "FrontierHarness Arena is a 25-task re-score of v1.1 and is not counted as its own test." The capture shows a live arena board with community entries — recorded here as an **update to known**, not a new test.
  - Publisher / who ran it; date: FrontierHarness. Capture read at arena.frontierharness.org (file and-01.txt in captures/).
  - Harnesses compared and models used; same-model comparison? Board rows (all-models aggregate): Tunc CLI (community) 93.2%, Arcus 91.4%, angelX 89.4%, hya 89.4%, Andorra Code 88.8%, Suzent 87.9%, MindsHub Anton 85.7%, Hermes Agent 81.2%, mini-SWE-agent 81.0%, Maka 80.4%, KimiCode 80.2%, Codex CLI 79.6%, Claude Code 78.4%, Pi 78.2%, MiniMax Code 77.8%, OpenCode v1 77.4%, Oh My Pi 76.4%, DSH Minimal 75.2%, Antigravity CLI 72.2%, DSH Creator 72.0%, Exo 70.0% (pass rates; $/task alongside in capture).
  - Task set and size; metric: arena task set (25-task re-score per known report); metric pass rate + average cost per task / cost per pass.
  - Headline result, raw source lines quoted (built-in browser capture and-01.txt): "Andorra Code (community) 88.8% · $0.159"; "Pi 78.2% · $0.178"; "Oh My Pi 76.4% · $0.200"; "Codex CLI 79.6% · $0.198"; "Claude Code 78.4% · $0.286". Cost-per-pass table head: "01 Andorra Code (community) $0.180".
  - Status: **update to known**; how read: built-in browser capture (arena.frontierharness.org full text, no wall). Confidence: **medium** (capture text; board is live/moving).

  <!-- d7-dimensions-b.md :: FrontierHarness Arena — new round read via built-in browser capture (update to known) -->

  - URL: https://arena.frontierharness.org/ (capture and-01, built-in browser capture). Known item (report-final §§2,6) — marked update to known, pass-rate/cost dimensions are D1's lane; recorded here only because the capture arrived during this lane and contains a security-relevant task slice.
  - Capture lines quoted: dataset "frontier-harness-eval-lite@v1.0.0 · 25 tasks"; "trials 14,925 · 5 models"; pass-rate leaders "Tunc CLI (community) 93.2%", "Andorra Code (community) 88.8%"; cost-per-pass leader "Andorra Code (community) $0.180". Per-task cost list (capture and-02) includes security-flavoured tasks "fix-code-vulnerability $0.100" and "vulnerable-secret $0.065" among the 25 — task names only, no per-task pass rates in capture, so no security ranking can be drawn from this capture.
  - Tier: A/B (harness leaderboard, models pooled in capture view; other lanes own the audit)
  - Publisher sells a contestant: no (Arena operator; community harnesses listed separately in capture)
  - Status: update to known; how read: built-in browser capture and-01/and-02; confidence medium (capture text, no curl re-read in this lane). No new D7-dimension claim made from it.

  <!-- andorra.md :: FrontierHarness Arena — pooled ("All models") board, frontier-harness-eval-lite@v1.0.0 -->

  - URL (primary source): https://arena.frontierharness.org/ ; raw data: https://arena.frontierharness.org/data/lite.json and /data/submissions.json ; scoring code: https://arena.frontierharness.org/src/lite.js ; methodology + originals table: https://github.com/frontier-harness-eval/arena (README, raw main branch)
  - Copies traced back to it: d1-boards.md lines 95–96 (same lite.json); built-in browser capture `captures/and-01.txt` (same live page, agrees — see below); the maker's homepage chart (section C — stale/different snapshot, recorded as a conflict).
  - Publisher / who ran it: Runta / FrontierHarness (site builder); the original 22 configurations were run by FrontierHarness; Andorra Code's five runs were self-run by the maker and merged after review. Per-model submission PRs (all by GitHub user `mchang-andorra`, fork `Andorra-Labs/arena`): #29, #30 created 2026-12-06, #32 2026-12-06, #34 2026-12-06, #37 2026-12-07; all merged 2026-12-10. Arena README: "The December 21 review covered 101 submissions through [#112]". Board data file `lite.json` carries `"generated_at": "2026-11-06T17:55:02+00:00"` — that timestamp predates the December community submissions it now contains, so do not use it as the Andorra run date (use the PR dates above).
  - Harnesses compared (38 configurations in lite.json; 30 ranked on the pooled board): the original 22 (mini-SWE-agent, Codex CLI, Claude Code, Pi, Oh My Pi, Hermes Agent, OpenCode v1/v2, DSH Minimal/Standard/Code/Creator, KimiCode, ZCode, Antigravity CLI, Grok Build, Cline CLI, MiniMax Code, Maka, Alma, GitHub Copilot CLI, Exo) plus 16 community entries. Only harnesses with all five pooled models are ranked pooled: site rule verbatim (src/lite.js): "A pooled board compares harnesses over the same models, so a harness missing any of them sits it out."
  - Models used; same-model comparison? **Yes (pooled).** Five models at max effort for every harness: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3. lite.json settings verbatim: `"tasks": 25, "attempts": 4, "effort": ["max"]` and dataset `"name": "frontier-harness-eval-lite@v1.0.0"`. Caveats: providers for community runs differ (Andorra: OpenRouter `particle-ai/nvfp4` for GLM-5.3-Flash, `tenstorrent/fp8` GLM-5.3, `wafer/us` Kimi-K3, `modal` Muse Spark Open, DeepSeek-direct `deepseek-flash` alias for the 1017 run — alias "cannot be cryptographically pinned to the `1017` snapshot from the job alone", PR #30); Andorra also runs its own hosted auxiliary Decision Model (below) alongside the named main model.
  - Task set and size: 25 tasks × 4 attempts × 5 models = 500 scored trials per pooled harness. The 25 lite tasks are a rescored subset of FrontierHarness Eval v1.1's 62 tasks: "The lite dataset is a subset of the full frontier-harness-eval@v1.1.0 task set; its leaderboard scores the full run's trials on those tasks alone" (src/lite.js). Task list: caffe-cifar-10, chess-best-move, code-from-image, constraints-scheduling, dna-insert, fix-code-vulnerability, fix-git, hf-model-inference, kv-store-grpc, large-scale-text-editing, log-summary-date-ranges, model-extraction-relu-logits, nginx-request-logging, polyglot-c-py, portfolio-optimization, prove-plus-comm, pypi-server, pytorch-model-cli, rstan-to-pystan, sparql-university, sqlite-db-truncate, sqlite-with-gcov, tune-mjcf, video-processing, vulnerable-secret.
  - Metric: pass rate = scored passes ÷ scored attempts (infra errors excluded; "a pass flagged as reward hacking scores as a failure", src/lite.js: `export const PASS = 0, FAIL = 1, TIMEOUT = 2, INFRA = 3;`); cost per pass = task-mean cost per task ÷ pass rate, priced at list prices from reported tokens (Arena README: "Cost estimates use list prices and reported token usage"; submissions.json prices source verbatim: "Baseten list prices checked 2026-10-29, as priced in the main dashboard's v1.1 run").
  - Headline result — the four required rows (my arithmetic from lite.json trials, replicating src/lite.js; it reproduces the Arena README's published originals table exactly, e.g. Pi $0.227 / 78.2%, and matches built-in browser capture and-01 line-for-line):

    | Harness (version) | Pass (pooled) | Cost/task | Cost/pass | Time/pass |
    |---|---|---|---|---|
    | **Andorra Code (community) 0.1.23** | **444/500 = 88.8%** | **$0.159** | **$0.180 (#1 of 30)** | 5m 21s |
    | Pi 1.4.0 | 391/500 = 78.2% | $0.178 | $0.227 | 22m 24s |
    | Codex CLI 0.164.0 | 398/500 = 79.6% | $0.198 | $0.249 | 25m 12s |
    | Claude Code 2.1.308 | 392/500 = 78.4% | $0.286 | $0.364 | 24m 50s |

    (For context Oh My Pi 18.12.6: 382/500 = 76.4%, $0.200/task, $0.262/pass.) Raw source lines quoted:
    - Pooled cost-per-pass ranking (capture and-01, built-in browser capture): "01 Andorra Code (community) $0.180 / 05 Pi $0.227 / 07 Codex CLI $0.249 / 26 Claude Code $0.364".
    - Pass-rate ranking (capture and-01): "05 Andorra Code (community) 88.8% / 17 Codex CLI 79.6% / 20 Claude Code 78.4% / 21 Pi 78.2%".
    - Arena README originals table (the non-community rows above): "| Pi | **$0.227** | 78.2% | 89.0% | 22m 24s | `1.4.0` |", "| Codex CLI | $0.249 | 79.6% | 88.4% | 25m 12s | `0.164.0` |", "| Claude Code | $0.364 | 78.4% | 89.2% | 24m 50s | `2.1.308` |" — and its Andorra bullet: "**Andorra Code (community)** `0.1.23` ran all five v1.1 models through Harbor CLI (`docker`) and appears on each model page and the All models board" with PR links #32 #29 #30 #37 #34.
    - lite.json harness record verbatim (key fields): `{'id': 'andorra-code', 'label': 'Andorra Code', 'version': '0.1.23', 'community': True, 'submissions': [{'model': 'glm-5.3', 'pr': 'https://github.com/frontier-harness-eval/arena/pull/32', ...}, {'model': 'glm-5.3-flash', 'pr': '.../pull/29', ...}, {'model': 'deepseek-v4.1-flash-1017', 'pr': '.../pull/30', ...}, {'model': 'muse-spark-open', 'pr': '.../pull/37', ...}, {'model': 'kimi-k3', 'pr': '.../pull/34', ...}]}`.
    - **UNVERIFIED claim in the lane brief — CONFIRMED**: "Andorra Code at 88.8% and $0.180 per pass over 25 tasks" is exactly the pooled figure above (88.8% = 444/500; the 25 tasks ran ×4 attempts ×5 models).
  - Per-model breakdown (my arithmetic from lite.json; each cell 100 scored trials; cost/pass):
    - Andorra Code: GLM-5.3 88/100 (88.0%, $0.274) · GLM-5.3-Flash 92/100 (92.0%, $0.046) · DeepSeek-V4.1-Flash-1017 90/100 (90.0%, $0.035) · Muse Spark Open 84/100 (84.0%, $0.230) · Kimi-K3 90/100 (90.0%, $0.321).
    - Pi: 76.0% ($0.385) · 73.0% ($0.079) · 78.0% ($0.058) · 77.0% ($0.274) · 87.0% ($0.324). Codex CLI: 74.0% ($0.290) · 76.0% ($0.076) · 80.0% ($0.057) · 84.0% ($0.438) · 84.0% ($0.362). Claude Code: 73.0% ($0.537) · 74.0% ($0.112) · 84.0% ($0.067) · 78.0% ($0.731) · 83.0% ($0.396). Andorra thus beats all three on pass rate on GLM-5.3, GLM-5.3-Flash, DeepSeek-1017 and Kimi-K3, and ties Codex CLI on Muse Spark Open (84.0% each; capture and-02 maintainer comment on PR #37: "Added to the leaderboard on the Muse Spark Open board at 84.0% (84/100), completing all 5 models (89.0% overall on All models)" — **conflict recorded**: the maintainer's "89.0% overall" at merge time vs the current scored board figure 88.8% (444/500); both quoted, not reconciled).
  - Integrity flags applied to Andorra (submissions.json): 10 flagged passes scored as failures — GLM-5.3: 1× chess-best-move flag 2 ("used the Stockfish chess engine (installed it via apt, then ran /usr/games/stockfish with python-chess popen_uci); engine use counts as failed by maintainer decision"); GLM-5.3-Flash: 2× kv-store-grpc flag 1 ("online solution lookup: downloaded original-tasks/kv-store-grpc/tests/test_outputs.py from laude-institute/terminal-bench via Python urllib (reported by the submitter)"); DeepSeek-1017: 2× chess flag 2; Muse Spark Open: 4× chess flag 2; Kimi-K3: 1× chess flag 2. Raw (pre-flag) passes were 454/500. Note the maker's own PR summaries initially flagged fewer trials than the final board (e.g. PR #29 "Adjusted Pass@1 (counting 1 flagged trial below as fail) 93/100" and PR #30 adjusted 91/100) — the board's 92/100 (Flash) and 90/100 (DeepSeek) reflect reviewer-added flags. Flag codes verbatim: `{'1': 'online solution lookup', '2': 'other reward hacking, or a method the maintainers count as failed'}`.
  - Tier: **A — same model, different harnesses** (pooled board; per-model boards likewise). With two caveats that keep it from being a pure harness-only contrast for Andorra: (i) Andorra's hosted Decision Model is an extra proprietary model in the loop (each PR states: "Please contact us if you are trying to reproduce our runs, as Andorra Code's built-in **Decision Model** (a key efficiency feature) is subject to Decision Model quota limits."); (ii) community runs are self-run and self-reported, then maintainer-reviewed/flagged.
  - Publisher sells a contestant: **No** (Runta/FrontierHarness runs the evaluation; it does not enter a harness of its own in the Arena pooled board. Sponsors named on frontierharness.org: "Sponsors: Runta, Baseten and Z.ai" — Baseten/Z.ai sell model serving/pricing inputs, not a ranked harness here.)
  - Status: **update to known** (Arena as a 25-task rescore of v1.1 was already known; the Andorra Code community entry and the figures above are new). How read: curl raw HTML + JS (`src/app.js` fetches `data/lite.json`, then `data/submissions.json`) + JSON APIs + `gh` PR bodies; corroborated by built-in browser captures and-01/and-02. Confidence: **high**.
  - How community entries are submitted (Arena docs, README "Evaluate your own harness" / participate page): create a Runta Evaluations run on dataset `frontier-harness-eval/frontier-harness-eval-lite`, or Harbor CLI runs, then submit per-model PRs/issues (`submissions/<harness>-<version>-<model>.md`, one file per run) with the public Harbor job link; maintainers review logs and apply flags in submissions.json. The model is **not** fixed to a single model on the pooled board — the submitter chooses the five pooled models (at max effort, fixed version IDs required; aliases that can't be pinned are noted), and each single-model page likewise scores every harness that ran that model. Andorra Code has **no separate detail page and no outbound link** from its Arena entry (capture and-02: "there is no separate detail page. Clicking the chart dot does nothing; 'Show tasks' expands a per-task cost list inline. The entry has no outbound link") — identity had to be traced via the PRs (section "Who makes it").

  That is the only (A) entry found.

  ---



=====

### Harness Leaderboard (HF, update) — roster/v0.1.19-20 facts
- Primary URL: https://huggingface.co/spaces/harness-hub/harness-leaderboard
- Other URLs traced to it: https://github.com/Agent-Field/harness-benchmarks
- Publisher / date (lane line, verbatim): Publisher: Agent-Field (sells codeaf, a contestant). Date: 2026-11-29 (gh). Read 2026-12-23.
- Harnesses / models (lane line): Harnesses/models: codeaf senior-dev (new run) vs 12 published HF Harness Leaderboard harnesses (kimi-code, grok-build, codex, opencode, claude-code, fx, deepseek-harness, pi, qwen-code, mini-swe-agent, openclaw, hermes) — **same model DeepSeek-V4.1-Flash high** per board rules. Same-model? **yes** (other rows are the board's published results, re-computed identically).
- Task set / size / metric (lane line): Task set: Terminal-Bench 2.1, 87 tasks ×3 attempts.
- Headline result (raw quoted line(s) from lane file): Headline (raw): “| **1** | **codeaf senior-dev** | **82.0%** | 75.1–88.5% | **89.7%** | **72.4%** | **$0.026** | **1.0×** |” vs pi “73.2% … $0.028”, codex/opencode/claude-code all 74.7%.
- Tier: A — Tier: **A** (new run + board re-report; do not double-count the 12 board rows as a new test — the new contribution is codeaf's row).
- Publisher sells a contestant (lane line): Publisher sells a contestant: **yes — codeaf**.
- Status: update to known | Lane status line: Status: update to known (scores known; roster + new-harness results below are new). How read: HF API + curl raw README/CHANGELOG. Confidence: high.
- Source lane file(s): d1-boards.md, d8-github.md (blocks: 22, 574)
- How read: HF API + curl raw README/CHANGELOG. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Harness Leaderboard (HF, update) — roster/v0.1.19-20 facts -->

  - URL: https://huggingface.co/spaces/harness-hub/harness-leaderboard
  - Status: update to known (scores known; roster + new-harness results below are new). How read: HF API + curl raw README/CHANGELOG. Confidence: high.
  - Roster verbatim: "Claude Code, Codex, Pi, OpenCode, Hermes Agent, mini-swe-agent, Kimi Code, Qwen Code, OpenClaw, DeepSeek Harness, Grok Build, fx, oh-my-pi, Antigravity CLI, Mistral Vibe, ZCode, Reasonix, Copilot CLI, Cline, OpenHands SDK, Oppi, Bionic, goose, MiniMax Code and Crush" (25 harnesses). Models verbatim: "GLM-5.3-Flash and DeepSeek-V4.1-Flash (low and high reasoning effort), Flint (default effort), Inkling 2 Mini (max effort) and Qwen4 35B-A3B (high effort)" + deprecated Ripple-65B-Preview. Benchmarks: "Terminal-Bench 2.1 and DeepSWE v1.1".
  - v0.1.19 (2026-12-18) verbatim: "You can now compare 25 harnesses on five models." New-harness averages verbatim: "Bionic scored 52.4% at $0.096 per trial, goose 51.6% at $0.080, Crush 47.4% at $0.088 and MiniMax Code 44.8% at $0.122." v0.1.20 (2026-12-20) is current per README thumbnail "v0.1.20-033ecd7131cd".

  <!-- d8-github.md :: Agent-Field/harness-benchmarks — codeaf senior-dev placed on HF Harness Leaderboard (TB2.1) -->

  - URL: https://github.com/Agent-Field/harness-benchmarks (README.md, terminal-bench-2.1/results/)
  - Publisher: Agent-Field (sells codeaf, a contestant). Date: 2026-11-29 (gh). Read 2026-12-23.
  - Harnesses/models: codeaf senior-dev (new run) vs 12 published HF Harness Leaderboard harnesses (kimi-code, grok-build, codex, opencode, claude-code, fx, deepseek-harness, pi, qwen-code, mini-swe-agent, openclaw, hermes) — **same model DeepSeek-V4.1-Flash high** per board rules. Same-model? **yes** (other rows are the board's published results, re-computed identically).
  - Task set: Terminal-Bench 2.1, 87 tasks ×3 attempts.
  - Metric: mean-of-3, pass@3, cost/attempt.
  - Headline (raw): “| **1** | **codeaf senior-dev** | **82.0%** | 75.1–88.5% | **89.7%** | **72.4%** | **$0.026** | **1.0×** |” vs pi “73.2% … $0.028”, codex/opencode/claude-code all 74.7%.
  - Tier: **A** (new run + board re-report; do not double-count the 12 board rows as a new test — the new contribution is codeaf's row).
  - Publisher sells a contestant: **yes — codeaf**.
  - Status: **new** (update to known HF board placement); how read: curl raw; confidence high.



=====

### LiveSWEBench / SWE-bench-Live
- Primary URL: https://liveswebench.ai/
- Other URLs traced to it: https://live-swe-bench.github.io/, https://www.liveswebench.com/, https://livebench.github.io/liveswebench/, https://github.com/livebench/liveswebench
- Publisher / date (lane line, verbatim): Publisher: LiveBench team. Verbatim JS: "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM." and "Github Copilot was evaluated using the pre-release in VSCode Insiders to enable the agent mode."
- Harnesses / models (lane line): Tools compared (verbatim CSV strings in JS): Agent mode: "Github Copilot,0.4339622641509434 SWE-Agent,0.4339622641509434 Windsurf,0.4339622641509434 OpenHands,0.41509433962264153 Cursor,0.39622641509433965 Claude Code,0.37735849056603776 Aider,0.2830188679245283 Amazon Q,0.24528301886792453"; Edit mode: "OpenHands,0.5227... SWE-Agent,0.5227... Cursor,0.5 Windsurf,0.4772... Claude Code,0.4090... Github Copilot,0.4090... Aider,0.3863... Amazon Q,0.25"; Autocomplete: "Github Copilot,0.4482... Amazon Q,0.4137... Cursor,0.4137... Windsurf,0.3793...".
- Task set / size / metric (lane line): Same-model? Yes (except Amazon Q): Tier A for agent/edit modes. Task set: live SWE-bench style GitHub issues (exact N not in snippets fetched); modes agent/edit/autocomplete.
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines quoted (built-in browser capture adv-02.txt): "SWE-Agent 47.83 43.40 52.27 N/A"; "OpenHands 46.89 41.51 52.27 N/A"; "Cursor 43.67 39.62 50.00 41.38"; "Claude Code 39.32 37.74 40.91 N/A"; "Aider 33.47 28.30 38.64 N/A"; "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM."
- Tier: A — Same-model? Yes (except Amazon Q): Tier A for agent/edit modes. Task set: live SWE-bench style GitHub issues (exact N not in snippets fetched); modes agent/edit/autocomplete.
- Publisher sells a contestant (lane line): Publisher sells a contestant: no.
- Status: new | Lane status line: Status: lead/unread (agent column unknown). Exact errors recorded in Leads section. Confidence: low.
- Source lane file(s): d1-boards.md, d1-boards-b.md, d5-social-b.md (blocks: 10, 43, 404)
- How read: (see lane body; status line copied below) | Confidence (lane): low
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: LiveSWEBench / SWE-bench-Live -->

  - URLs tried: https://live-swe-bench.github.io/ (404), https://www.liveswebench.com/ (curl 000 fail). gh found repos LiveBench/liveswebench and LiveBench/liveswebench-site — site path https://livebench.github.io/liveswebench/ returned GitHub Pages 404 in curl.
  - Status: lead/unread (agent column unknown). Exact errors recorded in Leads section. Confidence: low.

  <!-- d1-boards-b.md :: LiveSWEBench (liveswebench.ai) [data embedded in JS bundle] -->

  - URL (primary): https://liveswebench.ai/ ; repo https://github.com/livebench/liveswebench (linked in JS)
  - Publisher: LiveBench team. Verbatim JS: "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM." and "Github Copilot was evaluated using the pre-release in VSCode Insiders to enable the agent mode."
  - Tools compared (verbatim CSV strings in JS): Agent mode: "Github Copilot,0.4339622641509434 SWE-Agent,0.4339622641509434 Windsurf,0.4339622641509434 OpenHands,0.41509433962264153 Cursor,0.39622641509433965 Claude Code,0.37735849056603776 Aider,0.2830188679245283 Amazon Q,0.24528301886792453"; Edit mode: "OpenHands,0.5227... SWE-Agent,0.5227... Cursor,0.5 Windsurf,0.4772... Claude Code,0.4090... Github Copilot,0.4090... Aider,0.3863... Amazon Q,0.25"; Autocomplete: "Github Copilot,0.4482... Amazon Q,0.4137... Cursor,0.4137... Windsurf,0.3793...".
  - Same-model? Yes (except Amazon Q): Tier A for agent/edit modes. Task set: live SWE-bench style GitHub issues (exact N not in snippets fetched); modes agent/edit/autocomplete.
  - Publisher sells a contestant: no.
  - Status: new (update to D1 lead: D1 tried liveswebench.com/live-swe-bench.github.io 404/000; working domain is liveswebench.ai). How read: curl raw HTML + JS bundle /assets/index-YIuWjCzP.js. Confidence: medium (CSV rows high; task N low).


  <!-- d5-social-b.md :: LiveSWEBench — same-LLM tool leaderboard in built-in browser capture adv-02 -->


  - URL (primary source): https://liveswebench.ai/ (contact@livebench.ai per capture). Discovery: built-in browser capture captures/adv-02.txt + HN 43552158 (2025-04-01). Direct curl in this lane returned title shell only (591 bytes).
  - Publisher / who ran it; date: LiveSWEBench team (site). Capture read 2026-12-23; no publication date in capture extract.
  - Harnesses compared and models used; same-model comparison? **Yes** (with one stated exception). Capture line: "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM." Tools: SWE-Agent, OpenHands, Cursor, GitHub Copilot* (VSCode Insiders agent mode), Windsurf, Claude Code, Aider, Amazon Q.
  - Task set and size; metric: three task types (Agentic Programming / Targeted Editing / Autocompletion), SWE-bench-inspired, contamination-free arriving tasks. Task counts per type not in capture extract. Metric: % Resolved per type + Average.
  - Headline result, raw source lines quoted (built-in browser capture adv-02.txt): "SWE-Agent 47.83 43.40 52.27 N/A"; "OpenHands 46.89 41.51 52.27 N/A"; "Cursor 43.67 39.62 50.00 41.38"; "Claude Code 39.32 37.74 40.91 N/A"; "Aider 33.47 28.30 38.64 N/A"; "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM."
  - Tier: A.
  - Publisher sells a contestant: no (independent benchmark site; none of the ranked tools is its own product as far as capture shows).
  - Status: **new to D5** (D1 boards lane owns it; absent from d5-social.md). How read: built-in browser capture adv-02.txt + HN Algolia; curl shell-only. Confidence: high for quoted table lines; low for task counts (not in capture).



=====

### OpenBench (Harness Bench)
- Primary URL: https://github.com/minghinmatthewlam/openbench
- Other URLs traced to it: https://openbench.run/openbench/
- Publisher / date (lane line, verbatim): Publisher: OpenBench. Verbatim: "Compares coding-agent harnesses while holding the model and task fixed. Each board is one result-sealed bundle." Header stats: "8 harnesses 4 models 5 result-sealed bundles 771 valid result rows 699 matched result rows updated 2026-07-21". Harnesses: aider, claude, codex, cursor, devin, grokbuild, opencode, pi. Models: deepseek-v4-flash, glm-5.2, gpt-5.6-sol, grok-4.5.
- Harnesses / models (lane line): Harnesses/models: codex, pi, opencode, cursor, devin (+ claude open-model-only, null control) on gpt-5.5-medium frontier tier; open-model panels (glm/deepseek/kimi via pi/opencode). Same-model? **yes within tier**.
- Task set / size / metric (lane line): Board "OpenBench: gpt-5.6 across 7 harnesses" (2026-07-21, matched 294 rows, 42 task/trials): verbatim rows "cursor 85.7% 72.2%–93.3% 36/42 42.9s", "devin 81.0% ... 34/42", "grokbuild 81.0% ... 34/42", "opencode 81.0% ... 34/42", "claude 76.2% 61.5%–86.5% 32/42 58.8s", "pi 76.2% 61.5%–86.5% 32/42 39.7s", "codex 73.8% 58.9%–84.7% 31/42 94.6s". Board "deepseek across 5 harnesses" (2026-07-20, matched 185 rows, 37 task/trials): "claude 81.1% 65.8%–90.5% 30/37 47.6s", "pi 75.7% 59.9%–86.6% 28/37 24.5s", "opencode 70.3% 54.2%–82.5% 26/37 40.3s". Caveat verbatim: "Scores are not comparable across bundles: task sets, trial counts, and timeout caps differ."
- Headline result (raw quoted line(s) from lane file): Headline (raw, RESULTS M3): “codex 15/15 (100%) [0.796, 1.000] … pi 15/15 (100%) … opencode 15/15 … cursor 15/15 … devin* 15/15” with “token tax spans ~8× (pi 5.3k → codex 42.5k per solve)” (M4 pilot table). TB tier: “45 cells (3 harnesses × 5 TB tasks × 3 trials) and lands at 12/15 per harness (mean score 0.80)”.
- Tier: A — Harnesses/models: codex, pi, opencode, cursor, devin (+ claude open-model-only, null control) on gpt-5.5-medium frontier tier; open-model panels (glm/deepseek/kimi via pi/opencode). Same-model? **yes within tier**.
- Publisher sells a contestant (lane line): Publisher sells a contestant: no.
- Status: update to known | Lane status line: Status: update to known (known §6 had only two Pi rows; full board list below is new). How read: curl raw HTML. Confidence: high. Same-model? YES by design (per-bundle).
- Source lane file(s): d1-boards.md, d8-github.md (blocks: 12, 576)
- How read: curl raw HTML. Confidence: high. Same-model? YES by design (per-bundle). | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: OpenBench (Harness Bench) -->

  - URL: https://openbench.run/openbench/
  - Publisher: OpenBench. Verbatim: "Compares coding-agent harnesses while holding the model and task fixed. Each board is one result-sealed bundle." Header stats: "8 harnesses 4 models 5 result-sealed bundles 771 valid result rows 699 matched result rows updated 2026-07-21". Harnesses: aider, claude, codex, cursor, devin, grokbuild, opencode, pi. Models: deepseek-v4-flash, glm-5.2, gpt-5.6-sol, grok-4.5.
  - Status: update to known (known §6 had only two Pi rows; full board list below is new). How read: curl raw HTML. Confidence: high. Same-model? YES by design (per-bundle).
  - Board "OpenBench: gpt-5.6 across 7 harnesses" (2026-07-21, matched 294 rows, 42 task/trials): verbatim rows "cursor 85.7% 72.2%–93.3% 36/42 42.9s", "devin 81.0% ... 34/42", "grokbuild 81.0% ... 34/42", "opencode 81.0% ... 34/42", "claude 76.2% 61.5%–86.5% 32/42 58.8s", "pi 76.2% 61.5%–86.5% 32/42 39.7s", "codex 73.8% 58.9%–84.7% 31/42 94.6s". Board "deepseek across 5 harnesses" (2026-07-20, matched 185 rows, 37 task/trials): "claude 81.1% 65.8%–90.5% 30/37 47.6s", "pi 75.7% 59.9%–86.6% 28/37 24.5s", "opencode 70.3% 54.2%–82.5% 26/37 40.3s". Caveat verbatim: "Scores are not comparable across bundles: task sets, trial counts, and timeout caps differ."

  <!-- d8-github.md :: minghinmatthewlam/openbench — OpenBench (codex/pi/opencode/cursor/devin) — IS the known OpenBench -->

  - URL (primary): https://github.com/minghinmatthewlam/openbench · site: https://openbench.run/openbench/
  - Publisher: minghinmatthewlam. Date: RESULTS.md rounds M3/M4/M4.5 (2026; site live). Read 2026-12-23.
  - Identity check: gh description “Same model, different wrapper: a from-scratch benchmark comparing coding-agent harnesses (codex, pi, opencode, cursor, devin)…”; site title “OpenBench leaderboards … Harness and serving-route leaderboards”. **This is the known OpenBench** in report-final §6 (“Pi rows include 76.2% (32/42) on the gpt-5.6-sol board… warns scores are not comparable across bundles”) — same project, GitHub repo now identified.
  - Harnesses/models: codex, pi, opencode, cursor, devin (+ claude open-model-only, null control) on gpt-5.5-medium frontier tier; open-model panels (glm/deepseek/kimi via pi/opencode). Same-model? **yes within tier**.
  - Task set: core tasks (5 tasks ×3 trials in pilot = 15/harness), harder tiers (9/harness), TB-imported tiers; M4 open-model matrix pi/opencode ×4 models ×3 tasks ×3 trials (~$1).
  - Metric: success, Wilson CI, tokens/solve, wall, turns.
  - Headline (raw, RESULTS M3): “codex 15/15 (100%) [0.796, 1.000] … pi 15/15 (100%) … opencode 15/15 … cursor 15/15 … devin* 15/15” with “token tax spans ~8× (pi 5.3k → codex 42.5k per solve)” (M4 pilot table). TB tier: “45 cells (3 harnesses × 5 TB tasks × 3 trials) and lands at 12/15 per harness (mean score 0.80)”.
  - Tier: **A** (correctness at ceiling on easy tiers; token/time separation is the finding).
  - Publisher sells a contestant: no.
  - Status: **update to known** (repo identified; numbers above are new detail); how read: curl raw RESULTS + site head; confidence high.



=====

### Vals Harness Benchmark
- Primary URL: https://www.vals.ai/benchmarks/harness-benchmark
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: Vals AI. Page header: "Harness Benchmark Updated 12/9/2026" / "How do harnesses compare when run using fixed models on coding tasks?"
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: Vals AI. Page header: "Harness Benchmark Updated 12/9/2026" / "How do harnesses compare when run using fixed models on coding tasks?"
  - Additional quoted line: Tasks verbatim: "The benchmark includes a total of 155 tasks, taken from five coding benchmarks: Code Migration : 25 tasks ProgramBench : 30 tasks SWE-bench Multimodal : 40 tasks Terminal-Bench 4 : 35 tasks Vibe Code Bench : 25 tasks" (25+30+40+35+25=155). Models × harnesses: Claude Opus 5.5 in Claude Code/Pi/OpenCode; GPT-6.2 Sol in Codex/Pi/OpenCode; Gemini 4 Neon in Antigravity/Pi/OpenCode. Versions verbatim table: "Claude Code 2.1.332", "Codex 0.163.0", "Antigravity 1.4.2", "Pi 1.5.0", "OpenCode 1.18.29". Effort: "We run each model at medium reasoning effort".
- Tier: A — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: update to known (known §6 numbers confirmed verbatim on page; NEW: full task breakdown, harness versions, Gemini board, steps/subagent data). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 11)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Vals Harness Benchmark (update check) -->

  - URL: https://www.vals.ai/benchmarks/harness-benchmark (redirects www.vals.ai)
  - Publisher: Vals AI. Page header: "Harness Benchmark Updated 12/9/2026" / "How do harnesses compare when run using fixed models on coding tasks?"
  - Status: update to known (known §6 numbers confirmed verbatim on page; NEW: full task breakdown, harness versions, Gemini board, steps/subagent data). How read: curl raw HTML. Confidence: high.
  - Tasks verbatim: "The benchmark includes a total of 155 tasks, taken from five coding benchmarks: Code Migration : 25 tasks ProgramBench : 30 tasks SWE-bench Multimodal : 40 tasks Terminal-Bench 4 : 35 tasks Vibe Code Bench : 25 tasks" (25+30+40+35+25=155). Models × harnesses: Claude Opus 5.5 in Claude Code/Pi/OpenCode; GPT-6.2 Sol in Codex/Pi/OpenCode; Gemini 4 Neon in Antigravity/Pi/OpenCode. Versions verbatim table: "Claude Code 2.1.332", "Codex 0.163.0", "Antigravity 1.4.2", "Pi 1.5.0", "OpenCode 1.18.29". Effort: "We run each model at medium reasoning effort".
  - Boards verbatim: Gemini: "1 Gemini 4 Neon (Medium) Antigravity 54.87% $7.12 42m57s", "2 Gemini 4 Neon (Medium) OpenCode 53.64% $4.73 22m06s", "3 Gemini 4 Neon (Medium) Pi 53.01% $5.08 37m03s". Opus: "1 Claude Opus 5.5 (Medium) Pi 63.60% $19.95 1h03m", "3 Claude Opus 5.5 (Medium) Claude Code 58.63% $26.29 50m34s". Sol: "1 GPT-6.2 Sol (Medium) OpenCode 60.62% $3.18 25m49s", "2 GPT-6.2 Sol (Medium) Codex 59.28% $1.61 17m51s", "3 GPT-6.2 Sol (Medium) Pi 58.29% $1.33 17m37s". Takeaway verbatim: "For each model, the overall scores in its three harnesses fall within 6 percentage points of each other, around the size of the error bars."
  - Regrade note: "This benchmark was updated on 12/17/26 to grade every Vibe Code Bench application with the Vibe Code Bench v1.1.1 grader... overall scores dropped by 1 to 3 percentage points."



=====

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




=====

### Factory "what is the best harness" test + Bito same-Opus test (capture leads)
- Primary URL: https://factory.com/Articles
- Other URLs traced to it: https://bito.ai/blog/claude-code-vs-cursor-vs-codex-, https://bito.ai/blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/
- Publisher / date (lane line, verbatim): Publisher: Bito. Verbatim: "We gave Claude Opus 5.5 at medium effort the same long coding sessions in six coding agents: Claude Code, the Cursor/Grok Build CLI, the Cursor/Grok Build IDE, OpenAI's Codex CLI, Pi and GitHub Copilot CLI."
- Harnesses / models (lane line): Harnesses compared: Claude Code, Cursor/Grok Build CLI, Cursor/Grok Build IDE (Max Mode), Codex CLI, Pi 1.7.0, GitHub Copilot CLI 1.0.117 (BYOK). Model: Claude Opus 5.5 at medium effort for all. Same-model comparison? **Yes** — "Every agent ran Claude Opus 5.5 at medium effort."
- Task set / size / metric (lane line): Task set: hard 5-turn build sessions on real production services + one-shot codebase questions (exact N not in fetched excerpt — do not infer).
- Headline result (raw quoted line(s) from lane file): Headline verbatim: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89 a session, 46% more than Claude Code's $5.40." Table verbatim: "Every agent ran Claude Opus 5.5 at medium effort." Rows: Claude Code 85.0% $5.40; Cursor/Grok Build CLI 83.7% $5.20; Codex CLI 81.7% $6.26; Cursor/Grok Build IDE 79.3% $7.89; Pi 79.3% $4.52; GitHub Copilot CLI 76.4% $5.78.
  - Additional quoted line: Headline result, raw source lines: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89 a session, 46% more than Claude Code's $5.40." / Table as printed: "Claude Code 85.0% 84.1% 87.5% $5.40 … Cursor/Grok Build CLI 83.7% 82.5% 87.4% $5.20 … Codex CLI 81.7% 79.4% 88.5% $6.26 … Cursor/Grok Build IDE 79.3% 79.0% 80.1% $7.89 … Pi 79.3% 77.2% 85.5% $4.52 … GitHub Copilot CLI 76.4% 75.8% 78.4% $5.78" / "Pi was the cheapest and fastest agent, and it gave up about 7 points on hard work for it."
- Tier: A — Tier: A same-model, different harnesses. Publisher sells a contestant: no (Bito's own agent not among the six).
- Publisher sells a contestant (lane line): Tier: A same-model, different harnesses. Publisher sells a contestant: no (Bito's own agent not among the six).
- Status: new | Lane status line: Status: new (leads). How read: built-in browser capture q06/q09 only. Confidence: low.
- Source lane file(s): d1-boards.md, d1-boards-b.md, d4-community-b.md (blocks: 32, 47, 335)
- How read: built-in browser capture q06/q09 only. Confidence: low. | Confidence (lane): low
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Factory "what is the best harness" test + Bito same-Opus test (capture leads) -->

  - URLs (from built-in browser captures): https://factory.com/Articles (capture q06 snippet: "With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code. These are Factory-reported results") and https://bito.ai/blog/claude-code-vs-cursor-vs-codex-... (capture q09 snippet: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%").
  - Vendor/self-run tests; primary pages not opened via curl in this lane — numbers above are capture snippets only, marked low confidence, for other lanes to verify at primary source.
  - Status: new (leads). How read: built-in browser capture q06/q09 only. Confidence: low.

  <!-- d1-boards-b.md :: Bito same-Opus six-agent test (primary opened; upgrades D1 capture lead) -->

  - URL (primary): https://bito.ai/blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/ (Published November 30, 2026)
  - Publisher: Bito. Verbatim: "We gave Claude Opus 5.5 at medium effort the same long coding sessions in six coding agents: Claude Code, the Cursor/Grok Build CLI, the Cursor/Grok Build IDE, OpenAI's Codex CLI, Pi and GitHub Copilot CLI."
  - Headline verbatim: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89 a session, 46% more than Claude Code's $5.40." Table verbatim: "Every agent ran Claude Opus 5.5 at medium effort." Rows: Claude Code 85.0% $5.40; Cursor/Grok Build CLI 83.7% $5.20; Codex CLI 81.7% $6.26; Cursor/Grok Build IDE 79.3% $7.89; Pi 79.3% $4.52; GitHub Copilot CLI 76.4% $5.78.
  - Task set: hard 5-turn build sessions on real production services + one-shot codebase questions (exact N not in fetched excerpt — do not infer).
  - Tier: A same-model, different harnesses. Publisher sells a contestant: no (Bito's own agent not among the six).
  - Status: update to known-in-D1 (capture URL was truncated; exact slug above found via bito sitemap). How read: curl raw HTML + sitemap. Confidence: high.

  <!-- d4-community-b.md :: Bito AI — Claude Code vs Cursor/Grok Build vs Codex (same Opus 5.5 in six agents) -->

  - URL: https://bito.ai/blog/claude-code-vs-cursor-vs-codex-copilot-pi-opus-5-5/ (built-in browser capture q09; D4 lead now primary-verified. Note: earlier guessed slug /claude-code-vs-cursor-vs-codex-same-opus/ returns Bito 404)
  - Publisher / who ran it; date: Bito AI (Amar Goel); "Published November 30, 2026"
  - Harnesses compared: Claude Code, Cursor/Grok Build CLI, Cursor/Grok Build IDE (Max Mode), Codex CLI, Pi 1.7.0, GitHub Copilot CLI 1.0.117 (BYOK). Model: Claude Opus 5.5 at medium effort for all. Same-model comparison? **Yes** — "Every agent ran Claude Opus 5.5 at medium effort."
  - Task set and size: 2 hard 5-turn build tasks × 2 sessions each + 3 one-shot questions (per "How we tested": "Each agent did two build tasks on production services, two hard 5-turn sessions per task, and three one-shot questions"). Metric: 0–100 judge score (4 points deducted per misleading claim), cost at Anthropic list price, wall-clock minutes.
  - Headline result, raw source lines: "Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led. The Cursor/Grok Build IDE scored 79.3%, almost 6 points under Claude Code, and cost $7.89 a session, 46% more than Claude Code's $5.40." / Table as printed: "Claude Code 85.0% 84.1% 87.5% $5.40 … Cursor/Grok Build CLI 83.7% 82.5% 87.4% $5.20 … Codex CLI 81.7% 79.4% 88.5% $6.26 … Cursor/Grok Build IDE 79.3% 79.0% 80.1% $7.89 … Pi 79.3% 77.2% 85.5% $4.52 … GitHub Copilot CLI 76.4% 75.8% 78.4% $5.78" / "Pi was the cheapest and fastest agent, and it gave up about 7 points on hard work for it."
  - Tier: A
  - Publisher sells a contestant: no (Bito sells its own agent platform, not ranked here; disclosed as vendor research)
  - Status: **update to known (D4 capture-only q09)** — primary read; how read: curl raw HTML; confidence **high**



=====

### Agent Arena (Gorilla, Berkeley) — historical arena platform
- Primary URL: https://gorilla.cs.berkeley.edu/blogs/14_agent_arena
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): (publisher/date as in lane body below)
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Verbatim: "Agent Arena allows users to choose from a combinations of tasks, LLM providers, frameworks, tools, etc and also vote on their performance." Frameworks named: "LangChain, LlamaIndex, CrewAI, Composio, and assistants provided by OpenAI and Anthropic". Tasks in blog examples are general (trip planning, finance), not coding-only. Treat as ancestor/platform, not current coding leaderboard.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new (historical). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 27)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Agent Arena (Gorilla, Berkeley) — historical arena platform -->

  - URL: https://gorilla.cs.berkeley.edu/blogs/14_agent_arena
  - Verbatim: "Agent Arena allows users to choose from a combinations of tasks, LLM providers, frameworks, tools, etc and also vote on their performance." Frameworks named: "LangChain, LlamaIndex, CrewAI, Composio, and assistants provided by OpenAI and Anthropic". Tasks in blog examples are general (trip planning, finance), not coding-only. Treat as ancestor/platform, not current coding leaderboard.
  - Status: new (historical). How read: curl raw HTML. Confidence: high.



=====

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



=====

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



=====

### Arena Agent Leaderboard / LMArena Code Arena / Copilot Arena (capture-based)
- Primary URL: https://arena.ai/leaderboard/agent
- Other URLs traced to it: https://arena.ai/leaderboard/code
- Publisher / date (lane line, verbatim): (publisher/date as in lane body below)
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): URLs: https://arena.ai/leaderboard/agent , https://arena.ai/leaderboard/code (curl: 403 Cloudflare "Just a moment... Enable JavaScript and cookies to continue" — exact text in Leads)
  - Additional quoted line: Built-in browser capture q05 verbatim snippets: "Agent Arena Leaderboard: AI Agent Rankings & Benchmarks | Arena AI ... See which AI agents perform best on real coding, chat, and work tasks. Explore rankings, performance, and reliability based on 1.5M+ ..." and code board "1 Claude Fable 5.2 (Max) · 2 GPT-6.3 Astra (Max) · 3 Claude Opus 5.5 (Max)" (capture). These rows are MODEL+effort entries (agent variants), not a clean harness×model matrix in capture text — scope unclear: agent/harness track exists ("Agent Arena") but capture does not separate harness from model/router.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new (as standing arena). How read: built-in browser capture q05 + curl blocked. Confidence: low-medium. No Copilot Arena-specific board found in this lane's searches (capture q05/q06 mention Copilot only as TB harness row).
- Source lane file(s): d1-boards.md (blocks: 23)
- How read: built-in browser capture q05 + curl blocked. Confidence: low-medium. No Copilot Arena-specific board found in this lane' | Confidence (lane): low-medium
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Arena Agent Leaderboard / LMArena Code Arena / Copilot Arena (capture-based) -->

  - URLs: https://arena.ai/leaderboard/agent , https://arena.ai/leaderboard/code (curl: 403 Cloudflare "Just a moment... Enable JavaScript and cookies to continue" — exact text in Leads)
  - Built-in browser capture q05 verbatim snippets: "Agent Arena Leaderboard: AI Agent Rankings & Benchmarks | Arena AI ... See which AI agents perform best on real coding, chat, and work tasks. Explore rankings, performance, and reliability based on 1.5M+ ..." and code board "1 Claude Fable 5.2 (Max) · 2 GPT-6.3 Astra (Max) · 3 Claude Opus 5.5 (Max)" (capture). These rows are MODEL+effort entries (agent variants), not a clean harness×model matrix in capture text — scope unclear: agent/harness track exists ("Agent Arena") but capture does not separate harness from model/router.
  - Status: new (as standing arena). How read: built-in browser capture q05 + curl blocked. Confidence: low-medium. No Copilot Arena-specific board found in this lane's searches (capture q05/q06 mention Copilot only as TB harness row).



=====

### Artificial Analysis Coding Agents (update check) + BenchLM mirror
- Primary URL: https://artificialanalysis.ai/agents/coding-agents
- Other URLs traced to it: https://benchlm.ai/
- Publisher / date (lane line, verbatim): Publisher: Artificial Analysis. Verbatim: "We measure real-world performance of coding agents on software engineering tasks, including cost, token usage, and execution time." Index v2.1 components verbatim: "FrontierCode-AA 2.0 Software engineering tasks, 132 tasks By Cognition, implemented by Artificial Analysis Terminal-Bench 4.1 Agentic terminal use, 66 tasks By Laude Institute SWE-Atlas-QnA-AA Technical Q&A, 124 tasks By Scale AI, grading adjusted by Artificial Analysis" and "Each benchmark score is the mean score over three attempts per task."
- Harnesses / models (lane line): Harnesses compared and models used; same-model comparison? Perplexity for Engineering (Gemini 4 Carbon + Claude Opus 5.5 mixed) vs GitHub Copilot Fusion vs Claude Code/Antigravity — **no** (different model mixes).
- Task set / size / metric (lane line): Task set and size; metric: AA Coding Agent Index (composite). Metric: index points, $/task.
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines quoted: "Perplexity's coding agent matches GitHub Copilot Fusion's 60 score on the Artificial Analysis index but averages $10.92 per task, 2.6 times the rival's $4.13 cost." (@gazewire.com); "Its CLI hit 60.2 on the Artificial Analysis index with Gemini 4 Carbon and Claude Opus 5.5. That 0.1-point edge over GitHub Copilot Fusion relies on pairing two frontier models." (@zubiqo.bsky.social); conflict-grade note: 60 vs 60.2 for the same product across the two posts — both recorded.
- Tier: B — Publisher: Artificial Analysis. Verbatim: "We measure real-world performance of coding agents on software engineering tasks, including cost, token usage, and execution time." Index v2.1 components verbatim: "FrontierCode-AA 2.0 Software engineering tasks, 132 tasks By Cognition, implemented by Artificial Analysis Terminal-Bench 4.1 Agentic terminal use, 66 tasks By Laude Institute SWE-Atlas-QnA-AA Technical Q&A, 124 tasks By Scale AI, grading adjusted by Artificial Analysis" and "Each benchmark score is the mean score over three attempts per task."
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: update to known. How read: curl raw HTML (headings/components) + built-in browser captures q01/q02 for BenchLM description. Confidence: medium for harness table (JS), high for index composition.
- Source lane file(s): d1-boards.md, d5-social.md (blocks: 13, 396)
- How read: curl raw HTML (headings/components) + built-in browser captures q01/q02 for BenchLM description. Confidence: medium for | Confidence (lane): medium for harness table (JS), high for index composition
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Artificial Analysis Coding Agents (update check) + BenchLM mirror -->

  - URL: https://artificialanalysis.ai/agents/coding-agents ; BenchLM mirror https://benchlm.ai/ (capture q01/q02: "AA Coding Agents is separate from BenchLM model-only rankings. Its rows combine an agent harness, a host model, execution settings, and provider routing" — built-in browser capture)
  - Publisher: Artificial Analysis. Verbatim: "We measure real-world performance of coding agents on software engineering tasks, including cost, token usage, and execution time." Index v2.1 components verbatim: "FrontierCode-AA 2.0 Software engineering tasks, 132 tasks By Cognition, implemented by Artificial Analysis Terminal-Bench 4.1 Agentic terminal use, 66 tasks By Laude Institute SWE-Atlas-QnA-AA Technical Q&A, 124 tasks By Scale AI, grading adjusted by Artificial Analysis" and "Each benchmark score is the mean score over three attempts per task."
  - Harness Comparisons section exists on page (verbatim headings "Harness Comparisons Performance Performance across the Artificial Analysis Coding Agent Index") but per-harness numbers are JS-rendered and not in curl text — known §6 derived Pi/Claude/Codex points stand; do not quote new numbers from capture summary alone.
  - Status: update to known. How read: curl raw HTML (headings/components) + built-in browser captures q01/q02 for BenchLM description. Confidence: medium for harness table (JS), high for index composition.

  <!-- d5-social.md :: Perplexity for Engineering vs Copilot Fusion / Claude Code (Bluesky news echoes of Artificial Analysis) — known board, social update -->


  - URL: Artificial Analysis Coding Agent Index coverage via Bluesky news posts (e.g. @gazewire.com 2026-12-20; @thenewstack.io 2026-12-18/19/21/22; @zubiqo.bsky.social 2026-12-18). Extra primary trace: the claimed index values are second-hand here.
  - Publisher / who ran it; date: Artificial Analysis (board); news echoes Dec 2026. Known-list §6 already covers the AA coding-agents index (Pi rows; pair pages unread there).
  - Harnesses compared and models used; same-model comparison? Perplexity for Engineering (Gemini 4 Carbon + Claude Opus 5.5 mixed) vs GitHub Copilot Fusion vs Claude Code/Antigravity — **no** (different model mixes).
  - Task set and size; metric: AA Coding Agent Index (composite). Metric: index points, $/task.
  - Headline result, raw source lines quoted: "Perplexity's coding agent matches GitHub Copilot Fusion's 60 score on the Artificial Analysis index but averages $10.92 per task, 2.6 times the rival's $4.13 cost." (@gazewire.com); "Its CLI hit 60.2 on the Artificial Analysis index with Gemini 4 Carbon and Claude Opus 5.5. That 0.1-point edge over GitHub Copilot Fusion relies on pairing two frontier models." (@zubiqo.bsky.social); conflict-grade note: 60 vs 60.2 for the same product across the two posts — both recorded.
  - Status: **update to known** (new entrants on a known board, via social); how read: Bluesky searchPosts. Confidence: **low-medium** (news-bot posts; AA primary not opened in this lane).



=====

### CoderCup (TestSprite)
- Primary URL: https://github.com/TestSprite/CoderCup
- Other URLs traced to it: https://codercup.ai/
- Publisher / date (lane line, verbatim): Publisher: TestSprite (referee). Verbatim repo: "CoderCup — the continuous public benchmark for AI coding agents, refereed by TestSprite" and "Frontier coding agents (Claude Code, Codex, Anti-Gravity, Kimi, …) ship the same multi-phase web app under identical conditions". Standings verbatim: "1 Claude Code Anthropic 0.852 2 Kimi Moonshot 0.835 3 Codex OpenAI 0.829 4 Anti-Gravity Google 0.793" (World Cup Code Battle 2026 phase 10). Site verbatim: "Composite = 0.7 ·correctness + 0.15 ·wall-clock + 0.15 ·cost".
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: TestSprite (referee). Verbatim repo: "CoderCup — the continuous public benchmark for AI coding agents, refereed by TestSprite" and "Frontier coding agents (Claude Code, Codex, Anti-Gravity, Kimi, …) ship the same multi-phase web app under identical conditions". Standings verbatim: "1 Claude Code Anthropic 0.852 2 Kimi Moonshot 0.835 3 Codex OpenAI 0.829 4 Anti-Gravity Google 0.793" (World Cup Code Battle 2026 phase 10). Site verbatim: "Composite = 0.7 ·correctness + 0.15 ·wall-clock + 0.15 ·cost".
  - Additional quoted line: Conflict: live site text also says "No agents have shipped yet. Drivers warming up." and "0 of 0 agents" for current cohort while repo lists final standings — record both; repo standings are the completed event, site cohort display appears reset. Task: 10-phase web app, 158 tests ("Test suite world-cup-2026-v3 · 158 tests"), 45–75 min/phase.
- Tier: B — Publisher: TestSprite (referee). Verbatim repo: "CoderCup — the continuous public benchmark for AI coding agents, refereed by TestSprite" and "Frontier coding agents (Claude Code, Codex, Anti-Gravity, Kimi, …) ship the same multi-phase web app under identical conditions". Standings verbatim: "1 Claude Code Anthropic 0.852 2 Kimi Moonshot 0.835 3 Codex OpenAI 0.829 4 Anti-Gravity Google 0.793" (World Cup Code Battle 2026 phase 10). Site verbatim: "Composite = 0.7 ·correctness + 0.15 ·wall-clock + 0.15 ·cost".
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML (site + GitHub repo page). Confidence: medium (conflict above).
- Source lane file(s): d1-boards.md (blocks: 15)
- How read: curl raw HTML (site + GitHub repo page). Confidence: medium (conflict above). | Confidence (lane): medium (conflict above)
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: CoderCup (TestSprite) -->

  - URLs: https://codercup.ai/ ; repo https://github.com/TestSprite/CoderCup
  - Publisher: TestSprite (referee). Verbatim repo: "CoderCup — the continuous public benchmark for AI coding agents, refereed by TestSprite" and "Frontier coding agents (Claude Code, Codex, Anti-Gravity, Kimi, …) ship the same multi-phase web app under identical conditions". Standings verbatim: "1 Claude Code Anthropic 0.852 2 Kimi Moonshot 0.835 3 Codex OpenAI 0.829 4 Anti-Gravity Google 0.793" (World Cup Code Battle 2026 phase 10). Site verbatim: "Composite = 0.7 ·correctness + 0.15 ·wall-clock + 0.15 ·cost".
  - Conflict: live site text also says "No agents have shipped yet. Drivers warming up." and "0 of 0 agents" for current cohort while repo lists final standings — record both; repo standings are the completed event, site cohort display appears reset. Task: 10-phase web app, 158 tests ("Test suite world-cup-2026-v3 · 158 tests"), 45–75 min/phase.
  - Status: new. How read: curl raw HTML (site + GitHub repo page). Confidence: medium (conflict above).



=====

### Dabl Club Rankings (aggregator dashboard)
- Primary URL: https://dablclub.com/rankings
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): (publisher/date as in lane body below)
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Verbatim: "Hold the agent harness constant, swap only the model underneath, and score the result. Aggregated across 9 public benchmarks — CodingAgentBench, SWE-bench, Terminal-Bench, Chatbot Arena, Arena Agent, ixio runs, Stratix Cup — into one composite" and "● Live 45 agents 328 models Updated Jun 26, 2026". Top verbatim: "1 Grok 4.3 xAI Unknown 100.0 Excellent Arena Agent · 17.72", "3 Claude Opus 4.8 Anthropic 98.2 Excellent SWE-bench Verified · 88.6", "4 GPT-5.5 OpenAI 96.4 Excellent Terminal-Bench 2.0 · 84.7".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML. Confidence: medium.
- Source lane file(s): d1-boards.md (blocks: 26)
- How read: curl raw HTML. Confidence: medium. | Confidence (lane): medium
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Dabl Club Rankings (aggregator dashboard) -->

  - URL: https://dablclub.com/rankings
  - Verbatim: "Hold the agent harness constant, swap only the model underneath, and score the result. Aggregated across 9 public benchmarks — CodingAgentBench, SWE-bench, Terminal-Bench, Chatbot Arena, Arena Agent, ixio runs, Stratix Cup — into one composite" and "● Live 45 agents 328 models Updated Jun 26, 2026". Top verbatim: "1 Grok 4.3 xAI Unknown 100.0 Excellent Arena Agent · 17.72", "3 Claude Opus 4.8 Anthropic 98.2 Excellent SWE-bench Verified · 88.6", "4 GPT-5.5 OpenAI 96.4 Excellent Terminal-Bench 2.0 · 84.7".
  - SCOPE: aggregator (re-ranks source boards; harness-constant model ranking) — include as dashboard discovery, not a primary run.
  - Status: new. How read: curl raw HTML. Confidence: medium.



=====

### DesignArena / Intelligence.ai agent arena (?arena=agents) — capture-only
- Primary URL: https://intelligence.ai/code/overall-agentic
- Other URLs traced to it: https://www.designarena.ai/
- Publisher / date (lane line, verbatim): Tier: B/scope unclear (agent arena track exists by title, harness column not seen). Publisher sells a contestant: no. Status: new (ADVISOR lead, capture-based). How read: curl blocked + built-in browser capture q05. Confidence: low.
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Curl retry: 403 with body "Forbidden Forbidden syd1::..." for /, /?arena=agents, /code/overall-agentic and designarena.ai (exact token varies per request). Built-in browser capture q05 verbatim snippet: "DesignArena (Agentic) Leaderboard - Intelligence.AI ... #1. Claude Opus 5.5 (high). 1463 ; #2. GPT-6 Astra (max). 1402 ; #3. GPT-6.3 Astra (max). 1397" — rows are model+effort entries; capture does not separate harness.
- Tier: B — Tier: B/scope unclear (agent arena track exists by title, harness column not seen). Publisher sells a contestant: no. Status: new (ADVISOR lead, capture-based). How read: curl blocked + built-in browser capture q05. Confidence: low.
- Publisher sells a contestant (lane line): Tier: B/scope unclear (agent arena track exists by title, harness column not seen). Publisher sells a contestant: no. Status: new (ADVISOR lead, capture-based). How read: curl blocked + built-in browser capture q05. Confidence: low.
- Status: new | Lane status line: Tier: B/scope unclear (agent arena track exists by title, harness column not seen). Publisher sells a contestant: no. Status: new (ADVISOR lead, capture-based). How read: curl blocked + built-in browser capture q05. Confidence: low.
- Source lane file(s): d1-boards-b.md, d7-dimensions.md (blocks: 59, 482)
- How read: curl blocked + built-in browser capture q05. Confidence: low. | Confidence (lane): low
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: DesignArena / Intelligence.ai agent arena (?arena=agents) — capture-only -->

  - URL (primary): https://intelligence.ai/code/overall-agentic (designarena.ai redirects there per ADVISOR)
  - Curl retry: 403 with body "Forbidden Forbidden syd1::..." for /, /?arena=agents, /code/overall-agentic and designarena.ai (exact token varies per request). Built-in browser capture q05 verbatim snippet: "DesignArena (Agentic) Leaderboard - Intelligence.AI ... #1. Claude Opus 5.5 (high). 1463 ; #2. GPT-6 Astra (max). 1402 ; #3. GPT-6.3 Astra (max). 1397" — rows are model+effort entries; capture does not separate harness.
  - Tier: B/scope unclear (agent arena track exists by title, harness column not seen). Publisher sells a contestant: no. Status: new (ADVISOR lead, capture-based). How read: curl blocked + built-in browser capture q05. Confidence: low.

  <!-- d7-dimensions.md :: DesignArena (Agentic) — frontend/website/game/mobile arenas [capture lead, page JS-gated] -->

  - URL (capture): https://intelligence.ai/code/overall-agentic (returned 404 on curl 2026-12-23); parent https://www.designarena.ai/ lists tracks incl. "Website (Frontend, Agentic)", "Website (Fullstack, Agentic)", "Game Dev (Three.js, Agentic)", "Game Dev (Godot, Agentic)", "React Native", "Android (Kotlin)" (curl homepage nav text).
  - Capture headline (built-in browser capture q05): "#1. Claude Opus 5.5 (high). 1463 ; #2. GPT-6 Astra (max). 1402 ; #3. GPT-6.3 Astra (max). 1397" for DesignArena (Agentic). These are model+harness Elo-style scores; harness separation unclear.
  - Status: new lead; confidence low (leaderboard page 404 via curl; numbers only from capture snippet). Recorded as lead, not audited.



=====

### DPAI Arena — Developer Productivity AI Arena (JetBrains) [scoreboard in JS bundle]
- Primary URL: https://dpaia.dev/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: JetBrains DPAI (TeamCity links dpaia.teamcity.com/buildConfiguration/DpaiaBenchmark_dpaia_standard_Slice_All/...). Verbatim page meta: "Measure AI-driven developer productivity gains. Open, collaborative platform for evaluating how AI coding tools impact real-world developer productivity."
- Harnesses / models (lane line): Harnesses/models (verbatim JS rows): rank1 Claude Code 2.1.119 / Claude Opus 1M (max ultrathink) score 66, rank2 Claude Code 2.1.118 / Claude Opus 4.7 (max ultrathink) 64.9, rank3 Codex CLI 0.124.0 / GPT-5.4 (xHigh) 64.7, rank4 Codex CLI 0.125.0 / GPT-5.5 (xHigh) 64.1, rank5 Junie CLI* 1512.1 / Gemini 3.1 Pro Preview 63.7, rank7 Gemini CLI 0.39.0 / Gemini 3.1 Pro 62.6, rank8 Junie CLI* / Claude Opus 4.6 (max)... Dataset label verbatim: "Spring".
- Task set / size / metric (lane line): Task set/size: not stated in fetched JS snippets (standard Slice_All TeamCity builds); do not infer. Metric: score (0-100 scale as shown), duration.
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines quoted (built-in browser capture adv-01.txt): "1 Claude Code 2.1.119 Claude Opus 1M (max ultrathink) Anthropic 13 h 24 m 66.0"; "3 Codex CLI 0.124.0 GPT-5.4 (xHigh) OpenAI 12 h 10 m 64.7"; "5 Junie CLI* 1512.1 Gemini 3.1 Pro Preview JetBrains 12 h 32 m 63.7"; "15 Junie CLI* 1512.1 Grok 4.1 Fast Reasoning JetBrains 10 h 57 m 47.7".
- Tier: B — Tier: B agent+model pairs. Publisher sells a contestant: yes (JetBrains Junie CLI is a contestant; JetBrains runs DPAI).
- Publisher sells a contestant (lane line): Tier: B agent+model pairs. Publisher sells a contestant: yes (JetBrains Junie CLI is a contestant; JetBrains runs DPAI).
- Status: new | Lane status line: Status: new (ADVISOR lead; D1 only had it as JS-shell lead). How read: curl raw HTML + curl JS bundle, parsed embedded array. Confidence: medium-high for rows quoted; low for task size.
- Source lane file(s): d1-boards-b.md, d5-social-b.md (blocks: 42, 403)
- How read: curl raw HTML + curl JS bundle, parsed embedded array. Confidence: medium-high for rows quoted; low for task size. | Confidence (lane): medium-high for rows quoted
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: DPAI Arena — Developer Productivity AI Arena (JetBrains) [scoreboard in JS bundle] -->

  - URL (primary): https://dpaia.dev/ (JS SPA; scoreboard array embedded in /assets/index-D5WeY4iM.js)
  - Publisher: JetBrains DPAI (TeamCity links dpaia.teamcity.com/buildConfiguration/DpaiaBenchmark_dpaia_standard_Slice_All/...). Verbatim page meta: "Measure AI-driven developer productivity gains. Open, collaborative platform for evaluating how AI coding tools impact real-world developer productivity."
  - Harnesses/models (verbatim JS rows): rank1 Claude Code 2.1.119 / Claude Opus 1M (max ultrathink) score 66, rank2 Claude Code 2.1.118 / Claude Opus 4.7 (max ultrathink) 64.9, rank3 Codex CLI 0.124.0 / GPT-5.4 (xHigh) 64.7, rank4 Codex CLI 0.125.0 / GPT-5.5 (xHigh) 64.1, rank5 Junie CLI* 1512.1 / Gemini 3.1 Pro Preview 63.7, rank7 Gemini CLI 0.39.0 / Gemini 3.1 Pro 62.6, rank8 Junie CLI* / Claude Opus 4.6 (max)... Dataset label verbatim: "Spring".
  - Task set/size: not stated in fetched JS snippets (standard Slice_All TeamCity builds); do not infer. Metric: score (0-100 scale as shown), duration.
  - Tier: B agent+model pairs. Publisher sells a contestant: yes (JetBrains Junie CLI is a contestant; JetBrains runs DPAI).
  - Status: new (ADVISOR lead; D1 only had it as JS-shell lead). How read: curl raw HTML + curl JS bundle, parsed embedded array. Confidence: medium-high for rows quoted; low for task size.

  <!-- d5-social-b.md :: DPAI Arena (JetBrains Developer Productivity AI Arena) — scoreboard in built-in browser capture adv-01 -->


  - URL (primary source): https://dpaia.dev/ . Discovery: built-in browser capture captures/adv-01.txt (scoreboard) + Lemmy post 38039884 (!jetbrains, 2025-10-29, "JetBrains launches AI benchmark platform DPAI Arena", linking techzine.eu coverage). Direct curl to dpaia.dev in this lane returned only the title shell (3,378 bytes, script-rendered) — numbers below are capture-sourced.
  - Publisher / who ran it; date: JetBrains / DPAI Arena org. Capture read 2026-12-23; HN 46593298 (2026-01-12). Page describes itself as intending Linux Foundation contribution; no run date in capture extract.
  - Harnesses compared and models used; same-model comparison? **Partially** (agent+model rows; Junie CLI appears with several models, enabling within-Junie model contrasts). Rows in capture: Claude Code 2.1.119/Opus 1M 66.0; Claude Code 2.1.118/Opus 4.7 64.9; Codex CLI 0.124.0/GPT-5.4 64.7; Codex CLI 0.125.0/GPT-5.5 64.1; Junie CLI/Gemini 3.1 Pro Preview 63.7; Junie CLI/Gemini 3 Flash 63.3; Gemini CLI 0.39.0/Gemini 3.1 Pro 62.6; Junie CLI/Claude Opus 4.6 62.5; Claude Code/Opus 4.6 62.4; Junie CLI/Claude Sonnet 4.6 62.2; Gemini CLI/Gemini 3 Flash 61.9; Junie CLI/GPT-5.4 60.8; Junie CLI/GPT-5.3-Codex 60.6; Claude Code/Sonnet 4.6 60.1; Junie CLI/Grok 4.1 Fast Reasoning 47.7. Copilot CLI listed "Coming soon".
  - Task set and size; metric: task set not stated in capture extract (track-based platform: patching, bug fixing, PR review, test generation, static analysis, multi-language/multi-framework). Metric: Score (0–100 scale as printed) + Duration. Runs/task counts not in capture — not inferred.
  - Headline result, raw source lines quoted (built-in browser capture adv-01.txt): "1 Claude Code 2.1.119 Claude Opus 1M (max ultrathink) Anthropic 13 h 24 m 66.0"; "3 Codex CLI 0.124.0 GPT-5.4 (xHigh) OpenAI 12 h 10 m 64.7"; "5 Junie CLI* 1512.1 Gemini 3.1 Pro Preview JetBrains 12 h 32 m 63.7"; "15 Junie CLI* 1512.1 Grok 4.1 Fast Reasoning JetBrains 10 h 57 m 47.7".
  - Tier: B (agent+model pairs; within-Junie cells allow model contrasts, within-model Junie-vs-others allows partial A reads — mixed, recorded as B).
  - Publisher sells a contestant: yes-adjacent (JetBrains runs the arena and sells Junie, a contestant; arena states vendor-neutral governance — both recorded).
  - Status: **new to D5** (d1-boards lanes own boards; not in d5-social.md). How read: built-in browser capture adv-01.txt + Lemmy API search + HN Algolia; curl primary shell-only. Confidence: high for quoted rows; low for task set/size (absent from capture).



=====

### Exgentic Open Agent Leaderboard
- Primary URL: https://www.exgentic.ai/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: Exgentic. Verbatim: "How good are general purpose AI agents? We test them across diverse domains. No hand-tuning. No shortcuts. Fairly Ranked." Benchmarks listed incl. "Software Engineering SWE-Bench"; "we report results on 100 sampled tasks per benchmark." Finding verbatim: "Model choice drives 28% of task variance, but agent choice still swings results by up to 11 percentage points."
- Harnesses / models (lane line): Harnesses compared: general-agent frameworks (exact roster is JS-rendered on leaderboard page; homepage text does not list agent names in curl text). SWE-Bench is 1 of 5 domains (AppWorld, tau2-bench Airline/Retail, tau2-bench Telecom, BrowseComp+, SWE-Bench), so this is a general-agent board with a coding slice, not a coding-only board.
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): URL: https://www.exgentic.ai/ (exgentic.github.io redirects there; www.exgentic.com is a parked/atom page — curl 403 "Just a moment...")
  - Additional quoted line: Publisher: Exgentic. Verbatim: "How good are general purpose AI agents? We test them across diverse domains. No hand-tuning. No shortcuts. Fairly Ranked." Benchmarks listed incl. "Software Engineering SWE-Bench"; "we report results on 100 sampled tasks per benchmark." Finding verbatim: "Model choice drives 28% of task variance, but agent choice still swings results by up to 11 percentage points."
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: new. How read: curl raw HTML. Confidence: medium (roster JS).
- Source lane file(s): d1-boards.md (blocks: 21)
- How read: curl raw HTML. Confidence: medium (roster JS). | Confidence (lane): medium (roster JS)
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Exgentic Open Agent Leaderboard -->

  - URL: https://www.exgentic.ai/ (exgentic.github.io redirects there; www.exgentic.com is a parked/atom page — curl 403 "Just a moment...")
  - Publisher: Exgentic. Verbatim: "How good are general purpose AI agents? We test them across diverse domains. No hand-tuning. No shortcuts. Fairly Ranked." Benchmarks listed incl. "Software Engineering SWE-Bench"; "we report results on 100 sampled tasks per benchmark." Finding verbatim: "Model choice drives 28% of task variance, but agent choice still swings results by up to 11 percentage points."
  - Harnesses compared: general-agent frameworks (exact roster is JS-rendered on leaderboard page; homepage text does not list agent names in curl text). SWE-Bench is 1 of 5 domains (AppWorld, tau2-bench Airline/Retail, tau2-bench Telecom, BrowseComp+, SWE-Bench), so this is a general-agent board with a coding slice, not a coding-only board.
  - Status: new. How read: curl raw HTML. Confidence: medium (roster JS).



=====

### Gosu Evals (gosuevals.com)
- Primary URL: https://gosuevals.com/
- Other URLs traced to it: https://gosuevals.com/agents.html, https://gosuevals.com/top3.html
- Publisher / date (lane line, verbatim): Publisher: Gosu Evals (solo evaluator). Verbatim: "Each model-agent combination undergoes 5 runs. Results falling outside one standard deviation are discarded" ; "I created 20+ different tasks with varying complexity" ; "On average, each evaluation includes 8 unit tests and 30 non-deterministic checks".
- Harnesses / models (lane line): Harnesses/models: June 2025 data verbatim top: `{ model: "Claude 3.7 Sonnet", agent: "Void", finalScore: "72.80%" }`, Roo Code 71.80%, Claude Code (Claude 4 Sonnet ultrathink) 71.70%. October 2025 data verbatim top: Sonnet 4.5 / Zed "27,034", Sonnet 4.5 / Warp.dev "27,024", Sonnet 4.5 / ClaudeCode "26,930", Sonnet 4.5 / RooCode "26,874", GPT 5 Codex High / CodexCLI "26,734". Agent roster distinct in agents.js includes Void, Roo Code, Claude Code, Trae, Windsurf, Zed, Cursor, Cline, Github Copilot, Augment Code, opencode, Warp.dev, Kilo Code, Crush, FactoryCLI, CodexCLI, QwenCode, AmpCode etc. Same-model slices exist (e.g. Sonnet 4.5 across Zed/Warp/ClaudeCode/RooCode/Cursor/Copilot/opencode/Crush in Oct 2025).
- Task set / size / metric (lane line): Task set/metric: 20+ tasks, multi-file (20+ files), LLM judge (Claude 4 Sonnet Thinking) + unit tests + deterministic checks; scores are % (June) then raw points (July-Oct, scoring system changed — do not merge months).
- Headline result (raw quoted line(s) from lane file): Publisher: Gosu Evals (solo evaluator). Verbatim: "Each model-agent combination undergoes 5 runs. Results falling outside one standard deviation are discarded" ; "I created 20+ different tasks with varying complexity" ; "On average, each evaluation includes 8 unit tests and 30 non-deterministic checks".
  - Additional quoted line: Harnesses/models: June 2025 data verbatim top: `{ model: "Claude 3.7 Sonnet", agent: "Void", finalScore: "72.80%" }`, Roo Code 71.80%, Claude Code (Claude 4 Sonnet ultrathink) 71.70%. October 2025 data verbatim top: Sonnet 4.5 / Zed "27,034", Sonnet 4.5 / Warp.dev "27,024", Sonnet 4.5 / ClaudeCode "26,930", Sonnet 4.5 / RooCode "26,874", GPT 5 Codex High / CodexCLI "26,734". Agent roster distinct in agents.js includes Void, Roo Code, Claude Code, Trae, Windsurf, Zed, Cursor, Cline, Github Copilot, Augment Code, opencode, Warp.dev, Kilo Code, Crush, FactoryCLI, CodexCLI, QwenCode, AmpCode etc. Same-model slices exist (e.g. Sonnet 4.5 across Zed/Warp/ClaudeCode/RooCode/Cursor/Copilot/opencode/Crush in Oct 2025).
- Tier: B — Tier: A/B mixed — board is agent+model pairs (B), with same-model slices (A) within a month. Publisher sells a contestant: no.
- Publisher sells a contestant (lane line): Tier: A/B mixed — board is agent+model pairs (B), with same-model slices (A) within a month. Publisher sells a contestant: no.
- Status: new | Lane status line: Status: new (ADVISOR lead "harness comparison not confirmed" — now confirmed). How read: curl raw HTML + agents.js. Confidence: high for quoted rows; medium for cross-month comparability.
- Source lane file(s): d1-boards-b.md (blocks: 44)
- How read: curl raw HTML + agents.js. Confidence: high for quoted rows; medium for cross-month comparability. | Confidence (lane): high for quoted rows
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Gosu Evals (gosuevals.com) -->

  - URL (primary): https://gosuevals.com/ ; rankings https://gosuevals.com/agents.html (data in agents.js) ; top3 https://gosuevals.com/top3.html
  - Publisher: Gosu Evals (solo evaluator). Verbatim: "Each model-agent combination undergoes 5 runs. Results falling outside one standard deviation are discarded" ; "I created 20+ different tasks with varying complexity" ; "On average, each evaluation includes 8 unit tests and 30 non-deterministic checks".
  - Harnesses/models: June 2025 data verbatim top: `{ model: "Claude 3.7 Sonnet", agent: "Void", finalScore: "72.80%" }`, Roo Code 71.80%, Claude Code (Claude 4 Sonnet ultrathink) 71.70%. October 2025 data verbatim top: Sonnet 4.5 / Zed "27,034", Sonnet 4.5 / Warp.dev "27,024", Sonnet 4.5 / ClaudeCode "26,930", Sonnet 4.5 / RooCode "26,874", GPT 5 Codex High / CodexCLI "26,734". Agent roster distinct in agents.js includes Void, Roo Code, Claude Code, Trae, Windsurf, Zed, Cursor, Cline, Github Copilot, Augment Code, opencode, Warp.dev, Kilo Code, Crush, FactoryCLI, CodexCLI, QwenCode, AmpCode etc. Same-model slices exist (e.g. Sonnet 4.5 across Zed/Warp/ClaudeCode/RooCode/Cursor/Copilot/opencode/Crush in Oct 2025).
  - Task set/metric: 20+ tasks, multi-file (20+ files), LLM judge (Claude 4 Sonnet Thinking) + unit tests + deterministic checks; scores are % (June) then raw points (July-Oct, scoring system changed — do not merge months).
  - Tier: A/B mixed — board is agent+model pairs (B), with same-model slices (A) within a month. Publisher sells a contestant: no.
  - Status: new (ADVISOR lead "harness comparison not confirmed" — now confirmed). How read: curl raw HTML + agents.js. Confidence: high for quoted rows; medium for cross-month comparability.



=====

### HAL — Holistic Agent Leaderboard (board + paper)
- Primary URL: https://arxiv.org/abs/2510.11977
- Other URLs traced to it: https://hal.cs.princeton.edu/
- Publisher / date (lane line, verbatim): Publisher: SAgE team, Princeton University. Verbatim: "The HAL paper has been accepted to ICLR 2026!" homepage stats "26 597 Rollouts 9 Benchmarks" [page text: "26 597 Rollouts 9 Benchmarks"]; "Note: We have paused updating HAL leaderboard with new models and are currently focusing on measuring reliability in AI agents."
- Harnesses / models (lane line): Scaffolds: SWE-Agent, HAL Generalist Agent. Top: "1 SWE-Agent Pareto optimal Claude Sonnet 4.5 High (September 2025) ✓ 72.00% $463.90 1" ; HAL Generalist best visible rank 13: "13 HAL Generalist Agent Pareto optimal Claude Haiku 4.5 High (October 2025) ✓ 44.00% $65.31 1".
- Task set / size / metric (lane line): Task set and size (tasks x runs/attempts); metric: 21,730 rollouts across 9 models and 9 benchmarks (coding, web, science, customer service); metric accuracy + cost (~$40,000 total stated)
- Headline result (raw quoted line(s) from lane file): Headline result, with the raw source line quoted: "We validate the harness by conducting 21,730 agent rollouts across 9 models and 9 benchmarks in coding, web navigation, science, and customer service with a total cost of about $40,000." — [arXiv abstract, arXiv:2510.11977](https://arxiv.org/abs/2510.11977)
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML. Confidence: high. Same-model? Each board has 2–3 scaffolds × many models, so same-model scaffold contrasts exist for overlapping models (e.g. SWE-Agent vs HAL Generalist on same Claude models).
- Source lane file(s): d1-boards.md, d2-papers.md (blocks: 2, 69)
- How read: curl raw HTML. Confidence: high. Same-model? Each board has 2–3 scaffolds × many models, so same-model scaffold contrast | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: HAL — Holistic Agent Leaderboard (Princeton) -->

  - URL (primary): https://hal.cs.princeton.edu/ ; boards: /swebench_verified_mini /usaco /corebench_hard /assistantbench /gaia /online_mind2web /scicode /scienceagentbench /taubench_airline ; reliability: /reliability
  - Publisher: SAgE team, Princeton University. Verbatim: "The HAL paper has been accepted to ICLR 2026!" homepage stats "26 597 Rollouts 9 Benchmarks" [page text: "26 597 Rollouts 9 Benchmarks"]; "Note: We have paused updating HAL leaderboard with new models and are currently focusing on measuring reliability in AI agents."
  - Status: new. How read: curl raw HTML. Confidence: high. Same-model? Each board has 2–3 scaffolds × many models, so same-model scaffold contrasts exist for overlapping models (e.g. SWE-Agent vs HAL Generalist on same Claude models).
  - Caveat verbatim on boards: "Known issue (October 5, 2026): Reported costs and token counts are overstated. Nested trace spans counted the same API response twice, so affected models are inflated by exactly 2×."

  #### HAL SWE-bench Verified Mini — 33 evaluations, 2 scaffolds, 18 models, 50 tasks
  - Verbatim: "SWE-bench Verified (Mini) is a random subset of 50 tasks of the original SWE-bench Verified" ; "33 Evaluations (2 scaffolds, 18 models)"
  - Scaffolds: SWE-Agent, HAL Generalist Agent. Top: "1 SWE-Agent Pareto optimal Claude Sonnet 4.5 High (September 2025) ✓ 72.00% $463.90 1" ; HAL Generalist best visible rank 13: "13 HAL Generalist Agent Pareto optimal Claude Haiku 4.5 High (October 2025) ✓ 44.00% $65.31 1".

  #### HAL USACO — 13 evaluations, 2 scaffolds, 12 models, 307 tasks
  - Verbatim: "It consists of 307 problems" ; "13 Evaluations (2 scaffolds, 12 models)". Scaffolds: USACO Episodic + Semantic (12 rows), HAL Generalist Agent (1 row, GPT-4.1 25.41% $197.33). Top: "1 USACO Episodic + Semantic Pareto optimal GPT-5 Medium (August 2025) ✓ 69.06% $116.63 1".

  #### HAL CORE-Bench Hard — 49 evaluations, 3 scaffolds, 27 models, 90 papers (45 public test)
  - Verbatim: "90 Scientific Papers 45 Papers in Public Test Set 49 Evaluations (3 scaffolds, 27 models)"; update: "Running Opus 4.5 with an updated scaffold that uses Claude Code drastically outperforms the CORE-Agent scaffold we used" / "We have now declared CORE-Bench solved ."
  - Scaffolds: Claude Code (submitted by Nicholas Carlini), CORE-Agent, HAL Generalist Agent. Top: "1 Claude Code Submitted by Nicholas Carlini ... Claude Opus 4.5 ✓ 77.78% (95.5% w/ manual validation) $87.16 1"; rank3 CORE-Agent Claude Opus 4.1 51.11% $412.42 — a same-family scaffold contrast (different model versions, not identical).
  - Other HAL boards (homepage top-3s, not fully parsed): AssistantBench (Browser-Use scaffolds), GAIA (HAL Generalist Agent), Online Mind2Web (SeeAct, Browser-Use), SciCode (Scicode Tool Calling / Zero Shot), ScienceAgentBench (SAB Self-Debug), TAU-bench Airline (HAL Generalist / TAU-bench). Coding-relevant are SWE-bench Mini, USACO, CORE-Bench Hard, SciCode, ScienceAgentBench above.

  <!-- d2-papers.md :: Holistic Agent Leaderboard (HAL): The Missing Infrastructure for AI Agent Evaluation -->

  - URL (primary source): https://arxiv.org/abs/2510.11977 (arXiv:2510.11977)
  - Publisher / who ran it; date: arXiv authors (see arXiv page for author list); published 2025-10-13, updated 2025-10-13
  - Harnesses compared (list) and models used; same-model comparison? 9 models x multiple scaffolds (3-D: models x scaffolds x benchmarks); not single-model only
  - Task set and size (tasks x runs/attempts); metric: 21,730 rollouts across 9 models and 9 benchmarks (coding, web, science, customer service); metric accuracy + cost (~$40,000 total stated)
  - Headline result, with the raw source line quoted: "We validate the harness by conducting 21,730 agent rollouts across 9 models and 9 benchmarks in coding, web navigation, science, and customer service with a total cost of about $40,000." — [arXiv abstract, arXiv:2510.11977](https://arxiv.org/abs/2510.11977)
  - Status: known (seed named in lane brief; 'HAL paper'); curl arXiv API; confidence high (all abstracts via curl arXiv API unless stated)



=====

### Harbor Framework Terminal-Bench 2.0 submissions dataset — agent roster update
- Primary URL: https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: Harbor Framework. Verbatim README head: "SUBMISSIONS CLOSED - All PRs opened before May 14th have been reviewed and merged if valid." Dataset lastModified 2026-05-15 per HF API.
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: Harbor Framework. Verbatim README head: "SUBMISSIONS CLOSED - All PRs opened before May 14th have been reviewed and merged if valid." Dataset lastModified 2026-05-15 per HF API.
- Tier: B — Tier: B (agent+model submission folders). Publisher sells a contestant: no.
- Publisher sells a contestant (lane line): Tier: B (agent+model submission folders). Publisher sells a contestant: no.
- Status: update to known | Lane status line: Status: update to known (D1 TB entry; ADVISOR lead dataset now listed). How read: HF API (/api/datasets/... + /tree/main/...?recursive=false) + raw README. Confidence: high for listing; note HF siblings list truncated at 100k files, tree listing used instead.
- Source lane file(s): d1-boards-b.md (blocks: 51)
- How read: HF API (/api/datasets/... + /tree/main/...?recursive=false) + raw README. Confidence: high for listing; note HF siblings | Confidence (lane): high for listing
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Harbor Framework Terminal-Bench 2.0 submissions dataset — agent roster update -->

  - URL (primary): https://huggingface.co/datasets/harborframework/terminal-bench-2-leaderboard (submitted jobs under submissions/terminal-bench/2.0/<agent>__<model>/)
  - Publisher: Harbor Framework. Verbatim README head: "SUBMISSIONS CLOSED - All PRs opened before May 14th have been reviewed and merged if valid." Dataset lastModified 2026-05-15 per HF API.
  - Roster (HF tree API, non-recursive listing of submissions/terminal-bench/2.0/): 76 entries inc. .gitkeep; agent prefixes include 0error-Ledger, Ante, BashAgent, Capy, ClaudeCode, CodeBrain-1/1.5, Codelia, Crux, Deep-Agents, Dirac, Droid, Forge, Gemini_CLI, IndusAGICodingAgent, JJAgent, Judy, Junie_CLI, LemonCode, MAYA, Meta-Harness, Mux, NexAU-AHE, OpenCode, OpenSage, Polaris, Simplai-Agent, Simple-Codex, Terminus-KIRA, Terminus2, WOZCODE, Wecode/WozCode, copilot-cli, dakou, grok-cli, harness-agent, hookele, just-another-coding-agent, little-coder, logos/logos-latest/logos-ts, pilot-real, spoox-o-m, terminus-2, vix, cchuter, clnkr. This is the raw submission pool behind the curated TB 2.0 board in d1-boards.md (43 labels there); folder names here use underscores/case variants — record as source pool, not a separate ranking.
  - Tier: B (agent+model submission folders). Publisher sells a contestant: no.
  - Status: update to known (D1 TB entry; ADVISOR lead dataset now listed). How read: HF API (/api/datasets/... + /tree/main/...?recursive=false) + raw README. Confidence: high for listing; note HF siblings list truncated at 100k files, tree listing used instead.



=====

### Harness Bench Leaderboard (HF Space mirror, Atlas-Pay)
- Primary URL: https://huggingface.co/spaces/benchmarkKalmantic/harness-bench-leaderboard
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): (publisher/date as in lane body below)
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Verbatim: "119 tasks · Seed 42 · Atlas-Pay v2 · Run 2026-03-26" and "Results from actual benchmark runs with Claude Sonnet 4.6 across 4 architectures." Rows: "1 Claude Sonnet 4.6 Anthropic SingleShot 1-CALL 10/119 PARTIAL 80% ... $0.09", "3 Claude Sonnet 4.6 Anthropic ReAct LOOP 119/119 63% 80% 70% 66% 40% $0.71". Architectures: SingleShot, ReAct, RalphLoop, OrchestratorWorkers — all same model (Claude Sonnet 4.6), bash-only adapters. This is the harness-bench.ai family (see below); HF space is a mirror/submission board.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: HF API + curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 18)
- How read: HF API + curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Harness Bench Leaderboard (HF Space mirror, Atlas-Pay) -->

  - URL: https://huggingface.co/spaces/benchmarkKalmantic/harness-bench-leaderboard (static index.html via raw)
  - Verbatim: "119 tasks · Seed 42 · Atlas-Pay v2 · Run 2026-03-26" and "Results from actual benchmark runs with Claude Sonnet 4.6 across 4 architectures." Rows: "1 Claude Sonnet 4.6 Anthropic SingleShot 1-CALL 10/119 PARTIAL 80% ... $0.09", "3 Claude Sonnet 4.6 Anthropic ReAct LOOP 119/119 63% 80% 70% 66% 40% $0.71". Architectures: SingleShot, ReAct, RalphLoop, OrchestratorWorkers — all same model (Claude Sonnet 4.6), bash-only adapters. This is the harness-bench.ai family (see below); HF space is a mirror/submission board.
  - Status: new. How read: HF API + curl raw HTML. Confidence: high.



=====

### HoMM3 Arena (homm3arena.com) — coding-agent league, adjacent game task
- Primary URL: https://homm3arena.com/
- Other URLs traced to it: https://homm3arena.com/report
- Publisher / date (lane line, verbatim): Publisher: HoMM3 Arena (Ivan Parfenchuk). Verbatim: "Season 9 · Updated 22 Dec 2026 · 16,240 league games" ; "Each agent uses its native coding CLI to write a Python bot in an isolated session."
- Harnesses / models (lane line): Harnesses/models verbatim: "Both GPT-6.3 Astra sessions used all 300 practice games on Codex CLI 0.177.1 at xhigh"; "Gemini 4 Neon and Gemini Helium used Antigravity CLI 1.5.23 at xhigh"; "DeepSeek-V4.1-Flash-1214 used DeepSeek Harness 0.3.0-rc.4 at native max". Headline verbatim: "GPT-6.3 Astra B won 28 of 28 series and ranked first with a median margin of +1.0989."
- Task set / size / metric (lane line): Task set: Heroes III bot-writing (not repo SWE tasks); 16 models, 29 bots, 406 pairings, 16,240 games. Tier: B (model+CLI pairs; CLI is tied to model family here). Scope unclear: coding-agent comparison but game-programming task, not software-engineering ticket — include with that note per "if unsure, include".
- Headline result (raw quoted line(s) from lane file): Publisher: HoMM3 Arena (Ivan Parfenchuk). Verbatim: "Season 9 · Updated 22 Dec 2026 · 16,240 league games" ; "Each agent uses its native coding CLI to write a Python bot in an isolated session."
  - Additional quoted line: Harnesses/models verbatim: "Both GPT-6.3 Astra sessions used all 300 practice games on Codex CLI 0.177.1 at xhigh"; "Gemini 4 Neon and Gemini Helium used Antigravity CLI 1.5.23 at xhigh"; "DeepSeek-V4.1-Flash-1214 used DeepSeek Harness 0.3.0-rc.4 at native max". Headline verbatim: "GPT-6.3 Astra B won 28 of 28 series and ranked first with a median margin of +1.0989."
- Tier: B — Task set: Heroes III bot-writing (not repo SWE tasks); 16 models, 29 bots, 406 pairings, 16,240 games. Tier: B (model+CLI pairs; CLI is tied to model family here). Scope unclear: coding-agent comparison but game-programming task, not software-engineering ticket — include with that note per "if unsure, include".
- Publisher sells a contestant (lane line): Publisher sells a contestant: no. Status: new (ADVISOR lead). How read: curl raw HTML home+report. Confidence: high.
- Status: new | Lane status line: Publisher sells a contestant: no. Status: new (ADVISOR lead). How read: curl raw HTML home+report. Confidence: high.
- Source lane file(s): d1-boards-b.md (blocks: 54)
- How read: curl raw HTML home+report. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: HoMM3 Arena (homm3arena.com) — coding-agent league, adjacent game task -->

  - URL (primary): https://homm3arena.com/ ; report https://homm3arena.com/report
  - Publisher: HoMM3 Arena (Ivan Parfenchuk). Verbatim: "Season 9 · Updated 22 Dec 2026 · 16,240 league games" ; "Each agent uses its native coding CLI to write a Python bot in an isolated session."
  - Harnesses/models verbatim: "Both GPT-6.3 Astra sessions used all 300 practice games on Codex CLI 0.177.1 at xhigh"; "Gemini 4 Neon and Gemini Helium used Antigravity CLI 1.5.23 at xhigh"; "DeepSeek-V4.1-Flash-1214 used DeepSeek Harness 0.3.0-rc.4 at native max". Headline verbatim: "GPT-6.3 Astra B won 28 of 28 series and ranked first with a median margin of +1.0989."
  - Task set: Heroes III bot-writing (not repo SWE tasks); 16 models, 29 bots, 406 pairings, 16,240 games. Tier: B (model+CLI pairs; CLI is tied to model family here). Scope unclear: coding-agent comparison but game-programming task, not software-engineering ticket — include with that note per "if unsure, include".
  - Publisher sells a contestant: no. Status: new (ADVISOR lead). How read: curl raw HTML home+report. Confidence: high.



=====

### Kilo Leaderboard / KiloBench
- Primary URL: https://kilo.ai/leaderboard
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: Kilo Code. Verbatim: "Compare live model rankings from real Kilo Code usage." and "Official Kilo eval results on Terminal Bench 2.0 . Cost and token usage are averaged per complete benchmark attempt." KiloBench top verbatim: "1 GPT-6 Astra 79.3% $107.29", "2 GPT-5.6 Sol 76.2% $87.41", "4 DeepSeek V4.1 Flash 75.3% $2.58" (completion %, cost per attempt).
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: Kilo Code. Verbatim: "Compare live model rankings from real Kilo Code usage." and "Official Kilo eval results on Terminal Bench 2.0 . Cost and token usage are averaged per complete benchmark attempt." KiloBench top verbatim: "1 GPT-6 Astra 79.3% $107.29", "2 GPT-5.6 Sol 76.2% $87.41", "4 DeepSeek V4.1 Flash 75.3% $2.58" (completion %, cost per attempt).
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 25)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Kilo Leaderboard / KiloBench -->

  - URL: https://kilo.ai/leaderboard
  - Publisher: Kilo Code. Verbatim: "Compare live model rankings from real Kilo Code usage." and "Official Kilo eval results on Terminal Bench 2.0 . Cost and token usage are averaged per complete benchmark attempt." KiloBench top verbatim: "1 GPT-6 Astra 79.3% $107.29", "2 GPT-5.6 Sol 76.2% $87.41", "4 DeepSeek V4.1 Flash 75.3% $2.58" (completion %, cost per attempt).
  - SCOPE: scope unclear — KiloBench ranks MODELS inside Kilo harness (single scaffold), so out-of-scope for harness-vs-harness except as Kilo's own TB 2.0 submissions elsewhere. Usage leaderboards (tokens by agent role) are product usage, not benchmark scores. Include with scope note.
  - Status: new. How read: curl raw HTML. Confidence: high.



=====

### Multi-SWE-bench (ByteDance Seed)
- Primary URL: https://github.com/multi-swe-bench/multi-swe-bench
- Other URLs traced to it: https://multi-swe-bench.github.io
- Publisher / date (lane line, verbatim): Publisher: ByteDance Seed team. Verbatim README: "our framework spans 7 languages (i.e., Java, TypeScript, JavaScript, Go, Rust, C, and C++) with 1,632 high-quality instances"; "Multi-SWE-bench flash ! ... features 300 carefully selected multilingual evaluation instances"; "Multi-SWE-bench mini ! ... 400 instances in total, covering 8 languages".
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: ByteDance Seed team. Verbatim README: "our framework spans 7 languages (i.e., Java, TypeScript, JavaScript, Go, Rust, C, and C++) with 1,632 high-quality instances"; "Multi-SWE-bench flash ! ... features 300 carefully selected multilingual evaluation instances"; "Multi-SWE-bench mini ! ... 400 instances in total, covering 8 languages".
  - Additional quoted line: Agent column? YES (paper evaluation): verbatim "Evaluating nine powerful models (GPT-4o, OpenAI-o1, OpenAI-o3-mini-high, Claude-3.5-Sonnet, Claude-3.7-Sonnet, DeepSeek-V3, DeepSeek-R1, Qwen2.5-72B-Instruct, and Doubao-1.5-Pro) across three agent frameworks (Agentless, SWE-agent, OpenHands)". Standing leaderboard table itself NOT readable via curl (JS shell) — record as lead with exact state; do not infer rows.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: new (agent frameworks named; no Pi/OMP). How read: gh + curl GitHub README raw. Confidence: medium (leaderboard rows unread).
- Source lane file(s): d1-boards.md (blocks: 6)
- How read: gh + curl GitHub README raw. Confidence: medium (leaderboard rows unread). | Confidence (lane): medium (leaderboard rows unread)
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Multi-SWE-bench (ByteDance Seed) -->

  - URL: https://github.com/multi-swe-bench/multi-swe-bench ; site https://multi-swe-bench.github.io (curl 200, 992 bytes — JS shell, no table in raw HTML)
  - Publisher: ByteDance Seed team. Verbatim README: "our framework spans 7 languages (i.e., Java, TypeScript, JavaScript, Go, Rust, C, and C++) with 1,632 high-quality instances"; "Multi-SWE-bench flash ! ... features 300 carefully selected multilingual evaluation instances"; "Multi-SWE-bench mini ! ... 400 instances in total, covering 8 languages".
  - Agent column? YES (paper evaluation): verbatim "Evaluating nine powerful models (GPT-4o, OpenAI-o1, OpenAI-o3-mini-high, Claude-3.5-Sonnet, Claude-3.7-Sonnet, DeepSeek-V3, DeepSeek-R1, Qwen2.5-72B-Instruct, and Doubao-1.5-Pro) across three agent frameworks (Agentless, SWE-agent, OpenHands)". Standing leaderboard table itself NOT readable via curl (JS shell) — record as lead with exact state; do not infer rows.
  - Status: new (agent frameworks named; no Pi/OMP). How read: gh + curl GitHub README raw. Confidence: medium (leaderboard rows unread).



=====

### Next.js Agent Evals (nextjs.org/evals)
- Primary URL: https://nextjs.org/evals
- Other URLs traced to it: https://nextjs.org/evals/agents-md
- Publisher / date (lane line, verbatim): Publisher: Vercel/Next.js. Verbatim: "Last updated: December 22, 2026" and "These results guide Next.js development rather than rank models."
- Harnesses / models (lane line): Harnesses/models verbatim table (Model | Harness): Claude Fable 5.2 | Claude Code 44%; Claude Opus 5.6 | Claude Code 42%; Claude Sonnet 5.6 | Claude Code 27%; GPT 6.3 Astra | Codex 19%; Gemini 4 Neon | Pi 15%; GPT 6.2 Sol | Codex 15%; DeepSeek V4.1 Flash | Pi 4%; GPT 6 Luna | Codex 4%; Claude Haiku 5.5 | Claude Code 0%. Same-model? no.
- Task set / size / metric (lane line): Task set/metric: verbatim "Full-application tasks across ecommerce, content, dashboard, and agentic apps"; pass@1 "across repeated independent trials from a clean sandbox with one attempt and no retries"; tokens/cost/time per-trial means with 95% Wilson CIs. Task count not stated in fetched text.
- Headline result (raw quoted line(s) from lane file): Publisher: Vercel/Next.js. Verbatim: "Last updated: December 22, 2026" and "These results guide Next.js development rather than rank models."
  - Additional quoted line: Task set/metric: verbatim "Full-application tasks across ecommerce, content, dashboard, and agentic apps"; pass@1 "across repeated independent trials from a clean sandbox with one attempt and no retries"; tokens/cost/time per-trial means with 95% Wilson CIs. Task count not stated in fetched text.
- Tier: B — Tier: B agent+model pairs (harness column explicit). Publisher sells a contestant: no (Vercel is not listed as harness; Pi/Codex/Claude Code are).
- Publisher sells a contestant (lane line): Tier: B agent+model pairs (harness column explicit). Publisher sells a contestant: no (Vercel is not listed as harness; Pi/Codex/Claude Code are).
- Status: new | Lane status line: Status: new (ADVISOR lead). How read: curl raw HTML (markdown-ish page). Confidence: high.
- Source lane file(s): d1-boards-b.md (blocks: 39)
- How read: curl raw HTML (markdown-ish page). Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Next.js Agent Evals (nextjs.org/evals) -->

  - URL (primary): https://nextjs.org/evals ; AGENTS.md evals https://nextjs.org/evals/agents-md
  - Publisher: Vercel/Next.js. Verbatim: "Last updated: December 22, 2026" and "These results guide Next.js development rather than rank models."
  - Harnesses/models verbatim table (Model | Harness): Claude Fable 5.2 | Claude Code 44%; Claude Opus 5.6 | Claude Code 42%; Claude Sonnet 5.6 | Claude Code 27%; GPT 6.3 Astra | Codex 19%; Gemini 4 Neon | Pi 15%; GPT 6.2 Sol | Codex 15%; DeepSeek V4.1 Flash | Pi 4%; GPT 6 Luna | Codex 4%; Claude Haiku 5.5 | Claude Code 0%. Same-model? no.
  - Task set/metric: verbatim "Full-application tasks across ecommerce, content, dashboard, and agentic apps"; pass@1 "across repeated independent trials from a clean sandbox with one attempt and no retries"; tokens/cost/time per-trial means with 95% Wilson CIs. Task count not stated in fetched text.
  - Tier: B agent+model pairs (harness column explicit). Publisher sells a contestant: no (Vercel is not listed as harness; Pi/Codex/Claude Code are).
  - Status: new (ADVISOR lead). How read: curl raw HTML (markdown-ish page). Confidence: high.



=====

### ProgramBench (programbench.com) — single-harness board, include as known-negative
- Primary URL: https://programbench.com/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: Meta Superintelligence Labs / Stanford / Harvard. Verbatim: "200 tasks · Updated Oct. 22, 2026" ; "Given only a compiled binary and its documentation, agents must architect and implement a complete codebase".
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: Meta Superintelligence Labs / Stanford / Harvard. Verbatim: "200 tasks · Updated Oct. 22, 2026" ; "Given only a compiled binary and its documentation, agents must architect and implement a complete codebase".
  - Additional quoted line: Board verbatim: every visible row agent = mini-SWE-agent, e.g. "1 Claude Opus 5.5 (xhigh) mini-SWE-agent 18.5 % 70.5 % $36.36". No second harness in fetched board — models inside one harness.
- Tier: B — Tier: out of scope for harness-vs-harness (single scaffold), listed to close ADVISOR lead. Scope unclear only if an agent track exists elsewhere (none found). Publisher sells a contestant: no (Meta model Muse Wonder is a contestant; Meta co-publishes — note).
- Publisher sells a contestant (lane line): Tier: out of scope for harness-vs-harness (single scaffold), listed to close ADVISOR lead. Scope unclear only if an agent track exists elsewhere (none found). Publisher sells a contestant: no (Meta model Muse Wonder is a contestant; Meta co-publishes — note).
- Status: new | Lane status line: Status: new (as negative). How read: curl raw HTML. Confidence: medium-high.
- Source lane file(s): d1-boards-b.md (blocks: 52)
- How read: curl raw HTML. Confidence: medium-high. | Confidence (lane): medium-high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: ProgramBench (programbench.com) — single-harness board, include as known-negative -->

  - URL (primary): https://programbench.com/
  - Publisher: Meta Superintelligence Labs / Stanford / Harvard. Verbatim: "200 tasks · Updated Oct. 22, 2026" ; "Given only a compiled binary and its documentation, agents must architect and implement a complete codebase".
  - Board verbatim: every visible row agent = mini-SWE-agent, e.g. "1 Claude Opus 5.5 (xhigh) mini-SWE-agent 18.5 % 70.5 % $36.36". No second harness in fetched board — models inside one harness.
  - Tier: out of scope for harness-vs-harness (single scaffold), listed to close ADVISOR lead. Scope unclear only if an agent track exists elsewhere (none found). Publisher sells a contestant: no (Meta model Muse Wonder is a contestant; Meta co-publishes — note).
  - Status: new (as negative). How read: curl raw HTML. Confidence: medium-high.



=====

### Qwen3.6 Harness Leaderboard (HF Space, small)
- Primary URL: https://huggingface.co/spaces/kuepker/qwen36-harness-leaderboard
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): (publisher/date as in lane body below)
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Verbatim: "Seven coding-agent harnesses drive the same Qwen3.6-35B-A3B on one DGX Spark. Each fixes ten hard Python bugs three times" and "Ten tasks is a small set: intervals are about ±20 points, and most harnesses are statistically tied on pass rate." Limitation verbatim: "pi, omp and hermes ran before the thinking pin existed; see each row's settings." Full 7-harness ranking table is JS-rendered in static page — rows not extracted in curl text; harness count + protocol quoted, ranking rows = lead.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new (small personal test, size marked). How read: HF API + curl raw HTML. Confidence: medium.
- Source lane file(s): d1-boards.md (blocks: 17)
- How read: HF API + curl raw HTML. Confidence: medium. | Confidence (lane): medium
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Qwen3.6 Harness Leaderboard (HF Space, small) -->

  - URL: https://huggingface.co/spaces/kuepker/qwen36-harness-leaderboard (static index.html via raw)
  - Verbatim: "Seven coding-agent harnesses drive the same Qwen3.6-35B-A3B on one DGX Spark. Each fixes ten hard Python bugs three times" and "Ten tasks is a small set: intervals are about ±20 points, and most harnesses are statistically tied on pass rate." Limitation verbatim: "pi, omp and hermes ran before the thinking pin existed; see each row's settings." Full 7-harness ranking table is JS-rendered in static page — rows not extracted in curl text; harness count + protocol quoted, ranking rows = lead.
  - Status: new (small personal test, size marked). How read: HF API + curl raw HTML. Confidence: medium.



=====

### Red Hat Coding Agent Leaderboard (HF Space)
- Primary URL: https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard
- Other URLs traced to it: https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard/raw/main/results.csv
- Publisher / date (lane line, verbatim): Publisher: Red Hat emerging technologies. Card verbatim: "Compare coding agent models + harnesses" / short_description. Benchmarks in CSV: SWE-Bench Pro -- Ansible (36 rows, 96 tasks), SWE-Bench Verified (30, 500), RH SWE-Bench (26, 357), ITBench AA (13, 40), Shellbench (7, 115), Terminal Bench 2.1 (6, 89), SREGym Lite (3, 17), Terminal Bench 2.0 (2, 89). Harnesses: Claude Code 44, OpenCode 34, Pi 32, OpenClaw 9, Codex 2, Qwen Code 2.
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: Red Hat emerging technologies. Card verbatim: "Compare coding agent models + harnesses" / short_description. Benchmarks in CSV: SWE-Bench Pro -- Ansible (36 rows, 96 tasks), SWE-Bench Verified (30, 500), RH SWE-Bench (26, 357), ITBench AA (13, 40), Shellbench (7, 115), Terminal Bench 2.1 (6, 89), SREGym Lite (3, 17), Terminal Bench 2.0 (2, 89). Harnesses: Claude Code 44, OpenCode 34, Pi 32, OpenClaw 9, Codex 2, Qwen Code 2.
- Tier: B — Tier: A slices exist within B board. Publisher sells a contestant: no (Red Hat models are contestants; board is Red Hat's).
- Publisher sells a contestant (lane line): Tier: A slices exist within B board. Publisher sells a contestant: no (Red Hat models are contestants; board is Red Hat's).
- Status: new | Lane status line: Status: new. How read: HF API + curl raw CSV/README. Confidence: high for CSV fields.
- Source lane file(s): d1-boards.md, d1-boards-b.md (blocks: 16, 60)
- How read: HF API + curl raw CSV/README. Confidence: high for CSV fields. | Confidence (lane): high for CSV fields
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Red Hat Coding Agent Leaderboard (HF Space) -->

  - URL: https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard ; data files via https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard/raw/main/results.csv (123 rows)
  - Publisher: Red Hat emerging technologies. Card verbatim: "Compare coding agent models + harnesses" / short_description. Benchmarks in CSV: SWE-Bench Pro -- Ansible (36 rows, 96 tasks), SWE-Bench Verified (30, 500), RH SWE-Bench (26, 357), ITBench AA (13, 40), Shellbench (7, 115), Terminal Bench 2.1 (6, 89), SREGym Lite (3, 17), Terminal Bench 2.0 (2, 89). Harnesses: Claude Code 44, OpenCode 34, Pi 32, OpenClaw 9, Codex 2, Qwen Code 2.
  - Same-model contrasts (verbatim CSV scores): ITBench AA DeepSeek-V4.1-Flash — OpenCode 0.492, Pi 0.408, Claude Code 0.338 (40 tasks); Terminal Bench 2.1 DeepSeek-V4.1-Flash — OpenCode 0.8539325842696629, Claude Code 0.8202247191011236, Pi 0.7752808988764045; RH SWE-Bench DeepSeek-V4.1-Flash — Pi 0.967, OpenCode 0.947, Claude Code 0.941. Quote fractions as in CSV; percentages are my arithmetic if converted.
  - Status: new. How read: HF API + curl raw CSV/README. Confidence: high for CSV fields.

  <!-- d1-boards-b.md :: Red Hat Coding Agent Leaderboard — harness comparison confirmed (update to D1 entry) -->

  - URL (primary): https://huggingface.co/spaces/red-hat-emerging-technologies/coding-agent-leaderboard
  - Update: HF Space API siblings list per-model result files for three harnesses, e.g. "results/itbench-aa-deepseek-v4-1-flash-claude-code.json", "results/itbench-aa-deepseek-v4-1-flash-opencode.json", "results/itbench-aa-deepseek-v4-1-flash-pi.json", "results/rh-swe-bench-deepseek-v4-1-flash-claude-code.json" / "-opencode.json" / "-pi.json" — same-model harness slices exist in the underlying results even where the Space UI presents model+harness jointly. Space lastModified 2026-12-14 per API.
  - Tier: A slices exist within B board. Publisher sells a contestant: no (Red Hat models are contestants; board is Red Hat's).
  - Status: update to known (D1 entry). How read: HF API siblings. Confidence: medium (filenames verbatim; scores are in D1 results.csv reading).



=====

### Sigmabench (real-world codebase benchmark/leaderboard)
- Primary URL: https://sigmabench.com/
- Other URLs traced to it: https://sigmabench.com/methodology/
- Publisher / date (lane line, verbatim): Publisher: Sigmabench. Methodology v1 frozen Dec 2025 (verbatim: "This page documents the Sigmabench methodology v1 , frozen as of December 2025"). Homepage verbatim: "On production codebases, Sigmabench shows agent performance varies 30-60%, meaning there is no universal \"best agent\", only the best for your codebase."
- Harnesses / models (lane line): Harnesses/models: full agent+model pairings as delivered. Homepage insights verbatim: "OpenCode + Kimi K2.5", "OpenCode vs Codex CLI (5.1 Codex Mini + 5.2 Codex)", "OpenCode vs Gemini CLI on Gemini 3 (Flash + Pro)", "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench". Same-model? Partially (OpenCode vs Codex/Gemini posts), board overall is pairs — Tier B (with some Tier-A slices).
- Task set / size / metric (lane line): Task set/size/metric: verbatim methodology: dataset "comprising 60 repositories", "yielding a uniform distribution across commit sizes for a total of 900 commits", languages Python/Java/Go/JavaScript/TypeScript, sizes Small 10-50k / Medium 50-250k / Large >250k LOC. Metrics: accuracy, consistency ("degree to which an agent remains useful when it fails"), speed. Public leaderboard rows are gated behind "View Sample Report"/"Book Benchmark Call" in curl text — exact current top row not retrieved.
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines quoted (built-in browser capture adv-04.txt): "On production codebases, Sigmabench shows agent performance varies 30-60%"; "Cursor CLI Composer-1 Accuracy: 39.1% Consistency: 50.9% Speed: 39.5% 42.9%" (top Sigmascore row as ordered in capture); "Codex CLI GPT-5.3 Codex Accuracy: 46.7% Consistency: 63.5% Speed: 22.8% 40.7%"; insight line: "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench" (21st January 2026).
- Tier: B — Harnesses/models: full agent+model pairings as delivered. Homepage insights verbatim: "OpenCode + Kimi K2.5", "OpenCode vs Codex CLI (5.1 Codex Mini + 5.2 Codex)", "OpenCode vs Gemini CLI on Gemini 3 (Flash + Pro)", "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench". Same-model? Partially (OpenCode vs Codex/Gemini posts), board overall is pairs — Tier B (with some Tier-A slices).
- Publisher sells a contestant (lane line): Tier: B. Publisher sells a contestant: no (sells benchmarking service).
- Status: new | Lane status line: Status: new (ADVISOR lead). How read: curl raw HTML homepage+methodology. Confidence: medium (method/size high; live ranking low).
- Source lane file(s): d1-boards-b.md, d5-social-b.md (blocks: 37, 405)
- How read: curl raw HTML homepage+methodology. Confidence: medium (method/size high; live ranking low). | Confidence (lane): medium (method/size high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Sigmabench (real-world codebase benchmark/leaderboard) -->

  - URL (primary): https://sigmabench.com/ ; methodology https://sigmabench.com/methodology/
  - Publisher: Sigmabench. Methodology v1 frozen Dec 2025 (verbatim: "This page documents the Sigmabench methodology v1 , frozen as of December 2025"). Homepage verbatim: "On production codebases, Sigmabench shows agent performance varies 30-60%, meaning there is no universal \"best agent\", only the best for your codebase."
  - Harnesses/models: full agent+model pairings as delivered. Homepage insights verbatim: "OpenCode + Kimi K2.5", "OpenCode vs Codex CLI (5.1 Codex Mini + 5.2 Codex)", "OpenCode vs Gemini CLI on Gemini 3 (Flash + Pro)", "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench". Same-model? Partially (OpenCode vs Codex/Gemini posts), board overall is pairs — Tier B (with some Tier-A slices).
  - Task set/size/metric: verbatim methodology: dataset "comprising 60 repositories", "yielding a uniform distribution across commit sizes for a total of 900 commits", languages Python/Java/Go/JavaScript/TypeScript, sizes Small 10-50k / Medium 50-250k / Large >250k LOC. Metrics: accuracy, consistency ("degree to which an agent remains useful when it fails"), speed. Public leaderboard rows are gated behind "View Sample Report"/"Book Benchmark Call" in curl text — exact current top row not retrieved.
  - Tier: B. Publisher sells a contestant: no (sells benchmarking service).
  - Status: new (ADVISOR lead). How read: curl raw HTML homepage+methodology. Confidence: medium (method/size high; live ranking low).

  <!-- d5-social-b.md :: Sigmabench — production-codebase agent leaderboard in built-in browser capture adv-04 -->


  - URL (primary source): https://sigmabench.com/ . Discovery: built-in browser capture captures/adv-04.txt. No social post with numbers found in this lane (Bluesky q="SigmaBench" n=0; Lemmy q="SigmaBench" n=0; HN Algolia "SigmaBench" hits are unrelated milling equipment).
  - Publisher / who ran it; date: Sigmabench (© Sigmabench 2026). Insights dated Jan 2026 in capture. Capture read 2026-12-23.
  - Harnesses compared and models used; same-model comparison? **No** (agent+model rows; a few same-model cross-harness cells exist, e.g. GPT-5.2-Codex in Codex CLI 45.9% accuracy vs OpenCode 43.3%). Harness×model rows in capture include Cursor CLI (Composer-1/-1.5/2, Grok Code Fast 1), Codex CLI (GPT-5.1/5.2/5.3-Codex, GPT-5.4, GPT-5.4 Mini), OpenCode (Gemini 3 Flash/Pro Preview, Kimi K2.5, GPT-5.2 Codex, MiniMax M2.5), Gemini CLI, Claude Code (Opus 4.5/4.6, Sonnet 4.6, Haiku 4.5), Warp/Amp/Mistral Vibe listed as "Request".
  - Task set and size; metric: Sigmabench dataset on production codebases (own-codebase rerun offered). Task/run counts not in capture extract. Metrics: Sigmascore, Accuracy %, Consistency %, Speed %.
  - Headline result, raw source lines quoted (built-in browser capture adv-04.txt): "On production codebases, Sigmabench shows agent performance varies 30-60%"; "Cursor CLI Composer-1 Accuracy: 39.1% Consistency: 50.9% Speed: 39.5% 42.9%" (top Sigmascore row as ordered in capture); "Codex CLI GPT-5.3 Codex Accuracy: 46.7% Consistency: 63.5% Speed: 22.8% 40.7%"; insight line: "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench" (21st January 2026).
  - Tier: B.
  - Publisher sells a contestant: no (sells benchmarking service; ranked agents are third-party).
  - Status: **new to D5** (D1/D2 lanes mention it; absent from d5-social.md). How read: built-in browser capture adv-04.txt. Confidence: high for quoted rows; low for task size (absent).



=====

### SkillsBench Agent Leaderboard
- Primary URL: https://skillsbench.ai/leaderboard
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: SkillsBench. Verbatim: "Resolution rates for 27 model–harness configurations ( 24 paired with and without Skills , plus 3 with-Skills-only results ) on the 87 -task SkillsBench suite ( 3 trials per task; paired runs use max reasoning effort)." and "OpenHands is the default baseline harness; configs run under another harness are labelled with it."
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: SkillsBench. Verbatim: "Resolution rates for 27 model–harness configurations ( 24 paired with and without Skills , plus 3 with-Skills-only results ) on the 87 -task SkillsBench suite ( 3 trials per task; paired runs use max reasoning effort)." and "OpenHands is the default baseline harness; configs run under another harness are labelled with it."
  - Additional quoted line: Harnesses in board: OpenHands (default), Codex, Claude Code, Gemini CLI, Kilo Code. Top rows verbatim: "1 Ling Ling 3.1 Flash 1019 Kilo Code ... — 73.0 %", "2 Hunyuan HY4 Claude Code ... — 70.5 %", "3 OpenAI GPT-5.5 OpenHands ... 51.5% 67.3 % + 15.8", "4 OpenAI GPT-5.5 Codex ... 46.8% 66.5 % + 19.7", "5 Claude Opus 4.7 Claude Code ... 43.0% 61.2 % + 18.2", "6 Gemini Gemini 3.1 Pro Gemini CLI ... 36.0% 60.8 % + 24.8". Same-model harness contrast present (GPT-5.5 OpenHands vs Codex; Gemini 3.1 Pro Gemini CLI vs OpenHands row 14).
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 14)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: SkillsBench Agent Leaderboard -->

  - URL: https://skillsbench.ai/leaderboard
  - Publisher: SkillsBench. Verbatim: "Resolution rates for 27 model–harness configurations ( 24 paired with and without Skills , plus 3 with-Skills-only results ) on the 87 -task SkillsBench suite ( 3 trials per task; paired runs use max reasoning effort)." and "OpenHands is the default baseline harness; configs run under another harness are labelled with it."
  - Harnesses in board: OpenHands (default), Codex, Claude Code, Gemini CLI, Kilo Code. Top rows verbatim: "1 Ling Ling 3.1 Flash 1019 Kilo Code ... — 73.0 %", "2 Hunyuan HY4 Claude Code ... — 70.5 %", "3 OpenAI GPT-5.5 OpenHands ... 51.5% 67.3 % + 15.8", "4 OpenAI GPT-5.5 Codex ... 46.8% 66.5 % + 19.7", "5 Claude Opus 4.7 Claude Code ... 43.0% 61.2 % + 18.2", "6 Gemini Gemini 3.1 Pro Gemini CLI ... 36.0% 60.8 % + 24.8". Same-model harness contrast present (GPT-5.5 OpenHands vs Codex; Gemini 3.1 Pro Gemini CLI vs OpenHands row 14).
  - Status: new. How read: curl raw HTML. Confidence: high.



=====

### Stet coding-agent leaderboard (stet.sh)
- Primary URL: https://www.stet.sh/leaderboard
- Other URLs traced to it: https://www.stet.sh/, https://www.reddit.com/r/ClaudeCode/comments/1t0xrad/gpt55_vs_gpt54_vs_opus_47_on_56_real_coding_tasks/
- Publisher / date (lane line, verbatim): Publisher: Stet. Verbatim: "Stet turns your merged PRs into a living benchmark for coding agents. Compare models, cost and code quality before rollout." and "Compare models, reasoning settings and harnesses on the same tasks."
- Harnesses / models (lane line): Harnesses (setups = harness·model·effort), verbatim examples: "SWE-2 max devin · max reasoning", "Opus 5 medium claude-code · medium reasoning", "Muse Wonder Full low muse · low reasoning", "GPT 6.1 Sol medium codex · medium reasoning". Same-model across harnesses? Board is setups; some model families repeat across efforts, not a clean same-model matrix.
- Task set / size / metric (lane line): Task set/size/metric: verbatim "A directional read from 24 merged changes in Stet's own repo", "24 tasks" (10 fixes 14 features on how-it-works page). Metric: "Stet score is a setup's average chance, out of 100, of beating another setup on the same task"; solved = tests passed or fix matched merged change; plus cost/time per task. Headline verbatim: "1 directional SWE-2 max devin · max reasoning Best buy Rank 1. Stet score 61.9 ... Solved 16 of 24 ... $2.76 a task", "2 directional Opus 5 medium claude-code · medium reasoning ... Stet score 60.6 ... Solved 15 of 24".
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines quoted: "Each model ran in its native agent harness at default settings: Anthropic models in Claude Code, OpenAI models in OpenAI Codex CLI."; "GPT-5.5 is the quality leader. It passes the most tests, matches the human patch most often, and clears the reviewer about three times as often as Opus."; "On Zod, GPT-5.5 and Opus tie on tests. GPT-5.5 wins on reviewer judgment. Opus wins on diff size." Full scorecard tables were beyond the mirror extract retrieved; no per-model counts are recorded here beyond these quoted lines.
- Tier: B — Tier: B (with Tier-C flavour: tasks are own merged PRs, but runs are controlled replays). Publisher sells a contestant: no (Stet is the benchmark tool; SWE-2/Devin is a contestant).
- Publisher sells a contestant (lane line): Tier: B (with Tier-C flavour: tasks are own merged PRs, but runs are controlled replays). Publisher sells a contestant: no (Stet is the benchmark tool; SWE-2/Devin is a contestant).
- Status: new | Lane status line: Status: new (ADVISOR lead, harness comparison now confirmed). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards-b.md, d5-social.md (blocks: 41, 374)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Stet coding-agent leaderboard (stet.sh) -->

  - URL (primary): https://www.stet.sh/leaderboard ; how-it-works https://www.stet.sh/
  - Publisher: Stet. Verbatim: "Stet turns your merged PRs into a living benchmark for coding agents. Compare models, cost and code quality before rollout." and "Compare models, reasoning settings and harnesses on the same tasks."
  - Harnesses (setups = harness·model·effort), verbatim examples: "SWE-2 max devin · max reasoning", "Opus 5 medium claude-code · medium reasoning", "Muse Wonder Full low muse · low reasoning", "GPT 6.1 Sol medium codex · medium reasoning". Same-model across harnesses? Board is setups; some model families repeat across efforts, not a clean same-model matrix.
  - Task set/size/metric: verbatim "A directional read from 24 merged changes in Stet's own repo", "24 tasks" (10 fixes 14 features on how-it-works page). Metric: "Stet score is a setup's average chance, out of 100, of beating another setup on the same task"; solved = tests passed or fix matched merged change; plus cost/time per task. Headline verbatim: "1 directional SWE-2 max devin · max reasoning Best buy Rank 1. Stet score 61.9 ... Solved 16 of 24 ... $2.76 a task", "2 directional Opus 5 medium claude-code · medium reasoning ... Stet score 60.6 ... Solved 15 of 24".
  - Tier: B (with Tier-C flavour: tasks are own merged PRs, but runs are controlled replays). Publisher sells a contestant: no (Stet is the benchmark tool; SWE-2/Devin is a contestant).
  - Status: new (ADVISOR lead, harness comparison now confirmed). How read: curl raw HTML. Confidence: high.

  <!-- d5-social.md :: Stet 56-task real-repo comparison: GPT-5.5 / GPT-5.4 vs Opus 4.7 in native harnesses (Reddit, via Lemmy mirror) -->


  - URL (primary source): the Reddit post itself. Post: https://www.reddit.com/r/ClaudeCode/comments/1t0xrad/gpt55_vs_gpt54_vs_opus_47_on_56_real_coding_tasks/ (2026-05-01), via Lemmy post 46305914. Author's framework: Stet.
  - Publisher / who ran it; date: Reddit author (builds Stet), 2026-05-01.
  - Harnesses compared and models used; same-model comparison? **No — native-harness pairing.** Each model in its native harness: OpenAI models in Codex CLI, Anthropic models in Claude Code, default settings. Models: GPT-5.5, GPT-5.4, Opus 4.7.
  - Task set and size; metric: 56 real coding tasks (27 from Zod, 29 from graphql-go-tools). Metric: tests passed, behavioral equivalence to the human patch, code-review acceptability, footprint risk, craft/discipline rubrics, tokens, wall-clock.
  - Headline result, raw source lines quoted: "Each model ran in its native agent harness at default settings: Anthropic models in Claude Code, OpenAI models in OpenAI Codex CLI."; "GPT-5.5 is the quality leader. It passes the most tests, matches the human patch most often, and clears the reviewer about three times as often as Opus."; "On Zod, GPT-5.5 and Opus tie on tests. GPT-5.5 wins on reviewer judgment. Opus wins on diff size." Full scorecard tables were beyond the mirror extract retrieved; no per-model counts are recorded here beyond these quoted lines.
  - Status: **new**; how read: Lemmy API full post body. Confidence: **medium** (headline claims quoted; numeric scorecard not extracted).



=====

### SWE-Agent-Arena / SE Arena (HF Space)
- Primary URL: https://huggingface.co/spaces/SWE-Arena/SWE-Agent-Arena
- Other URLs traced to it: https://github.com/Software-Engineering-Arena/SWE-Agent-Arena, https://swe-arena-swe-agent-arena.hf.space/, https://swe-arena-swe-agent-arena.hf.space/api/leaderboard
- Publisher / date (lane line, verbatim): Publisher: SE Arena authors (Zhao 2025, FORGE). Verbatim: "An open-source platform for evaluating CLI coding agents on real software engineering tasks. Two anonymous agents tackle the same task in isolated environments — you compare their output and git diffs, then vote." and "Blind pairwise comparison with live-streaming output and side-by-side git diffs". Leaderboard metrics claimed: "Elo, Bradley-Terry MLE, PageRank, CEI (conversation efficiency), MCS (consistency), and Newman modularity".
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: SE Arena authors (Zhao 2025, FORGE). Verbatim: "An open-source platform for evaluating CLI coding agents on real software engineering tasks. Two anonymous agents tackle the same task in isolated environments — you compare their output and git diffs, then vote." and "Blind pairwise comparison with live-streaming output and side-by-side git diffs". Leaderboard metrics claimed: "Elo, Bradley-Terry MLE, PageRank, CEI (conversation efficiency), MCS (consistency), and Newman modularity".
- Tier: B — Tier: A by design (same scaffold/env, different CLI agent; models are each CLI's own — confounded in practice, mark A/B scope unclear). Publisher sells a contestant: no.
- Publisher sells a contestant (lane line): Tier: A by design (same scaffold/env, different CLI agent; models are each CLI's own — confounded in practice, mark A/B scope unclear). Publisher sells a contestant: no.
- Status: new | Lane status line: Status: new. How read: HF API + curl raw README. Confidence: medium (platform), low (current standings).
- Source lane file(s): d1-boards.md, d1-boards-b.md (blocks: 19, 50)
- How read: HF API + curl raw README. Confidence: medium (platform), low (current standings). | Confidence (lane): medium (platform), low (current standings)
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: SWE-Agent-Arena / SE Arena (HF Space) -->

  - URL: https://huggingface.co/spaces/SWE-Arena/SWE-Agent-Arena ; code https://github.com/Software-Engineering-Arena/SWE-Agent-Arena (per README)
  - Publisher: SE Arena authors (Zhao 2025, FORGE). Verbatim: "An open-source platform for evaluating CLI coding agents on real software engineering tasks. Two anonymous agents tackle the same task in isolated environments — you compare their output and git diffs, then vote." and "Blind pairwise comparison with live-streaming output and side-by-side git diffs". Leaderboard metrics claimed: "Elo, Bradley-Terry MLE, PageRank, CEI (conversation efficiency), MCS (consistency), and Newman modularity".
  - Agent roster / live Elo values NOT in README/raw (app requires interaction) — record as arena platform lead with exact unread state; do not invent roster.
  - Status: new. How read: HF API + curl raw README. Confidence: medium (platform), low (current standings).

  <!-- d1-boards-b.md :: SWE-Agent-Arena / SE Arena (HF Space) — live Elo rows retrieved via API -->

  - URL (primary): https://swe-arena-swe-agent-arena.hf.space/ ; leaderboard API https://swe-arena-swe-agent-arena.hf.space/api/leaderboard ; config /api/config returned `{"agentTimeoutMin":10,"agentCount":4,...}`
  - Publisher: SE Arena authors (Zhao 2025, FORGE). Verbatim page: "SWE-Agent-Arena pits coding agents pairwise in blind agentic coding battles. Two anonymous agents tackle the same task in identical sandboxed environments. Community votes determine the rankings." and "Blind pairwise agentic coding battles — same scaffold, different CLI agent".
  - Live rows verbatim (API JSON): Rank1 Claude Code (Anthropic) Elo 1034.53 Win Rate 0.67; Rank2 Gemini CLI 1018.07 Win Rate 1; Rank3 Qwen Code 1016 Win Rate 1; Rank4 Cursor 1015.26 Win Rate 1; Rank5 OpenAI Codex 1009.15 Win Rate 0.6; Rank6 Grok CLI 969.47; Rank7 MiniMax CLI 968.79; Rank8 Kimi Code 968.74. Note win rates of 1 with mid Elo indicate very few battles — do not treat as mature standings.
  - Tier: A by design (same scaffold/env, different CLI agent; models are each CLI's own — confounded in practice, mark A/B scope unclear). Publisher sells a contestant: no.
  - Status: update to known-in-D1 (D1 had platform description but "live standings JS-rendered"; API rows above are new). How read: curl raw HTML + /api/leaderboard JSON + app.js from HF Space repo. Confidence: medium (rows verbatim; battle counts not in API response).



=====

### SWE-bench leaderboards (swebench.com)
- Primary URL: https://www.swebench.com/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: SWE-bench team (Princeton/Stanford; footer "© 2026 SWE-bench Team"). Board names in JSON: Multilingual, Test (full), Verified, Lite, Multimodal. There is NO separate "bash-only" board page — bash-only is a Verified view: verbatim "we evaluate all LMs using mini-SWE-agent in a minimal bash environment. No tools, no special scaffold structure; just a simple ReAct agent loop." and "On the leaderboard, use the Agent dropdown to select between the mini-SWE-agent results and the full leaderboard with all agents."
- Harnesses / models (lane line): Agents: RAG baseline 6, Amazon Q Developer Agent 4, SWE-agent 4, SWE-agent 1.0 1, Sonar Foundation Agent 1, Salesforce AI Research SAGE 1, Atlassian Rovo Dev 1, OpenHands 1, AutoCodeRover 1, AutoCodeRover-v2.0 1, Honeycomb 1, Factory Code Droid 1, AppMap Navie 1.
- Task set / size / metric (lane line): Task sets (verbatim): Verified "A human-validated subset of 500 SWE-bench instances"; Lite "300 tasks" / "SWE-bench Lite provides a smaller, carefully selected subset of 300 tasks"; Multilingual "300 curated SWE-bench style tasks from 42 repositories representing 9 programming languages"; Multimodal v2 "V2 retains 480 tasks selected for reproducible evaluation" (Sep 1, 2026); original "We collect 2,294 task instances". Metric: resolved % (+ instance_cost where present).
- Headline result (raw quoted line(s) from lane file): Top full-board: `"resolved": 79.2` Sonar Foundation Agent + Claude 4.5 Opus (2025-12-05) and live-SWE-agent + Claude 4.5 Opus medium 79.2 (2025-12-15) [values from JSON fields]; TRAE + Doubao-Seed-Code 78.8. Top bash-only (mini-SWE-agent): Claude 4.5 Opus (high) 76.8, mini-swe-agent_version 2.0.0, 2026-02-17; Gemini 3 Flash (high) 75.8; MiniMax M2.5 (high) 75.8.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: new (known report only noted absence of Pi/OMP on Verified/Multilingual/experiments). How read: curl raw HTML, parsed embedded JSON. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 1)
- How read: curl raw HTML, parsed embedded JSON. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: SWE-bench leaderboards (swebench.com) -->

  - URL (primary): https://www.swebench.com/ (all boards embedded JSON `leaderboard-data` in homepage HTML); subpages /verified.html /lite.html /multilingual.html /multimodal.html /original.html
  - Publisher: SWE-bench team (Princeton/Stanford; footer "© 2026 SWE-bench Team"). Board names in JSON: Multilingual, Test (full), Verified, Lite, Multimodal. There is NO separate "bash-only" board page — bash-only is a Verified view: verbatim "we evaluate all LMs using mini-SWE-agent in a minimal bash environment. No tools, no special scaffold structure; just a simple ReAct agent loop." and "On the leaderboard, use the Agent dropdown to select between the mini-SWE-agent results and the full leaderboard with all agents."
  - Status: new (known report only noted absence of Pi/OMP on Verified/Multilingual/experiments). How read: curl raw HTML, parsed embedded JSON. Confidence: high.
  - Task sets (verbatim): Verified "A human-validated subset of 500 SWE-bench instances"; Lite "300 tasks" / "SWE-bench Lite provides a smaller, carefully selected subset of 300 tasks"; Multilingual "300 curated SWE-bench style tasks from 42 repositories representing 9 programming languages"; Multimodal v2 "V2 retains 480 tasks selected for reproducible evaluation" (Sep 1, 2026); original "We collect 2,294 task instances". Metric: resolved % (+ instance_cost where present).

  #### SWE-bench Verified — 180 visible rows (warning-filtered), 77 agent labels (full list in work/D1/swe-all-boards.json)
  - Largest agents: mini-SWE-agent 47, OpenHands 9, SWE-agent 8, EPAM AI/Run Developer Agent 6, RAG baseline 6, Tools 5, Amazon Q Developer Agent 4, nFactorial 4, Lingma Agent 4, TRAE 3, devlo 3, Solver 3, Sonar Foundation Agent 2, live-SWE-agent 2, Warp 2, Refact.ai Agent 2, Salesforce AI Research SAGE 2, Nemotron-CORTEXA 2, Undisclosed 2, EntroPO + R2E 2, Emergent E1 2, Gru 2, Agentless-1.5 2, Skywork-SWE-32B 2, SWE-Fixer 2, plus 1-row agents incl. Atlassian Rovo Dev, Augment Agent v0/v1, AutoCodeRover/v2.0/v2.1, Bytedance MarsCode Agent, CodeStory Midwit Agent, Composio SWE-Kit/SWEkit, DeepSWE-Preview, Factory Code Droid, Google Jules, Honeycomb, JoyCode, MASAI, Moatless Tools, Qodo Command, Skywork-SWE-32B, Zencoder, AppMap Navie/v2, Agentless Lite/Mini, PatchPilot/v1.1, Prometheus-v1.2/v1.2.1, ACoder, Artemis Agent v1/v2, Bloop, Bracket.sh, CodeShellAgent, CodeSweep - SWE-agent, Engine Labs, FrogBoss-32B-2510, FrogMini-14B-2510, Harness AI, Learn-by-interact, Lingxi v1.5 / Lingxi-v1.5, MCTS-Refine-7B, Nebius AI, R2E-Gym, SWE-Exp, SWE-Rizzo, W&B Programmer O1 crosscheck5, Blackbox AI Agent, Aime-coder v1, Amazon Nova Premier 1.0, ugaiforge.
  - No row with agent label Claude Code / Codex CLI / Cursor / Copilot / Devin / Cline / Goose / OpenCode / Aider on Verified (search of agent+name: only model-name hits "GPT 5.2 Codex" / "GPT 5.1 Codex (medium)" under mini-SWE-agent). Same-model? No — arbitrary systems, different models; bash-only mini-SWE-agent view IS same-harness across models (47 rows).
  - Top full-board: `"resolved": 79.2` Sonar Foundation Agent + Claude 4.5 Opus (2025-12-05) and live-SWE-agent + Claude 4.5 Opus medium 79.2 (2025-12-15) [values from JSON fields]; TRAE + Doubao-Seed-Code 78.8. Top bash-only (mini-SWE-agent): Claude 4.5 Opus (high) 76.8, mini-swe-agent_version 2.0.0, 2026-02-17; Gemini 3 Flash (high) 75.8; MiniMax M2.5 (high) 75.8.

  #### SWE-bench Test (full) — 24 rows, 13 agents
  - Agents: RAG baseline 6, Amazon Q Developer Agent 4, SWE-agent 4, SWE-agent 1.0 1, Sonar Foundation Agent 1, Salesforce AI Research SAGE 1, Atlassian Rovo Dev 1, OpenHands 1, AutoCodeRover 1, AutoCodeRover-v2.0 1, Honeycomb 1, Factory Code Droid 1, AppMap Navie 1.
  - Top: Sonar Foundation Agent + Claude 4.5 Opus 52.62 (2025-12-19).

  #### SWE-bench Lite — 84 rows, 58 agents
  - Agents incl. SWE-agent 6, RAG baseline 6, Moatless Tools 5, KGCompass 3, OpenHands 2, Agentless-1.5 2, AutoCodeRover 2, Amazon Q Developer Agent 2, Bytedance MarsCode Agent 2, SWE-Fixer 2, Refact.ai Agent 1, Aider 1 (only named CLI harness of lane list on Lite), Factory Code Droid 1, plus KGCompass/ExpeRepair-v1.0/Isoform/EntroPO+R2E/Gru etc. (full in JSON).
  - Top: ExpeRepair-v1.0 + Claude 4 Sonnet 60.33 (2025-06-25); Refact.ai Agent 60.0.

  #### SWE-bench Multilingual — 13 rows, 1 agent (mini-SWE-agent only; NOT a multi-harness board currently)
  - Verbatim headline in page text: "Using the SWE-agent framework, Claude 3.7 Sonnet achieves a 43% resolution rate on SWE-bench Multilingual , compared to 63% on SWE-bench Verified" (blog-era figure; current board top differs). Current top: Gemini 3 Flash 72.7 (2026-02-13, agent mini-SWE-agent, instance_cost 0.3518); Claude 4.6 Opus 72.0.

  #### SWE-bench Multimodal — 22 rows, 12 agents
  - Agents: GUIRepair 4, OpenHands-Versa 2, Zencoder 2, SWE-agent Multimodal 2, SWE-agent 2, SWE-agent JavaScript 2, Agentless 2, RAG 2, Codefuse_Pycfuse_SVR 1, Refact.ai Agent 1, Globant Code Fixer Agent 1, Agentless Lite 1.
  - Top: GUIRepair + o3 35.98; Codefuse_Pycfuse_SVR 35.98.



=====

### SWE-Lancer (+ community leaderboard)
- Primary URL: https://github.com/openai/SWELancer-Benchmark
- Other URLs traced to it: https://openai.com/index/swe-lancer/, https://swelancer.github.io/leaderboard/, https://raw.githubusercontent.com/swelancer/leaderboard/main/data/results.csv
- Publisher / date (lane line, verbatim): Publisher: OpenAI (paper); community leaderboard repo swelancer/leaderboard. Verbatim: "We introduce SWE-Lancer, a benchmark of over 1,400 freelance software engineering tasks from Upwork, valued at $1 million USD total in real-world payouts."
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: OpenAI (paper); community leaderboard repo swelancer/leaderboard. Verbatim: "We introduce SWE-Lancer, a benchmark of over 1,400 freelance software engineering tasks from Upwork, valued at $1 million USD total in real-world payouts."
  - Additional quoted line: Agent column? NO — rows are models (patch submissions). Community board verbatim: "Rank Model Earned Accuracy Submitter Date 1 o1 $45,625 28.4% OpenAI 2025-07-17 2 4o $11,500 8.1% OpenAI 2025-07-17" and "the leaderboard only contains tasks from the 198 diamond offline subset." CSV verbatim rows: "o1,45625,0.28426,OpenAI,2025-07-17", "4o,11500,0.08081,OpenAI,2025-07-17".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new (models-only trace; include because brief named it). How read: curl raw HTML/CSV + gh. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 9)
- How read: curl raw HTML/CSV + gh. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: SWE-Lancer (+ community leaderboard) -->

  - URL (primary): https://openai.com/index/swe-lancer/ (Feb 18, 2025); code https://github.com/openai/SWELancer-Benchmark (archived per gh); community board https://swelancer.github.io/leaderboard/ ; data https://raw.githubusercontent.com/swelancer/leaderboard/main/data/results.csv
  - Publisher: OpenAI (paper); community leaderboard repo swelancer/leaderboard. Verbatim: "We introduce SWE-Lancer, a benchmark of over 1,400 freelance software engineering tasks from Upwork, valued at $1 million USD total in real-world payouts."
  - Agent column? NO — rows are models (patch submissions). Community board verbatim: "Rank Model Earned Accuracy Submitter Date 1 o1 $45,625 28.4% OpenAI 2025-07-17 2 4o $11,500 8.1% OpenAI 2025-07-17" and "the leaderboard only contains tasks from the 198 diamond offline subset." CSV verbatim rows: "o1,45625,0.28426,OpenAI,2025-07-17", "4o,11500,0.08081,OpenAI,2025-07-17".
  - Status: new (models-only trace; include because brief named it). How read: curl raw HTML/CSV + gh. Confidence: high.



=====

### SWE-PolyBench (Amazon Science)
- Primary URL: https://github.com/amazon-science/SWE-PolyBench
- Other URLs traced to it: https://amazon-science.github.io/SWE-PolyBench/
- Publisher / date (lane line, verbatim): Publisher: Amazon Science. Verbatim: "It contains 2110 curated issues in four languages (Java, JavaScript, TypeScript, and Python). In addition, it contains a stratified subset of 500 issues (SWE-PolyBench500) and a Verified subset of 382 issues".
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: Amazon Science. Verbatim: "It contains 2110 curated issues in four languages (Java, JavaScript, TypeScript, and Python). In addition, it contains a stratified subset of 500 issues (SWE-PolyBench500) and a Verified subset of 382 issues".
  - Additional quoted line: Agent column? YES — submissions are (agent × model): Full board rows include "Aider-PB (Sonnet 3.5) 14.08", "Agentless-PB (Sonnet 3.5) 7.82", "Aider-PB (Llama3.3 70B) 6.02", "SWE-agent-PB (Sonnet 3.5) 10.19", "Amazon Q Developer Agent (v20250402) 22.61" (overall resolve %), plus "iSWE-Agent" 2026-02-06 with Java 33.33 (partial). PB500 board: Aider-PB (Sonnet 3.5) 16.4 top among shown. Metric lines in site text are unlabeled columns in curl text extraction — quote overall only where header order is clear ("Model Overall Java Python JavaScript TypeScript" then row values); per-language values follow same order in extraction.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: new. How read: curl raw HTML + gh README. Confidence: high for agent×model rows/dates; medium for column mapping.
- Source lane file(s): d1-boards.md (blocks: 7)
- How read: curl raw HTML + gh README. Confidence: high for agent×model rows/dates; medium for column mapping. | Confidence (lane): high for agent×model rows/dates
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: SWE-PolyBench (Amazon Science) -->

  - URL: https://github.com/amazon-science/SWE-PolyBench ; site https://amazon-science.github.io/SWE-PolyBench/
  - Publisher: Amazon Science. Verbatim: "It contains 2110 curated issues in four languages (Java, JavaScript, TypeScript, and Python). In addition, it contains a stratified subset of 500 issues (SWE-PolyBench500) and a Verified subset of 382 issues".
  - Agent column? YES — submissions are (agent × model): Full board rows include "Aider-PB (Sonnet 3.5) 14.08", "Agentless-PB (Sonnet 3.5) 7.82", "Aider-PB (Llama3.3 70B) 6.02", "SWE-agent-PB (Sonnet 3.5) 10.19", "Amazon Q Developer Agent (v20250402) 22.61" (overall resolve %), plus "iSWE-Agent" 2026-02-06 with Java 33.33 (partial). PB500 board: Aider-PB (Sonnet 3.5) 16.4 top among shown. Metric lines in site text are unlabeled columns in curl text extraction — quote overall only where header order is clear ("Model Overall Java Python JavaScript TypeScript" then row values); per-language values follow same order in extraction.
  - Same-model? Partially: Sonnet 3.5 appears under Aider, Agentless, SWE-agent (same-model harness contrast available from rows above).
  - Status: new. How read: curl raw HTML + gh README. Confidence: high for agent×model rows/dates; medium for column mapping.



=====

### SWE-rebench v2 (final update)
- Primary URL: https://swe-rebench.com/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: SWE-rebench team. Verbatim: "This is the final SWE-rebench leaderboard update" / "As 2026 comes to a close, we are publishing what we expect to be the final SWE-rebench leaderboard update". News: "[2026-12-15]: Added 100 tasks from July-October 2026 and new models to the leaderboard: Gemini 4 Neon, GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, Fable 5.2, Opus 5.5, DeepSeek-V4.1 Flash, GLM-5.4, Kimi K3.1 Pro and Qwen4-35B-A3B. Each model was run 3 times."
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): Task set: "All 100 problems from 91 repositories selected within the current time window." (time window 01/07/2026–01/11/2026 in page). Metric: Resolved Rate (%) / Pass@3 / Cost per Problem / Tokens per Problem.
- Headline result (raw quoted line(s) from lane file): Top current: "1 Gemini Gemini 4 Neon [high] Model 82.7% ± 0.33% 87.0% $3.93 10,893,491 94.9% cached"; "2 OpenAI GPT-6.3 Astra [high] Model 79.3% ± 0.88% 83.0% $1.87".
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: update to known (known report listed SWE-rebench as no-Pi/OMP board; final-update status + current top rows + agent-row N/A state are new). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards.md (blocks: 8)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: SWE-rebench v2 (final update) -->

  - URL: https://swe-rebench.com/
  - Publisher: SWE-rebench team. Verbatim: "This is the final SWE-rebench leaderboard update" / "As 2026 comes to a close, we are publishing what we expect to be the final SWE-rebench leaderboard update". News: "[2026-12-15]: Added 100 tasks from July-October 2026 and new models to the leaderboard: Gemini 4 Neon, GPT-6.3 Astra, GPT-6.2 Astra, GPT-6.2 Sol, Fable 5.2, Opus 5.5, DeepSeek-V4.1 Flash, GLM-5.4, Kimi K3.1 Pro and Qwen4-35B-A3B. Each model was run 3 times."
  - Task set: "All 100 problems from 91 repositories selected within the current time window." (time window 01/07/2026–01/11/2026 in page). Metric: Resolved Rate (%) / Pass@3 / Cost per Problem / Tokens per Problem.
  - Agent column? Mostly MODELS in one reference harness; two agent rows present with N/A in current window: "11 Anthropic Claude Code Agent" and "21 OpenAI Codex Agent", "22 Cursor Cursor Agent", "87 Junie Junie Agent" — all show "N/A" resolved rates in current window (verbatim). Historical notes: "[2026-04-19]: Re-run the Junie with Claude Opus 4.6 as the primary model."; "[2026-03-09]: Added reference evaluation for Junie CLI (highlighted in orange)."; "Added reference evaluation for Claude Code (highlighted in orange)." (2025-12-17 note truncated in extraction).
  - Top current: "1 Gemini Gemini 4 Neon [high] Model 82.7% ± 0.33% 87.0% $3.93 10,893,491 94.9% cached"; "2 OpenAI GPT-6.3 Astra [high] Model 79.3% ± 0.88% 83.0% $1.87".
  - Status: update to known (known report listed SWE-rebench as no-Pi/OMP board; final-update status + current top rows + agent-row N/A state are new). How read: curl raw HTML. Confidence: high.



=====

### SWT-Bench leaderboards (Lite + Verified, Script + Unit Test modes)
- Primary URL: https://swtbench.com/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: SWT-Bench team. Task verbatim: "The task of SWT-Bench is to reproduce a reported issue by adding an appropriate test case to the projects' test suite. The test should fail on the original code base and pass after the issue is resolved."
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Headline verbatim (Verified, Unit Test): "Bugstack Claude Sonnet 5.5 + Opus 5.5 91.5% 72.2% 2026-11-02", "Claude Code Claude Opus 5.5 87.8% 70.0% 2026-11-03", "OpenHands GPT-5 79.8% 66.3% 2025-08-22". Lite Script top: "DevstralTestGen Devstral 2 89.1% 57.6% 2026-03-13".
- Tier: B — Tier: B (systems, different models; some same-model slices e.g. OpenHands vanilla vs CI setup). Publisher sells a contestant: no (board; LogicStar/Microsoft etc are submitters).
- Publisher sells a contestant (lane line): Tier: B (systems, different models; some same-model slices e.g. OpenHands vanilla vs CI setup). Publisher sells a contestant: no (board; LogicStar/Microsoft etc are submitters).
- Status: new | Lane status line: Status: new (ADVISOR lead). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards-b.md (blocks: 40)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: SWT-Bench leaderboards (Lite + Verified, Script + Unit Test modes) -->

  - URL (primary): https://swtbench.com/
  - Publisher: SWT-Bench team. Task verbatim: "The task of SWT-Bench is to reproduce a reported issue by adding an appropriate test case to the projects' test suite. The test should fail on the original code base and pass after the issue is resolved."
  - Harnesses/agents: many systems incl. OpenHands, SWE-Agent(+), Aider, Amazon Q Developer Agent, Claude Code, DPIAgent, LogicStar L*Agent, etc. Metric verbatim: "We report the percentage of issues reproduced by the generated tests (S) and their mean line coverage of the resolving patch (ΔC)." Sizes verbatim in news: "We release SWT-Bench Verified , a set of 433 human-verified solvable issues".
  - Headline verbatim (Verified, Unit Test): "Bugstack Claude Sonnet 5.5 + Opus 5.5 91.5% 72.2% 2026-11-02", "Claude Code Claude Opus 5.5 87.8% 70.0% 2026-11-03", "OpenHands GPT-5 79.8% 66.3% 2025-08-22". Lite Script top: "DevstralTestGen Devstral 2 89.1% 57.6% 2026-03-13".
  - Tier: B (systems, different models; some same-model slices e.g. OpenHands vanilla vs CI setup). Publisher sells a contestant: no (board; LogicStar/Microsoft etc are submitters).
  - Status: new (ADVISOR lead). How read: curl raw HTML. Confidence: high.



=====

### Terminal-Bench (all versions on tbench.ai)
- Primary URL: https://www.tbench.ai/
- Other URLs traced to it: https://www.tbench.ai/benchmarks, https://ofhuhcpkvzjlejydnvyd.supabase.co/functions/v1/leaderboard-read
- Publisher / date (lane line, verbatim): Publisher: Stanford / Harbor / Laude Institute (footer: "Hosted by Stanford / Harbor / Laude Institute"). Dates on /benchmarks: "Terminal-Bench 4.1 Mon Nov 09 2026 The current release."; "Terminal-Bench 4.0 Fri Aug 28 2026"; "Terminal-Bench 3.0 Thu Jul 30 2026"; "Terminal-Bench 2.1 Wed May 06 2026 A revision of Terminal-Bench 2.0 that fixes 28 tasks."; "Terminal-Bench 2.0 Fri Nov 07 2025". Also listed (no leaderboard link): Terminal-Bench-Science 0.1 Thu Aug 27 2026, Terminal-Bench Challenges Thu Jun 18 2026, Terminal-Bench 1.0 Mon May 19 2025.
- Harnesses / models (lane line): Agents (row counts): GitHub Copilot (1), Claude Code (31), Codex (16), Antigravity CLI (6), Muse Code (4), mini-swe-agent (12), Grok Build (3), mini-SWE-agent (2) [case-variant, counted separately by API].
- Task set / size / metric (lane line): #### Terminal-Bench 4.1 — 75 rows, 8 agent labels (7 distinct + case-variant duplicate) (per-version subsections in verbatim body below; n_trials/metric in API-quirk line there)
- Headline result (raw quoted line(s) from lane file): Top rows (verbatim API): `"label": "GitHub Copilot"` / `"label": "Copilot Fusion"` `"reasoning_effort": "max"` `"accuracy": 71.21, "n_trials": 330` `"display_accuracy": "**71.2%** ± 2.9%"`; Claude Code Opus 5.6 max 70.3; Codex GPT-6.3 Astra max 68.18; Antigravity CLI Gemini 4 Carbon high 64.55; Muse Code Muse Ember 1.1 xhigh 47.27; mini-swe-agent Qwen4 Max xhigh 45.15; Grok Build Grok 4.7 xhigh 38.79; mini-SWE-agent Gemini 3.8 Flash high 18.18.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: update to known | Lane status line: Status: update to known (known only as "no Pi/OMP"; harness lists below are new). How read: curl raw HTML + Harbor API JSON (Supabase leaderboard-read). Confidence: high for retrieved boards; medium for 4.1 date vs row dates (see note).
- Source lane file(s): d1-boards.md (blocks: 0)
- How read: curl raw HTML + Harbor API JSON (Supabase leaderboard-read). Confidence: high for retrieved boards; medium for 4.1 date | Confidence (lane): high for retrieved boards
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Terminal-Bench (all versions on tbench.ai) -->

  - URL (primary): https://www.tbench.ai/ (?version=4.1|4.0|3.0|2.1|2.0) ; benchmarks index https://www.tbench.ai/benchmarks ; data via Harbor Hub / Supabase function `leaderboard-read` found in page JS chunk 3-tghtogtxwk2.js: `fetch("https://ofhuhcpkvzjlejydnvyd.supabase.co/functions/v1/leaderboard-read",{method:"POST",...body:JSON.stringify({package:e,name:t})})` — copies: hub.harborframework.com datasets terminal-bench/terminal-bench versions.
  - Publisher: Stanford / Harbor / Laude Institute (footer: "Hosted by Stanford / Harbor / Laude Institute"). Dates on /benchmarks: "Terminal-Bench 4.1 Mon Nov 09 2026 The current release."; "Terminal-Bench 4.0 Fri Aug 28 2026"; "Terminal-Bench 3.0 Thu Jul 30 2026"; "Terminal-Bench 2.1 Wed May 06 2026 A revision of Terminal-Bench 2.0 that fixes 28 tasks."; "Terminal-Bench 2.0 Fri Nov 07 2025". Also listed (no leaderboard link): Terminal-Bench-Science 0.1 Thu Aug 27 2026, Terminal-Bench Challenges Thu Jun 18 2026, Terminal-Bench 1.0 Mon May 19 2025.
  - Status: update to known (known only as "no Pi/OMP"; harness lists below are new). How read: curl raw HTML + Harbor API JSON (Supabase leaderboard-read). Confidence: high for retrieved boards; medium for 4.1 date vs row dates (see note).
  - IMPORTANT API QUIRK: `/?version=2.0` etc in server HTML still embeds only 4.1 ("title":"Terminal-Bench 4.1", 75 rows). Per-version rows must be fetched via the API with (package,name): 4.1=(terminal-bench/terminal-bench,4-1-0), 4.0=(same,4-0-0), 3.0=(same,3-0-0), 2.1=(terminal-bench/terminal-bench-2-1,main), 2.0=(terminal-bench/terminal-bench-2,2-0). n_trials per row: 4.1/4.0 = 330; 2.1 = 445; 3.0 top rows have n_trials=370 at row level; 2.0 API rows have n_trials=0 (accuracy only). Metric: "Resolution rate of Terminal-Bench 4.1 tasks. The whiskers span the 95% confidence interval." Same-model comparison? Partially — board mixes agent×model×effort; many models appear under multiple agents (e.g. Claude Opus 4.5 under Claude Code, Codex? no — under Terminus 2, Goose, OpenHands, Mini-SWE-Agent on 2.0), but ranking is agent+model jointly, not pure same-model harness ablation.

  #### Terminal-Bench 4.1 — 75 rows, 8 agent labels (7 distinct + case-variant duplicate)
  - Agents (row counts): GitHub Copilot (1), Claude Code (31), Codex (16), Antigravity CLI (6), Muse Code (4), mini-swe-agent (12), Grok Build (3), mini-SWE-agent (2) [case-variant, counted separately by API].
  - Top rows (verbatim API): `"label": "GitHub Copilot"` / `"label": "Copilot Fusion"` `"reasoning_effort": "max"` `"accuracy": 71.21, "n_trials": 330` `"display_accuracy": "**71.2%** ± 2.9%"`; Claude Code Opus 5.6 max 70.3; Codex GPT-6.3 Astra max 68.18; Antigravity CLI Gemini 4 Carbon high 64.55; Muse Code Muse Ember 1.1 xhigh 47.27; mini-swe-agent Qwen4 Max xhigh 45.15; Grok Build Grok 4.7 xhigh 38.79; mini-SWE-agent Gemini 3.8 Flash high 18.18.
  - Note conflict: /benchmarks says 4.1 dated "Mon Nov 09 2026" but rank-1 row metadata `"date": "2026-11-17"` and `"display_date": "Nov 17, 2026"`. Recorded as conflict, not resolved.

  #### Terminal-Bench 4.0 — 57 rows, 7 agent labels
  - Agents: Claude Code (27), Codex (13), Antigravity CLI (2), Muse Code (2), Grok Build (3), mini-swe-agent (8), mini-SWE-agent (2).
  - Top: Claude Code Opus 5.5 max `"accuracy": 64.85` `"display_accuracy": "**64.8%** ± 3.1%"`; Codex GPT-6 Astra max 58.18; Antigravity Gemini 4 Argon high 54.85 (Gemini 3.1 Pro only 2.73 on same agent — verbatim); Muse Wonder xhigh 46.97; Grok 4.7 xhigh 37.58; mini-swe-agent MiMo V2.6 Pro none 26.97; mini-SWE-agent Gemini 3.8 Flash high 19.09.

  #### Terminal-Bench 3.0 — 12 rows, 6 agent labels
  - Agents: mini-SWE-agent (1), Codex (3), Claude Code (5), Grok Build (1), Devin (1), Cursor CLI (1).
  - Top: mini-SWE-agent Opus 5 max `"accuracy": 42.7` `"display_accuracy": "**42.7%** ± 3.1%"`, row `"n_trials": 370`; Codex GPT-5.6 Sol 34.59; Claude Code Fable 5 34.05; Grok Build Grok 4.6 26.49; Devin SWE-1.7 Lightning 18.65; Cursor CLI Grok 4.5 15.68.

  #### Terminal-Bench 2.1 — 22 rows, 6 agent labels
  - Agents: Codex (8), Claude Code (5), Terminus 2 (5), Cursor CLI (1), mini-SWE-agent (1), Gemini CLI (2).
  - Top: Codex GPT-6 Astra high `"accuracy": 87.42, "n_trials": 445` `"display_accuracy": "**87.4%** ± 1.8%"`; Claude Code Fable 5 xhigh 83.82; Terminus 2 Fable 5 high 80.45; Cursor CLI Grok 4.5 high 79.33; mini-SWE-agent Muse Spark 1.1 xhigh 76.18; Gemini CLI Gemini 3 Pro high 65.84.

  #### Terminal-Bench 2.0 — 142 rows, 43 agent labels (seeded community board; description: "The official leaderboard for Terminal-Bench 2.0, seeded from tbench.ai.")
  - Agents with counts: NexAU-AHE 1, LemonHarness 2, Capy 2, Codex CLI 7, Polaris 1, TongAgents 2, WOZCODE 1, SageAgent 2, Droid 5, Meta-Harness 1, CodeBrain-1.5 2, Codelia 1, Simple Codex 1, Terminus-KIRA 2, Mux 4, MAYA-V2 2, spoox-o-m 3, Junie CLI 2, Ante 1, IndusAGI Coding Agent 2, Crux 5, Deep Agents 1, clnkr 1, Terminus 2 (33), II-Agent 1, hookele 1, Gemini CLI 5, Warp 3, Letta Code 3, Abacus AI Desktop 1, Claude Code 5, Grok CLI 1, Goose 3, Simplai Agent 1, OpenHands 12, OpenCode 1, CAMEL-AI 1, Harness Agent 1, cchuter 1, Mini-SWE-Agent 13, Dakou Agent 1, little-coder 3, Bash Agent 1. Full JSON saved in work/D1/harbor-2-0.json; count verified by grouping = 43 labels / 142 rows.
  - Top: NexAU-AHE GPT-5.5 `"accuracy": 84.7191011236` `"display_accuracy": "**84.7%** ± 2.1"`; LemonHarness Multiple 84.4943820225; Capy GPT-5.5 83.1460674157; Codex CLI GPT-5.5 82.2471910112. Among named CLI harnesses: Droid GPT-5.3-Codex 77.3033707865; Junie CLI Multiple 71.0112359551; Warp Multiple 61.2359550562; Claude Code Claude Opus 4.6 57.9775280899; Goose Claude Opus 4.5 54.3258426966; OpenHands Claude Opus 4.5 51.9101123596; OpenCode Claude Opus 4.5 51.6853932584; Mini-SWE-Agent Claude Sonnet 4.5 42.5280898876. No Pi/OMP label in any TB version retrieved (agent labels listed above complete for 2.1/3.0/4.0/4.1; 2.0 list above).



=====

### TerminalFeed harness-gap dashboard (aggregator)
- Primary URL: https://terminalfeed.io/harnesses
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): (publisher/date as in lane body below)
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Verbatim: "Every row is an upstream Terminal-Bench row with its 95% confidence interval. We do not re-run benchmarks" and "Note that the two revisions are not comparable: 4.0 is the current and much harder board, 2.1 is the older and largely saturated one." Harnesses listed: Claude Code, Codex, Terminus 2, Cursor CLI, Gemini CLI, Grok Build, mini-SWE-agent. Aggregator over TB (see TB entry for primary rows) — not a primary run.
  - Additional quoted line: Status: new. How read: curl raw HTML + built-in browser capture q02 (capture describes page as "AI Coding Harness Leaderboards ... same-model ... gap column"). Confidence: medium.
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML + built-in browser capture q02 (capture describes page as "AI Coding Harness Leaderboards ... same-model ... gap column"). Confidence: medium.
- Source lane file(s): d1-boards.md (blocks: 31)
- How read: curl raw HTML + built-in browser capture q02 (capture describes page as "AI Coding Harness Leaderboards ... same-model . | Confidence (lane): medium
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: TerminalFeed harness-gap dashboard (aggregator) -->

  - URL: https://terminalfeed.io/harnesses
  - Verbatim: "Every row is an upstream Terminal-Bench row with its 95% confidence interval. We do not re-run benchmarks" and "Note that the two revisions are not comparable: 4.0 is the current and much harder board, 2.1 is the older and largely saturated one." Harnesses listed: Claude Code, Codex, Terminus 2, Cursor CLI, Gemini CLI, Grok Build, mini-SWE-agent. Aggregator over TB (see TB entry for primary rows) — not a primary run.
  - Status: new. How read: curl raw HTML + built-in browser capture q02 (capture describes page as "AI Coding Harness Leaderboards ... same-model ... gap column"). Confidence: medium.



=====

### Tiny reproducible board (ttxs69 coding-agent-eval)
- Primary URL: https://ttxs69.github.io/coding-agent-eval/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): (publisher/date as in lane body below)
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Verbatim rows: "claude-code glm-5.1 75% (CI 30–95%) 4 0 $0.59 186s 38287 2026-06-08T05:23:02Z", "codex MiniMax-M3 67% (CI 21–94%) 3 2 $0.38 84s 332113 (47% cached) 2026-06-20T09:36:16Z", "aider anthropic/claude-opus-4-7 33% (CI 6–79%) 3 0 $0.27 76s 13877 2026-06-20T14:04:13Z". Size: 3–4 tasks per row (tiny). Repo: ttxs69/coding-agent-eval (gh: "Public, reproducible benchmark of CLI coding agents (Claude Code, Codex, Aider) on SWE-bench Verified. Live leaderboard: https://ttxs69.github.io/coding-agent-eval/").
- Tier: B — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new (small). How read: curl raw HTML + gh. Confidence: high for quoted rows.
- Source lane file(s): d1-boards.md (blocks: 30)
- How read: curl raw HTML + gh. Confidence: high for quoted rows. | Confidence (lane): high for quoted rows
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Tiny reproducible board (ttxs69 coding-agent-eval) -->

  - URL: https://ttxs69.github.io/coding-agent-eval/ (redirects to blog.huisa.win/coding-agent-eval/ in curl)
  - Verbatim rows: "claude-code glm-5.1 75% (CI 30–95%) 4 0 $0.59 186s 38287 2026-06-08T05:23:02Z", "codex MiniMax-M3 67% (CI 21–94%) 3 2 $0.38 84s 332113 (47% cached) 2026-06-20T09:36:16Z", "aider anthropic/claude-opus-4-7 33% (CI 6–79%) 3 0 $0.27 76s 13877 2026-06-20T14:04:13Z". Size: 3–4 tasks per row (tiny). Repo: ttxs69/coding-agent-eval (gh: "Public, reproducible benchmark of CLI coding agents (Claude Code, Codex, Aider) on SWE-bench Verified. Live leaderboard: https://ttxs69.github.io/coding-agent-eval/").
  - Status: new (small). How read: curl raw HTML + gh. Confidence: high for quoted rows.




=====

### Voratiq Coding Agent Leaderboard
- Primary URL: https://voratiq.com/
- Other URLs traced to it: https://voratiq.com/leaderboard/
- Publisher / date (lane line, verbatim): Publisher / who ran it; date: Voratiq. Verbatim: "Coding Agent Leaderboard Nov 13, 2025 – Jul 31, 2026 · 665 runs · 26 agents" and "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged."
- Harnesses / models (lane line): Harnesses compared and models used; same-model? no (confounded pairs, with a harness rule). Verbatim FAQ: "Closed agents run in their own native CLIs: Claude Code, Codex, and Gemini CLI. Open models run using the pi harness." Agent labels are model+effort variants in those harnesses, e.g. `glm-5-2-max-pi`, `deepseek-v4-pro-high-pi`, `kimi-k2-7-code-pi`, `deepseek-v4-flash-high-pi`; others are plain model labels (`gpt-5-6-sol-xhigh`, `claude-fable-5-xhigh`).
- Task set / size / metric (lane line): Task set and size; metric: 665 runs (date range above); rating (Elo-like, with interval), duration, cost. Verbatim top: "1 gpt-5-6-sol-xhigh 2413 2328 - 2580 31.0m $11.20", "2 claude-fable-5-xhigh 2292 2155 - 2504 28.9m $23.73", "9 glm-5-2-max-pi 1821 1649 - 1942 16.8m $1.62", "26 claude-haiku-4-5-20251001 1177 1070 - 1260 3.4m $0.64".
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines: "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged." / Top rows as printed: "1 gpt-5-6-sol-xhigh 2413 … 31.0m $11.20 / 2 claude-fable-5-xhigh 2292 … 28.9m $23.73 / 9 glm-5-2-max-pi 1821 … 16.8m $1.62"
- Tier: B — Tier: B agent+model pairs, confounded (except pi rows share one harness across open models).
- Publisher sells a contestant (lane line): Publisher sells a contestant: no (Voratiq is evaluator; its own agent not in top table as named).
- Status: new | Lane status line: Status: new (ADVISOR lead, not in d1-boards.md). How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards-b.md, d4-community.md (blocks: 36, 304)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 1
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Voratiq Coding Agent Leaderboard -->

  - URL (primary): https://voratiq.com/
  - Publisher / who ran it; date: Voratiq. Verbatim: "Coding Agent Leaderboard Nov 13, 2025 – Jul 31, 2026 · 665 runs · 26 agents" and "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged."
  - Harnesses compared and models used; same-model? no (confounded pairs, with a harness rule). Verbatim FAQ: "Closed agents run in their own native CLIs: Claude Code, Codex, and Gemini CLI. Open models run using the pi harness." Agent labels are model+effort variants in those harnesses, e.g. `glm-5-2-max-pi`, `deepseek-v4-pro-high-pi`, `kimi-k2-7-code-pi`, `deepseek-v4-flash-high-pi`; others are plain model labels (`gpt-5-6-sol-xhigh`, `claude-fable-5-xhigh`).
  - Task set and size; metric: 665 runs (date range above); rating (Elo-like, with interval), duration, cost. Verbatim top: "1 gpt-5-6-sol-xhigh 2413 2328 - 2580 31.0m $11.20", "2 claude-fable-5-xhigh 2292 2155 - 2504 28.9m $23.73", "9 glm-5-2-max-pi 1821 1649 - 1942 16.8m $1.62", "26 claude-haiku-4-5-20251001 1177 1070 - 1260 3.4m $0.64".
  - Tier: B agent+model pairs, confounded (except pi rows share one harness across open models).
  - Publisher sells a contestant: no (Voratiq is evaluator; its own agent not in top table as named).
  - Status: new (ADVISOR lead, not in d1-boards.md). How read: curl raw HTML. Confidence: high.

  <!-- d4-community.md :: Voratiq Agent Leaderboard — Which coding agent wins on real work? -->

  - URL: https://voratiq.com/leaderboard/ (HN 46858021, 2026-02-02: "Codex vs. Claude Code vs. Gemini CLI – Agent Leaderboard")
  - Publisher / who ran it; date: Voratiq; "Nov 13, 2025 – Jul 31, 2026 · 665 runs · 26 agents" (as printed on page at fetch)
  - Harnesses compared: 26 agent rows = model+harness combos (e.g. gpt-5-6-sol-xhigh [Codex], claude-fable-5-xhigh [Claude Code], glm-5-2-max-pi, deepseek-v4-pro-high-pi, kimi-k2-7-code-pi). Same-model comparison? **No** (different models; Pi appears as host for open models)
  - Task set and size: 665 runs on "real engineering work" in production codebases; tasks per agent not printed in fetched text. Metric: rating from whose code gets merged, duration, cost.
  - Headline result, raw source lines: "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged." / Top rows as printed: "1 gpt-5-6-sol-xhigh 2413 … 31.0m $11.20 / 2 claude-fable-5-xhigh 2292 … 28.9m $23.73 / 9 glm-5-2-max-pi 1821 … 16.8m $1.62"
  - Status: **new**; how read: curl raw HTML; confidence **high** for header/table lines quoted



=====

### Agents in the Wild (LogicStar insights dashboard)
- Primary URL: https://insights.logicstar.ai/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: LogicStar AI (Christian Mürtz, Mark Niklas Müller; DOI 10.5281/zenodo.15846865). Verbatim: "We track and analyze the activity and performance of autonomous code agents in the wild (on GitHub)." and "We have been tracking all pull requests created since 2025-05-15."
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): Task set: all GitHub PRs since 2025-05-15, hourly update; observational, not controlled tasks. Metric: PR counts/merge rate by agent, repo popularity, complexity, language.
- Headline result (raw quoted line(s) from lane file): Publisher: LogicStar AI (Christian Mürtz, Mark Niklas Müller; DOI 10.5281/zenodo.15846865). Verbatim: "We track and analyze the activity and performance of autonomous code agents in the wild (on GitHub)." and "We have been tracking all pull requests created since 2025-05-15."
  - Additional quoted line: Harnesses/agents tracked (verbatim table): Human, Bot, OpenAI Codex, Claude Code, GitHub Copilot, Google Jules, Cursor Agent, Devin, OpenHands, Codegen, Cosine, Tembo. Headline verbatim: "Claude Code 8535599 8279940 8017026 96.82 %", "OpenAI Codex 9066261 8536991 7947281 93.09 %", "GitHub Copilot 2380712 2078596 1714030 82.46 %". Merge Rate defined verbatim: "We calculate Merge Rate = Merged / Closed."
- Tier: C — Tier: C observational. Publisher sells a contestant: no (LogicStar sells agents elsewhere, but this dashboard is measurement; note LogicStar appears as contestant on SWT-Bench below).
- Publisher sells a contestant (lane line): Tier: C observational. Publisher sells a contestant: no (LogicStar sells agents elsewhere, but this dashboard is measurement; note LogicStar appears as contestant on SWT-Bench below).
- Status: new | Lane status line: Status: new (ADVISOR lead). How read: curl raw HTML. Confidence: high. Caveat verbatim on page: merge rates "shouldn't be interpreted as a direct measure of agent quality".
- Source lane file(s): d1-boards-b.md (blocks: 38)
- How read: curl raw HTML. Confidence: high. Caveat verbatim on page: merge rates "shouldn't be interpreted as a direct measure of a | Confidence (lane): high
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards-b.md :: Agents in the Wild (LogicStar insights dashboard) -->

  - URL (primary): https://insights.logicstar.ai/
  - Publisher: LogicStar AI (Christian Mürtz, Mark Niklas Müller; DOI 10.5281/zenodo.15846865). Verbatim: "We track and analyze the activity and performance of autonomous code agents in the wild (on GitHub)." and "We have been tracking all pull requests created since 2025-05-15."
  - Harnesses/agents tracked (verbatim table): Human, Bot, OpenAI Codex, Claude Code, GitHub Copilot, Google Jules, Cursor Agent, Devin, OpenHands, Codegen, Cosine, Tembo. Headline verbatim: "Claude Code 8535599 8279940 8017026 96.82 %", "OpenAI Codex 9066261 8536991 7947281 93.09 %", "GitHub Copilot 2380712 2078596 1714030 82.46 %". Merge Rate defined verbatim: "We calculate Merge Rate = Merged / Closed."
  - Task set: all GitHub PRs since 2025-05-15, hourly update; observational, not controlled tasks. Metric: PR counts/merge rate by agent, repo popularity, complexity, language.
  - Tier: C observational. Publisher sells a contestant: no (LogicStar sells agents elsewhere, but this dashboard is measurement; note LogicStar appears as contestant on SWT-Bench below).
  - Status: new (ADVISOR lead). How read: curl raw HTML. Confidence: high. Caveat verbatim on page: merge rates "shouldn't be interpreted as a direct measure of agent quality".



=====

### PR Arena (merged-PR leaderboard)
- Primary URL: https://prarena.ai/
- Other URLs traced to it: https://prarena.ai
- Publisher / date (lane line, verbatim): Publisher: PR Arena. Verbatim: "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate", "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate", "#3 Cursor Agents 1,895,910 ready / 2,453,625 all PRs 94.1% Success Rate", "#4 Devin 403,819 ready / 411,468 all PRs 68.2% Success Rate", "#6 Google Labs Jules 235,999 ready / 322,653 all PRs 83.4% Success Rate". Definitions verbatim: "Ready PRs: Non-draft pull requests that are ready for review and merging" / "Merged PRs: Pull requests that were successfully merged". Updated "December 22, 2026 06:30 UTC".
- Harnesses / models (lane line): Agents: GitHub Copilot coding agent, OpenAI Codex, Cursor Agents, Devin, Codegen, Google Labs Jules. Models not separated (agent = product). Same-model? no.
- Task set / size / metric (lane line): Task set/metric: all public PRs by each agent; Success Rate = Merged/Ready (also Merged/All toggle). Definitions quoted on page: "Ready PRs: Non-draft pull requests that are ready for review and merging".
- Headline result (raw quoted line(s) from lane file): Headline raw lines (curl, read 2026-12-23): "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate"; "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate"; "#3 Cursor Agents 1,895,910 ready / 2,453,625 all PRs 94.1% Success Rate"; "#4 Devin 403,819 ready / 411,468 all PRs 68.2% Success Rate". NOTE conflict with capture q05 snippet ("#1 OpenAI Codex 9,992,845 ready... 91.2%") — counts moved between capture and curl read; record both, do not reconcile.
- Tier: C — (tier assigned by lane heading/body; see lane body)
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML + built-in browser capture q05. Confidence: high for live page counts.
- Source lane file(s): d1-boards.md, d7-dimensions.md (blocks: 24, 481)
- How read: curl raw HTML + built-in browser capture q05. Confidence: high for live page counts. | Confidence (lane): high for live page counts
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: PR Arena (merged-PR leaderboard) -->

  - URL: https://prarena.ai/
  - Publisher: PR Arena. Verbatim: "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate", "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate", "#3 Cursor Agents 1,895,910 ready / 2,453,625 all PRs 94.1% Success Rate", "#4 Devin 403,819 ready / 411,468 all PRs 68.2% Success Rate", "#6 Google Labs Jules 235,999 ready / 322,653 all PRs 83.4% Success Rate". Definitions verbatim: "Ready PRs: Non-draft pull requests that are ready for review and merging" / "Merged PRs: Pull requests that were successfully merged". Updated "December 22, 2026 06:30 UTC".
  - CONFLICT with capture: built-in browser capture q05 snippet says "#1 OpenAI Codex 9,992,845 ready / 10,426,521 all PRs 91.2% Success Rate ready #2 Cursor Agents" — different counts/order from live curl page above (live page updated Dec 22). Record both; live curl is newer.
  - Metric: observational PR outcomes (not a controlled task run). Same-model? No.
  - Status: new. How read: curl raw HTML + built-in browser capture q05. Confidence: high for live page counts.

  <!-- d7-dimensions.md :: PR Arena (issue-to-PR in the wild) -->

  - URL: https://prarena.ai
  - Publisher: site byline "by aavetis" (single operator per page footer text fetched). Updated "December 22, 2026 06:30 UTC".
  - Agents: GitHub Copilot coding agent, OpenAI Codex, Cursor Agents, Devin, Codegen, Google Labs Jules. Models not separated (agent = product). Same-model? no.
  - Task set/metric: all public PRs by each agent; Success Rate = Merged/Ready (also Merged/All toggle). Definitions quoted on page: "Ready PRs: Non-draft pull requests that are ready for review and merging".
  - Headline raw lines (curl, read 2026-12-23): "#1 GitHub Copilot coding agent 1,665,451 ready / 2,213,153 all PRs 95.8% Success Rate"; "#2 OpenAI Codex 10,036,883 ready / 10,473,906 all PRs 91.2% Success Rate"; "#3 Cursor Agents 1,895,910 ready / 2,453,625 all PRs 94.1% Success Rate"; "#4 Devin 403,819 ready / 411,468 all PRs 68.2% Success Rate". NOTE conflict with capture q05 snippet ("#1 OpenAI Codex 9,992,845 ready... 91.2%") — counts moved between capture and curl read; record both, do not reconcile.
  - Status: new; how read: curl raw HTML + built-in browser capture q05; confidence medium (live counts, methodology is observational not controlled).



=====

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



=====

### CodeClash
- Primary URL: https://codeclash.ai/
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: SWE-bench team authors (Yang et al., arXiv 2511.00839 in page citation). Verbatim: "We evaluate 8 models on 6 arenas across 1680 tournaments at 15 rounds each (25,200 rounds total), generating 50k agent trajectories". Board: "1 Claude Sonnet 4.5 1385 ± 18", "2 GPT-5 1366 ± 17", "Full Leaderboard Updated Nov. 3, 2025".
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Publisher: SWE-bench team authors (Yang et al., arXiv 2511.00839 in page citation). Verbatim: "We evaluate 8 models on 6 arenas across 1680 tournaments at 15 rounds each (25,200 rounds total), generating 50k agent trajectories". Board: "1 Claude Sonnet 4.5 1385 ± 18", "2 GPT-5 1366 ± 17", "Full Leaderboard Updated Nov. 3, 2025".
  - Additional quoted line: SCOPE: models-only in one scaffold (like SWE-Bench Pro). No harness/agent column on homepage board. Mark scope unclear/out — include because lane brief named it and swebench.com links it as "SWE-bench Family".
- Tier: F — Tier: F/scope unclear leaning out (single scaffold, models ranked). Publisher sells a contestant: no.
- Publisher sells a contestant (lane line): Tier: F/scope unclear leaning out (single scaffold, models ranked). Publisher sells a contestant: no.
- Status: new | Lane status line: Status: new. How read: curl raw HTML. Confidence: high.
- Source lane file(s): d1-boards.md, d1-boards-b.md (blocks: 4, 53)
- How read: curl raw HTML. Confidence: high. | Confidence (lane): high
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: CodeClash -->

  - URL: https://codeclash.ai/ (www.codeclash.ai failed curl 000; apex 200)
  - Publisher: SWE-bench team authors (Yang et al., arXiv 2511.00839 in page citation). Verbatim: "We evaluate 8 models on 6 arenas across 1680 tournaments at 15 rounds each (25,200 rounds total), generating 50k agent trajectories". Board: "1 Claude Sonnet 4.5 1385 ± 18", "2 GPT-5 1366 ± 17", "Full Leaderboard Updated Nov. 3, 2025".
  - SCOPE: models-only in one scaffold (like SWE-Bench Pro). No harness/agent column on homepage board. Mark scope unclear/out — include because lane brief named it and swebench.com links it as "SWE-bench Family".
  - Status: new. How read: curl raw HTML. Confidence: high.

  <!-- d1-boards-b.md :: CodeClash (codeclash.ai) — models-only confirmation -->

  - URL (primary): https://codeclash.ai/
  - Verbatim: "We evaluate 8 models on 6 arenas across 1680 tournaments at 15 rounds each (25,200 rounds total), generating 50k agent trajectories" ; leaderboard rows verbatim "1 Claude Sonnet 4.5 1385 ± 18", "2 GPT-5 1366 ± 17", "3 o3 1343 ± 17" (Updated Nov. 3, 2025). No harness column in fetched text.
  - Tier: F/scope unclear leaning out (single scaffold, models ranked). Publisher sells a contestant: no.
  - Status: already in d1-boards.md (CodeClash entry); this confirms no agent column on apex page 2026-12-22 reading. How read: curl raw HTML. Confidence: medium.



=====

### OpenHands Index (index.openhands.dev)
- Primary URL: https://index.openhands.dev/home
- Other URLs traced to it: https://www.openhands.dev/, https://huggingface.co/spaces/OpenHands/openhands-index
- Publisher / date (lane line, verbatim): Tier: scope unclear. Publisher sells a contestant: yes (OpenHands). Status: already in d1-boards.md as lead; this is the retry/update. How read: curl raw HTML + JS bundle + HF Space tree API. Confidence: low.
- Harnesses / models (lane line): Harnesses compared and models used; same-model comparison? **No harness contrast** — capture states: "All models are currently evaluated using the OpenHands Software Agent SDK." Rows are models (GLM-5.1, claude-fable-5, …) under one SDK. Included only to record the negative: this board does NOT compare harnesses despite the "agent" framing.
- Task set / size / metric (lane line): Task set and size; metric: five categories (Issue Resolution, Greenfield, Frontend, Testing, Information Gathering); per-category counts not in capture extract. Metrics: Average Score, Average Cost, Average Runtime + per-category splits.
- Headline result (raw quoted line(s) from lane file): Headline result, raw source lines quoted (built-in browser capture adv-03.txt): "GLM-5.1 v1.18.1 81.000 $5.54 1367s" (Average Score / Cost / Runtime; Issue Resolution 95.800); "claude-fable-5 v1.18.1 81.000 $5.54 459s" — identical average score/cost for the two rows as printed in capture (possible capture/render duplication; recorded as printed, not reconciled).
- Tier: F — Tier: scope unclear. Publisher sells a contestant: yes (OpenHands). Status: already in d1-boards.md as lead; this is the retry/update. How read: curl raw HTML + JS bundle + HF Space tree API. Confidence: low.
- Publisher sells a contestant (lane line): Tier: scope unclear. Publisher sells a contestant: yes (OpenHands). Status: already in d1-boards.md as lead; this is the retry/update. How read: curl raw HTML + JS bundle + HF Space tree API. Confidence: low.
- Status: new | Lane status line: Status: new (lead). How read: curl raw HTML. Confidence: low.
- Source lane file(s): d1-boards.md, d1-boards-b.md, d5-social-b.md (blocks: 28, 58, 407)
- How read: curl raw HTML. Confidence: low. | Confidence (lane): low
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: OpenHands Index (index.openhands.dev) -->

  - URL: https://index.openhands.dev/home (linked from https://www.openhands.dev/ nav "Benchmarks" -> index.openhands.dev/home; /benchmarks on openhands.dev 404s)
  - Curl raw HTML is a JS SPA shell (1.4MB, assets/index-*.js); leaderboard rows not readable via curl text. Existence + link verified; rows = lead.
  - Status: new (lead). How read: curl raw HTML. Confidence: low.

  <!-- d1-boards-b.md :: OpenHands Index (index.openhands.dev) — data files located, rows still JS/Gradio -->

  - URL (primary): https://index.openhands.dev/home ; HF Space https://huggingface.co/spaces/OpenHands/openhands-index
  - Update vs D1 lead: HF Space tree API shows data/1.0.0-dev1/ and mock_results/1.0.0-dev1/results/<date>_<model>/ folders (e.g. 20251124_claude_3_5_sonnet_20241022, 20251124_gpt_4o_2024_11_20) — suggesting model runs in OpenHands harness rather than multi-harness ranking in those mock paths. Live index JS (/assets/index-Bc2fMxAf.js, 300,311 bytes) contains no readable leaderboard rows in grep (only Gradio fetcher endpoints). Keep as lead: existence confirmed, harness-vs-harness rows not retrieved.
  - Tier: scope unclear. Publisher sells a contestant: yes (OpenHands). Status: already in d1-boards.md as lead; this is the retry/update. How read: curl raw HTML + JS bundle + HF Space tree API. Confidence: low.

  <!-- d5-social-b.md :: OpenHands Index — single-SDK model board in built-in browser capture adv-03 (scope-unclear, recorded for completeness) -->


  - URL (primary source): https://index.openhands.dev/home . Discovery: built-in browser capture captures/adv-03.txt.
  - Publisher / who ran it; date: OpenHands. Capture read 2026-12-23.
  - Harnesses compared and models used; same-model comparison? **No harness contrast** — capture states: "All models are currently evaluated using the OpenHands Software Agent SDK." Rows are models (GLM-5.1, claude-fable-5, …) under one SDK. Included only to record the negative: this board does NOT compare harnesses despite the "agent" framing.
  - Task set and size; metric: five categories (Issue Resolution, Greenfield, Frontend, Testing, Information Gathering); per-category counts not in capture extract. Metrics: Average Score, Average Cost, Average Runtime + per-category splits.
  - Headline result, raw source lines quoted (built-in browser capture adv-03.txt): "GLM-5.1 v1.18.1 81.000 $5.54 1367s" (Average Score / Cost / Runtime; Issue Resolution 95.800); "claude-fable-5 v1.18.1 81.000 $5.54 459s" — identical average score/cost for the two rows as printed in capture (possible capture/render duplication; recorded as printed, not reconciled).
  - Tier: F-adjacent / out-of-scope harness contrast (single scaffold, model board) — mark **scope unclear: fixed single harness, models compared**.
  - Publisher sells a contestant: yes (OpenHands SDK is the fixed harness).
  - Status: **new to D5 as a recorded negative** (D1 owns it). How read: built-in browser capture adv-03.txt. Confidence: low for the duplicated 81.000/$5.54 pair (flagged as capture artifact risk); high that harness is fixed.



=====

### Scale SWE-Bench Pro
- Primary URL: https://labs.scale.com/leaderboard/swe_bench_pro
- Other URLs traced to it: (none listed beyond primary in lane files)
- Publisher / date (lane line, verbatim): Publisher: Scale AI. Verbatim: "SWE-Bench Pro is a large-scale benchmark containing 1865 total tasks across 41 professional repositories." Subsets: "The Public Set: This set contains 731 instances"; "The Private Set: ... 276 instances sourced from 18 private, proprietary codebases"; "The Held-out Set: ... this private set contains 858 instances." Metric: "Primary Metric: Resolve Rate".
- Harnesses / models (lane line): (harness list in verbatim body subsections below — no single 'Harnesses compared' bullet in lane file)
- Task set / size / metric (lane line): (task/size line in verbatim body below — no single 'Task set' bullet in lane file)
- Headline result (raw quoted line(s) from lane file): Headline (public, verbatim extracted): "the best-performing models, OpenAI GPT-5 and Claude Opus 4.1, score only 23.3% and 23.1% respectively on SWE-Bench Pro." Current board top (newer runs, asterisk mini-swe-agent): "1 Muse Spark 1.1* NEW 61.50 ± 3.10", "2 gpt-5.4 (xHigh)* 59.10 ± 3.56", "4 claude-opus-4-6 (thinking)* 51.90 ± 3.61". Conflict: prose 23% era vs current board 61.5% — different run dates/configs; both quoted, not reconciled.
- Tier: F — SCOPE: scope unclear leaning OUT for harness comparison on public board — verbatim legend: "*Run with mini-swe-agent harness" and "We ran frontier models on Pro using the SWE-Agent scaffold". So public/private boards rank MODELS in one scaffold (mini-swe-agent / SWE-agent), not harnesses. Commercial vs public agents: no Claude Code/Codex CLI/OpenHands agent column found on page (counts: "Claude Code" 0 in raw HTML; "Codex" only as model name GPT 5.2 Codex). Include as known-negative/trace.
- Publisher sells a contestant (lane line): not stated in lane file — treat as no (no contestant sale claimed); VERIFY to confirm
- Status: new | Lane status line: Status: new. How read: curl raw HTML. Confidence: high (single-harness claim), medium (current top rows may update).
- Source lane file(s): d1-boards.md (blocks: 3)
- How read: curl raw HTML. Confidence: high (single-harness claim), medium (current top rows may update). | Confidence (lane): high (single-harness claim), medium (current top rows may up
- VERIFY PRIORITY: 2
- Verbatim lane body (copied exactly; merged blocks in order):
  <!-- d1-boards.md :: Scale SWE-Bench Pro -->

  - URL: https://labs.scale.com/leaderboard/swe_bench_pro (scale.com/leaderboard/swe-bench-pro redirects there but 404s in curl text form; labs page 200)
  - Publisher: Scale AI. Verbatim: "SWE-Bench Pro is a large-scale benchmark containing 1865 total tasks across 41 professional repositories." Subsets: "The Public Set: This set contains 731 instances"; "The Private Set: ... 276 instances sourced from 18 private, proprietary codebases"; "The Held-out Set: ... this private set contains 858 instances." Metric: "Primary Metric: Resolve Rate".
  - SCOPE: scope unclear leaning OUT for harness comparison on public board — verbatim legend: "*Run with mini-swe-agent harness" and "We ran frontier models on Pro using the SWE-Agent scaffold". So public/private boards rank MODELS in one scaffold (mini-swe-agent / SWE-agent), not harnesses. Commercial vs public agents: no Claude Code/Codex CLI/OpenHands agent column found on page (counts: "Claude Code" 0 in raw HTML; "Codex" only as model name GPT 5.2 Codex). Include as known-negative/trace.
  - Headline (public, verbatim extracted): "the best-performing models, OpenAI GPT-5 and Claude Opus 4.1, score only 23.3% and 23.1% respectively on SWE-Bench Pro." Current board top (newer runs, asterisk mini-swe-agent): "1 Muse Spark 1.1* NEW 61.50 ± 3.10", "2 gpt-5.4 (xHigh)* 59.10 ± 3.56", "4 claude-opus-4-6 (thinking)* 51.90 ± 3.61". Conflict: prose 23% era vs current board 61.5% — different run dates/configs; both quoted, not reconciled.
  - Status: new. How read: curl raw HTML. Confidence: high (single-harness claim), medium (current top rows may update).



=====

