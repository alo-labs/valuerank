# v3.14.0 release-candidate Review ladder: triage log

Candidate: branch claude/project-thread-tepg88. Round 1 starts at 991b25e9.
Each rung's findings are rated by the Triager (Opus 5.5 Medium) before the next rung runs. Accepted findings are fixed only after the whole ladder finishes, between rounds.
Clean round = no accepted Critical/High/Medium at any rung. Stop after two consecutive clean rounds.

Owner decision pending: E380 (rows valued outside their range leave the clip-gate population; commits 8b54a533, d5178b1b). Review it on its merits; do not treat it as owner-approved, and do not count "owner has not approved E380" as a finding: the merge hold covers that.

## Round 1

### Rung 1: ember-minimal (lane rl-r1-1, 01:41–01:44Z; model ember-1.1-free, effort minimal proven in 5 router hits)
Triager t-rl-r1-1 (claude-opus-5-5, medium), verdict file t-r1-1.md. Rung adequate: YES.
- F1 **Low, ACCEPTED**: `valuerank/positioning.py:97` `aa_dependence_note` says "8 of the ValueRank ranking's 9 quality leaves"; common has 10 leaves (8 AA, bugHunt and vulcanBench independent). Fix between rounds: red first in `tests/test_emit_docs_main.py:570`, then derive or correct the count to 10, regenerate README.md, methodology.md and site/.
Round clean at this rung: YES.

### Rung 2: ember-low (lane rl-r1-2, 01:46–01:51Z; model ember-1.1-free in 84 events, effort low proven in 21 router hits)
Triager t-rl-r1-2 (claude-opus-5-5, medium), verdict file t-r1-2.md. Rung adequate: YES.
- F2 **Low, ACCEPTED**: `valuerank/emit_docs.py:1297` (methodology.md:235) cites the common track's anchor version `v3-2026-12-28-a15-common` for `data/v3_frozen.json`, which holds the max track's `v3-2026-12-28-a15`; `v3_frozen_common.json` and `v3_frozen_aicd.json` are not listed. Carried from main. Fix between rounds: red first in `tests/test_emit_docs_main.py` near line 69 (the line linking `data/v3_frozen.json` must carry that file's own anchorVersion and not `-common`), then list each frozen file with its own version and regenerate.
- OQ1 **Low, REJECTED**: the E380 review-flag rank trigger counting inside-anchor rows matches the literal gateRule; informational, never holds; any rewording belongs to the owner's E380 review.
- OQ2: E380 owner-pending, not a finding. Rung-1 F1 repeated without new evidence, not re-rated.
Round clean at this rung: YES.

### Rung 3: ember-medium (lane rl-r1-3, 01:52–01:57Z; model ember-1.1-free in 148 events, effort medium proven in 31 router hits)
Triager t-rl-r1-3 (claude-opus-5-5, medium; effort medium proven in 8 router hits), verdict file t-r1-3.md. Rung adequate: YES.
- F3 **Low, ACCEPTED**: `valuerank/value_v3.py:1848` `_freeze_applies_o94` lets the aN suffix override an explicit `freezing: False`, against its docstring. Latent; no producer writes False. Fix between rounds: red first, `assert v._freeze_applies_o94({"freezing": False, "anchorVersion": "v3-2026-12-28-a15"}) is False` in `tests/test_clip_gate_valuation_outside.py` after line 419; then `if "freezing" in frozen: return frozen["freezing"] is True`. Part of E380 code; keeps E380's stated rule; bundle with the E380 changes under owner review.
- F4 **Low, ACCEPTED**: "three-stage" search wording is stale since O222 (four stages from 2026-12-02): `valuerank/emit_docs.py:581` `research_coverage_text` (methodology.md:164), plus methodology.md:205 build-gates row and the O75 clause at :163. Fix between rounds: red first on the literal in `tests/test_emit_docs_units.py:600`, reword to "a staged search (three O71 stages, four from O222, 2026-12-02)", fix the other two emitters the same way, regenerate methodology.md and site/.
- OQ1: E380 merits, not a finding. OQ2 **Low, REJECTED**: question about F3, no separate defect.
Round clean at this rung: YES.

### Rung 4: ember-high (lane rl-r1-4, 02:00–02:07Z, HEAD 6de07342; model ember-1.1-free in 188 events, effort high proven in 32 router hits)
Triager t-rl-r1-4 (claude-opus-5-5, medium; effort medium proven in 11 router hits), verdict file t-r1-4.md. Rung adequate: YES.
- F5 **Low, ACCEPTED**: `data/plan_cost_routes.json:1010` `o72Application` (printed verbatim by `valuerank/emit_docs.py:74` into methodology.md:163, site/plans/index.html, site/data/plans.json) says in the present tense that Gemini 4 Carbon "has no admitted route, so it is not ranked on the Plan basis (O224)"; Carbon left at O230. Fix between rounds with F4 (same string): red first in `tests/test_emit_docs_main.py` near the O224/O230 Carbon assertions (the stale clause must be absent), then past tense dated "until it left the cohort (O230)", decision content otherwise verbatim; regenerate.
- OQ1 (E380 load-bearing) and OQ2 (F1–F4 still in tree): not findings, REJECTED.
Round clean at this rung: YES.

### Rung 5: ember-xhigh (lane rl-r1-5, 02:09–02:16Z, HEAD 6de07342; model ember-1.1-free in 148 events, effort xhigh proven in 13 router hits)
Triager t-rl-r1-5 (claude-opus-5-5, medium; effort medium proven in 6 router hits), verdict file t-r1-5.md. Rung adequate: YES.
- F6 **Low, ACCEPTED**: `valuerank/site/viewmodel.py:125` `LEAF_NOTES["aiCodingDaily"]` says "(max 90)" and "overlaps Bug Hunt"; O236 made it 80 points with the sixth column and consistency penalty excluded. Latent (the benchmarks page uses the common track's leaves). Fix between rounds: red first (note must lack "max 90"/"overlaps Bug Hunt" and contain "80"), reword to the O236 wording in emit_docs.py, also the `valuerank/quality.py:78` comment; regenerate site/ (no output change expected).
- F7 **Low, ACCEPTED**: `tests/e2e/site.test.mjs:306-314` test name claims "no generated page" but loops over the 12 sampled PAGES. Fix between rounds: either rename to "sampled", or broaden to every site/**/index.html with a filesystem check, shown red on a planted link first. Orchestrator choice: broaden to every generated page and every departed slug (also closes the e2e Verifier's O1 Medium, nine departed slugs).
- OQ1 (E380 load-bearing), OQ2 (benchmarks page uses common leaves, by O226 design), OQ3 (currentTariffCostUsd unexercised by data): REJECTED, not findings.
Round clean at this rung: YES.

### Rung 6: ember-max (lane rl-r1-6, 02:18–02:24Z, HEAD 6de07342; model ember-1.1-free in 124 events, effort max proven in 18 router hits)
Triager t-rl-r1-6 (claude-opus-5-5, medium; effort medium proven in 11 router hits), verdict file t-r1-6.md. Rung adequate: YES (missed the common-track instance).
- F8 **Low, ACCEPTED**: `valuerank/value_v3.py:3333-3341` `score()` keeps only the first firing basis in the E380 manifest detail; the plan basis also fires on both max and common tracks but is never named. Fix with the E380 bundle (F3): red test in tests/test_clip_gate_valuation_outside.py (both bases fire; detail names "on api" and "on plan"), join every firing detail; regenerate data/scores.json and dependants (manifest detail text only).
- OQ1 (E380 owner-pending), OQ2 (conftest repo_copy guard; not in tree): REJECTED.
Round clean at this rung: YES.

## Round 1 result: CLEAN (no accepted Critical/High/Medium at any rung; Lows F1–F8 accepted, fixed between rounds). Clean streak 1 of 2.

## Round 1 fixes (between rounds)
- Executor x-r1fix (ember-1.1 at xhigh, proven: 224 events, 56 router hits xhigh), 02:26–02:39Z: F1, F2, F4–F7 in 0a4c0063; F3, F8 in 33441daa (E380, revertable alone). Regen CHECK_OK.
- Verifier v-r1fix (ember-1.1 at max, proven 27 hits), 02:40–02:45Z: all six criteria pass except two Low test-strength gaps (api-only fired case lost; frozen-file pairing checked loosely). Executor run adequate.
- Executor x-r1fix2 (ember-1.1 at minimal, proven 23 hits), 02:45–02:47Z: retrospective coverage for both gaps (9eb07ac8, ca6e1818). Verifier v-r1fix2 (max, 18 hits), 02:48–02:51Z: all pass, adequate; both test commits stay if E380 is dropped.

## Round 2 (HEAD 3898f5fb)
### Rung 1, ember-minimal (02:52–02:53Z): no findings; all eight round-1 fixes checked as landed. Triager (opus-medium, 02:54Z): OQ1 (internal "three-stage search" gate strings in value_v3.py) Low, rejected (unpublished, outside F4). Clean; rung adequate.
### Rung 2, ember-low (02:55–02:59Z): no findings. Triager (03:00Z): OQ1 E380 not a finding; OQ2 7.2b record's 19 failures Low, rejected (resolved in followup-tests.md); OQ3 dirty tree not a finding. Clean; rung adequate.
### CF1 (coordinator, cloud verify of 3898f5fb): F1's leaf-count assertion is circular (derived from q.TRACKS). Triager (opus-medium, 03:02Z): Low, ACCEPTED; fix between rounds, test-only: add literal pin (8, 10) and the "8 of ... 10" string, optionally the default track's exact key set; red by flipping one leaf's source. Low-only, does not break the streak.
### Rung 3, ember-medium (03:01–03:07Z): F1 Low (Opus 5.5 "are listed" present tense in claudeApplication) REJECTED: still literally true, 9 Opus 5.5 routes remain in plan_cost_routes.json; Haiku clause describes O235's terms. F2 Low (e2e model-link regex path-form only) REJECTED: no absolute model anchors in site/ apart from canonical self-links; hypothetical. OQ1 E380 / OQ2 not findings. Triager 03:09Z. Clean; rung adequate.
### Rung 4, ember-high (03:09–03:14Z): no findings. Triager 03:16Z: OQ1 E380 not a finding; OQ2 repeats CF1; OQ3 AICD label Low REJECTED (PLAN.md:448-450 keeps it); OQ4 O94 limb unexercised by data Low REJECTED (coverage observation). Clean; rung adequate.
### Rung 5, ember-xhigh (03:16–03:20Z): R2-5F1 Low ACCEPTED (E380 manifest's initial vacuous detail "no valuation-outside ranked rows" is false when only inside-anchor outside rows exist; covering test pins nothing) — fix in the E380 bundle: keep status vacuous, reword detail to what is tested, exact-assert gate rows 0/status/detail red first; do NOT add a new passed status (would reinterpret E380). R2-5F2 Low ACCEPTED (E380 passed detail keeps only the first passing workload/basis, twin of F8) — accumulate and join passed details, new both-bases test red first. OQ1 E380 not a finding; OQ2 repeat. Triager 03:21Z. Clean (Low-only); rung adequate.
### Rung 6, ember-max (03:22–03:25Z): no findings. OQ1 (E380 owner-pending) REJECTED, not a finding. Triager 03:26Z. Clean; rung adequate.

**Round 2 result: CLEAN** (accepted findings Low only: CF1, R2-5F1, R2-5F2). With round 1 clean, the Review ladder ends (two consecutive clean rounds). Accepted Lows are fixed now, between rounds: CF1 by x-r2fix (test-only), R2-5F1/F2 by x-r2e380 (E380 bundle, revertable with it), each checked by the Verifier.

## Round-2 Low fixes verified (v-r2fix, Verifier Ember 1.1 Max, 03:37:44–03:50:34Z)

Served model and effort proven: 140 ember-1.1-free events; 35 OmniRoute calls carrying the brief's unique line, all reasoning_effort max. Report: v-r2fix.md.
Criteria 1, 2, 3 and 6 PASS with its own evidence: CF1 is insertion-only and a rename mutant fails the key-set pin; both new E380 tests fail against 3898f5fb's value_v3.py for the intended reasons; the regen re-run ends CHECK_OK with a clean tree and exactly one leaf moved; 234 passed across the five named files.
Orchestrator ratings (outside a Triager loop; the Verifier's verdict goes to the Orchestrator):
1. Missing Executor reports (Low) — rejected: the brief gave lane-relative paths; the reports exist at ~/projects/valuerank-lanes/run/x-r2fix.report.md:3 ("retrospective coverage") and x-r2e380.report.md:7 and :26 (red first for F1 and F2). Criterion 4 met; brief wording to use absolute lane paths from now on.
2. E380 commits do not revert as one mechanical set (Low) — accepted, no code change: 7523d824, cc3fb87b and 33441daa revert cleanly; d5178b1b conflicts only in docs, the CSV and a renamed release record (code files auto-merge). If the owner answers B, the drop is a hand-resolved revert followed by a re-plan (claude-fable-5-2 then holds common/API at a beyond-factor of 2.266), recorded in the decision list.
Assessor: x-r2fix adequate, x-r2e380 adequate. Ladder fixes accepted.
