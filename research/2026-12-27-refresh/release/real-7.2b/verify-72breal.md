# Verification report — WBS 7.2b tasks A–D at `614215eb`

Method: read committed state only (`git show`/`git diff` in the real tree; HEAD `614215eb`, branch `claude/project-thread-tepg88`, worktree clean at start and end). Tests run only in the scratch extract `$S/v72` from `git archive 614215eb` (git-initialised), since deleted. Real tree untouched.

| Task | Verdict |
|---|---|
| A. Real build `614215eb` | Criteria met, with objections O8 (changelog links) and O10 (uncommitted `regen.log`) |
| B. Test re-pins `811419cc` (+ earlier hunks) | **Not met as stated** — suite is green, but "no assertion weakened" is false (O1–O7) |
| C. VulcanBench note `0dee6868` | Met in full |
| D. Suite at `614215eb` | JS met (372/0); Python **not 0 failures from the committed tree alone** (O9) |

## A. Real build

Evidence (all independently read from committed blobs / scratch extract):

- Anchors: `data/v3_frozen.json` `anchorVersion=v3-2026-12-28-a15`, `mainWorkload=2774ca1a24867d8c`; `v3_frozen_common`/`v3_frozen_aicd` `…-a15-common`/`…-a15-aicd`, `9c122a3ecb672aae`; all `frozenAt=2026-12-28`, `freezing=true`. Stamp `data/ranking_summary.json` + `data/scores.json`: `observedAt=2026-12-28T00:10:50Z`, `version=v3.14.0`, `publishDate="December 28, 2026"`.
- E184: `research/2026-12-27-refresh/release/previous-anchors/` (a14) hashes are identical to a15 on all three rankings (max `2774ca1a24867d8c`, common/aicd `9c122a3ecb672aae`) — matches `record.md` step 2 table.
- Holds: `data/scores.json` top-level `releaseHold={"hold": false, "heldRankings": []}`; per-track `v3.gates.hold=false`, `v3Tracks.max.gates.hold=false`, `v3Tracks.aicd.gates.hold=false`, all clip entries `hold=false`. `step4-figures.json` agrees.
- Regen: `data/figures.json` has 229 keys; `draft-r249.md` committed; in scratch, `VALUERANK_NOW=<stamp> python -m valuerank.draft_figures check` exits 0 (`CHECK_OK` equivalent). `regen.log` itself is **not committed** (gitignored `*.log`; `git ls-files` shows only `record.md`, `step4-figures.json`, etc.) — see O10.
- VulcanBench v4: `data/swe_tracks.json` `sources.vulcanBench.benchmark="VulcanBench Frontier v4 (archived suite; combined score)"`, `updatedBasis` cites O230 — unchanged by the build.
- Departed pages: all 9 slugs (`claude-haiku-5-5{,-low,-medium}`, `claude-opus-5-5`, `gemini-4-carbon`, `gpt-6-1-sol-medium`, `gpt-6-luna-xhigh`, `muse-ember{,-xhigh}`) absent at `614215eb` as HTML, JSON and OG (27 deletions in `0dee6868`; cumulative diff shows renames due to similarity to new pages, tree state correct). No `href="/models/<departed>/"` anywhere except `site/changelog/index.html` — O8.
- Version/date: `valuerank/release.py:8-9` `VERSION="v3.14.0"`, `DATE="December 28, 2026"`; README/methodology/scores/raw-data/site index each carry `v3.14.0` + `December 28, 2026` (v3.13.0 mentions in methodology/scores are correct previous-release references).
- `VALUERANK_NOW`: no persisted pin in `data/`, `site/`, docs or config; the only new occurrences in `0e3f9b56..614215eb` are prose mentions in the three `real-7.2b/*.md` records (plus pre-existing mechanism/code/historical files). No tracked `.env`.

Red/green (build lane): red recorded in `record.md` step 5 (`tests-red-before-repin.log`: 25 failed + 8 errors post-build, pre-re-pin); green targeted 8-file run exit 0. Deviations recorded by the lane: `repo_copy` skip-missing guard (committed conftest has **no** guard — net diff vs `0e3f9b56` is the `pinned_clock` line only, verified) and 19 `test_build_scores.py` failures left open (subsequently fixed by the follow-up lane; committed file passes in my full run).

## B. Test re-pins

Read every hunk of `git diff 0e3f9b56 811419cc -- tests/` (21 files, 1933 diff lines). No test was skipped/xfailed/deleted; no tolerance loosened in the `pytest.approx` sense. Most re-pinned literals verified equal to committed data (stamp, a15, 41/20/21 counts, methodology 3.12.0, routes 275/asOf 2026-12-26, bugHuntScale 213.7, tb4 63/60/27, previous pin v3.13.0 8/38·14/38·29/38, price-records E377 set, Luna banded refs). The `followup-tests-2.md` table (45 rows) correctly covers its 16 files, but the full diff also contains `test_build_scores.py`, `test_site_viewmodel_golden.py`, `test_draft_figures.py`, `test_e4c_release.py`, `conftest.py` documented only in `record.md` step 5 / `followup-tests.md` — O7-adjacent documentation scatter (folded into O7).

However, several hunks weaken or change intent while both follow-up docs claim "No assertion was weakened…" — see O1–O6. Assert counts: `test_emit_docs_main.py` 166→162, `test_site_viewmodel_golden.py` 218→217.

## C. VulcanBench note fix

- Derivation: `valuerank/site/viewmodel.py` `_load` now reads `swe_tracks.json`; `_vulcan_partial_sentence()` derives clauses from records with `leaf=vulcanBench`, `tasks<23`, roster membership and `combinedTimeoutsZero` present; `_benchmarks` splices it in. Verified against data: only `muse-ember-1-1` (tasks 22, zero figure 84.5848) qualifies; `gemini-4-neon` (22 tasks) has no such figure; no `gpt-6-luna-xhigh` record exists in any leaf.
- Red/green reproduced in scratch: restored `0e3f9b56:valuerank/site/viewmodel.py`, ran `pytest tests/test_site_viewmodel_units.py::test_the_vulcanbench_note_states_the_recorded_timeouts_as_zero_figure` → **FAILED** (`AssertionError: 'Muse Ember 1.1 (max)' in "…GPT-6 Luna (xhigh) is judged on 21 of 23…(71.94)…"` at `tests/test_site_viewmodel_units.py:391`); restored fix → **1 passed**.
- Published: recomputed note == `site/data/benchmarks.json` note == `site/benchmarks/index.html` note (Muse Ember clause, 84.58; zero `GPT-6 Luna (xhigh)` / `71.94` in either file).
- Byte-identity: new static `LEAF_NOTES["vulcanBench"]` == old note with exactly the Luna clause removed (`old.replace(luna_clause, '') == new`, verified programmatically); published = static with the derived clause spliced before "Its published standard error".

## D. Suite state at `614215eb` (scratch extract)

- Python: `/Users/shafqat/projects/valuerank-refresh/.venv/bin/python -m pytest -q -o addopts="" -p no:cacheprovider` → **1 failed, 2372 passed, 2 warnings** (2373 collected, 204s). Sole failure `tests/test_tb4_20261227.py::test_tb4_20261227` — `FileNotFoundError: data/tb4-scrape.json` (O9). Copying the worktree's ignored file into scratch makes that test pass (`1 passed`), so in the real worktree the count is 2373 passed / 0 failed.
- JS (in scratch): `NODE_PATH=/Users/shafqat/projects/valuerank/node_modules npm run test:js` → **372 pass, 0 fail, 21 suites**, 100% coverage.

## Objections

1. **Tautological assertion replaces a pinned leaf value** (`tests/test_site_viewmodel_golden.py`, `test_model_document_leaves_components_routes_and_scenarios`). Old: `frontiercode["value"] == pytest.approx(0.4063, abs=1e-4)`. New: `frontiercode["value"] == pytest.approx(frontiercode["value"])` — true for any value. Same hunk: `assert "GPT-6.1 Sol" in leaves["bugHunt"]["evaluatedVariant"]` → `assert leaves["bugHunt"]["evaluatedVariant"]`, and bugHunt value 109.6 pin → self-referential `100 * leaves["bugHunt"]["value"] / 213.7`. The absolute source-value pins are gone; only normalized==z remains. **Severity: Medium.**
2. **Routed-branch weakening** (`tests/test_bug_hunt_plan_pricing.py`, `test_ember_1_1_priced_at_cost_over_lower_bound`, followup-tests-2 #4). Old asserted for every Ember row: `modelId`, exact owner-reading `routeId`, grade `reports`, O234 flag. New drops `modelId` entirely and branches on `routeId`, with disjunctive escape hatches (`… or "donor" in routeId or grade=="assumption"`; flags `any(E372…) or "E372" in planLabel`). Data-verified today (max=owner-reading/reports, high/xhigh=assumption), but the assertion surface is materially wider than claimed. **Severity: Medium.**
3. **Vacuous-or assertion** (`tests/test_site_viewmodel_golden.py`, `test_plans_document`). Old pinned `claude-opus-5-5` measuredOnly status + `workload-unmatched` flag. New: subject absent ⇒ `opus56 is None or opus56["measuredOnly"]["status"] == …` passes without testing the property. **Severity: Medium.**
4. **Evidence equality scoped to a subset** (`tests/test_e366_banded_valuation.py`, `test_registered_records_match_the_archived_provider_pages`, #8). Full registry==evidence equality replaced by subset equality (registry's new E377 Astra record exempted). Direction "evidence matches registry" still asserted and the exact 5-id set is pinned in `test_e4c_release.py`, but this test alone no longer fails on extra registry records. **Severity: Low.**
5. **Equality-to-window change** (`tests/test_owner_measurement_route.py`, #29). `evidenceDate == day` → `evidenceDate == date(2026,12,17) < day`. Exact date is now pinned (stronger there), but the "dated on the cutoff day" property the test name states is no longer asserted; freshness-window semantics only. Disclosed in the table. **Severity: Low.**
6. **Conditionalised banded-token assertion** (`tests/test_e4c_release.py::test_banded_rows_are_anchor_references_and_fable_52_is_not`). `impliedBandTokens` truthiness now asserted only `if appliedRecord` (verified: Luna-low flat, medium/high applied in committed data), and the row list shrank 9→3 (justified by departed cohort). A future unapplied row silently skips the token check. **Severity: Low.**
7. **Deleted golden assertion + intent inversions not flagged as such.** `test_emit_docs_main.py` drops `rows["GPT-6.2 Astra (max)"][9] == "ChatGPT Pro 500 $500 · common GPT assumption (10.772×, assumption)"` with no replacement (file assert count 166→162) and followup-tests-2 #12 does not mention the deletion; `test_o223_review.py::test_the_committed_log_sets_the_cutoff_by_its_latest_staged_search` keeps its name while now asserting the opposite scenario (freshness check, not the staged search, sets the cutoff). Also the #42 zero-cost `continue` in `test_terminal_bench_plan_pricing.py` drops cohort-parity coverage for zero-cost rows. **Severity: Low** (each disclosed or data-forced, but "intent unchanged" is inaccurate).
8. **Changelog links to departed pages.** `site/changelog/index.html` contains `href="/models/<slug>/"` for all 7 departed slugs checked (haiku-5-5×3, opus-5-5, gemini-4-carbon, gpt-6-1-sol-medium, gpt-6-luna-xhigh) — 404s. All other pages are clean (41 live targets, verified by full href scan). The changelog already linked 16+ historically departed slugs at `0e3f9b56`, so this is a pre-existing pattern; strictly against criterion A ("no live page links to them") it fails for the changelog page. **Severity: Low.**
9. **Full Python suite is not green from the committed tree alone.** `tests/test_tb4_20261227.py:9` reads `data/tb4-scrape.json`, which is gitignored (`.gitignore:47`) and untracked at `614215eb` (present only in the owner's worktree, sha256 `edb7d18a…` matching `data/tb4.json`'s `captureSha256`). Archive-extract run: 2372 passed, 1 failed (above). A fresh clone/CI checkout fails this test. Pre-existing (test added in `d471b21b`), not introduced by these lanes, but criterion D as stated ("0 failures at `614215eb`") is not met. **Severity: High** for D; root cause predates 7.2b.
10. **Build evidence not committed.** `regen.log`/`e184.log`/`refreeze.log` cited in `record.md` are gitignored and absent from `614215eb`; `CHECK_OK` at build time rests on `record.md`'s transcription (I independently confirmed `draft_figures check` passes and 229 figures on committed data). **Severity: Low.**

## Lane assessments (Assessor)

- **7.2b build lane (`record.md`, step-5 re-pins): Adequate.** All A criteria verified from committed data; failures disclosed rather than hidden (19 `test_build_scores` failures, guard deviation). Deductions are O1/O3/O6 (its step-5 hunks) and O10.
- **Test re-pin lanes (`followup-tests.md`, `followup-tests-2.md`, `811419cc`): Inadequate** against their own stated criterion. The work is data-verified and lands a green suite, and the root-cause table is otherwise accurate, but O1–O7 contradict the blanket "no assertion weakened, skipped, xfail-ed or deleted" claim in both follow-up docs.
- **VulcanBench lane (`0dee6868`): Adequate.** Exemplary red→green (reproduced), clause genuinely derived from `swe_tracks.json`, rest of note byte-identical, published outputs match recomputation, departed pages removed.
- **Suite-state claim (D): Inadequate as stated.** JS 372/0 confirmed; Python is 2373/0 only in the real worktree with the ignored scrape file present — 2372/1 from `614215eb` alone (O9).

## Open questions for the Orchestrator

1. Should `data/tb4-scrape.json` be committed (or the test made to skip/absent-tolerant) before 7.5/CI? (O9 — blocks any clean-checkout gate.)
2. Should the changelog's historical model links be left as 404s (pre-existing pattern, O8) or stripped/retargeted for departed slugs?
3. Accept O1–O7 as disclosed intent changes, or require restoring absolute pins (e.g. Fable-high frontierCode/bugHunt literals, Ember `modelId`) in a small follow-up?

<!-- tool calls: {"bash": 66, "ctx_read": 4} -->
