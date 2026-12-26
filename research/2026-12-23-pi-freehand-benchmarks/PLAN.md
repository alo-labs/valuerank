# Plan: benchmarks comparing Pi with Pi --freehand (2026-12-22)
Owner ask (16:59 UTC): "Now search for all benchmarks that compared Pi vs Pi --freehand".
Smallest useful result: a short list of every benchmark that scores both plain Pi and Pi --freehand (pass rate, cost, time where given),
author-published results kept apart from independent ones; or "none found" with what was searched. Posted as soon as it is useful.
Verify: each number quoted from its raw source line; every source URL opened.

Mac workspace W=/Users/shafqat/projects/pi-freehand-benchmarks (prompts here are copies). Launcher: launch.sh copied from ../harness-benchmarks
with W changed (pirun, sandbox, --report, retries, --freehand). Read-only use of ../harness-benchmarks and ../omp-benchmarks.

Lanes (parallel, Pi only):
- ADV  Advisor: Pi --freehand, omniroute/claude/claude-opus-5-6, thinking high (Advisor ladder rung 1, medium context). Reviews this plan -> ADVISOR.md. ~10 min.
- F0   identity: what seandavi/pi-freehand is, what --freehand changes, other names, link to microsoft/FreeHand; any benchmark the author published -> f0-identity.md
- F1   search: every benchmark scoring both Pi and pi-freehand / Pi --freehand anywhere on the web, GitHub, HN, Reddit, papers, boards -> f1-search.md
- F2   Freehand (Microsoft) vs Pi results already found by the harness thread, re-read from primary sources -> f2-freehand-vs-pi.md
  F0-F2: Pi --freehand, omniroute/ember-1.1-free, thinking max (Claude ladder medium tier, rung 1). ~25-35 min each.
- Built-in browser captures by the Mac helper (Pi cannot drive it): search pages listed in MAC-BRIEF.md -> captures/.
Then: Orchestrator reviews outputs against sources; a follow-up lane only if F0 reveals other names or leads.
