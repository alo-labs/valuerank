# Triage t-cf-1: coordinator finding CF1 (cloud verify of HEAD 3898f5fb, round 2)

Triager: Claude Opus 5.5, medium effort; read-only checks only. Files checked myself: tests/test_emit_docs_main.py:586-597,
valuerank/positioning.py:93-105 (`aa_dependence_note`), tests/test_site_viewmodel_units.py:42-48, tests/test_quality.py:25-62,
README.md / methodology.md (emitted text), and the live `q.TRACKS[q.DEFAULT_TRACK]` (via `python3 -I`).

## CF1: Low, ACCEPTED (optional test-strength fix; does not block the round)

- Real: since 0a4c0063 the test computes `aa_leaves` and `len(leading)` from `q.TRACKS[q.DEFAULT_TRACK]`, the same list
  `positioning.aa_dependence_note` uses (positioning.py:98-99), so the count part of the assertion is circular. No test
  pins the literal "8 of ... 10" or the exact key set of the default track (grep: no other "quality leaves" assertion; no
  `TRACKS[` key-set pin in tests/).
- Why only Low: the leaf list is still guarded indirectly. test_site_viewmodel_units.py:46 pins 10 leaves (gdpPdf in, gdpval/lcr
  out); test_quality.py:27 pins the source split aa 0.775 / independent 0.225 by weight; test_quality.py:41-48 pins
  vulcanBench 10, frontierCode 125/6, bugHunt 12.5. Live list: 10 leaves, 8 `aa`, independent = bugHunt 12.5 + vulcanBench 10.
  The published text is right ("8 of the ValueRank ranking's 10 quality leaves" in README.md and methodology.md). A wrong
  count would need a source mix-up that keeps both the count and the weight share the same. That is unlikely and would
  not lead to a wrong release action.
- Minimal fix (between rounds, test-only): in tests/test_emit_docs_main.py
  `test_plan_basis_caveats_and_allowance_ranges_are_published`, keep the derivation and add
  `assert (aa_leaves, len(leading)) == (8, 10)  # O220, O226, O230` plus
  `assert "8 of the ValueRank ranking's 10 quality leaves" in note`. Optionally also pin the default track's exact key set in
  tests/test_quality.py (frontierCode, terminalBench, bugHunt, vulcanBench, gdpPdf, automationBench, omniscience, hle,
  tbScience, frontierPhysics). Red first: the new assertion passes on HEAD because it adds coverage, so show it red by temporarily
  changing one default-track leaf's `source` from "aa" to "independent" in valuerank/quality.py (or removing a leaf). The new
  assertion must fail, then revert. No production or regenerated output changes.
- Owner decisions: none changed (it pins the existing O220/O226/O230 outcome).

## Assessor
Rung adequate: YES. The finding names the exact lines, the mechanism and the existing guards honestly. Every claim checked out
against the files (the orchestrator's evidence matches what I found: len 10 pin, 0.775 share pin, no literal 8-count or key-set pin).

Round clean at this rung: YES
Rung adequate: YES
