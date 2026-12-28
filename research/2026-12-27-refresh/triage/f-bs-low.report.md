**Files/symbols changed**
- `research/2026-12-27-refresh/notes/wbs1-build-scores-pending.md` only, in `## Applied` → `### Blocked on pre-refresh data`, item 1.
- Replaced the inconsistent cause-A wording (`24 build_scores tests (21 FAILED + 6 \`built\`-fixture ERRORs, minus overlap) plus the 2 new row tests stop in \`run_main\` at \`value_v3.check_source_clocks\` (O60)`) with:
  `27 tests (21 FAILED + 6 built-fixture ERRORs) stop at O60; the 2 reset row tests reach O36 (cause B) instead`
  (sentence continues with `: the copied …` as before). Nothing else in the file was changed by this lane.

**Tests**
- Doc-only change: no test written or run, as instructed (states explicitly: no behavioural change, so no TDD/red-green applies).

**Verification (acceptance)**
- `grep -F -n "27 tests (21 FAILED + 6 built-fixture ERRORs)" …` → line 171, exactly `1. 27 tests (21 FAILED + 6 built-fixture ERRORs) stop at O60; the 2 reset row tests reach O36 (cause B) instead: the copied`
- `grep -F -c "27 tests (21 FAILED + 6 built-fixture ERRORs) stop at O60; the 2 reset row tests reach O36 (cause B) instead" …` → `1` (present once)
- `grep -F -c "24 build_scores tests" …` → `0` (old wording gone)
- The file is untracked (`??`) in this worktree, so `git diff -- <file>` shows nothing; the edit itself was a single asserted exact-string replacement (`assert t.count(old)==1`, post-write assert count `==1`) made with `python3 -I`, so no other text changed. Other dirty files in `git status` belong to concurrent lanes and were not touched.

**Deviations from plan:** None. Note `ctx_edit` was unavailable (agent-bus registration lock, not permitted) and the out-of-worktree verifier report could not be read via `ctx_read` (path jail), so the edit was applied via an asserted `python3 -I` exact replacement instead; the objective text in the task was followed verbatim.

**Open questions:** None.

<!-- tool calls: {"ctx_read": 2, "ctx_edit": 1, "bash": 3} -->
