# Triage — WBS 6a V-loop round 2 (draft-r249.src.md), Triager Opus 5.5 Medium

Inputs: v-w6a-r2 (Ember 1.1 Max), prior log v-w6a-r1, t-w6a-r1, f-w6a (untrusted); PLAN.md rev 50 (research/2026-12-27-refresh/PLAN.md).
Own light checks (read-only): `pytest -q tests/test_draft_r249.py` → 12 passed; test L139 regex confirmed
`FrontierPhysics[^|\n]{0,80}\b54\b`; body has "FrontierPhysics (54 tasks", "FrontierPhysics, 54 tasks",
"FrontierPhysics 54," and "FrontierPhysics 54 (sampling n = 54" — so the Verifier's loophole is real (L108 sampling-n
satisfies the regex alone); `perplexity/draft-r249.md` still has 2 hits for `gemini-4-carbon|admitted under E371`;
`valuerank/diagnostics.py:16 CROSSCHECK_MIN_ROWS = 8`; PLAN 6a (L422-425) already mandates render/check and
regeneration of changes-r249.md + review copy, with 7.2a as render gate.

## Ratings

| # | Objection | Rating | Decision | Reason | Minimal fix / owner file |
|---|---|---|---|---|---|
| R2-F1 | FrontierPhysics-54 assert passes even with every "54 tasks" removed (sampling-n at L108 satisfies regex) | Low | **Accept** | New, reproduced. Draft text is correct at 4 sites; only the guard is weaker than the t-w6a-r1 F2 spec ("54 tasks"). Harm: a future edit could drop the task count unnoticed; the O209 read and 7.2a check remain. | In `tests/test_draft_r249.py` (test_f2_pinned_facts_present) replace the regex with `assert "FrontierPhysics (54 tasks" in body`. One line; do it at 7.2a/O209 with the other test pins, or now if a fixer pass is opened for anything else. No re-verify round needed. |
| R2-F2 | `perplexity/draft-r249.md` / `changes-r249.md` are stale pre-fix copies | Low | **Accept as a carried note, no fix now** | Not a defect: r1 §6 and PLAN 6a already require regeneration from the rendered draft (changed_text.py, review_copy.py). Restated, not re-raised, so no new evidence needed. Risk: O209 reads the stale copy. | None now. 7.2a regenerates both files from rendered draft-r249.md before O209 reads them (PLAN 6a, research-dir perplexity/tools). |
| L95 siblings | O223 bullet still has present tense for "they pool (E102)", "Sol leaves the O45 assumption", "is disclosed … (O219)" | Low | **Reject (as a finding)** | These state standing rules (E102, O219), not O223 history. t-w6a-r1 limited F3 to the narrative sentence on purpose, and there's no new evidence. Optional polish by the O209 reviewer only. | — |
| Carried: aicd `workloadCrossCheck.tau` / `.attemptCheck.tau` (`tau|.2f`, L117) needs the ≥8-row panel; tau is None below CROSSCHECK_MIN_ROWS=8 | Low | **Accept as a carried 7.2a check, no 6a action** | Carried from r1, unchanged by 6a and the fixer. If the panel falls below 8, `render` raises at 7.2a (fail-loud, caught by the render gate). Nothing is silently wrong. | 7.2a checks that the aicd panel is ≥8 rows and tau is non-None on rehearsal scores. If it isn't, scope the L117 aicd clause the same way as the max side (status/n, "cannot be computed"). Owner file: draft-r249.src.md at 7.2a. |
| Carried: max `frontierCodeCrossSource.tau` (L34, min_rows=3) | Low | **Accept as a carried 7.2a check** | Same fail-loud path. Pre-existing text. | 7.2a confirms it renders. |

None of these objections changes an owner decision (VulcanBench v4 / O230, autonomous mode), and none touches one.
Nothing previously decided was re-raised without new evidence.

## Verifier adequacy (rung Assessor)

The run was adequate, close to strong:
- It checked each accepted fix byte-for-byte against the data (cohort, registry checkedOn, E371 routes).
- It ran revert mutations per item in a real copy, which is how it found the R2-F1 loophole.
- It diffed lines against r248 to show nothing changed outside the r1 set.
- It re-scanned the whole body for placeholders, bans and departed ids.
- Its ratings were calibrated, and it kept the L95 siblings note unscored.

One small gap: it didn't separately confirm that the `aicd` panel reaches ≥8 rows on current scores. It correctly carried that to 7.2a, as r1 did.

I agree with the Verifier's fixer score of 4/5.

## Round status

**Clean.** There's no accepted Critical, High or Medium, only two accepted Lows, neither of which is a draft-text defect, plus carried 7.2a checks. The Orchestrator can close the 6a V-loop. R2-F1's one-line test fix and the R2-F2 regeneration go onto the 7.2a/O209 list.
