**Verdict: PASS** — report written to `/Users/shafqat/projects/valuerank-lanes/run/v-f-w3c-low.report.md`; probes only under `/private/tmp/vfw3c/`.

1. **Pins present/correct — PASS**: `tests/test_tb4_20261227.py:23-25` pins `cohortN==41`, `rowsWithoutCostN==0`, and the 9 literal cohort ids, exactly matching `data/tb4.json` (41/0/9).
2. **Pins bite individually on HEAD data — PASS**: isolated temp probes with `git show HEAD:data/tb4.json` (38/1, differing ids) and earlier assertions bypassed in temp only each failed: `assert 38 == 41`, `assert 1 == 0`, cohortRows `AssertionError` (HEAD-only `claude-opus-5-5, gemini-4-carbon, muse-ember-xhigh` vs current-only `claude-opus-5-6, claude-sonnet-5-6, muse-ember-1-1-xhigh`).
3. **No original assertion removed/weakened — PASS**: diff vs pre-fix copy in `/private/tmp/vw3c/probe/` is additions-only (+4 lines); lines 10–21 intact verbatim.
4. **Tests pass — PASS**: `.venv/bin/python -m pytest -q tests/test_tb4_20261227.py tests/test_build_tb4.py` → 55 passed.
5. **Scope/sha — PASS**: `data/tb4.json` sha256 still `debb27d9…23da`; only owned test file touched by this lane (mtime/scope evidence in report).

**Objections: none** (no Critical/High/Medium/Low).

<!-- tool calls: {"ctx_read": 3, "bash": 9} -->
