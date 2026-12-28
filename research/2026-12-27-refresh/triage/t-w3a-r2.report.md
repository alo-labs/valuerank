Round 2 is not clean: the v3.14.0 release would currently fail CI. The test change from my own round-1 fix 4 only passes on a machine with full git history, and CI doesn't have it. I wrote the triage to `research/2026-12-27-refresh/triage/t-w3a-r2.md` and changed nothing else in the repo.

**R2-1 (the Verifier's Low): accepted, Low.** The Bug Hunt builder reads the existing `data/bug_hunt.json` as its starting point. Once it has been built, all 12 new records look unchanged, so the test never runs the code that writes notes for new records. The released data is still correct: the 12 notes were checked directly in both rounds.

**N1 (new, the Verifier missed it): accepted, Medium.**
- **Cause:** the fixed test now runs `git show c69cd76e:data/bug_hunt.json`. CI (`ci.yml:22`) checks out only the latest commit (depth 1), so that older commit isn't there.
- **Evidence:** I copied the repo into `/tmp` that way and ran the two lane tests. Only `test_fresh_bug_hunt_notes_use_readat_and_commit_carried_notes_unchanged` failed, with "invalid object name 'c69cd76e'". I deleted the copy afterwards.
- **Harm:** deploy only runs after CI passes, so the release can't ship until this is fixed. No published data is wrong.
- **Why the Verifier missed it:** it ran the tests in copies with no git history and swapped in a file for the old version. That proved the test logic but hid the git dependency.

**One minimal fix closes both.** It touches only the test and one new committed file; the builder doesn't change.
1. Commit the v3.13.0 file as `third-party/bughunt/bug_hunt-v3.13.0.json`, byte-identical to the c69cd76e version (sha256 `658dd57e…dfdc6`).
2. In the test, check that file's sha256 and copy it into a temporary folder as `data/bug_hunt.json`.
3. Point the builder's `ROOT` at that folder before building, compare against the same file, and keep `len(fresh_ids) == 12`.

This removes the dependency on git history and forces the new-record code to run. To confirm it, the Verifier's mutation 3 (putting the old Dec-17 date and commit into the new-record notes) must now fail against the current built data.

**Flagged for you, not accepted here:** `tests/test_build_inputs_manifest_reason.py` (WBS 2 lane) uses `git show 303f73b8` and `git show HEAD:…` the same way, so it should fail on CI for the same reason. There are two ways to fix it:
- **Per lane:** give it pinned files, as above. I recommend this for 3a whichever you pick.
- **Globally:** set `fetch-depth: 0` in `ci.yml`. That fixes both tests but changes release CI, so it's your call.

Neither option changes any owner decision.

**Verifier run as evidence:** strong on data correctness and determinism: two identical full rebuilds, diffs confined to the expected fields, and mutation tests with a working control. Its weak spot is the history-free test environment described above. I found no factual errors in its report.

Round clean: NO

<!-- tool calls: {"bash": 15} -->
