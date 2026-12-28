# WBS 7.2a pinned rehearsal — record (re-run rh72d, source d5178b1b)

Pin: `2026-12-28T00:30:00Z` (UTC day 2026-12-28 = `valuerank.release.DATE` "December 28, 2026").
Scratch: `/private/tmp/claude-501/s/456862339440/scratchpad/rh72d` (new, empty before extraction; old `rh72a`/`rh72a2`/`rh72b` ignored, not deleted).
Source commit: `d5178b1b6d826deab95c7089c030580913e171ae` (pushed; rehearsal blocker fixes `90f8821d` + rule E380 with follow-ups `8b54a533`/`d5178b1b`). Previous record `record-rh72b.md` (on `2533d740`) kept, not edited.
Python: real-tree venv via `PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH` (`python3` = 3.13.12).
Evidence extracts in this directory: `rh72d-step2-3-frozen.json`, `rh72d-step5-figures.json`. Scratch logs beside the tree: `rh72d-refreeze-step2.log`, `rh72d-regen-step4.log`.

**Outcome: steps 1–9 PASS. Step 4 `regen.sh` exits 0 and prints `{"rendered": "draft-r249.md", "figures": 229}` then `CHECK_OK` (no miss). Top-level `releaseHold` is `{"hold": false, "heldRankings": []}` — holds false on all three rankings, as expected under E380 but observed, not assumed. Claude Fable 5.2 rows are disclosed per-basis in `valuationOutsideGate` (reason `valuation basis unverified`) on common and max, and no valuation-outside row exists on aicd. Outputs in the scratch tree are DISCARDED per the brief.**

Note on the step-2 first attempt: `python3 -I … --rehearsal` failed with `ModuleNotFoundError: No module named 'valuerank'` because `-I` drops `PYTHONPATH`; rerun without `-I` (the brief's exact command `PYTHONPATH=. python3 …`) succeeded (exit 0). The failed attempt wrote nothing (frozen files still `-a14`, summary still `2026-12-17T08:32:22Z`/`v3.13.0` afterwards).

## Step 1 — scratch tree

Commands (override fallback; `git worktree add` refused):

```
mkdir -p /private/tmp/claude-501/s/456862339440/scratchpad/rh72d
git -C /Users/shafqat/projects/valuerank-refresh archive d5178b1b | tar -x -C <scratch>
cp /Users/shafqat/projects/valuerank-refresh/data/tb4-scrape.json <scratch>/data/tb4-scrape.json
cp -RL /Users/shafqat/projects/valuerank-refresh/node_modules <scratch>/node_modules
```

Observed: `ARCHIVE_OK`, `tb4_copied`, `node_modules_copied` (22M; dereferenced, so the real tree's `node_modules` symlink to `/Users/shafqat/projects/valuerank/node_modules` is not reproduced; `find <scratch> -type l` printed nothing).

Real-tree `git status --short` before extraction: empty (exit 0, no output) — no uncommitted build inputs.

Pre-run diff check (`diff -rq`, scratch vs real): `data/` identical (exit 0, after the `tb4-scrape.json` copy); `valuerank/` differs only by real-tree `__pycache__` (two entries); `research/2026-12-27-refresh/release/` differs only by real-tree `__pycache__`. No other differences.

Pristine scratch state before step 2: all three `data/v3_frozen*.json` carry `-a14` (`v3-2026-12-17-a14` / `-a14-common` / `-a14-aicd`; `mainWorkload` max `2774ca1a24867d8c`, common and aicd `9c122a3ecb672aae`), and `data/ranking_summary.json` `observedAt` is `2026-12-17T08:32:22Z`, `version` `v3.13.0` (identical in the real tree). Scratch has no `.git` (archive), so step 8 uses `diff -rq`.

## Step 2 — refreeze (PASS)

Command:

```
cd <scratch> && export PATH=/Users/shafqat/projects/valuerank-refresh/.venv/bin:$PATH
PYTHONPATH=. python3 research/2026-12-27-refresh/release/refreeze.py --rehearsal --pin 2026-12-28T00:30:00Z
```

Exit code: `0`. First line: `refreeze.py: rehearsal in /private/tmp/claude-501/s/456862339440/scratchpad/rh72d pinned to 2026-12-28T00:30:00Z (outputs discarded)`, followed by the `build_scores` summary JSON (`version v3.14.0`, `n 41`). Full log: `rh72d-refreeze-step2.log` beside the scratch tree.

Confirmation: `v3_frozen.json` `anchorVersion=v3-2026-12-28-a15`, `v3_frozen_common.json` `…-a15-common`, `v3_frozen_aicd.json` `…-a15-aicd` (all `-a15`, `frozenAt 2026-12-28`, `freezing=True` — the E380 follow-up records it); `data/ranking_summary.json` `observedAt=2026-12-28T00:30:00Z` (the pin), `version=v3.14.0`.

## Step 3 — E184 check (PASS, no skip)

Command: `PYTHONPATH=. python3 research/2026-12-27-refresh/release/e184_check.py research/2026-12-27-refresh/release/previous-anchors data` → exit `0`, output:

```
run:max
run:common
run:aicd
```

Per-ranking `mainWorkload` after refreeze vs a14 and vs rh72b, and the admitted main-workload components (from the frozen files; hashes unchanged everywhere, so no `E184_TRACKS` listing and no ranking is skipped). rh72b's hashes were max `2774ca1a24867d8c`, common/aicd `9c122a3ecb672aae` (record-rh72b.md step 3) — identical to both a14 and this run:

| Ranking | File | a14 hash | rh72b hash | a15 hash (this run) | Verdict | Admitted main-workload components (a15) |
|---|---|---|---|---|---|---|
| max (Frontier Leaders) | `v3_frozen.json` | `2774ca1a24867d8c` | `2774ca1a24867d8c` | `2774ca1a24867d8c` | same | `coding-agent-index, aa-briefcase, gdp-pdf, automationbench-aa, terminalbench-4-1, frontiercode-2-0, terminal-bench-science` (7) |
| common (ValueRank) | `v3_frozen_common.json` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | same | `aa-briefcase, gdp-pdf, automationbench-aa, terminalbench-4-1, frontiercode-2-0, terminal-bench-science` (6) |
| aicd (AI Coding Daily) | `v3_frozen_aicd.json` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | `9c122a3ecb672aae` | same | `aa-briefcase, gdp-pdf, automationbench-aa, terminalbench-4-1, frontiercode-2-0, terminal-bench-science` (6) |

Measured Plan anchor references on each main workload (`plan` anchors in the frozen files; the O157 count, `value_v3.py` anchors): common **9** (`gemini-4-neon-high@google-ai-pro`, `gemini-4-neon-medium@google-ai-pro`, `gemini-4-neon@google-ai-pro`, `gpt-6.2-sol-high@chatgpt-plus`, `gpt-6.2-sol-low@chatgpt-plus`, `gpt-6.2-sol-medium@chatgpt-plus`, `gpt-6.2-sol-xhigh@chatgpt-plus`, `gpt-6.2-sol@chatgpt-plus`, `muse-ember-1-1@muse-code-power`); max **3** (`gemini-4-neon@google-ai-pro`, `gpt-6.2-sol@chatgpt-plus`, `muse-ember-1-1@muse-code-power`); aicd **5** (`gemini-4-neon-high@google-ai-pro`, `gemini-4-neon-medium@google-ai-pro`, `gpt-6.2-sol-high@chatgpt-plus`, `gpt-6.2-sol-low@chatgpt-plus`, `gpt-6.2-sol-medium@chatgpt-plus`). API anchor references: common 17, max 3, aicd 10. These match rh72b's step-3 lists exactly.

## Step 4 — pinned regen (PASS, `CHECK_OK`)

Command: `bash research/2026-12-27-refresh/release/regen.sh` (no `E184_TRACKS`; venv `PATH` as above). Exit code: `0`. Full output (the whole log, `rh72d-regen-step4.log`):

```
{"wrote": "data/v3_dual_run.json", "command": "dual-run", "track": "max"}
{"wrote": "data/v3_dual_run_common.json", "command": "dual-run", "track": "common"}
{"wrote": "data/v3_dual_run_aicd.json", "command": "dual-run", "track": "aicd"}
{"rendered": "draft-r249.md", "figures": 229}
CHECK_OK
```

All regen steps ran: the three dual runs against a14, `value_v3 scenarios`, `build_scores`, `aa_reconciliation`, `build:docs` (emit + site build), `generate:og`, `draft_figures render` + `check`. The rh72b blocker (`KeyError: 'claude-opus-5-5'` in the site worked example) does not recur — fixed in `90f8821d`. There is no step-4 failure to classify against the known pre-existing test failures; `CHECK_OK` printed, so the "CHECK_OK miss is a build failure" rule is not triggered. A follow-up explicit `VALUERANK_NOW=2026-12-28T00:30:00Z … draft_figures check` also exits 0.

## Step 5 — per-ranking figures (from the completed regen's `data/scores.json`)

Source: scratch `data/scores.json` after the full step-4 regen. Full extract: `rh72d-step5-figures.json`. Previous-release comparison: real tree `data/scores.json` at HEAD (v3.13.0 outputs, `git show 4fc3c470:data/scores.json` equivalent; real tree unchanged by this run).

Top-level: `version v3.14.0`, `observedAt 2026-12-28T00:30:00Z`, `publishDate December 28, 2026`; `releaseHold: {"hold": false, "heldRankings": []}`. Cohort: 41 configurations (previous 38). Ranked + listed = cohort on every ranking; API and Plan bases share the same ranked sets (every ranked row carries both an `api` and a `planScore`), so no ranking differs by basis in count.

### Summary table

| Ranking | Ranked | Listed (indicative) | Cohort (incomplete) | `labelGate` | `releaseHold.hold` (top-level and per-ranking `gates.hold`) |
|---|---|---|---|---|---|
| common = ValueRank | 20 | 21 | 41 (`rankingCoverage`: ranked 20/41, previous 29/38) | null (none withheld) | **false** |
| max = Frontier Leaders | 5 | 36 | 41 (ranked 5/41, previous 8/38) | withheld (O187, verbatim below) | **false** |
| aicd = AI Coding Daily | 10 | 31 | 41 (ranked 10/41, previous 14/38) | null | **false** |

### Hold verdicts and every reason (verbatim)

Top-level `releaseHold`: `{"hold": false, "heldRankings": []}` — no reason (empty). Per ranking, `gates.hold=false` on common, max and aicd; every clip-gate entry (both bases, §clip-gate below) has `"hold": false`, `"beyondFactorLimit": []`, `"clipped": []`, `"remedy": null`. Manifest rules verbatim per ranking:

- common: `clip gate (E20)`: `passed` — `no anchor-eligible row exceeds the clipping allowance (E380: valuation-outside rows are outside G and never hold; see valuationOutsideGate)`. `valuation outside gate (E380)`: `fired` — `valuation-outside rows beyond an anchor on api: claude-fable-5-2, claude-fable-5-2-xhigh (2 beyond; allowance max(1, 10% of 20 ranked rows on the basis) = 2); clipped and unclipped ranks differ for: claude-fable-5-2, claude-fable-5-2-xhigh; informational review only (E380), never holds a release`. `valuation-basis gate (E170)`: `fired` — `rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-high, claude-fable-5-2-xhigh`.
- max: `clip gate (E20)`: `passed` — same detail as common. `valuation outside gate (E380)`: `fired` — `valuation-outside rows beyond an anchor on api: claude-fable-5-2, claude-fable-5-2-xhigh (2 beyond; allowance max(1, 10% of 5 ranked rows on the basis) = 1); clipped and unclipped ranks differ for: claude-fable-5-2; informational review only (E380), never holds a release`. `valuation-basis gate (E170)`: `fired` — `rows outside the scored valuation outcomes: claude-fable-5-2, claude-fable-5-2-xhigh`.
- aicd: `clip gate (E20)`: `passed` — same detail. `valuation outside gate (E380)`: `vacuous` — `no valuation-outside ranked rows on either basis (E380)`. `valuation-basis gate (E170)`: `passed` — `every ranked row is compatible as captured or after evidenced revaluation`.

So no ranking is held on either basis. The E380 review flag **fires** (informational, never holds) on common and max, API basis; it does not fire on aicd, and on the Plan basis the code's flag detail is superseded by the fired API detail (the flag is ranking-level; Plan beyond-rows exist on common/max but the fired string names the API basis — see the lists below). This is the complete E380 review-flag record per the override.

### Clip-gate entries per ranking and basis

`rows` = rows counted in gate population G (anchor-eligible, and on Plan measured-only); "rows beyond anchors" = `clipped` (inside G, beyond factor 1.0); maximum factor = `max(beyond_factor)` over G rows (1.0 when none clip), with the valuation-outside beyond-factor maximum alongside for contrast. Anchors: common api low 1.6645709772129564 / high 7660.552309849913, plan low 2.1152013568794876 / high 274.2724423704973; max api low 35.561450076716866 / high 12081.539936260651, plan low 3.2565430473183943 / high 432.5580365340306; aicd api low 13.976472183516949 / high 4538.313553653383, plan low 4.897360996699725 / high 162.4862401896491.

| Ranking · basis | `rows` counted | rows beyond anchors in G (`clipped`) | max factor in G | `allowance` | `beyondFactorLimit` | `hold` | valuation-outside beyond (count, max factor) |
|---|---|---|---|---|---|---|---|
| common · api | 17 | 0 (`[]`) | 1.0 | 1.7000000000000002 | `[]` | false | 2 beyond, max 2.266090159930984 |
| common · plan | 9 | 0 (`[]`) | 1.0 | 1.0 | `[]` | false | 2 beyond, max 1.479843684122751 |
| max · api | 3 | 0 (`[]`) | 1.0 | 1.0 | `[]` | false | 2 beyond, max 2.6155432845780786 |
| max · plan | 3 | 0 (`[]`) | 1.0 | 1.0 | `[]` | false | 1 beyond, max 1.708049961414786 ("inside" row factor 1.0) |
| aicd · api | 10 | 0 (`[]`) | 1.0 | 1.0 | `[]` | false | 0 beyond |
| aicd · plan | 5 | 0 (`[]`) | 1.0 | 1.0 | `[]` | false | 0 beyond |

Plan `outsideGate` (assumed rows, O157; unchanged in shape from rh72b): common 11 rows, max 2 rows (`claude-fable-5-2-xhigh@claude-max-20x`, `claude-fable-5-2@claude-max-20x`), aicd 5 rows — full lists in `rh72d-step5-figures.json`.

### Full `valuationOutsideGate` lists (Override 3)

Every entry verbatim (fields `row, reason, costUsd, currentTariffCostUsd, side, beyondFactor, exceedsFactorLimit, unclippedCostScore, unclippedValue, unclippedRank, clippedRank`). All reasons are `valuation basis unverified` (E170 outcome 4); hence every `currentTariffCostUsd` is `null` (the hull exists only for outcome-3 rows with available bounds, per `value_v3._valuation_outside_entries`). Claude Fable 5.2 is disclosed as valuation-outside on common and max, as expected — observed here, entry by entry:

**common · api** (`workload 9c122a3ecb672aae`, rows counted 17):
- `claude-fable-5-2`: reason `valuation basis unverified`, side `above`, beyondFactor 2.266090159930984, exceedsFactorLimit **true**, costUsd 17359.502208987462, currentTariffCostUsd null, unclippedCostScore -9.6991886834235, unclippedValue 44.88700744377309, unclippedRank 14, clippedRank 10.
- `claude-fable-5-2-high`: reason `valuation basis unverified`, side `inside`, beyondFactor 1.0, exceedsFactorLimit false, costUsd 5600.013213131284, currentTariffCostUsd null, unclippedCostScore 3.7147856875792704, unclippedValue 45.02474746722852, unclippedRank 13, clippedRank 13.
- `claude-fable-5-2-xhigh`: reason `valuation basis unverified`, side `above`, beyondFactor 1.2301519061790076, exceedsFactorLimit false, costUsd 9423.643026345871, currentTariffCostUsd null, unclippedCostScore -2.4559044821372127, unclippedValue 44.27877500278319, unclippedRank 15, clippedRank 14.

**common · plan** (rows counted 9):
- `claude-fable-5-2-high@claude-max-20x`: reason `valuation basis unverified`, side `inside`, beyondFactor 1.0, exceedsFactorLimit false, costUsd 130.93320582490725, currentTariffCostUsd null, unclippedCostScore 15.199154825309618, unclippedValue 47.89583975166111, unclippedRank 12, clippedRank 12.
- `claude-fable-5-2-xhigh@claude-max-20x`: reason `valuation basis unverified`, side `inside`, beyondFactor 1.0, exceedsFactorLimit false, costUsd 220.33301441070543, currentTariffCostUsd null, unclippedCostScore 4.501193998316903, unclippedValue 46.01804962289672, unclippedRank 17, clippedRank 17.
- `claude-fable-5-2@claude-max-20x`: reason `valuation basis unverified`, side `above`, beyondFactor 1.479843684122751, exceedsFactorLimit false, costUsd 405.8803415709016, currentTariffCostUsd null, unclippedCostScore -8.056294469410876, unclippedValue 45.29773099727625, unclippedRank 17, clippedRank 14.

**max · api** (`workload 2774ca1a24867d8c`, rows counted 3):
- `claude-fable-5-2`: reason `valuation basis unverified`, side `above`, beyondFactor 2.6155432845780786, exceedsFactorLimit **true**, costUsd 31599.790647648413, currentTariffCostUsd null, unclippedCostScore -16.496971496854055, unclippedValue 47.03782055657494, unclippedRank 5, clippedRank 4.
- `claude-fable-5-2-xhigh`: reason `valuation basis unverified`, side `above`, beyondFactor 1.1922948225441403, exceedsFactorLimit false, costUsd 14404.757514363839, currentTariffCostUsd null, unclippedCostScore -3.0177537631310054, unclippedValue 48.37423495621948, unclippedRank 5, clippedRank 5.

**max · plan** (rows counted 3):
- `claude-fable-5-2-xhigh@claude-max-20x`: reason `valuation basis unverified`, side `inside`, beyondFactor 1.0, exceedsFactorLimit false, costUsd 336.7958268497507, currentTariffCostUsd null, unclippedCostScore 5.118368587756215, unclippedValue 50.40826554394128, unclippedRank 5, clippedRank 5.
- `claude-fable-5-2@claude-max-20x`: reason `valuation basis unverified`, side `above`, beyondFactor 1.708049961414786, exceedsFactorLimit false, costUsd 738.8307376116065, currentTariffCostUsd null, unclippedCostScore -10.950027404252031, unclippedValue 48.42455657972545, unclippedRank 5, clippedRank 4.

**aicd · api and · plan**: `valuationOutsideGate` is `[]` on both bases (rows counted 10 and 5). No E380 review flag (vacuous, above).

Any review flag E380 raises: the ranking-level `valuation outside gate (E380)` manifest rule — `fired` on common and max (verbatim details above), `vacuous` on aicd. It never holds a release in any case.

### `labelGate` (max, verbatim)

`labels withheld: the ranking's like-for-like workload cost check (basket cost against Terminal-Bench cost per attempted task) cannot be computed (a panel below the 8-row floor or no rank variation), so no label is cleared by it (O187)` — because max ranks only 5 (< 8). common and aicd: `labelGate` is `null`.

### O157 measured Plan anchor reference counts

common **9**, max **3**, aicd **5** (lists in step 3). All ≥ 2 (`MIN_ANCHOR_REFERENCES`), hence the freeze passed — identical to rh72b.

### Lifecycle-flagged Plan rows (`possibly-superseded`/`expired` in `planRows[].flags`)

- common: **14 of 20** plan rows — `gemini-4-neon-high@google-ai-pro, gemini-4-neon@google-ai-pro, gpt-6.2-sol@chatgpt-plus, gpt-6.2-sol-high@chatgpt-plus, gpt-6.2-sol-xhigh@chatgpt-plus, gemini-4-neon-medium@google-ai-pro, gpt-6.2-sol-medium@chatgpt-plus, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-sol-low@chatgpt-plus, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-low@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500`.
- max: **2 of 5** — `gemini-4-neon@google-ai-pro, gpt-6.2-sol@chatgpt-plus`.
- aicd: **10 of 10** — `gemini-4-neon-high@google-ai-pro, gpt-6.2-sol-high@chatgpt-plus, gemini-4-neon-medium@google-ai-pro, gpt-6.2-sol-medium@chatgpt-plus, gpt-6.1-terra-xhigh@chatgpt-pro-500, gpt-6.2-sol-low@chatgpt-plus, gpt-6.1-terra-high@chatgpt-pro-500, gpt-6.1-terra-medium@chatgpt-pro-500, gpt-6-luna-high@chatgpt-pro-500, gpt-6-luna-medium@chatgpt-pro-500`.

Identical sets and counts to rh72b at the same pin (the brief's expected set — Gemini 4 Neon possibly-superseded; GPT-6.2 Sol/Astra — is present, broader as recorded there).

### Passing report-cell count

`planAllowanceCells`: 80 cells per ranking, **0 passing** on every ranking (45 `fails: 0 non-provisional report(s) in the current partition`, 30 `fails: a 5-hour figure never converts to a billing period (O82)`, 5 `fails: 1 non-provisional report(s) in the current partition`); 54 `listed`. `planResearchCoverage: {"cells": 44, "uncovered": []}` on all three. Identical to rh72b.

### Basket admission table (E140/O15, exact-configuration coverage over ranked rows)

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

Selection rule (all three): `maximise components, then panel size, then target order, over subsets with a complete-evidence panel of at least two-thirds`; objectives common `[6,20]`, max `[7,5]`, aicd `[6,10]`; `requiredPanelSize` common 14, max 4, aicd 7. Identical to rh72b (admission is from the frozen components, unchanged by E380).

### Index reconciliation confirmed-complete rows

Rows whose `coding-agent-index` component is `confirmed-complete` (`cost.componentsDetail["coding-agent-index"].completeness`): common **11/20**, max **5/5**, aicd **4/10**. All six SDLC components are `confirmed-complete` on every ranked row of every ranking (20/20, 5/5, 10/10). `aaStateReconciliation.reconciled` = 36 on all three tracks. Identical counts to rh72b.

### Configurations ranked in v3.13.0 no longer ranked (with reason)

Reason key: **left cohort** = absent from the 41-configuration roster (`data/scores.json models`); **missing leaf/leaves named** = in roster but in `incompleteEvidence` with those leaves missing. Identical to rh72b (the cohort, leaves and previous release are unchanged by E380/blocker fixes):

- common (29 → 20; dropped 11, gained 2): `claude-haiku-5-5`, `claude-haiku-5-5-low`, `claude-haiku-5-5-medium`, `claude-opus-5-5`, `gpt-6-luna-xhigh`, `gpt-6.1-sol-medium` — left cohort. `gpt-6.1-sol` — missing `gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics`. `gpt-6.2-astra`, `gpt-6.2-astra-high`, `gpt-6.2-astra-medium`, `gpt-6.2-astra-xhigh` — missing `terminalBench, gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics`. Gained: `muse-ember-1-1-high`, `muse-ember-1-1-xhigh`.
- max (8 → 5; dropped 3): `claude-opus-5-5` — left cohort. `gpt-6.1-sol` — missing as above. `gpt-6.2-astra` — missing as above.
- aicd (14 → 10; dropped 4): `claude-haiku-5-5-medium`, `gpt-6-luna-xhigh` — left cohort. `gpt-6.2-astra-high`, `gpt-6.2-astra-medium` — missing as above.

## Step 6 — draft re-reads (against rebuilt outputs)

Files: `research/2026-10-19-methodology-codesign/draft-r249.src.md` and rendered `draft-r249.md` (rendered by regen.sh in scratch; HEAD has no `draft-r249.md` at the archive point — it is generated). `draft_figures check` under the pin exits **0** (in regen.sh and on explicit re-run); the rh72b line-55 hand-typed-cutoff problem does not recur at `d5178b1b`.

(i) **6a re-read set: TRUE** (at the `draft_figures check` lint level and figure level). `check` passes with no output, so there is no untemplated "Today …" clause and no undated present-state sentence naming a model or carrying a count that the rehearsal figures contradict: every `today {{fig:…}}` placeholder renders from the rebuilt scores at this pin (ranked 20/5/10, cohort 41), and the present-state lint reported nothing. In rh72b this verdict was FALSE on the single hand-typed `2026-12-26` at old line 55; that sentence is now templated/fixed at this commit (the `searchCutoff` placeholder lint is clean). Recorded as TRUE on the evidence of the passing check; a human sentence-by-sentence O209 re-read is not this lane's step. Per brief I did not amend r249.

(ii) **v3.14.0 changelog Frontier Leaders sentence: TRUE.** Sentence (in `valuerank/site/changelog.py`, `v3.14.0` entry): `Frontier Leaders 5 of 41 against 8, below its 8-row floor, so its interval labels are withheld again (O187)`. Rehearsal: max ranked **5** of 41 (previous 8), `labelGate` withheld verbatim in step 5. (Unlike rh72b, the `anchors re-frozen as a15` clause is no longer forecast wording — the entry now reads `(anchors re-frozen as a15)` as a completed fact, which matches this run's frozen files.)

(iii) **v3.14.0 changelog ranked-coverage and E380 sentences (Override 4): TRUE.** Sentences verbatim from the entry:

- Coverage: `Ranked coverage fell: ValueRank 20 of 41 ranked against 29 in v3.13.0; Frontier Leaders 5 of 41 against 8, below its 8-row floor, so its interval labels are withheld again (O187); AI Coding Daily 10 of 41 against 14.` Against the rehearsal figures: ValueRank (common) **20 of 41** (previous 29) — **TRUE**; Frontier Leaders (max) **5 of 41** (previous 8) with labels withheld — **TRUE**; AI Coding Daily (aicd) **10 of 41** (previous 14) — **TRUE**.
- E380: `E380: a ranked row whose AA cost cannot be valued at the tariff in force (E170 outcomes 3 and 4, and O94 rows from the a15 freeze) no longer counts in the clip gate, because no re-freeze can make it an anchor reference; it stays ranked with its clipped score and is disclosed with its factor to the anchor and its unclipped score, value and rank.` Against the rehearsal: the Fable 5.2 rows on common/max are exactly such rows (E170 outcome 4, `valuation basis unverified`); they stay ranked (common ranks 10/13/14 API-side, max ranks 4/5), keep clipped scores, are removed from G (rows counted 17/9 and 3/3, `clipped: []`, `hold: false` where rh72b held), and are disclosed in `valuationOutsideGate` with side, beyondFactor, exceedsFactorLimit, unclippedCostScore/unclippedValue/unclippedRank and clippedRank (step 5 lists) — **TRUE**. The `currentTariffCostUsd` hull (follow-up) is `null` on every entry here because all are outcome-4 rows, which matches the rule (`None` for outcome-4); no outcome-3 row exists in this rehearsal to exercise a non-null hull.

Per brief I did not amend the changelog.

## Step 7 — VulcanBench v4 still named

Scratch `data/swe_tracks.json`: `sources.vulcanBench.benchmark` = `VulcanBench Frontier v4 (archived suite; combined score)`, `updated` = `2026-12-15`, `url` = `https://vulcanbench.com/leaderboard.html`. **TRUE** — still names v4 after the run (file unchanged by the run — see step 8).

## Step 8 — files the run changed in the scratch tree (`diff -rq` summary)

Scratch has no `.git`; list from `diff -rq <real> <scratch> -x node_modules -x .venv -x __pycache__ -x .git -x .pytest_cache` (221 lines). Build-output changes (everything the run touched):

- `data/` (15 files differ): `aa_reconciliation_report.json`, `coverage_matrix.json`, `figures.json`, `ranking_summary.json`, `run_manifest.json`, `scores.json`, `v3_dual_run.json`, `v3_dual_run_aicd.json`, `v3_dual_run_common.json`, `v3_frozen.json`, `v3_frozen_aicd.json`, `v3_frozen_common.json`, `v3_scenarios.json`, `v3_scenarios_aicd.json`, `v3_scenarios_common.json`.
- Docs emitted: `README.md`, `methodology.md`, `scores.md`, `raw-data.md` (4 files).
- `site/` (119 `Files … differ` lines plus only-in model/OG pages for cohort entrants/leavers: rankings, model pages and JSON, plans, changelog, benchmarks, OG images, sitemap) — the full site build completed this time (cf. rh72b, where no `site/` output was produced).
- Generated in scratch only: `research/2026-10-19-methodology-codesign/draft-r249.md` (rendered by `draft_figures render`; generated, expected), and scratch-only `.tmp` (build temp).

Non-build differences in the diff (not run outputs): real-tree-only hr-vault/cache extras under `research/2026-12-27-refresh/plan/…/hr-vault/…` (exports/index/temp, kimi stage2/stage3 notes), two Japanese-named notes differing only in Unicode normalization (NFC real vs NFD tar), and scratch-only-by-cohort site pages listed above. No research input was modified by the run other than the generated `draft-r249.md`. `data/swe_tracks.json` is unchanged (step 7). No `valuerank/` source file differs (only `__pycache__`, excluded).

## Step 9 — scratch left in place

Scratch tree left in place at `rh72d` for orchestrator removal/inspection. Old `rh72a`/`rh72a2`/`rh72b` untouched. Nothing committed or pushed.

## Owned outputs and tree state

- This directory: `record.md` (new) + `rh72d-step2-3-frozen.json` + `rh72d-step5-figures.json`. `record-rh72b.md` untouched.
- Comparison note: `release/vulcan-v4-v5-comparison.md` §`7.2a ranked/listed figures` replaced with this run's figures (below); nothing else in that file edited.
- Real-tree `git status --short` at the end shows only the two owned paths (this record + extracts as untracked, and the comparison-note edit); no build inputs were modified in the real tree. (Verify with `git status --short`.)

## Deviations and open questions

- Deviation (minor, recorded): the first step-2 attempt used `python3 -I`, which drops `PYTHONPATH` and fails with `ModuleNotFoundError`; rerun with the brief's exact `PYTHONPATH=. python3 …` command succeeded and is the recorded step 2. No files were written by the failed attempt.
- No other deviations: steps 2–9 ran in brief order; step 4 completed inside `regen.sh` (no read-only after-the-fact extraction was needed — unlike rh72b).
- Open (for the Orchestrator, not blocking this rehearsal record): (1) E380 is owner-pending (`d5178b1b` commit subject) — the real 7.2b run depends on the owner's A/B choice; if B (remove E380), the holds on common/max return exactly as in rh72b. (2) The E380 `fired` review flags on common/max are informational only by design; whether the owner wants any action on the Fable `exceedsFactorLimit=true` API rows (beyond 2.27×/2.62×) is an owner question, not a build hold. (3) No outcome-3 valuation-outside row occurs at this pin, so the `currentTariffCostUsd` hull is exercised only as `null` here (unit-tested in `tests/test_clip_gate_valuation_outside.py`, not by this rehearsal).
