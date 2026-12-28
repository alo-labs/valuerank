# Triage of V-loop round 2 (vl-r2.md, Verifier Ember 1.1 Max, HEAD adfcc9d0)

Triager: Opus 5.5, Medium effort, working independently of the Verifier and of any fixer. I edited nothing except this file. My checks were git, grep, `python3 -I` over committed JSON, one `pytest --collect-only`, and one targeted run: `tests/test_leaf_enumerations.py` with `tests/test_draft_r249.py`, which gave 69 passed and `valuerank/leaf_names.py` at 100% line and branch coverage. I also ran a revert trial in a throwaway clone under /tmp, which I have deleted.

Binding prior decisions: review-ladder/triage-log.md, t-vl-r1.md and t-val-r1.md. E380 is still owner-pending and is not itself a finding.

## Orchestrator facts I checked myself

- **Cloud verify at adfcc9d0.** The run is not in the repo. `release/real-7.2b/` holds only `verify-cloud-7523d824.md`. That file's scope note, and `s75-mac-light.md:5`, both say the final head needs its own run.
- **The relayed figures are consistent with the tree:**
  - `pytest --collect-only` at HEAD collects **2455** tests, the same as the relay.
  - `git diff --stat 7523d824 HEAD -- tests/js tests/e2e scripts valuerank/site/assets` is empty, so the 372 JS tests and 37 e2e tests carry over unchanged.
  - `data/figures.json` has **230** keys.
- **Python coverage at HEAD has not been measured anywhere.**
  - `test:py` is `pytest --cov`, and pyproject has `fail_under = 100` over `valuerank`. So `npm run verify` cannot pass without coverage.
  - The cloud run skipped coverage.
  - The last full Python run in the repo (s74-pytest.log, 2373 passed) is not at HEAD and has no coverage figure.
  - `7523d824..HEAD` adds 315 lines across `valuerank/` (viewmodel.py +171/-20, new leaf_names.py, changelog.py, emit_docs.py, scenarios.py, value_v3.py strings). Coverage is therefore an open gate, not a formality. GitHub CI (`ci.yml` "Python tests with 100% coverage gate" → `npm run test:py`) is the planned measurement.
- **f00bac4e is text only.** I walked every leaf of data/scores.json and the three v3_scenarios files before and after it. The key sets are identical, and every changed value is a string: 15 in scores.json, 5 in each scenarios file. No number changed. The 43 site files are +107/-107. `85727288..adfcc9d0` touches only ledger.md (+5).
- **Revert trial at adfcc9d0, reproduced.**
  - 7523d824, cc3fb87b and 33441daa revert cleanly.
  - d5178b1b conflicts in five places: draft-r249.src.md, rehearsal-7.2a/record.md (add/add), subagent-model-scores.csv, **valuerank/site/changelog.py**, and decisions.md (modify/delete).
  - 8b54a533 conflicts in six places: methodology.md, draft-r249.src.md, notes/decisions.md, the CSV, **valuerank/value_v3.py**, and tests/test_clip_gate_valuation_outside.py (modify/delete).
  - These match the Verifier's counts. But `decision-list-draft.md:97` still says d5178b1b's "code auto-merges", and that is no longer true at HEAD.
- **Hold state.** `data/scores.json` has `releaseHold = {hold: false, heldRankings: []}` and `observedAt 2026-12-28T00:10:50Z`.

## Ratings

| # | Finding | Severity | Verdict | Reason (checked against the files) |
|---|---|---|---|---|
| C1 | Criterion 5 (full `npm run verify`) not proven at the final head | **Medium** | **ACCEPT** (round-1 O1 still open, not a repeat objection) | No `verify-cloud-adfcc9d0.md` exists. The relayed cloud run skipped Python coverage, which `test:py` and `fail_under = 100` make part of `verify`, and 315 lines of `valuerank/` code changed since the last covered run. Nothing in the repo shows the 100% gate passes at HEAD. |
| C2 | The E380 five-commit set does not revert cleanly | Low | **ACCEPT (record correction only)** | The drop path itself was already decided (v-r2fix obj. 2, t-vl-r1 O3). The new evidence is that at HEAD the conflicts now include code (`changelog.py`, `value_v3.py`) and a modify/delete on the E380 test file. `decision-list-draft.md:97` says "code auto-merges", which now understates the B-path effort the owner reads. It changes no decision. |
| C3 | Duplicate runs in the CSV | Low | REJECT (repeat) | t-vl-r1 O4 rejected this, and there is no new evidence: the same 3 in-range pairs, no code consumer. |
| C4 | "(owner-pending)" missing from 3 E380 commit subjects | Low | REJECT (repeat) | t-vl-r1 O5. The docs mark E380 as pending (decision-list-draft.md:7). |
| OQ1 | Is adfcc9d0 the frozen RC head for the cloud record? | — | Folded into C1 | Any further commit, including the C2 doc fix, moves the head. The record must name the SHA that is actually merged. |
| OQ2 | Is the B-path revert and re-plan staffed? | — | REJECT (not a finding); facts folded into C2 | The owner-pending hold covers it by design: nothing relying on E380 merges or tags before the answer (decision-list-draft.md:7). |
| OQ3 | AGENTS.md:19 L12 edits await owner confirmation | Low | REJECT (already recorded) | `git diff cfad58e2 HEAD -- AGENTS.md` shows only the L12 record correction: CritPt v2 clause restored, TB 4.0→4.1 in the basket list. It is listed for the owner at decision-list-draft.md:81 and :99. **Owner-decision flag:** AGENTS.md is the owner's file, so this rides with the E367/E368 ratification ask. No triage change. |

## Minimal fixes for accepted findings

**C1 (Medium).** This is a document and CI evidence task with no code change, so no test needs to go red.

1. Do C2 first, because it adds a commit.
2. At the final pushed head, run the full `npm run verify` in the cloud session.
3. Add `research/2026-12-27-refresh/release/real-7.2b/verify-cloud-<final-sha>.md`. It needs:
   - the SHA;
   - per-stage counts: test:py count, marked "no coverage (PyPI blocked)"; test:js 372 at 100%; test:e2e; verify:docs; draft_figures check with the figure count;
   - **the green GitHub CI run URL on the draft PR at that same SHA, with the Python coverage line ("Required test coverage of 100.0% reached")**. This is the only evidence for the coverage half of `test:py`.
4. Point `s75-mac-light.md:5` at the new record.
5. If CI coverage is below 100%, that becomes a code finding. Its fix is new tests, red first where they pin new behaviour, never a pragma or exclusion (pyproject forbids both).

**C2 (Low).** Correct the 03:55Z bullet at `research/2026-12-27-refresh/release/decision-list-draft.md:97`. It should say that at adfcc9d0, d5178b1b conflicts in `valuerank/site/changelog.py`, draft-r249.src.md, the CSV and the rehearsal record (and decisions.md as a modify/delete), and that 8b54a533 conflicts in `valuerank/value_v3.py`, methodology.md, draft-r249.src.md, notes/decisions.md and the CSV (and `tests/test_clip_gate_valuation_outside.py` as a modify/delete). The drop is a hand-resolved revert of code and docs, then a re-plan, a re-render and a full verify. No code change and no red test.

**Owner decisions:** neither fix changes one. E380 stays owner-pending, and C2 only makes the B option's cost accurate for the owner's choice.

## Assessor

Verifier run adequate: YES. It checked all ten criteria with its own evidence: a pinned regen in a throwaway archive (CHECK_OK, 230 figures, clean tree), check_gate, targeted tests, a test-weakening audit and a revert trial. I reproduced its revert-conflict counts and its f00bac4e/figure facts. Its one gap is that it treated criterion 5 as relayed-and-pending without noting that the cloud run cannot evidence the Python coverage gate. That does not undermine its other verdicts.

Round clean: NO
Verifier run adequate: YES
