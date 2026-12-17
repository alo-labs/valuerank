# E4d report: repair the full-suite failures after the v3.13.0 build

Branch `claude/project-thread-kdy18n`. Cutoff unchanged: `2026-12-17T08:32:22Z` (no AA/board/web reads; no
gate/anchor edits; `releaseHold` untouched). No test skipped, xfailed, deleted or loosened: every changed
assertion keeps its original meaning, with post-cutoff scenarios moved to an explicit fixture clock
(2026-12-03) and committed-date behaviour asserted alongside. Mac verification was targeted only
(`/tmp/e4dvenv` CPython 3.12.13 + `/tmp/e4dvenv313` 3.13.12; the 4 named e2e tests in Chromium). The
Orchestrator's cloud full suites are the acceptance run.

## Per-failure report

### 1. `test_aa_reconciliation_paths::test_reconcile_reads_the_inventory_from_the_given_data_directory` — (a) stale literal
Cause: the test stamped `observedAt=2026-12-03`, now 14 days before the pinned clock, so `reconcile`
correctly returned `blocked` (7-day gate). Evidence: red excerpt `assert 'blocked' == 'reconciled'`;
`tests/conftest.py` pins `2026-12-17T08:32:22Z`. Change: stamp `2026-12-16T08:32:22Z` (1 day before the
pinned clock) and compute `ageDays` from that instant. The inventory-path and age assertions are unchanged
in meaning.

### 2. `test_bug_hunt_plan_pricing` (2 tests) and `test_terminal_bench_plan_pricing` (3 tests) — (a) stale expectations from the new cohort; parity logic extended, not weakened
GPT-6.3 Astra entered the cohort (38 configs) with O45 common-GPT routes in the registry
(`chatgpt-pro500-gpt-6.3-astra-common-gpt-assumption`, multiple 10.772 — verified in
`data/plan_cost_routes.json`), so board rows are priced on their own route. It has **no representative
Plan row** in `data/scores.json` `v3.planRows` (29 rows: GPT-6.3 is cohort but unranked in ValueRank,
missing leaves), which the old tests assumed impossible (`expected is None ⇒ plan is None`).
Evidence: red `GPT-6.3 Astra (max effort) - mean of 3 ... is not None`; cohort-no-representative set =
{gemini-4-carbon, gpt-6.3-astra{,-high,-medium,-persistent,-xhigh}, muse-ember, muse-ember-xhigh,
tencent-hy4-flash}. Changes: (i) in the parity tests, a cohort row with no representative is now checked
against the registry's own favourable selection (`route_candidates` + `favorable_selection`, the same
selection `planpricing.price_rows` uses): priced iff a route exists, with route id and comparison
multiple equal — a strictly stronger check than the old blanket null for routed models, and identical
(null) for Gemini 4 Carbon / Muse Ember which have no route; (ii) `test_rows_without_a_route...` now
asserts GPT-6.3 Astra (max) carries its own 6.3 route at 10.772 (still explicitly not a sibling transfer
from GPT-6.2; the other no-route rows remain null); (iii) Terminal-Bench counts updated to the committed
board: `pricedBasisRows 56` (cost>0), `planPricedRows 25`, `rowN 60` — verified against
`data/tb4.json` (60 rows) and `viewmodel.build_bundle(DATA).tb4`.

### 3. `test_build_scores::test_golden_outputs_match_committed`, `::test_module_entry_point_runs_main_and_exits_zero`, `test_publication_reproducible::test_offline_stages_regenerate_the_committed_publication` — (b) real defect: libm `pow()` nondeterminism
The committed `data/scores.json` was built on macOS (its scenario generator records Python 3.15.0;
regeneration on this Mac initially matched byte-for-byte, including under hash seeds and Python 3.13),
but the Linux cloud run first differed at byte 1462586 — inside `medianSeparation: 3.18047531694551` in
`rankSeparability`. Root cause: float `x ** 2` calls C `pow()`, whose last ulp differs between macOS and
glibc libm (measured here: `x**2 != x*x` for 265/200000 random doubles; `sqrt/+/*` are IEEE-exact).
`quality_sd`, `separation`, LiveBench variance, omniscience SD and the noise-margin scale all used `**2`.
Proof: replacing `**2` with `x*x` locally reproduced the exact cloud offset (`At index 1462586 diff:
b'0' != b','`) before the fix was applied to the committed bytes. Fix: `x*x` in `valuerank/value_v3.py`
(5 sites), `valuerank/diagnostics.py` (covariance allocation), `valuerank/cost_diagnostics.py` (HHI);
`2.0 ** (median/doubling)` → `math.exp2(...)` (2 sites). `valuerank/anchors.py` and
`valuerank/scenarios.py` `**2` sites were deliberately left (anchors are frozen/committed input here;
scenarios attach the committed document and are not redrawn by the golden test — changing them would
invalidate the scenario input hash). Regeneration pinned (`VALUERANK_NOW=2026-12-17T08:32:22Z python3 -m
valuerank.build_scores`, scenarios not redrawn): 9 float lines in `data/scores.json` move by 1 ulp
(medianSeparation ×6, costTolerance ×1, hhi ×2). Golden, module-entry and publication-reproducibility
tests pass on Python 3.12 and 3.13; no docs/site file embeds these floats (grep-verified), so no
downstream regen changed.

### 4. `test_o223_review` (3 tests) — (a) stale literals built around the 2026-12-03 cutoff
Committed log now ends with the 2026-12-17 all-provider four-stage search, which is both the latest
staged search and the cutoff (E218); the freshness check is 2026-12-03. Evidence: `stagedSearch ==
'2026-12-17'`, cutoffSetBy `that search`, stage count 4 (read from `data/plan_cost_routes.json` via
`registry_figures`). Changes: a new committed-log test asserts exactly that; the named-freshness branch
(which the committed log no longer exercises, and which coverage requires) is preserved by fixture-log
surgery — drop the 2026-12-17 entry and move the freshness check onto the cutoff day, giving
`stagedSearch 2026-11-26 < cutoff`, `cutoffSetBy` naming the freshness check, stage count 3; the
no-freshness and freshness-no-later tests keep their original constructions (the latter with the
2026-12-17 entry dropped so its appended 2026-12-03 search is again the latest staged search).

### 5. `test_o235_claude_wokey_routes` (2 tests) and `test_owner_measurement_route` (1 test) — (a) stale date literals; scenarios preserved at the original cutoff
At the v3.13.0 cutoff the Wokey evidence (2026-12-07..14) and Ember evidence (window ending 2026-12-17)
are no longer after the cutoff, so `evidence_date > day` and the post-cutoff flags correctly do not
fire. Evidence dates verified from the registry (`evidence_date`: pro 2026-12-14, max5x 2026-12-07,
max20x 2026-12-14, ember 2026-12-17 == cutoff day). Changes: each test now asserts committed-day truth
(fresh, reports grade; ember evidence == day) **and** exercises the original after-the-cutoff scenario at
fixture day 2026-12-03, where every assertion (fresh, `evidence_date > day`, O235/O234 post-cutoff flag
text `after the 2026-12-03 cutoff`) holds verbatim. No assertion was dropped.

### 6. `test_plan_reports_provenance::test_row_is_in_the_record` (8 rows) — (b) missing record registration
The 8 rows' `source` files are the E3 lane records (`research/2026-12-17-ember-1-1-admission/plan/
{openai,meta,anthropic}/reports.json`, stage-1 READMEs) and the owner's O234 reading note, which
`record_files()` did not read. Evidence per row: URL/observer/values occur in the cited lane
`reports.json`/README (e.g. aicodingdaily 120.31/170.86 in openai/reports.json; owner 126/139 in
meta/reports.json and the owner note); archive HTML copies carry the URL but never the tabulated value.
Change: `record_files()` registers exactly the cited files (each row's `source` + `archive.file`) that
lie under the E3 lanes or `research/2026-12-17-muse-ember-1-1-plan-reading/`, excluding `archive/`
payloads and `.html` — no text was pasted into any record, and the corpus stays bounded to cited files.
All 171-row provenance tests pass.

### 7. Coverage 99.94% (plan_routes.py:1003; site/planpricing.py:105-108) — (b) missing behavioural tests
Both are the post-cutoff owner-admission flag paths, unreachable at the committed cutoff. The fixture-day
(2026-12-03) tests in §5 now reach them: `plan_cost` O235 flag (plan_routes.py:1003) via the Opus/Wokey
selection, and site `_flags` dated-after + rests-on-Wokey flags (planpricing.py:105-108) via a Fable 5.2
transfer candidate at fixture day 2026-12-03. Targeted `--cov` on `valuerank.site.planpricing` with
o235+owner+bug_hunt+TB tests: 100%. The code is live (flags publish on boards when evidence post-dates a
cutoff), so it was kept and tested, not deleted.

### 8. e2e `tests/e2e/site.test.mjs` (4 tests) — (a) stale counts/titles
Verified against committed `site/` + `data/` before changing: cohort 38 (`scores.json` cohort.n=38,
`site/data/rankings.json` 38 models, models-index tbody 38 rows); Frontier Leaders answer panel 8 rows
(`v3Tracks.max` rows = 8; site/index.html panel rows listed in TDD log); Terminal-Bench 60 rows
(`data/tb4.json` rowN=60), 25 of 56 plan-routed, 35 api-only rows (60−25). Updated: max panel 7→8 (×2),
rankings 31→38 (+comment), models title/count 31→38, TB table 55→60 (×3), `24 of 52`→`25 of 56`,
api-only 31→35. All 4 named tests pass in Chromium on this Mac.

## Verification (targeted only)

- Python: brief-listed tests + `test_value_v3`, `test_diagnostics`, `test_cost_diagnostics` — all pass
  (see TDD log). Golden/publication also pass under Python 3.13.
- e2e: the 4 named tests pass (`node --test --test-name-pattern=... tests/e2e/site.test.mjs`).
- No full-suite run on this Mac, per brief; full Python/JS/e2e suites are the Orchestrator's cloud run.

## Changed files

Tests: `tests/test_aa_reconciliation_paths.py`, `tests/test_bug_hunt_plan_pricing.py`,
`tests/test_terminal_bench_plan_pricing.py`, `tests/test_o223_review.py`,
`tests/test_o235_claude_wokey_routes.py`, `tests/test_owner_measurement_route.py`,
`tests/test_plan_reports_provenance.py`, `tests/e2e/site.test.mjs`.
Defect fix + pinned regen: `valuerank/value_v3.py`, `valuerank/diagnostics.py`,
`valuerank/cost_diagnostics.py`, `data/scores.json` (9 float lines). This report.
