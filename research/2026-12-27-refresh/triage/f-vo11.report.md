**Report — Low V-O1-1 (RETROSPECTIVE COVERAGE)**

Files/symbols changed:
- `tests/test_build_aa_metrics.py` only: added `test_main_frontiercode_zero_new_value_wins_over_old_spelling(world)` before `test_main_automationbench_reads_new_field_only`. One-page fixture (`world.write/page/run`, same harness as neighbouring `test_main_frontiercode_fallback_old_spelling_and_bare_never_read`): single entry `zero` with page `{"slug":"zero","frontiercode20":0.0,"frontierCode20":0.42}`, asserting `models["zero"]["metrics"]["frontierCode20"] == 0.0`. Docstring labels it retrospective coverage for V-O1-1 and states the `is None` (never `or`) rationale.
- No change to `valuerank/` (code already correct: `frontiercode20_value` at `valuerank/build_aa_metrics.py:256-262` uses `is None`).

Red / mutation probe (not TDD — code was already correct, so the test passes on real code by design):
- Copied `valuerank/build_aa_metrics.py` to `/private/tmp/bam_mutant.py`, replaced the fallback with `return page.get("frontiercode20") or page.get("frontierCode20")` in the copy only.
- A `PYTHONPATH` overlay attempt was shadowed by cwd (`valuerank` resolved to the real package), so the probe instead ran a throwaway script (`/private/tmp/mutation_probe.py`) importing the mutant module and replicating the new test's one-page `main()` scenario against it. Observed failure:
  ```
  mutant frontierCode20 = 0.42 (test expects 0.0)
  AssertionError: assert 0.42 == 0.0
  MUTANT_PROBE_EXIT:1
  ```
  This proves the test is non-vacuous: an `or`-fallback refactor breaks it behaviourally (0.0 treated as missing → 0.42).

Green:
- `.venv/bin/python -m pytest tests/test_build_aa_metrics.py -q` → `.............................................................. [100%]`, `GREEN_EXIT:0` (62 passed, incl. the new test).

Deviations from plan:
- Mutation probe used a throwaway script importing the `/private/tmp` mutant copy rather than `PYTHONPATH`, because the cwd package shadowed `PYTHONPATH` (verified via `b.__file__`). No owned-file or repo-code deviation. The source report file was read via `bash cat` because it sits outside the lean-ctx project root.

Open questions: none.

<!-- tool calls: {"ctx_read": 3, "ctx_grep": 1, "bash": 6, "edit": 1} -->
