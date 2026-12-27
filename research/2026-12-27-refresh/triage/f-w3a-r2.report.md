The fix is in: `test_fresh_bug_hunt_notes_use_readat_and_commit_carried_notes_unchanged` no longer needs git history, and it now runs the fresh-note branch whatever `data/bug_hunt.json` holds on disk. N1 (Medium) and R2-1 (Low) are both closed.

**Files changed**
- **New file:** `research/2026-12-27-refresh/third-party/bughunt/bug_hunt-v3.13.0.json`. It sits in the folder `TP / "bughunt"` points to. It is byte-identical to `git show c69cd76e:data/bug_hunt.json` (checked with `cmp`). Full sha256: `658dd57ed0ffcfb10c6250033cb38885a35aba708b947d8c00c116ba2a8dfdc6`.
- **`tests/test_third_party_20261227.py`:** I replaced the `subprocess` import with `hashlib` and `shutil`. I added the module constants `BUG_HUNT_V3_13_0` and `BUG_HUNT_V3_13_0_SHA256`. The test now takes `tmp_path` and `monkeypatch`. It asserts the pinned file's full sha256. It copies the file to `tmp_path/data/bug_hunt.json` (a plain copy, no symlinks) and does `monkeypatch.setattr(builder, "ROOT", tmp_path)`. It builds with `bug_hunt_document()` and compares against the pinned file. `assert len(fresh_ids) == 12` is kept.
- **Builder:** `bug_hunt_document()` reads only `ROOT/data/bug_hunt.json` from `ROOT`. The other paths load from `HERE` at import, so no other path constants needed repointing. The builder source is unchanged: I did the mutation edit only in the scratch copy, and the scratch builder `cmp`s identical to the worktree builder afterwards.

**Red (retrospective only for the pin file; the failure is the real N1 failure)**
- I copied the worktree into the scratch dir with `rsync -a --exclude .git --exclude node_modules --exclude .venv`, then ran `git init`, `add -A` and `commit`. That gave a fresh single-commit repo with no symlinks. The scratch dir was `/private/tmp/claude-501/s/456862339440/scratchpad/hf`.
- The command was `.venv/bin/python -m pytest -q tests/test_third_party_20261227.py -k fresh_bug_hunt`, with the main worktree's `.venv` python, run from the scratch dir.
- The old test failed with `CalledProcessError: ['git','show','c69cd76e:data/bug_hunt.json'] ... exit status 128`, and stderr `fatal: invalid object name 'c69cd76e'.`

**Green**
- In the worktree, `.venv/bin/python -m pytest -q tests/test_third_party_20261227.py` gave 5 passed.
- In the history-free scratch copy (the new test file, re-initialised as a one-commit repo), the same command gave 5 passed.

**Mutation (scratch copy only)**
- I changed both fresh-note lines in the builder to write the literal `read 2026-12-17 at 436b2f3`.
- The test then failed on the assert at `tests/test_third_party_20261227.py:134` (the `"2026-12-17" not in note` check). The failing note was "Owner-published mean of 5, read 2026-12-17 at 436b2f3 (E206 …)".
- This ran against the post-build disk state, where the old test passed. After I reverted the scratch copy, the test passed again.
- I deleted the scratch dir `hf`.

**Acceptance**
- `grep -n 'git", "show' tests/test_third_party_20261227.py` returns nothing.
- There are no leftover `subprocess` references in the test file.

**Deviations:** none.

**Open question for the Orchestrator:** the Triager's flag still stands. `tests/test_build_inputs_manifest_reason.py:127,179` (WBS 2.x lane) uses `git show 303f73b8:…` and `git show HEAD:…`, so it should fail on a depth-1 CI checkout. The choice is either per-lane pinned fixtures or `fetch-depth: 0` at `.github/workflows/ci.yml:22`. I did not touch either.

<!-- tool calls: {"bash": 9, "read": 1} -->
