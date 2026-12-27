# Verifier report — WBS 6a, V-loop round 3 (spec draft r249, R2-F1 fix)

Verifier: Ember 1.1 Max (pinned). Contract: PLAN.md rev 50, WBS 6a (lines
~415–430), draft `research/2026-10-19-methodology-codesign/draft-r249.src.md`.
Prior log read in full: `v-w6a-r1`, `t-w6a-r1`, `f-w6a`, `v-w6a-r2`,
`t-w6a-r2`, and the round-2 fixer report (`f2-w6a.report.md`, read via the
native reader; its summary was in the lane file). Since round 2 the only
claimed change is the one-line FrontierPhysics assert in
`tests/test_draft_r249.py::test_f2_pinned_facts_present` (R2-F1). Live tree
read-only except this report. All writer probes in a real copy under
`/private/tmp/vw6a3/tree/` (rsync copy, no symlinks), deleted at the end.
`draft-r249.md` was not rendered (7.2a does that). Light tests only.

## 1. (a) R2-F1 fix landed and is meaningful

`git diff HEAD -- tests/test_draft_r249.py` is exactly one line
(`d24f911a..0f452b6e`, line 139):

```diff
-    assert "FrontierPhysics" in body and re.search(r"FrontierPhysics[^|\n]{0,80}\b54\b", body)
+    assert "FrontierPhysics (54 tasks" in body
```

This is byte-for-byte the fix specified in `v-w6a-r2` Round-2 F1 and
`t-w6a-r2` R2-F1. Verified behaviourally in the throwaway copy (with
`PYTHONPATH` pointed at the copy so `draft_figures.SPEC_DIR` resolved to the
copy — first attempts without it silently read the real tree and stayed
green, which is why the copy is set up that way):

- Green: 12 passed on the unmutated copy.
- Exact-string mutation: replacing the draft's single
  `FrontierPhysics (54 tasks` (L85 leaf-table row) with
  `FrontierPhysics (XX tasks` → **1 failed** (`test_f2_pinned_facts_present`:
  `AssertionError: assert 'FrontierPhysics (54 tasks' in body`), 11 passed.
- Exhaustive mutation (the r2 loophole): replacing every `54 tasks` → `XX tasks`
  and `FrontierPhysics 54` → `FrontierPhysics XX` (keeping L108's
  "sampling n = 54") → **1 failed**. The old regex still matches the mutated
  text ("FrontierPhysics is a partial-credit leaf, …"), confirming the
  loophole the fix closes; the new exact-string assert does not.
- Restored copy: 12 passed.

The fixer's TDD claim (old regex still matched, new test failed) is
reproduced exactly. Meaningful, not vacuous. ✔

## 2. (b) Tests pass in the real tree

`.venv/bin/python -m pytest -q tests/test_draft_r249.py` (real tree):
**12 passed** (exit 0). Same result in the unmutated copy. ✔

## 3. (c) Draft unchanged since round 2

`git diff HEAD -- research/2026-10-19-methodology-codesign/draft-r249.src.md`
is empty; HEAD is `d471b21b` ("Refresh checkpoint: WBS 1-7.1 accepted … spec
r249 draft"), which holds the round-2 state (the r1 fixer's four lines
53/55/59/95 in, F2 asserts in). The draft is tracked and clean;
`git status --porcelain` shows only ` M tests/test_draft_r249.py` for the
two owned files. The round-2 fixer touched the test only, as claimed. ✔

## 4. (d) Fresh full read for remaining Critical/High/Medium defects

Full body read (lines 1–182, above `## Revision history`), plus targeted
scans against the r1/r2 criteria. No new Critical, High or Medium defect
found. Evidence:

- **Interim lint 0 problems**, reproduced independently with PLAN 6a's
  recipe (`lint(body, known_names(s), configuration_names(s),
  release_day(s))`, `s` = v3.13.0 `data/scores.json` filtered to cohort ids:
  29 of 38 models kept). Matches r1/r2. This lint covers undated
  present-tense sentences, "today" counts and hand-typed figures over the
  interim name set.
- **Bans all hold**: all 13 banned literals absent (`657`, `CritPt v2 40`,
  case-sensitive `automationBenchPartialScore` / `frontierCode20`,
  "v5 board is draft data", "runs v4 only on request", "excluded because it
  overlaps", …). CritPt appears 13 times, every one raw/unscored/history
  (L28, L42, L58, L71, L85, L87) — no scored-leaf statement. Index v5.1.1 at
  the chart (:28), basket (:42) and Terminal-Bench (:76) statements.
- **Departed ids**: `opus-5-5`, `sol-medium`, `luna-xhigh`, `haiku-5-5`,
  `gemini-4-carbon`, `muse-ember` — all absent from the body and all absent
  from `aa/cohort.json` (41 ids). **0 `{{name:…}}` placeholders** remain.
  Display-name mentions (Opus 5.5 L38/47/51/53/55/58/59/162; Haiku 5.5
  L55/162; Gemini 4 Carbon L38/55/63/87/88/92/93; (xhigh) Luna L80) sit only
  in dated-history, naming-example, at-O<n> or "left the cohort" sentences —
  the same classification as r1 §7 / r2 §4, no new undated present-tense
  departed claim. The r1 F1 carbon sentence stays generic ("such a
  configuration has no Plan row", L55), verified present.
- **F2 pinned facts all present in the draft** (not just asserted):
  `FrontierPhysics (54 tasks` (L85), `AutomationBench-AA v1.5 (100 tasks`,
  `automationbenchPartialScore`, `frontiercode20`, `frontierPhysics`,
  `{{fig:evidence.subsetPooledRoutes}}` (L95).
- **Round-1 fixes still in place and data-true**: L53 "routes created under
  E371" (registry: 27 `claude-*-5-6-*-common-wokey-assumption` routes, all
  `user_assumption` / `owner_admitted_gateway_median`); L59 "each plan's
  meterDenominations entry in the registry, checkedOn 2026-10-30" (registry:
  all seven ChatGPT/Claude plans `denomination: tokens`, `checkedOn:
  2026-10-30`); L95 "At O223 the route pooled … Gemini 4 Neon ranked on it
  and left the not-ranked list" past tense, with the 27.93×/26.85× figures
  kept as dated O223 history.
- **VulcanBench v4 / O230 dated wording** (owner decision, unchanged): L80
  and L92 state archived 2026-12-05, no archive notice at the 2026-12-26
  capture, 307 to the v4 board at the 2026-12-27 v5-status read, "(the v5
  board was earlier read as draft data … when a citable v5 page existed)" in
  past tense. No present-tense "v5 board is draft data" / "only on request"
  anywhere. ✔
- **Placeholders**: 374 total (240 `fig:`, 58 `max:`, 54 `aicd:`, 14
  `absent:`, 6 `common:`, 2 `top:`), 0 `name:` — identical census to r2.
  The no-placeholder "today/now" lines are the r1-verified still-true set
  (L9 claim scope, L36, L43 accounting identities, L100, L137) plus L93's
  "now has four stages" inside the dated O222 bullet.
- **Present-tense history sweep**: dated bullets (O220 L87, O221 L88, O225,
  O227/O228 L91, O230 L92, O222 L93, O224 L94, O223 L95) read as dated
  records; rule statements in present tense are standing rules, consistent
  with the triage decisions. The L95 siblings ("they pool (E102)", "leaves
  the O45 assumption", "is disclosed … (O219)") were **rejected as a finding
  in t-w6a-r2** (standing rules, not O223 history) — not re-raised here, no
  new evidence.

### Carried items (unchanged, not re-raised)

- **R2-F2 carried**: `perplexity/draft-r249.md` still contains
  `gemini-4-carbon` and "routes admitted under E371", and
  `changes-r249.md` still contains "admitted under E371" — stale pre-fix
  copies, exactly as r2 found. PLAN 6a already requires regeneration from
  the rendered draft at 7.2a; not a draft defect.
- **aicd `attemptCheck.tau` ≥8-row check**: the placeholder is still present
  at L117 (aicd side) and `frontierCodeCrossSource.tau` at L34 — both
  pre-existing, fail-loud at render, carried to 7.2a per t-w6a-r2. The max
  side correctly has no `attemptCheck.tau` (pinned; mutation-red in r2).
- Perplexity/regeneration and the binding lint remain 7.2a's gate, as PLAN
  6a states.

### Round-3 F1 — Low (new, minor): the new assert pins one of four 54-task sites

`assert "FrontierPhysics (54 tasks" in body` matches only the L85 leaf-table
row ("FrontierPhysics (54 tasks; AA field …"). The other three sites use
different prose ("FrontierPhysics, 54 tasks" L71; "FrontierPhysics 54,"
history L43-area; "FrontierPhysics 54 (sampling n = 54" L108). Deleting any
one of those three alone would stay green. This is strictly narrower and
stronger than the r2 regex (which the sampling-n alone satisfied), and the
Triager specified exactly this string, so it is not a fixer defect — but it
is weaker than "54 tasks pinned everywhere". Rating **Low**. Minimal fix
(optional, at 7.2a/O209 with the other pins): add a second one-line assert,
e.g. `"FrontierPhysics, 54 tasks" in body`. Owner file:
`tests/test_draft_r249.py`. Not a draft-text defect; the draft states 54
tasks correctly at all four sites, verified above.

## Adequacy and score

The round-2 fixer did exactly the one-line change the Triager specified,
nothing else: the git diff is a single line, the draft is byte-identical to
HEAD's round-2 state, the red→green evidence (loophole proven on the old
regex, red on the new assert) reproduces under both the exact-string and
the exhaustive mutation, and the full test file passes 12/12 in the real
tree. The fresh full read found no remaining Critical/High/Medium defect
against the r1/r2 criteria; the only new observation is the Low
single-site pin above, which the specified fix inherently has.

**Round-2 fixer score: 5/5.**

**Bottom line: PASS.** R2-F1 is closed; the round-3 Low (second 54-tasks
pin) and the carried R2-F2 / aicd-tau / frontierCodeCrossSource items go to
the 7.2a/O209 list. No accepted Critical, High or Medium remains for WBS 6a;
7.2a remains the render + binding-lint gate.
