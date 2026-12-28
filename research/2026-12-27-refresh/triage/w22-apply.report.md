## WBS 2.2 — report

### Files / symbols changed (owned files only; `build_inputs.py` NOT rerun)
- `research/2026-12-27-refresh/aa/verify_aa.py` — rewritten helpers: `chart_points`, `carried_page_ids`, `ember_plotted_names`, `ember_roster_mismatches`, `page_tolerance_problems`, `pages_outside_7_days`, `vanished_inspection_lines`, `vanished_problems`, `manifest_count_summary`, `proposal_count_problems`, `unmapped_header_counts`. Ember now asserts chart-plotted names vs cohort/`aa_mapping`/`configuration-map-proposal` ids (no effort assumed); carried pages exempt from tolerance + 7-day with printed `E370 Dec-17 carried stub, no metrics`; vanished rows listed/inspected, failing only an exact cohort registration without recorded reason; counts read from `manifest-proposal.json` (26 new / 1 relabelled / 0 vanished) and `chart-capture.json` (108 circles), retained read from `aa_frontier_capture.json`/`aa_reconciliation_inventory.json` equality — no count literals. Docstring → 2026-12-27 folder.
- `research/2026-12-27-refresh/aa/apply_aa.py` — docstring only → 2026-12-27 folder.
- `research/2026-12-27-refresh/aa/test_verify_aa.py` (new, 13 tests).
- `data/` destinations written by `apply_aa.py` (10 files), plus `data/aa_metrics.json` regenerated; side-effect `data/coverage_matrix.json` (declared `build_aa_metrics` output — flagged below).
- `research/2026-12-27-refresh/notes/wbs2.2-notes.md` (new; commands, red/green, shas, counts).

### Red / Green (TDD)
- Red: `.venv/bin/python -m pytest research/2026-12-27-refresh/aa/test_verify_aa.py -q` → all 12 initial tests failed for behavioural reasons: missing helpers, plus `main()` on real data: `FAIL AA plots only Ember 1.1 (max) (got ['…(max)','…(xhigh)','…(high)'])`, `FAIL O145 retained == 9 (got 13)`, `FAIL …164 circles`, then `KeyError: 'intelligenceIndex'` (old verify_aa.py:68) on carried stubs.
- Green: same command → **13 passed**. Real run `python3 research/2026-12-27-refresh/aa/verify_aa.py` → **exit 0, RESULT: ALL PASS** (Ember chart plots high/xhigh/max, all frontier; 5 carried EXEMPT lines; vanished rows: 0 inspected).

### Apply + regeneration
- `apply_aa.py --dry-run` exit 0, then real apply exit 0 (cohortRows 41, frontier 17, near 11, retained 13). Before/after sha256 for every destination recorded in the notes (e.g. `data/aa/aa_v432_snapshot.json` 47f9c041…38ce10 → b846ef2b…7202a88, matching WBS 2.1's `aa-pages.json` sha).
- `.venv/bin/python -m valuerank.build_aa_metrics` exit 0. Proven: `benchmarkVersion = Artificial Analysis Intelligence Index v5.1.1`, `observedAt 2026-12-27T08:04:32Z`, snapshot captured `2026-12-26T23:04:25Z`; `metrics.frontierPhysics > 0` for **35** models (0 for `gpt-6-luna-low`); the 5 carried ids have **zero numeric metric/supplemental values**, `intelligenceIndexStatus: missing`, no leaf/cost/indicative value. `aa_metrics.json` sha bd280659…f90c.

### Step-4 tests
`.venv/bin/python -m pytest tests/test_build_aa_metrics.py tests/test_carried_stubs.py tests/test_value_v3.py -q` → **2 failed, 215 passed**:
1. `test_value_v3.py::test_the_manifest_registers_every_aa_row_and_matches_the_grammar` — cause B/C family (wbs1-build-scores-pending): committed pre-refresh `data/scores.json` still lists `claude-opus-5-5` frontier, new manifest classes its Opus 5.5 (Max) row `other`/O51 → O64 ValueError. Resolves at scores regeneration (WBS 3+/cutoff).
2. `test_carried_stubs.py::test_writer_rebuilds_and_revalidates_a_corrupted_existing_stub` — **new cause, stop-and-report**: after apply, `data/aa_mapping.json` `gpt-6.1-sol` displayName is `GPT-6.1 Sol` (was `GPT-6.1 Sol (max)`), while the on-disk WBS 2.1 stub carries `requestedName: GPT-6.1 Sol (max)`; rebuilt stub differs in exactly that field. Not fixed (writer/mapping/tests not owned).

### Deviations
- Retained count source: neither proposal nor chart carries retained, so it is read from `aa_frontier_capture.json` + inventory equality with cohort (still no literal).
- `data/coverage_matrix.json` rewritten by `build_aa_metrics` (its declared output, sha 8b9e885e…631); not an `apply_aa.py` destination.

### Open questions for Orchestrator
1. Carried-stub `requestedName`: should `write_carried_stubs.py` take it from Dec-17 displayName (`GPT-6.1 Sol (max)`) or should new mapping use that? Needs the owning lane; test 2 above stays red until then.
2. Confirm `data/coverage_matrix.json` ownership under WBS 2.2.
3. Re-check manifest test (failure 1) after the cutoff scores build.

<!-- tool calls: {"ctx_read": 6, "ctx_ls": 1, "bash": 22, "ctx_grep": 1, "write": 3, "edit": 2} -->
