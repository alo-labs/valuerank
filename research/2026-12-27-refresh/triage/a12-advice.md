**A-loop round 11 advice on PLAN.md revision 48: 4 objections, all Low, so by my rating this round is clean (the first of the two needed).**

I read the plan, the rev 45 to rev 48 diff, the cited code and the 2026-12-26 captures, and ran only short read-only checks; no builds or tests.

**ta11 fixes: all four are in the plan text.**
- **#1 (Medium):** E376, 1.5 and 3a now bind the five O236 columns by header in both branches. 3a's metric sentence is branch-neutral, the 73-of-73 result is recorded, and the owner question is in the decision list.
- **#2 (Low):** 3a names the three field tables with `frontierPhysics`, the AA-leaf search path that bypasses the board lookups, and the pre-7.2a search check.
- **#3 (Low):** fresh Bug Hunt notes derive their date and commit, under a test.
- **#4 (Low):** the `hy4-flash` disposition is in 4.1 and the decision list.

**Other checks, no objection.**
- The 7.2c readiness note matches `third-party/vulcan/v5-status/README.md` (307 to v4, no v5 data at HEAD 9dcdd8e6); v4 stays under O230.
- All 36 current pages carry `frontierphysics`, `automationbenchPartialScore` and `frontiercode20`, and all six Index SDLC cost components.
- I found no wrong tier and no decision that needs an owner card.

---

**1. WBS 7.2a (rehearsal) against 7.2b and the acceptance line "three per-ranking dual-run files … scenarios current": the rehearsal as written cannot show `releaseHold.hold` false, and it does not rehearse the dual run. Severity: Low.**

- **Problem:** 7.2a says "the same refreeze.py with `--rehearsal` … must clear every gate and show `releaseHold.hold` false on all three rankings". The dual run, `value_v3 scenarios` and the rebuild are listed only after the real stamp, in 7.2b.
- **Evidence, hold:**
  - `build()` attaches the on-disk scenario file (`value_v3.py:4711-4715`).
  - A stale `inputHash` sets `gates.hold = True` (`value_v3.py:4527-4534`), which feeds `releaseHold` (`build_scores.py:1739`).
  - The hash covers the anchors (`value_v3.py:4287`), so after an a15 freeze the v3.13.0 scenario files are always stale.
  - The e4c precedent cleared this only in `regen.sh` (scenarios, then `build_scores`), after `refreeze.py`.
- **Evidence, dual run:**
  - `dual_run` scores the new assembly on the a14 object (`value_v3.py:4498`).
  - `score` raises if the main workload hash differs (`value_v3.py:3134-3136`), and `_anchors_for` raises on any workload a14 lacks (`:1898-1900`). Each a14 file holds only its main workload.
  - The ledger records this case for 2026-11-26: "a workload migration under E184 … so no dual run exists" (`ledger.md:2955`, `:2983`).
- **Forecast:** the workloads look stable from the v3.13.0 admission matrices and `manifest-proposal.json`, which is a forecast, not a run.
  - ValueRank: about 11 of 20 ranked rows have a Coding Agent Index registration, below the 14 needed, so it stays unadmitted as now.
  - Frontier Leaders: 5 of 5 against 4 needed, so it stays admitted, but two rows losing completeness would flip it.
- **Why it matters:** read literally, the rehearsal fails falsely, or the executor relaxes the hold check. A workload flip would first show after the real stamp, with no branch in the plan.
- **Fix:**
  - Define the 7.2a sequence in the scratch tree, pinned: refreeze, the three dual runs against a14, `value_v3 scenarios`, rebuild, then read `releaseHold.hold`.
  - Add the E184 branch: if a ranking's main workload hash differs from a14's, that ranking has no dual run. That is then disclosed (2026-11-26 precedent), r249:63 is amended through the 7.2a amend path, and the acceptance line reads "dual-run files for every same-workload ranking".

**2. WBS 3a, copied `coverage/build_coverage.py`, AI Coding Daily: the builder stops on the four rows with a blank sixth column, two of them cohort configurations. Severity: Low.**

- **Problem:** E376 notes that 4 of the 87 rows leave the sixth column blank, but 3a gives the copied builder no rule for them.
- **Evidence:**
  - `aicd_values` runs `float(row["bug"])` unconditionally (`research/2026-12-17-ember-1-1-admission/coverage/build_coverage.py:329`), and `float("")` raises.
  - It is called for every cohort hit (`:401`).
  - The blank rows are GPT-6.2-Astra (High) and (Medium) on Codex CLI, which map to cohort ids `gpt-6.2-astra-high` and `-medium`, plus two DeepSeek 1017 rows outside the cohort.
  - Their five O236 columns are present and sum to the total (GPT-6.2-Astra High: 9.37 + 9.92 + 17.77 + 14.52 + 20 = 71.58).
- **Why it matters:** it fails loudly, so the risk is an improvised fix that drops a valid 80-point leaf value or writes 0 for the excluded column. Both rows are E370 stubs and stay listed, so no ranked value moves.
- **Fix:** in 3a, a blank sixth column gives `bug: None` in the diagnostics and the leaf value is kept. Red test first: a blank-sixth-column row yields its 80-point value and a null diagnostic; a blank in any of the five O236 columns still drops the leaf (O228 rule).

**3. E376 against WBS 6 / 6a: the "O215 overlap reason only if identity is confirmed" rule is applied to one published sentence and not to the others. Severity: Low.**

- **Problem:** 3a makes the `swe_tracks` metric sentence branch-neutral. The same present-tense claim stays elsewhere, and the captures point to the branch where identity is not confirmed.
- **Evidence:**
  - `emit_docs.py:1240` (methodology.md:128): "adds AI Coding Daily (its bug-finding column excluded because it overlaps Bug Hunt)". 6 rewords this line for VulcanBench only.
  - draft-r248.src.md:79: "the bug-finding column … is excluded because it overlaps Bug Hunt". Line 28 also names "Bug Finding" as the excluded column.
  - Neither line is in 6a's named re-read list. Neither names a model or is a "today" clause, and its bans do not catch them.
  - The leaf label "AI Coding Daily (excl. bug finding)" (`quality.py:101`) is printed in README.md, scores.md and methodology.md:143.
- **Why it matters:** v3.14.0 could publish two different accounts of the same exclusion. It is wording only: no score, clock or gate reads it.
- **Fix:**
  - Add `emit_docs.py:1240` and r248:28 and :79 to 6 and 6a, reworded as dated facts on the 3a pattern: the sixth project column, "Bug Finding Test" until the 2026-12-17 capture and "Bug Fixing Test" at 2026-12-26, with the overlap reason stated as the owner's reason at O215.
  - Keep the leaf label and record that in the decision list, as was done for `VULCAN_LABEL`; a rename would touch many goldens.
  - Add "bug-finding column excluded because it overlaps" (present tense) to the emitter's and 6a's banned literals if identity is not confirmed.

**4. E379 row and the WBS 6 decision list: the stated alternative ("remove the three routes") is not buildable as described. Severity: Low.**

- **Problem:** the alternative says GPT-6.2 Sol and Astra fall back to assumption routes and Gemini 4 Neon has no Plan row. It omits that the a15 freeze would then stop on two rankings.
- **Evidence:**
  - `freeze()` raises when the main workload has fewer than 2 measured Plan references (`value_v3.py:1837-1838`, O157).
  - Measured means grade controlled or reports (`plan_measured`, `:1790-1794`).
  - Frontier Leaders: of the a14 Plan references, only three survive in the new cohort (`gemini-4-neon@google-ai-pro`, `gpt-6.2-sol@chatgpt-plus`, `muse-ember-1-1@muse-code-power`). Two rest on E379 routes, so removal leaves 1.
  - AI Coding Daily: all five Plan references are Gemini 4 Neon or GPT-6.2 Sol rows on those routes, so removal leaves 0, unless a new row brings a measured route, which I did not find.
- **Why it matters:** the owner would be offered a choice that cannot be executed as written. The default (stamp) is unaffected.
- **Fix:**
  - Add to the E379 alternative, in the table and the decision list: "removal would also leave Frontier Leaders with 1 and AI Coding Daily with 0 measured Plan anchor references, so the O157 freeze stops; it would need a further owner decision on those rankings' Plan anchors".
  - Have 7.2a record the measured Plan reference count per ranking beside the lifecycle-flag count.

---

**Tally:** Critical 0 · High 0 · Medium 0 · Low 4 (#1 to #4).

<!-- tool calls: {"bash": 49} -->
