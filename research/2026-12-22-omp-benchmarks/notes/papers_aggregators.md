# Pi and Oh My Pi (OMP) in papers, vendor reports and aggregators

(Saved by the coordinator from the researcher's hand-back; the researcher did not write the file. Research run 2026-12-22. arXiv API returned empty bodies and Semantic Scholar was blocked by the proxy, so no systematic paper sweep.)

## Academic papers
- Terminal-Bench paper, arXiv 2601.11868 (ICLR 2026), v1 2026-01-17 — https://arxiv.org/html/2601.11868v1 . Readable text names Terminus 2 and Harbor; no Pi/OMP results seen (last 20k chars, incl. results tables, not read).
- badlogic/pi-terminal-bench — https://github.com/badlogic/pi-terminal-bench : Harbor adapter for Pi (`pi_terminal_bench:PiAgent`) on terminal-bench@2.0; README has no scores.
- Harness studies surfaced by title (not opened by this researcher): HarnessTax arXiv 2612.05657 (opened by leaderboards researcher, has Pi); Harness Engineering source-code study of eleven systems arXiv 2609.00006; When Agents Fail: Model or Harness arXiv 2610.32483; RealCLI arXiv 2610.22507; LongCLI-Bench arXiv 2602.14337; survey arXiv 2606.20683; Benchmarks as Software arXiv 2611.08417.

## Vendor / project self-reports
- No model launch post / model card found that reports scores "with Pi" or "with OMP" (only three searches; vendors not checked individually).
- OMP README (stored copy 2026-12-19) — https://raw.githubusercontent.com/can1357/oh-my-pi/HEAD/README.md : OMP is a fork of badlogic/pi-mono; MIT; site omp.sh; npm @oh-my-pi/pi-coding-agent; copyright Mario Zechner (2025), Can Bölük (2025–2026), Stencil Labs, Inc. (2026). "Every tool, benchmaxxed" table: Grok Code Fast 1 6.7% → 68.3%; Gemini 3 Flash +5 pp over str_replace; Grok 4 Fast −61% tokens; MiniMax pass rate 2.1x. No benchmark, task count, or date named; no numeric comparison with Pi/Claude Code/Codex.
- Composio, "Pi vs OMP (Oh My Pi Agent)", by Shrijal, 2026-09-01 — https://composio.dev/blog/pi-vs-omp : hard 30 set of tool-use tasks via Composio MCP router, DeepSeek V4 Flash, 900 s cap. Pi 20/30 (66.7%), OMP 17/30 (56.7%); both passed 16, failed 9; Pi-only 4, OMP-only 1. Median latency Pi 132.2 s, OMP 272.4 s (slowest of eight). Avg tokens Pi 558,885, OMP 742,283. Spend Pi $0.56, OMP $1.75; cost per success $0.028 vs $0.103. Others: Claude Code 16/30, Codex 16/30, DeepAgents 16/30, Hermes 15/30, OpenCode 14/30. Caveats: Pi at "high" reasoning not "max"; 24/30 Pi trials via DeepSeek first-party API rather than OpenRouter.
- Identity note: a search result lists the Pi repo as github.com/earendil-works/pi and Composio cites pi.dev; unverified whether this is the same project as badlogic/pi-mono.

## Aggregators beyond AA
- Composio Bench "Compare harnesses" — https://composio.dev/bench/compare/harnesses (© 2026, stored 2026-12-22). 30 stateful tool-use tasks, 8 harnesses, no OMP. DeepSeek V4 Pro: Command Code 18/30, Pi Agent 17/30, Hermes 17/30, Cline 17/30, Codex 16/30, DeepSeek 16/30, Claude Code 15/30, OpenCode 15/30. GPT-6 Astra (n=29): Cline 23, Codex 22, Hermes 22, Command Code 22, Claude Code 21, Pi 20, OpenCode 20. "Overall" section shows 0.0% placeholders.
- Leads not opened: Snorkel TB 2.0 leaderboard, HF harborframework/terminal-bench-2-leaderboard, Vals TB2, Composio "8 Best AI Agent Harnesses in 2026" (https://composio.dev/content/best-ai-agent-harnesses), Composio "Pi Agent vs OpenAI Codex" (https://composio.dev/blog/pi-agent-vs-codex).

## Artificial Analysis
- AA "mini-swe-agent vs Pi" — https://artificialanalysis.ai/agents/coding-agents/comparisons/mini-swe-agent-vs-pi : Coding Agent Index v2.1 (FrontierCode-AA 2.0, Terminal-Bench 4.1, SWE-Atlas-QnA-AA). GLM-5.3-Flash: Pi index 30; FrontierCode 15; TB4.1 27; SWE-Atlas 47; $0.41/task; 57.5 min/task; 106 turns; 11.4M tokens; cache hit 95%. GPT-6 Luna (Max) probable Pi row (ambiguous mapping): index 21, FrontierCode 19, TB4.1 8, SWE-Atlas 36, $0.11, 18.9 min, 5.59M tokens. No OMP page found.
