**A-loop round 7 advice on PLAN.md revision 37 (Advisor, read-only)**

Both accepted ta7 objections are fixed, and I found one Medium and one Low on the whole plan, so by my rating this round is not clean.

**ta7 fixes**

| ta7 # | Fixed? | Where |
|---|---|---|
| 1 (Medium): r249 withheld-label state | Yes | WBS 6a covers line 117 (no tau placeholder that can be None), line 63 (a14 against a15, `{{max:anchorVersion}}`), line 162 (v5.1.1, banded rows from 3e), the extended bans, changes-r249.md and its review copy, and the O209 reading of unchanged "today" clauses. 7.2a is the render gate with an amendment path, and the acceptance line matches. |
| 2 (Low): Frontier Leaders disclosure | Yes | Decision list ("about 5 of 41 against 8 … withheld under O187, no hold"), the Risks bullet, the changelog sentence, and 7.2a recording `labelGate` per ranking. |

The 7.2c readiness note matches `third-party/vulcan/v5-status/` (307 to the v4 board, HEAD 9dcdd8e6 with no v5 data). v4 stays under O230.

**Objections**

**1. WBS 6a / 7.2a: r249 will fail `draft_figures check` once Claude Opus 5.5 and Haiku 5.5 leave the cohort, and its Index-reconciliation sentences will be false. Severity: Medium.**

- **Location:** WBS 6a (content list and red test), the 7.2a render gate, and the acceptance line "`draft_figures check` passes".
- **Problem, the check:** `known_names` builds its digit-name list from `scores["models"]` (draft_figures.py:517-527), and `lint` strips only those names before looking for unmarked counts (:552-600). Opus 5.5 and all three Haiku 5.5 rows are absent from `aa/cohort.json` (41 ids). After the refresh, "5.5" in a hand-typed sentence therefore reads as a figure.
- **Evidence, the check:** I ran `lint` on r248 with the departing names removed. It passes today (0 problems) and then gives 5 problems:
  - line 43: "At this release every cohort configuration … except the three Claude Opus 5.5 rows" (unmarked count "5.5 rows").
  - line 44: "the Claude Opus 5.5 rows reproduce it within 0.04%" (same).
  - line 55: the "Today the latest staged all-provider search…" sentence, which names Claude Haiku 5.5 twice.
  - line 162: "nine ranked GPT-6 Luna, GPT-6.1 Sol and Claude Haiku 5.5 rows" (two problems). 6a already rebuilds this one.
- **Why the plan misses it:** 6a's `check` runs against the old scores.json and passes, so the failure first appears in the 7.2a rehearsal, a day before the build. The "today" re-read rule does not cover the line 43 and 44 sentences, because neither contains "today".
- **Problem, the content:** these sentences are also false on the 2026-12-26 pages, and the check does not catch all of them. I recomputed Σ weightedCostPerTask ÷ weight × tasks (AutomationBench 100, FrontierPhysics 54) against `aa/aa-pages.json`:
  - 24 of 36 pages are exact (≤1e-6).
  - 12 Claude pages are not: Opus 5.6 ×5, Sonnet 5.6 ×4 and Fable 5.2 ×3, the worst being Opus 5.6 medium at −8.75e-4.
  - So "every cohort configuration reproduces its total exactly except the three Claude Opus 5.5 rows, 0.03–0.04%" is wrong in count, rows and size.
  - "the reconstructed nine-evaluation total exceeds AA's published Index total" (line 43) is wrong in sign for all five Opus 5.6 rows.
- **Sentences that would ship unchanged with no check failing:**
  - line 43, second sentence: "except the Claude Opus 5.5 and Claude Fable 5.2 rows".
  - line 47: "Since O175 the Claude Opus 5.5 rows (one row since the O223 re-capture) … are complete, so …" (dated, so lint passes).
  - the comment at basket.py:41: "except the Claude Opus 5.5 and Fable 5.2 rows, 0.02-0.07%".
- **Rule:** the latest draft governs the published methodology (emit_docs.py:1185); O175's band is 1e-3 (basket.py:104). This is the same class as ta7 #1: a deterministic failure first seen at 7.2a, plus stale governing text. No triage file covers lines 43/44/47 or the lint name list.
- **Fix:**
  - Add lines 43 (both sentences), 44 and 47 to 6a's content list, rewritten from the 2026-12-26 pages. Prefer placeholders or a generated list from `rows[].cost.indexReconciliation`, and drop or generalise the sign claim.
  - Reword line 55's OpenCode Go example so it names no departed configuration undated.
  - Add a 6a pre-check that runs `draft_figures.lint` on r249 with the name list built from the new cohort (`aa/cohort.json` display names plus the static names), red on r248 and green on r249. This moves the failure from 7.2a to 6a.
  - Widen 6a's re-read rule from "today" clauses to undated present-state sentences ("at this release", "now", "since O…") that name a model.
  - Update the basket.py:41 comment in WBS 1.1.

**2. WBS 3 / 6 / 7.2c: the live v4 page no longer says it is archived, and published text still says "archived", "v4 only on request" and "v5 is draft data". Severity: Low.**

- **Location:** WBS 3 swe_tracks row and the line "VulcanBench v4 is archived"; WBS 6 (only the AGENTS.md:19 clause is planned); 7.2c; the decision-list item "since AGENTS.md:19 says v4 runs only on request".
- **Evidence:** I diffed the visible text of the two captures of `leaderboard.html`.
  - 2026-12-17 (`research/2026-12-17-ember-1-1-admission/third-party/vulcan/leaderboard-live.html`): title "Frontier v4 leaderboard (archived)", a banner "Archived 2026-12-05 when the Frontier v5 board launched; Frontier v4 runs only on request", and a link "See the Frontier v5 leaderboard".
  - 2026-12-26 (`research/2026-12-27-refresh/third-party/vulcan/leaderboard-live.html`): title "Frontier v4 leaderboard", with no banner, no "on request" and no v5 link. "archiv" occurs 0 times in the page and the CSV, and `capture.json` has `"archived": null`.
  - The board data is unchanged (CSV byte-identical, "Updated 2026-12-15").
  - `third-party/README.md:22` and :78 still describe it as "archived board, unchanged", so nobody recorded this.
- **Problem:** v3.14.0 would publish statements the plan's own captures contradict or no longer support:
  - emit_docs.py:1240, which becomes methodology.md:128: "runs v4 only on request; its v5 board is draft data, run at top effort only" (present tense).
  - r248:80, the governing leaf table: "v4 runs only on request; the v5 board is draft data run at top effort only".
  - the label `VULCAN_LABEL = "VulcanBench Frontier v4 (archived)"` (quality.py:69), printed in every missing-leaf listing.
  - swe_tracks `benchmark: "… (archived suite; …)"`, and the O38 search-note boilerplate "the v5 board is draft data at top effort only" (data/leaf_evidence.json:15374 pattern), which the new searches would copy.
  - ta4 #5 fixed only AGENTS.md:19 and ruled on the quality.py:66 comment. These published surfaces and the banner removal are new evidence.
- **Why the owner cares:** the owner's planned move to v5 (O230) rested on v4 being archived. The publisher appears to have withdrawn v5 and restored v4 as its live board, which also changes the "ask for v4 runs" alternative.
- **Fix (no owner decision changes; O230 and the label's meaning stay):**
  - Reword emit_docs.py:1240 and r249:80 to dated facts: "archived 2026-12-05; as of <7.2c re-read date> the page carries no archive notice and the v5 page redirects to v4". Put this under the O209 review and add a red-test ban on present-tense "v5 board is draft data".
  - Keep `VULCAN_LABEL` and record the choice (keep, reason, alternative) in the decision list. A rename touches about 46 golden and site files; do it only if the owner wants.
  - New O38 search notes use the dated wording.
  - The 7.2c note, the decision list and the coordinator message state the banner removal.
  - Correct `third-party/README.md`.
  - 7.2c's rehearsal-day re-read also hashes the v4 CSV and page. If the board gained rows, that goes in the note and decision list for a later release; it is not an AA source, so the cutoff does not move.

**Checked with no objection**

- `METHODOLOGY_VERSION` 3.11.0 → 3.12.0 is right.
- The cutoff window, the 7-day inventory bound and the price and freshness clocks are consistent with a 2026-12-31 build.
- The worst reconciliation error (8.7e-4) is confirmed and inside O175's band, though close to it.
- No decision the Orchestrator took needs an owner card, and no tier looks wrong.

**Tally:** Critical 0 · High 0 · Medium 1 · Low 1 (total 2).

<!-- tool calls: {"bash": 33} -->
