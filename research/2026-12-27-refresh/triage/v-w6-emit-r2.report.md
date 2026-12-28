# Verifier report — WBS 6 emitter/policy-text lane `w6-emit`, V-loop round 2

Verifier: Ember 1.1 Max (pinned). Executor: `w6-emit` (high tier, Ember Max).
Contract: PLAN.md rev 50, WBS 6-emit (6b O127 carried-route sentence: the routes
named are exactly those `plan_admission.check_routes` `:520` skips).
Round-1 record: `triage/v-w6-emit-r1.report.md` (F1 Medium→Triager Low accepted,
F2 Low accepted report-wording only, F3/F4 Low rejected; round 1 clean);
`triage/t-w6-emit-r1.report.md` (accepted-fix list); `triage/f-w6-emit.report.md`
(fixer report stub, pointing at `/Users/shafqat/projects/valuerank-lanes/run/f-w6-emit.report.md`).
Method: read-only in the real tree; all probes/mutations in a real copy under
`/private/tmp/vw6e2/` (cp -R, no symlinks; deleted at the end). Light tests only.

## Verdict summary

The accepted F1 fix is correct and complete; the F2 record correction is
in place. No Critical, High or Medium findings. Two Low findings (both
record-keeping / test-strength, neither blocking): the in-tree fixer report
is a stub whose pointer cannot be resolved from this worktree, and the
`listed` conjunct of the passing key has no red test. The mutations bite,
the live registry output is unchanged, only owned files changed, and the
rest of the WBS 6-emit deliverable shows no regression.

## Findings

### F1 — Low — in-tree fixer report is a stub; its pointer cannot be resolved from this worktree

Evidence: `research/2026-12-27-refresh/triage/f-w6-emit.report.md` (1806 bytes,
30 lines) consists of the one-line summary plus “Full report:
`/Users/shafqat/projects/valuerank-lanes/run/f-w6-emit.report.md`”. That path
is outside this project root; `ctx_read` refuses it (path-jail) and, per the
refusal’s own instruction, it was not retried — so on this run the full
report’s body could not be read here. The stub’s claims (files, counts) were
each re-verified directly against the tree (below), so nothing rests on the
unread body; but an artifact whose evidence lives outside the worktree is a
record gap for a later reader. Minimal fix: copy the full report into the
in-tree stub (or commit the stub’s substantive text as the report body).

### F2 — Low — passing-key `listed` conjunct has no biting test

Evidence: `_o127_carried_routes` builds
`passing = {(cell.get("plan"), cell.get("modelId")) … if status == "passes"
and cell.get("listed", True)}` (emit_docs.py:1521), mirroring
`plan_admission.py:510`. Mutation M-e (drop `and cell.get("listed", True)`)
leaves all 8 o127 tests green — no fixture has an unlisted passing cell, so
the conjunct is untested. The code is correct (verified by reading and by
the `tests/test_plan_admission.py:159` precedent for the same conjunct on
the `check_routes` side); this is a coverage gap only, and it is the one
gate not covered by the three new tests. Minimal fix: add one test — a
stamped route whose only passing cell is `listed: False` is named.

### F3 — Low (informational, accepted already) — non-cohort model caveat (docstring accurate, worth one line)

Evidence: no new finding re-raised. For the record: emit_docs’ cohort is
`scores["models"]` (emit_docs.py:1519), while `check_routes`’ cohort at the
sole production call site is `set(families)` (value_v3.py:1160) with
`families = {item["id"]: configuration_family(item) for item in configurations}`
(value_v3.py:1156) — and, by the docstring at value_v3.py:4676–4678, only
configurations carrying a `rankingInclusionReasons` are cohort rows. In the
current tree that is all 38 `scores["models"]` rows, so the two cohorts
coincide and the live output is unaffected (verified below). This is the
Triager’s accepted-fix shape (“keeps only cohort models (`scores["models"]`)”),
not a regression; noted only so a future schema drift is not mistaken for
gate drift. No fix required.

No other findings. The rejected round-1 objections F3/F4 are not re-raised:
this run produced no new evidence against them (the AGENTS.md O231 dated
mention and the methodology “sharing the other 15” clause are unchanged and
still dated/pre-E368; the e2e stale-bundle failure mix recorded at r1 §6 is
unchanged and still owned by WBS 7).

## Checks performed (the five mandated items)

### 1. Gate-for-gate `_o127_carried_routes` vs `check_routes` (:503–523) — PASS

Compared against the real code, not the docstring:

| Gate | `plan_admission.check_routes` | `emit_docs._o127_carried_routes` | Match |
|---|---|---|---|
| Passing key | `(cell["plan"], cell["modelId"])` if `status=="passes" and cell.get("listed",True)` (`:508–511`) | `(cell.get("plan"), cell.get("modelId"))` with the same two conjuncts (`:1521`) | ✓ — key is **(plan, family)**, cell `modelId` is already the family string (O87) |
| Kind gate | `route.get("valueMultipleKind") not in report_kinds` → skip (`:513`); caller passes `plan_routes.REPORT_KINDS` (value_v3.py:1160) | `route.get("valueMultipleKind") not in plan_routes.REPORT_KINDS` → skip (`:1524`; `REPORT_KINDS` at plan_routes.py:43 = `{"user_reported_projection","end_user_report","community_observed"}`) | ✓ same set object |
| Cohort | per model in `set(route.get("modelIds") or []) & cohort` (`:515`); model left out of the loop ⇒ route cannot skip on it | `models = [m for m in route.get("modelIds") or [] if m in cohort]`; `if not models: continue` (`:1529–1531`), cohort = `{m["id"] for m in scores["models"]}` (`:1519`) | ✓ equivalent (see F3 caveat) |
| Support key | `supporting = passing.get((route.get("plan"), model_of(model, families)), [])` (`:516`); `model_of` = `families.get(id, id)` (plan_admission.py:31–35) | `(route.get("plan"), families.get(model_id, model_id)) in passing` (`:1532`), `families = {id: family or name or id}` (`:1520`) | ✓ same lookup; family fallback `family or name or id` matches `configuration_family` (value_v3.py:722–725) and `configuration()` (value_v3.py:4659) |
| Skip / name condition | `:520` `if not supporting and reports and all(admittedOn): continue` — decided **per model** | names the route iff **any** remaining cohort model is unsupported **and** reports non-empty **and** all stamped (`:1526–1533`: `if all(… in passing): continue`, else named) | ✓ De Morgan dual, per model |

Differential probe (in the copy): a six-route adversarial registry (supported;
ghost-model-only; `user_assumption` kind; two-family one-unsupported;
unstamped-supported; no-reports-supported) — `_o127_carried_routes` named
exactly `['s4 (admitted 2030-01-15)']`, identical to the set computed
independently from the `:513/:515/:520` predicates, and `check_routes`
raised on the same s5/s6 pair. The docstring (`:1510–1516`) now states the
three gates accurately. Note the sentence is emitted only from
`report_cells_markdown` (emit_docs.py:1549–1553), one entry per distinct
admitted date per route (`:1534`), ids/dates from the registry,
`2026-12-03` never a literal in the new code (diff grep: none).

### 2. Three new tests go red on gate reversion; real tree green — PASS

Real tree: `tests/test_emit_docs_o127.py tests/test_emit_docs_units.py
tests/test_emit_docs_wording_2026_12_27.py` → **60 passed** (8 + 49 + 3),
matching the fixer’s 57 for o127+units. In the copy, each gate reversion
turns exactly its intended test red and no other:

- **M-a** kind gate → `if False` ⇒ `test_o127_non_report_kind_route_is_not_named` FAILED (1 failed, 7 passed).
- **M-b** cohort filter dropped ⇒ `test_o127_route_whose_only_model_left_cohort_is_not_named` FAILED (1 failed, 7 passed).
- **M-c** per-model inversion `any(...)` ⇒ `test_o127_two_family_route_named_when_one_cohort_model_unsupported` FAILED (1 failed, 7 passed).
- **M-d** (extra) support key `model_id` instead of family ⇒ `test_o127_route_with_a_passing_cell_is_not_named` FAILED — proves the (plan, family) key is exercised.
- **M-e** `listed` conjunct dropped ⇒ still green (see F2).
- Restore ⇒ 8 passed. The fixer’s red claim (5 passed / 3 failed pre-fix,
  `route-assumption`/`route-departed` wrongly named, `route-two-family`
  wrongly suppressed) is exactly what M-a/M-b/M-c produce on the fixed code,
  and matches the r1-logic shape; consistent.

The copy needed `tests/test_publication.py` (units import) and a full
`data/` copy for the wording test’s `Facts` — neither affects the real tree.

### 3. Live registry output unchanged — PASS

On copies of `data/plan_cost_routes.json` + `data/scores.json`: the fixed
function returns `NAMED(new) = []` and a reconstruction of the r1 logic
(any-supported over all route models, no kind/cohort gates) also returns
`[]` — byte-identical, as the fixer claimed. Why: exactly three routes are
fully stamped, all `end_user_report`, all 12 of their models in
`scores["models"]` (38/38 rows carry `rankingInclusionReasons`, so the
cohort predicates coincide), and every one has a passing cell on its plan
(`chatgpt-plus-gpt-6.2-sol-user-reports`,
`chatgpt-plus-gpt-6.2-astra-user-reports`,
`google-ai-pro-gemini-4-neon-user-reports`, admitted 2026-12-03) — the
`:520` skip does not fire for them yet, on either logic.

### 4. Only owned files changed — PASS

`git status --porcelain` over the lane’s paths: `M valuerank/emit_docs.py`,
`M AGENTS.md`, `M research/2026-12-27-refresh/third-party/README.md`,
`?? tests/test_emit_docs_o127.py`, `?? tests/test_emit_docs_wording_2026_12_27.py`.
`valuerank/quality.py`, `valuerank/plan_admission.py`, `valuerank/plan_routes.py`
untouched (empty status); `VULCAN_LABEL` still
`"VulcanBench Frontier v4 (archived)"` (quality.py:71). No generated
`README.md`/`methodology.md`/`scores.md`/`raw-data.md` in the modified set.
`valuerank/value_v3.py` is modified in the worktree, but its diff is
`METHODOLOGY_VERSION` 3.11.0→3.12.0 plus an E375 `changesFound` type guard —
concurrent-lane changes outside this lane’s diff (r1 §7 recorded the same
boundary); not the fixer’s edit.
The round-2 fixer edits are confined to the `_o127_carried_routes` function
+ docstring (emit_docs.py:1509–1536) and the three tests
(tests/test_emit_docs_o127.py:98–131) as claimed; `AGENTS.md` was not edited
in round 2 (F2 fix applied to the report wording: the stub now states the
present-tense O136 clause was removed because it is false, E367’s sentence
carries the change).

### 5. Whole WBS 6-emit deliverable vs PLAN acceptance (r1 checklist re-read) — PASS, no regression

- **6b O127:** now exactly the `:513/:515/:520` route set (§1); all three
  PLAN red tests present and green (non-2026-12-03 stamp + failing cell →
  id+date+“O127”+“30-day”; part-stamped not named; unstamped/no-reports →
  none), plus the three accepted F1 tests. No sentence prints on today’s
  registry (§3).
- **VulcanBench wording:** methodology paragraph and `LEAF_TRANSFORMS`
  (emit_docs.py:61) unchanged from r1’s verified text; `third-party/README.md`
  diff still shows only the board cell (`:22`) and heading (`:78`) corrected
  the same way. Wording tests green in the real tree (60 passed together)
  and in the copy (3 passed, once `data/` was complete).
- **AICD wording:** not-confirmed branch text unchanged (“the board's sixth
  project column, 'Bug Finding Test' until the 2026-12-17 capture and
  'Bug Fixing Test' at 2026-12-26, and the consistency penalty are excluded,
  O236”); banned present-tense “excluded because it overlaps” absent.
- **AGENTS.md:** diff still confined to line 19’s paragraph; E367 share line
  (`FrontierPhysics at 3⅓ each … CritPt v2 is kept raw and unscored`), E368
  (`AutomationBench-AA v1.5 13⅓`, basket `AutomationBench-AA v1.5`, new
  current-Index sentence), Index v5.1.1 as current with dated v5 re-capture
  history kept; the 7.2c-owned VulcanBench clause byte-unchanged
  (“v4 runs only on request; v5 is draft data at top effort only” still
  present, grep count 1). The r1 F2 wording flaw is corrected in the
  report; AGENTS.md itself correctly unchanged since r1.
- **History-independence / red-first:** lane code and tests make no `git`
  calls (`conftest.py`’s `git ls-files` is pre-existing harness code);
  the o127 tests pass in the `.git`-less copy. Red states reproduced by
  M-a/M-b/M-c rather than HEAD replay (sufficient: they isolate each gate).
- **Pre-existing `KeyError: 'frontierPhysics'`:** unchanged, not re-litigated
  — r1 §6 settled causation (stale `data/scores.json` vs HEAD `quality.py`,
  lane hunks elsewhere); WBS 7 owns the bundle rebuild and golden
  regeneration. `methodology()`/`report_cells_markdown()` still render
  (wording + units green).

## Rung assessment

High tier was appropriate and remains adequately executed. The round-2 fix
is precisely the Triager’s accepted list: the three gates land in the order
:513 → reports/all-stamped → :515 cohort → per-model :520, the docstring
was updated to match the code (not the other way round), and the three
tests each bite exactly one gate (verified by mutation, not by reading).
Honest deductions: the in-tree fixer report is a pointer stub to a file
this worktree cannot read (F1), and the `listed` conjunct went in without
a test (F2). Neither affects the deliverable. Score: **4/5**.

Fixes required before WBS 7 relies on the disclosure: none blocking.
Optional: an unlisted-passing-cell test (F2) and inlining the fixer report
(F1).

Bottom line: PASS
