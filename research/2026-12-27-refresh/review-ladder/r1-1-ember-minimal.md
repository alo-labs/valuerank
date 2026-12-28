## Findings

1. **Low — Published “8 of the ValueRank ranking’s 9 quality leaves” sentence has the wrong denominator**  
   **File:** `README.md:252`, `methodology.md:151` (generated from `valuerank/positioning.py:97`)  
   **Defect:** For v3.14.0 the common/ValueRank ranking has 10 quality leaves, so the published provenance sentence should read “8 of … 10 quality leaves” (the 8 AA-sourced leaves), not “8 of … 9”.  
   **Evidence:**
   ```bash
   python3 -I -c "
   import json; s=json.load(open('data/scores.json')); r=s['v3']['rows'][0]
   print(len(r['quality']['leaves']), sorted(r['quality']['leaves']))"
   # 10 ['automationBench', 'bugHunt', 'frontierCode', 'frontierPhysics', 'gdpPdf',
   #     'hle', 'omniscience', 'tbScience', 'terminalBench', 'vulcanBench']
   grep -n "8 of the ValueRank" README.md methodology.md valuerank/positioning.py
   # README.md:252, methodology.md:151, valuerank/positioning.py:97 all say “9”
   ```
   The two non-AA leaves are `bugHunt` and `vulcanBench`; the other eight are AA-sourced, which makes the numerator right and the denominator wrong. This is pre-existing wording carried onto the new version/date by the refresh, so it now republishes a stale count in v3.14.0.  
   **Minimal fix:** Change `valuerank/positioning.py:97` to “8 of the ValueRank ranking’s 10 quality leaves”, regenerate docs/site, and update any golden pinning the old sentence.

No Critical, High, or Medium findings were identified with new evidence beyond the triage log.

## Checked and found fine

- **Release/data identity:** `data/scores.json` reports `version v3.14.0`, `observedAt 2026-12-28T00:10:50Z`, and `releaseHold {"hold": False, "heldRankings": []}`. README/methodology name methodology 3.12.0 and the a15 anchor ids (`v3-2026-12-28-a15[-common|-aicd]`), matching the build record.
- **Ranked-row completeness:** For all three tracks (common 20 rows, max 5, aicd 10), every ranked row carries a non-null `z` for every leaf of its track (common 10 leaves including `frontierPhysics`; max adds `livebench2Overall`; aicd adds `aiCodingDaily` and `argoBench`). No ranked row was missing a leaf in my JSON check.
- **README headline figures vs data:** “GPT-6.2 Sol (max) leads the API ranking at 51.7” and “Muse Ember 1.1 (max) leads the Plan ranking at 57.8” (`README.md:19`) agree with `data/scores.json` (top API value 51.66 for `gpt-6.2-sol`; plan leader is `muse-ember-1-1`). Cohort/ranked counts in README (41 roster, 20 ranked common; 5 max; 10 aicd) match `scores.json` tracks.
- **E380 on its merits (8b54a533, d5178b1b):** The change correctly implements its stated logic: rows with `valuationGate.outcome` outside `GATE_SCORED` (outcomes 3/4) — and O94 rows only from an a15+ freeze via `_freeze_applies_o94` — are excluded from the clip-gate population `G` in `score()` (they are dropped from `costs` before `clip_gate`) while remaining ranked and clipped, with disclosure in `valuationOutsideGate` (reason, side, factor, exceeds-limit, unclipped score/value/rank, and `currentTariffCostUsd` only for outcome-3 available bounds). In the published data this fires exactly for the Fable 5.2 rows (`valuation basis unverified`, `currentTariffCostUsd: null`, as expected for outcome 4), and the manifest’s “clip gate (E20): passed” plus “valuation outside gate (E380): fired … informational only … never holds” entries are internally consistent (`common: 2 beyond = allowance 2, fired only because ranks differ; max: 2 beyond > allowance 1`). `tests/test_clip_gate_valuation_outside.py`: **19 passed**. (Owner approval of E380 itself is covered by the merge hold per the triage log and is not counted as a finding.)
- **Plan routes spot-checks:** E379 stamps present: `chatgpt-plus-gpt-6.2-sol-user-reports` (11.72), `…-astra-…` (8.19), `google-ai-pro-gemini-4-neon-…` (27.93) each carry `admittedOn: 2026-12-03` on every independent report. E372 clones present at 10.92 with `donorRouteId` = the owner-reading donor, graded assumption; E375 Argon route at $15/1.5 and Kimi K3.1 Pro at $60/6.0, captured 2026-12-26; E378 Muse Ember Go routes at $60/6.0. No cross-effort or cross-version transfers found in these checks.
- **AA field readers:** Code reads `frontierphysics` only for the new leaf, `automationbenchPartialScore` only (new name, no old fallback), and `frontiercode20` with old-spelling fallback and never the bare `frontiercode` (`valuerank/build_aa_metrics.py` `frontiercode20_value`, `PRIMARY_EVALUATIONS`). Basket: AutomationBench 657→100 tasks, CritPt residual replaced by FrontierPhysics 54 at weight 0.10 (`valuerank/basket.py`). Cohort file at its committed location `research/2026-12-27-refresh/aa/cohort.json` hashes to the PLAN-recorded sha256 `ce013b3c…47002`.
- **Tests not weakened on the evidence checked:** Re-pins in `test_site_viewmodel_golden.py` are literal data re-points (cohort 41, ranked 20, methodology 3.12.0, routes 275) with assertions still exact (`==`, `pytest.approx` with tight tolerances), not windows/skips. The 19 `test_build_scores.py` fixture-drift failures noted in the build record no longer reproduce at HEAD: **161 passed**.
- **Published text spot-checks:** Departed models (e.g. Claude Opus 5.5, Haiku 5.5, Gemini 4 Carbon) appear in README/methodology only as departed/listed/historical references, not as current ranked rows; not-ranked lists name the new 5.6/Astra rows with their missing leaves. A spot-check of generated site pages (`site/index.html`, rankings/model folders) shows the 41-configuration cohort present. (Site HTML was not reviewed line-by-line, per scope.)

## Open questions

- E380 remains owner-pending (merge hold): does the owner accept valuation-outside rows leaving the clip gate while staying ranked/clipped, given common/max now publish `passed` clip gates with fired E380 review flags? (Not a finding per triage-log instruction; recorded here only because the published manifest text now asserts the E380 behavior as live.)
- Should the stale-denominator sentence (Finding 1) be fixed before merge, or is it accepted as a carried pre-existing line for a later text pass?

<!-- tool calls: {"ctx_read": 4, "bash": 12} -->
