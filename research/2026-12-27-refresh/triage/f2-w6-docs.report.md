**Files/symbols changed**
- `research/2026-10-19-methodology-codesign/ledger.md` — Alternative bullets of E368, E370, E375 only (E375 Choice at ~3329 untouched).
- `tests/test_wbs6_docs_2026_12_27.py::test_ledger_e367_e379_under_v3140_draft_r249_heading` — added section-scoped asserts.
- Report: `/Users/shafqat/projects/valuerank-lanes/run/f2-w6-docs.report.md` (exact before/after).

**Changes**
1. E368: removed `` `research/2026-12-27-refresh/notes/decisions.md` D-E376 acceptance log ``; kept `(PLAN E368)`. PLAN E368 row names no separate source path for “AA publishes only v1.5”.
2. E370: removed `` `research/2026-12-27-refresh/notes/decisions.md` D-units ``; rest unchanged.
3. E375: replaced fixer-chosen negation with PLAN E375’s stated alternative — “retire the DeepSeek 1017 route (`opencode-go-deepseek-v4-1-flash-1017-dollar-limit`) instead of keeping it at `capturedOn` 2026-11-11 as possibly-superseded; both DeepSeek snapshots are outside the cohort, so no ranked value moves (research/2026-12-27-refresh/PLAN.md E375: "alternative: retire the route")”.

**Red**
Command: `.venv/bin/python -m pytest -q tests/test_wbs6_docs_2026_12_27.py` (tests added first)
Observed: `FAILED test_ledger_e367_e379_under_v3140_draft_r249_heading` — AssertionError at new assert `"D-E376" not in alt368[0]` (`tests/test_wbs6_docs_2026_12_27.py:79`), intended behavioural reason.

**Green**
Same command after edits: `...... [100%]` (6 passed).

**Ledger prefix check**
`git diff HEAD -- …/ledger.md` shows a single pure-append hunk after line 3279, 0 deletions vs HEAD; lines 1–3279 byte-identical.

**Deviations / open questions**
None.

<!-- tool calls: {"ctx_read": 3, "ctx_grep": 1, "bash": 4, "edit": 2, "write": 1} -->
