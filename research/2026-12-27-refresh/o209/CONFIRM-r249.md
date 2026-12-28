# O209 confirmation: r249 / v3.14.0 (uncommitted fixes on cfad58e2)

Advisor (Fable 5.2, Medium), read-only. Two Medium findings remain, both in sentences the fixes introduced; no High. E380 is marked as a pending editor proposal with its declined outcome, and its rule is intact.

"draft:N" names the same line in `draft-r249.src.md` and `draft-r249.md`. I read the fixes as they stand in the worktree and checked them against `data/scores.json`, `data/plan_cost_routes.json`, `data/figures.json`, `data/price_records.json` and git history (origin/main, tags v3.12.0 and v3.13.0, 392dad79 and its parent).

## Per-item verdicts

| # | Verdict | Check |
|---|---|---|
| M1 | FIXED | Seven reports, all `admittedOn` 2026-12-03, dated 2026-11-26 to 2026-11-30; four fall before the window's first day (2026-11-28). |
| M2 | FIXED | `evidence.stagedSearch` is 2026-12-17; the 2026-12-26 entry is the freshness check; a 2026-12-27 targeted entry names Claude Opus 5.6 and Claude Sonnet 5.6. |
| M3 | FIXED | a6 (392dad79) API high is 9,037.99; its parent a5 is 5,668.20. |
| M4 | FIXED | origin/main index version 5.0.2 at 2026-12-17T04:41:09Z; HEAD 5.1.1. Both clauses read correctly. |
| M5 | FIXED | `neitherLeading` = 26 (41 − 5 − 10, no shared row); `excluded` = 21 (41 − 20). Both draft:34 and draft:179 are right. |
| M6 | FIXED | Max rows 8 → 5; Claude Opus 5.5 is out of `models[]`; GPT-6.1 Sol and GPT-6.2 Astra (max) are still cohort rows. Cosmetic: see N4. |
| M7 | PARTIAL | The mark, the declined outcome and both "E380 proposes to limit…" replacements are in at draft:63 and draft:184; no "as amended by E380" remains. The new "today" clause misstates the factor (N2). |
| M8 | FIXED | Ranked: GPT-6 Luna medium and high carry the E366 record, the three Claude Fable 5.2 rows are unverified, the other 15 are compatible as captured. Listed: four GPT-6.3 Astra rows, nine Claude 5.6 rows, five stubs. |
| L1 | FIXED | `side: "inside"` exists (Fable 5.2 (high), factor 1.0). |
| L2 | FIXED | Rationale wording only. |
| L3 | FIXED | |
| L4 | FIXED | Renders "(today: none)"; the split sentence reads correctly. |
| L5 | FIXED | Both are bare `models[].name` values. |
| L6 | PARTIAL | The present tense is gone, but the replacement gives a wrong event for Carbon's exit (N1). |
| L7 | PARTIAL | The chronology is right against v3.12.0 (7 rows) and v3.13.0 (8 rows), but the sentence is garbled (N3). |
| L8 | FIXED | 36 current pages: 24 exact, 12 with a residual (5 + 4 + 3); only the three Fable rows are ranked, and they are the only ranked rows with `residualDisclosed`. |
| L9 | FIXED | Max 1 against 1; AI Coding Daily 5 against 6, level configuration GPT-6.2 Sol (low). |
| L10 | FIXED | `emit_docs.py:1247` and `methodology.md:123` read "release 2026-11-06, O67, O211". |
| L12a | FIXED | AGENTS.md:19 reads "CritPt v2 (hard subset) replaced CritPt (until E367)". Owner's file: owner to confirm. |
| L12b | FIXED | "Terminal-Bench 4.1" in the six-evaluations list; the O49 history sentence keeps 4.0, correctly. |

## High

None.

## Medium

**N1. draft:55 says Carbon "left the cohort (O230)"; it did not leave the cohort at O230.**
- Text: "(Carbon was later offered on Google AI Ultra and Pro, and had no admitted route until it left the cohort (O230))".
- Data: at v3.12.0, the release after O230, `gemini-4-carbon` is a cohort row with tier "near". At v3.13.0 it is still in `models[]` as a retained row (tier "left cohort", O145). It is absent from `models[]` only at HEAD.
- draft:92 says it correctly: Carbon "leaves every ranking at O230".
- The wording is the triage's own (L6), so the error came in with the accepted fix.
- Fix (src:55): replace "until it left the cohort (O230))" with "until it left the cohort at the 2026-12-26 capture (it left every ranking at O230))".
- The pin at `tests/test_draft_r249.py:253` holds the old wording and needs the new one.

**N2. draft:63, the new "today" clause, reads as a factor beyond the limit; the figures are factors beyond the anchor.**
- Text: "Claude Fable 5.2 (max) stands 2.27× past the factor-2 limit in the ValueRank ranking and 2.62× in Frontier Leaders".
- Data (`gates.clip.api[0].valuationOutsideGate`): `beyondFactor` 2.266 and 2.616 are the row's cost over the API high anchor (17,359.50 and 31,599.79 USD). Read literally, the sentence puts the row at about 4.5× and 5.2× the anchor.
- The clause also names neither the basis nor the anchor for its first two figures. The same paragraph's O58 list uses the correct form: "3.83 above the high anchor (past the factor-2 limit)".
- This sentence is what the owner reads to decide E380, so the size of the breach must be right.
- Fix (src:63): "At the 2026-12-26 capture, Claude Fable 5.2 (max) stands 2.27× above the API high anchor in the ValueRank ranking and 2.62× in Frontier Leaders, both past the factor-2 limit, and its clipped and unclipped ValueRank API ranks differ (10 against 14)."
- The pin at `tests/test_draft_r249.py:212` holds the old wording and needs the new one. This changes the dated clause only, not E380's rule.

## Low

- **N3. draft:117, garbled L7 sentence.** It renders "that ranking's labels are withheld withheld from the O223 re-capture to O227; … withheld again from this re-capture." The word is doubled and the "(O187: …)" parenthesis was lost. Fix: "are withheld (O187: withheld from the O223 re-capture to O227; issued from O227 to O230; withheld from O230 to the 2026-12-17 re-capture; issued at v3.13.0 with the panel at the floor; withheld again from this re-capture)." The existing test pin stays valid.
- **N4. draft:63 and draft:117, sentence case around the inserted clauses.**
  - draft:63: the "today" sentence sits between the E380 heading and its rule, so the rule now starts lower-case after a full stop ("(10 against 14). on each basis, the clip-gate population G…"). Move the "today" sentence to the end of the E380 passage, after "by any step of ours.", which leaves the rule's text exactly as it was.
  - draft:117: "O187; At the 2026-12-26 capture" should read "O187; at the 2026-12-26 capture".
- **N5. draft:63, where the pending mark sits (owner flag, no fix proposed).** The mark is on the E380 heading. The clip-gate sentence just before it already states E380 as in force ("the valuation-outside rows E380 sets outside the gate … (E312, on reviewer 83; E380, 2026-12-27)"), as do two later parentheses ("a valuation-outside row never holds and needs no clearing dual run, E380"; "for anchor-eligible rows; E380"). The mark follows one sentence later, so a reader is not misled. Whether those clauses should read as proposals is part of the owner's E380 answer.

## E380 (owner-pending)

- Marked at draft:63 and draft:184 with "editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds". The ledger heading says the same.
- The rule is not deleted, accepted or reworded. The only changes inside it are the triaged L1 (field list: "above, below or inside") and L2 (rationale: "could not be cleared by any step of ours").
- All E380 mentions are retained.

## Checked and correct

- **Renders.** `draft-r249.md` and `perplexity/draft-r249.md` are byte-identical. `perplexity/changes-r249.md` carries each new sentence, N1 to N3 included, so it needs regenerating after those fixes.
- **Tests.** `tests/test_draft_r249.py` and `tests/test_draft_figures.py`: 54 passed.
- **`neitherLeading`.** Computed as cohort size minus the union of the two leading rankings' ranked rows; `data/figures.json` holds 26.
- **Gate figures in the "today" clause.** 2.27 and 2.62 match `beyondFactor`; ranks 10 against 14 match `clippedRank` and `unclippedRank`. Only the wording is wrong (N2).
- **Searches.** The 2026-12-27 targeted entries also cover Claude Fable 5.2, Kimi and OpenCode Go; the new sentence names only the Claude 5.6 pair and claims nothing further.
- **Entrants since v3.13.0.** Nine Claude 5.6 rows, GPT-6.3 Astra (low) and Muse Ember 1.1 (high) and (xhigh). Only the Claude 5.6 models are new models, so "which joined since" holds.
- **Carbon's routes.** No admitted Carbon route exists at v3.12.0 or v3.13.0, so "had no admitted route" holds.
- **Rejected items.** L11, L12c and L13 are untouched; I found no new evidence on them.

Not checked: `methodology.md:191-192` and the changelog's E380 wording (val-loop objection 3), and the lint (`draft_figures check`), which I did not run.

New High/Medium findings: 2
