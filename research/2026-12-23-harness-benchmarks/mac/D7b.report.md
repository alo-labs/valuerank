Done. Wrote additions-only output to `d7-dimensions-b.md` (398 lines, 37 benchmark/update entries; parent `d7-dimensions.md` untouched). Scratch in `work/D7b/`.

**Advisor leads opened (all previously uncovered in D7):**
- HarnessSecurity-Bench (arXiv:2610.07639) — 6 harnesses on fixed GLM-5.2, 23 tasks/2,500 trials; auto-approve attack success 29.2%→95.6%.
- *Markdown Is Not a Firewall* (2611.27112) — 4 CLIs, 278-word rules file; Codex CLI 99.0→67.7% hidden tests.
- Pentesting baselines (2607.13085) — Codex/OpenCode/Pi on same GPT-5 on 104-task XBOW vs MAPTA/PentestGPT V2.
- AIDev as ONE dataset (hao-li/AIDev + AIDev-7.6M, 932,791 PRs/5 agents) with 9 agent-comparing papers grouped in one entry, incl. confirmed advisor IDs 2602.08915 (7,156 PRs), 2609.17598 (37,623 PRs, Codex revert 6.1% vs human 11.5%), 2612.17282 (11,345 refactor PRs).
- Greptile bench (50 bugs/5 tools, Greptile 82% catch), AIMultiple RevEval (309 PRs/4 tools, CodeRabbit 80.3 avg), Martian Code Review Bench (50 PRs/173 goldens; dashboard JS-unread via curl, numbers traced via withmartian repo + unflaw-bench ledger: Qodo Extended F2 65.1 top, CodeRabbit 51.1). Endor (200 tasks) and TestDino (11 agents) confirmed already in D7 — not repeated.

**Thin dimensions filled with scored entries:** mobile (MobileDev-Bench, 407 tasks, best ≤5.69%), game dev ×8 (GameLogicBench, GameCraft, SWE-Game, CEGame, GameEngineBench, GameDevBench, GameEvoBench, 3D GameDev Arena), DevOps-Gym (700+ tasks), scientific coding ×4 (SWE-bench Science, MedSWE, AInsteinBench, ReX-MLE AIDE/ML-Master/R&D-Agent), hybrid computer-use (RecreationBench 250 tasks; GPT-6 Astra 58.1%/2.8% full-pass), MCP ×2, context/retrieval ×2, reliability (RigorBench +41% process/+17% outcome; run-flip 42%), maintainability ×3 (SlopCodeBench best 14.8% checkpoints, SpaghettiCodeBench Token Tax, CodeThread −13.1%), SecureVibeBench (105 C/C++ tasks, best 23.8%), RoadmapBench, ProjDevBench.

**Captures:** read q27–q31 + and-01..and-06 (built-in browser capture, re-checked at end; no q42–q44/q52 files ever arrived). q31 snippets contain no scored security comparison — no entry claimed. FrontierHarness Arena capture logged as update-to-known only. All `###` entries carry URL, quoted raw headline lines, tier, vendor field, and read method; conflicts (e.g. GameDevBench 132 vs 333 tasks, Greptile/AIMultiple/Martian winners) recorded unreconciled. Closing sections list exact errors (Martian JS shell/API 404s, HF papers-by-ID 404s) and every query/API used.

<!-- tool calls: {"bash": 31} -->
