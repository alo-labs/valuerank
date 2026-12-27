**A-loop round 6 advice on PLAN.md revision 33: one Medium objection, so this round is not clean if the Triager accepts it.**

## ta6 fixes

All three accepted ta6 objections are fixed in the plan text.

| ta6 # | Fix in revision 33 | Check |
|---|---|---|
| 1 (Medium) | WBS 6a writes draft r249 with a red test on the latest draft body, puts it under the O209 review, and adds an acceptance line; 7.2a runs render and check | Present. Revisions 32 and 33 tightened the test (case-sensitive field names; v5.1.1 at r248:28, :42, :76). |
| 2 (Low) | WBS 6b adds the generated O127 sentence, defined by the `plan_admission.py:520` predicate with no literal date; 6a rewords line 95; 7.2a records the passing-cell count | Present. |
| 3 (Low) | 7.2c re-reads the v5 page and repository HEAD on the rehearsal day, and the AGENTS.md:19 clause is written from that read before 7.4 and 7.5 | Present. |

## Objections

**1. WBS 6a (and 7.2a, Risks): r249 does not cover the Frontier Leaders ranking falling below the eight-row floor, or other present-state sentences in r248. Severity: Medium.**

- **Problem:** 6a scopes r249 to "carrying E367–E370 and E379". The refresh also changes release state that r248 states by hand, and none of it is in 6a's content list or red test.
- **Evidence, Frontier Leaders panel:**
  - Today that ranking has 8 rows, exactly the floor (`data/scores.json` `v3Tracks.max`: `n` 8, `minRows` 8, `labelGate` null).
  - Three of the eight leave: Claude Opus 5.5 is out of `aa/cohort.json`, and GPT-6.2 Astra (max) and GPT-6.1 Sol (max) become carried stubs with no cost (E370).
  - No new row can enter:
    - LiveBench 20261106 has only the max row for Muse Ember 1.1.
    - GPT-6.3 Astra (max) is already listed for a missing VulcanBench leaf.
    - The Claude 5.6 rows have neither leaf.
  - So the panel is about 5 (my count from current data, not a build). Below 8 the check cannot be computed and `label_gate` withholds the labels under O187 (`value_v3.py:3063-3070`).
  - This was the v3.12.0 state: commit 844a7493 had `n` 7, `attemptCheck.tau` None, labels withheld, hold false.
- **Evidence, r248 line 117:**
  - It says by hand "at E41's eight-configuration floor since Muse Ember 1.1 joined at the 2026-12-17 re-capture, so the statistic is defined and Frontier Leaders' interval labels are issued again", and again "at E41's floor, so the gate lets its labels stand".
  - It carries `{{max:diagnostics.workloadCrossCheck.attemptCheck.tau|.2f}}`. `fmt(None, '.2f')` raises `FigureError` (`draft_figures.py:107-108`; I ran it).
  - r247 used different wording with no tau placeholder for the suppressed state.
  - So `draft_figures render` fails on an r249 that keeps this line. The plan would first see that in the 7.2a rehearsal, the day before the build.
- **Evidence, other hand-typed present-state sentences in the r248 body:**
  - Line 63: "data/v3_dual_run*.json now holds the latest, the a13 anchor objects against the a14 re-freeze, anchor version `v3-2026-12-17-a14`". After 7.2 it is a14 against a15.
  - Line 162: "Today the capture, the third under Intelligence Index v5.0.2 … was taken at {{fig:aa.capturedAt}}". After the build it is the first under v5.1.1. This is a present-tense Index statement outside the three that 6a names.
  - Line 162: "band tokens publish for the nine ranked GPT-6 Luna, GPT-6.1 Sol and Claude Haiku 5.5 rows … Claude Fable 5.2 alone keeps outcome (4)". Haiku 5.5 has left the cohort and GPT-6.1 Sol (max) is a stub. WBS 3e may also change the list of unverified rows.
- **Why nothing else catches it:**
  - `draft_figures check` passes today with these literals.
  - The O209 review works from a changed-text extract. `perplexity/changes-r248.md` opens "text not shown here is unchanged and was reviewed in earlier rounds", so a stale sentence left unchanged is never shown to the reviewer.
  - The plan does not name the extract or review-copy step at all (`perplexity/tools/changed_text.py`, `review_copy.py`; a finding at v3.13.0, `e4f/TDD-LOG.md:53`).
- **New evidence:** a6 #1 and r26/r27 covered leaf, basket, field and Index wording only. No triage file mentions O187, the label gate or lines 63, 117 or 162.
- **Fix:**
  - Extend 6a's content list:
    - Line 117: reword for the suppressed state, on the r247 pattern, with no tau placeholder that can be None.
    - Line 63: the a14-against-a15 dual run.
    - Line 162: the capture sentence, and the banded-row sentence taken from the 3e result.
    - Every other body sentence beginning "Today" without a placeholder: re-read against the rehearsal's scores.
  - Extend the red test: the body has no "a13 anchor objects against the a14", no "third under Intelligence Index v5.0.2", and no "labels are issued again" in a present-tense sentence.
  - Run a first `draft_figures render` on r249 against a pinned scratch build as soon as WBS 1–3 allow, not only in 7.2a.
  - Name the regeneration of `perplexity/changes-r249.md` and the review copy with `perplexity/tools/`. Have the O209 reviewer also read the "Today" sentences that did not change.
- **Why Medium:** the rehearsal would catch the render failure, but only a day before the build. The stale literals would not fail anything, and "the specification governs" (`emit_docs.py:1185`). The Triager may weigh the rehearsal catch more heavily.

**2. WBS 6 decision list, Risks and changelog: the Frontier Leaders effect is not forecast or disclosed. Severity: Low.**

- **Problem:** The forecast covers only the ValueRank ranking ("about 18-20 of 41"). For Frontier Leaders the plan says only "had 8", with figures to come from 7.2a. The foreseeable result is about 5 ranked and interval labels withheld again under O187. That is a visible change on the ranking the owner calls Frontier Leaders, and it is in neither the decision list nor the risks.
- **Evidence:** Past releases noted this change in the changelog: `valuerank/site/changelog.py:37` ("interval labels are issued again (O187)") and `:45` ("withheld again (O187)"). On current data AI Coding Daily goes from 14 to about 10 and ValueRank from 29 to about 18; both stay above the floor.
- **Fix:**
  - Add to the first decision-list item and to Risks: Frontier Leaders about 5 of 41, below E41's floor, labels withheld (O187), no hold.
  - Add the same line to the v3.14.0 changelog note.
  - Have 7.2a record `labelGate` per ranking beside the ranked counts.
  - No owner card: this is the existing rule applying, and no decision changes.

## Other checks, no objection

- **Anchors:** after the three rows leave, the Frontier Leaders a15 freeze still has at least two API references (Gemini 4 Neon, GPT-6.2 Sol, Muse Ember 1.1) and two Plan references. `MIN_ANCHOR_REFERENCES` is 2 (`value_v3.py:1787`), so the main-workload freeze does not raise. AI Coding Daily's five Plan references all remain.
- **Release hold:** a panel below the floor did not hold the release at v3.12.0 (`gates.hold` false), so the 7.2a `releaseHold` criterion is still reachable.
- **Tiers:** none looks wrong. 6a at high and 6b at medium are right.
- **Owner decisions:** nothing since revision 30 changes one. PR #7 stays open with a recorded recommendation. VulcanBench stays on v4 under O230, and 7.2c is correctly a readiness note with no what-if run.
- **Order:** the AGENTS.md:19 clause is written after the 7.2c re-read and before 7.4 and 7.5, which is consistent.

## Tally

Critical 0 · High 0 · Medium 1 (#1) · Low 1 (#2). Total 2.

<!-- tool calls: {"bash": 37} -->
