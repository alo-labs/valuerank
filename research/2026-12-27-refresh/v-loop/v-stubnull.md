# Verification: VERIFY-STUBNULL-2026-12-28

Worktree `valuerank-refresh`, branch `claude/project-thread-tepg88`, HEAD `f86cdca24300cd054146efda3d0befa8df3b86fa`. Fix uncommitted (9 modified files, all read myself; Executor report at `x-stubnull.report.md` treated as claims). All `/tmp` clones removed; working tree status unchanged after my runs.

## Per-check results

**1. Code — PASS.** `git diff -- valuerank/value_v3.py` is exactly one behavioural line plus comment at the `row_components` call (now :1234–1237):
```python
+        # E370: a carried stub takes no AA-sourced cost, the Coding Agent Index included, so it gets no agent record.
         components, reconciliation = row_components(
             page,
-            agent_records.get(agent_labels[model_id]),
+            None if model_id in carried_ids else agent_records.get(agent_labels[model_id]),
```
`carried_ids` is the existing set built at :1222 from snapshot pages with `carried: true`. `git diff --stat` for the file: `3 +-`. Nothing else behavioural in the file.

**2. Tests real, RED proven, nothing weakened — PASS.**
- `test_assemble_carried_stub_takes_no_coding_agent_index_cost` calls real `value_v3.assemble()` with two full ranked pages (so `coding-agent-index` is admitted — asserted), a carried stub page via `stub_page("gpt-6.1-sol")`, and its exact CAI record (`Codex - GPT-6.1 Sol (Max)`, manifest `exact`); asserts `components == {}`, `cost.costUsd/workload is None`, `plan.costUsd is None`, and the same via `listed_indicative`.
- `test_committed_outputs_give_the_five_carried_stubs_no_cost_in_any_ranking` checks all five ids in `v3`/`v3Tracks.max`/`v3Tracks.aicd` `listedIndicative` (`api.costUsd`, `plan.costUsd`, `workload` all `None`) and `coverage.costAvailable is False` in `models`+`planModels` of all three `site/data/rankings*.json` files.
- RED (my run, /tmp clone at f86cdca2 + only the new test file): **2 failed**, both behavioural non-null cost, not import/syntax (tests collected and executed `assemble`):
  - `AssertionError: assert 'coding-agent-index' not in {'coding-agent-index': {'costUsd': 483.0, ... 'configuration': 'Codex - GPT-6.1 Sol (Max)'}}`
  - `AssertionError: ('max', 'gpt-6.2-astra-xhigh', {'costUsd': 1029.727369450114, 'costScore': None, 'value': None}) — assert 1029.727369450114 is None`
- `git diff -- tests/`: only `tests/test_carried_stubs.py`, **129 insertions, 0 deletions** (3 added imports + 2 tests). No assertion weakened/skipped/deleted; no `skip`/`xfail` added.

**3. Data scope — PASS (coordinator's condition holds exactly).** My own `python3 -I` recursive diff of `git show HEAD:data/scores.json` vs working tree: **exactly 15 diffs**, all in `v3Tracks.max/listedIndicative[24..28]` (gpt-6.1-sol, gpt-6.2-astra-high, gpt-6.2-astra, -medium, -xhigh): `workload f3102c4ac64a6a36→null`, `api.costUsd →null` (485.12/763.72/1647.65/387.12/1029.73), `plan.costUsd →null` (45.04/70.90/152.96/35.94/95.59). `v3`: 0 diffs. `v3Tracks.aicd`: 0 diffs. Rest of file: 0 diffs. Explicitly identical in all tracks: `rows` (20/5/10), `planRows` (20/5/10), `labelGate`, `admission`, `workloads`, `mainWorkload`, `gates`, `incompleteEvidence`, `diagnostics`, `intervals`, `anchorVersion/Policy`; `releaseHold {'hold': False, 'heldRankings': []}` unchanged. No other value moved; no hash other than the workload field changed.
- `site/data/rankings.json` / `rankings-aicd.json`: 0 diffs. `rankings-max.json`: exactly **10 diffs**, `coverage.costAvailable True→False` at `models[18,22,23,24,25]` + `planModels[18,22,23,24,25]` — slugs verified as the five stubs.
- `site/index.html` and `site/rankings/frontier-leaders/index.html`: 1-line diffs each, **only** the embedded copy of those flips — proven byte-exactly: restoring the 10 flipped `"costAvailable": true` tokens in the new HTML reproduces `HEAD` byte-for-byte (`restored==old True` for both files).
- `scores.md`: only lines 156–160, cost cells `$485.12/$45.04 … → —/—` (5 lines).

**4. Re-pins — PASS, none needed.** No golden/pin/test file changed besides the two new tests (`git diff --name-only` has no golden file). The 426-test light suite (check 6), including `test_site_viewmodel_golden.py` and `test_site_viewmodel_pages.py`, passes on the corrected data, so existing pins derive from the nulled data and follow it. Nothing was re-pinned by hand.

**5. Regen reproducibility — PASS.** In a fresh `/tmp` clone at f86cdca2 with `git diff | git apply` of the working tree (no untracked files needed), `PATH=<real>/.venv/bin:$PATH bash research/2026-12-27-refresh/release/regen.sh` exited 0 ending `{"rendered": "draft-r249.md", "figures": 230} CHECK_OK`. Post-regen `git diff` in the clone is byte-identical to the pre-regen applied diff (`cmp` identical), and every key output is byte-identical to the real working tree: `data/scores.json`, `scores.md`, all three `rankings*.json`, both HTML files, `value_v3.py`, tests, decision-list. Standalone `python3 -m valuerank.draft_figures check` exited 0.

**6. Light tests (real worktree, read-only) — PASS.** Exact suite named in the brief: **426 passed, 1 warning in 17.51s** (`test_module_entry_point` RuntimeWarning, pre-existing class).

**7. Low fix (revert-order sentence) — PASS, reproduced.** In a /tmp clone at f86cdca2: `git revert --no-commit 33441daa` alone → exit 1, `CONFLICT (content): valuerank/value_v3.py`, status `UU valuerank/value_v3.py`. Sequential `7523d824 → cc3fb87b → 33441daa` → all clean (no UU/AA/UD). Next `d5178b1b` → exit 1, conflicts in `valuerank/site/changelog.py`, `draft-r249.src.md`, `subagent-model-scores.csv`, add/add `rehearsal-7.2a/record.md`, modify/delete `decisions.md`. This matches the appended sentence in `decision-list-draft.md` (“33441daa conflicts when reverted alone … reverts cleanly only after 7523d824 and cc3fb87b, in reverse-chronological order; the set revert then stops at d5178b1b”).

**8. E370 text now true in all three rankings — PASS.** Texts read directly: PLAN.md:99 (“listed with **no AA-sourced leaf or cost**”), PLAN.md:196 (“a carried id publishes no AA-sourced leaf, no cost…”), `valuerank/site/changelog.py:53` v3.14.0 entry (“listed with no AA-sourced leaf or cost”), decision-list-draft.md:14 (“listed once with no AA sourced leaf or cost”). Published data: for all five stubs in all three tracks, `listedIndicative` has `workload=None`, `api/plan.costUsd/costScore/value=None`; in all three rankings files (both `models` and `planModels`) `cost.costAvailable=False`, `cost.apiUsd=planUsd=workload=None`.

## Objections

1. **Low (record accuracy / bundling):** the working tree also carries `subagent-model-scores.csv` (+7 appended rows, not the `+6` in the Executor report) and six untracked `v-loop/*.md` files. These are pre-existing (triaged for commit separately in t-val-r3 #2), are not produced by regen, and are not part of the stub-null fix — check 3's scope above is about `scores.json`/rankings/scores.md/HTML. The coordinator should commit them deliberately, not silently with this fix. Does not affect the fix's correctness.
2. **Low (editorial):** the 2026-12-28 03:55Z bullet in `decision-list-draft.md` still contains the original unqualified “7523d824, cc3fb87b and 33441daa revert cleanly” clause, now qualified only by the appended sentence. The bullet as a whole is true (check 7), but amending the clause itself would be cleaner.
3. **Low (residual coverage, Info-level):** the guard nulls only the agent record passed to `row_components`; chart components are still passed for carried ids. This matches the Triager's accepted scope (“chart rows have no stub labels today; leave them…”), and today's stubs provably have none (regen → null), but the new assemble test gives the stub `None` chart labels, so a future chart label on a carried id could reintroduce a subset cost undetected. Suggested follow-up: assert carried ids have no chart labels, or extend the guard.

No objection affects the Medium fix itself. The five E370 stubs publish no cost in any ranking, the change is the minimal guard plus its regen, RED/GREEN and scope are proven independently, and regen is byte-reproducible.

**Fix verified: YES**

<!-- tool calls: {"bash": 25} -->
