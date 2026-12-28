Round 29 review (rev33→rev35 diff only). Verified against r248 body (all `today` sentences via `draft_figures.py:514` sentence split), r247:117, `draft_figures.py:107-108,641-645`, `value_v3.py:1853,3063-3070,3312`, `changelog.py:45`, `data/scores.json`, `aa/cohort.json`, `perplexity/tools/`, commit `844a7493`.

## New objections

1. **Location:** PLAN.md:317-320 (6a). **Problem:** "(lines 19, 23 and 133 already use placeholders)" is false at sentence level — each line has a trailing no-placeholder `today` sentence: L19 "so no ranked row is provisional today"; L23 "Today the Plan frontier and bar outputs are unevaluable because no Plan route has an identified M_W"; L133 "today every ranked row of both rankings has a cost, so the two ladders are equal". The named list (34, 53, 58, 59, 100, 137) also omits other no-placeholder clauses (L43 "none today", L93, L98 "no instance today", L108 "with none today, S1M equals S1"), contradicting the "every clause" rule it sits under. **Rule broken:** r248:23 "Today the Plan frontier and bar outputs are unevaluable" (no placeholder in that sentence). **Fix:** Delete the carve-out; define a clause by the `draft_figures` sentence split and enumerate every line it hits. **Severity:** Low (clauses appear to remain true and 7.2a's generic re-check backstops, but the plan text misdirects the executor).

2. **Location:** PLAN.md:315-316 (line 63). **Problem:** The specified replacement `{{common:anchorVersion}}` renders `v3-<cutoff>-a15-common`, but the literal it replaces, ``v3-2026-12-17-a14``, is the max track's string (`value_v3.py:1853`: bare suffix only when `q.TRACK == q.FILE_TRACK`, and `FILE_TRACK = "max"`; `data/v3_dual_run.json` is the max file). The "or the a15 string" alternative is also unusable at 6a (freeze date not yet known) and a wrong-date literal passes every ban. **Rule broken:** r248:63 "anchor version `v3-2026-12-17-a14`". **Fix:** Specify `{{max:anchorVersion}}` only; drop the common/a15-string alternatives. **Severity:** Low (wrong published string passes render, check and red test).

3. **Location:** PLAN.md:367-370 (7.2a amendment path). **Problem:** After amending `draft-r249.src.md` "in the real tree", the re-run of `draft_figures render`/`check` is not assigned a tree or data dir. Read as a real-tree re-run, it renders against the stale v3.13.0 `data/scores.json` (tau = 1.0), so it cannot detect the rehearsal's None-tau `FigureError` that triggered the amendment. **Rule broken:** PLAN.md:366 "runs `draft_figures render` and `draft_figures check` in the scratch tree". **Fix:** State the re-run happens in the scratch tree against rehearsal scores, with the amended source copied in, before 7.4. **Severity:** Low.

## t28 verdicts (rev35 vs triage/t28.md)

- #1 fixed — 6a re-reads against WBS 3/3d/3e real-tree results; 7.2a re-checks with amend → regenerate extract/review copy → O209 re-read → render/check before 7.4 (see objection 3 on the re-run tree).
- #2 not fixed: widening, named lines and the "fills none today" ban are in, but PLAN.md:320's lines-19/23/133 carve-out is false at sentence level (see objection 1).
- #3 not fixed: the `v3-2026-12-17-a14` ban is added, but the specified `{{common:anchorVersion}}` replacement is the wrong track (see objection 2).
- #4 fixed — acceptance line (:415) requires the red test with all bans and the O209-reviewed `changes-r249.md`/review copy, including 7.2a amendments.
- #5 fixed — 7.2a (:367-370) re-checks the changelog's Frontier Leaders sentence against recorded `labelGate`/ranked counts and amends before 7.4.
- #6 fixed — the undefined WBS-3 scratch render is deleted; "7.2a is the render gate" (:330).

<!-- tool calls: {"ctx_ls": 1, "bash": 24, "ctx_read": 5} -->
