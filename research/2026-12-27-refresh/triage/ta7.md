I'm accepting both objections: one Medium and one Low. Because a Medium was accepted, this A-loop round is not clean, and r249 needs another revision before round 7.

**ta6 fixes:** I confirmed the Advisor's table. In revision 33, WBS 6a has the r249 red test with case-sensitive field names and v5.1.1 at r248:28, :42 and :76. 6b has the generated O127 sentence based on the `plan_admission.py:520` predicate. 7.2c re-reads AGENTS.md:19 on the rehearsal day, before 7.4 and 7.5.

**What I checked myself (all confirmed):**
- **Frontier Leaders today:** in `data/scores.json`, `v3Tracks.max.diagnostics.workloadCrossCheck` has `n` 8, `minRows` 8 and `attemptCheck.tau` 1.0, and `labelGate` is null. The Advisor's path skips the `diagnostics.workloadCrossCheck` level, but the values are right.
- **Panel of 8 after the refresh:** Claude Opus 5.5 does not appear in `aa/cohort.json`. GPT-6.2 Astra (max) and GPT-6.1 Sol (max) are "retained" stubs with no AA cost under E370. That leaves Fable 5.2, Fable 5.2 xhigh, Gemini 4 Neon, GPT-6.2 Sol and Muse Ember 1.1: 5 rows.
- **Below the floor:** `value_v3.py:3063-3070` returns the O187 "cannot be computed" reason when tau is None.
- **Precedent:** commit 844a7493 had `n` 7, `attemptCheck.tau` None, labels withheld, and `gates.hold` false.
- **Render failure:** I ran `fmt(None, '.2f', {})` and it raised `FigureError value None is not a number for format .2f`.
- **Stale sentences in r248:** line 117 says "labels are issued again" and carries the max tau placeholder. Line 63 says "a13 anchor objects against the a14 re-freeze". Line 162 says "the third under Intelligence Index v5.0.2" and lists GPT-6 Luna, GPT-6.1 Sol and Claude Haiku 5.5 as banded rows. Haiku is not in the new cohort.
- **Review extract:** `perplexity/changes-r248.md` (under `research/2026-10-19-methodology-codesign/`, as is `perplexity/tools/changed_text.py`) says text not shown is unchanged. PLAN.md never mentions the extract or the review-copy step.
- **Changelog:** `valuerank/site/changelog.py:37` and `:45` show earlier releases disclosing O187 labels going on and off. PLAN.md:329 and :406 forecast only the ValueRank count ("Frontier Leaders had 8").
- **New evidence:** apart from a7 itself, no triage file mentions O187 or the label gate, and none covers r248 lines 63, 117 or 162. a6 #1 and r26/r27 covered leaf, basket, field and Index wording only. So neither objection is a repeat.

| # | Severity | Verdict | Reason | Narrowed fix |
|---|---|---|---|---|
| 1 | Medium | ACCEPT (narrowed) | With 3 of the 8 Frontier Leaders rows gone, tau becomes None. r249 would then keep line 117's `{{max:…attemptCheck.tau\|.2f}}`, which raises `FigureError` (`draft_figures.py:107-108`, reproduced), so `draft_figures render` fails. The plan would first see this in the 7.2a rehearsal, a day before the build. Lines 63 and 162 would go out stale with no check failing: `check` passes them and the O209 extract hides unchanged text, while the latest draft governs the published methodology (`emit_docs.py:1185`). | Add to 6a's content list: line 117 reworded for the withheld state (r247 pattern, O187 "cannot be computed", no tau placeholder that can be None, panel size as a placeholder); line 63 as a14 against a15; line 162's capture sentence (first under v5.1.1) and its banded-row list rebuilt from the 3e result. Extend the red test to ban "a13 anchor objects against the a14", "third under Intelligence Index v5.0.2" and a present-tense "labels are issued again". Name the regeneration of `changes-r249.md` and the review copy with `perplexity/tools/`, and have the O209 reviewer also read the unchanged "Today" sentences in the body. The early scratch render is optional: run it if a WBS-3 scratch build exists, otherwise 7.2a stays the gate. |
| 2 | Low | ACCEPT | Frontier Leaders dropping from 8 to about 5 with labels withheld under O187 is foreseeable but absent from the decision list and Risks (PLAN.md:329, :406). Earlier changelogs disclosed the same change (`changelog.py:37`, `:45`). It is a disclosure gap, not a wrong action: the existing rule applies and the release is not held (844a7493 precedent). | Decision list and Risks: "Frontier Leaders ≈5 of 41, below E41's floor, labels withheld (O187), no hold; 7.2a confirms." Add the matching v3.14.0 changelog sentence. 7.2a records `labelGate` per ranking beside the ranked counts. |

**Owner card:** none is needed. Neither objection changes the goal or scope, costs money, touches security or data, cannot be undone, or is architectural. #1 is a spec-text and render fix; #2 is disclosure of an existing owner rule (O187). Record #2 in the WBS 6 decision list.

Accepted per severity / reported per severity: Critical 0/0 · High 0/0 · Medium 1/1 · Low 1/1 (total 2/2).

<!-- tool calls: {"bash": 8} -->
