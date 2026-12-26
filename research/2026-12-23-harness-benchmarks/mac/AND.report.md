Done. Full results are in `andorra.md` (147 lines). Summary:

**Only one four-way benchmark exists (found): the FrontierHarness Arena lite pooled board** (arena.frontierharness.org, data in `/data/lite.json` + `/data/submissions.json`; corroborated by built-in browser captures and-01/and-02). The brief's unverified figure is **confirmed** from raw trial data: Andorra Code 0.1.23 scores **444/500 = 88.8%, $0.159/task, $0.180/pass — #1 of 30 by cost per pass**, 5th by pass rate. Same board: Pi 1.4.0 78.2% / $0.227, Codex CLI 0.164.0 79.6% / $0.249, Claude Code 2.1.308 78.4% / $0.364. Setup: 25 tasks × 4 attempts × 5 pooled models (GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3, all max effort) — a genuine same-model comparison (Tier A), with caveats recorded (Andorra's hosted Decision Model; self-run community submissions; 10 flagged passes scored as failures).

**Who makes it:** Andorra Labs, LLC. Traced via Arena PRs #29/#30/#32/#34/#37 (submitter `mchang-andorra`) → npm `@andorra-labs/code@0.1.23` → github.com/Andorra-Labs/Andorra-Code (closed-beta product; public repo is catalog/docs only) → andorracode.com / andorralabs.com. CLI names: `andorra` / `andorracode`.

**(B) Partial comparisons: none found** — Andorra is absent from Terminal-Bench (all 5 versions via Harbor API), SWE-bench, HF Harness Leaderboard, Vals, Artificial Analysis, Composio, OpenBench, and the full FrontierHarness Eval; full search/API log with counts is in the file, supporting "only the Arena."

**(C) Self-published:** homepage claims "92% at $0.026, highest/lowest of 23" (conflicts with the live board — recorded, not used as the result) and "165 of 200 solved on SWE-bench Verified, the most of the eight harnesses we ran" (other seven unnamed, so not creditable as a 4-way); plus a 50-task Andorra-One on/off ablation (45/50 both ways, −48.9% tokens, Tier F). Unreadable leads with exact errors (Bluesky 403, Lobsters bot wall, Harbor Hub 401, maker-blog 404s with API workaround) are listed in the file.

<!-- tool calls: {"bash": 35} -->
