# Triage: WBS 3a V-loop round 2 (t-w3a-r2)

Triager: Opus 5.5, Medium effort, pinned. I did not edit the repo; this file is the only thing I wrote.
Inputs: triage/v-w3a-r2.report.md, triage/w3a-cov.report.md, v-w3a-r1.report.md, t-w3a-r1.md,
f-w3a-r1.report.md/.summary.md, PLAN.md rev 50 item 3a (lines 243-290).

Checks I ran myself:
- Live: `.venv/bin/python3 -m pytest -q tests/test_coverage_20261227.py tests/test_third_party_20261227.py` gives **15 passed**.
- Live sha256 values match the Verifier's: swe_tracks `8cca58a5…`, bug_hunt `08ae68ff…`, leaf_evidence `2389282e…`,
  leaf-searches `e2e6ca8f…`, results `945f40bf…c2c1`. `git show c69cd76e:data/bug_hunt.json` and
  `git show HEAD:data/bug_hunt.json` both hash to `658dd57e…`. c69cd76e is tag v3.13.0.
- `.github/workflows/ci.yml:22` runs `actions/checkout@v4` with no `fetch-depth`, so the checkout is shallow
  (depth 1). `deploy.yml:27-31` gates deploy on that CI job. `npm run test:py` runs every test under `tests/`.
- Reproduction: I made `git clone --depth 1 file://<repo>` into /tmp (not a symlink) and copied in the untracked
  3a files, `data/*.json` and the two lane tests. Running the two lane tests there, **only
  `test_fresh_bug_hunt_notes_use_readat_and_commit_carried_notes_unchanged` fails**, with
  `CalledProcessError: git show c69cd76e:data/bug_hunt.json … fatal: invalid object name 'c69cd76e'`.
  I deleted the copy afterwards.

## Objections

| # | Severity | Verdict | Reason |
|---|---|---|---|
| R2-1 (Verifier) | Low | **Accept** | This is correct as stated. `bug_hunt_document()` (build_third_party.py:81) uses `ROOT/data/bug_hunt.json` as its previous input. After a build, the 12 fresh records therefore come back as "carried", and the fresh-note branch (:108-110) is never run by the test. The release data is still right: the 12 notes were checked directly in r1 and r2, and the builder code is correct when read. So the gap is in test strength only. |
| N1 (new, Verifier missed) | **Medium** | **Accept** | My own round-1 fix 4 caused this. The test now shells out to `git show c69cd76e:…`, but CI checks out at depth 1, so it will **fail on CI for the v3.14.0 push or PR**. Deploy depends on CI passing, so the release cannot ship until it is fixed. Reproduced above. No published data is wrong, but the release gate fails every time, so this is above Low. The Verifier's copies had no `.git`, and it routed around that by substituting a file baseline. That proved the harness worked, but it hid the CI dependency. |

Rejected objection 1 (Dec-17 instants) was not raised again by anyone, and I did not raise it.

## Minimal fix (one change closes both R2-1 and N1; test plus one committed fixture, builder untouched)

1. Commit the v3.13.0 baseline as a pinned fixture:
   `research/2026-12-27-refresh/third-party/bughunt/bug_hunt-v3.13.0.json`, byte-identical to
   `git show c69cd76e:data/bug_hunt.json` (sha256 `658dd57ed0ffcfb10c6250033cb38885a35aba708b947d8c00c116ba2a8dfdc6`).
2. In `tests/test_third_party_20261227.py::test_fresh_bug_hunt_…`, delete the `subprocess` `git show` line. In its place:
   ```python
   PIN = TP / "bughunt/bug_hunt-v3.13.0.json"
   assert hashlib.sha256(PIN.read_bytes()).hexdigest() == "658dd57ed0ffcfb10c6250033cb38885a35aba708b947d8c00c116ba2a8dfdc6"
   (tmp_path / "data").mkdir(); shutil.copy(PIN, tmp_path / "data/bug_hunt.json")
   monkeypatch.setattr(builder, "ROOT", tmp_path)          # R2-1: builder's previous-input = v3.13.0
   document = builder.bug_hunt_document()                   # fresh branch now runs regardless of disk state
   previous = {m["modelId"]: m for m in load(PIN)["models"]}
   ```
   Add `tmp_path, monkeypatch` to the test signature and `import hashlib, shutil`. Keep the rest unchanged,
   including `assert len(fresh_ids) == 12`. `bug_hunt_document()` reads only `ROOT/data/bug_hunt.json`, while
   COVERAGE and COHORT load from `HERE` when the module is imported, so moving ROOT affects nothing else.
3. Check: the two lane tests pass live and in a depth-1 clone copy. Then repeat the Verifier's mutation 3 (Dec-17
   literals in the fresh-note branch) **against the live post-build disk state**. It must now fail. With the
   pre-fix test it passes.

## Flag for the Orchestrator (not accepted here; outside the 3a lane)

`tests/test_build_inputs_manifest_reason.py:127,179` (WBS 2.x lane, untracked) uses `git show 303f73b8:…` and
`git show HEAD:<Dec-17 path>` in the same way. 303f73b8 will not exist in a depth-1 CI checkout of the release
commit, so that test should fail on CI for the same reason. Two ways to fix this:
- Per lane: pinned fixtures, as above.
- Globally: add `with: fetch-depth: 0` at `ci.yml:22`. This fixes both lanes, but it changes release CI, so it
  is the Orchestrator's choice.

Neither option changes an O-numbered owner decision. I recommend the per-lane fixture for 3a no matter which is
chosen, so the test does not depend on git history.

## Problems the Verifier missed (Critical/High/Medium)

N1 (Medium), above. I found nothing else. Fixes 2, 3, 5 and 6 landed as triaged. The hashes, the 15/15 lane
tests and the contract figures the Verifier recomputed (64.7/149, 39/41, 20/5/10, source wordings, Dec-17 ban)
all match my spot checks. I agree with its Check-5 conclusion: the AA-domain boilerplate is true, and there is
no need to widen it.

## Verifier run adequacy

The evidence is strong for data correctness and determinism. It ran two full rebuilds in real copies with
byte-identical results, checked that the diffs stayed confined against the fixer's before-copies, and ran
mutations with an unmutated control. The one weakness is the environment: running tests in a `.git`-less copy
with a substitute baseline means the run never tested the new test's dependency on git history. That gap is
what N1 exposes. The report is otherwise accurate, and I found no factual errors in it.

## Owner decisions

The fix changes no owner (O-numbered) decision. The carried-note rule and the builder are unchanged.

Round clean: NO
