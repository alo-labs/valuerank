# Verdict: round-2 fixes (commit f86cdca2, diffed against ddd6c5b3)

Verifier (Ember 1.1 Max, read-only). Scope: `git diff ddd6c5b3 f86cdca2` (103 files) against
t-val-r2.md (accepted val #1, #2, #3, OQ2; rejected val #4, OQ3) and t-vl-r2.md (accepted C2 record
fix; C1 deferred; rejected C3, C4, OQ2, OQ3). Data integrity confirmed first: `data/scores.json`,
`data/ranking_summary.json` and `data/figures.json` are byte-identical across the diff (sha256checked);
figures.json has 230 keys. Only two files under `valuerank/` changed: `site/viewmodel.py`,
`site/changelog.py` — exactly the two emitter files the accepted fixes name.

## Per item

| Item | Verdict | Evidence |
|---|---|---|
| Val #1 — listed-row indicative coverage in ranking tables + roster (Medium, ACCEPT) | **PASS** | `valuerank/site/viewmodel.py:524-529` (in `_track_bundle`, after `entries = …` at :523): for roster models with no row in that track's section and an id in that section's `listedIndicative`, only `entry["coverage"]` is replaced, via the new shared helper `listed_coverage` (:314-323, `pct = round(100*coverage, 2)`, `costAvailable` from `api.costUsd`, `missing` via `leaf_label` :308-311) which `_model_doc` now also uses (:891, replacing the inline copy) — the triage's "one helper" requirement. Roster `coveragePct` reads `m["coverage"]["pct"]` (:1262, :1368), so it follows automatically. JSON-level check (python3 -I over git-show output): in each of `rankings.json` / `rankings-max.json` / `rankings-aicd.json` the *only* differing key between ddd6c5b3 and f86cdca2 is `coverage` (21 / 36 / 31 models — exactly the listedIndicative counts 21/36/31), and every listed, non-row model matches `round(100*listed.coverage, 2)` with zero mismatches; rank/overall/grade/rankingEligible untouched (e.g. claude-opus-5-6: 0.0→90.0 common, 74.69 max, 76.67 aicd, grade still "missing", rank/overall null). |
| Val #2 — changelog v3.14.0 departures split (Medium, ACCEPT) | **PASS** | `valuerank/site/changelog.py:53`: "11 configurations leaving the ranking: six left the cohort under O145 (Claude Haiku 5.5 (three efforts), Claude Opus 5.5, GPT-6.1 Sol (medium), GPT-6 Luna (xhigh)), and five stay one more release as listed stubs with no AA leaves (GPT-6.1 Sol, GPT-6.2 Astra (four efforts); E370)" — verbatim the text t-val-r2 prescribes, split 6/5 matching the data (6 absent from `scores.json` models, 5 present and in `v3.listedIndicative`). Regenerated `site/data/changelog.json` carries it; all other versions byte-equal. |
| Val #3 — Bug Hunt unit (Low, ACCEPT) + lost-edit defect | **PASS** | `valuerank/site/viewmodel.py:89`: `LEAF_INFO["bugHunt"]["unit"]` is now "bugs fixed (planted plus unplanted; scored as % of the board's best planted plus best unplanted, O163, O170)" — not %-prefixed, names the bug count, keeps O163/O170. The re-applied edit is present at HEAD. `grep -rl "best unplanted bugs fixed" site methodology.md data` → no file carries the old string; the new string appears in the regenerated model pages, `site/data/benchmarks.json`, `site/data/benchmarks/index.html` and `methodology.md:129` (same text, emitted from the same unit). Model-page JSON diff is only `/dimensions[]/unit` ×2 per page. The new unit test passes (below). |
| Val OQ2 — Anthropic stage-4 O222 question recorded (Low, ACCEPT, record only) | **PASS** | `research/2026-12-27-refresh/release/decision-list-draft.md:8`: non-blocking question added under "Waiting on the owner", worded as a question ("Accept it for v3.14.0, or re-run it headless before the next release?"), explicitly not reclassifying the Decisions-taken entry — exactly the triage's required form; O222 is not amended on our own authority. |
| Val #4 (REJECT) — hero "covers 41 … and ranks them" | **PASS (nothing applied)** | `site/index.html` diff is the Bug Hunt unit string only; hero text unchanged. |
| Val OQ3 (REJECT) — changes-r249 tool title argument | **PASS (nothing applied)** | No code change to the r249 diff tooling in the diff. |
| V-loop C2 (Low, ACCEPT, record correction) — `decision-list-draft.md:97` revert-set bullet | **PASS** | The 03:55Z bullet now states the adfcc9d0 revert trial verbatim as t-vl-r2 prescribes: 7523d824/cc3fb87b/33441daa clean; d5178b1b conflicts in code (`valuerank/site/changelog.py`) and docs (draft-r249.src.md, CSV, rehearsal record add/add, decisions.md modify/delete); 8b54a533 conflicts in code (`valuerank/value_v3.py`) and docs (methodology.md, draft-r249.src.md, notes/decisions.md, CSV, `tests/test_clip_gate_valuation_outside.py` modify/delete); "hand-resolved revert of code and docs, then a re-plan, a re-render and a full verify". The false "(code auto-merges)" is gone. Doc-only; no code/test claim attached. |
| V-loop C1 (Medium, ACCEPT, deferred to final release head) | **PASS (deferral respected, not failed)** | No `verify-cloud-f86cdca2.md` (or any new verify-cloud record) exists in `release/real-7.2b/` (latest is still `verify-cloud-7523d824.md`), and `s75-mac-light.md:5` is untouched — the diff contains no verify-cloud/s75 change, so nothing records the deferral as done. Per instructions, not a failure. |
| V-loop C3/C4/OQ2/OQ3 (REJECT) | **PASS (nothing rejected applied)** | No CSV dedup, no commit-subject "(owner-pending)" edits, no B-path staffing record, AGENTS.md untouched. (The 5 appended `subagent-model-scores.csv` rows are routine lane run-scores, not a C3 dedup change.) |

## Check (4): override scope — PASS

`viewmodel.py:528` gates on `source["id"] not in rows and source["id"] in listed`, where `rows`/`listed`
come from the same per-track section `v3` (:506, :511, :526). Ranked rows never take the override;
non-listed unranked rows keep `_entry`'s hard-coded 0.0/every-leaf-missing (:353). Only the `coverage`
key is assigned (:529). JSON diff confirms no other key changed for any model in any of the three
rankings files.

## Check (5): E380 rule text — PASS

The E380 sentence in `changelog.py` is byte-identical between ddd6c5b3 and f86cdca2 (extracted and
compared); the only changelog.py change is the v3.14.0 departures clause. E380 remains "owner pending"
at `decision-list-draft.md:7`; nothing in the diff marks it decided.

## Check (2): assertion table (every changed/removed assertion in tests/)

| # | Location | Change | Justification | Weakened? |
|---|---|---|---|---|
| 1 | `test_site_viewmodel_golden.py:156` (in `test_roster_has_41_models…`, now :130, signature gains `v3` fixture) | Old: `assert model["grade"] == "missing" and model["coverage"]["pct"] == 0.0` for every non-eligible trailing row. New (:159-167): grade still asserted "missing" for all; pct asserted per-row from the data — listed rows must equal `round(100*entry.coverage, 2)`, `missing` must equal `[ALL_LEAVES[k].label for k in entry.missing]`, `costAvailable` must match `api.costUsd is not None`; rows absent from `v3.listedIndicative` must still be 0.0 with every leaf missing. | Follows directly from accepted val #1 (behavior change); the expected values are recomputed from `data/scores.json`, not copied from the viewmodel helper. Net stricter: 0.0-only becomes exact pct + exact missing-list + exact costAvailable for listed rows, and keeps the old strict 0.0/every-leaf assertion for non-listed rows. | No |
| 2 | `test_wbs6_docs_2026_12_27.py:82-88` groups in `test_changelog_v3140_note_names_the_departures_and_the_unranked_frontier` | Old groups keyed off all `removed`: "GPT-6.1 Sol" = slugs starting `gpt-6-1-sol` (2 ids, asserted "(two efforts)"), "GPT-6.2 Astra" over removed. New: groups keyed off the recomputed `left`/`stubs` split — `left` gets "GPT-6.1 Sol (medium)" (exact slug `gpt-6-1-sol-medium`), `stubs` gets bare "GPT-6.1 Sol" (`gpt-6-1-sol` only) and "GPT-6.2 Astra" (4 stubs); plus new split assertions (:75-81): (6,5) counts, "six left the cohort under O145", "five stay one more release as listed stubs with no AA leaves", stubs ⊆ listedIndicative, left ∩ listedIndicative = ∅; plus the explicit stub-clause pin at :99. | Follows from accepted val #2 and the data change it describes (model-level split recomputed from committed `scores.json` + changelog `removed`). The old "(two efforts)" assertion encoded the false statement being fixed; it is replaced by a stricter, data-derived split pin, not deleted. | No — old false pin replaced by stricter pins |
| 3 | `test_wbs6_docs_2026_12_27.py:113-138` (new test) | New `test_changelog_v3140_note_distinguishes_leaving_the_ranking_from_leaving_the_cohort`: asserts "leaving the cohort" absent, "leaving the ranking"/"listed stubs"/"no AA leaves" present, (6,5) split recomputed, stubs ⊆ listedIndicative and left ∩ = ∅, "GPT-6.1 Sol (medium)" and the bare-stub clause present. | Triage-prescribed red test for val #2 (t-val-r2: "must not contain 'leaving the cohort', must contain 'leaving the ranking' and 'listed stubs'"). | No (addition) |
| 4 | `test_site_viewmodel_pages.py:302-350` (new test) | New `test_listed_models_show_their_indicative_coverage_in_every_ranking_table_and_the_roster` over committed data for all three tracks: listed rows get exact pct/missing/costAvailable with rank/overall null, rankingEligible False, grade "missing"; non-listed rows stay 0.0/all-missing; pins claude-opus-5-6 (90.0 / [VulcanBench…] / True; max ≈74.69 missing LiveBench 2.0 Overall + VulcanBench; aicd ≈76.67, 3 missing), model-page coverage == table coverage, roster coveragePct == 90.0. | Triage-prescribed red test for val #1, slightly stronger (all tracks, all listed rows, roster). | No (addition) |
| 5 | `test_site_viewmodel_units.py:505-510` (new test) | New `test_bughunt_unit_names_bug_count_not_percentage`: unit must not start with "%", must contain "bugs fixed" and "O170". | Triage-prescribed red test for val #3 (also covers the re-applied lost edit). | No (addition) |

No assertion was skipped, deleted without replacement, or loosened (`-k`-style deselection: none; the
diff contains no removed test function).

## Check (3): each new behaviour has a failing-without-it test — PASS (by reasoning over the diff)

- Val #1: without the :524-529 override, listed rows return pct 0.0/all-missing from `_entry` (:353) —
  new pages test (exact pct/missing/costAvailable per track, `checked >= 3`, opus pins) and golden
  :164-167 both fail. The roster assertion (coveragePct 90.0) fails without the override since it reads
  the same entry.
- Val #2: without the changelog rewording, the new wbs6 test fails on `"leaving the cohort" not in note`
  and the recomputed (6,5)/stub-membership assertions fail against the old note (old note has no
  "listed stubs" clause and names "GPT-6.1 Sol (two efforts)").
- Val #3: without the unit edit, the units test fails on `startswith("%")`; golden/pages tests that
  render units would also surface it.
- OQ2 / C2: record-only changes; t-val-r2/t-vl-r2 both prescribe no red test for these, and none was
  added — consistent with the triage.

## Check (6): targeted tests

Command: `.venv/bin/python -m pytest tests/test_site_viewmodel_golden.py tests/test_site_viewmodel_pages.py tests/test_site_viewmodel_units.py tests/test_site_viewmodel_edges.py tests/test_wbs6_docs_2026_12_27.py tests/test_emit_docs_units.py tests/test_draft_r249.py tests/test_draft_figures.py -q -o addopts="" -p no:cacheprovider`

```
........................................................................ [ 28%]
........................................................................ [ 56%]
........................................................................ [ 85%]
.....................................                                    [100%]
253 passed in 11.04s
```

Notes (non-failing): the `methodology.md` Bug Hunt cell changed to the same new unit text — the
emitted counterpart of the viewmodel LEAF_INFO change, not an extra fix; `subagent-model-scores.csv`
gained 5 routine lane-score rows (no code consumer; not the rejected C3 dedup).

**Verdict: PASS**
