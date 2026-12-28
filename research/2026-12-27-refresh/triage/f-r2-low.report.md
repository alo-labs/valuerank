**Report (Low R2 — `expected_gate.json` basis clause)**

- **Files/symbols changed:** `research/2026-12-27-refresh/prices/expected_gate.json` only — `claude-sonnet-5-6` row `basis` string (≈line 39). Replaced clause `only the base row's input excess happens to round at 2x, the low/medium/high rows do not` with `the base and high rows' input excesses happen to round at 2x within the gate's relative tolerance, low/medium do not`. Rest of string unchanged.
- **Red:** N/A — doc-text-only change, no behaviour/test per instructions (`no test` specified). No test evidence invented.
- **Green / verification commands:**
  - `python3 -c "import json; json.load(open('research/2026-12-27-refresh/prices/expected_gate.json'))"` → `parse ok`.
  - Clause count check via `python3 -I`: new clause count `1`, old clause count `0`.
  - `git diff -- research/.../expected_gate.json` produced no diff output because the file is currently untracked (`git status --short` → `??`), not modified-tracked; confirmed single replacement by the count check and targeted edit tool success.
- **Deviations:** None. TDD not applicable to doc-text-only change per task instruction.
- **Open questions:** None.

<!-- tool calls: {"ctx_read": 1, "edit": 1, "bash": 2} -->
