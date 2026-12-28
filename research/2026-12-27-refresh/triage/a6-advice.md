**A-loop round 5 advice on PLAN.md revision 30: one Medium objection, so this round is not clean if the Triager accepts it.**

## ta5 fixes

All four accepted ta5 objections are fixed in the plan text.

| ta5 # | Fix in revision 30 | Check |
|---|---|---|
| 1 (Medium) | E379 row, the 4.3 stamp with red-first tests, corrected crossing dates in the cutoff section and 7.2a, decision-list line | Re-simulated on today's registry for 2026-12-27 to 2027-01-02. Unstamped, `check_report_window` and `check_routes` both raise on every day; stamped, both pass. Multiples stay 11.72, 8.19 and 27.93. Neon is possibly-superseded from 12-27, Sol and Astra from 12-28, no change through 01-02. Route selection for Sol high, Astra high and Neon is the same as at 12-17. |
| 2 (Low) | 3a reuses `aa/cohort.json` with a hash check | The file's sha256 today equals the 1.2b literal (ce013b3c…). |
| 3 (Low) | VulcanBench v4-runs-on-request option in the WBS 6 decision list | Present. |
| 4 (Low) | Haiku 5.5 queries "kept on purpose" in 4.1 and WBS 6 | Present. |

## Objections

**1. WBS 6 (and 7.4, 7.2a): the normative specification draft is not owned by any task. Severity: Medium.**

- **Problem:** WBS 6 lists "ledger, emitter and policy sources and AGENTS.md" but no new specification draft. E367 and E368 change a leaf and the basket, and the methodology version goes to 3.12.0. The latest draft, `research/2026-10-19-methodology-codesign/draft-r248.src.md`, hard-codes the old state in its body (above the revision history):
  - "AutomationBench 657" and "AutomationBench-AA 657";
  - "CritPt v2 40" (twice) and "CritPt v2 hard subset (40 problems; `critptAgenticHard`)" as the scored leaf;
  - "Index v5" 15 times, `automationBenchPartialScore` twice, `frontierCode20` once.
- **Evidence:**
  - The published methodology says "where this summary is less precise, the specification governs" (`valuerank/emit_docs.py:1185`, `SPEC_DIR` at `:39`). Left as is, the governing text would name CritPt v2 as the leaf and 657 tasks while the release scores FrontierPhysics and 100.
  - Precedent: the last methodology bump (3.10.0 to 3.11.0, commit c69cd76e) added `draft-r248.src.md` and `.md`, and the ledger heads that release "(v3.13.0, draft r248)". The O209 review was of r248 (`research/2026-12-17-ember-1-1-admission/o209/REVIEW-r248.md`).
  - Nothing will catch the omission. `python3 -m valuerank.draft_figures check` passes today with these literals, and 7.4 only re-renders the latest draft (`draft_figures.py:641-645`). The checker's hand-typed-number lint does not flag them.
  - Not raised before: no triage file other than the PLAN snapshots mentions the draft, and PLAN.md itself never names it.
- **Fix:**
  - Add a WBS 6 item, high tier like the AGENTS.md leaf sentences: write `draft-r249.src.md` from r248 with the E367/E368/E369/E370 text (FrontierPhysics 54 tasks under key `frontierPhysics`, CritPt raw and unscored, AutomationBench 100, Index v5.1.1, the field names) and a revision-history line.
  - Name r249 as the object of the O209-style review; add it to the ledger heading.
  - Add a test that the body of the latest draft source has no "657", no "CritPt v2 40" and no CritPt as a scored leaf.
  - Run `draft_figures render` and `check` in the 7.2a rehearsal tree as well, so a draft problem shows the day before the stamp rather than after it.

**2. E379 / WBS 4.3 / WBS 6: the first real use of the O127 path publishes an unexplained mismatch. Severity: Low.**

- **Problem:** No registry revision has ever carried `admittedOn` (`git log -S'"admittedOn"' -- data/plan_cost_routes.json` is empty). On the 12-31 build day all three cells fail (simulated). The cell table in scores.md will then read "80 cells; 0 pass" (`emit_docs.py:1512-1522`; "3 pass" today) beside three routes still graded "reports".
- **Evidence:**
  - No emitter or site text mentions O127 or `admittedOn` (grep over `valuerank/emit_docs.py`, `valuerank/site/`, `publication.py` is empty).
  - Spec line 95 says "the cell's own value pools all three readings' weekly values, so the two multiples differ ({{fig:evidence.subsetPooledRoutes}})". That figure needs a passing cell (`draft_figures.py:132`), so it will render as "none" and the sentence becomes wrong.
- **Fix:**
  - Add one generated sentence beside the cell table, under a red test: routes whose reports were admitted at an earlier release keep counting after the window (O127), naming the routes and the admission date.
  - Reword line 95 in r249 (objection 1).
  - Have the 7.2a rehearsal record the passing-cell count next to the lifecycle-flag count.

**3. WBS 7.2c and WBS 6: the VulcanBench v5 status is read once, four days before the build. Severity: Low.**

- **Problem:** The v5 evidence is dated 2026-12-27T02:38Z (`third-party/vulcan/v5-status/README.md`); the target build day is 12-31. The plan says "if a citable v5 board with data appears before 7.2a, archive it" but no step re-reads the page. The readiness note, the AGENTS.md clause "as of 2026-12-27" and the coordinator message could be stale at release.
- **Evidence:** AGENTS.md:19 keeps the v5 move as the owner's planned change, and the coordinator relay of 2026-12-27T02:30Z asked specifically about v5.
- **Fix:** Add to 7.2c a dated re-read of `leaderboard-v5.html` (headers and repository HEAD, hashed) on the rehearsal day. It is not an AA source, so the cutoff does not move. Date the note and the AGENTS.md clause from that read. If a board has appeared, archive it and report it; still no what-if run (O230).

## Other checks, no objection

- **Typed change records:** I simulated the seven new records (three Claude, Kimi, two OpenCode, Google availability) one at a time through `check_change_records` on today's routes at 2026-12-31. None forces a `changeDetectedOn` on an existing route.
- **Clocks:** with the freshness day at 12-26 or 12-27, the 7-day report-search gate, the 31-day three-stage gate (latest all-provider staged search 12-17) and the 7-day inventory bound all hold for a build through 01-02.
- **Tiers:** no tier looks wrong.
- **Owner decisions:** nothing since revision 27 changes one. E379 records an admission that already happened under O127 and is in the decision list with its alternative. No owner card is needed.
- **VulcanBench:** v4 stays under O230, and 7.2c is correctly a readiness note.

## Tally

Critical 0 · High 0 · Medium 1 (#1) · Low 2 (#2, #3). Total 3.

<!-- tool calls: {"bash": 45} -->
