# Rung 6 review — ValueRank v3.14.0 (HEAD 6de07342)

Read first: triage log (F1–F7 already accepted; not repeated below), PLAN.md WBS/acceptance, AGENTS.md, real-7.2b record.

## Findings

**1. Low — E380 review-flag detail names only the first firing basis (value_v3.py:3340-3348 region, `score()`)**
The flag detail is set once and never aggregated:
```python
if fire:
    detail = (f"valuation-outside rows beyond an anchor on {basis}: " + ...)
    if valuation_flag["status"] != "fired":
        valuation_flag = {"status": "fired", "detail": detail}
```
Evidence (committed `data/scores.json`, max track): both bases fire — api (2 beyond, allowance 1) and plan (claude-fable-5-2@claude-max-20x clippedRank 4 vs unclippedRank 5). Yet the published manifest detail reads only: *"valuation-outside rows beyond an anchor on api: claude-fable-5-2, claude-fable-5-2-xhigh (2 beyond; allowance max(1, 10% of 5 ranked rows on the basis) = 1)"*. A reader cannot tell the plan basis also fired. New evidence distinct from rung-2 OQ1 (trigger semantics) and F3 (`freezing: False`).
Minimal fix (with the E380 bundle, owner-pending): collect firing entries across bases/workloads and join their details, instead of first-fire-wins.

No Critical/High/Medium findings.

## Checked and found fine

- **Ranked completeness (scope 2):** common 20 rows × 10 leaves, max 5 × 11, aicd 10 × 12 — every leaf non-null, matching `quality.TRACKS` leaf sets exactly. GPT-6 Luna (low) `frontierPhysics` z = 0.0 from AA field `frontierphysics` (E367, zero counts). All ranked rows carry both api and planScore values.
- **E370 stubs:** `gpt-6.2-astra*`/`gpt-6.1-sol` have no AA leaves/cost (`overallScore` None); `listedIndicative` quality (58.4/56.1, coverage 43%) renormalises only present leaves (Cognition `frontierCode` supplement 0.3965–0.4419 in `data/leaf_evidence.json`, plus Bug Hunt/VulcanBench), api/plan values null in common — O41/O224 as specified.
- **Cohort/data consistency:** `research/2026-12-27-refresh/aa/cohort.json` sha256 `ce013b3c…47002` matches PLAN 1.2b literal; its 41 ids exactly equal `data/scores.json` models (41). `data/tb4.json` rowN 63, `capturePath` = `data/tb4-scrape.json`; 60 priced rows, 27 plan-priced (matches site text). `price_records.json` observedAt 2026-12-27 (≤7d before cutoff), banded Astra record present. Cognition `capturedOn` 2026-12-27. Swe-track clocks: aiCodingDaily 2026-12-26, vulcanBench 2026-12-15 (still v4), argoBench 2026-12-22, livebench2Overall 2026-11-06 (O211).
- **Plan registry:** E379 — all three report-pair routes carry `admittedOn 2026-12-03` on every report, multiples unchanged (11.72/8.19/27.93). E375 — Argon $15/1.5, Kimi K3.1 Pro $60/6.0, DeepSeek 1017 kept at capturedOn 2026-11-11. E378 — three Muse Go routes present, single modelIds, 60/10/6.0, `provider_dollar_limit`. E372 — high/xhigh clones grade `assumption` in both `plan_routes.evidence_grade` and `site.evidence.route_grade`, donor has no report-pair fields on clones. E371 — 27 Claude 5.6 assumption routes, all grade `assumption`. 0 unresolved `donorRouteId`s. `planAllowanceCells`: 80 cells, 0 passing (matches record). O127 sentence present in scores.md naming the three stamped routes (verified by running `_o127_carried_routes` on committed data → exactly those three).
- **E380 on its merits:** valuation-outside rows (Fable 5.2 ×3, outcome 4) stay ranked/clipped and are disclosed with factor, side, unclipped score/rank; clip entries show `rows` counting only G (common api 17/plan 9, max 3/3) with `hold=false` everywhere; `currentTariffCostUsd` formula in `d5178b1b` correctly reuses the pre-existing `bounds` ratios (`planCost = [low/high, high/low]`, value_v3.py:658) — no ranked outcome-3 row exists in this build to exercise it. Empty-G branch shape matches `clip_gate` keys.
- **Published text (scope 3):** README leaders match `data/scores.json` (Plan Muse Ember 1.1 (max) 57.8, API GPT-6.2 Sol (max) 51.7, quality Gemini 4 Neon (xhigh) 63.2); "1 of 20 rows identified" matches the single `set-identified` plan row. Site spot-checks: `/` and `/plans/` carry 57.8/51.7; zero `href="/models/gemini-4-carbon/"` in index/plans/methodology/changelog. ( methodology.md:163/164/235 stale strings are F2/F4/F5 territory — already accepted, not repeated.)
- **e2e re-pin commit 6de07342:** pins are exact and data-forced, several strengthened (regex `/\$\d/` → `$344.89`, `11.72×`, `$29.44` matching `gpt-6.2-sol-high` api costUsd 344.885…/multiple 11.7155; 8→5 Frontier Leaders rows, 38→41, 60→63 tb4 rows, 27 of 60 plan-routed, `GPT-6.1 Sol` stub name). No skipped/vacuous weakening found.
- **Code (scope 1):** no cross-effort/version transfers found — E369 fallback reads only `frontiercode20`→`frontierCode20` (never bare `frontiercode`); AutomationBench reads only `automationbenchPartialScore`; FrontierPhysics only `frontierphysics` (CritPt kept raw). `check_regime_bounds` carried exemption is scoped to snapshot-`carried` ids. x*x-for-x**2 changes are determinism-only.
- **Tests:** `tests/test_build_scores.py` → **161 passed** at HEAD (the 7.2b record's 19 fixture failures no longer reproduce); `test_clip_gate_valuation_outside.py` + `test_e4c_release.py` → 31 passed.

## Open questions

- E380 itself remains owner-pending (merge hold covers it; not a finding). Finding 1 above is the only E380-code defect I found beyond accepted F3.
- The `repo_copy` missing-file guard in `tests/conftest.py` (recorded deviation in the 7.2b record) is behaviour-neutral on a committed tree; whether it should stay permanently is a coordinator call, not a defect at this HEAD.

<!-- tool calls: {"ctx_read": 6, "bash": 34} -->
