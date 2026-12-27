# Verifier / Assessor report — commit `2533d740` (Option B, FrontierPhysics stale derivation)

**Summary: Check 1 PASS · Check 2 ADEQUATE · Check 3 ADEQUATE (score suggestion 4/5).** No Critical/High/Medium objections; one Low code-semantics note and one Low process/scope note (below). Working tree left as found (my only writes were to the scratchpad copy `vfp-base`); the pre-existing staged renames (`rehearsal-7.2a/record.md → record-w72a2-stopped.md`, `step2-failure-state.json → w72a2-…`) and untracked `v-fp.brief.md`/`w-72b.brief.md` were present before I started and unchanged after.

---

## Check 1 (Verifier) — PASS on a–f

### a. Diff, helper semantics, reader switches — PASS

`git show 2533d740 --stat`: 20 files; code changes confined to `valuerank/basket.py` (+47), `valuerank/value_v3.py` (2 lines), `valuerank/cost_diagnostics.py` (1 line), `research/.../aa/build_inputs.py` (1 line), plus tests and regenerated outputs (see Low objection O2 on the non-code files bundled).

`basket.page_evaluations` (`valuerank/basket.py:78`) implements the brief/Advisor §1–2 semantics exactly, verified by reading the diff and by the passing helper tests:

- **New list, no mutation:** returns `copy.deepcopy` of derived rows, deep-copies carried-over stored values and stored-only rows, and deep-copies the stored list on the no-raw path; input model never written. Test `test_page_evaluations_does_not_mutate_the_input_page` passes.
- **Raw list present:** rows start from `evaluations_from_weighted(model)`; stored keys other than the four derived cost fields (`_DERIVED_COST_FIELDS = {weightedCostPerTask, indexWeight, derivedFrom, costPerTask}`) are carried over by slug (`score`, `outputTokensPerTask`, … survive — tested).
- **Published cost kept:** `if "costPerTask" in stored_row and "derivedFrom" not in stored_row: merged["costPerTask"] = …` — an AA-published `costPerTask` without the `derivedFrom` marker is not overwritten (tested with value 2.0 vs derived 0.5).
- **Stored-only slugs kept:** rows whose slug is absent from the derived set are appended deep-copied (tested with `critpt-v2-hard`).
- **No raw list:** stored list returned unchanged as a copy (tested, including `{}` → `[]`).
- **Unregistered raw slug:** kept without `costPerTask` (tested; consistent with pre-existing `evaluations_from_weighted` behaviour at `tests/test_basket.py:264-270`).

Readers switched — exactly the four specified, confirmed by `grep -rn page_evaluations valuerank/ aa/build_inputs.py` (only definition + these four call sites):

- `valuerank/value_v3.py:360` (`row_components`), `valuerank/value_v3.py:391` (output-token reader in `demand_registry`)
- `valuerank/cost_diagnostics.py:200` (`matched_cost`)
- `research/2026-12-27-refresh/aa/build_inputs.py:369`

Not switched — confirmed untouched by `git diff 4fc3c470 2533d740 -- valuerank/capture_aa.py valuerank/draft_figures.py valuerank/swing_bridge.py research/2026-12-17-ember-1-1-admission/ data/` (empty), and current code still reads the stored list at `valuerank/capture_aa.py:100` (score digest), `valuerank/draft_figures.py:726` (interval-key scan), `valuerank/swing_bridge.py:27` (`TOKEN_FIELDS` raw diff), `research/2026-12-17-ember-1-1-admission/aa/build_inputs.py:277` (historical).

### b. Snapshot pin — PASS

`shasum -a 256 data/aa/aa_v432_snapshot.json` → `7b42e37198b0399509526483e215d4f37eac47a51b1bcc050c496e006ce30d4a` (matches pin). The file does not appear in `git show 2533d740 --name-only`; `git show 2533d740 -- data/aa/aa_v432_snapshot.json` is empty (unchanged by the commit). The new `tests/test_aa_snapshot_reconciliation.py` also pins this sha and passes.

### c. Targeted tests at HEAD — PASS (229 passed, 1 known pre-existing failure)

Command as specified → **1 failed, 229 passed**. The sole failure is `test_the_manifest_registers_every_aa_row_and_matches_the_grammar` (`ValueError: claude-opus-5-5: the manifest registers [] … but the E267 grammar reads ['Claude Code - Claude Opus 5.5 (Max, Default Fallback)'] (O64)` at `valuerank/value_v3.py:1095`), matching `triage/w22-apply.report.md:20` item 1 ("Resolves at scores regeneration").

Base reproduction without stash: `git archive 4fc3c470 valuerank tests data | tar -x -C …/scratchpad/vfp-base`, then ran that single test there with the real venv and `PYTHONPATH=<vfp-base>` → **fails identically** (same O64 `ValueError`). Pre-existing confirmed.

### d. TDD evidence plausibility — PASS

In `vfp-base` (4fc3c470 `valuerank/`), copied in only the 2533d740 versions of `tests/test_value_v3.py` and `tests/test_cost_diagnostics.py`, ran the two new behavioural tests:

- `test_row_components_rederives_a_stale_stored_frontierphysics_row` → `assert reconciliation["reconciled"] is True` / `E assert False is True` (`tests/test_value_v3.py:234`) — behavioural, not import error.
- `test_matched_cost_panel_includes_a_row_with_a_stale_stored_frontierphysics_row` → `assert result["panel"] == ["a", "b"]` / `E assert [] == ['a', 'b']` (`tests/test_cost_diagnostics.py:139`) — behavioural (empty matched panel), as required.

The new `test_basket.py` helper tests against base fail with `AttributeError: module 'valuerank.basket' has no attribute 'page_evaluations'` — unavoidable for new-API tests, and the Executor report disclosed this honestly rather than claiming behavioural red for them; the table-invariant test is labelled retrospective/characterisation. The report's red/green claims are therefore plausible and, for the two behavioural tests, independently demonstrated.

### e. Regenerated leaves outputs — PASS; build_inputs.py idempotent

Programmatic walk of `aa-leaves.json` 4fc3c470 → 2533d740: **72 leaf diffs, all inside `basketReconciliation` (reconciled ×12, relativeError ×12, reconstructedTotalUsd ×12, residualUsd ×12, residualDisclosed ×9, exact ×3) and `indexReconciled` ×12** across the same 12 ids. `basketIndexComponentsUsd`, `codingAgentComponentUsd`, `itbenchAaComponentUsd`: **zero diffs**. `missing-aa-leaves.md` diff: only the `Index reconciliation reconciled=False relativeError=None` → `reconciled=True relativeError=<…>` clause on 12 lines.

Read first: every write in `build_inputs.py` is `HERE`-local (`write_text` at lines 229, 230, 235, 260, 287, 291, 333, 341, 397, 398, all `(HERE / …)`; header states "no data/ writes"). Re-ran it: exit 0, and `git status --short` afterwards identical to before (only the pre-existing renames/untracked briefs); `git diff --stat -- research/2026-12-27-refresh/aa/` empty. **Idempotent, no change to committed outputs.**

### f. Coverage verify — PASS

`.venv/bin/python research/2026-12-27-refresh/coverage/verify_coverage.py` → 46 PASS lines, `ALL PASS`, exit 0.

---

## Check 2 (Assessor, Advisor run a-fp) — ADEQUATE

Brief: `~/projects/valuerank-lanes/run/a-fp.md` (5 questions: B vs A/C; readers to switch/not; owner rules O65/O175/E140/O15/O157/footnotes; invalidated accepted outputs; extra tests). The report answers all five concisely with file:line evidence. Factual claims verified against code/data:

- **Snapshot probe claims — all exact.** My probe of `data/aa/aa_v432_snapshot.json`: 41 pages; 36 live with 9 stored + 9 raw rows, 5 stubs with neither; all 36 stored `frontierphysics` rows lack `costPerTask`; stored row key union = `{slug, weightedCostPerTask, indexWeight, derivedFrom, costPerTask}` (FP rows lack `costPerTask`) — confirming the report's key correction to the brief's "merge onto scores/token counts" premise (no stored row has `score`/`outputTokensPerTask`, which also verifies the §2 claim that switching `value_v3.py:391` is currently a no-op). Stored-list reconciliation: 0/36; re-derived: 36/36 confirmed-complete, max relative error 8.745e-4. Other eight slugs' `costPerTask`: identical stored vs re-derived on all 36 pages (0 diffs).
- **Sha citations — correct.** `triage/f-w22-h.report.md:64,71` record `7b42e37198b0…` for both snapshot and `aa-pages.json` (truncated to 12 hex there); `triage/v-f-w22-post.report.md:29-30` records byte-identical `cmp` and the full sha at :30; `notes/wbs2.2-notes.md:177` records the full sha. Claim that rewriting the snapshot would break accepted identity (reject-A rationale) is sound; `apply_aa.py:28` indeed maps `aa-pages.json → data/aa/aa_v432_snapshot.json` verbatim.
- **Reader citations — correct.** `value_v3.py:360` and `:391`, `cost_diagnostics.py:200` with `MATCHED_FAMILIES["frontierPhysics"]` at `cost_diagnostics.py:61`, `aa/build_inputs.py:369` — all verified. Do-not-switch citations verified: `capture_aa.py:100` (score-only digest over stored rows), `draft_figures.py:726` (interval-key scan), `swing_bridge.py:27` (`TOKEN_FIELDS` includes both stored and raw list fields), `2026-12-17…/aa/build_inputs.py:277` (still stored-list reader). `capture_aa.py:76-78` stores `evaluations_from_weighted` at capture — verified.
- **Rule/code citations — correct.** O175 tolerance `basket.py:110` at base (now `:157` after the +47-line helper insertion — citation was right when written); worst-residual comment at `basket.py:45-47`; O157 guard raise at `value_v3.py:1865`; E367 weight registration at `basket.py:39-40`; fixtures at `tests/test_value_v3.py:54` and `tests/test_cost_diagnostics.py:28` are stored-only pages (supporting the no-raw-list fallback design); `tests/test_basket.py:264-270` unregistered-slug behaviour exists as cited; `verify_coverage.py:108-115` leaf-based complete counts 20/5/10 — verified in current file.
- **Judgement quality:** the design correction (narrow helper semantics) was adopted verbatim into the Executor brief and is implemented; §4 appropriately flags certainly-wrong outputs (`aa-leaves`/`missing-aa-leaves` reconciliation fields — since confirmed as the *only* changes), void cost-diagnostics-since-12-26, and hedges correctly on r249/E184 ("observe, don't assume", "fully owed"). §5's four added tests all appear in the implementation. Scope honesty ("I did not run the tests, the build or the rehearsal") is explicit.

No material factual error found. **Verdict: ADEQUATE** — a strong Advisor answer that answered every brief question, probe-verified its numbers, and materially improved the design it was asked to judge.

## Check 3 (Assessor, Executor run x-fp) — ADEQUATE, score suggestion 4/5

What the Executor did well, all independently confirmed above: implemented `page_evaluations` exactly to the brief+Advisor semantics; switched exactly the four specified readers and none of the four forbidden ones; delivered the full test set (5 helper-semantics tests, retrospective-labelled table invariant, `row_components` behavioural test, matched-panel test, new snapshot-regression file with sha pin + loud slug failure + ≤1e-3/36-of-36 assertions); regenerated outputs with an accurate diff summary (12 ids, reconciliation-only, dollars unchanged — my walk matches to the field); ran coverage verify (ALL PASS); left the snapshot byte-identical; and reported honestly — distinguishing behavioural red from new-API `AttributeError` red, labelling the invariant retrospective, and correctly diagnosing the one remaining failure as pre-existing (my base replay confirms) rather than claiming "all green".

Defects found (detail in objections): one Low process note (temporarily restoring HEAD copies of owned files in the shared worktree to prove pre-existingness — self-reported, restored, but contrary to the spirit of the shared-worktree/no-checkout rule; the archive replay I used is the safer method) and one Low semantics note in the helper. The scope-bundling in the final commit (O2) is the Orchestrator's commit assembly, not the Executor's edits — the report's "nothing committed / diff limited to owned files" was true of its own work and it disclosed the two pre-existing modifications. One point withheld from 5/5: the in-worktree HEAD-restore manoeuvre; otherwise the work is exemplary for its scope.

**Verdict: ADEQUATE. Score suggestion: 4/5.**

---

## Objections (consolidated)

| # | Severity | Location | Objection |
|---|---|---|---|
| O1 | **Low** | `valuerank/basket.py:78-121` (`page_evaluations`) | Hybrid-row semantics: when a stored AA-published `costPerTask` (no `derivedFrom`) is retained, the merged row still carries `derivedFrom: "intelligenceIndexCostPerTask.evaluations[].weightedCostPerTask / Index weight"` from the derived row, so the row simultaneously claims a derived provenance for a published value. Harmless for all four switched readers (none read `derivedFrom`) and arguably inherent in the specified merge, but a future reader keying on `derivedFrom` would misclassify. Consider dropping `derivedFrom` (or the whole derived cost-field set) on the published-cost path. |
| O2 | **Low** | commit `2533d740` file list | The commit bundles files outside the Executor's owned set (`notes/decisions.md`, `subagent-model-scores.csv`, `triage/a-fp.report.md`, `triage/x-fp.brief.md`, `triage/x-fp.report.md`, rehearsal `record.md`/`step2-failure-state.json` and other lanes' reports). This is Orchestrator commit assembly over a shared worktree, not Executor scope creep — its own diff was limited as claimed — but it means "commit = x-fp work" does not hold for audit purposes; the decisions.md entry it carries does, however, record the defect per Advisor §3. No action needed beyond noting provenance. |
| O3 | **Low** (process, Executor) | `triage/x-fp.report.md` Open Question 1 | Pre-existingness was demonstrated by temporarily restoring HEAD copies of owned files in the shared worktree. Self-reported and restored, no harm observed, but races with concurrent lanes; the `git archive` scratch replay (used here) is the safer pattern. |

No Critical, High, or Medium objections. Check 1 passes on all six items; the O157 blocker fix is correctly implemented, tested red-for-behavioural-reasons, and the regenerated outputs are reconciliation-only.

<!-- tool calls: {"bash": 16, "ctx_read": 4} -->
