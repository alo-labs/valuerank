## Findings

1. **Low — `methodology.md:235` / `valuerank/emit_docs.py:1297`: the Machine-readable files list mislabels `data/v3_frozen.json`'s anchor version.**
   - Defect: the line links `data/v3_frozen.json` but cites the *common* track's anchor version.
   - Evidence:
     ```
     $ grep -o '"anchorVersion": "[^"]*"' data/v3_frozen.json data/v3_frozen_common.json
     data/v3_frozen.json:        "anchorVersion": "v3-2026-12-28-a15"
     data/v3_frozen_common.json: "anchorVersion": "v3-2026-12-28-a15-common"
     $ sed -n '235p' methodology.md
     - [data/v3_frozen.json](data/v3_frozen.json): frozen anchors, bar policy and anchor policy for anchor version `v3-2026-12-28-a15-common`
     $ sed -n '1297p' valuerank/emit_docs.py
     - [data/v3_frozen.json](data/v3_frozen.json): frozen anchors, bar policy and anchor policy for anchor version `{v3['anchorVersion']}`
     ```
     `v3['anchorVersion']` is the common track's (`data/scores.json` `v3.anchorVersion = v3-2026-12-28-a15-common`), while the linked file is the max track's freeze. The same template existed on main (where the mismatch was `…-a13` vs `…-a13-common`), so it is carried forward, not introduced by this branch.
   - Minimal fix: in `emit_docs.py`'s machine-readable-files list, either link `data/v3_frozen_common.json` for that line or cite the max track's anchor version (`v3Tracks['max']['anchorVersion']`) for `v3_frozen.json`; regenerate `methodology.md`.

No other finding with evidence. (The rung-1 triaged `positioning.py:97` “9 quality leaves” item is still present at `README.md:252`/`methodology.md:151`, but per instructions it is not repeated here without new evidence.)

## Checked and found fine

- **Ranked rows have every leaf (O36):** `python3 -I` over `data/scores.json` — for common (20 ranked), max (5), aicd (10), every ranked row's `quality.leaves` keys cover its track's leaf list (`frontierPhysics` present, no `critpt` leaf); no missing-leaf output. Cohort 41, ranked+listed = 41 on all three tracks; API and Plan ranked sets coincide.
- **Published headline figures match data:** README `v3.14.0`, methodology 3.12.0, anchor `…-a15-common`, “20 ranked of 41”; computed from `scores.json`: API leader `gpt-6.2-sol` value 51.7, Plan leader `muse-ember-1-1` 57.8 (quality 48.4), quality leader `gemini-4-neon` — all as printed in `README.md:7,19`. `site/index.html` contains 57.8/51.7; `site/models/claude-opus-5-6*` and `muse-ember-1-1*` pages exist, no departed-model pages (`opus-5-5`, `haiku-5-5`, `carbon`) under `site/models/`.
- **Cohort consistency:** ids in `research/2026-12-27-refresh/aa/cohort.json` (41) exactly equal `data/scores.json` model ids; `data/tb4.json` `cohortN 41`, `matchedN 9`, `cohortRows 9`. (There is no `data/aa/cohort.json`; the research copy is the one hashed in the plan, sha256 `ce013b3c…` matches WBS 1.2b.)
- **Plan routes (E371/E372/E375/E378/E379):** 275 routes; Argon Go route multiple 1.5 at $15 (2026-12-26, no “2026-11-30” text), Kimi K3.1 Pro Go 6.0 at $60, three Muse Ember Go routes at 6.0/$60; 27 Claude 5.6 Wokey routes (9 configs × 3 plans) all `user_assumption`/`owner_admitted_gateway_median` with donor `claude-*-wokey-o235`; Ember high/xhigh Muse Code clones at 10.92 donor `muse-code-power-muse-ember-1-1-owner-reading`; DeepSeek 1017 kept at 2026-11-11 capture. E379 routes carry `admittedOn: 2026-12-03` on all seven reports, multiples 11.72 / 8.19 / 27.93 unchanged.
- **E380 on its merits (`valuerank/value_v3.py`, commits 8b54a533/d5178b1b):** valuation-outside rows (Fable 5.2 ×3, E170-unverified) stay ranked and clipped, are excluded from clip-gate population G (common api `rows 17` of 20, plan 9; max 3/3; aicd 10/5 with empty outside lists), and are disclosed in `valuationOutsideGate` with factor, `exceedsFactorLimit`, unclipped score/value/rank; `releaseHold.hold=false` on all three rankings and the E380 manifest rule is informational (“never holds”) — matches the 7.2b record's step-4 figures. The O94 part is gated on the freeze applying it (`_freeze_applies_o94`, `freezing: True` recorded in all three a15 files). Targeted test file passes: `pytest tests/test_clip_gate_valuation_outside.py -q` → 19 passed.
- **No cross-version/effort transfers found in the diff:** FrontierPhysics reads only `frontierphysics` (new leaf key, CritPt kept raw/unscored in `build_aa_metrics.py`), AutomationBench reads only `automationbenchPartialScore`, FrontierCode 2.0 reads `frontiercode20` with old-spelling fallback and never bare `frontiercode` (`aa_fraction_leaves`, `frontiercode20_value`). Basket task counts 100 (AutomationBench v1.5) / 54 (FrontierPhysics) consistent across `basket.py`, `value_v3.py` sampling.
- **Tests:** diff scan of `tests/` shows re-pins tied to data facts (stamp, cohort ids, departed probe subjects) with assertion shapes preserved; the 19 `test_build_scores.py` failures recorded in the 7.2b record no longer reproduce at HEAD (161 passed). No pin-to-window weakening, skip, or vacuous branch found in the spots checked.

## Open questions

- E380's review-flag rank trigger (`value_v3.py:3330`) counts *inside-anchor* valuation-outside rows too, whereas the `gateRule` text (`value_v3.py:1810`) is ambiguous about whether “any such row” means only beyond-anchor rows. In this release inside rows' clipped/unclipped ranks agree (e.g. common plan: 12/12, 17/17), so the flag outcome is unaffected; worth a clarifying sentence or a narrowing test, but it is informational-only and never holds.
- E380 remains owner-pending by design (merge hold covers approval); not counted as a finding per the triage log.

<!-- tool calls: {"ctx_read": 5, "bash": 20} -->
