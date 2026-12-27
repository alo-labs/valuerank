**A-loop round 12 advice on PLAN.md revision 49: 1 objection, Low, so by my rating this round is clean (the second of the two needed).**

I read the plan, the rev 48 to rev 49 diff, ta12, AGENTS.md, the runbook and the cited code, and ran only short read-only checks; no builds or tests.

**ta12 fixes: all four are in the plan text.**
- **#1:** 7.2a now runs refreeze, the per-ranking dual runs against a14, the bar bridge, `value_v3 scenarios` and a rebuild before it reads `releaseHold.hold`. It records each ranking's main workload hash beside a14's and has the E184 no-dual-run branch. The acceptance line reads "a dual-run file for every ranking whose main workload is unchanged".
- **#2:** 3a keeps the 80-point AI Coding Daily value when the sixth column is blank (`bug: None`), red test first, and a blank in any of the five O236 columns still drops the leaf.
- **#3:** WBS 6 rewords `emit_docs.py:1240` and r248:28 and :79 on the branch-neutral pattern, with the present-tense ban in the not-confirmed branch only. The leaf label is kept and recorded in the decision list.
- **#4:** the E379 alternative, in the table and the decision list, says removal would likely stop the O157 freeze. 7.2a records the measured Plan reference count.

**Other checks, no objection.**
- **Lifecycle dates:** a simulation of route expiry on today's registry confirms the plan's claim. Gemini 4 Neon's report pair turns possibly-superseded on 2026-12-27, GPT-6.2 Sol's and Astra's on 2026-12-28, and nothing changes from 12-28 to 01-02. No route is hard-expired inside the build bound.
- **VulcanBench:** 7.2c matches `third-party/vulcan/v5-status/` (307 to the v4 board, no v5 data at HEAD 9dcdd8e6). It is a readiness note, v4 stays under O230, and the note goes to the coordinator before merge.
- **Cohort hash:** `aa/cohort.json` still has the sha256 the plan records (ce013b3c…).
- **Cognition clock:** a date-only `capturedOn` on or before the build day passes `check_source_clocks` (`value_v3.py:966-981`), so 3d's fresh capture is safe.
- **Tiers and owner decisions:** I found no wrong tier, no mis-ordered WBS item, and no Orchestrator decision that needs an owner card. E367 to E379 are all marked pending ratification and listed for the owner's return.

---

**1. "Cutoff and anchors", the go/no-go slip path ("every AA source is re-captured and the plan's dates move"): it does not say that a build day after 2027-01-04 changes the Plan side. Severity: Low.**

- **Problem:** the plan's lifecycle claim covers only 12-28 to 01-02. If WBS 1-6 overruns and the slip path is taken, the eleven SemiAnalysis routes pass hard expiry, and nothing in the plan flags this.
- **Evidence:**
  - The eleven `*-semianalysis` routes have evidence date 2026-10-06, and `HARD_EXPIRY_DAYS` is 90 (`plan_routes.py:38`, `:224-225`). They are 88 days old on 2027-01-02 and become "expired" from 2027-01-05.
  - By the simulation, 160 routes share that age through their donors (the common-GPT and Opus 5.5 assumption routes), so they would turn "expired" on the same day.
  - An expired route stops blocking and is listed as stale (`plan_routes.py:369-375`, `value_v3.py:1926-1931`), so interval labels and the lifecycle-flag count would change.
  - 7.2a's "if the real build day differs, 4.3's slip steps and the rehearsal are re-run" would catch the count, but only as a surprise on the day.
- **Why it matters:** only on the slip path, which the plan treats as unlikely. The build would still be correct; the miss is an unplanned change in Plan labels and an unprepared disclosure.
- **Fix:** add one sentence to the slip path and the Risks section: "a cutoff day after 2027-01-04 puts the SemiAnalysis routes and their transfers past the 90-day hard expiry (O155: listed, flagged, out of the label competition); the forecast, r249's Plan sentences and the decision list are redone before that build". No change to the target day or the bound.

---

**Tally:** Critical 0 · High 0 · Medium 0 · Low 1 (#1).

<!-- tool calls: {"bash": 17} -->
