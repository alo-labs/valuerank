Done. Report written to `/Users/shafqat/projects/valuerank-lanes/run/f2-w6-emit.report.md`.

**Files/symbols changed:** `tests/test_emit_docs_o127.py` only — added `test_o127_unlisted_passing_cell_does_not_support_stamped_route`. Fully stamped `end_user_report` route (`route-unlisted-pass`, `2030-03-04`) whose only matching cell is `status="passes"`, `listed=False`; asserts `_o127_carried_routes` and `report_cells_markdown` name the route id and date. No `valuerank/` changes.

**Red (mutated copy):** `/private/tmp/f2w6e/` (symlinks removed, `and cell.get("listed", True)` removed from copy's `emit_docs.py:1521`):
```
.venv/bin/python -m pytest -q tests/test_emit_docs_o127.py::test_o127_unlisted_passing_cell_does_not_support_stamped_route
→ FAILED ... AssertionError at tests/test_emit_docs_o127.py:140 (route not named)
```

**Green (real tree):**
```
.venv/bin/python -m pytest -q tests/test_emit_docs_o127.py
→ ......... [100%]  (9 passed)
```

Copy deleted. Deviations: none (retrospective coverage of existing real-tree behaviour, red demonstrated in mutated copy as instructed). Open questions: none.

<!-- tool calls: {"ctx_read": 2, "edit": 1, "bash": 3, "write": 1} -->
