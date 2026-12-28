# WBS 2.1 + 1.2b notes (2026-12-27 refresh, lane executing 2.1 then 1.2b)

Plan: research/2026-12-27-refresh/PLAN.md (rev 50), WBS 2.1 under "2. AA inputs" and WBS 1.2b under WBS 1.
E370 read in the PLAN Decisions table (the latest spec draft-r248.src.md predates E367-E370; r249 will carry them).

## SHA-256 record

| file | before | after |
|---|---|---|
| aa/aa-pages.json (pre-stub `error` entries) | 33026aadc1543e8d13e058ad2da3fa9f496a8bea66d55c0078cc9e167dfb1706 | — |
| aa/aa-pages.json (after write_carried_stubs.py, run 1) | — | b846ef2b262891e5e630b3540371d83ce21819269ed4dac6a0566c3af7202a88 |
| aa/aa-pages.json (run 2, idempotence) | b846ef2b262891e5e630b3540371d83ce21819269ed4dac6a0566c3af7202a88 | b846ef2b262891e5e630b3540371d83ce21819269ed4dac6a0566c3af7202a88 (byte-identical) |
| aa/cohort.json (before build_inputs.py) | ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002 | — |
| aa/cohort.json (after build_inputs.py) | — | ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002 (unchanged) |
| aa/aa-leaves.json (regenerated) | 2f2881ca32ee42f3cda94ee3a3e067ebb4ffeeed81678b3a9388edc361c03934 | b02d97d694d9331c9e9bd4a9457d511dbfa5546333ede8dea97a02931153ad16 |
| aa/missing-aa-leaves.md (regenerated) | a746a9c774aeef4390093d3f37cf7808fd23cfb1030a2134502af5415b037868 | 6854ffabf13283ad7b4ee1d63c8ff597643ed1b29f8ffa64a8a32a700968ebac |

## WBS 2.1 — carried-page stubs

- New `aa/write_carried_stubs.py`: replaces each of the 5 `error` entries in aa-pages.json in place with
  exactly `{"id","url","requestedName","carried":true,"capture":{"observedAt":"2026-12-17T04:54:47Z"},
  "model":{"slug":<aaSlug>,"effort":{"slug":<aaVariant>},"notes":[]}}`, requestedName/aaSlug/aaVariant from
  data/aa_mapping, asserted equal to the Dec-17 page's model.slug / model.effort.slug; document stamp
  (capturedAt 2026-12-26T23:04:25Z, v5.1.1) untouched; no metrics/costs/other model keys.
- Idempotence (ran twice, sha above): second run byte-identical.
- build_inputs.py: deleted the Dec-17 whole-`model` copy (old :48-50 PREV_PAGES merge); replaced with
  asserts that every aa/cohort.json id (cohort and retained) is in `pages` and the 5 carried ids are
  exact stubs of the shape above.
- Readers probed with the exact stub before writing guards: build_aa_metrics snapshot entry + identity
  checks (:273/:284-290), value_v3 pages assembly (:315/:1113), leaf_evidence, row_components,
  cheaper_siblings, check_surface_notes (NOTE_SURFACES snapshot), aa_state_reconciliation,
  displayed_prices/price_per_token, basket — all take the stub and publish no AA leaf/cost.
- One guard needed: `value_v3.check_regime_bounds` stopped on gpt-6.1-sol's route
  `chatgpt-pro500-gpt61sol-semianalysis` (modelLaunchedOn 2026-09-29) because the stub folds no
  releaseDate. Guard: a page with no releaseDate is not checked (a stub); a captured page with a
  releaseDate is still checked exactly; a missing page (None) still stops. Under its red test.
  No change to build_aa_metrics.py (its stub handling needed no guard).
- check_cognition_fills with the five stubs present: red first (stub without its O153 supplement stops
  the build), written to the fraction contract (unit `fraction`, value = Cognition percent/100).
  The parallel f-w3d-units lane had already landed in data/leaf_evidence.json when this ran
  (all five supplements unit fraction), so the test is green as written; not weakened.

Red (before implementation):
`cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest tests/test_carried_stubs.py -q`
→ 5 failed, 5 passed. Failures for the intended reasons: writer missing (×3), check_regime_bounds
ValueError on the stub, PREV_PAGES merge still present. (build_aa_metrics/leaf_evidence/cognition
tests already passed on the stub shape — recorded, not red.)

Green: `.venv/bin/python -m pytest tests/test_carried_stubs.py tests/test_build_inputs_1_2b.py tests/test_build_aa_metrics.py tests/test_cognition_refresh_2026_12_27.py -q` → all passed.
`.venv/bin/python -m pytest tests/test_value_v3.py -q` → all passed.

## WBS 1.2b — build_inputs.py readers and regeneration

- `leaf_field_value(model, label)` helper + `LEAF_FIELD_FALLBACKS`: FrontierCode 2.0 reads
  `frontiercode20` then `frontierCode20` (never bare `frontiercode`); AutomationBench-AA reads
  `automationbenchPartialScore` only; every other leaf label reads its single v5.1.1 field through
  the same helper. leaves_cfg now carries the new field names.
- Dead CritPt v2 entry (`critptAgenticHard`) dropped from leaves_cfg (E367: raw, unscored;
  FrontierPhysics already listed).
- Footnote-register header date now `pages_doc["capturedAt"][:10]` (= 2026-12-26) instead of the
  CLEAN_DATE literal (CLEAN_DATE itself unchanged).
- Pre-flight guard at the top of main(), before any write: loads data/aa/coding_agents_manifest.json
  and coding_agents_capture.json, counts capture ids missing from the data manifest in memory, exits
  non-zero (SystemExit) with nothing written when the count is 0.
- Ran build_inputs.py ONCE (no network calls in it — no urlopen/requests/socket; it reads local
  captures only): frontier 17, near 11, retained 13, mapping 41, newNotes 0, manifestNew 12,
  relabelled 1, vanished 0, exactAgents 30. Regenerated aa-leaves.json + missing-aa-leaves.md;
  the only other output that changed is footnote_register.json's reviewedOn (2026-12-27 → 2026-12-26,
  the capturedAt date, as intended). cohort.json sha unchanged (above).
- New `aa/check_missing_fields.py`: asserts no page is reported missing a field it carries under the
  1.2b readers, and that each leaves record has exactly the regenerated labels (no CritPt v2).
  Against the pre-regeneration files it FAILED with 36 problems (every new configuration reported
  missing FrontierCode 2.0 + AutomationBench-AA although its page carries both, plus the CritPt key);
  after regeneration: `missing-field check: OK (12 configurations, ...)`. All 12 new configurations
  now report no missing leaves.

Red (before implementation):
`.venv/bin/python -m pytest tests/test_build_inputs_1_2b.py -q -k "not preflight"` → 3 failed
(old field names/CritPt present, no leaf_field_value, CLEAN_DATE still used), cohort-sha test passed.
Pre-flight test (strengthened so the copied tree reaches the first writes): FAILED pre-implementation
with 4 files written (aa_extract/aa_frontier_capture/aa_mapping/aa_reconciliation_inventory) before
the later crash — the guard, not a crash, is what must stop it.

Green: `.venv/bin/python -m pytest tests/test_build_inputs_1_2b.py -q` → all passed (in the combined
run above). `python3 -I research/2026-12-27-refresh/aa/check_missing_fields.py` → OK, exit 0.

## Not done (out of scope / other lanes)

- apply_aa.py / verify_aa.py / build_aa_metrics were NOT run against data/ (WBS 2.2). cohort.json was
  not regenerated. LEAF_DOMAINS, quality.py, data/leaf_evidence.json and research/.../third-party/
  were not touched by this lane (data/leaf_evidence.json's fraction supplements are f-w3d-units').
- Failures only from data/aa_metrics.json still being pre-refresh: none observed in the targeted runs
  above (test_cognition_refresh_2026_12_27's cohort-mapping test reads aa/cohort.json, unchanged).

## Open questions for the Orchestrator

- SUPERSEDED/resolved by L1 of the Verifier fixes: missing-aa-leaves.md header still says "Page values are ... on aa-pages.json (captured 2026-12-17)"
  (build_inputs.py step-6 preamble, pre-existing text) although the pages are now the 2026-12-26
  v5.1.1 capture. Left as-is (not in 1.2b's enumerated changes); flagging for 2.2/6a if it should move
  to the capturedAt date.
- SUPERSEDED/resolved by H1 of the Verifier fixes: check_regime_bounds guard skips modelLaunchedOn for any page lacking releaseDate (not only stubs);
  a full captured page always carries releaseDate, so this only relaxes stub-shaped pages. If the
  Verifier prefers an explicit carried check, the stub page dict (not the model) would need plumbing
  through — the model-only pages map passed to check_regime_bounds carries no carried flag.

## Verifier fixes (v-w21-stubs: H1, L1, L2; Sonnet High fixer)

### H1 — check_regime_bounds exempted any page without releaseDate (value_v3.py)
Red (tests first; `test_check_regime_bounds_tolerates_a_carried_stub_without_release_date` was updated to
the `carried_ids` contract and a new `test_check_regime_bounds_does_not_exempt_a_full_page_missing_release_date`
added in tests/test_carried_stubs.py):
`.venv/bin/python -m pytest tests/test_carried_stubs.py -q -k regime_bounds` → 2 failed:
- updated stub test: `TypeError: check_regime_bounds() got an unexpected keyword argument 'carried_ids'`
- new leak test: its FIRST assertion is a default-arg call (no `carried_ids`) on a non-carried full page
  with no releaseDate and modelLaunchedOn 1999-01-01 → `Failed: DID NOT RAISE ValueError` (the leak itself,
  before any unknown-keyword call is reached).
Fix: `check_regime_bounds(routes, pages, records, carried_ids=frozenset())`; exempt only `model in carried_ids`;
the `releaseDate is None` pass-branch deleted. Caller in `assemble` passes
`{page["id"] for page in documents["snapshot"]["pages"] if page.get("carried")}` (the snapshot page wrappers
carry `id` and `carried`; `pages` is keyed by configuration id, wrappers' `id` is the same id, as in
aa-pages.json where the 5 carried wrappers have id == configuration id). Models absent from `pages` still skipped.
Green: `.venv/bin/python -m pytest tests/test_carried_stubs.py tests/test_value_v3.py -q` → all passed
(incl. the pre-existing regime-bounds test at test_value_v3.py:2563). Note: the first green attempt failed my own
stub test because it asserted the wrong-date raise with `carried_ids={id}`; the test was corrected to
`carried_ids=set()` (a carried id is exempt by design), not weakened.
The caller derivation itself is covered only by the existing assemble-based tests (retrospective: no dedicated test).

### L1 — missing-aa-leaves.md header date
Red: `.venv/bin/python -m pytest tests/test_build_inputs_1_2b.py -q -k missing_leaves_header` →
`assert '(captured 2026-12-26)' in "...aa-pages.json (captured 2026-12-17)."` (new test
`test_missing_leaves_header_names_the_pages_capture_date_not_the_cohort_date`).
Fix: build_inputs.py preamble now an f-string with `{pages_doc['capturedAt'][:10]}`.
Regenerated once: `python3 -I research/2026-12-27-refresh/aa/build_inputs.py` (exit 0, pre-flight permitted).
Every file in aa/ (*.json, *.md, *.txt) byte-identical before/after except missing-aa-leaves.md; its diff is
only line 3: `(captured 2026-12-17)` → `(captured 2026-12-26)`. New sha cbdf05cbff88b0e2102756fc2201aff2741de6795291421fbaca73e3c802ad69
(was 6854ffab…968ebac). cohort.json sha unchanged ce013b3c…47002. Green: test_build_inputs_1_2b.py all passed.

### L2 — write_carried_stubs.py early continue; tautological assert
Red: new `test_writer_rebuilds_and_revalidates_a_corrupted_existing_stub` (stub with wrong slug + extra
intelligenceIndex): `.venv/bin/python -m pytest tests/test_carried_stubs.py -q -k corrupted` → failed, the
corrupted `{'slug': 'wrong-slug', ..., 'intelligenceIndex': 99}` kept instead of rebuilt.
Fix: early `continue` removed. Proof: aa-pages.json sha256 before = after = b846ef2b262891e5e630b3540371d83ce21819269ed4dac6a0566c3af7202a88
(writer rerun); cohort.json sha unchanged.
Test tighten (retrospective cleanup, no red): the tautological `or` assert replaced; the test now asserts plainly
`"PREV_PAGES" not in source` (+ `"carried" in source`).

### Final acceptance
`.venv/bin/python -m pytest tests/test_carried_stubs.py tests/test_build_inputs_1_2b.py tests/test_value_v3.py -q`
→ all passed (one pre-existing RuntimeWarning in test_module_entry_point).

O2 (Low, accepted, deferred): the caller's carried_ids derivation in assemble has no dedicated test; it fails closed; covered at the WBS 6 closed-world tests.
