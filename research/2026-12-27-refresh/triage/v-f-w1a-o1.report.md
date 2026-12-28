**Verdict: PASS** — report at `/Users/shafqat/projects/valuerank-lanes/run/v-f-w1a-o1.report.md`. No repository files edited (probes/reproduction ran on copies in `/private/tmp/o1-verify/`).

- **(1) Semantics — PASS.** `frontiercode20_value` (`build_aa_metrics.py:256-262`, call site `:317`) reads `frontiercode20`, falls back to `frontierCode20` iff the new value `is None`, never reads bare `frontiercode`. Probed both readers on all six required shapes plus four extras — 10/10 agree, including `{new: None, old: 0.42}` → 0.42 and `{new: 0.0, old: 0.42}` → **0.0 wins** in both.
- **(2) Test red on pre-fix — PASS.** The `nullnew` page asserts 0.42 (`test_build_aa_metrics.py:661,667`). With only the call site reverted in the `/private/tmp` copy, it fails `assert None == 0.42` (exit 1), and that test is the *only* failure in the file under the reverted copy — an isolated behavioural red, matching the lane report.
- **(3) Suites — PASS.** `.venv/bin/python -m pytest tests/test_build_aa_metrics.py tests/test_value_v3.py -q` → exit 0 (61 + 144 collected); bare-never-read and AutomationBench tests pass unchanged.
- **(4) Delta attribution — PASS.** Lane delta (before/after snapshots) is exactly helper + call site + `nullnew` lines; today's HEAD diff is byte-identical to the lane's after-snapshot. All other hunks (v5.1.1 labels, field renames, `frontierPhysics`, value_v3's 46-line diff at unchanged sha `0e0cd377…`) belong to the WBS 1.1/1.2 lanes.

One optional **Low (V-O1-1)**: no committed test guards the `{new: 0.0, old: 0.42}` case (probe-verified only) — a future `or`-based refactor would break it silently; exact one-page fix given in the report. O1 itself is closed.

<!-- tool calls: {"ctx_ls": 2, "ctx_read": 6, "bash": 18, "ctx_grep": 1, "write": 1} -->
