## O1 fix report — FrontierCode 2.0 fallback on `None` in `build_aa_metrics`

### Files and symbols changed (owned files only)
- **`valuerank/build_aa_metrics.py`**
  - New helper `frontiercode20_value(page)` (after `clean_number`, ~L256): returns `page.get("frontiercode20")`, falling back to `page.get("frontierCode20")` when the new field is absent **or `None`** (`is None` check, so a legit `0` is preserved). Mirrors `value_v3.aa_fraction_leaves` (value_v3 L63/L72/L80: `frontiercode20` primary, `frontierCode20` fallback only when new is `None`). Bare `frontiercode` is never read.
  - `main()` metric: `clean_number(current.get("frontiercode20", current.get("frontierCode20")))` → `clean_number(frontiercode20_value(current))`.
- **`tests/test_build_aa_metrics.py`** — `test_main_frontiercode_fallback_old_spelling_and_bare_never_read`: added page `{"frontiercode20": None, "frontierCode20": 0.42}` (`nullnew`) and assertion `models["nullnew"]["metrics"]["frontierCode20"] == 0.42`. Existing `new`/`old`/`bare` assertions unchanged.
- `valuerank/value_v3.py` **not edited** (sha256 unchanged: `0e0cd377…`).

### Red (before fix)
```
.venv/bin/python -m pytest tests/test_build_aa_metrics.py::test_main_frontiercode_fallback_old_spelling_and_bare_never_read -q
```
→ `assert None == 0.42` at `tests/test_build_aa_metrics.py:667` (`AssertionError`), exit 1. Fails for the intended behavioural reason (absent-only fallback returned `None`), not an import/syntax error. Prior `new`/`old` assertions passed up to that point.

### Green (after fix)
```
.venv/bin/python -m pytest tests/test_build_aa_metrics.py tests/test_value_v3.py -q
```
→ exit 0, **205 passed** (61 in `test_build_aa_metrics.py` + 144 in `test_value_v3.py`), 1 pre-existing `RuntimeWarning` in `test_value_v3.py::test_module_entry_point` (unrelated). The "bare `frontiercode` never read" assertion (`bare` page → `None`) and the sibling `test_main_automationbench_reads_new_field_only` still pass unchanged.

### Deviations / notes
- Implemented as a small named helper (`frontiercode20_value`) rather than an inline conditional, per "Prefer a small shared rule mirroring value_v3"; the helper is local to `build_aa_metrics.py` and `value_v3.py` was not touched (no cross-module import added).
- Both owned files already carried uncommitted WBS 1.1/1.2 changes on entry (worktree was dirty across many lanes). Acceptance "git diff shows only this change" was verified **incrementally**: I snapshotted `git diff` of the two files before editing (`/tmp/o1-before.diff`, 210 lines) and after (`/tmp/o1-after.diff`); the delta between them is exactly the helper + call-site swap and the `nullnew` test page/assert (plus hunk-offset/index-line shifts). No other lines in either file were touched by this lane.

### Open questions for the Orchestrator
- None.

<!-- tool calls: {"ctx_read": 11, "bash": 10, "ctx_grep": 1, "edit": 3} -->
