# WBS 4.3 report — plan registry apply

## Files changed (owned only)

- **New** `research/2026-12-27-refresh/plan/apply_plan_registry.py` (e4c pattern; idempotent, dedupe on ids/keys)
- **New** `tests/test_plan_registry_20261227.py` (31 tests; still 31 after Fixer round 1: one deleted, E379 split in two)
- `data/plan_cost_routes.json` (written by the script; `plan_reports.json`/`price_records.json` untouched — no price record was required, see deviations)
- `valuerank/value_v3.py` — only the `check_freshness` list-of-dicts guard (diff verified: 3 lines)
- `research/2026-12-27-refresh/plan/kimi/reports.json:99` — one word only (requirement f)
- **New** `research/2026-12-27-refresh/notes/wbs4.3-notes.md`

## Red → green

Tests written first. Red command: `.venv/bin/python -m pytest tests/test_plan_registry_20261227.py -q` →
**28 failed, 3 passed** [CORRECTED in Fixer round 1: one of the 3 passes was a vacuous test, now deleted (O-5); the count is 28 failed, 2 passed over the 30 non-vacuous tests] on the pre-apply registry, each for its behavioural reason (guard test failed with `TypeError: string indices must be integers` at `value_v3.py:861` — the exact failure E375 names; the 3 passes were the donor-resolution guard, E379's designed red-half, and one conditional sub-assert disclosed below). After the apply: **31 passed**.

## Idempotency proof

First run (on the committed HEAD registry): `addedEntries 5, addedRecords 8, addedRoutes 36, cautionedNow 53, routes 239→275, splits 52→60, searchLog 12→17`. Second run: all counters 0, `sha256 data/plan_cost_routes.json` unchanged (`156f61ac…`), `git diff -- data/plan_reports.json` empty (0 lines).

## Every PLAN 4.3 write — verified by test (all PASS)

**Search log** (`test_anthropic56_entry…`, `test_fable_haiku_staged_entry…`, `test_kimi_and_opencode_staged_entries`, `test_freshness_entry_shape_and_dates`):
four staged entries added (anthropic-56 with `freshnessCheck`/`changesFound` stripped in-script; hashed sources untouched — `git status` clean there; anthropic-fable-haiku; kimi; opencode-go) plus the all-provider freshness entry (`freshnessCheck: true`, `stages: []`, `changesFound` = 5 E375 dicts; availability findings in `logged[]`). `searchCutoff`/`asOf` = D = **2026-12-26** read from plan/freshness fetch stamps; `reportingWindow` = 2026-12-01..**2026-12-31** (requirement g). Fable/Haiku `cell_search_dates` equals the entry's `searchedOn` for all six cells.

**Typed records in `partitionSplits`** (`test_profile_records…`, `test_kimi_record_splits…`, `test_opencode_records_flag_only…`): +8 — three Claude 2026-12-21 (`meterFamily: Claude`; limit benign, reset no direction, availability flag-only; lane's `favourable (temporary)` never copied, `check_directions` passes), Kimi limit 2026-12-26 benign provider-only (requirement c; `applies()` true for every distinct Kimi plan in plan_reports; kojimako stays partition 1, synthetic 2026-12-27 report → 2), OpenCode Argon adverse (`plans: [OpenCode Go]`, `modelIds: [gemini-4-argon]`) and Kimi benign (`modelIds: [kimi-k3-1-pro]`), Muse availability 2026-12-16, Google Helium availability 2026-12-18. Only (a)+(b) in `changesFound`; (c) in notes.
- Requirement **a**: `proposeToRegistry:false` skipped generically (`propose_ok`); `anthropic-fable-pro-credits-only-confirmed-2026-12-27` appears nowhere in the registry (`test_propose_to_registry_false…`).
- Requirement **b**: `opencode-go-deepseek-flash-1214-relabel` and `opencode-go-hy41-flash-o8-disposition` omitted from `partitionSplits`/`changesFound` by id (`test_label_only_records…`).

**Routes** (+36):
- E371: 27 Claude 5.6 Wokey assumptions (9 aa_mapping ids × Pro/Max5x/Max20x, field-for-field on `claude-max5x-claude-fable-5-1-common-wokey-assumption`, `evidence_grade` = assumption, selected for every 5.6 configuration) — `test_e371_routes…`
- E372: 2 Ember clones (10.92/$546, `user_assumption`/`owner_measurement` source, no report-pair fields, own labels/notes; `plan_routes.evidence_grade`, `site.route_grade` and `publication.plan_evidence_label` all assumption/"Provisional assumption"; `check_same_model_routes` not engaged) — `test_e372_clones…`
- GPT-6.3 Astra low ×4 (sibling field-for-field, notes rewritten naming only `gpt-6.3-astra-low`, `checkedOn` pinned to D, selected on all four ChatGPT plans) — `test_astra_low…`
- E378: 3 Muse Go routes ($60/6.0, `planPriceUsd: 10`, `provider_dollar_limit`, Muse `openCodePrices`/`aaListPrices` `$0.07/$0.35/$0.002` from the archived AA capture, region caveat quoted, no Kimi string in any field; Muse Code Power still wins 11.48/10.92 with Go 6.0 as alternatives) — `test_e378…`
- E375 updates: Argon $15/1.5 (no flags, fresh, label not denied, no live $30/3.0/2026-11-30 text), Kimi Go $60/6.0, DeepSeek 1017 supersession note kept at 2026-11-11 (possibly-superseded), 11 confirmed Go routes re-captured fresh, every live `provider_dollar_limit` route equals the archived API `go` value through the test's id map (DeepSeek 1017 excluded by name) — `test_go_limits…`, `test_argon…`, `test_kimi_go…`, `test_confirmed_go…`, `test_deepseek1017…`
- Requirement **d**: no Hy4.1 route, no Go Plus/Teams route — `test_no_hy41…`

**Caution lines** (`test_wokey_caution_rule_set_exact`): **53 pre-existing** Wokey-derived routes cautioned on first run (3 O235 + 50 followers, by the E375 rule; final cautioned set 80 incl. E371), no SemiAnalysis/`controlled_account_workload_projection` route among them. SemiAnalysis flags stand (2026-09-28; blocking 2026-10-09 Pro / 2026-10-07 Max) via `check_change_records`. Every `donorRouteId` resolves.

**E379** (`test_e379_red_admission_then_stamp_passes`): red half asserted on today's registry first (widened window → E194 raise; `evaluate` cells have no passing cell for the three keys → O81 raise); after the stamp both pass, multiples stay 11.72/8.19/27.93, 7 reports stamped `2026-12-03`.

**O130 reread**: `{readOn 2026-12-26, sha256 b3a07ebe…, fetchedAt 2026-12-26T23:45:56Z}`, deduped on readOn+sha256 — `test_semianalysis_reread_record`. 29/31-day window fails — `test_window…`. Guard: string `changesFound` → `ValueError`; legacy string entries (2026-11-26/12-02/12-17) still pass — `test_check_freshness_string_changesfound_guard`.

**Counts**: Wokey-cautioned routes found 53 (pre-existing rule set) → 80 applied; routes added 36; partitionSplits added 8.

## Suites

`.venv/bin/python -m pytest tests -q -k "plan or route or freshness or admission or report"` →
**23 failed, 718 passed, 4 errors**. Classification (verified by swapping the pre-apply registry back in — failures reproduce identically): other lanes' in-flight data (`frontierPhysics` KeyErrors, cohort/stale-scores class incl. the brief's known `test_value_v3` manifest lane) — **not mine**. Two failures are intentional 4.3 consequences for WBS 6/7 to update: `test_o235…::test_every_anthropic_transfer_stores_its_donors_multiple` (counts 59 → now 86 = 59+27 E371) and `test_owner_measurement_route…::test_route_is_fresh_at_the_release_cutoff…` (pins the old 2026-12-17 cutoff). `test_o223_review` freshness-cutoff-setter tests read the log's latest date (now the new entries) — same WBS 6/7 class. ~~No other failure is attributable to this lane.~~ **[CORRECTED in Fixer round 1: false; see "Fixer round 1 corrections" below, which lists every 4.3-caused failure.]**

## Deviations (documented in the lane note)

1. Kimi Go record keeps the lane's three Go plans (E375 narrows only Argon; test pins both). 2. Availability records carry no `direction` (E375 names none; only limit/price/credit are direction-checked). 3. `validUntil` kept as basis text per "kept only as a note". 4. No price record (4.3's "any" is conditional; lanes proposed none; 3e owns price_records). 5. Requirement **f** done: kimi/reports.json:99 "six"→"five" (only plan/ edit). 6. Mid-lane test corrections where my first assertions contradicted the plan (E371 `numeratorKind` = template's `applied_estimate`; Argon's single dated "(was $30…)" sentence; D from fetch stamps) — inline-commented, none weakened below the plan. One conditional sub-assert (`test_consumer_opus55_clones…`) proved vacuous (that id does not exist); exact-set coverage is carried by `test_wokey_caution_rule_set_exact`.

## Open questions

- WBS 6/7: update the two count/cutoff tests above and the `test_o223_review` cutoff-setter expectations for the new log dates.
- If the build day moves off 2026-12-31, re-run the script (window/searchCutoff are constants/derived here) per 4.3's re-run rule.

<!-- tool calls: {"ctx_read": 7, "ctx_ls": 1, "bash": 57, "write": 3, "edit": 7} -->


## Fixer round 1 corrections (2026-12-27, Sonnet 5.5 high; objections O-1, O-2, O-4, O-5, O-6; O-3 rejected, untouched)

Corrected above: the "No other failure" sentence (false) and the red-run count (it included the vacuous test). Nothing else above was rewritten.

### O-1 — all 4.3-caused test failures (no test edited; WBS 6/7 owns them)

Method: ran the five test files below against the working tree and against a copy of the tree with the committed `data/plan_cost_routes.json` (sha256 2eb86239…). Eight tests fail only on the applied registry. Three others fail on both (other lanes' data): `test_site_viewmodel_golden.py::test_entries_reproduce_the_v3_rows_exactly`, `::test_methodology_page`, `test_o223_review.py::test_plan_aicd_rows_count_only…` ("coverage does not close: 29 ranked + 9 != cohort 41").

| # | test (failing assert) | cause in 4.3 | expectation change |
|---|---|---|---|
| 1 | tests/test_o235_claude_wokey_routes.py::test_every_anthropic_transfer_stores_its_donors_multiple (:213, `86 == 48+9+2`) | E371 +27 Anthropic transfers | 59 becomes 86; the next assert (`repointed == 48+2`, :215) also needs 50+27 = 77 (not reached today) |
| 2 | tests/test_owner_measurement_route.py::test_route_is_fresh_at_the_release_cutoff_and_flagged_dated_after_it (:64, `2026-12-17 == 2026-12-31`) | release day now the window end 2026-12-31 | the evidence date stays 2026-12-17; re-pin `evidenceDate == day` |
| 3 | tests/test_o223_review.py::test_the_committed_log_sets_the_cutoff_by_its_latest_staged_search (:83, `2026-12-17 == 2026-12-26`) | searchCutoff is the new freshness entry's 2026-12-26 | latest staged search 2026-12-17, cutoff 2026-12-26 set by the freshness check |
| 4 | tests/test_o223_review.py::test_a_freshness_check_after_the_latest_staged_search_is_named_as_the_cutoff_setter (:98, `2026-12-17 == 2026-11-26`) | fixture drops the entries on the cutoff day, now the freshness check itself | rebuild the fixture on the new cutoff; latest staged is 2026-12-17 |
| 5 | tests/test_o223_review.py::test_a_freshness_check_no_later_than_the_staged_search_is_not_named (:124, `2026-12-17 == 2026-12-03`) | same as 4 | same as 4 |
| 6 | tests/test_bug_hunt_plan_pricing.py::test_ember_1_1_priced_at_cost_over_lower_bound (:139; rows :140, :143) | E372 clones price Ember high/xhigh | a changed expectation, not a number: max keeps routeId `muse-code-power-muse-ember-1-1-owner-reading` at grade "reports"; high and xhigh take `muse-code-power-muse-ember-1-1-{high,xhigh}-assumption` (modelId `muse-ember-1-1-{high,xhigh}`, 10.92) at grade "assumption"; re-check the O234 flag assert (:144) for the clones |
| 7 | tests/test_site_viewmodel_golden.py::test_plans_document (:374, `asOf` `2026-12-26 == 2026-12-17`) | D moves asOf; +36 routes | asOf "2026-12-26" (then whatever 7.2 re-pins), routes 239 becomes 275; re-check candidates (29) |
| 8 | tests/test_site_viewmodel_golden.py::test_plans_document_carries_upstream_and_allowance_evidence (:606) | E372 clones join the Muse entry | Muse `routeIds` gain the `-high-assumption` and `-xhigh-assumption` clones beside the owner reading |

The Triager listed seven; the comparison also finds #3, so the set is eight. The Executor's earlier list of four was incomplete. The same table is in `notes/wbs4.3-notes.md`.

### O-2 — Argon note without the old amount

- Test (`tests/test_plan_registry_20261227.py::test_argon_route_rewritten_clean`): deleted the `body = text.replace("(was $30 …)", "")` carve-out; the assert is now `"$30" not in text and "50% off" not in text and "2026-11-30" not in text` plus `"= 3x"`/`"3.0x"` on the full route text.
- Red, before the script change: `.venv/bin/python -m pytest -q tests/test_plan_registry_20261227.py -k argon` → `FAILED … assert ('$30' not in 'opencode-go...')`, the output showing `(was $30 at the 2026-11-11 read; …)` in the notes. Intended reason.
- Script (`apply_plan_registry.py`, Argon `notes`): "(was $30 at the 2026-11-11 read; adverse limit change, …)" → "(adverse limit change from the 2026-11-11 read, first seen 2026-12-26, typed record in partitionSplits)". The script assigns `notes` with `update()`, so a rerun replaces, never appends. No "30 dollars" spelling.
- Green: script run once (first run: all counters 0, one string rewritten), then again: sha256 `data/plan_cost_routes.json` ec244baf…2a497 equal across both runs; `git diff -- data/plan_reports.json` empty. Before/after diff (leaf by leaf, `/private/tmp/routes_before.json` vs now): exactly one changed leaf, `routes[160].notes` (Argon). Whole file: 31 passed.

### O-4 — E379 test split

- Replaced `test_e379_red_admission_then_stamp_passes` with `test_e379_stamped_reports_pass_window_and_routes` (asserts the seven reports carry `admittedOn == "2026-12-03"` unconditionally, then the window check, `check_routes`, and 11.72 / 8.19 / 27.93) and `test_e379_unstamped_reports_stop_the_build` (deep copy with `admittedOn` removed: E194 raise, no passing cell, O81 raise).
- Red: in `/private/tmp` (since removed), a copy of the repo's `data/plan_cost_routes.json` with every `admittedOn` removed: `pytest -k e379` → `FAILED test_e379_stamped_reports_pass_window_and_routes … assert all(rep.get("admittedOn") == "2026-12-03" …)`, `1 failed, 1 passed` (the second test passes there, as it should: it removes the stamps itself).
- Green on the real registry: both pass (file: 31 passed).

### O-5 — vacuous test deleted

Deleted `test_consumer_opus55_clones_carry_wokey_caution`. Red-run claim corrected: 28 failed, 3 passed over 31 tests included that vacuous pass; over the 30 real tests it was 28 failed, 2 passed (donor-resolution guard and E379's old red half). `test_wokey_caution_rule_set_exact` keeps covering the behaviour.

### O-6 — unit check of propose_ok

Replaced the synthetic-twin registry asserts in `test_propose_to_registry_false_is_skipped_generically` with: load the script via `importlib` (`apply_plan_registry`, no side effect at import), a deep copy of the lane record with a new id: `propose_ok(twin) is False`; after deleting the flag: `is True`. Mutation check (scratch copy in /private/tmp with `propose_ok` returning True always): the test fails at that assert; real script: passes.

### Count note

Acceptance said 30 tests after O-5; the O-4 split adds one, so the file runs **31** (all pass). This is not a failure; the Triager's 30 did not count the split.

### sha table (after this round)

| file | sha256 |
|---|---|
| data/plan_cost_routes.json | ec244baf927e2fa5ebd326f1c80a123471b45dcfbf2e8c56b56e020faa69a497 |
| data/plan_reports.json (unchanged; `git diff` empty) | dc0971b57143412f4462f85eb5f8759510051a91cd976f64ef1540739bdd9e01 |
| research/2026-12-27-refresh/aa/cohort.json | ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002 |
| plan/apply_plan_registry.py | 352b2b643fd787c7d54ef45a82c1b15385dae21ea8f4ee8cbd6128cccf227deb |
| tests/test_plan_registry_20261227.py | a004375a7c84684886a34eeaf15a1e4317632637009526424f224ef40b4e0c12 |

Incident disclosure (registry briefly reverted, restored): one early comparison sandbox in /private/tmp had `data/` symlinked to the real `data/`; writing the committed (HEAD) `plan_cost_routes.json` into it overwrote the real `data/plan_cost_routes.json` (sha256 2eb86239…, the pre-apply file) for roughly a minute at about 19:47-19:49 local on 2026-12-27. I noticed because the next script run printed `addedRoutes 36, addedEntries 5, addedRecords 8, cautionedNow 53` (a first-run profile), re-ran it, and the file came back byte-identical (ec244baf…; second run all-zero, equal sha). Any other lane that read `data/plan_cost_routes.json` in that window may have seen the pre-apply registry; the Orchestrator should know if a concurrent run failed oddly. All later comparisons used real copies (`rsync`, no symlinks into the worktree).

Housekeeping disclosure: while building a comparison copy of the tree I briefly created stray symlinks inside the worktree (`data/aa/aa`, `tests/tests`); I removed both and confirmed `git status` shows no trace of them. Nothing else outside the owned files was written.
