I accept all 3 objections. None needs an owner card.

| # | Severity | Verdict | Reason | Narrowed fix |
|---|---|---|---|---|
| 1 | Medium | ACCEPT | **Checked; holds except one detail.**<br>• `draft-r248.src.md` is the latest draft, and `latest_source` (draft_figures.py:641-645) picks it.<br>• Above the revision history (line 184), its body still has: "657" (lines 43 and 108), "CritPt v2 40" (lines 43 and 108), CritPt v2 hard / `critptAgenticHard` as the scored leaf (line 85), "Index v5" (17 times, more than the 15 claimed), `automationBenchPartialScore` (2) and `frontierCode20` (1).<br>• emit_docs.py:1185 says "the specification governs", with `SPEC_DIR` at :39. So the governing text would contradict E367 and E368.<br>• PLAN.md never names a draft, and WBS 6 (line 291) owns no new draft. No earlier triage file mentions r248, so this is new.<br>• `draft_figures check` passes today (rc=0), so nothing would catch it.<br>• The detail that's wrong: c69cd76e was the v3.13.0 release and left `METHODOLOGY_VERSION` at 3.11.0. The 3.10→3.11 bump was 89e4ba74. c69cd76e did add draft-r248, and the ledger heads that release "draft r248", so the precedent still holds. | Add a high-tier WBS 6 item:<br>• Write `draft-r249.src.md` from r248, covering E367–E370 and E379/O127, with a revision-history line.<br>• Make r249 the object of the O209-style review and name it in the ledger heading.<br>• Add a red test that the body of the latest draft has no "657", no "CritPt v2 40" and no CritPt as a scored leaf.<br>• Run `draft_figures render` and `check` in the 7.2a rehearsal tree too. |
| 2 | Low | ACCEPT (narrowed) | **Checked.**<br>• `git log -S'"admittedOn"'` on the registry is empty, so no revision has ever carried it.<br>• `report_cells_markdown` (emit_docs.py:1512-1522) prints "N cells; K pass" with no mention of O127.<br>• plan_admission.py:520 lets stamped routes through with no passing cell.<br>• `subset_pooled_routes` (draft_figures.py:124-138; figure registered at :176) needs a cell whose status is "passes". It falls back to "none", which would break the r248 line-95 sentence "so the two multiples differ (…)".<br>• Harm is limited: this is unclear disclosure, not a wrong number. | Fix the line-95 wording in r249 (part of #1). Add one generated sentence by the cell table, under a red test, naming the routes that keep counting under O127 and their admission date (2026-12-03). The passing-cell count in the 7.2a record is optional. |
| 3 | Low | ACCEPT (narrowed) | **Checked.** v5-status/README.md is dated 2026-12-27T02:38Z. 7.2c (PLAN.md:324-332) says "if a citable v5 board … appears before 7.2a, archive it", but no step reads the page again. Earlier verdicts (ta2 #12, ta4 #5) covered the decision and the AGENTS.md clause, not when the page is read, so this is not a repeat. Re-reading is cheap and changes no owner decision (O230 unchanged). | In 7.2c, on the rehearsal day, re-fetch the headers of `leaderboard-v5.html` and the repository HEAD, hashed. Date the readiness note and the AGENTS.md:19 clause from that read. If a v5 board has appeared, archive it; still no what-if run. The AA cutoff does not move. |

**Advisor's "ta5 fixes all present" table:** confirmed where I checked.
- **E379:** in the decision table at line 81, the stamp is in 4.3 at line 270, and the alternative is in the decision list at line 306.
- **ta5 #2:** the `aa/cohort.json` sha256 starts ce013b3c, which matches the literal in the plan.
- **ta5 #3 and #4:** both are in WBS 6 (lines 291-306).
- **Not checked:** I did not re-run the Advisor's simulation of the check results and multiples for 12-27 to 01-02.

**Owner cards:** none needed.
- #1 only writes down in the spec what E367 and E368 already decide. It is fully reversible and changes neither scope nor architecture.
- #2 and #3 are disclosure fixes.
- None of the three would change an owner decision.

**Count:** Critical 0/0 · High 0/0 · Medium 1/1 · Low 2/2 (accepted / reported). Because #1 is an accepted Medium, A-loop round 5 is not clean.

<!-- tool calls: {"bash": 14} -->
