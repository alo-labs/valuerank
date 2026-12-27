All 9 Verifier objections (1 High, 2 Medium, 5 Low, plus the "preferably" wording in M1/M2) are applied. The checker exits 0. No cell verdict or route value changed, and I ran no new web search.

I did not include the plain `cell`/`reports` comparison against `/tmp/lane_unfixed/reports.json` in the checker. It is a one-off check: only `cells[2].verdict` differs, and only by the appended sensitivity sentence. `existingRoute`, `admittedCells == []` and the report values are identical.

## Red then green

Harness: `check_deliverables.py`, run as `cd …/plan/anthropic-fable-haiku && python3 -I check_deliverables.py`.

- **Baseline on the unfixed lane:** exit 0. That is the blind spot the Verifier named.
- **Red:** I added 8 new assertions (docstring and code in `check_deliverables.py`). The first run exposed two faults in my own assertions, and I fixed both before the intended red:
  - The M1 registry check hit an ImportError from a wrong `parents[N]` path.
  - The L3 check matched `116642` by accident inside a URL.
- **Red result after those fixes:** exit 1, 8 structural failures, all for the intended behavioural reason:
  - `no duplicate MANIFEST rows (L1)` (stage2 and stage4 rows listed twice)
  - `carriedOutsideWindow archives exist and hash (1)` (`missing stage1/supplement/huryn-x-2123650574373605874.json`)
  - `excludedCandidates cover … (L3)` (`113534, 116642, digitalmatters` missing)
  - `Ultra cell states the Apprehensive-basis sensitivity (M2)`
  - `changeRecords carry proposeToRegistry: false and a plansScope statement (M1)`
  - `changeRecords load via plan_admission… applies() scopes Pro x Fable 5.2 only (M1)` (`records load but scope is wrong`)
  - `search-log unreachable carries attempt instants … (L4)` (`0 instants`)
  - `stage4/README per-cell verdict table has 10 rows (L2)` (`9 rows`)
- **Green:** exit 0, 0 structural and 0 substantive failures.
- **Also tightened** (no separate red): `searchedOn == "2026-12-27"` is now an exact match instead of a truthiness check, plus `asOf` and O86 arithmetic assertions. These passed on the unfixed lane because the values were already right. They are retrospective coverage, not a red/green pair.

## Objections applied

| # | Fix | Evidence |
|---|---|---|
| H1 | Copied the Huryn archive from the 2026-12-17 template lane into `stage1/supplement/`. `cmp` shows byte-identical, sha256 `1d71ce26…` on both copies. | `stage1/supplement/huryn-x-2123650574373605874.json`; `stage1/MANIFEST.tsv:34`; `reports.json:239-242` note rewritten; `stage1/README.md` last section. |
| H1 checker | Now hashes `carriedOutsideWindow` archives and asserts `searchedOn == "2026-12-27"`. | `check_deliverables.py`. |
| M1 | Added `"proposeToRegistry": false`, `registryGuard`, `plansScope` (the plans field covers only the Fable-credits scope), `dateMeaning` and `modelIds: ["claude-fable-5-2"]`. | `reports.json:417-423`; `README.md:35` and `README.md:31`. |
| M2 | Added the sensitivity sentence to `cells[2].verdict` and `reports[0].flags`. Excluding Apprehensive, or taking it at 356 or 712, against orwamahmoud at half-week or full-week gives 0 admitting pairs on every basis. | `reports.json:44` and `:150`. |
| L1 | Removed 2 duplicate rows from stage2 (22 → 20) and 13 from stage4 (71 → 58). The total is now 119 rows (95 distinct sha256), and I explained why it differs from 133. | `stage2/MANIFEST.tsv`; `stage4/MANIFEST.tsv`; `stage2/README.md` last section; `stage4/README.md:7`; `search-log-entry.json:37`. |
| L2 | The stage4 table has 10 rows, with Team standard and Team premium split. | `stage4/README.md:48-50`. |
| L3 | Added `gh113534-ultra-fable-quota-burn`, `gh116642-max-per-model-gap` and `digitalmatters-fable-reset-explainer` to `excludedCandidates`. Their archives are the original stage1 and stage2 files. | `reports.json:339`, `:358`, `:377`; `stage1/README.md` row 6. |
| L4 | `unreachable` now carries per-attempt instants and says X was not attempted. The stage3 minute-precision rows are explained. | `search-log-entry.json:10`; `stage3/README.md` last section; `reports.json`, `README.md` and `stage1/README.md` X wording. |
| L5 | Noted only; the Verifier said no padding. | n/a |

## Change-record load proof

`python3 -I` snippet through `valuerank.plan_admission`:

```
record anthropic-fable-pro-credits-only-confirmed-2026-12-27 proposeToRegistry= False
 profile_records -> 1 record(s); type availability
 splitting() -> []   check_directions: ok
 applies(Claude Pro, claude-fable-5-2) = True
 applies(Claude Pro, claude-haiku-5-5) = False
 applies(Claude Max 5x / Max 20x / Team Premium, either model) = False
 applies(other provider) = False
 provider-only shape (no plans/modelIds) applies to Pro x Fable: True
```

## Source hashes

Hashes before and after (`/tmp/fh_before.sha`, `/tmp/fh_after.sha`):

- **Archived sources:** all 165 files under `archive/`, `hr-vault/`, `stage4/run` and `stage4/notes` are unchanged.
- **Added:** one file, the Huryn copy the Verifier asked for. 220 files became 221.
- **Edited deliverables (11):** `README.md`, `check_deliverables.py`, `reports.json`, `search-log-entry.json`, the four stage `README.md` files other than stage1's MANIFEST rows, and the stage1, stage2 and stage4 `MANIFEST.tsv` files.
- **Removed:** none.

## Deviations and open questions

- **M1:** I took the Verifier's first alternative (`proposeToRegistry: false`) and also added `modelIds`. The records load through `profile_records()` and `applies()` as above. I did not add a bare provider-only record.
- **`final_report.md` and its vault copies** keep the combined "Team standard / premium" row (L2). They are hashed pipeline artifacts that `run verify` passed on, so I did not edit them. I said so in `stage4/README.md`. Say if you want them edited.
- **Open question for the Orchestrator:** WBS 4.3 must honour `proposeToRegistry: false` and not write the entry to `partitionSplits` or `changesFound`. `plan_admission.py` has no such field to read.
- **Side effect:** `python3 -I check_deliverables.py` now imports `valuerank.plan_admission` for the M1 check. It runs with `dont_write_bytecode`, but I saw `.pyc` files under `valuerank/__pycache__` newer than my baseline snapshot. I can't attribute them to this lane, since other lanes run at the same time.

<!-- tool calls: {"read": 1, "bash": 39} -->
