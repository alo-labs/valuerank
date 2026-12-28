# Triage — WBS 6a V-loop round 3 (draft-r249.src.md, R2-F1 fix), Triager Opus 5.5 Medium

Inputs, all read in full: v-w6a-r1, t-w6a-r1, f-w6a, v-w6a-r2, t-w6a-r2, f2-w6a, v-w6a-r3. I worked read-only.
My own light checks (live tree):
- `pytest -q tests/test_draft_r249.py`: 12 passed.
- `git status`: only ` M tests/test_draft_r249.py` among the owned files. The draft matches HEAD.
- `git diff HEAD --stat`: a single 1+/1− line. The regex was replaced by `assert "FrontierPhysics (54 tasks" in body`.
- The draft has four FrontierPhysics-54 sites: L43 "FrontierPhysics 54", L71 "FrontierPhysics, 54 tasks", L85 "FrontierPhysics (54 tasks" and L108 "FrontierPhysics 54 (sampling n = 54". That confirms the Verifier's site count.
- `perplexity/draft-r249.md` still has 2 stale hits (`gemini-4-carbon` / "admitted under E371"), as already carried.

## Ratings

| # | Objection | Rating | Decision | Reason | Minimal fix / owner file |
|---|---|---|---|---|---|
| R3-F1 | The new assert pins only the L85 "FrontierPhysics (54 tasks" site. Deleting L43, L71 or L108 alone stays green. | Low | **Accept (optional, carried)** | This is new: it is a property of the fix that t-w6a-r2 specified, not a fixer defect. The draft is correct at all four sites. The harm is limited to a future edit dropping a redundant restatement without notice. O209 and the 7.2a render/check still cover that. | Optionally add `assert "FrontierPhysics, 54 tasks" in body` in `test_f2_pinned_facts_present`, `tests/test_draft_r249.py`, at 7.2a/O209 with the other pins. No re-verify round needed. |
| Carried R2-F2 | Stale `perplexity/draft-r249.md` / `changes-r249.md` | Low | **Carried, not re-raised** (no new evidence) | Already decided in t-w6a-r2. PLAN 6a requires regenerating both from the rendered draft at 7.2a. | 7.2a regenerates them (`review_copy.py`, `changed_text.py`) before O209 reads them. |
| Carried | aicd `workloadCrossCheck.tau` / `attemptCheck.tau` (L117) needs ≥8 rows, and max `frontierCodeCrossSource.tau` (L34) | Low | **Carried, not re-raised** | Unchanged from t-w6a-r2. If the data falls short, the render fails loudly at 7.2a. | 7.2a checks that the panel has ≥8 rows and tau is non-None. If not, it scopes the L117 aicd clause the way the max side is scoped (`draft-r249.src.md`). |
| L95 siblings (mentioned in §4 only) | — | — | **Not re-raised.** It was rejected in t-w6a-r2, and the Verifier correctly did not score it. | — | — |

No objection changes or touches an owner decision. The VulcanBench v4 / O230 dated wording is confirmed unchanged and in the past tense. Nothing already decided was re-raised as a finding.

## Verifier adequacy

**Adequate, close to strong.**
- It confirmed the one-line diff byte-for-byte against the specified fix and confirmed the draft is unchanged against HEAD.
- It reproduced red→green in a real copy, using both an exact-string mutation and an exhaustive mutation. It also caught and corrected its own `PYTHONPATH` pitfall, where it had been silently reading the real tree.
- It re-ran the interim lint and got 0 problems.
- It repeated the full-body sweeps: bans, departed ids, placeholder census and dated-history tense.
- Its only new finding was rated correctly, and carried items were labelled as carried, not re-raised.

I agree with its fixer score of 5/5.

## Round status

**ROUND 3 CLEAN.** There is no accepted Critical, High or Medium, only one optional Low.
Round 2 was also clean, so this is two consecutive clean rounds. **The WBS 6a V-loop ends.**

## Accepted Lows (minimal fixes, owner files)
- R3-F1: one optional second pin, `"FrontierPhysics, 54 tasks" in body`, in `tests/test_draft_r249.py`, at 7.2a/O209.

## Carried to 7.2a / O209
1. Render `draft-r249.md` from rehearsal v3.14.0 scores, then run `check` and the binding lint on the 12 new cohort configurations.
2. Regenerate `perplexity/draft-r249.md` and `perplexity/changes-r249.md` from the rendered draft. O209 must not read the stale copies.
3. Check that the aicd panel has ≥8 rows and that `workloadCrossCheck.tau` / `attemptCheck.tau` (L117) are non-None. If not, scope the clause the way the max side is scoped.
4. Confirm `frontierCodeCrossSource.tau` (L34) and `{{fig:evidence.subsetPooledRoutes}}` (L95) render.
5. Optional: the R3-F1 second pin. Also from r1, deviation polish: restoring digits at L43/L162 (optional) and narrowing CRITPT_SCORED_PATTERNS pattern 1.
