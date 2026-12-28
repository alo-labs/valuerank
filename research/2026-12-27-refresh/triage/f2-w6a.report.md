Fixed R2-F1 in `tests/test_draft_r249.py:139` (`test_f2_pinned_facts_present`): replaced FrontierPhysics regex assert with `assert "FrontierPhysics (54 tasks" in body`. Draft untouched.

TDD evidence (in real copy at `/private/tmp/f2w6a/`, since deleted): mutated every `FrontierPhysics (54 tasks` → `(XX tasks` and all `FrontierPhysics…54` → `XX` in copied `draft-r249.src.md`. Old regex still matched (`FrontierPhysics XX (sampling n = 54`), proving the loophole, while the new test failed with `AssertionError: assert 'FrontierPhysics (54 tasks' in body`.

Green: `.venv/bin/python -m pytest -q tests/test_draft_r249.py` → 12 passed.

Full report with commands/outputs: `/Users/shafqat/projects/valuerank-lanes/run/f2-w6a.report.md`. No deviations or open questions.

<!-- tool calls: {"ctx_read": 2, "bash": 9, "edit": 1, "write": 1} -->
