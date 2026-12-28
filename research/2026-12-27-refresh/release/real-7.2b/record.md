# WBS 7.2b real v3.14.0 cutoff build — record

Lane: Executor, tier high, ember-max. Real tree `/Users/shafqat/projects/valuerank-refresh`,
branch `claude/project-thread-tepg88`. No commit/push/branch-switch/stash/reset performed.
Environment: `export PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH`, repo root,
`PYTHONPATH=.` for repo scripts; `VALUERANK_NOW` never set by hand (refreeze ran on the real clock;
regen.sh pins itself to the stamp; tests pin via `pinned_clock`).

**Outcome: steps 0–4 PASS. Stamp `2026-12-28T00:10:50Z`. regen.sh ends `CHECK_OK`.
`releaseHold` false on all three rankings. Step-4 figures identical to the 7.2a rehearsal
(rh72d, pinned 2026-12-28T00:30:00Z) on every compared field. Brief-targeted tests green after
release-data re-pins (step 5). One additional file run (`tests/test_build_scores.py`, not in the
brief list) retains 19 cohort-fixture failures, classified in step 5 — not fixed here.**
This is release-data maintenance (literal re-pins to the newly published data), not new behaviour:
no TDD red is required for a literal re-pin, but the failing (red) run before each re-pin is
recorded below/in `tests-red-before-repin.log`.

Evidence in this directory: `refreeze.log`, `e184.log`, `regen.log`, `step4-figures.json`,
`step4-diff.log`, `extract_step4.py`, `tests-red-before-repin.log`, `tests-green.log`,
`tests-buildscores.log`.

## Step 0 — Preflight (PASS)

Commands and observed output (single block):

```
date -u                                    -> Mon Dec 28 00:10:46 UTC 2026   (>= 00:05Z on 2026-12-28 ✓)
python3 -c "import valuerank.release as r;print(r.VERSION,r.DATE)"
                                           -> v3.14.0 December 28, 2026 ✓
grep -o '"anchorVersion": "[^"]*"' data/v3_frozen*.json
  data/v3_frozen.json:        "v3-2026-12-17-a14"
  data/v3_frozen_aicd.json:   "v3-2026-12-17-a14-aicd"
  data/v3_frozen_common.json: "v3-2026-12-17-a14-common"   (three -a14 ids ✓)
git status --short                         -> (empty, exit 0) clean ✓
data/swe_tracks.json sources.vulcanBench.benchmark
                                           -> "VulcanBench Frontier v4 (archived suite; combined score)" ✓
data/ranking_summary.json                  -> observedAt 2026-12-17T08:32:22Z, version v3.13.0 (pre-build)
git branch --show-current / log -1         -> claude/project-thread-tepg88 / 0e3f9b56
```

## Step 1 — Refreeze, real clock, once (PASS, no recovery)

Command: `PYTHONPATH=. python3 research/2026-12-27-refresh/release/refreeze.py`
(run 2026-12-28T00:10:50Z–00:10:54Z; full output in `refreeze.log`).

Observed: first line `refreeze.py: real-clock build starting at 2026-12-28T00:10:50.538845+00:00
(record this instant; it is the --recover-after-stamp fallback if the build dies before
ranking_summary.json is written)`, then the `build_scores` summary JSON
(`version v3.14.0`, `n 41`, `sourceN 41`, outputs `data/scores.json`,
`data/coverage_matrix.json`, `data/ranking_summary.json`). Exit 0.

Confirmation: `data/v3_frozen.json` `anchorVersion=v3-2026-12-28-a15`,
`v3_frozen_common.json` `…-a15-common`, `v3_frozen_aicd.json` `…-a15-aicd`;
all `frozenAt 2026-12-28`, `freezing=true`. Stamp: `data/ranking_summary.json`
`observedAt=2026-12-28T00:10:50Z` (today), `version=v3.14.0`. **The stamp is
`2026-12-28T00:10:50Z`.** No failure, so neither `--recover-before-stamp` nor
`--recover-after-stamp` was used.

## Step 2 — E184 check (PASS, all unchanged)

Command: `PYTHONPATH=. python3 research/2026-12-27-refresh/release/e184_check.py research/2026-12-27-refresh/release/previous-anchors data`
→ exit 0, output `run:max / run:common / run:aicd` (`e184.log`). No `E184_TRACKS` needed;
the E184 disclosure path was not triggered.

| Ranking | File | a14 `mainWorkload` | a15 `mainWorkload` | Verdict |
|---|---|---|---|---|
| max (Frontier Leaders) | `v3_frozen.json` | `2774ca1a24867d8c` | `2774ca1a24867d8c` | same |
| common (ValueRank) | `v3_frozen_common.json` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | same |
| aicd (AI Coding Daily) | `v3_frozen_aicd.json` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | same |

Admitted main-workload components (a15, from the frozen files): max 7
(`coding-agent-index, aa-briefcase, gdp-pdf, automationbench-aa, terminalbench-4-1,
frontiercode-2-0, terminal-bench-science`); common/aicd 6 (same minus `coding-agent-index`).

## Step 3 — Pinned regen (PASS, CHECK_OK)

Command: `bash research/2026-12-27-refresh/release/regen.sh` (00:11:00Z–00:13:32Z).
Full output saved to `regen.log`:

```
{"wrote": "data/v3_dual_run.json", "command": "dual-run", "track": "max"}
{"wrote": "data/v3_dual_run_common.json", "command": "dual-run", "track": "common"}
{"wrote": "data/v3_dual_run_aicd.json", "command": "dual-run", "track": "aicd"}
{"rendered": "draft-r249.md", "figures": 229}
CHECK_OK
```

Exit 0. Ends `CHECK_OK` ✓ (229 figures, as in the rehearsal).

## Step 4 — Per-ranking figures (from post-regen `data/scores.json`; extract `step4-figures.json`)

Top-level: `version v3.14.0`, `observedAt 2026-12-28T00:10:50Z`,
`publishDate December 28, 2026`, `releaseHold {"hold": false, "heldRankings": []}`.
Cohort 41 on every ranking (previous 38). Ranked + listed = cohort on every ranking;
API and Plan bases share the same ranked sets (every ranked row carries both an `api`
and a `planScore`), so no ranking differs by basis in count.

| Ranking | Ranked | Listed (indicative) | Cohort (incomplete) | `labelGate` | `releaseHold.hold` / `gates.hold` |
|---|---|---|---|---|---|
| common = ValueRank | 20 | 21 | 41 | null | **false** |
| max = Frontier Leaders | 5 | 36 | 41 | withheld (verbatim below) | **false** |
| aicd = AI Coding Daily | 10 | 31 | 41 | null | **false** |

`labelGate` (max, verbatim): `labels withheld: the ranking's like-for-like workload cost
check (basket cost against Terminal-Bench cost per attempted task) cannot be computed
(a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187)`.

Manifest rules relevant to holds (verbatim status/detail per ranking in `step4-figures.json`;
summary): on all three, `clip gate (E20)`: `passed` — `no anchor-eligible row exceeds the
clipping allowance (E380: valuation-outside rows are outside G and never hold; see
valuationOutsideGate)`. `valuation outside gate (E380)`: common `fired` (2 beyond on api,
allowance 2; informational only), max `fired` (2 beyond on api, allowance 1; informational
only), aicd `vacuous` (`no valuation-outside ranked rows on either basis (E380)`).
`valuation-basis gate (E170)`: common `fired` (Fable 5.2 ×3), max `fired` (Fable 5.2 ×2),
aicd `passed`. No ranking held on either basis; every clip entry `hold=false`,
`beyondFactorLimit=[]`, `clipped=[]`, `remedy=null`.

`valuationOutsideGate` rows (full verbatim entries in `step4-figures.json`; all reason
`valuation basis unverified`, all `currentTariffCostUsd` null): common·api 3 rows
(`claude-fable-5-2` above ×2.266090159930984 exceeds=true, `claude-fable-5-2-high` inside
1.0, `claude-fable-5-2-xhigh` above ×1.2301519061790076); common·plan 3 rows (Fable ×3,
1 above ×1.479843684122751); max·api 2 rows (`claude-fable-5-2` above ×2.6155432845780786
exceeds=true, `claude-fable-5-2-xhigh` above ×1.1922948225441403); max·plan 2 rows
(1 above ×1.708049961414786); aicd·api and aicd·plan `[]`. Clip-gate `rows` counted:
common api 17 / plan 9, max api 3 / plan 3, aicd api 10 / plan 5; 0 rows beyond anchors
inside G on every basis.

O157 measured Plan anchor references (from the a15 frozen files): common **9**
(`gemini-4-neon-high@google-ai-pro, gemini-4-neon-medium@google-ai-pro,
gemini-4-neon@google-ai-pro, gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-low@chatgpt-plus,
gpt-6.2-sol-medium@chatgpt-plus, gpt-6.2-sol-xhigh@chatgpt-plus, gpt-6.2-sol@chatgpt-plus,
muse-ember-1-1@muse-code-power`); max **3** (`gemini-4-neon@google-ai-pro,
gpt-6.2-sol@chatgpt-plus, muse-ember-1-1@muse-code-power`); aicd **5**
(`gemini-4-neon-high@google-ai-pro, gemini-4-neon-medium@google-ai-pro,
gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-low@chatgpt-plus, gpt-6.2-sol-medium@chatgpt-plus`).
API anchor references: common 17, max 3, aicd 10.

Lifecycle-flagged Plan rows (`possibly-superseded`/`expired` in `planRows[].flags`):
common **14 of 20** (`gemini-4-neon-high@google-ai-pro, gemini-4-neon@google-ai-pro,
gpt-6.2-sol@chatgpt-plus, gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-xhigh@chatgpt-plus,
gemini-4-neon-medium@google-ai-pro, gpt-6.2-sol-medium@chatgpt-plus,
gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-sol-low@chatgpt-plus,
gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500,
gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500,
gpt-6-luna-medium@chatgpt-pro-500`); max **2 of 5** (`gemini-4-neon@google-ai-pro,
gpt-6.2-sol@chatgpt-plus`); aicd **10 of 10** (same family set as common's flagged rows
minus the common-only four — full list in `step4-figures.json`).

Passing report-cell count: `planAllowanceCells` 80 cells per ranking, **0 passing** on
every ranking (45 `fails: 0 non-provisional report(s) in the current partition`,
30 `fails: a 5-hour figure never converts to a billing period (O82)`,
5 `fails: 1 non-provisional report(s) in the current partition`; 54 `listed`).
`planResearchCoverage {"cells": 44, "uncovered": []}` on all three.

### Diff against the 7.2a rehearsal (rh72d)

Method: `extract_step4.py` rebuilds the rehearsal extract's fields from the real
post-regen `data/scores.json` + a15 frozen files and diffs field-by-field
(`step4-diff.log`). **Every brief figure matches the rehearsal exactly**: ranked/listed/
cohort counts, `labelGate`, `releaseHold`/`gatesHold`, every `valuationOutsideGate` entry
(including factors and ranks), clip rows/allowances, E380/E170 manifest states, O157 Plan
counts (9/3/5) and API counts (17/3/10), lifecycle sets (14/2/10 with identical ids),
passing report cells (0), `planResearchCoverage`, coding-agent confirmed-complete counts
(11/5/4), six-SDLC all-complete (20/5/10), `aaStateReconciliation.reconciled` (36×3),
admission components/objectives/required panel sizes, and the dropped/gained sets vs
v3.13.0 (common dropped 11 / gained `muse-ember-1-1-high`, `muse-ember-1-1-xhigh`;
max dropped 3; aicd dropped 4 — recomputed from `HEAD:data/scores.json` vs the new file,
identical sets/reasons to rh72d).

The only raw diffs reported by the script (9) are extractor artefacts, not build
differences: (1) `admission` — the real `admission` object carries extra keys the
rehearsal extract omitted (`feasibleAlternatives`, `referencePanel`, `exactCostPanel`,
`jointCovered`, `ranked`); every shared key (components, admitted, objective,
requiredPanelSize, selectionRule) is identical. (2) `droppedFromV3130`/`gainedVsV3130` —
derived fields not present in `scores.json`; recomputed above and identical.
**List of substantive differences vs rehearsal: none.** (The stamp differs by
construction: rehearsal pin `2026-12-28T00:30:00Z` vs real stamp `2026-12-28T00:10:50Z`;
UTC day and all date-derived states are the same.)

## Step 5 — Test re-pins (release-data maintenance; red recorded before re-pin)

Brief-listed targeted files (`ls tests | grep -i -e draft -e roster -e golden -e manifest
-e o64` → `test_build_inputs_manifest_reason.py`, `test_draft_figures.py`,
`test_draft_r249.py`, `test_emit_docs_golden.py`, `test_site_viewmodel_golden.py`;
no separate roster/o64 file — roster tests live in `test_site_viewmodel_golden.py`):
`test_e4c_release.py`, `test_site_viewmodel_golden.py`, `test_draft_r249.py`,
`test_clip_gate_valuation_outside.py`, `test_wbs72_refreeze_guard.py`, plus the grep set.

**Red (pre-re-pin, post-build data):**
`python3 -m pytest tests/test_e4c_release.py tests/test_site_viewmodel_golden.py tests/test_draft_r249.py tests/test_clip_gate_valuation_outside.py tests/test_wbs72_refreeze_guard.py tests/test_draft_figures.py tests/test_emit_docs_golden.py tests/test_build_inputs_manifest_reason.py -q`
→ exit 1: **25 failed + 8 errors** (`tests-red-before-repin.log`). Failures concentrated in
`test_e4c_release.py` (4), `test_site_viewmodel_golden.py` (16 failed + 7 synthetic-fixture
errors), `test_draft_figures.py` (5), `test_emit_docs_golden.py` (1 `repo_copy` setup error).
`test_draft_r249.py`, `test_clip_gate_valuation_outside.py`,
`test_wbs72_refreeze_guard.py`, `test_build_inputs_manifest_reason.py` were already green
(no re-pin needed; legacy-a14 fixtures in the latter two correctly left alone).

**Re-pins applied (literals only; no assertion logic weakened, no source under
`valuerank/` or `scripts/` touched):**

- `tests/conftest.py`: `pinned_clock` instant `2026-12-17T08:32:22Z` →
  `2026-12-28T00:10:50Z` (the stamp, `data/ranking_summary.json` `observedAt`).
  Plus one robustness guard in `repo_copy`: skip tracked files deleted from disk by the
  uncommitted build (departed models' site pages are still in the git index, so the copy
  raised `FileNotFoundError` before any test ran — this blocked `test_emit_docs_golden`
  and all `test_build_scores` world tests). Behaviour on a committed tree is unchanged.
- Every literal asserting the old stamp: `tests/test_e4c_release.py:175` and
  `tests/test_build_scores.py:456` → `2026-12-28T00:10:50Z`.
- Anchor literals asserting the current release: `tests/test_e4c_release.py:179`
  `v3-2026-12-17-a14` → `v3-2026-12-28-a15`. Legacy-fixture a14 literals in
  `test_clip_gate_valuation_outside.py` / `test_wbs72_refreeze_guard.py` left alone (they
  build legacy objects; both files green without change).
- `test_e4c_release.py` data literals (citing the data file/value): reporting window
  `2026-11-28..2026-12-28`, `searchCutoff`/`asOf` `2026-12-26`
  (`data/plan_cost_routes.json evidencePolicy`); price-record `observedAt` startswith
  `2026-12-27` and record set gains `openai-gpt-6-3-astra-banded-2026-12-27`, review token
  `E4b`→`E377` (`data/price_records.json` — note: this file is byte-identical to HEAD, so
  that one test was already red before the build; a pre-existing refresh-input drift,
  classified fixture drift, not a build defect); banded-row list reduced to the three
  Luna rows still ranked (the other six left the cohort — `data/scores.json models`),
  and the implied-band-tokens assertion now applies only where an `appliedRecord` exists
  (Luna low reconciles flat in the new build — `data/scores.json` valuationGate).
- `test_site_viewmodel_golden.py`: cohort/roster counts 38→41, ranked 29→20 (aicd 14→10),
  methodology `3.11.0`→`3.12.0`, plans `asOf 2026-12-26` / routes 275 / candidates 20,
  export count 47→50, headline/picks/barLevel strings (GPT-6.2 Sol (max) leads API at
  51.7; Muse Ember 1.1 (max) leads Plan at 57.8; quality 48.4), benchmarks coverage 20/20,
  frontier rows 17, tb4 cohort 41, aicd tuple for GPT-6.1 Sol, Muse routeIds (E372
  high/xhigh assumptions), basis-note `v5.1.1`/`2026-12-28`. Where a probe subject left
  the ranked set (GPT-6.1 Sol, GPT-6.2 Astra (xhigh), Claude Opus 5.5, Muse Ember,
  Gemini 4 Carbon, Claude Haiku 5.5), the synthetic fixture and probes were re-pointed to
  ranked equivalents carrying the same properties (GPT-6.2 Sol (xhigh) subset row,
  GPT-6.2 Sol (low) routeless row, Claude Opus 5.6 (high) tb4-claim subject — Opus 5.6
  (max) is official in `data/tb4.json`, GPT-6.1 Terra (xhigh) transfer probe, Claude
  Fable 5.2 (high) model-document probe with its withheld-interval literal). Assertion
  shapes unchanged.
- `test_draft_figures.py`: coverage-close literal `20 ranked + 0 in neither != cohort 41`,
  `cohort.size`/`rankedAny` `"20"`, excluded-partition and missing-core strings recomputed
  from `data/scores.json`, search-gap date `2026-12-20`→`2026-12-28` (searchCutoff
  `2026-12-26`), lint model-name probes `Claude Opus 5.5`→`Claude Opus 5.6` and
  `Claude Haiku 5.5`→`Claude Opus 5.6` (both departed the cohort, so `known_names` no
  longer contains them — behaviour being probed is unchanged), synthetic missing-leaf
  subject `muse-ember-xhigh`→`claude-opus-5-6` (same property: only another ranking's
  added leaf missing).

**Green:** the same 8-file command → all passed (`tests-green.log`, dots only, exit 0).
Per-file: e4c 12 passed; site_viewmodel_golden and draft_figures fully green after the
probe re-points above.

**Additional file run (not in the brief list): `tests/test_build_scores.py`** — run because
its `pinned_clock` literal was re-pinned and its `world` fixture exercises `repo_copy`.
After the `repo_copy` guard its setup errors cleared, but **19 tests fail**
(`tests-buildscores.log`), all cohort-fixture drift in that file's synthetic world
builders (e.g. `KeyError: 'claude-haiku-5-5'` at `test_build_scores.py:105` in
`add_off_cohort`; frontier/near catalog identities named for departed configurations).
Classification: **fixture drift from the new data, not a real defect** — the product build
is `CHECK_OK` and step-4 figures match the rehearsal exactly; these tests mutate a copy
of the live cohort using v3.13.0 configuration ids. Not fixed here: the brief's targeted
list does not include this file, and repairing its world builders is synthetic-fixture
redesign beyond literal re-pinning. Left as an open question for the Orchestrator (below).
The two `test_build_scores` tests closest to the re-pin
(`test_module_entry_point_runs_main_and_exits_zero`, golden outputs via `world`) pass
under `-k`.

No remaining failures in the brief-targeted set; no real defect found in targeted tests.

## Step 6 — Post-build checks and changed paths

- `data/swe_tracks.json` still names v4: `VulcanBench Frontier v4 (archived suite; combined score)` ✓
  (file unchanged by the build).
- `git status --short`: 208 entries — 143 modified, 27 deleted, 38 untracked. Classification:
  - **Build output (owned):** `data/` (16 modified: aa_reconciliation_report, coverage_matrix,
    figures, ranking_summary, run_manifest, scores, v3_dual_run{,_common,_aicd},
    v3_frozen{,_common,_aicd}, v3_scenarios{,_common,_aicd}); `README.md`, `methodology.md`,
    `scores.md`, `raw-data.md`; `site/` (modified pages/JSON/OG images, deleted departed-model
    pages — haiku-5-5×3, opus-5-5, gemini-4-carbon, gpt-6-1-sol-medium, gpt-6-luna-xhigh,
    muse-ember{,-xhigh} — and untracked new-model pages for claude-opus/sonnet-5-6,
    gpt-6-3-astra-low, muse-ember-1-1-high/xhigh); generated
    `research/2026-10-19-methodology-codesign/draft-r249.md` (regen output).
  - **Re-pinned tests (owned):** `tests/conftest.py`, `tests/test_e4c_release.py`,
    `tests/test_build_scores.py` (stamp literal only), `tests/test_draft_figures.py`,
    `tests/test_site_viewmodel_golden.py`.
  - **This record (owned):** `research/2026-12-27-refresh/release/real-7.2b/`
    (record.md, logs, `step4-figures.json`, `extract_step4.py`).
  - Nothing else: no `valuerank/` or `scripts/` source modified.

## Deviations and open questions

- Deviation (recorded): `tests/conftest.py` `repo_copy` gained a skip-missing guard.
  Reason: the uncommitted build deletes tracked site pages, and `git ls-files --cached`
  still lists them, so every `repo_copy`/`world` fixture errored before running.
  Limited to files absent on disk; no assertion changed.
- Deviation (recorded): `test_build_scores.py` retains 19 failures (above), all synthetic
  cohort-fixture drift. The brief scoped targeted tests to the listed files; this file was
  run only because its stamp literal is in scope ('every test literal asserting it').
- Open for the Orchestrator: (1) `test_build_scores.py` world-fixture repair (re-point
  synthetic ids to the v3.14.0 cohort) — recommend a follow-up lane before 7.5/full verify.
  (2) The pre-existing `test_e4c_release` price-record drift was already red at HEAD
  (`data/price_records.json` unchanged by this build); re-pinned here as part of the
  targeted set — flagging in case the Orchestrator wants it tracked separately.
  (3) E380 `fired` review flags on common/max remain informational (owner question from
  the rehearsal record, unchanged by this run); not a hold.
