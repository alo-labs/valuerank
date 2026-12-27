# WBS 7.2a pinned rehearsal — record (STOPPED at step 2)

Pin: `2026-12-28T00:30:00Z` (UTC day 2026-12-28 = `valuerank.release.DATE` "December 28, 2026").
Scratch: `/private/tmp/claude-501/s/456862339440/scratchpad/rh72a2` (new; old `rh72a` ignored, not deleted, per restart override).
Real tree: `/Users/shafqat/projects/valuerank-refresh`, branch `claude/project-thread-tepg88`, HEAD `4fc3c47090d5e3747dc70f33635aa4ad56d10805`.
Python: real-tree venv via `PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH` (`python3` = 3.13.12).

**Outcome: FAIL at step 2. Steps 3–8 (beyond the read-only partial checks noted below) were not run.** Per brief ("If any step fails, stop at that step, record the failure verbatim and what you think the cause is; do not patch code"), no code was patched and the rehearsal was not retried into a pass. Evidence extract: `step2-failure-state.json` in this directory.

## Step 1 — scratch tree

Commands (override fallback; `git worktree add` refused last time):

```
mkdir -p /private/tmp/claude-501/s/456862339440/scratchpad/rh72a2
git -C /Users/shafqat/projects/valuerank-refresh archive 4fc3c470 | tar -x -C /private/tmp/claude-501/s/456862339440/scratchpad/rh72a2
cp /Users/shafqat/projects/valuerank-refresh/data/tb4-scrape.json <scratch>/data/tb4-scrape.json
cp -Rc /Users/shafqat/projects/valuerank-refresh/node_modules <scratch>/node_modules
```

Observed: `ARCHIVE_OK`, `tb4_copied`, `node_modules_copied`.

Real-tree `git status --short` before extraction (all non-build-inputs, as the override states):

```
 M research/2026-12-27-refresh/notes/decisions.md
 M subagent-model-scores.csv
?? research/2026-12-27-refresh/triage/v-slip28-r2.report.md
?? research/2026-12-27-refresh/triage/w-72a.brief.md
```

Pre-run diff check (`diff -rq`, scratch vs real): `data/` identical (exit 0, after the `tb4-scrape.json` copy); `valuerank/` and `release/` differ only by `__pycache__` (real-tree only). Full-tree diff (excluding `node_modules`, `.git`, `.venv`, `__pycache__`) shows only: the four real-tree status entries above (`decisions.md` and `subagent-model-scores.csv` differ; the two triage files absent in scratch), ignored hr-vault/cache extras in the real tree, and two Japanese-named notes whose filenames differ only in Unicode normalization (NFC in real tree vs NFD in the tar extraction; same byte sizes 14812 and 69146 — a filesystem-name artifact of `git archive | tar`, not a content difference in any build input).

Pristine scratch state before step 2: all three `data/v3_frozen*.json` carry `-a14` (`v3-2026-12-17-a14`, `-a14-common`, `-a14-aicd`; `mainWorkload` max `2774ca1a24867d8c`, common and aicd `9c122a3ecb672aae` — matching `previous-anchors/`), and `data/ranking_summary.json` `observedAt` is the pre-refresh `2026-12-17T08:32:22Z` (`version` `v3.13.0`). No symlinks created. The scratch tree has no `.git` (archive extraction), so step 8's list would come from `diff -rq` per the override; step 8 was not reached (see below).

## Step 2 — refreeze (FAILED, verbatim)

Command:

```
cd <scratch> && export PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH
PYTHONPATH=. python3 research/2026-12-27-refresh/release/refreeze.py --rehearsal --pin 2026-12-28T00:30:00Z
```

Exit code: `1`. Output verbatim:

```
refreeze.py: rehearsal in /private/tmp/claude-501/s/456862339440/scratchpad/rh72a2 pinned to 2026-12-28T00:30:00Z (outputs discarded)
Traceback (most recent call last):
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72a2/research/2026-12-27-refresh/release/refreeze.py", line 397, in <module>
    sys.exit(main())
             ~~~~^^
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72a2/research/2026-12-27-refresh/release/refreeze.py", line 384, in main
    run_build(pin=args["pin"])
    ~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72a2/research/2026-12-27-refresh/release/refreeze.py", line 309, in run_build
    build_scores.main()
    ~~~~~~~~~~~~~~~~~^^
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72a2/valuerank/build_scores.py", line 1689, in main
    v3_sections = value_v3.build_tracks(
        # E187: the frontier-family flag rides with each configuration, so the frontier-families diagnostics exclude retained rows.
    ...<2 lines>...
        release_day=utcnow().date(),
    )
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72a2/research/2026-12-27-refresh/release/refreeze.py", line 304, in refreeze_then_build
    document = v.freeze(v.assemble(configurations, documents, release_day=release_day), frozen_at=release_day.isoformat())
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72a2/valuerank/value_v3.py", line 1865, in freeze
    raise ValueError(f"the main workload has {len(plan)} measured Plan anchor references; at least {MIN_ANCHOR_REFERENCES} are required (O157)")
ValueError: the main workload has 0 measured Plan anchor references; at least 2 are required (O157)
```

Confirmation checks required by step 2 both **fail**: the three frozen files still carry `-a14` (none `-a15`), and `ranking_summary.json` `observedAt` remains `2026-12-17T08:32:22Z` (no stamp written). The failure occurred on the first track freeze (`common`, first in `q.TRACKS` iteration) before any frozen file was written, so the scratch tree is still in its pristine a14 state (`diff -rq` of `data/` scratch vs real: identical).

### Cause (read-only forensic probes in the scratch tree; logs in `rh72a2-logs/` beside the scratch tree)

Probes ran `build_scores.main()` with `freeze`/`build_tracks` instrumented in-memory only (no file writes except `build_scores`' own early outputs, since restored from `4fc3c470` + `tb4-scrape.json` and re-verified `diff -rq` clean). Findings for `common` at the pin:

- `assemble` yields 20 ranked rows + 21 incomplete; `admitted=[]`; computed `mainWorkload` `4f53cda18c2baa0c` (hash of the empty component list).
- Anchor population on that (empty) main workload: 17 rows (the `all()` over zero components is vacuously true; the 3 excluded rows fail the valuation gate). Plan variants in population: 17. Measured Plan references: **0**.
- Every row's `cost` is `costUsd=None`, and every Plan variant's `plan.grade` is `None`. The selected routes themselves grade correctly (`reports` for the Gemini 4 Neon ×3, GPT-6.2 Sol ×5 and Muse Ember 1.1 configurations — 9 rows; `assumption` for the rest), so route grading is not the failure.
- Admission: `coding-agent-index` covered 11/20 (the only `confirmed-complete` component); every SDLC component covered 0/20 despite 20/20 availability, because every SDLC component on every row is `unresolved`. No subset meets the two-thirds panel, so `admitted=[]`, `row_cost` sums zero components to `None`, `plan_routes.plan_cost(None, selected)` early-returns `{"costUsd": None, "notRanked": None, "flags": []}` **without a `grade` key**, and `plan_measured()` (`valuerank/value_v3.py:1821`) is therefore false for all 17 population rows. `freeze()` (`value_v3.py:1865`) then raises the O157 error above.
- Why unresolved: `basket.index_components` (`valuerank/basket.py:113`) requires all 9 evaluations (6 SDLC + 3 residual) to have a numeric `costPerTask` (`complete_set`), else `relativeError=None` and status `unresolved`. In the committed snapshot `data/aa/aa_v432_snapshot.json` (captured `2026-12-26T23:04:25Z`, 41 pages), the `frontierphysics` evaluation has `indexWeight: None` and **no `costPerTask` on 41/41 pages**, giving 8/9 evaluations. `evaluations_from_weighted` derives `costPerTask` only when `INDEX_EVALUATION_WEIGHTS` has the slug; current `basket.py:50` registers `"frontierphysics": 0.10`, but the stored snapshot entries were derived when it was absent (the entry reads `{'slug': 'frontierphysics', 'weightedCostPerTask': ..., 'indexWeight': None, 'derivedFrom': ...}` with no `costPerTask`), and the snapshot was never re-derived after the weight was registered. Git history at both `798aefcc` and `d471b21b` (and HEAD `4fc3c470`) already pairs the registered weight with the underived stored entries, so this is a committed-data/code mismatch at HEAD, not a scratch-tree artifact: re-deriving `evaluations_from_weighted` on a page today yields `costPerTask` for `frontierphysics`, but `row_components` reads the stored `intelligenceIndexEvaluations`, which lack it.
- Consequence if `frontierphysics` were derived: the 9-evaluation reconciliation would run (the code comment at `basket.py:44-47` asserts every 2026-12-26 total reproduces within the 1e-3 band), SDLC components would be `confirmed-complete` where reconciled, admission could select a non-empty workload, and the measured Plan references (Neon/Sol/Ember reports above) could satisfy O157 — but that fix (re-derive the snapshot or make `row_components` derive at read time) is **not mine to make** under this brief, and I did not make it. The orchestrator needs a decision: re-capture/re-derive `data/aa/aa_v432_snapshot.json`, or patch the read path, each with its own red test per the project TDD rules, before 7.2a can proceed. The same failure would hit the real 7.2b run identically.

Note on hashes: the computed empty-workload hash `4f53cda18c2baa0c` is neither a14 hash; step 3's E184 comparison cannot be completed because no a15 freeze exists to compare.

## Steps 3–8

Not run (stop-on-failure at step 2). For the record, two read-only partials that do not depend on the freeze:

- Step 3 partial: `python3 research/2026-12-27-refresh/release/e184_check.py research/2026-12-27-refresh/release/previous-anchors data` in the pristine scratch tree prints `run:max`, `run:common`, `run:aicd` (exit 0) — trivially, since both sides are still a14. No a15 hashes exist; no `E184_TRACKS` listing is warranted or made. `regen.sh` was not run.
- Step 7 partial: pristine `data/swe_tracks.json` still names v4 (`sources.vulcanBench.benchmark` = "VulcanBench Frontier v4 (archived suite; combined score)", `updated` = `2026-12-15`). No build ran to change it.

Steps 4 (regen/CHECK_OK), 5 (per-ranking figures), 6 (r249/changelog re-checks), and 8 (changed-files list) have **no results** — there are no rehearsal outputs. Consequently there are no rehearsal ranked/listed counts or `labelGate` values to record, and the comparison-note section (owned item b) is left with its `TBD-7.2a` placeholder untouched rather than filled with invented figures; filling it is blocked on the same fix and a re-run.

## Owned outputs and tree state

- This directory (`rehearsal-7.2a/record.md` + `step2-failure-state.json`) is owned output (a); no large build outputs were produced or copied (the failed freeze wrote nothing; probe pollution was restored).
- Owned output (b) — the "## 7.2a ranked/listed figures" section of `release/vulcan-v4-v5-comparison.md` — **not edited**, because no figures exist. This is a deviation forced by the step-2 failure, recorded here for the orchestrator.
- Scratch tree left in place at `rh72a2` (pristine a14 state) for orchestrator removal/inspection. Old `rh72a` untouched. Nothing committed or pushed.
- Real-tree `git status --short` at the end shows only the pre-existing non-owned entries (`notes/decisions.md`, `subagent-model-scores.csv`, `triage/v-slip28-r2.report.md`, `triage/w-72a.brief.md`) plus the owned `rehearsal-7.2a/` directory; no build inputs were modified in the real tree.
