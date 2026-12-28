**Advisor A-loop round 2, PLAN.md revision 19: 8 objections, none Critical or High, 2 Medium and 6 Low.** Nothing was edited or built; findings come from reading the plan, code and data plus short read-only simulations, noted where used.

## Accepted ta2 objections: all fixed

| ta2 # | Status in revision 19 |
|---|---|
| 1 | Fixed: E370 reworded to "no AA-sourced leaf or cost"; WBS 3d always re-captures Cognition and writes the five supplements; 2.1 has the red test; O59 sentence corrected; the "remove `cognitionCapture`" option is gone. |
| 2 | Fixed: 7.2a rehearsal and 7.2b recovery with explicit flags and red tests. |
| 3 | Fixed as the relay allows: E372 stays the default and the alternative is in the WBS 6 decision list. |
| 4 | Fixed: E375 states why the O235 routes stand; the caution set is defined by rule (53 today); the 2027-01-03 record is on the next-refresh list. |
| 5 | Fixed: 1.5 is high, binds by header text, has a value-level test, and E376 is conditional on evidence. |
| 7–11 | Fixed: 2.4 is medium with coverage noted; runbook §1 edit added; `DATE`/`SHORT_DATE` in the slip list with an assertion; three acceptance criteria added; delegation line added. |
| 12 | Superseded by the coordinator relay (no cards); the VulcanBench v4 stay is in the decision list. |

## Objections

**1. WBS 3 table row "data/price_records.json" (no WBS step, no tier): the E170 valuation check on the new capture is unowned, and 13 new-capture rows fail it today. Severity: Medium.**
- **Problem:** the plan's only mention is a table row, "e4b/prices pattern … (E170/E366 recheck)". No substep owns it, the `prices/` directory does not exist yet, and no E-id is reserved for new banded records (the plan's range ends at E376).
- **Evidence (simulation):** I ran `valuation_gate` (value_v3.py:597, record scoping as at :1216) on the 36 current pages in `aa/aa-pages.json` with today's `data/price_records.json`.
  - 16 pages return "valuation basis unverified".
  - Three are the known Claude Fable 5.2 rows.
  - Thirteen are new: all nine Claude 5.6 rows, and GPT-6.3 Astra high, xhigh, max and persistent.
  - Astra high and max reconciled flat on the 2026-12-17 snapshot and no longer do; displayed prices are unchanged, which is the E366 pattern (AA now prices a long-context band).
- **Why it matters:**
  - This class of finding forced the in-place re-freeze after the stamp at v3.13.0 (AGENTS.md:29, E366).
  - None of the 13 will be ranked (no VulcanBench v4 row), so no ranked score or anchor is at risk. The harm is 13 listed rows published as "unverified" when a registered band would verify them, plus a late surprise.
  - The plan's fact "reconciles all 36 current pages" is the Index-total check (Σ weighted cost ÷ weight × tasks), not this category-price check. I reproduced that one too: worst 8.7e-4 with 54 FrontierPhysics tasks.
- **Fix:**
  - Add a WBS 3e (high) before 7.2a: run the E170 check on the new pages.
  - Archive the provider pricing pages for GPT-6.3 Astra and Claude 5.6 long-context rates.
  - Register banded records under a new E-id (E377), or record per row that it stays unverified as Fable 5.2 does.
  - Set `price_records.observedAt` within 7 days of the cutoff (value_v3.py:1162).
  - Add an acceptance line naming the expected outcome per row.

**2. Owner-facing flags and Risks: the plan never states how far ranked coverage falls. Severity: Medium.**
- **Problem:** the plan says the O166 flag "will fire" but gives no figure. The owner asked to "refresh all benchmarks" and will get a ranking that omits the top of the frontier.
- **Evidence:** from `data/scores.json` and `aa/cohort.json`, the ValueRank ranking has 29 ranked rows today.
  - 6 leave the cohort.
  - 5 are the carried stubs (all five ranked today, each with a Plan row on ChatGPT Pro 500), which E370 turns into listed rows.
  - That leaves 18 continuing rows, plus Muse Ember 1.1 high and xhigh if they clear every leaf.
  - So about 18–20 of 41 (under 50%) against 29 of 38 (76%). This is my count, not a build.
  - All nine Claude 5.6 rows, including the frontier's top point (Index 65), are unranked.
- **Why it matters:** the cause is the VulcanBench v5 move, which AGENTS.md:19 reserves to the owner. Staying on v4 is correct. But a drop this size is the one item in the plan that meets the relay's "truly impactful" test.
- **Fix:**
  - Put the forecast (ranked count per ranking, and which currently ranked rows drop) in the Risks section and first in the decision list.
  - After the 7.2a rehearsal gives real numbers, send them to the coordinator as information before the cutoff build. The coordinator, not the Orchestrator, then decides whether it warrants a card.
  - Do not hold the release for it.

**3. WBS 2.3 tier (O64 manifest, medium). Severity: Low.**
- **Problem:** registering 26 new Coding Agent Index rows decides which AA row's cost attaches to which configuration (AGENTS.md:14, "the exact record of one cohort configuration or not"). A wrong registration puts a wrong cost on a ranked row with no gate to catch it. That is the same identity risk the plan rates high at 1.4.
- **Fix:** make 2.3 high, or keep it medium with a second-reader check of the registrations that bind to cohort configurations (`manifest-proposal.json` lists 30 exact registrations).

**4. WBS 7.2a: the rehearsal is pinned to "the planned cutoff instant", but route lifecycle flags depend on the build day. Severity: Low.**
- **Evidence (simulation):** `plan_routes.expiry_status` over today's registry. Three report routes cross the 30-day soft expiry (plan_routes.py:230) on successive days:
  - `chatgpt-plus-gpt-6.2-sol-user-reports` on 2026-12-28;
  - `chatgpt-plus-gpt-6.2-astra-user-reports` on 2026-12-30;
  - `google-ai-pro-gemini-4-neon-user-reports` on 2026-12-31.
- **Effect:** the Sol and Neon routes price 15 ranked Plan rows across the three rankings today. Those rows would gain the "possibly-superseded" flag depending on the day. The real build uses per-report stages, so the exact days may differ slightly.
- **Fix:** state that a rehearsal is valid only for its pinned UTC day. If the real build day differs, re-run the rehearsal with the 4.3 slip steps. Record the expected flagged-row count as an output to compare after the real run.

**5. `aa/missing-aa-leaves.md` is wrong as it stands and will be committed. Severity: Low.**
- **Problem:** it reports "MISSING FrontierCode 2.0, AutomationBench-AA" for every new configuration, and its header says the pages were "captured 2026-12-17".
- **Evidence:** all 36 pages carry `frontiercode20`, `automationbenchPartialScore` and `frontierphysics`. The file was generated by readers using the old field names.
- **Fix:** 2.1 already says "build_inputs.py leaf readers and header date". Add the explicit step: regenerate `missing-aa-leaves.md` and `cohort.json` after 1.2, with a check that no current page is reported missing a leaf it carries.

**6. WBS 6: route-registry clean-up is not tasked. Severity: Low.**
- **Evidence:** the new `aa/aa_mapping.json` drops nine ids, including `claude-opus-5-5`. The three `claude-*-wokey-o235` routes list only Opus 5.5 ids in `modelIds`, yet they remain the donor of 53 routes (80 with E371).
- **Why it matters:** this works mechanically, and O235 keeps them as "Opus 5.5's figure". But the plan does not say that the donors stay in `routes` rather than moving to `excludedRoutes`, nor that the plans page will still show them once Opus 5.5 is out of the cohort.
- **Fix:** add one line in 4.3: the O235 routes stay in `routes` as donors, with a test that every `donorRouteId` resolves after the mapping change.

**7. E373 / decision list: the LiveBench stay now has a concrete cost that the list should state. Severity: Low.**
- **Evidence:** `third-party/new-rows.md` shows Claude Opus 5.6 (87.36) and Sonnet 5.6 (82.78) exist only in release 20261216.
- **Why it matters:** under E373 they have no LiveBench leaf. Even after a VulcanBench v5 move they could not be ranked in Frontier Leaders. The stay is right under O211; I am not asking to change it.
- **Fix:** write this consequence into the E373 entry of the decision list, so the owner sees that two decisions (VulcanBench v5 and the LiveBench release) gate the Claude 5.6 rows, not one.

**8. Acceptance criteria: no criterion covers the Plan side. Severity: Low.**
- **Problem:** the criteria cover leaves, the reconciliation, anchors and gates. None covers the O130 re-read, the E371/E372 routes grading as "assumption", or the Argon route publishing 1.5 — the last a silent-error case E375 itself names.
- **Fix:** add one line: "check_freshness passes; the O130 re-read is recorded; every E371/E372 route grades as assumption; the Argon route publishes 1.5."

## Checked, no objection
- **E367 arithmetic:** 54 tasks at weight 0.10 reconciles all 36 pages; GPT-6 Luna low's FrontierPhysics score is exactly 0; the two Ember rows lack CritPt, as the plan says.
- **E369:** `frontiercode` (bare) is on 9 pages and differs from 2.0; the plan does not read it.
- **Freshness mechanics:** search cutoff D = 2026-12-26 gives the 2027-01-02 bound; the latest staged all-provider search (2026-12-17) is inside the 31-day limit; `check_o71_search` providers still match the cohort.
- **Claude 5.6 search:** all four stages are recorded with zero eligible reports, so E371's fallback applies to all 27 cells.
- **Owner decisions:** I found no O-numbered decision changed without a flag. E367 mirrors O136 and is in the decision list.
- **Order:** WBS 6 items the build reads (`METHODOLOGY_VERSION`, `previous_ranking_coverage.json`) fall inside the WBS 1–7.1 checkpoint, before the cutoff build.
- **Tiers:** 1.5, 2.4, 4.3 and 7.2 are right after the round-1 changes.

## Tally

| Severity | Count | Items |
|---|---|---|
| Critical | 0 | none |
| High | 0 | none |
| Medium | 2 | 1, 2 |
| Low | 6 | 3–8 |

No rejected objection is re-raised. Item 2 touches the no-cards relay only by asking that the coverage figures reach the coordinator as information.

<!-- tool calls: {"bash": 34} -->
