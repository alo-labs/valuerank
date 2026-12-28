# Verifier report — WBS 6 emitter/policy-text lane `w6-emit`, V-loop round 1

Verifier: Ember 1.1 Max (pinned). Executor: `w6-emit` (high tier, Ember Max).
Contract: PLAN.md rev 50, WBS 6 (lines 377–459), 6b (O127), “VulcanBench wording
(A-loop round 7)”, “AI Coding Daily exclusion”; E-table E367–E370, E379;
`notes/wbs1.5-notes.md` (AICD identity not confirmed → not-confirmed branch, O236).
Method: read-only in the real tree; all probes/mutations in real copies under
`/private/tmp/vw6emit/` (rsync, no symlinks except the venv link). Light tests only.

## Verdict summary

No Critical or High findings. One Medium (6b route-set exactness vs the
`plan_admission.py:520` predicate), three Low. Executor report’s verbatim
old→new quotes, red/green claims and the pre-existing-KeyError claim all check
out under replay (details below).

## Findings

### F1 — Medium — 6b route set is not *exactly* the `:520` skip predicate

Evidence:
- `plan_admission.check_routes` (valuerank/plan_admission.py:503–523) skips a
  route only inside a per-model loop gated by **three** conditions:
  (a) `:513` `route.get("valueMultipleKind") in report_kinds`
  (`REPORT_KINDS = {"user_reported_projection", "end_user_report", "community_observed"}`,
  plan_routes.py:43; caller passes it at value_v3.py:1160);
  (b) `:515` the model is in the cohort (`set(route.get("modelIds") or []) & cohort`);
  (c) `:520` `if not supporting and reports and all(report.get("admittedOn") for report in reports): continue`.
- The executor’s “no supporting passing cell” addition is correct — it is
  literally the `not supporting` conjunct at :520, and PLAN 6b’s red test (i)
  (“no passing cell prints”) requires it. That part of the executor’s claim holds.
- But `_o127_carried_routes` (emit_docs.py, hunk @@ −1506,6 +1506,31 @@) omits
  (a) and (b). Probed in the copy against the lane code:
  - a stamped route with `valueMultipleKind: "user_assumption"` → **named**
    (plan_admission would skip it at :513);
  - a stamped route whose only model has left the cohort (`gpt-6.1-sol-departed`,
    not in `scores["models"]`) → **named** (the :515 loop never evaluates it).
  The disclosure can therefore name routes that are not “keeping counting” under
  O127 — over-disclosure in generated methodology. (PLAN’s own gloss at
  PLAN.md:428–429 shares the omission, naming only the two :520 conjuncts; the
  executor followed the gloss plus :520’s `not supporting`.)
- Secondary edge, same finding: support is tested as `any((plan, model) in passing)`
  over all route models, whereas :520 decides per model. For today’s registry
  (single family per stamped route) this coincides; for a mixed route it can differ.

Exact minimal fix (in `_o127_carried_routes`):
```python
from valuerank.plan_routes import REPORT_KINDS  # module level
...
for route in (...).get("routes", []):
    if route.get("valueMultipleKind") not in REPORT_KINDS:
        continue
    route_models = [m for m in (route.get("modelIds") or []) if m in families]
    if not route_models:
        continue
```
Add two tests mirroring the probes above (non-report kind not named;
departed-model route not named). Note the executor already flagged the
predicate interpretation as an open question in its report — credit for that;
the fix above closes it exactly.

### F2 — Low — AGENTS.md dated O136 sentence was edited, contrary to “history kept”

Evidence: `git diff AGENTS.md` shows the clause
`CritPt v2 (hard subset) replaces CritPt` was **removed** from the dated
2026-10-30/O136 sentence, while the executor report states “dated O136 history
kept”. The information survives in the new sentence (“FrontierPhysics succeeds
CritPt v2 (hard) at its weight …”, per E367), so nothing is lost and no false
present-tense leaf claim remains; only the report’s description is imprecise.
Minimal fix: none to AGENTS.md; correct the report wording (or, if strict
history preservation is wanted, restore the clause as past tense:
“…, CritPt v2 (hard subset) replaced CritPt,”).

### F3 — Low — one bare `AutomationBench-AA 10` mention remains (dated O231 history)

Evidence: AGENTS.md line 19 still contains “GDP.pdf 5 and AutomationBench-AA 10
(O231)” (decision dated 2026-12-08, pre-E368), and emit_docs’ methodology
paragraph still says “AutomationBench-AA sharing the other 15”. Neither
contradicts E368 (both are dated/pre-dating statements; E368 governs the leaf
and basket, which the lane correctly versioned in the two current-tense places:
the 13⅓ share line and the basket list). Minimal fix: none required; optionally
append “(v1.x then; v1.5 since E368)” if the O209 reviewer wants it explicit.

### F4 — Low — executor report understates the e2e emitter-test state

Evidence: real-tree run of the four e2e files gives
`25 failed, 1 passed, 10 errors` (29.85s), not only KeyError errors. The errors
are the claimed pre-existing `KeyError: 'frontierPhysics'` (see §6 below); the
failures are consistent with intended, un-regenerated golden drift plus the
same stale bundle — the brief forbids regenerating goldens in this lane, and
`methodology()`/`report_cells_markdown()` themselves render fine (wording test
and units pass). No lane-caused breakage found. Minimal fix: report text only —
record the failure mix so WBS 7 expects golden regeneration, not debugging.

## Checks performed (all seven mandated items)

### 1. 6b O127 — PASS with F1
- Route set: see F1. Family mapping in `_o127_carried_routes`
  (`family or name or id`) matches `value_v3.configuration_family`
  (value_v3.py:722–725) and the caller’s `families` dict (value_v3.py:1156);
  passing-cell keying `(plan, modelId)` with `listed` default matches :510–512.
- No literal date in code: `git diff valuerank/emit_docs.py | grep '^+' |
  grep -E '2026-12-03|2030'` → none (2030-01-15 appears only in the test).
- Ids/dates from registry: read from `facts.routes_document["routes"]`,
  dates `sorted({report["admittedOn"] …})` — one entry per distinct date per
  route; verified sentence shape in copy:
  “Routes that keep counting after the 30-day window because their reports were
  admitted at an earlier release (O127): route-a (admitted 2030-01-15) and
  route-b (admitted 2030-02-20).”
- All three PLAN red tests present (tests/test_emit_docs_o127.py):
  (i) non-2026-12-03 stamp (2030-01-15) + failing cell → id+date+“O127”+“30-day”;
  (ii) part-stamped route not named (and its date absent);
  (iii) unstamped + no-reports registry → no sentence/`O127` absent.
  Plus two executor-added cases (passing-cell exclusion; two distinct dates).
- Real registry today: **confirmed — no sentence prints.** With
  `Facts(ROOT/"data")`, `report_cells_markdown` output contains no “O127” and
  none of the three E379 ids. Why (verified directly against
  `data/plan_cost_routes.json` + committed `scores.json`): exactly three routes
  are fully stamped, all `admittedOn 2026-12-03`
  (`chatgpt-plus-gpt-6.2-sol-user-reports`,
  `chatgpt-plus-gpt-6.2-astra-user-reports`,
  `google-ai-pro-gemini-4-neon-user-reports`), and every one of their models
  has a passing cell on its plan — so the :520 skip does not fire for them yet,
  exactly as the executor claimed. The sentence will name them once the window
  passes and the cells stop passing.

### 2. VulcanBench wording — PASS
- `emit_docs.py` methodology paragraph (:1240 area) now reads verbatim:
  “VulcanBench archived its v4 board on 2026-12-05; at the 2026-12-26 capture
  the v4 page showed no archive notice, and at the 2026-12-27 v5-status read
  the live v5 page answered 307 to the v4 board.” — matches PLAN:434–436 word
  for word. `LEAF_TRANSFORMS["vulcanBench"]` (:61) now
  “Frontier v4 board, archived 2026-12-05; O230” — matches PLAN:436–437 exactly.
- `third-party/README.md:22` board cell and `:78` heading corrected the same
  way (git diff reviewed): cell now “VulcanBench Frontier v4 board, archived
  2026-12-05 … (Frontier v4 board, archived 2026-12-05; at the 2026-12-26
  capture the v4 page showed no archive notice; unchanged)”; heading
  “## VulcanBench Frontier v4 board, archived 2026-12-05 — board unchanged;
  repo HEAD moved”.
- No present-tense literals: the red-test ban
  (“v5 board is draft data”, “runs v4 only on request”, “v4 runs only on
  request”) exists in `test_emit_docs_wording_2026_12_27.py` and is green on
  generated methodology and on the README; mutation M1 (§5) proves it bites.
- New factual claims are supported by files under
  `research/2026-12-27-refresh/`: the 307 claim by
  `third-party/vulcan/v5-status/README.md` (“now answers HTTP 307 to
  /leaderboard.html”, read 2026-12-27T02:38:00Z) and
  `leaderboard-v5.headers.txt` (`HTTP/2 307`, `location: /leaderboard.html`,
  `date: Sun, 27 Dec 2026 02:38:00 GMT`); the no-archive-notice claim by the
  2026-12-26 capture `third-party/vulcan/leaderboard.html` (0 occurrences of
  “archiv”). No unsupported claim found.
- `VULCAN_LABEL` untouched: `git status valuerank/quality.py` clean;
  `VULCAN_LABEL = "VulcanBench Frontier v4 (archived)"` (quality.py:71) unchanged.

### 3. AICD wording — PASS (not-confirmed branch exactly)
Generated methodology now: “AI Coding Daily (the board's sixth project column,
'Bug Finding Test' until the 2026-12-17 capture and 'Bug Fixing Test' at
2026-12-26, and the consistency penalty are excluded, O236)” — exactly the
wbs1.5-notes not-confirmed branch (identity evidence: none found; sixth column
re-scored 73/73). Present-tense “excluded because it overlaps” is banned by the
red test and absent. Matches PLAN:441–446.

### 4. AGENTS.md — PASS with F2/F3 (Low)
- `git diff AGENTS.md`: only line 19’s paragraph changed; within it only
  leaf/benchmark sentences (share line, O136 sentence per F2, basket list, one
  new current-Index sentence). Nothing else in the file touched.
- E367: “…FrontierPhysics at 3⅓ each (FrontierPhysics at CritPt v2's former
  weight, E367; CritPt v2 is kept raw and unscored)” — at CritPt v2’s weight
  (3.33, E-table), CritPt unscored. ✓
- E368: “AutomationBench-AA v1.5 13⅓” in the shares and “AutomationBench-AA v1.5”
  in the basket list; new sentence states v1.5 replaces v1.x at 100 tasks, read
  only from `automationbenchPartialScore`. ✓ (see F3 for the remaining dated
  bare mention).
- Index: “six v5.1.1 Index SDLC evaluations” and “The current Index is
  Intelligence Index v5.1.1” as current; dated “v5 re-capture (O132,
  2026-10-30)” history kept. ✓ No contradiction with E367/E368/E379 text;
  E369/E370 correctly absent (outside this lane’s AGENTS scope).
- AGENTS.md:19 VulcanBench clause byte-unmodified: extracted clause diffed
  HEAD vs working tree → identical (“v4 runs only on request; v5 is draft data
  at top effort only” remains for 7.2c, as instructed). ✓

### 5. Tests, history-independence, mutation — PASS
- Real tree: `.venv/bin/python3 -m pytest -q tests/test_emit_docs_o127.py
  tests/test_emit_docs_wording_2026_12_27.py tests/test_emit_docs_units.py`
  → **57 passed** (5 + 3 + 49), matching the executor’s counts.
- No git-history dependency in the lane’s tests/code: no `git` calls in
  `emit_docs.py`’s new code or either test file (the `git ls-files` use is
  pre-existing test-harness code in the e2e files, not this lane); the lane
  tests pass in the `.git`-less copy, so CI shallow clones are unaffected.
- Red-first replayed: HEAD `emit_docs.py` + HEAD `AGENTS.md` in the copy →
  lane tests fail for the intended reasons (4 failed / 4 passed; the executor’s
  recorded 5 failed / 3 passed differs only because its red run preceded the
  README edit — the README test is the extra failure then).
- Mutations in copy (each → red, restore → green):
  M1 restore “its v5 board is draft data…” → wording test fails.
  M2 drop the passing-cell condition (`if False`) → `test_o127_route_with_a_passing_cell_is_not_named` fails.
  Both executor tests therefore bite; no retrospective-only coverage concern
  (red evidence is reproducible from HEAD).

### 6. Pre-existing `KeyError: 'frontierPhysics'` — claim CONFIRMED, not lane-caused
- Real tree: the four e2e files error/fail at setup with
  `KeyError: 'frontierPhysics'` at `emit_docs.py:2039` (`leaf_input_rows`) —
  a hunk the lane did not touch (lane hunks: :61, :1240, :1506–1544 only).
- Cause: `data/scores.json` is byte-identical to HEAD (`git status` clean for
  it) and still carries `critpt` with no `frontierPhysics` key on any model,
  while HEAD `quality.py` (also unmodified) already defines the
  `frontierPhysics` leaf (E367, landed by earlier WBS 1/3 commits). The bundle
  is stale pending the WBS 7 rebuild — precisely the executor’s explanation.
  (In the `.git`-less copy the same e2e files instead stop earlier on the
  harness’s `git ls-files` subprocess; the real-tree traceback plus the
  HEAD-vs-HEAD data/code mismatch above settles causation without stash.)

### 7. Owned set only — PASS
`git diff --name-only` over the owned paths shows exactly
`valuerank/emit_docs.py`,
`research/2026-12-27-refresh/third-party/README.md`, `AGENTS.md` modified, plus
the two new untracked test files. `valuerank/quality.py` and
`valuerank/plan_admission.py` untouched; `methodology.md` and root `README.md`
not written/regenerated (absent from the modified list). The many other
modified files in the worktree belong to concurrent lanes and are outside this
lane’s diff.

## Rung assessment

High tier was appropriate and the run was adequately executed at that rung:
genuine red-first TDD (replayed from HEAD), verbatim O209 old→new sentences
that match the diff exactly, deviations (interpreter, O127 interpretation)
flagged rather than hidden, and an honest hand-off of the pre-existing
data/code mismatch instead of a workaround. Deductions: the F1 predicate
overclaim (“equals :520 exactly”) — the kind/cohort conjuncts were missed,
though the executor’s own open question pointed at the spot — and the F2/F4
report imprecisions. Score: **4/5**.

Fixes required before WBS 7 relies on the disclosure: F1 (exact predicate +
two tests). F2–F4 are record-keeping corrections only.

Bottom line: PASS
