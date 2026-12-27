# v-f2-w6-docs — Verifier recheck (Ember 1.1 Max, pinned; read-only except this report)

Brief: `/Users/shafqat/projects/valuerank-lanes/run/f2-w6-docs.md` (low-tier fix: E368/E370 unsupported citations, E375 alternative). Fixer report: `research/2026-12-27-refresh/triage/f2-w6-docs.report.md`. Prior Verifier: `research/2026-12-27-refresh/triage/v-f-w6-docs.report.md`. Probes only in a real copy under `/private/tmp/vf2w6d/` (0 symlinks; deleted at end, verified absent). No worktree writes besides this report and the instructed test run.

## (1) E368 and E370 Alternative bullets — citations removed, otherwise unchanged

- E368 `research/2026-10-19-methodology-codesign/ledger.md:3294`: `- Alternative: keep v1.x. Not available: AA publishes only v1.5, so no v1.x score exists to read (PLAN E368).` — the `` `research/2026-12-27-refresh/notes/decisions.md` D-E376 acceptance log `` citation flagged by the prior Verifier (`v-f-w6-docs.report.md` check (1)+(2)) is gone; the E368 section (lines 3290–3295) contains no `D-E376` and no `decisions.md` at all. Core sentence and `(PLAN E368)` retained verbatim per the fixer report. Correctness of keeping only PLAN: PLAN rev 50 E368 row (`research/2026-12-27-refresh/PLAN.md:95`) states “AA publishes only v1.5; O8; no transfer across versions” in its why-column and names no separate source path for that claim, so no substitute citation was invented. D-E376 does not support E368: `research/2026-12-27-refresh/notes/decisions.md:10-13` is the aicd sixth-column decision (its Alternative at `:13` is about including that column), never mentioning E368.
- E370 `ledger.md:3305`: `- Alternative: not retaining the stubs listed (drop them from the cohort). Not stated in PLAN; the plain alternative of not doing E370 applies (PLAN E370).` — the D-units citation is gone from the Alternative bullet; rest unchanged from the prior Verifier's description. D-units (`decisions.md:19-22`) supports only the preceding unit note (fraction storage; its own alternative at `:22` is fraction-vs-percent), not stub retention — removal correct. The legitimate `Note (decisions D-units, WBS 3d)` bullet in the same section (unit: fraction) is correctly retained; only the Alternative bullet was stripped, so the fixer's test scoping to the Alternative line (`tests/test_wbs6_docs_2026_12_27.py:81-82`) rather than the whole section is the right call, not a weakening. Severity: none.

## (2) E375 Alternative bullet states PLAN rev 50's alternative truthfully

- `ledger.md:3331`: `- Alternative: retire the DeepSeek 1017 route (\`opencode-go-deepseek-v4-1-flash-1017-dollar-limit\`) instead of keeping it at \`capturedOn\` 2026-11-11 as possibly-superseded; both DeepSeek snapshots are outside the cohort, so no ranked value moves (research/2026-12-27-refresh/PLAN.md E375: "alternative: retire the route").`
- PLAN rev 50 (`PLAN.md:1`, E375 row at `PLAN.md:102`, read directly): “`opencode-go-deepseek-v4-1-flash-1017-dollar-limit` is kept at `capturedOn` 2026-11-11 … it publishes `expiry_status` "possibly-superseded" … (disposition in the decision list; alternative: retire the route; both DeepSeek snapshots are outside the cohort, so no ranked value moves)”. Ledger bullet matches in substance and in the quoted tail; the fixer-chosen negation (“not re-capturing the confirmed unchanged routes”) identified by the prior Verifier is gone.
- Route id exists exactly once in `data/plan_cost_routes.json` (`routes[].id == "opencode-go-deepseek-v4-1-flash-1017-dollar-limit"`, `capturedOn == "2026-11-11"`, provider OpenCode, plan OpenCode Go) — no invented id. The Choice bullet at `ledger.md:3329` is untouched in content: it still carries the kept-route disposition, the inline “(alternative: retire the route; …)” parenthetical, and ends with the F3-corrected citation and the `"OpenCode" record provider` vs `"OpenCode Go (O198)" search label` distinction. Severity: none.

Residual nit (Low, test-only): the E375 assert (`tests/test_wbs6_docs_2026_12_27.py:83-84`) pins only `"retire"` and `"DeepSeek 1017"` on the Alternative line, not the full route id or `capturedOn` clause. It satisfies the brief's wording (“mentions retiring the DeepSeek 1017 route”) and the bullet itself is fully verified above, but a future edit could garble the route id without going red.

## (3) Ledger prefix byte-identical; no other line changed by this fix

- `git show HEAD:research/2026-10-19-methodology-codesign/ledger.md` (3279 lines) vs worktree: lines 1–3279 byte-identical (verified programmatically, splitlines with keepends). `git diff HEAD --numstat` on the ledger: `72 insertions, 0 deletions` — a single pure-append hunk after line 3279 (`## The 2026-12-27 refresh …` at `:3281`).
- Within the appended block, the three f2 bullets sit at the exact lines the prior Verifier recorded for their pre-fix versions (E368 `:3294`, E370 `:3305`, E375 `:3331`); neighbouring bullets match the prior Verifier's quoted text (e.g. E376 Alternative still legitimately cites D-E376 at `:3336` — the only `D-E376` left in the file; E371/E373/E374/E377 unchanged). Caveat, noted not penalised beyond Low: because the whole refresh block is uncommitted, `git diff HEAD` alone cannot isolate f2's three-line change from the earlier w6 append; the “otherwise unchanged” verdict rests on the line-by-line comparison against `v-f-w6-docs.report.md` above, which shows exactly the three prescribed edits and nothing else. Severity: none (prefix), Low (isolation method only).

## (4) Tests: green in real tree, red on mutation in copy

- Real tree: `.venv/bin/python -m pytest -q tests/test_wbs6_docs_2026_12_27.py` → `6 passed`, exit 0 (run before and after the copy probe; worktree intact).
- Copy (`/private/tmp/vf2w6d/`, real `cp -r` of `valuerank data tests docs research .venv`, 0 symlinks): baseline `6 passed`, exit 0.
- Mutation in the copy only: restored the removed citation on the E368 Alternative line (`… (PLAN E368; \`research/2026-12-27-refresh/notes/decisions.md\` D-E376 acceptance log).`) → `1 failed, 5 passed`, exit 1, failing at the intended assert `"D-E376" not in alt368[0]` (`tests/test_wbs6_docs_2026_12_27.py:79`) — the same failure signature the fixer reported for its red run. Copy deleted afterwards; `ls /private/tmp/vf2w6d` confirms absent, and the real-tree ledger still has exactly one `D-E376` (the legitimate E376 bullet at `:3336`).
- Fixer red/green reporting is therefore independently corroborated: red at `:79` for the intended behavioural reason, green `...... [100%]` (6 passed) matching the fixer report. Severity: none.

## Findings

| # | Severity | Evidence |
|---|---|---|
| 1 | Low (test-only) | E375 assert pins substrings only, not route id / `capturedOn` (`tests/test_wbs6_docs_2026_12_27.py:83-84`); bullet text itself verified true at `ledger.md:3331` vs `PLAN.md:102` and `data/plan_cost_routes.json`. |
| 2 | Low (method) | f2-vs-HEAD isolation rests on prior-Verifier line comparison, not a committed intermediate (`git diff HEAD` = 72+/0− whole-block append); all compared lines match. |

No Critical, High or Medium findings. All three prescribed bullet corrections landed exactly; the E375 swap to PLAN's stated alternative is truthful and route-checked; the ledger prefix is byte-identical to HEAD.

## Rung assessment (Fixer f2-w6-docs, Ember 1.1 Minimal, low tier)

Strengths: minimal, exactly-scoped edits to the three named bullets only; correct judgment to cite nothing beyond `(PLAN E368)` when PLAN names no source path; correct Alternative-line scoping of the E370 assert (preserving the legitimate D-units note); honest red-then-green TDD with a reproducible failure signature at `test_wbs6_docs_2026_12_27.py:79`, now independently reproduced by mutation. Weaknesses: E375 test assert is substring-loose (route id unpinned); red/green and “otherwise unchanged” claims lean on the uncommitted prior state rather than a diffable snapshot — both Low and neither affects the ledger content. Nothing outside owned files was touched (ledger + test file only; E375 Choice at `:3329` intact).

**Score: 5/5.**

Bottom line: PASS
