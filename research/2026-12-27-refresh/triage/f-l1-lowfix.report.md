**Report — Low [v-w5 L2] fix applied**

**File/symbol changed:** `research/2026-12-27-refresh/notes/wbs5-neighbours.md` only (doc-only; no commit).

Before (lines 69–70):
```
  `planLabel`, `independentReports[].{observer,reportedFigure/window,
  weeklyEquivalentUsd}`, `valueMultiple`, `notes`, `checkedOn`/
```
After (lines 69–73):
```
  `planLabel`,
  `independentReports[].{weeklyMedianUsd, weeklyValueLowerUsd,
  weeklyValueUpperUsd, multiple, accounts, measurementWindow,
  reportDate, observer}`, `valueMultiple`, `notes`, `checkedOn`/
```
This is the exact 8-field list already at lines 40–43. `reportedFigure`/`weeklyEquivalentUsd` retained at line 76 in the `data/plan_allowance_measurements.json` `measurements[]` clause (unchanged).

**Red/green:**
- Red (pre-edit grep): `grep -n "weeklyMedianUsd\|reportedFigure\|weeklyEquivalentUsd" …` showed the imprecise terms at lines 69–70 inside `independentReports[].{…}` (plus correct uses at lines 30–31, 41, 74).
- Green (post-edit same grep): line 70 now `independentReports[].{weeklyMedianUsd, weeklyValueLowerUsd,` …; `reportedFigure`/`weeklyEquivalentUsd` no longer appear in any `independentReports[]` clause — only in `plan_allowance_measurements.json` clauses (lines 30–31 pre-existing §1 fields sentence, untouched per “change nothing else”, and line 76 `measurements[]`).
- No test run: doc-only change, no test needed (per task).

**Diff check:** `git diff --stat -- research/2026-12-27-refresh/notes/wbs5-neighbours.md` is empty because the file is untracked (`git status --porcelain` shows `?? …/wbs5-neighbours.md`, created by the prior WBS5 lane and uncommitted); hence `git diff` shows nothing. The before/after lines above are the only hunk changed by this edit (verified by the pre-edit grep/`sed -n 66,75p` capture and post-edit readback). Other worktree changes (35 files) belong to concurrent lanes and were not touched.

**Deviations:** None. Note `ctx_read` refused the two lane-report paths outside the project root (path jail); work proceeded from the fully-specified objective (exact old/new text and line locations), which matched the file on disk.

**Open questions:** None.

<!-- tool calls: {"ctx_read": 4, "bash": 3, "edit": 1} -->
