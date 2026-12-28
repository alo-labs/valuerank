F1–F5 are fixed in `draft-r249.src.md` (lines 53, 55, 59 and 95 only). The tests went red and then green, and the interim lint reports 0 problems. I wrote the report to `/Users/shafqat/projects/valuerank-lanes/run/f-w6a.report.md`.

**Red.** `.venv/bin/python -m pytest -q tests/test_draft_r249.py` gave 5 failed and 7 passed.
- The F1 guard failed with `{{name:<id>}} ids not in the 41-id cohort: ['gemini-4-carbon']`.
- The F1, F3, F4 and F5 wording tests failed on the old wording.
- The four F2 asserts passed while red, because they pin content that was already correct.

**Edits, before → after:**
- **F1, L55:** `{{name:gemini-4-carbon}} has no Plan row` → `such a configuration has no Plan row`. The rest of the sentence reads correctly as it is.
- **F3, L95:** `The route pools the controlled pair, and Gemini 4 Neon ranks on it and leaves the not-ranked list` → `At O223 the route pooled the controlled pair, and Gemini 4 Neon ranked on it and left the not-ranked list`.
- **F4, L59:** `(the meterDenominations read at the 2026-12-26 registry)` → `(each plan's meterDenominations entry in the registry, checkedOn 2026-10-30)`. I checked `data/plan_cost_routes.json` first: every ChatGPT and Claude plan has denomination `tokens` and `checkedOn` 2026-10-30.
- **F5, L53:** `routes admitted under E371` → `routes created under E371`.

**Green.** The same pytest command gives 12 passed. I ran the interim lint the w6a executor used (on the body above the revision history, with `models` filtered to the 29 cohort ids present in `data/scores.json`, release day 2026-12-17). It reports 0 problems.

**Diff.** Both owned files are untracked, so `git diff --stat` shows nothing for them. I diffed `draft-r249.src.md` against a pre-edit copy instead: 4 insertions and 4 deletions, on lines 53, 55, 59 and 95 only. `tests/test_draft_r249.py` has about 55 new lines appended. Nothing else was touched, and I did not create `draft-r249.md`.

I have no open questions.

<!-- tool calls: {"bash": 12} -->
