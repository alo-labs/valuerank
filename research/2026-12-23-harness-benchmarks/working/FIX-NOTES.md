# FIX lane scratch notes (started 06:17 AEDT)
## Finding 1 (aarora79) — fetched raw 06:18-06:19 AEDT, generic UA, curl -sSL
- https://raw.githubusercontent.com/aarora79/agentic-coding-harness-benchmarks/main/docs/agentic-coding-swe-comparison-swe3.md (14754 B)
- slide html: docs/slides/agentic-coding-benchmarks-presentation.html lines 899-903 quote "Same model, same 21 v2 tasks" omp/pi table: opus-5 82.83 $11.95 | 77.62 $5.83; sonnet-5 76.97 $4.67 | 72.53 $2.31; haiku-4-5 56.18 $0.76 | 57.26 $0.54. Line 910 sources: harness-omp-swe3.md and results-swe3-v2.md.
- results-swe3-v2.md (docs/): line 1-3: "Three models ... on the **pi** harness" ; line 15-17 leaderboard 77.62 / 72.53 / 57.26 ; $/task 5.83/2.31/0.54 ; line 3: "18 models, 21 tasks" (conflict with README 24 models)
- harness-omp-swe3.md (docs/): omp v2 table, claude-opus-5 82.83 21/21 run cost $251.04; sonnet-5 76.97 $98.10; haiku-4-5 56.18 $16.06
- verify-boards-2 said docs/metrics/harness-delta-swe3.json 404 at metrics/ path (WRONG PATH). Real path docs/metrics/harness-delta-swe3.json = HTTP 200, 8341 B, Pi vs Claude Code (win_tally pi/claude-code).
- Arithmetic check: 251.04/21=11.954; 122.33/21=5.825; 98.10/21=4.671; 48.61/21=2.315; 16.06/21=0.765; 11.24/21=0.535 (my arithmetic)
## Finding 1 result: CONFIRMED (pinned commit abdc7c80f5af74f797152fd93244e8cec927150b, main HEAD 2026-12-02)
- run-summary.json (raw.githubusercontent @SHA): claude-opus-5 pi 77.62 (mean_cost 5.83) / omp 82.83 (11.9543); sonnet-5 pi 72.53 (2.31) / omp 76.97 (4.6715); haiku-4-5 pi 57.26 (0.54) / omp 56.18 (0.7648). All 21 tasks same set both harnesses. judge openai.gpt-5.6-sol codex-exec high.
- Local copies: work/FIX/rs-*.json ; docs in work/FIX/aarora-docs_*.md ; slide html aarora-docs_slides*.html lines 899-903.
- Path fix: harness-delta is at docs/metrics/harness-delta-swe3.json (HTTP 200, 8341 B, Pi vs Claude Code). Verify round 2 probed metrics/ (wrong path) -> 404.
- Model-name caveat kept: upstream AWS sample says placeholders; fork files carry no such notice (known report line 38/49).
## Finding 3
- HarnessRank runs.js (work/FIX/hr-runs.js, HTTP 200 4520B): 4 rows gpt-5.5 medium, TB2.1 89 tasks: Pi 0.759551 (run 5, rank1), Oh My Pi 0.741573 (5, rank2), Opencode 0.726592 (3, rank3), Codex 0.711610 (3, rank4). Homepage banner id=empty-runs has static hidden attr.
- Minervini (work/FIX/mini-page.html, HTTP 200 62408B; datePublished 2026-04-28): "17 model-quants × 5 harnesses × 16 tasks = 1360 runs" (line 301); marginals over 10 Q4 models = 160 cells per harness: pi 123/160, qwen 120/160, claude 106/160, opencode 102/160, aider 100/160. Q8 sweep for 7 sub-50B models.
## OMP/Pi adjudication (06:37)
- scan3-orig.json = per-row cell + inventory harness-line hits (rows-orig.json = 390 counted rows).
- OMP rows adjudicated YES (cell or own inventory harness line names OMP as contestant):
  16 FrontierHarness; 17 HF Harness Leaderboard (roster line 170 + known report §2 OMP column); 33 MiniMax Code; 53 Composio Kimi K3 posts;
  59 headless-harness-bench; 86 Harness Index; 93 narwhrl (inv 2429 'oh-my-pi 19.5.1'); 111 Strands; 115 YouTube (known) Pi/OpenCode/OMP;
  123 Firment; 126 AI Tech Insights; 153 Qwen3.6 LB; 275 Hangar; 332 aarora79 (moves to Tier A); 417 OpenRouter; 487 NaC-L; 96 Orbi Pi-vs-OMP; 82 tufantunc (inv 2143 'omp $0.0905' result row - CHECK)
- OMP rows NO: 52 Composio Bench (only 'pi-vs-omp' URL/'omp report' text); 72 Efraingaray (own list has no OMP; Hangar shares a traced URL); 116-120 YouTube others (own lines: no OMP); 164 Terminal-Bench ('No Pi/OMP label'); 
- Composio DeepSeek V4 Flash (known §2 row): NOT a counted row; URL is traced inside row 53 block; numbers only in known report.
- SoL-Pi (arXiv:2609.20519) Table 1 (fetched work/FIX/sol-pi-html.html, arxiv.org/html/2609.20519v1, 272059B): rows Codex [30] 34.738; OpenSquilla [31] 24.506; "Oh-My-Pi [32] GPT-5.6 Sol ... Avg. Score 26.921"; OpenCode [33] 29.552; Oh-My-Opencode [34] 38.523; Pi [35] 44.833; SoL-Pi rows. => OMP IS a scored Table 1 contestant (same model GPT-5.6 Sol). Count OMP YES for SoL-Pi row 38.
- Composio DeepSeek V4 Flash page (work/FIX/composio-dsv4flash.html, 332771B): table "Pi Agent 66.7% ... OMP 56.7% 272.4s $0.103 ..." => OMP contestant, but this page is NOT its own counted row in report-final (only traced in Composio row 53 block). Decision: Composio DeepSeek test is a known-report item not counted separately -> state in Pi/OMP section as a named test but the counted row is row 53 (inventory traces the URL).
