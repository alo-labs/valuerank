## Result

E370 Medium fixed test-first; Low record corrected from my own revert trial. Not committed/pushed; `refreeze.py` not run; `data/aa/`, frozen anchors and gate state untouched. Pre-existing uncommitted changes preserved (`subagent-model-scores.csv` +6, untracked `research/2026-12-27-refresh/v-loop/*.md`).

### 1. RED (behavioural, recorded)

Added to `tests/test_carried_stubs.py`:
- `test_assemble_carried_stub_takes_no_coding_agent_index_cost` — real `value_v3.assemble()` (:1222–1237) with two full ranked pages (so `coding-agent-index` is admitted), a carried stub page (`stub_page("gpt-6.1-sol")`), its exact CAI record (`Codex - GPT-6.1 Sol (Max)`, manifest `exact`), and a plan route.
- `test_committed_outputs_give_the_five_carried_stubs_no_cost_in_any_ranking` — loads committed `data/scores.json` + `site/data/rankings*.json`; for each of the five ids asserts `api.costUsd`, `plan.costUsd`, `workload` are `None` in `v3`/`v3Tracks.max`/`v3Tracks.aicd` `listedIndicative`, and `coverage.costAvailable is False` in `models`/`planModels` of all three rankings files.

```bash
.venv/bin/python -m pytest tests/test_carried_stubs.py::test_assemble_carried_stub_takes_no_coding_agent_index_cost \
  tests/test_carried_stubs.py::test_committed_outputs_give_the_five_carried_stubs_no_cost_in_any_ranking \
  -q -o addopts="" -p no:cacheprovider
# 2 failed
AssertionError: assert 'coding-agent-index' not in {'coding-agent-index': {'costUsd': 483.0, ... 'configuration': 'Codex - GPT-6.1 Sol (Max)'}}
AssertionError: ('max', 'gpt-6.2-astra-xhigh', {'costUsd': 1029.727369450114, 'costScore': None, 'value': None}) — assert ... is None
```

### 2. GREEN — minimal change (`valuerank/value_v3.py:1234`)

```python
# E370: a carried stub takes no AA-sourced cost, the Coding Agent Index included, so it gets no agent record.
None if model_id in carried_ids else agent_records.get(agent_labels[model_id]),
```
No other special-casing needed. Assembly test: `1 passed`; committed-outputs test stayed red until regen (expected), now green (`14 passed` for the file).

### 3. Regen

```bash
PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH bash research/2026-12-27-refresh/release/regen.sh
# dual-run max/common/aicd; scenarios; build_scores; aa_reconciliation; build:docs; generate:og
# {"rendered": "draft-r249.md", "figures": 230}  CHECK_OK   (exit 0)
PATH=.venv/bin:$PATH python3 -m valuerank.draft_figures check   # exit 0
cmp research/2026-10-19-methodology-codesign/draft-r249.md research/2026-10-19-methodology-codesign/perplexity/draft-r249.md  # identical, no re-render needed
```

### 4. Scope proof (`python3 -I`, HEAD vs new `data/scores.json`)

- `v3` (common): **0 diffs**; `v3Tracks.aicd`: **0 diffs**; top-level rest: **0 diffs**.
- `v3Tracks.max`: **exactly 15 diffs** — `listedIndicative[24..28]` (the five stubs) `workload f3102c4ac64a6a36→null`, `api.costUsd 485.12/763.72/1647.65/387.12/1029.73→null`, `plan.costUsd 45.04/70.90/152.96/35.94/95.59→null`.
- Ranked rows/planRows identical (20/5/10), `workloads`, `admission`, `gates`, `labelGate`, `incompleteEvidence`, `mainWorkload` identical in all tracks; `releaseHold {hold:False}` unchanged. No anchor/label/rank moves.
- `site/data/rankings.json` / `rankings-aicd.json`: 0 diffs; `rankings-max.json`: 10 flips (`costAvailable true→false`, 5 stubs × `models`+`planModels`).

`git diff --stat` (incl. pre-existing CSV row):
```
data/scores.json | 30 +++----                      # only the 15 max listedIndicative fields above
research/.../release/decision-list-draft.md | 2 +- # Low line (below)
scores.md | 10 +--                                  # lines 156-160: $485.12… → —
site/data/rankings-max.json | 20 ++--               # 10 costAvailable flips
site/index.html | 2 +-                              # embedded copy of the same flips (derived text)
site/rankings/frontier-leaders/index.html | 2 +-    # embedded copy of the same flips
subagent-model-scores.csv | 6 +                     # PRE-EXISTING, untouched by me/regen
tests/test_carried_stubs.py | 129 ++++              # the two RED tests
valuerank/value_v3.py | 3 +-                        # the E370 guard + comment
```
No golden re-pin was needed or made: existing tests derive `costAvailable` from `api.costUsd`, so they follow the corrected data; nothing was weakened/skipped/deleted.

### 5. Light tests

```bash
.venv/bin/python -m pytest tests/test_carried_stubs.py tests/test_leaf_enumerations.py tests/test_site_viewmodel_units.py \
 tests/test_emit_docs_units.py tests/test_draft_r249.py tests/test_draft_figures.py tests/test_value_v3.py \
 tests/test_emit_docs_inclusion.py tests/test_emit_docs_wording_2026_12_27.py tests/test_site_viewmodel_pages.py \
 tests/test_wbs6_docs_2026_12_27.py tests/test_site_viewmodel_golden.py tests/test_site_viewmodel_edges.py \
 -q -o addopts="" -p no:cacheprovider
# 426 passed, 1 warning in 17.64s
```

### 6. Low fix (verified myself)

`git worktree add` was refused here (`Operation not permitted` creating `.git/worktrees/…`), so I used an equivalent throwaway `git clone --shared` detached at `f86cdca2` in `/tmp`, removed afterwards (main tree untouched, verified). Observed: `33441daa` alone → `CONFLICT in valuerank/value_v3.py`; after `7523d824`, `cc3fb87b` (committed reverts) `33441daa` reverts clean; next `d5178b1b` conflicts (`valuerank/site/changelog.py`, `draft-r249.src.md`, `subagent-model-scores.csv`, `rehearsal-7.2a/record.md` add/add, `decisions.md` modify/delete). Appended to the 2026-12-28 03:55Z bullet in `decision-list-draft.md` (history kept): *“Re-checked at f86cdca2: 33441daa conflicts when reverted alone (valuerank/value_v3.py) and reverts cleanly only after 7523d824 and cc3fb87b, in reverse-chronological order; the set revert then stops at d5178b1b.”*

**Open questions:** none for this fix. (Final-head cloud verify remains owed on the new head, per triage — outside this brief.)

<!-- tool calls: {"ctx_ls": 1, "bash": 61, "ctx_read": 14, "edit": 3} -->
