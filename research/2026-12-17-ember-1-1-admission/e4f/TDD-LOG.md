# E4f TDD log — O209 review of r248 / v3.13.0

Pinned clock for all regeneration: 2026-12-17T08:32:22Z (data/ranking_summary.json observedAt; e4c/regen.sh reads it).
Brief: planning/ember-1-1-admission/E4F-O209-FIX-BRIEF.md. Review: research/2026-12-17-ember-1-1-admission/o209/REVIEW-r248.md.

## Verification before edits (committed data, no memory)

- H2: scores.json v3Tracks.max diagnostics.workloadCrossCheck status=defined n=8 minRows=8 tau=1.0; labelGate=null; headline bar certified. Draft src:117 says suppressed/withheld — wrong.
- M1: rank-changed-on-either-basis in data/v3_dual_run_common.json = 20/29, v3_dual_run.json = 8/8, v3_dual_run_aicd.json = 0/14 (computed from rows[].api/plan previous vs current rank). Ledger.md:3266 says 27/29, all 8, 11/14 — stale (first-freeze).
- M2: data/plan_cost_routes.json:9603 O234 note says "after the 2026-12-03 cutoff … moves no ranking (not in cohort)". Source: route was hand-inserted at fa25d947; e4c/apply_plan_registry.py does not rewrite that note. Fix belongs in apply_plan_registry.py (idempotent rewrite) + regenerate routes JSON.
- M3: valuerank/emit_docs.py:60 "points / 90" vs methodology.md:143 "points of 80 | z = 100 × points / 90". Draft src:28 "90 points in all"; src:79 "10-point bug-finding column" (board now 20, ledger:3252-ish O236 entry).
- M5a: scores.json v3 rows with impliedBandTokens = 9 ranked rows (gpt-6.1-sol, gpt-6.1-sol-medium, gpt-6-luna-{low,medium,high,xhigh}, claude-haiku-5-5{-low,-medium,base}); muse-ember-1-1 reconciles flat, impliedBandTokens null. Draft src:162 ("GPT-6 Luna, GPT-6.1 Sol, Claude Haiku 5.5 and Muse Ember publish whole-number…") implies Ember ranked-banded — wrong.
- M5b: archived OpenAI map (e4e/prices/openai-pricing-data.Y2R97SI_.js, map r "standard") also lists gpt-6.3-astra, gpt-6.2-astra, gpt-6.2-sol, gpt-6.1-terra — all reconcile flat (no impliedBandTokens in scores.json). Draft src:58 "eleven rows whose providers publish a band" overclaims scope.
- M5d: value_v3.py:603-622 returns GATE_COMPATIBLE ("compatible as captured") for banded; ledger.md E366 entry says "compatible after evidenced revaluation" path — align ledger to code.
- M6: price_records.json banded records effectiveFrom="2026-12-17" with observedAt 06:13:39Z (Anthropic, e4b archive) / 09:38:33Z (OpenAI) / 09:39:00Z (Meta) — observation day, not published effective date (E141). AA snapshot 04:54:47Z predates OpenAI/Meta reads.
- M7: "thirteen" in ledger E170 entry names 14 configs (11 banded + 3 Fable 5.2). Count: Luna 4 + Sol 2 + Haiku 3 + Ember(1.0) 2 = 11 banded; Fable 5.2 base/high/xhigh = 3; total named = 14.
- M4: draft src:95 O223 paragraph renders live fig:release.cutoff (2026-12-17), fig:aa.capturedAt, max/aicd anchorVersion (a14), fig:aicd.planAicdRows; src:47 O223 re-freeze renders {{max:anchorVersion}} (a14) on 2026-12-03 cohort; src:63 dual-run sentence says "a9 … anchor version {{max:anchorVersion}}" (a14) and O132 paragraph renders live cutoff/capture; src:162 "second under v5.0.2" should be third (2026-11-26 first, 2026-12-03 second, 2026-12-17 third); src:61 O219 plan highs render live a14 (500.25/195.44) instead of O219's 997.35/391.32 (ledger.md:2976); src:88 O221 references render live count (6) instead of 10 (draft-r240.md); src:179 rankingCoverage previousVersion=v3.9.0 from data/previous_ranking_coverage.json — see REPORT rebuttal/freeze discussion.


## TDD red (M2, M3 code changes)

Test file: `research/2026-12-17-ember-1-1-admission/e4f/test_o209_fixes.py` (new; brief: code changes need a test that fails first).
Runner on this Mac: `~/projects/valuerank/.venv/bin/python -m pytest` (Python 3.13.12, pytest 9.1.1; read-only use of that venv's interpreter, no writes to that clone; the Homebrew 3.15 has no pytest and /usr/bin/python3 is 3.9, which cannot parse emit_docs.py's PEP 701 f-strings).

Command: `~/projects/valuerank/.venv/bin/python -m pytest research/2026-12-17-ember-1-1-admission/e4f/test_o209_fixes.py -q -o addopts="" -p no:cacheprovider`

Red excerpt:
```
FF
test_m3_aicd_formula_divides_by_80: AttributeError: module 'valuerank.emit_docs' has no attribute 'LEAF_FORMULAS' (dict is named LEAF_TRANSFORMS; fixed in test next run, then the /90 assertion itself is the red)
test_m2_o234_route_note_amended: AssertionError: 'after the 2026-12-03 release cutoff' is contained here: "Dated 2026-12-17, after the 2026-12-03 release cutoff: it ages as fresh and moves no ValueRank ranking (Muse Ember 1.1 is not in the cohort; ...)"
2 failed in 0.20s
```

Red (corrected dict name LEAF_TRANSFORMS): `AssertionError: z = 100 × points / 90` and the M2 note assertion above. 2 failed.

## Green plan
- M3: emit_docs.py LEAF_TRANSFORMS aiCodingDaily -> "z = 100 × points / 80 (O236)".
- M2: apply_plan_registry.py gains an idempotent rewrite of the O234 route note to the amended wording; run it (it also re-applies its other idempotent writes), then regen.
- H1: perplexity review copy + changes extract regenerated with perplexity/tools/review_copy.py and changed_text.py (no hand edits), after draft render.
- All other findings are text/data corrections in draft-r248.src.md, ledger.md, AGENTS.md, price_records.json (+ e4e banded view), changelog.py, e4c/README.md, then e4c/regen.sh pinned + draft_figures check.

Green: `test_m3_aicd_formula_divides_by_80` passed after emit_docs.py:60 -> "z = 100 × points / 80 (O236)". `test_m2_o234_route_note_amended` passed after apply_plan_registry.py gained the idempotent O234-note rewrite and was run (addedRecords 0, addedRoutes 0 — only the note changed in plan_cost_routes.json). Note: running apply_plan_registry.py also appended its E4c suffix to price_records.json `review` (stale post-E366 text); that suffix is removed/replaced under M6/M7 below, in the same file, so the apply script's suffix logic must be updated too or the next run re-appends it. (Handled: see M6/M7 entry.)

M6/M7 (data, no code-outcome change): banded records in data/price_records.json and the e4e evidence view now carry effectiveFrom=null plus effectiveFromBasis (observed-only, E141; OpenAI/Meta reads 09:38:33Z/09:39:00Z after V=2026-12-17T08:32:22Z, Anthropic e4b archive 06:13:39Z; in-force-at-V inferred from AA's 2026-12-17T04:54:47Z costs). Review text: "eleven of the fourteen configurations (eleven banded plus the three Fable 5.2)". apply_plan_registry.py's stale E4c suffix-append block replaced with a strip-only guard so re-runs cannot re-add it. valuation_gate copies effectiveFrom into appliedRecord (now null) — no outcome change; test_e366 must stay green (checked under touched tests).

Text fixes applied before regen: H2 (draft:117 both sentences via live max cross-check/attemptCheck placeholders; changelog note; ledger E366 bullet; r248 history line), M3 draft:28/:79/:91, M4 freezes (:95 cutoff/chart/a10/subsetPooled literal; :47 a10; :63 a13-a14 + O132 literals 2026-11-01T06:10:00Z/05:53:05Z; :61 997.35/391.32; :88 5-to-10; :162 second->third; :179 v3.9.0 dated literal), M5a/b/c (:58 scope + flat OpenAI Long lines + bounds-only; :162 nine ranked band tokens, Ember 1.1 flat ranked, Ember 1.0 banded unranked), M5d ledger, M1 ledger counts 20/29, 8/8, 0/14, M7 ledger+price review fourteen, M6 price records, Low E365 heading + record date 2026-12-17 first-seen (apply source + data), AGENTS 90-point order, M8 e4c/README superseded-by-E366 + Ember 56.65 rank 1 (scores.json v3 muse-ember-1-1 api/value 56.649…, rank 1).

Draft render/check (pinned VALUERANK_NOW=2026-12-17T08:32:22Z, venv python):
- First check failed lint twice, both fixed in source (effort-qualified "Muse Ember 1.1 (max)" in today/undated sentences -> bare family name; "Muse Ember 1.0 rows" counted as a count -> "Muse Ember rows"). Re-render + check then passed with no output (exit 0). Rendered H2 sentence reads "defined on 8 configurations (at E41's eight-configuration floor since Muse Ember 1.1 joined at the 2026-12-17 re-capture, so the statistic is defined and Frontier Leaders' interval labels are issued again, O187)".
- Note: effectiveFrom null flows into scores.json appliedRecord on next build (regen below); valuation outcomes unchanged.

H1 regeneration (perplexity/tools/, no hand edits): `review_copy.py draft-r248.md perplexity/draft-r248.md draft-r248.md`, then `changed_text.py <r247 review copy in /tmp> perplexity/draft-r248.md perplexity/changes-r248.md "owner decisions O234 to O236 and the 2026-12-17 re-capture"` -> "42 paragraphs; 103341 characters". Verified NEW sides now carry 1 of 13, -63%, 3.08 (4.11), 3.64 to 2.82, 6 and 14, clipped list without Muse Ember 1.1/Tencent Hy4 Flash, and the draft:88/H2 sentences. (perplexity/draft-r247.md is not tracked, so A was generated to /tmp with review_copy.py from draft-r247.md, same tool.)
Regen: `bash research/2026-12-17-ember-1-1-admission/e4c/regen.sh` (venv python first on PATH, VALUERANK_NOW read from ranking_summary.json inside the script) -> CHECK_OK. methodology.md:143 now "points of 80 | z = 100 × points / 80 (O236)"; site/plans carries amended O234 note; changelog carries labels-issued sentence.

Green (touched modules only, venv python, `-o addopts=""` to skip coverage gate on this Mac):
- `test_o209_fixes.py tests/test_e366_banded_valuation.py tests/test_owner_measurement_route.py tests/test_e4b_aicd.py` -> 31 passed.
- `tests/test_draft_figures.py tests/test_emit_docs_main.py tests/test_emit_docs_golden.py` -> 53 passed.
- `tests/test_site_viewmodel_golden.py tests/test_plan_allowances.py` -> 42 passed.
- `tests/test_value_v3.py` -> 143 passed.
Regen diff audit: scores.json differs only in appliedRecord.effectiveFrom (2026-12-17 -> null) + evidence-bundle hashes; methodology.md only the AICD formula row; README/raw-data only bundle hash + artifact hashes; data/figures.json only meteringAnnouncements Meta date (E365 first-seen). No anchor, rank or score moved (anchors not re-frozen).

