I removed the live `git show 303f73b8` call from `tests/test_build_inputs_manifest_reason.py`. The test now passes in a one-commit copy, and a one-byte change to a pin makes it fail.

- **Fix:** in `test_previous_inputs_are_pinned_to_exact_303f73b8_bytes`, the git loop is replaced by a dict of the four literal sha256 values. Each has a comment naming its 303f73b8 source path. Each pin file must hash to both its `PREV_*` constant and its literal. I checked all four literals with `git show 303f73b8:<src> | shasum -a 256` first, and they match.
- **Red:** in the history-free copy, the old test failed with `CalledProcessError` on `git show 303f73b8:data/aa/coding_agents_manifest.json`. stderr was `fatal: invalid object name '303f73b8'`.
- **Green:**
  - The history-free copy passes with the new test (9 passed).
  - The worktree run of `test_build_inputs_manifest_reason.py` and `test_build_inputs_1_2b.py` passes (19 tests).
- **Mutation:** appending one space to `pins/previous_cohort.json` in the copy made the test fail at the pin hash assertion.
- **Procedure note:** my first green attempt ran `git checkout -- .` in the scratch copy, which restored the old test. I threw that run away and redid it from a fresh copy. The results above are from the redo.
- **Acceptance:** `303f73b8` now appears in the owned test only in comments and docstrings, not in any subprocess or git call. The scratch copy is deleted.
- **Other history dependencies:** I found none, by grep only. I did not run the other tests in a history-free copy.
  - `test_build_inputs_1_2b.py` has no git calls.
  - `test_wbs6_docs_2026_12_27.py` and `test_third_party_20261227.py` mention `c69cd76e` only in comments and docstrings.
  - The HEAD-only git calls in the owned test remain and are safe at depth 1.

I touched no other file. The full report is at `/Users/shafqat/projects/valuerank-lanes/run/f-w22-ci.report.md`.

<!-- tool calls: {"bash": 6, "read": 2} -->
