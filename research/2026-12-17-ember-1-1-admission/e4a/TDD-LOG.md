# E4a TDD log

Lint: light targeted checks only (no full suites on this Mac).

## Red 1 — effort grammar (persistent + Tencent)
- Test (to add): tests/test_aa_reconciliation.py param cases for canonical_variant("persistent") / combined_variant persistent, exact_roster_match persistent; tests/test_exact_match.py Tencent equivalence + persistent no-transfer; tests/test_build_scores.py capture_row_matches/frontier Tencent cases.
- Command: (record below after writing tests, before code)

Red 1 command: /Users/shafqat/projects/valuerank/.venv/bin/python -m pytest tests/test_aa_reconciliation.py tests/test_exact_match.py <3 build_scores units> <2 value_v3 tests> --no-cov -q
Red 1 excerpt: 12 FAILED incl. canonical_variant persistent, combined_variant persistent->None, efforts_match Tencent, capture_row_matches Tencent high, rendered_path twins, parse_agent_label Persistent effort None, plan_seller("Muse Code Power") is None.

## Green 1 (resumed run, after provider outage)
Command: .venv/bin/python -m pytest tests/test_aa_reconciliation.py tests/test_exact_match.py tests/test_owner_measurement_route.py --no-cov -q -> all pass (3 files)
Command: pytest tests/test_build_scores.py -k "tencent or persistent or both_bare or reasoning_only or fallback_in_the_inventory" -> pass
Command: pytest tests/test_value_v3.py -k "agent_pin or o71_coverage" -> pass
Fix on resume: a test rename had clobbered test_a_fallback_in_the_inventory_must_be_named_by_the_catalog_identity (duplicate name test_a_reasoning_only_frontier_identity_must_not_select_an_effort); restored the name. Removed unused CHART_BARE_PAGE_LABELS.
Steps 2-6 tests: persistent grammar (aa_reconciliation, value_v3 AGENT_EFFORTS, planpricing suffix), Tencent equivalence (exact_match, build_scores), roster maps (exact_match tb4_model_ids), PLAN_SELLER Muse Code (o71_coverage test), O234 Muse Ember 1.1 (max) Plan row (test_owner_measurement_route).
Red for step 5 plan sellers: plan_seller("Muse Code Power") is None (Red 1 excerpt). Step 5 O234 route test passed on first run (route existed already; it is a demonstration test, not a behaviour change).

## Scratch gates (step 7), pinned VALUERANK_NOW=2026-12-17T06:00:00Z in /tmp copy (discarded)
- python3 -m valuerank.aa_reconciliation on the real files: BLOCKED (4 issues: GPT-6.3 Astra, Tencent, Muse Ember 1.1 "must appear in the primary ranking") — only because scores.json lacks them (E4's rebuild). After a scratch build_scores run it printed "AA reconciliation reconciled" (exit 0).
- build_scores red->fix chain: (1) LiveBench/Bug Hunt snapshots lack the 7 new ids (third-party lane, stubbed in scratch); (2) E193 "must rank its smallest-gap near point as primary: Gemini 4 Neon" -> real data bug in E1's inventory (requiredFamilyModelId gemini-4-neon, but medium is now the smallest-gap near point) -> fixed by research/.../e4a/post_apply_fixups.py, test tests/test_e4a_post_apply_fixups.py (written after the fix from a scratch-proven data bug; green: 1 passed; the red state is the module not existing).
- Remaining failures, bypassed in scratch only (other lanes): E213 report window ends 2026-12-03; O71 all-provider search omits Tencent; O71 plan-cell search for GPT-6.3 Astra x ChatGPT, Muse Ember 1.1 x Muse Code; O222 four-stage search of GPT-6.3 Astra on ChatGPT; O81 report routes (Claude Max 20x) without passing O71 cell; E218 reports searched 2026-12-03; E216 price records 2026-11-26 (>7d); O36 leaf searches (bugHunt etc.) for new rows.
