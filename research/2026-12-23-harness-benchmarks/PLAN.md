# Plan: find all coding agent harness benchmarks (2026-12-22)

Owner ask (Shafqat, 15:56 UTC): "Pls do another /anthropic-skills:deep-research to find out all such harness / coding agent benchmarks."
Reading: every public benchmark, leaderboard, arena, paper or published test that compares two or more coding agents/harnesses (like FrontierHarness and its Arena), with or without OMP. Boards comparing only models inside one fixed harness are out. Discovery first.
Rule (owner, 13:47 UTC): all actual work by Pi subagents on the Mac, ladders starting at Ember 1.1. Cloud thread only plans, briefs and reviews. No cloud subagents.

## Smallest result that meets the ask, and how to verify it
A report listing every such benchmark found, beyond the 25-odd already known from the OMP thread, each with URL, publisher, date, harnesses compared, models, task count x runs, headline result and how it was read.
Verify: every entry's primary URL was fetched from its raw source (or a built-in browser capture) by a verify lane that quotes a line showing two or more harnesses being compared; a check lane re-checks every number in the report against the verify files.

## Mac workspace
W=/Users/shafqat/projects/harness-benchmarks (new). Read-only input: ../omp-benchmarks/report-final.md (known items). Never write in ../omp-benchmarks or touch its runs.
Launcher: launch.sh, copied from ../omp-benchmarks/launch.sh with W changed (pirun, sandbox to W, --report, retries, --freehand). Each lane: prompts/common.md + prompts/<LANE>.md.

## Phases
P0  Advisor ADV (Pi --freehand, Claude Opus latest = omniroute/claude/claude-opus-5-6, thinking high; Advisor ladder rung 1) reviews this plan -> ADVISOR.md. Lanes are read-only, so they start in parallel; the Orchestrator applies advice to later phases and an extra lane if needed.
P0b Built-in browser captures (Mac-side helper, mechanical only): search-result pages for the queries below, saved as captures/q<NN>.txt with the URL on line 1; captures/INDEX.txt lists each and any wall met. Then the Advisor's extra queries.
P1  Discovery lanes D1-D7 in parallel (Pi --freehand, omniroute/ember-1.1-free, thinking max; Claude ladder medium tier rung 1; timeout 3600 s):
    D1 standing boards/arenas -> d1-boards.md        D2 papers -> d2-papers.md
    D3 vendor publications -> d3-vendors.md          D4 English community, HN, GitHub, YouTube -> d4-community.md
    D5 Reddit, X, Lobsters, Bluesky, Lemmy -> d5-social.md   D6 non-English -> d6-nonenglish.md
    D7 other dimensions (security, quality, cost, ML/frontend/etc.) -> d7-dimensions.md
P2  MERGE (Ember 1.1 Max) -> inventory.md: one deduplicated list, known vs new, conflicts, verify list.
P3  VERIFY lanes (Ember 1.1 Max), chunks of the new items -> verify-<n>.md.
P4  REPORT (Ember 1.1 Max, follows skill/report-writer.md) -> report.md.
P5  CHECK (Ember 1.1 Max) -> check.md; FIX lane if needed.
Failed review of a lane -> new helper one rung up the medium ladder (Haiku Max, then Sonnet High, ...), with files and prior report.

## Built-in browser capture queries (Google; Bing for q29-q31)
q01 coding agent harness benchmark
q02 harness leaderboard coding agents
q03 claude code vs codex vs gemini cli benchmark
q04 "same model" different harness coding agent benchmark
q05 coding agent arena leaderboard
q06 terminal-bench agents comparison opencode claude code codex
q07 opencode vs claude code benchmark
q08 aider vs claude code benchmark
q09 cursor vs claude code vs codex benchmark results
q10 agent scaffold comparison swe-bench openhands swe-agent agentless
q11 "coding agents" compared tested tasks pass rate 2026
q12 coding agent benchmark cost per task harness
q13 factory droid vs claude code benchmark
q14 amp vs claude code benchmark
q15 kimi cli vs claude code benchmark
q16 qwen code vs gemini cli benchmark
q17 goose vs claude code benchmark
q18 "harness tax" coding agents
q19 site:reddit.com coding agent harness benchmark
q20 site:reddit.com "claude code" vs codex benchmark tested
q21 site:x.com harness benchmark coding agents
q22 site:lobste.rs coding agent benchmark
q23 编程智能体 评测 对比 Claude Code Codex
q24 コーディングエージェント 比較 ベンチマーク Claude Code Codex
q25 코딩 에이전트 벤치마크 비교 Claude Code Codex
q26 сравнение агентов Claude Code Codex бенчмарк
q27 youtube.com/results?search_query=coding+agents+benchmark+tested
q28 youtube.com/results?search_query=claude+code+vs+codex+vs+opencode+test
q29 Bing: coding agent harness benchmark
q30 Bing: claude code vs codex vs gemini cli benchmark
q31 Bing: agentic coding tools security benchmark claude code cursor copilot
Pages: reddit.com/r/ClaudeAI/search?q=harness+benchmark ; reddit.com/r/LocalLLaMA/search?q=harness+benchmark ; reddit.com/r/ChatGPTCoding/search?q=benchmark+agents ; x.com/search?q=harness%20benchmark ; lobste.rs/search?q=coding+agent+benchmark&what=stories
For each Google/Bing query, capture the first two result pages if a second page loads.
