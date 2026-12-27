## Low-1 fix — report

**File changed (only owned file):** `tests/test_tb4_20261227.py`, test `test_tb4_20261227`
- `doc["cohortRows"]` confirmed in `data/tb4.json` as a dict keyed by model id, so `set(doc["cohortRows"])` compares ids directly (same pattern as the existing assertion).

**Diff** (file is untracked in this worktree, so shown as the added block after the existing `matchedN` assertion):
```diff
     assert doc["matchedN"] == len(expected)
+    # Low-1 literal pins (2026-12-27 build): independent of EXACT_ALIAS derivation above
+    assert doc["cohortN"] == 41
+    assert doc["rowsWithoutCostN"] == 0
+    assert set(doc["cohortRows"]) == {"claude-fable-5-2", "claude-opus-5-6", "claude-sonnet-5-6", "gemini-4-neon", "gpt-6.1-sol", "gpt-6.2-astra", "gpt-6.2-sol", "gpt-6.3-astra", "muse-ember-1-1-xhigh"}
```

**Red (pins bite on the Dec-17 build):** copied test + `git show HEAD:data/tb4.json` (`cohortN=38`, `rowsWithoutCostN=1`) into `/private/tmp/fw3c/` with relative paths preserved. Because the pre-existing date/`EXACT_ALIAS` assertions also differ in the old build and fire before the new pins, the temp copy only had those pre-existing date/derived assertions trimmed (temp copy only; real file untouched) so the failure lands on the new pin:
```
cd /private/tmp/fw3c && .../.venv/bin/python -m pytest -q tests/test_tb4_20261227.py
>       assert doc["cohortN"] == 41
E       assert 38 == 41
FAILED tests/test_tb4_20261227.py::test_tb4_20261227 - assert 38 == 41
1 failed
```
(Also observed pre-trim: the old build's differing cohort ids/dates fail earlier assertions.)

**Green:**
```
cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest -q tests/test_tb4_20261227.py tests/test_build_tb4.py
.......................................................                  [100%]
```
55 passed.

**Deviations:** none from the objective. Temp-copy trimming noted above was needed only to reach the new assertions in the red proof; the worktree test keeps all original assertions intact. No commit made; `data/tb4.json` and builders untouched.

**Open questions:** none.

<!-- tool calls: {"ctx_read": 1, "bash": 7, "edit": 1} -->
