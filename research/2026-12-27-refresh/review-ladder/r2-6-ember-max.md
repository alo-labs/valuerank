# Rung 6 (round 2), ember-max — release-candidate review of 3898f5fb

## Findings

**None.** No new defect found with evidence. (Two already-triaged items remain open and are not re-raised — see "Checked and found fine".)

## Checked and found fine

**Round-1 fixes F1–F8 landed (`git diff 6de07342..HEAD`):**
- F1: `valuerank/positioning.py:93-99` now derives the count from `q.TRACKS[q.DEFAULT_TRACK]`; output verified by execution: "8 of the ValueRank ranking's 10 quality leaves" (common has 10 leaves: 8 AA-sourced, `bugHunt`/`vulcanBench` independent; all three tracks' weights sum to 100.0). Present in README.md:252 and methodology.md:151.
- F2: `valuerank/emit_docs.py:1180-1183` emits one line per frozen file with its own `anchorVersion` read from that file; methodology.md lists `v3_frozen_common.json`→`…-a15-common`, `v3_frozen.json`→`…-a15`, `v3_frozen_aicd.json`→`…-a15-aicd`. All three committed files carry those versions with `freezing=true`.
- F3/F8: `valuerank/value_v3.py:1855` (`if "freezing" in frozen: return frozen["freezing"] is True`) and `:3288,3361` (accumulate `valuation_fired_details`, join with `"; "`). Verified in published data: common and max manifests name **both** bases ("on api: …; on plan: claude-fable-5-2@claude-max-20x …").
- F4: all three published "three-stage" sites reworded (`emit_docs.py:581`, methodology.md:164, the O224/O230 clause, and the manifest gate text in `value_v3.py`); `grep -c "three O71 stages"` = 3 in both scores.json and methodology.md.
- F5: `data/plan_cost_routes.json` `o72Application` now past tense ("had no admitted route … until it left the cohort (O230)").
- F6: `valuerank/site/viewmodel.py:125` and `valuerank/quality.py:78` state 80 points/O236, sixth column and consistency penalty excluded.
- F7: `tests/e2e/site.test.mjs` filesystem-walks every `site/**/index.html` and asserts every `/models/<slug>/` href resolves.

**E380 on its merits (owner-pending; not counted as a finding):** implementation matches its stated `gateRule` (`value_v3.py:1810`). The remedy-reachability premise holds in code: `anchor_eligibility` can never reference an E170 outcome-3/4 row, and `freeze()` calls `anchor_population(..., freezing=True)`, which leaves O94 rows out of every freeze — so no versioned re-freeze could ever clear such a row under O120. Disclosure verified against data: for common·api `claude-fable-5-2`, factor recomputed 17359.50/7660.55 = 2.26609… (matches `beyondFactor 2.266090159930984`, `exceedsFactorLimit=true`), unclipped rank 14 recomputed from published values, published cost score clipped to 0.0 with rank 10 retained — i.e. rows stay ranked and clipped, gate `hold=false` on all three rankings, `releaseHold.hold=false`.

**Data consistency (spot-checks over committed JSON):**
- `research/2026-12-27-refresh/aa/cohort.json` ids (41) == `data/scores.json` models (41), no missing/extra.
- Every ranked row in all three tracks has every leaf of its track in `quality.leaves` (common 20 rows/10 leaves, max 5/11, aicd 10/12 — zero missing), and every ranked row carries both an API value and a Plan cost.
- README headline figures match scores.json exactly: GPT-6.2 Sol (max) leads API at 51.7, Muse Ember 1.1 (max) leads Plan at 57.8 with quality 48.4.
- `data/tb4.json` cohortN 41; `data/plan_cost_routes.json` 275 routes, asOf 2026-12-26. Site spot-check: `site/index.html` shows v3.14.0; `site/models/claude-fable-5-2/index.html` carries the valuation flag text; departed-model pages (haiku-5-5, opus-5-5, gemini-4-carbon) are absent from `site/models/`.

**Tests:** `tests/test_clip_gate_valuation_outside.py` + `tests/test_site_viewmodel_units.py` — 55 passed; the F2/F5 emit tests — 2 passed. No skip/xfail markers found in `tests/`; the new `pytest.approx` uses in the main→HEAD diff are exact-value comparisons (weights sum, derived cost-per-task), not windows replacing pins.

**Already triaged, still open, not re-raised:** CF1 (the F1 leaf-count assertion at `tests/test_emit_docs_main.py:593-597` derives its expectation from `q.TRACKS`, so it is circular — accepted Low, test-only fix pending) and R2-5F1/F2 (E380 passed/vacuous detail wording, accepted Low in the E380 bundle). Neither has new evidence beyond what the triager recorded; in the current data the aicd vacuous detail is accurate (its `valuationOutsideGate` is empty on both bases).

## Open questions

- E380 remains owner-pending (merge hold). On the merits the code faithfully implements its stated rule; the only open point is the policy carve-out from O120's re-freeze remedy, which is the owner's to approve or reject.

<!-- tool calls: {"ctx_read": 7, "bash": 44} -->
