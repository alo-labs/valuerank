## Report — four Low fixes (WBS 3e / 1.4 / 1a verifier residuals)

### Fix A — O1 wording (“non-integer band tokens under every trial multiplier”)
Files/symbols changed:
- `research/2026-12-27-refresh/prices/README.md` — the “nine Claude 5.6 rows … stay unverified” bullet
- `data/price_records.json` — E377 entry’s top-level `review` text only
- `research/2026-12-27-refresh/prices/expected_gate.json` — `basis` text of the `claude-opus-5-6` row (the only row carrying that sentence; checked all rows)

Each now reads (exact brief wording):
> “raw band solves are non-integer (Sonnet 5.6: output excess 0, input excess fractional); some Sonnet trials round within the gate's relative tolerance, but no long band is published, so no record can be evidenced”

No numeric/rate/gate change. Context read from `/Users/shafqat/projects/valuerank-lanes/run/v-w3e-prices.report.md` O1 (file is outside the lean-ctx project jail, so read via `bash cat` as data).

### Fix B — O2 (“4.7 days…”)
- `research/2026-12-27-refresh/prices/README.md` (intro paragraph) and `data/price_records.json` (`review`): replaced with “3.7 days before 2026-12-31T00:00Z”.

### Fix C — v2-w1b-onboard residual Low
- `research/2026-12-27-refresh/notes/wbs1.4-notes.md`: sentence now begins “In the pre-rewrite run, The 9 passes were the negative sibling tests.”

### Fix D — v-w1a-pipeline O3 (test-quality, retrospective coverage)
- `tests/test_capture_aa.py::test_capture_labels_the_v511_benchmark_version`: signature changed to `(world, net)`; body now uses `write_extract(world, [entry("a")])`, serves the page via the `net` fixture, calls `ca.main()`, loads `aa_v432_snapshot.json`, and asserts `document["benchmarkVersion"] == "Artificial Analysis Intelligence Index v5.1.1"` — the fixture pattern of `test_main_writes_snapshot_with_expected_shape`. The source-text assertion (`Path(ca.__file__).read_text()`) is gone. Docstring labels it “retrospective coverage”.
- Regression-catching reasoning (no production code edited): if `main()`’s written document carried a wrong/absent `benchmarkVersion` (e.g. the constant changed or the field dropped from the snapshot dict), the loaded document’s field would differ and the equality assertion would fail — whereas the old source-text check would still pass as long as the literal string remained somewhere in the module, even if never written. Conversely the new test fails only on the actual output contract.

### Test evidence
- **Red (Fix D, pre-change):** command `.venv/bin/python -m pytest tests/test_capture_aa.py::test_capture_labels_the_v511_benchmark_version -q` → `1 passed` (existing behaviour already passes; this is labelled retrospective coverage, not a behavioural red — Fixes A–C are wording-only with no code behaviour to go red).
- **Green (final):**
  - `cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest tests/test_capture_aa.py tests/test_price_records_2026_12_27.py -q` → `45 passed [100%]`, exit 0.
  - `python3 -c "import json;json.load(open('data/price_records.json'));json.load(open('research/2026-12-27-refresh/prices/expected_gate.json'))"` → exit 0 (both valid JSON).
- `tests/test_price_records_2026_12_27.py` does **not** assert on the replaced wording, so no literal update was needed there (and that file is not in my owned set).

### Deviations / open questions
- None from the brief. Note: `git diff --stat` shows many other worktree changes from parallel lanes (incl. pre-existing uncommitted edits in `tests/test_capture_aa.py` around the v5.1.1 label); I touched only the five owned files and only the specified hunks. No commits/pushes/branch operations performed.

<!-- tool calls: {"ctx_read": 1, "ctx_grep": 2, "bash": 6, "edit": 1} -->
