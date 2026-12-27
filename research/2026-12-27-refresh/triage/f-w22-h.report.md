## Report: f-w22-h (Haiku Max), items H, M, L

**Result:** all three items are fixed and the acceptance checks pass. One deviation: I pinned a fourth file, because `build_inputs.py:357` also read the Dec-17 `cohort.json`. The three-pin brief would have left a Dec-17 read in place.

### H. Dec-17 folder restored; pins moved to `aa/pins/`

**Files:** `research/2026-12-27-refresh/aa/pins/` (new: 4 files), `aa/build_inputs.py`, `tests/test_build_inputs_manifest_reason.py`, `tests/test_build_inputs_1_2b.py`, `research/2026-12-17-ember-1-1-admission/aa/aa_reconciliation_inventory.json` (restored with `git show HEAD:… > …`).

**Diff, build_inputs.py:**
- `PREV_AA` removed. Now `PINS = HERE / "pins"`, with `PREV_MANIFEST_PATH`, `PREV_INVENTORY_PATH` and `PREV_REGISTER_PATH` pointing there.
- New `PREV_COHORT_PATH` / `PREV_COHORT_SHA256`; `PINNED_PREVIOUS_INPUTS` now has 4 entries.
- `:357` `new_ids` reads `PREV_COHORT_PATH` instead of `research/2026-12-17-…/cohort.json`.

**Diff, tests:** the copied-tree fixture builds `pins/` and asserts the Dec-17 folder is absent. Four new tests were added to `test_build_inputs_manifest_reason.py`: `test_every_pinned_previous_input_lives_under_aa_pins`, `test_dec17_release_folder_has_no_diff_from_head`, `test_erratum_names_the_chart_circle_field…`, `test_provenance_note_carries_the_full_head_sha…`.

**Red:** `.venv/bin/python -m pytest -q tests/test_build_inputs_manifest_reason.py tests/test_build_inputs_1_2b.py` gave 9 failed, 10 passed:
- `lives_under_aa_pins`: `coding_agents_manifest.json is pinned at …/research/2026-12-17-ember-1-1-admission/aa/…, not under …/aa/pins/`
- `dec17_no_diff_from_head`: `research/2026-12-17-ember-1-1-admission/ differs from HEAD: …aa_reconciliation_inventory.json | 6 +++---`
- The four mutated-pin cases and the intact-rerun case: `FileNotFoundError` on the Dec-17 path. The build still reads the closed folder.

**Green:** `.venv/bin/python -m pytest -q -rA tests/test_build_inputs_1_2b.py tests/test_build_inputs_manifest_reason.py research/2026-12-27-refresh/aa/test_verify_aa.py` gave **33 passed**, rc=0.

**Dec-17 folder:** `git diff --stat -- research/2026-12-17-ember-1-1-admission/` is empty, `git diff --quiet` exits 0, and there are no untracked files.

**Read trace:** an instrumented real run opened 16 repo files and **0** under `research/2026-12-17-*`.

### M. Erratum field name

**Diff, `research/2026-12-27-refresh/notes/wbs2.2-erratum.md:26`:** `circles from chart-capture.json chartCount;` → `circles from chart-capture.json circleCount;`

The source confirms the field: `chart-capture.json` has top-level `"circleCount": 108`.

**Red:** `test_erratum_names_the_chart_circle_field…`: `'chartCount' is contained here`.
**Green:** same test passes in the 33-pass run.

### L. Sha typo

**Diff, `build_inputs.py:31`:** `aefa7170...v7896` → `aefa7170a57f82d7dbc994882007cae8ad12dc4d18c4bbab2f06990d676f7896`. I recomputed this from HEAD with the brief's recipe.

**Red:** `test_provenance_note_carries_the_full_head_sha…`: `'aefa7170...v7896' is contained here`.
**Green:** the same test passes.

### Sha tables

**Pins** (`file == PREV_*_SHA256 constant`, all match; each also equals the 303f73b8 blob):

| pin | sha256 | 303f73b8 source |
|---|---|---|
| coding_agents_manifest.json | b459d0d781fa4c22cc29b5e03c9b0f8e9cb17e1d163562a2018abd811cab5a36 | data/aa/coding_agents_manifest.json |
| aa_reconciliation_inventory.json | e64b87506cd39a1b9ea5cadfc55d0e71baec32bfa9d0b86f1d680cec88e95bf6 | data/aa_reconciliation_inventory.json |
| footnote_register.json | 9d4f3f2f92ea8c86d2c7f68310d6f20e0bc29b2e9979d07950a98efc7c121eda | data/aa/aa_footnote_register.json |
| previous_cohort.json (4th) | 5b52f23259ae9785394b9ccb0a61dd79df486410d499d966e7581f62b7446287 | research/2026-12-17-…/aa/cohort.json |

**Restored inventory:** HEAD = aefa7170a57f82d7dbc994882007cae8ad12dc4d18c4bbab2f06990d676f7896.

**Build outputs.** Two real runs gave rc=0 each, and run 1 and run 2 are identical. All 33 files below are byte-identical before and after (`cmp` checked, 33/33 same). Only `observedAt` could have differed, and nothing differs.

| path | sha256 (first 12, before = after) |
|---|---|
| data/aa/aa_extract.json | 2476e6c57621 |
| data/aa/aa_footnote_register.json | 826522dc0615 |
| data/aa/aa_previous_capture.json | 26c0419faed1 |
| data/aa/aa_v42_snapshot.json | cfe6b9254497 |
| data/aa/aa_v432_snapshot.json | 7b42e37198b0 |
| data/aa/coding_agents_capture.json | 50272a70ff69 |
| data/aa/coding_agents_manifest.json | 20bf97bd8324 |
| data/aa/cost_charts_capture.json | e1085817f125 |
| data/aa_metrics.json | 1821844cbbfd |
| data/coverage_matrix.json | 74bd876d506d |
| research/…/aa/aa-leaves.json | b02d97d694d9 |
| research/…/aa/aa-pages.json | 7b42e37198b0 |
| research/…/aa/aa_extract.json | 2476e6c57621 |
| research/…/aa/aa_frontier_capture.json | 6d52e5ee6444 |
| research/…/aa/aa_mapping.json | d97d360f47c0 |
| research/…/aa/aa_reconciliation_inventory.json | 4165135305d9 |
| research/…/aa/automationbench-v1.5.md | dc6d6539d9c8 |
| research/…/aa/chart-capture.json | a6987b6eb14d |
| research/…/aa/chart-raw.json | 0dda68b86ebc |
| research/…/aa/coding_agents_capture.json | 50272a70ff69 |
| research/…/aa/coding_agents_manifest.json | 20bf97bd8324 |
| research/…/aa/cohort-diff.md | 514a84ae6160 |
| research/…/aa/cohort.json | ce013b3cdbef |
| research/…/aa/configuration-map-proposal.json | e38410f6e6fa |
| research/…/aa/cost_charts_capture.json | e1085817f125 |
| research/…/aa/footnote-proposal.json | 24530eda2a48 |
| research/…/aa/footnote_register.json | 826522dc0615 |
| research/…/aa/frontier-recompute.json | 9acaf5e4d3d5 |
| research/…/aa/manifest-proposal.json | 0f3847cb3ee6 |
| research/…/aa/missing-aa-leaves.md | cbdf05cbff88 |
| research/…/aa/previous-frontier-capture.json | 8901d83af5a9 |
| research/…/aa/unmapped-circles.md | b1f314092ad7 |
| research/…/aa/urls.json | 89f6ebf6ba12 |

**Acceptance checks:**
- `verify_aa.py` (`python3 -I`): `RESULT: ALL PASS`, rc=0.
- Counts: manifest-proposal 26 new / 1 relabelled / 0 vanished; cohort 41 = 17 frontier + 11 near + 13 retained; aa_mapping 41.
- cohort.json sha256 `ce013b3c…e47002`, unchanged.
- `test_carried_stubs.py` passes (12). `check_missing_fields.py`: OK.

### Deviations
1. **Fourth pin** (`previous_cohort.json`): needed to meet "no read under `research/2026-12-17-*`". Because 303f73b8 has no `data/` cohort, I used the Dec-17 research path at 303f73b8. The blob matches HEAD and disk.
2. **Two existing tests renamed** (`test_all_three_…` → `test_previous_inputs_are_pinned_…`; `…dec17_release_copy` → `…_under_aa_pins`). No assertion was removed. The renamed manifest test was green during the red run because its assertions were already true. The red evidence for this item is the four new tests and the copied-tree cases.
3. The Dec-17 check uses `git diff --quiet HEAD` plus an untracked-file check. This is stricter than bare `git diff --quiet`.
4. I did not change the output `basis` strings that still cite the Dec-17 path. Changing them would change output bytes, which the acceptance forbids (see open question 1).

### Open questions for the Orchestrator
1. `manifest-proposal.json` and `footnote-proposal.json` still cite `research/2026-12-17-…` in their `basis` text. The pin is now at `aa/pins/`. Should I allow a text change (with a new sha table), or leave it?
2. Non-owned scripts in `aa/` still read the closed folder: `build_cohort.py:98` (Dec-17 cohort.json) and `write_carried_stubs.py:27` (Dec-17 aa-pages.json). They are reads, not edits, and `build_inputs.py` is clean. Pin them in a later item?

Scratch backups, the before/after tables and the trace script are in `/private/tmp/fixh/`, outside the repo. I did not commit, stage or touch any file outside my owned set.

<!-- tool calls: {"bash": 47, "read": 5, "edit": 4} -->
