F1 and F2 fixed. Full report: `/Users/shafqat/projects/valuerank-lanes/run/f-w6-emit.report.md`

**F1 — `_o127_carried_routes` (`valuerank/emit_docs.py:1509-1536`)** now mirrors `plan_admission.check_routes` :513/:515/:520: skips kinds not in `plan_routes.REPORT_KINDS` (module already imported at `:17`), keeps only cohort models (`scores["models"]`) and skips routes with none left, names a route if any remaining cohort model lacks a passing cell on its plan; all-reports-`admittedOn` condition kept; docstring updated.

**Red** (`.venv/bin/python -m pytest -q tests/test_emit_docs_o127.py`, tests added first): 5 passed, 3 failed for the intended reasons — `route-assumption` and `route-departed` wrongly named, `route-two-family` wrongly suppressed.

**Green** (`.venv/bin/python -m pytest -q tests/test_emit_docs_o127.py tests/test_emit_docs_units.py`): exit 0, **57 passed** (8 o127 + 49 units); the 5 pre-existing o127 tests still pass.

**Live registry unchanged:** probe on copies of `plan_cost_routes.json` + `scores.json` (no `data/plan_routes.json` exists; that's the file `Facts.routes_document` reads) — before `NAMED []`, after `NAMED []`, outputs byte-identical. The 3 stamped routes are all `end_user_report` with cohort models and passing cells.

**F2:** record corrected in the report — the present-tense O136 clause was removed from `AGENTS.md` because it's now false; E367's new sentence carries the change. `AGENTS.md` not edited.

**Files changed (owned only):** `valuerank/emit_docs.py` (function + docstring), `tests/test_emit_docs_o127.py:98-131`, and the report above. Deviations (registry filename, import via existing `plan_routes` module) noted in the report. No open questions.

<!-- tool calls: {"ctx_read": 7, "ctx_grep": 1, "bash": 13, "edit": 2, "write": 1} -->
