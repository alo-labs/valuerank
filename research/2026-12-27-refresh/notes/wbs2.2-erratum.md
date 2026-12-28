# WBS 2.2 erratum — verifier Lows for `verify_aa.py` (v-w22-apply L3/L4)

Written by the M1-rung2 fixer lane (Ember 1.1 Max). `PLAN.md` is **not** edited;
this note is the erratum text requested by v-w22-apply L4. Items L1/L2 are code
+ test fixes (see below); L3/L4 are recorded here and in the lane report only.

## L4 — retained-source deviation from the PLAN wording (PLAN rev 50, WBS 2.2)

PLAN (WBS 2.2) says "`verify_aa.py` reads its expected counts
(new/relabelled/vanished rows, retained, circles) from
`manifest-proposal.json` and `chart-capture.json` (108), not literals".

Deviation: neither `manifest-proposal.json` nor `chart-capture.json` carries a
retained count (both verified: no retained field in the proposal; the chart
carries `circleCount` only). The retained set is therefore read from
`aa_frontier_capture.json` `retained` + `aa_reconciliation_inventory.json`
`retainedRows`, asserted equal to the cohort's `chartTier == "retained"` set
(`verify_aa.py` `main()`, `test_verify_aa.py::test_retained_matches_frontier_capture_and_inventory_files`).
This is a *stronger* method than reading a count from the proposal: it checks
three-way set equality of ids, not a single number, and still uses no literal.
Circles are read from `chart-capture.json` `circleCount`/`hovers` +
`unmapped-circles.md` header, as the PLAN intends.

Erratum wording for the PLAN (for the next PLAN revision, not applied here):
"verify_aa.py reads its expected counts (new/relabelled/vanished rows from
manifest-proposal.json; circles from chart-capture.json circleCount; retained
as a three-way id-set equality across cohort / aa_frontier_capture.json /
aa_reconciliation_inventory.json, since neither proposal nor chart carries a
retained count), not literals."

## L3 — executor count/wording nits (no owned-file change)

- **215 vs 216**: `w22-apply.report.md` and `notes/wbs2.2-notes.md:105` record
  "2 failed, 215 passed" for
  `tests/test_build_aa_metrics.py tests/test_carried_stubs.py tests/test_value_v3.py`.
  v-w22-apply independently observed "2 failed, 216 passed" for its wider run.
  The executor's 215 is its own command's count (verified against its junit
  note); the verifier's 216 is a different selection. Neither number is
  load-bearing; both reports' failure attributions agree. No test asserts
  either total. Recorded here so the discrepancy is not re-litigated.
- **Tier string**: the retained configurations' flag string is `"left cohort"`
  (build_inputs.py retained-row reason: "kept one more release, flagged 'left
  cohort'"; cohort-diff.md heading likewise). The cohort `chartTier` value is
  `"retained"`. Any wording calling the tier itself "left cohort" is prose,
  not a literal in code; `verify_aa.py` keys on `chartTier == "retained"`.
  No code change.

## L1/L2 — code fixes in this lane (for the record)

- **L1 (literal-ban test)**: `test_verify_aa.py::test_verify_source_has_no_count_literals_or_old_folder_paths`
  now also bans spaced `== 13` (`==\s*13\b`), `\b108\b`, and `\b164\b` in
  `verify_aa.py` source, and proves the new patterns bite on synthetic bad
  source (`len(retained) == 13`, "all 108 circles") that the old token list
  (`==13`, `==164`, `len(retained)==9`, `\b164\b`) missed. Source was already
  clean; no `verify_aa.py` literal changed.
- **L2 (malformed exact rows)**: `verify_aa.py::vanished_problems` now rejects
  an exact-classified vanished row carrying no `configurationId` anywhere
  (row or `exactRegistrations`), with or without a reason; the prior
  unreasoned-exact rule is unchanged. Test:
  `test_vanished_malformed_exact_row_without_any_configuration_id_fails`.
