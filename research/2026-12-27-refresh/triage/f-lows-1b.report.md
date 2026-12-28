**Files/symbols changed**
- `research/2026-12-27-refresh/prices/expected_gate.json` only (only owned file).
  - Lines 35–38 (`claude-opus-5-6-low/medium/high/xhigh`): clause replaced with Opus wording: `band equations fail under every trial multiplier; no long band is published, so no record can be evidenced`. Trailing fastMode note on high row preserved verbatim.
  - Lines 40–42 (`claude-sonnet-5-6-low/medium/high`): clause replaced with Sonnet wording: `raw band solves are non-integer (Sonnet 5.6: output excess 0, input excess fractional); some Sonnet trials round within the gate's relative tolerance, but no long band is published, so no record can be evidenced`. Trailing parenthetical on low row preserved verbatim.
  - Method: `python3 -I` script targeting the 7 named row IDs only; asserted 4 Opus + 3 Sonnet replacements.

**TDD / test evidence**
- Doc/data-wording only: no test needed (per assignment acceptance), so no red/green test was written; existing targeted test used as regression check.
- Red: N/A (wording-only change, no behaviour change to test).
- Green:
  - `.venv/bin/python -m pytest tests/test_price_records_2026_12_27.py -q` → `.... [100%]`, exit 0.
  - JSON parses: `python3 -I -c "json.load(...)"` → `JSON OK`.
  - `grep -c "under every trial multiplier" research/2026-12-27-refresh/prices/expected_gate.json` → `4` (= number of Opus rows edited; phrase retained in Opus wording). No Sonnet row contains it (verified by grep of lines 40–42).

**Only-basis verification**
- File is untracked (`git status` showed `??`, `git ls-files` error), so snapshotted before editing to `/private/tmp/expected_gate.before.json`.
- `python3 -I /private/tmp/check_gate.py`: recursive before/after JSON comparison → exactly 7 diffs, all at `/rows[25]/basis`, `/rows[26]/basis`, `/rows[27]/basis`, `/rows[28]/basis`, `/rows[30]/basis`, `/rows[31]/basis`, `/rows[32]/basis`; assertion “only basis changed” passed. Raw `diff` confirms only lines 35–38 and 40–42 changed.

**Deviations from plan**
- None. No commit/push/branch operations; no other files touched.

**Open questions for Orchestrator**
- None.

<!-- tool calls: {"bash": 4} -->
