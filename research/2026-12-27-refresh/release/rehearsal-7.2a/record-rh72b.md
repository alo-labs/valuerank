# WBS 7.2a pinned rehearsal — record (re-run rh72b, source 2533d740)

Pin: `2026-12-28T00:30:00Z` (UTC day 2026-12-28 = `valuerank.release.DATE` "December 28, 2026").
Scratch: `/private/tmp/claude-501/s/456862339440/scratchpad/rh72b` (new; old `rh72a`/`rh72a2` ignored, not deleted).
Source commit: `2533d74001e578dce2d49bc66c6d459c3d2b2cf7` (pushed; `basket.page_evaluations` read-time derivation). Previous stopped run: `record-w72a2-stopped.md` (not edited).
Python: real-tree venv via `PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH` (`python3` = 3.13.12).
Evidence extracts in this directory: `step2-3-frozen.json`, `step5-figures.json`. Scratch logs beside the tree: `rh72b-refreeze-step2.log`, `rh72b-regen-step4.log`.

**Outcome: steps 2–3 PASS; step 4 FAILS at `build:docs` (site build `KeyError: 'claude-opus-5-5'`). No `CHECK_OK`.** Per brief, recorded verbatim, no code patched. Steps 5–8 were then completed read-only from the rebuilt `data/scores.json` (written by refreeze + dual runs + scenarios + `build_scores` + `aa_reconciliation`, all of which completed before the failure) as the override requires; they are labelled as read-only extracts, not a completed regen. The rehearsal therefore does **not** clear 7.2b: `releaseHold.hold` is **true** on common and max (see step 5), and the site build cannot complete until the worked-example slug is updated by its owning lane.

## Step 1 — scratch tree

Commands (override fallback; `git worktree add` refused):

```
mkdir -p /private/tmp/claude-501/s/456862339440/scratchpad/rh72b
git -C /Users/shafqat/projects/valuerank-refresh archive 2533d740 | tar -x -C <scratch>
cp /Users/shafqat/projects/valuerank-refresh/data/tb4-scrape.json <scratch>/data/tb4-scrape.json
cp -Rc /Users/shafqat/projects/valuerank-refresh/node_modules <scratch>/node_modules
```

Observed: `ARCHIVE_OK`, `tb4_copied`, `node_modules_copied`. Note: the real tree's `node_modules` is itself a symlink to `/Users/shafqat/projects/valuerank/node_modules`, so `cp -Rc` first reproduced that symlink; it was replaced with a dereferenced copy (`mkdir` + `cp -R node_modules/.`, 22M; only the two internal `.bin` relative links remain, pointing inside the copy). No other symlinks.

Real-tree `git status --short` before extraction (orchestrator renames + untracked briefs only, none are build inputs):

```
R  research/2026-12-27-refresh/release/rehearsal-7.2a/record.md -> research/2026-12-27-refresh/release/rehearsal-7.2a/record-w72a2-stopped.md
R  research/2026-12-27-refresh/release/rehearsal-7.2a/step2-failure-state.json -> research/2026-12-27-refresh/release/rehearsal-7.2a/w72a2-step2-failure-state.json
?? research/2026-12-27-refresh/triage/v-fp.brief.md
?? research/2026-12-27-refresh/triage/w-72b.brief.md
```

Pre-run diff check (`diff -rq`, scratch vs real): `data/` identical (exit 0, after the `tb4-scrape.json` copy); `valuerank/` identical except real-tree `__pycache__`; `release/` identical except the four rehearsal-7.2a rename entries above (real tree holds the renamed stopped files; the archive holds the pre-rename names from 2533d740).

Pristine scratch state before step 2: all three `data/v3_frozen*.json` carry `-a14` (`mainWorkload` is a plain string hash: max `2774ca1a24867d8c`, common and aicd `9c122a3ecb672aae`), and `data/ranking_summary.json` `observedAt` is `2026-12-17T08:32:22Z`, `version` `v3.13.0`. Scratch has no `.git` (archive), so step 8 uses `diff -rq` per the override.

## Step 2 — refreeze (PASS)

Command:

```
cd <scratch> && export PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH
PYTHONPATH=. python3 research/2026-12-27-refresh/release/refreeze.py --rehearsal --pin 2026-12-28T00:30:00Z
```

Exit code: `0`. First line: `refreeze.py: rehearsal in /private/tmp/claude-501/s/456862339440/scratchpad/rh72b pinned to 2026-12-28T00:30:00Z (outputs discarded)`, followed by the `build_scores` summary JSON (`version v3.14.0`, `n 41`, top five headed Gemini 4 Neon (high) 70.0). Full log: `rh72b-refreeze-step2.log` beside the scratch tree.

Confirmation: `v3_frozen.json` `anchorVersion=v3-2026-12-28-a15`, `v3_frozen_common.json` `…-a15-common`, `v3_frozen_aicd.json` `…-a15-aicd` (all `-a15`, `frozenAt 2026-12-28`); `data/ranking_summary.json` `observedAt=2026-12-28T00:30:00Z` (the pin), `version=v3.14.0`. The O157 failure of the stopped run does not recur: measured Plan anchor references are common 9, max 3, aicd 5 (step 3 table / `step2-3-frozen.json`).

## Step 3 — E184 check (PASS, no skip)

Command: `PYTHONPATH=. python3 research/2026-12-27-refresh/release/e184_check.py research/2026-12-27-refresh/release/previous-anchors data` → exit `0`, output:

```
run:max
run:common
run:aicd
```

Per-ranking `mainWorkload` after refreeze vs a14, and the admitted components making up the new main workload (from the frozen files; hashes unchanged, so no `E184_TRACKS` listing and no ranking is skipped):

| Ranking | File | a14 hash | a15 hash (observed) | Verdict | Admitted main-workload components (a15) |
|---|---|---|---|---|---|
| max (Frontier Leaders) | `v3_frozen.json` | `2774ca1a24867d8c` | `2774ca1a24867d8c` | same | `coding-agent-index, aa-briefcase, gdp-pdf, automationbench-aa, terminalbench-4-1, frontiercode-2-0, terminal-bench-science` (7) |
| common (ValueRank) | `v3_frozen_common.json` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | same | `aa-briefcase, gdp-pdf, automationbench-aa, terminalbench-4-1, frontiercode-2-0, terminal-bench-science` (6) |
| aicd (AI Coding Daily) | `v3_frozen_aicd.json` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | same | `aa-briefcase, gdp-pdf, automationbench-aa, terminalbench-4-1, frontiercode-2-0, terminal-bench-science` (6) |

Measured Plan anchor references on each main workload (`plan_measured`, frozen `plan` anchors): common 9 (`gemini-4-neon-high@google-ai-pro`, `gemini-4-neon-medium@google-ai-pro`, `gemini-4-neon@google-ai-pro`, `gpt-6.2-sol@chatgpt-plus`, `gpt-6.2-sol-high@chatgpt-plus`, `gpt-6.2-sol-low@chatgpt-plus`, `gpt-6.2-sol-medium@chatgpt-plus`, `gpt-6.2-sol-xhigh@chatgpt-plus`, `muse-ember-1-1@muse-code-power`); max 3 (`gemini-4-neon@google-ai-pro`, `gpt-6.2-sol@chatgpt-plus`, `muse-ember-1-1@muse-code-power`); aicd 5 (`gemini-4-neon-high@google-ai-pro`, `gemini-4-neon-medium@google-ai-pro`, `gpt-6.2-sol-high@chatgpt-plus`, `gpt-6.2-sol-low@chatgpt-plus`, `gpt-6.2-sol-medium@chatgpt-plus`). API anchor references: common 17, max 3, aicd 10. (The stopped run's `4f53cda18c2baa0c` was the empty-list hash and is not used.)

## Step 4 — pinned regen (FAIL at `build:docs`; verbatim)

Command: `bash research/2026-12-27-refresh/release/regen.sh` (no `E184_TRACKS`; venv `PATH` as above). Exit code: `1`. Full output (19 lines) is the whole log:

```
{"wrote": "data/v3_dual_run.json", "command": "dual-run", "track": "max"}
{"wrote": "data/v3_dual_run_common.json", "command": "dual-run", "track": "common"}
{"wrote": "data/v3_dual_run_aicd.json", "command": "dual-run", "track": "aicd"}
Traceback (most recent call last):
  File "<frozen runpy>", line 198, in _run_module_as_main
  File "<frozen runpy>", line 88, in _run_code
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72b/valuerank/site/build.py", line 332, in <module>
    raise SystemExit(main())
                     ~~~~^^
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72b/valuerank/site/build.py", line 309, in main
    for path, template, page in pages(bundle):
                                ~~~~~^^^^^^^^
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72b/valuerank/site/build.py", line 241, in pages
    ("/plans/", "plans.html", viewmodel.plans_page(bundle), "plans",
                              ~~~~~~~~~~~~~~~~~~~~^^^^^^^^
  File "/private/tmp/claude-501/s/456862339440/scratchpad/rh72b/valuerank/site/viewmodel.py", line 1172, in plans_page
    entry = by_slug[slug]
            ~~~~~~~^^^^^^
KeyError: 'claude-opus-5-5'
```

What completed before the failure (regen.sh order): all three dual runs, `value_v3 scenarios`, `build_scores`, `aa_reconciliation`, and the first half of `build:docs` (`emit_docs`: README/methodology/scores/raw-data + `data/figures.json` were rewritten — see step 8). What did **not** run: `site.build` (stopped above), `draft_figures manifest` (second half of `build:docs` beyond emit), `generate:og`, `draft_figures render` + `check` inside regen.sh. No `CHECK_OK` was printed. `data/draft-r249.md` did not exist in the scratch tree at HEAD (it is generated); a read-only `draft_figures render` was run afterwards for step 6 (exit 0, `{"rendered": "draft-r249.md", "figures": 229}`), leaving `data/figures.json` stale and `check` failing on the pre-existing line-55 lint (step 6).

Cause (read-only): `valuerank/site/viewmodel.py:860` hardcodes the plans-page worked example as `["claude-opus-5-5", "gpt-6-1-sol"]`, and `plans_page` (`:1171-1172`) looks each slug up in the ValueRank ranking models. `claude-opus-5-5` left the cohort at the 2026-12-27 re-capture (the 41-configuration roster has no `claude-opus-5-5` row; it was ranked in v3.13.0), so the lookup raises `KeyError`. This is the same class of stale hardcode the FP report flagged (`test_value_v3.py::test_the_manifest_registers_every_aa_row_and_matches_the_grammar`, `claude-opus-5-5` manifest entry). Fix belongs to the site/viewmodel owner (choose a worked-example slug present in the new ranking, e.g. a ranked reports-grade row); not patched here per stop-on-failure. It will hit the real 7.2b run identically until fixed.

## Step 5 — per-ranking figures (read-only extract from rebuilt `data/scores.json`)

Source: scratch `data/scores.json` after refreeze + scenarios + `build_scores` (the completed part of step 4). Full extract: `step5-figures.json`. Previous-release comparison: `git show 4fc3c470:data/scores.json` (v3.13.0 outputs).

Top-level: `version v3.14.0`, `observedAt 2026-12-28T00:30:00Z`, `publishDate December 28, 2026`; `releaseHold: {"hold": true, "heldRankings": ["common", "max"]}` — **the brief's requirement that `releaseHold.hold` be false on all three FAILS** (reasons verbatim below). Cohort: 41 configurations (previous 38).

### Summary table

| Ranking | Ranked | Listed (indicative) | Cohort (incomplete) | `labelGate` | `releaseHold` |
|---|---|---|---|---|---|
| common = ValueRank | 20 | 21 | 41 (`rankingCoverage`: ranked 20/41, previous 29/38) | null (none withheld) | **held** (`gates.hold=true`, API clip) |
| max = Frontier Leaders | 5 | 36 | 41 (ranked 5/41, previous 8/38) | withheld (O187, verbatim below) | **held** (`gates.hold=true`, API clip) |
| aicd = AI Coding Daily | 10 | 31 | 41 (ranked 10/41, previous 14/38) | null | false (`gates.hold=false`) |

`listedIndicative` counts are the `listedIndicative` arrays; ranked + listed = cohort on common (20+21) and max (5+36) and aicd (10+31). API and Plan bases share the same ranked sets (rows carry both `api.value` and `planScore.value`); no ranking differs by basis in count. Per-row API/Plan values are in the scratch `data/scores.json` (not copied; ranked ids in `step5-figures.json`).

### Hold reasons (verbatim)

- common, API clip gate: `{"workload": "9c122a3ecb672aae", "basis": "api", "rows": 20, "clipped": ["claude-fable-5-2", "claude-fable-5-2-xhigh"], "allowance": 2.0, "beyondFactorLimit": ["claude-fable-5-2"], "hold": true, "remedy": "O12 versioned re-freeze of the anchors with a dual run (O120)"}`. Plan clip: `hold=false` (9 measured rows, none clipped; 11 assumed rows `outsideGate`).
- max, API clip gate: `{"workload": "2774ca1a24867d8c", "basis": "api", "rows": 5, "clipped": ["claude-fable-5-2", "claude-fable-5-2-xhigh"], "allowance": 1.0, "beyondFactorLimit": ["claude-fable-5-2"], "hold": true, "remedy": "O12 versioned re-freeze of the anchors with a dual run (O120)"}`. Plan clip: `hold=false` (3 measured rows; 2 assumed `outsideGate`).
- aicd: both bases `hold=false`, clipped `[]`.

So the release is held by the API clip gate on common and max (Claude Fable 5.2 clipped beyond the factor limit), not by the Plan basis. This needs an orchestrator/owner decision (the O12 remedy text is what the build prints); it is not waived here.

### `labelGate` (max, verbatim)

`labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187)` — because max ranks only 5 (< 8). common and aicd: `labelGate` is `null`.

### O157 measured Plan anchor reference counts

common **9**, max **3**, aicd **5** (lists in step 3). All ≥ 2 (`MIN_ANCHOR_REFERENCES`), hence the freeze passed.

### Lifecycle-flagged Plan rows (`possibly-superseded`/`expired`, manifest rule text counts)

- common: **14 of 20** plan rows — `gemini-4-neon-high@google-ai-pro, gemini-4-neon-medium@google-ai-pro, gemini-4-neon@google-ai-pro, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-low@chatgpt-plus, gpt-6.2-sol-medium@chatgpt-plus, gpt-6.2-sol-xhigh@chatgpt-plus, gpt-6.2-sol@chatgpt-plus`.
- max: **2 of 5** — `gemini-4-neon@google-ai-pro, gpt-6.2-sol@chatgpt-plus`.
- aicd: **10 of 10** — `gemini-4-neon-high@google-ai-pro, gemini-4-neon-medium@google-ai-pro, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-low@chatgpt-plus, gpt-6.2-sol-medium@chatgpt-plus`.

The brief's expected set at this pin (Gemini 4 Neon possibly-superseded; GPT-6.2 Sol and Astra) is present, but the flag is broader at the pin (it also covers the GPT-6 Luna / GPT-6.1 Terra ChatGPT Pro 500 assumption rows). Recorded as observed.

### Passing report-cell count

`planAllowanceCells`: 80 cells per ranking, **0 passing** on every ranking (45 `fails: 0 non-provisional report(s) in the current partition`, 30 `fails: a 5-hour figure never converts to a billing period (O82)`, 5 `fails: 1 non-provisional report(s) in the current partition`); 54 `listed`. `planResearchCoverage: {"cells": 44, "uncovered": []}` on all three.

### Basket admission table (override 4; E140/O15, exact-configuration coverage over ranked rows)

| Component | common (ranked 20): covered/available, admitted? | max (ranked 5) | aicd (ranked 10) |
|---|---|---|---|
| `coding-agent-index` | 11/11, **no** | 5/5, **yes** | 4/4, **no** |
| `itbench-aa` | 0/0, **no** | 0/0, **no** | 0/0, **no** |
| `aa-briefcase` | 20/20, yes | 5/5, yes | 10/10, yes |
| `gdp-pdf` | 20/20, yes | 5/5, yes | 10/10, yes |
| `automationbench-aa` | 20/20, yes | 5/5, yes | 10/10, yes |
| `terminalbench-4-1` | 20/20, yes | 5/5, yes | 10/10, yes |
| `frontiercode-2-0` | 20/20, yes | 5/5, yes | 10/10, yes |
| `terminal-bench-science` | 20/20, yes | 5/5, yes | 10/10, yes |

Selection rule (all three): `maximise components, then panel size, then target order, over subsets with a complete-evidence panel of at least two-thirds`; objectives common `[6,20]`, max `[7,5]`, aicd `[6,10]`; `requiredPanelSize` common 14, max 4, aicd 7. `coding-agent-index` is not admitted on common/aicd because its exact-configuration panel (11/20, 4/10) is below two-thirds once the six SDLC components are taken; on max it is 5/5 and admitted.

### Index reconciliation confirmed-complete rows (override 4)

Rows whose `coding-agent-index` component is `confirmed-complete` (the nine-evaluation Index identity reconciled): common **11/20**, max **5/5**, aicd **4/10**. All six SDLC components are `confirmed-complete` on every ranked row of every ranking (20/20, 5/5, 10/10). This is the FP fix working: before 2533d740 every SDLC component was `unresolved` (0/20).

### Configurations ranked in v3.13.0 no longer ranked (with reason)

Reason key: **left cohort** = absent from the 41-configuration roster (`data/scores.json models`); **missing leaf/leaves named** = in roster but in `incompleteEvidence` with those leaves missing.

- common (29 → 20; dropped 11, gained 2): `claude-haiku-5-5`, `claude-haiku-5-5-low`, `claude-haiku-5-5-medium`, `claude-opus-5-5`, `gpt-6-luna-xhigh`, `gpt-6.1-sol-medium` — left cohort. `gpt-6.1-sol` — missing `gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics`. `gpt-6.2-astra`, `gpt-6.2-astra-high`, `gpt-6.2-astra-medium`, `gpt-6.2-astra-xhigh` — missing `terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics`. Gained: `muse-ember-1-1-high`, `muse-ember-1-1-xhigh`.
- max (8 → 5; dropped 3): `claude-opus-5-5` — left cohort. `gpt-6.1-sol` — missing as above. `gpt-6.2-astra` — missing as above.
- aicd (14 → 10; dropped 4): `claude-haiku-5-5-medium`, `gpt-6-luna-xhigh` — left cohort. `gpt-6.2-astra-high`, `gpt-6.2-astra-medium` — missing as above.

## Step 6 — draft re-reads (against rebuilt outputs; read-only)

Files: `research/2026-10-19-methodology-codesign/draft-r249.src.md` and rendered `draft-r249.md` (rendered in scratch for this check; HEAD has no `draft-r249.md`). `draft_figures check` (pinned `VALUERANK_NOW=2026-12-28T00:30:00Z`, after render): exit `1` with the single pre-existing problem:

```
draft-r249.src.md: line 55: registry value(s) typed by hand (evidence.searchCutoff); use the placeholder: Today the latest staged all-provider search is the search of {{fig:evidence.stagedSearch}} …
```

(i.e. the rendered sentence `Today the latest staged all-provider search is the search of 2026-12-17 in 4 stages …, and the search cutoff, 2026-12-26, is set by …` types `2026-12-26` by hand instead of `{{fig:evidence.searchCutoff}}`. Before the render, `check` also reported `draft-r249.md is not the rendering …` and `data/figures.json is stale` — both consequences of the step-4 failure, not of the draft text.)

(i) **6a re-read set: FALSE** (one clause fails). No other untemplated "Today …" clause contradicted the rehearsal figures: every other `today {{fig:…}}` placeholder renders from the rebuilt scores, and the figures check's present-state lint reported no model/count contradiction beyond line 55. The contradicting item is exactly the line-55 hand-typed `2026-12-26` above (the placeholder would render the registry cutoff; the lint requires the placeholder). Per brief I did not amend r249.

(ii) **v3.14.0 changelog Frontier Leaders sentence: TRUE** (forecast wording holds; it is still marked `# FORECAST: 7.2a replaces these figures and the a15 wording` in `valuerank/site/changelog.py`). Sentence: `Frontier Leaders about 5 of 41 against 8, below its 8-row floor, so its interval labels are withheld again (O187)`. Rehearsal: max ranked **5** of 41 (previous 8), `labelGate` withheld verbatim in step 5. The companion forecast figures also hold: ValueRank `about 18-20 of 41` → observed **20**; AI Coding Daily `about 10 against 14` → observed **10 against 14**. (The `anchors will be re-frozen as a15 in WBS 7` clause is now stale wording — a15 has frozen — but the Frontier Leaders scores/`labelGate`/counts claim itself is true; flagged for the 7.2a amend path.) Per brief I did not amend the changelog.

## Step 7 — VulcanBench v4 still named

Scratch `data/swe_tracks.json`: `sources.vulcanBench.benchmark` = `VulcanBench Frontier v4 (archived suite; combined score)`, `updated` = `2026-12-15`. **TRUE** — still names v4 after the run.

## Step 8 — files the run changed in the scratch tree (`diff -rq` summary)

Scratch has no `.git`; list from `diff -rq <real> <scratch> -x node_modules -x .venv -x __pycache__ -x .git` (48 lines total). Build-output changes (everything the run touched):

- `data/`: `aa_reconciliation_report.json`, `coverage_matrix.json`, `figures.json`, `ranking_summary.json`, `run_manifest.json`, `scores.json`, `v3_dual_run.json`, `v3_dual_run_aicd.json`, `v3_dual_run_common.json`, `v3_frozen.json`, `v3_frozen_aicd.json`, `v3_frozen_common.json`, `v3_scenarios.json`, `v3_scenarios_aicd.json`, `v3_scenarios_common.json` (15 files).
- Docs emitted before the site-build failure: `README.md`, `methodology.md`, `scores.md`, `raw-data.md` (4 files).
- Generated in scratch only: `research/2026-10-19-methodology-codesign/draft-r249.md` (from the step-6 render; generated, expected).

Non-build differences in the diff (not run outputs): orchestrator renames under `release/rehearsal-7.2a/` (4 lines), real-tree-only untracked `triage/v-fp.brief.md`, `triage/v-fp.report.md`, `triage/w-72b.brief.md`, real-tree-only `.pytest_cache`, hr-vault/cache extras, two Japanese-named notes differing only in Unicode normalization (NFC real vs NFD tar), and the pre-existing real-tree-only modifications `notes/decisions.md` and `subagent-model-scores.csv`. No `site/` output was produced (the build stopped before writing pages), and no research input was modified by the run other than the generated `draft-r249.md`. `data/swe_tracks.json` is unchanged (step 7).

## Owned outputs and tree state

- This directory: `record.md` (new) + `step2-3-frozen.json` + `step5-figures.json`. `record-w72a2-stopped.md` untouched.
- Comparison note: `release/vulcan-v4-v5-comparison.md` §`7.2a ranked/listed figures` filled (below); nothing else in that file edited.
- Scratch tree left in place at `rh72b` for orchestrator removal/inspection. Old `rh72a`/`rh72a2` untouched. Nothing committed or pushed.
- Real-tree status at the end shows only the pre-existing renames/briefs above plus the two owned paths; no build inputs were modified in the real tree. (Verify with `git status --short`.)

## Deviations and open questions

- Deviation (forced): step 4 failed, so `generate:og`, regen's `draft_figures render/check`, and any second `build_scores` after scenarios in regen order did not run inside regen.sh; step-6 render/check were run read-only afterwards and labelled as such. Steps 5/8 are read-only extracts from the partially rebuilt tree, as above.
- Open (blocking 7.2b): (1) site worked-example slug `claude-opus-5-5` no longer exists — viewmodel owner must update `valuerank/site/viewmodel.py:860` (and check the `:1265` copy); (2) `releaseHold.hold=true` on common+max (API clip gate, Claude Fable 5.2) — rehearsal acceptance (`hold` false on all three) is **not met**; orchestrator/owner decision required before the real run; (3) r249 line-55 hand-typed cutoff (placeholder lint) and the changelog's now-stale `will be re-frozen as a15` clause — 7.2a amend path, not done here.
