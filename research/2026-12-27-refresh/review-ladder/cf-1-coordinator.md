# Finding CF1 (raised by the coordinator's cloud verify on 3898f5fb, 2026-12-28T03:00Z)

1. Proposed severity: Low. File: tests/test_emit_docs_main.py:594-597 (test_plan_basis_caveats_and_allowance_ranges_are_published).
   Defect: the round-1 F1 fix replaced the literal pin "8 of the ValueRank ranking's 9 quality leaves" with counts derived from q.TRACKS[q.DEFAULT_TRACK], the same list production uses, so the test would still pass if the leaf list itself changed by mistake. Possible weakened assertion.
   Orchestrator's evidence so far: tests/test_site_viewmodel_units.py:45 pins `len(leaves) == 10` for the default (common) track plus gdpPdf present and gdpval/lcr absent; tests/test_quality.py pins weights per leaf and source_shares (aa 0.775 / independent 0.225); no test found that pins the AA-source leaf count (8) or the full key list of the default track. Check this yourself.
   Proposed minimal fix: keep the derivation and add a literal pin in the same test (the emitted note contains "8 of the ValueRank ranking's 10 quality leaves"), and/or pin the exact key set of q.TRACKS[q.DEFAULT_TRACK] in tests/test_quality.py.
