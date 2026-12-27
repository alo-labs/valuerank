**Advisor A-loop round 1, PLAN.md revision 15: 12 objections, none Critical, two High.** Nothing was edited or built; findings come from reading the code and data plus three short read-only simulations, noted where used.

## Objections

**1. WBS 3 "Cognition" paragraph and E370 / WBS 2.1: the plan misreads Cognition's status, and the carried stubs will stop the build. Severity: High.**
- **Problem:** the plan says `cognition_frontiercode.json` "ended as a fill under O136". Only the FrontierCode 1.1 fills ended; O153 made Cognition's 2.0 board the standing gap-fill and cross-check.
- **Evidence:**
  - `methodology.md:148` names Cognition as the FrontierCode fill source, and `leaf_evidence.sourceRegistry.frontierCode` still registers it.
  - `check_cognition_fills` (`value_v3.py:2439-2446`, called at `:3198` over ranked plus listed rows) raises when a row has no `frontierCode` observation but Cognition publishes its exact configuration.
  - `v2_0Map` contains all five carried ids, with scores: `gpt-6.2-astra` 44.19, `-xhigh` 44.12, `-high` 43.56, `-medium` 42.20, `gpt-6.1-sol` 39.65 (computed with `cognition_score`).
  - Under E370 those rows lose their AA FrontierCode leaf, so the cutoff build stops with the O153 error. This is from code reading; I did not run the build.
  - The 2.1 red test "a carried id publishes no AA leaf" does not cover this case.
  - The plan's option to "remove `cognitionCapture` and the clock" would silently amend O153, and would not disable the check, which reads the data file.
  - The capture is dated 2026-12-03 with no re-read in `third-party/`, and `data/source_rereads.json` is empty. So "O59: all are 2026-12-26" is false for this source, and the O68 re-read is missing.
- **Fix:**
  - Re-capture Cognition's 2.0 `data.json` now, or record an O68 "unchanged" re-read by hash, and add a row to the WBS 3 table.
  - Decide E370 explicitly. Either the five stubs take Cognition's FrontierCode 2.0 as a registered O153 supplement (same version, exact effort, not an AA Dec-17 value, so consistent with E370's intent), or an owner card amends O153 for carried rows. I recommend the first.
  - Reword E370 and the 2.1 test to "no AA-sourced leaf", and add a red test that the build passes `check_cognition_fills` with the stubs.
  - Delete the "remove `cognitionCapture`" option.
  - Add Cognition's clock to the deadline: O59 fails from release day 2027-01-03 if it is not re-captured.

**2. WBS 7.2: the one-shot real-clock refreeze has no rehearsal and no recovery path. Severity: High.**
- **Problem:** `refreeze_then_build` writes the three frozen files before the tracks are built (e4c `refreeze.py`). If the build then raises on any of the many new gates, a15 files are on disk and the guard "refuses if any file carries `-a15`" blocks the rerun.
- **Evidence:** the gates that can fire are numerous: O153 above, `check_freshness`, O64, O100, the 7-day gates and the clip gate. The plan also has no rule for a post-stamp fix that changes freeze inputs, although v3.13.0 needed exactly that ("a14 was re-frozen in place", AGENTS.md:29, E366).
- **Fix:**
  - Add 7.2a: a full pinned rehearsal in a scratch worktree (`VALUERANK_NOW` set, outputs discarded, same `refreeze.py`) that must pass every gate and `releaseHold` before the real run.
  - Add 7.2b: a recovery rule. If the real run fails before `ranking_summary.json` is stamped, restore a14 from `previous-anchors/` and rerun unpinned. If it fails after the stamp and the freeze inputs change, re-freeze in place pinned to the stamp, with a ledger entry, as E366 did.
  - Narrow the guard so it permits those two paths only.

**3. E372: the downgrade of Ember 1.1 high/xhigh to "assumption" interprets O234 and O87 and is not on an owner card. Severity: Medium.**
- **Problem:** O234 says the owner's reading "should be considered as good as 2 community reports and … reflected everywhere as applies". O87 says reports at any effort pool for the model. E372 publishes two probably-ranked rows as "Provisional assumption".
- **New evidence (earlier rounds dropped the `modelIds` route on O126 and `CONTROLLED_KINDS` grounds only):**
  - O235's own routes list Opus 5.5's four efforts in one `modelIds` at grade "reports" (`claude-*-wokey-o235`).
  - Simulation: adding `muse-ember-1-1-high` and `-xhigh` to the O234 route's `modelIds` passes `check_same_model_routes` and `check_lower_of_routes`.
  - In that simulation `evidence_grade` returns "reports" for all three ids (`plan_routes.py:165`); the multiple stays 10.92.
  - O126 governs O88 controlled cross-effort routes, not report-standing evidence.
- **Fix:** either adopt the O235 pattern, or keep E372 as the conservative default but add it to the owner-facing cards next to E367 and E373, stating the one-line alternative. It changes the grade and label on ranked Plan rows, so the choice is the owner's.

**4. E375 / WBS 4.3: the 2026-12-21 Claude `limit` record splits the partition under every Wokey-based Claude route, and the plan does not say why they stand. Severity: Medium.**
- **Problem:** O83 says that after a limit change "earlier reports never count after it". The Wokey weeks end 12-07 and 12-14, so every Claude Plan row rests on pre-split evidence. That covers Opus 5.5, Fable and the 27 new E371 routes.
- **Evidence:** mechanically nothing fires. The routes are `owner_admitted_gateway_median`, not controlled and not in `plan_reports` cells; my simulation of `evaluate`, `check_routes` and `check_change_records` with the three records passes. The plan only asserts "Wokey … carry no flag". Typing a temporary promotion as a splitting record also means post-2027-01-03 reports can never pool with pre-12-21 ones at identical standing limits, and an "adverse" end record will be owed.
- **Fix:**
  - Record as part of E375 that the O235 routes stand through the temporary benign promotion, because they give the standing-limit figure, which is conservative. Cite the O212 analogy.
  - Put that on the owner-facing flags and a non-blocking card.
  - Print a caution on the Claude routes' notes.
  - Add the 2027-01-03 end record to the next-refresh list.

**5. WBS 1.5: the AI Coding Daily reorder is under-tiered, and the capture's verification cannot catch a wrong column map. Severity: Medium.**
- **Problem:** four columns now share max 20 (Python, Improve-Speed, Bug Fixing, Edge). The capture's check, `total = sum(six) + penalty` (`third-party/README.md:121-124`), is order-invariant. A mis-bound column would silently put "Bug Fixing" into the O236 leaf and pass.
- **Evidence:** the board's header is now "Bug Fixing Test" (`tools/parse_aicd.py:16`), where O236 excludes "Bug Finding". Whether that is a rename or a new project is not established.
- **Fix:**
  - Raise 1.5 to high.
  - Bind columns by header text, not position, with a red test that fails on an unknown or missing header.
  - Add a value-level test on at least two rows against `rawCells`.
  - Record an E-decision, "Bug Fixing Test is the renamed Bug Finding project and stays excluded (O236)", with the board's own evidence. If the board shows it is a different project, raise an owner card, because O236 fixed the 80-point composition.

**6. E375 / WBS 4.1: the Kimi and OpenCode Go four-stage searches sit on the critical path for providers with no cohort model. Severity: Medium.**
- **Problem:** two extra four-stage searches (paid deep-research stages, the plan's "long pole") gate the release and cannot change any ranking.
- **New evidence (t4 #3 accepted the broad scope):**
  - The refreshed `aa/aa_mapping.json` has no Kimi, Argon, MiMo or DeepSeek configuration.
  - The 2026-12-03 freshness precedent scoped O167 to "every cohort provider's first-party plans" (searchLog entry, `scope`).
- **Fix:** keep the typed records and the Argon route correction, which are needed for registry truth. Then either scope `changesFound` to cohort providers on the 12-03 precedent, with Kimi and OpenCode in the check's notes, or keep the searches but state they are first to go to an owner card if the bound is at risk. The Orchestrator should make that cost-versus-rule call explicitly and flag it.

**7. WBS 2.4 tier is wrong. Severity: Low.**
- **Problem:** it is marked low, but `test:js` enforces 100% line, branch and function coverage on `scripts/**` (`package.json:26`). Porting Playwright legend and cookie steps under that gate is not a local explicit edit.
- **Fix:** make it medium, and schedule it before 7.5 with its own red test.

**8. WBS 6 mixes tiers and misses the runbook. Severity: Low.**
- **Problem:** it bundles binding text with bookkeeping at one "medium" tier. The binding text is the AGENTS.md leaf sentence "CritPt v2 at 3⅓ each" and the emitter's methodology wording for E367/E368, which goes through the O209 review.
- **Evidence:** `docs/refresh-and-release.md` §1 still says the capture scripts "do not record notes yet" and that the legend is hard-coded, which is stale after `capture_aa.py:74-75` and WBS 2.4. No task updates it.
- **Fix:** split out 6a (methodology, AGENTS and emitter text; high) from 6b (ledger, changelog, README; medium), and add the runbook edit.

**9. WBS 7.1 / 4.3: release-day coupling is incomplete. Severity: Low.**
- **Problem:** 4.3 is re-run if the build day slips, but `release.py` `DATE`/`SHORT_DATE` (7.1) and the dated research README are not on that list.
- **Fix:** add them, and add a pre-build assertion that `DATE` equals today's UTC day.

**10. Acceptance criteria omit the release gates. Severity: Low.**
- **Problem:** nothing requires `releaseHold.hold` false on all three rankings with no gate state edited (the v3.13.0 record states this), nor `reconcile:aa` exit 0, nor the O166 flag disclosed.
- **Fix:** add all three.

**11. WBS 7.6 and the subagent rule. Severity: Low.**
- **Problem:** AGENTS.md "Subagents" names GPT-6.1 Sol Medium, which the plan's own facts list as deprecated. The plan uses Ember, Opus and Fable rungs without recording why.
- **Evidence:** some 2026-12-17 rows in `subagent-model-scores.csv` carry score 9, against the 0-5 rule. They predate this plan, so do not copy the pattern.
- **Fix:** add one line in WBS 6 recording the delegation basis for the deviation.

**12. Owner-facing flags come too late. Severity: Low.**
- **Problem:** the VulcanBench v4 consequence is deferred to the final report. All nine Claude 5.6 rows and GPT-6.3 Astra low are unrankable, and AGENTS.md:19 says the owner plans to move the leaf to v5.
- **Fix:** send that card, with E367, E373 and items 3 and 4 above, when execution starts. They stay non-blocking, and an early answer avoids an immediate v3.14.1.

## Checked, no objection
- **E371:** 27 routes, separate assumption routes, Pro availability confirmed by the lane.
- **E369 / E373 / E374:** no objection.
- **Deadline arithmetic:** the inventory, prices, search-cutoff and Cognition clocks all bind at 2027-01-02.
- **History and coverage:** the `v3130` history key and the `previous_ranking_coverage` ordering are right.
- **Astra-low routes:** no objection.
- **Cutoff pinning:** unpinned cutoff build, pinned afterwards.
- **Tiers:** 1.3, 1.4, 2.1, 4.1, 4.3 and 7.2 are high, correctly.

## Tally

| Severity | Count | Items |
|---|---|---|
| Critical | 0 | none |
| High | 2 | 1, 2 |
| Medium | 4 | 3, 4, 5, 6 |
| Low | 6 | 7–12 |

Items 3 and 6 re-open earlier triage outcomes with new evidence. Items 3 and 4 should go to owner cards; item 5 only if the board shows a different project; item 6 only if the bound is at risk.

<!-- tool calls: {"bash": 31} -->
