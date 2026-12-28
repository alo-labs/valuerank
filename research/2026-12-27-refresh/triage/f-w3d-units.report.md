## WBS 3d D-units amendment report

### Files and symbols changed (owned files only)
- `research/2026-12-27-refresh/third-party/cognition/build_cognition.py`, `supplement()`: now writes `unit: "fraction"`, `value: round(percent / 100, 4)` where `percent = 100.0 * raw` (board `new_score`); `metric` literal, publisher, sourceType, url, benchmarkVersion unchanged.
- `data/leaf_evidence.json` (builder output): the five carried `frontierCode` supplements are now fraction — `gpt-6.2-astra-xhigh` 0.4412, `gpt-6.2-astra` 0.4419, `gpt-6.1-sol` 0.3965, `gpt-6.2-astra-medium` 0.422, `gpt-6.2-astra-high` 0.4356.
- `data/cognition_frontiercode.json` (builder output): regenerated, unchanged content.
- `tests/test_cognition_refresh_2026_12_27.py`: removed the `engine_chosen` percent→fraction workaround; `test_check_cognition_fills_...` now feeds the REAL `leaf_supplements()` result through `v.leaf_evidence()`; added `test_real_supplements_feed_leaf_evidence_at_fraction_scale_without_domain_error` (asserts `unit == "fraction"`, `0 <= value <= 1`, `value == approx(cognition_percent/100)`, no `ValueError` from `leaf_evidence()`/`clip_audit`, `publishedValue == percent/100`, `z == percent`, clipAudit unit `fraction`/domainValid); updated the metric/value tests from percent to fraction.
- `research/2026-12-27-refresh/notes/wbs3-0-notes.md`: appended “D-units amendment” section (append only).

Not edited: `valuerank/quality.py`, `valuerank/value_v3.py`, `LEAF_DOMAINS`, and all WBS 2.1 files.

### Red
`.venv/bin/python -m pytest tests/test_cognition_refresh_2026_12_27.py -q` → exit 1, 4 failed / 5 passed (`F.FFF....`), for the intended behavioural reasons:
- `assert 'percent' == 'fraction'`
- `assert 44.12 == 0.4412 ± 4.4e-07`
- `ValueError: gpt-6.2-astra-xhigh: frontierCode value 44.12 is outside its documented domain` (from `leaf_evidence()` → `clip_audit`)

### Green
Builder twice: `python3 -I research/2026-12-27-refresh/third-party/cognition/build_cognition.py` → `{"exact": 33, "supplements": 5}` both runs, byte-identical (`cmp` clean):
- `data/leaf_evidence.json` sha256 `8bd8a8f87b31304427adb15d4f37270c33d812ecc25e76a701236bf61275dffd`
- `data/cognition_frontiercode.json` sha256 `70a81fcc4cfd143f77bf3f029dc534a6f4939fa28c124e0910cd5cb1e8659a08`

Untouched-keys check (`python3 -I`, vs `HEAD:data/leaf_evidence.json`): `schemaVersion`, `observedAt`, `rule`, `sourceRegistry`, `searches`, `openWebRule`, `supplementsNote` all IDENTICAL (value + canonical dump); `supplements` went 0 → exactly the five carried fraction records; `cognitionCapture` differs only in the allowed keys (`artifact`, `lastModified`, `capturedOn`, `sha256`, from the original 3d lane).

Tests:
- `.venv/bin/python -m pytest tests/test_cognition_refresh_2026_12_27.py -q` → **9 passed**, exit 0.
- `.venv/bin/python -m pytest tests/test_value_v3.py -q -k "cognition or cross_source or non_aa or supplements_fill"` → **3 passed**, exit 0.

### Deviations
None from the D-units brief. The `metric` literal still says “percent” (it names the board score the fraction derives from), as specified.

### Open questions
None blocking. Note: `valuerank/quality.py`/`value_v3.py` show as modified vs HEAD in the shared worktree from concurrent lanes (mtimes before this lane’s edits); this lane did not touch them.

<!-- tool calls: {"ctx_read": 11, "bash": 21, "ctx_grep": 2, "edit": 2} -->
