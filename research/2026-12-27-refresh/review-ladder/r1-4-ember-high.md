# Rung 4 (ember-high) — review of v3.14.0 at `6de07342`

Read first: PLAN.md (WBS/acceptance), AGENTS.md, triage-log.md (rungs 1–3: F1–F4 accepted Low, OQ1–OQ2 rejected/pending), and the 7.2b build record. Triaged findings F1–F4 are **not repeated** below.

## Findings

**1. Low — `methodology.md:163`: departed Gemini 4 Carbon named in present tense as a current non-ranked row.**
The O72–O127 summary paragraph ends: “Gemini 4 Carbon has no admitted route, so it is not ranked on the Plan basis (O224)”. Gemini 4 Carbon is not in the v3.14.0 cohort:
- `python3 -I -c` comparing `research/2026-12-27-refresh/aa/cohort.json` configurations with `data/scores.json` `models`: sets equal (41 ids, empty symmetric difference); `gemini-4-carbon` in neither (`carbon in models: False`).
- `site/models/gemini-4-carbon/index.html`: *No such file or directory* (page deleted by `remove_stale_model_pages`); the new e2e test in `6de07342` asserts no page links to it.
So the sentence asserts a current ranking state for a model that left the roster (departed in v3.11.0, O230). This clause is distinct from rung-3 F4 (three-stage wording in the same paragraph).
*Minimal fix:* date it or drop it in the emitting catalogue text (e.g. “Gemini 4 Carbon, until it left the cohort, had no admitted route…”), regenerate `methodology.md`/`site/`, red-first pin in the emit-docs wording test.

No other findings. In particular, `tests/e2e/site.test.mjs` (`6de07342`) is a genuine re-pin, not a weakening: exact counts (41 cohort, 5 Frontier Leaders), exact worked-example figures (`$344.89`, `11.72×`, `$29.44` replacing `/\$\d/`), tb4 `63` / `27 of 60` / `36` api-only, plus a new no-departed-link assertion.

## Checked and found fine

- **Ranked rows have every leaf (O36):** for common/max/aicd in `data/scores.json`, every ranked row's `quality.leaves` keys exactly equal its track leaves (10/11/12) and `coverage == 1.0`; counts 20/5/10 ranked of 41.
- **Cohort identity:** `research/2026-12-27-refresh/aa/cohort.json` (41) ≡ `data/scores.json` models (41).
- **Headline figures vs data:** API leader `gpt-6.2-sol` value 51.66 → README 51.7; Plan leader `muse-ember-1-1` 57.76 → 57.8; GPT-6.2 Sol (high) $344.89 / 11.72× / $29.44 matches README, `site/plans/` worked example, and `chatgpt-plus-gpt-6.2-sol-user-reports`.
- **E370 stubs:** `gpt-6.1-sol`, `gpt-6.2-astra` have `frontierPhysics=null`, `aaEvalCost=null`, listed incomplete (frontierCode supplement present, AA leaves missing) — no Dec-17 value carried. GPT-6 Luna (low) `frontierPhysics = 0.0` counts.
- **E371/E372/E375/E378/E379 routes in `data/plan_cost_routes.json`:** 27 Opus/Sonnet 5.6 assumption routes (9 configs × 3 plans); Ember high/xhigh clones at 10.92, `user_assumption`/`owner_measurement`, no `ownerMeasurementReportPair`/`sameModelAcrossEfforts`; Argon $15→1.5, Kimi K3.1 Pro $60→6.0, Muse Go $60→6.0 (×3), DeepSeek 1017 kept at 2026-11-11; seven E379 reports stamped `admittedOn 2026-12-03` with multiples 11.72/8.19/27.93 preserved.
- **a15 freeze:** all three `data/v3_frozen*.json` are `v3-2026-12-28-a15{,-common,-aicd}`, `frozenAt 2026-12-28`, `freezing=true`; `releaseHold.hold=false` on all tracks; tb4 `rowN=63`, 60 priced rows, site text “27 of 60 rows have a plan route” matches.
- **E380 code on its merits** (`valuerank/value_v3.py` `_valuation_outside_entries`, `valuation_outside_reason`): valuation-outside rows stay ranked/scored, are removed from G only, disclosed with factor/unclipped score/value/rank; Plan current-tariff hull correctly uses the `planCost` ratio bounds as in `blocker_domain` (line 658/1677); E37 partial rows stay in G (test at `test_clip_gate_valuation_outside.py:525`).
- **Targeted tests:** `tests/test_build_scores.py` — 161 passed (the 19 failures recorded in 7.2b are resolved at HEAD); `test_clip_gate_valuation_outside.py` + `test_e366_banded_valuation.py` — 34 passed.
- **Site spot-checks (2–3 pages vs data):** `site/plans/` worked example, `site/models/claude-opus-5-6/` (correctly “Not ranked… no VulcanBench Frontier v4”), `site/models/gpt-6-1-sol/` (`<h1>GPT-6.1 Sol` with no effort suffix, matching E370 stub naming in the e2e re-pin).
- **No test weakening found** in the `origin/main...HEAD` test diff beyond data-forced re-pins (departed-model probe subjects re-pointed to ranked equivalents; pins remain exact literals).

## Open questions

- **E380 remains owner-pending and is load-bearing:** without it, Claude Fable 5.2 (max) at beyond-factor 2.27 (common) / 2.62 (max) and 2 beyond-anchor rows vs allowance 2/1 would hold the clip gate. The owner decision covers this; per instructions I do not count non-approval as a finding.
- F1–F4 (triaged Low, accepted) still stand in the tree (e.g. `valuerank/positioning.py:97` “9 quality leaves”, `methodology.md:235` anchor version) — noted only to confirm they were not re-raised; fixes are scheduled between rounds.

Nothing was edited, staged, or committed.

<!-- tool calls: {"ctx_read": 8, "bash": 44, "ctx_grep": 1} -->
