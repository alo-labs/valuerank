# Verifier report — low fix `f2-w6-emit` (Triager Low F2, `t-w6-emit-r2`)

Verifier: Ember 1.1 Max (pinned), read-only except this report.
Fixer report under test (not trusted):
`research/2026-12-27-refresh/triage/f2-w6-emit.report.md`.
Contract: Triager-accepted Low F2 in
`research/2026-12-27-refresh/triage/t-w6-emit-r2.report.md` — "add one test to
`tests/test_emit_docs_o127.py`. Use a fully stamped `end_user_report` route for a
cohort model whose only matching cell is `status: "passes"`, `listed: False`.
Assert that the O127 sentence names the route id and date. Change no code, and
run only `test_emit_docs_o127.py`." No code change under `valuerank/` by this
fixer; `emit_docs.py` carries only the earlier accepted O127-predicate edits
(`f-w6-emit.report.md`, verified r2 in `v-w6-emit-r2.report.md`).

## Verdict: PASS — fixer score 5/5

## Findings

- **Critical:** none.
- **High:** none.
- **Medium:** none.
- **Low:** none blocking. One record note, not a deduction: the in-tree fixer
  report's first line names the byte-identical copy at
  `/Users/shafqat/projects/valuerank-lanes/run/f2-w6-emit.report.md` (`diff`:
  identical, 19 lines) and the in-tree body itself states the file changed,
  the red, and the green — substantively complete where it sits. This matches
  the Triager r2 disposition of the same pattern (F1 rejected) and is not
  re-raised as an objection.

## Checks performed

### 1. The new test is exactly the Triager's F2 recipe — PASS

`tests/test_emit_docs_o127.py` now holds 9 tests (was 8 at r2); the new one is
`test_o127_unlisted_passing_cell_does_not_support_stamped_route` (:133–144):

- `unlisted_pass = cell(status="passes")` then `unlisted_pass["listed"] = False`
  — the route's **only** matching cell, plan/model matching the route.
- `route("route-unlisted-pass", ["2030-03-04", "2030-03-04"])` — the existing
  helper builds a `valueMultipleKind: "end_user_report"` route over the cohort
  model `gpt-6.2-sol` with every report carrying `admittedOn` (fully stamped).
- Asserts the O127 surface names id and date: `_o127_carried_routes` contains
  an item holding **both** `route-unlisted-pass` and `2030-03-04` (:140), and
  `report_cells_markdown` text contains the id, the date, and `O127`
  (:142–144). The direct-helper assertion goes one step beyond the Triager's
  minimal recipe (id+date in the *same* carried item); it strengthens, not
  weakens, the check.

The other 8 tests are the r2 set unchanged in name and effect (their green is
shown under §3/§4); the distinct date `2030-03-04` (vs `2030-01-15` elsewhere)
isolates this fixture.

### 2. No `valuerank/` change by this fixer — PASS

- Timestamps: `valuerank/emit_docs.py` 20:28:47 (the earlier `f-w6-emit` edit,
  before Triager r2 at 20:35:22) vs `tests/test_emit_docs_o127.py` 20:35:40 and
  the f2 report 20:36:57. Only the test file post-dates the Triager contract.
- Content: `_o127_carried_routes` is exactly as r2 verified it — passing key at
  `:1521` still `status == "passes" and cell.get("listed", True)`, mirroring
  `plan_admission.py:510`. The `git diff` on `emit_docs.py` shows only the
  earlier accepted O127 function/sentence (plus pre-existing lane wording
  hunks), nothing attributable to f2.

### 3. Real tree green — PASS

```
$ .venv/bin/python -m pytest -q tests/test_emit_docs_o127.py
.........                                                                [100%]
9 passed in 0.04s
```

Matches the mandated expectation (9 passed) and the fixer's claim.

### 4. Mutation: removing the `listed` conjunct turns only the new test red — PASS

Real copy under `/private/tmp/vf2w6e/` via rsync (`.git`/`.venv` excluded;
`find -type l` empty — no symlinks in the copy; run with the real tree's venv
interpreter by absolute path). Baseline in the copy: 9 passed. Removed
`and cell.get("listed", True)` from `valuerank/emit_docs.py:1521` in the copy
only:

```
.......F.                                                                [100%]
FAILED tests/test_emit_docs_o127.py::test_o127_unlisted_passing_cell_does_not_support_stamped_route
tests/test_emit_docs_o127.py:140: AssertionError   (assert False — route omitted from carried)
```

Exactly 1 failed, 8 passed; the failure is the intended one (unlisted passing
cell now counts as supporting, route wrongly suppressed) at the same line the
fixer reported (:140). Restoring the conjunct in the copy returned 9 passed.
The real tree's `:1521` was verified untouched throughout. Copy deleted
(`ls /private/tmp/vf2w6e` → No such file or directory).

### 5. Assertion is meaningful — PASS

- Omission: proven by §4 — with the route wrongly omitted, :140 fails.
- Wrong naming: assertions are literal substring checks for the exact id
  `route-unlisted-pass` and exact date `2030-03-04` (conjunctively, in one
  carried item, at :140; again in the markdown text at :142–143). A differently
  named route or date fails them by construction; in this one-route/one-cell
  fixture neither string occurs anywhere else in the output.
- Discrimination: control probe — the identical fixture with `listed=True`
  yields `carried == []`, while `listed=False` yields
  `['route-unlisted-pass (admitted 2030-03-04)']` and text naming id+date+O127.
  So the test isolates the F2 conjunct, not generic stamped-route naming
  (already covered by the failing-cell test).

## Fixer report accuracy

Every checkable claim in `f2-w6-emit.report.md` reproduced: test-only change,
one new test with the stated stamps, red at :140 in a mutated copy, 9 passed
in the real tree, copy deleted. The "retrospective coverage, red in mutated
copy" framing is accurate — the underlying code was already correct (r2), so
no pre-fix tree red exists; the mutation red is the correct demonstration.

Bottom line: PASS (5/5). The r2 Low F2 coverage gap — the `listed` conjunct
at `emit_docs.py:1521` removable with all tests green — is closed.
