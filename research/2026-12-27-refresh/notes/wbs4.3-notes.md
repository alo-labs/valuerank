# WBS 4.3 lane note — plan registry apply (2026-12-27)

Scope: PLAN.md item 4.3 (revision 50) through the line before item 5, decisions
E371/E372/E375/E378/E379, and the Orchestrator's binding requirements a–g in
notes/decisions.md. TDD: tests/test_plan_registry_20261227.py written first
(28 failed / 2 passed over the 30 non-vacuous tests on the pre-apply registry — see report corrections), then implemented.

## Script

research/2026-12-27-refresh/plan/apply_plan_registry.py (e4c pattern: idempotent,
dedupe on ids/keys). Run:
PYTHONPATH=. .venv/bin/python research/2026-12-27-refresh/plan/apply_plan_registry.py

First run on the committed HEAD registry: addedEntries 5, addedRecords 8,
addedRoutes 36, cautionedNow 53, routes 239→275, splits 52→60, searchLog 12→17.
Second run: all counters 0, sha256 of data/plan_cost_routes.json unchanged
(156f61ac…), git diff for data/plan_reports.json empty (never written).

D = 2026-12-26, read from plan/freshness/ (the check's fetch stamps; the lane
file's asOf is its 2026-12-27 write date). Window 2026-12-01..2026-12-31,
searchCutoff/asOf = D (binding g).

## Writes (data/plan_cost_routes.json only; plan_reports/price_records untouched)

- searchLog +4 staged entries (anthropic-56 with freshnessCheck/changesFound
  stripped in-script, source files untouched; anthropic-fable-haiku; kimi;
  opencode-go) and +1 freshness entry (freshnessCheck true, stages [],
  changesFound = 5 dicts: Anthropic limit, Anthropic reset, Kimi limit,
  OpenCode×2 limits; availability records in logged[]).
- partitionSplits +8: three Claude 2026-12-21 (limit benign, reset, availability;
  meterFamily Claude), Kimi limit 2026-12-26 benign (provider-only, requirement c),
  OpenCode Argon limit adverse (plans [OpenCode Go], modelIds [gemini-4-argon]),
  OpenCode Kimi limit benign (lane plans, modelIds [kimi-k3-1-pro]), OpenCode
  Muse availability 2026-12-16, Google Helium availability 2026-12-18.
  Skipped generically: any proposeToRegistry:false record (requirement a — the
  Fable credits-only confirmation is nowhere in the registry). Omitted by id:
  opencode-go-deepseek-flash-1214-relabel, opencode-go-hy41-flash-o8-disposition
  (requirement b). No announcedChanges item edited (none matches).
- Routes +36: 27 E371 Claude 5.6 Wokey assumptions (9 cohort ids × Pro/Max5x/Max20x,
  template claude-max5x-claude-fable-5-1-common-wokey-assumption, donor per plan);
  2 E372 Ember clones (10.92, $546, no report-pair fields); 4 GPT-6.3 Astra low
  (siblings copied field-for-field, notes rewritten, checkedOn pinned to D);
  3 E378 Muse Go (60/6.0, planPriceUsd 10, Muse prices from the archived AA
  capture $0.07/$0.35/$0.002, region caveat, no Kimi string).
- E375 updates: Argon → $15/1.5 (no change flags; no "$30" remains in any string field — the "(was $30 …)" sentence was removed in Fixer round 1, O-2), Kimi Go → $60/6.0, DeepSeek 1017
  supersession note (kept 2026-11-11, possibly-superseded at build day),
  11 confirmed Go routes re-captured (capturedOn/checkedOn 2026-12-26, API JSON
  in sources, expiry fresh).
- Caution lines: 53 existing Wokey-derived routes on first run (3 O235 + 50
  followers); the 27 E371 routes carry it in their notes from creation.
- E379: admittedOn 2026-12-03 on all 7 independentReports; multiples unchanged.
- O130 reread: {readOn 2026-12-26, sha256 b3a07ebe…, fetchedAt 2026-12-26T23:45:56Z}.
- No Hy4.1 route (O8), no Go Plus/Teams routes (O203) — requirement d, tested.

## Guard (valuerank/value_v3.py, check_freshness, only change there)

Inside the existing loop: a freshnessCheck entry whose changesFound is not a
list of dicts raises ValueError (was TypeError: string indices). Legacy string
entries on non-freshness entries (2026-11-26, 2026-12-02, 2026-12-17) still pass.

## Permitted plan/ edit (requirement f)

plan/kimi/reports.json:99: "six registry keys" → "five registry keys" (Low R1).
Only that word; the lane's checker still passes (its assertions do not read it).

## Deviations / judgement calls (for the Verifier)

1. The Kimi Go limit record keeps the lane's plans [Go, Go Plus, Go Teams]
   (E375's text narrows only Argon; applies() narrows by modelIds). Requirement
   c's "exactly as E375" is met; the binding summary's "[OpenCode Go]" phrase
   describes Argon. Test pins both.
2. availability typed records carry no direction (E375 names none for them;
   only limit/price/credit records are direction-checked, O196).
3. validUntil: PLAN says "kept only as a note" — the holiday-limit basis cites
   it in text rather than a registry field.
4. No price record: PLAN 4.3 says "any price records" (conditional); the lanes
   proposed none and WBS 3e owns data/price_records.json. File untouched.
5. Tests corrected mid-lane where my first assertions contradicted the plan
   (documented inline): E371 numeratorKind is the template's applied_estimate
   on all plans; Argon's dated "(was $30 …)" sentence (sentence later removed in Fixer round 1, O-2); D source (fetch stamps,
   not the lane asOf). No assertion was weakened to pass code the plan forbids.

## Suite results

- New file: 31 passed (Fixer round 1: the vacuous O-5 test deleted, 31 to 30; the E379 test split in two for O-4, 30 to 31). The Triager's "30" did not count the O-4 split.
- `pytest tests -q -k "plan or route or freshness or admission or report"`: 23 failed, 718 passed, 4 errors (Executor run).
  [CORRECTED in Fixer round 1] Earlier text here said only two failures were 4.3 consequences. Eight tests fail
  *because of* 4.3 and pass on the pre-apply registry; none is edited by this lane. WBS 6/7 owns them (PLAN:514,
  "pin every test literal"):

  | # | test (file:line of the failing assert) | what 4.3 changed | expectation change for WBS 6/7 |
  |---|---|---|---|
  | 1 | tests/test_o235_claude_wokey_routes.py::test_every_anthropic_transfer_stores_its_donors_multiple (:213) | E371 adds 27 Anthropic transfer routes | 59 becomes 86 (59+27); the next line `repointed == 48+2` also moves to 77 (50+27) |
  | 2 | tests/test_owner_measurement_route.py::test_route_is_fresh_at_the_release_cutoff_and_flagged_dated_after_it (:64) | release day is now the build day 2026-12-31 (window end) | evidence date stays 2026-12-17; `evidenceDate == day` no longer holds, re-pin to the new release day |
  | 3 | tests/test_o223_review.py::test_the_committed_log_sets_the_cutoff_by_its_latest_staged_search (:83) | searchCutoff is now 2026-12-26 (the new freshness entry); the latest staged all-provider search is still 2026-12-17 | `staged == cutoff` and `cutoffSetBy == "that search"` become: staged 2026-12-17, cutoff 2026-12-26 set by the freshness check |
  | 4 | tests/test_o223_review.py::test_a_freshness_check_after_the_latest_staged_search_is_named_as_the_cutoff_setter (:98) | the fixture drops entries dated on the cutoff, which is now the freshness check itself | latest staged search is 2026-12-17, not 2026-11-26; rebuild the fixture on the new cutoff |
  | 5 | tests/test_o223_review.py::test_a_freshness_check_no_later_than_the_staged_search_is_not_named (:124) | same cause as 4 | latest staged search is 2026-12-17, not 2026-12-03 |
  | 6 | tests/test_bug_hunt_plan_pricing.py::test_ember_1_1_priced_at_cost_over_lower_bound (:139; rows at :140/:143) | E372 clones price Ember high/xhigh | not a number change: max keeps `muse-code-power-muse-ember-1-1-owner-reading` at grade "reports"; high and xhigh take `muse-code-power-muse-ember-1-1-{high,xhigh}-assumption` (modelId `muse-ember-1-1-{high,xhigh}`, 10.92) at grade "assumption"; the O234 flag assert (:144) needs re-checking for the clones |
  | 7 | tests/test_site_viewmodel_golden.py::test_plans_document (:374) | D moves asOf; E371/E372/E378 add 36 routes | `asOf` "2026-12-17" becomes "2026-12-26"; routes 239 becomes 275; re-check the candidates count (29) after the first two |
  | 8 | tests/test_site_viewmodel_golden.py::test_plans_document_carries_upstream_and_allowance_evidence (:606) | E372 clones join the Muse entry | Muse `routeIds` gain `muse-code-power-muse-ember-1-1-high-assumption` and `-xhigh-assumption` next to the owner reading |

  Method: the eight were found by running the five test files against the working registry and against a copy of the tree
  with the committed (pre-apply) `data/plan_cost_routes.json`; they fail only on the first. Failures that appear on both
  (golden `test_entries_reproduce_the_v3_rows_exactly`, `test_methodology_page`; the `draft_figures` "coverage does not close:
  29 ranked + 9 != cohort 41" failure in `test_plan_aicd_rows_count_only…`) belong to other lanes' in-flight data. The
  The Executor's earlier list named four (rows 1, 2 and two of the three o223 tests). The Triager counted seven (those four
  plus rows 6, 7, 8); the pre/post comparison also finds the third o223 test (row 3), so the full set is **eight**. All eight are
  intended results of 4.3 (E371/E372/E378 routes, D = 2026-12-26 and the window end 2026-12-31). Row 1's second assert
  (`repointed == 48+2`) is not reached today because the first fails; it will also need re-pinning (expected 50+27 = 77, not yet run).
