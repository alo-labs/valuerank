# T-CONFIRM6-r249: triage of O209 confirmation round 7 (CONFIRM6-r249.md, HEAD f00bac4e)

Triager: Opus 5.5 at Medium effort, read-only. This file is the only thing I wrote.

**What I checked against:** `draft-r249.src.md` at f00bac4e (lines 63, 69, 98, 108, 114, 116, 184), `data/figures.json`, `data/swe_tracks.json` (records and `sources.*.sampling`), the generated `methodology.md` (:185-195) and `scores.md` (:321, :1428, :1480), and origin/main (`draft-r248.src.md`, `methodology.md`). I also read the earlier triages, `v-loop/t-val-r1.md`, `v-loop/v-fixes-r1.md`, `decisions.md` and `notes/decisions.md`.

**Tests and E380 lines:** `tests/test_draft_r249.py` gives 61 passed. src:63 and src:184 hash the same (md5 01d78751…) at 7ab77707, d43e215a and f00bac4e.

**Earlier triages:** T-REVIEW through T-CONFIRM5 and the triage-log are binding. Here is how the new items relate to them:
- None of L1-L3 repeats a logged objection.
- Round 4's L1 (T-CONFIRM4) fixed the *contents* of the src:69 parentheticals for max and aicd. Round 3's L3 added the ValueRank ranking to the src:162 examples. Neither covered the missing ValueRank *share* in src:69 or src:116, so L3 is new.
- Round 4's harness-band rule question, round 6's L8 and round 6's L10 stay deferred. They are not raised here.

## Round-6 per-item verdicts
- I spot-checked the FIXED verdicts for L1-L10. All hold:
  - The new pins `test_o209_r6_l1/l2/l3…` pass.
  - The src:98 VulcanBench and Argo-Bench sampling clause is present.
  - `swe_tracks.json` is unchanged.
- No non-FIXED verdict is reported, so there is nothing to rate there.

## Objections

All three are Low, and I rate none of them Medium:
- No score, rank, label or gate reads these sentences.
- The correct statement sits elsewhere in each case:
  - L1: the E268 paragraph on the same line names VulcanBench and Argo-Bench matching.
  - L2: src:114 says S1T reads VulcanBench's published standard error.
  - L3: `scores.md:1428` prints the ValueRank ranking's 77%/22%, and `scores.md:1480` prints leave-source-out:AA 22% "not identifiable".
- The 40% rule gives the same outcome for all three rankings (22%, 33%, 33% are all under 40%). A reader therefore cannot reach a wrong conclusion from any of the omissions.

All three were on main. I checked the same sentences verbatim in `draft-r248.src.md`, and the ValueRank ranking (O226) and VulcanBench (O230) were both already live there. They are pre-existing and not worsened by this release, but they are cheap and in scope.

"Red first" means a new `test_o209_r7_lN_*` in `tests/test_draft_r249.py` that asserts the new phrase is in `_body()` and the old one is not. Each fix lives in **text** (the draft src), not in generated code.

| # | Rating | Verdict | On main | Check (real files) | Exact fix |
|---|---|---|---|---|---|
| L1 | Low | ACCEPT | Yes | src:98 lists only LiveBench's metadata, Vals (history) and AI Coding Daily's labelled effort as the effort fields a record matches on. `swe_tracks.json` has all 25 `vulcanBench` records and all 30 `argoBench` records carrying `effort`. Argo `sourceLabel` ends in the effort (e.g. "GPT-6 Luna Low"), and VulcanBench's label carries it in parentheses ("GPT-6 Luna (low)"). The sentence is incomplete rather than wrong: the next clause ("Nothing is transferred across efforts") governs every board. Bug Hunt has its own key rule (E206), so leaving it out is correct | **Text, src:98.** Old: "AI Coding Daily's labelled effort. Nothing is transferred". New: "AI Coding Daily's labelled effort, VulcanBench's effort column and the effort in Argo-Bench's row label. Nothing is transferred". The new text has no figures or configuration names, so it is lint-clean. The sentence then names the union of boards less Bug Hunt, which is a scope set. Red first: pin "VulcanBench's effort column and the effort in Argo-Bench's row label". |
| L2 | Low | ACCEPT, amended | Yes | src:108 "Every other leaf stays at reporting precision (…)" is the S1M exclusion list. VulcanBench (`sampling.kind` publishedStandardError) is one of those leaves, and its published SE enters S1T only (src:114). The list names only the retired Vals case, so it reads as if no current leaf publishes an error. The Advisor's wording ("…E256, as VulcanBench's does since O230)") attaches a present-tense clause to a past one and breaks the agreement, so I restate it | **Text, src:108.** Old: "and, until O225, Vals' standard errors entered S1T only, E256)". New: "and, until O225, Vals' standard errors entered S1T only, E256; VulcanBench's published standard error enters S1T only, O230)". Lint-clean. Red first: pin "VulcanBench's published standard error enters S1T only, O230)". |
| L3 | Low | ACCEPT | Yes (the sentences are verbatim in r248; the ValueRank ranking was main at O226) | `figures.json` has `common.share.aa` 77% and `common.share.independent` 22%, and no src line uses either. The leading ranking is the one with the lowest independent share, but it is missing from both "today" statements. Low, because the outcome is the same and the figures are published in `scores.md` | **Text, src:69.** After "(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench)" insert "; the ValueRank ranking is {{fig:common.share.aa}} and {{fig:common.share.independent}} (Bug Hunt and VulcanBench)". **Text, src:116 (two places).** (a) "{{fig:aicd.share.independent}} in the AI Coding Daily ranking;" → "{{fig:aicd.share.independent}} in the AI Coding Daily ranking and {{fig:common.share.independent}} in the ValueRank ranking;". (b) "(leave-AA-out today: {{fig:max.share.independent}} and {{fig:aicd.share.independent}})" → "(leave-AA-out today: {{fig:max.share.independent}}, {{fig:aicd.share.independent}} and {{fig:common.share.independent}})". The figures go through `{{fig:…}}` markers, so the lint passes. Their 99% sum is build rounding and is acceptable. Red first: check that `draft-r249.src.md` contains "{{fig:common.share.independent}}" at least 3 times, and that the rendered body holds "in the ValueRank ranking" after "33% in the AI Coding Daily ranking". |

**Process:** re-render `draft-r249.md` and `perplexity/draft-r249.md`, regenerate `perplexity/changes-r249.md`, then run `tests/test_draft_r249.py`, `tests/test_leaf_enumerations.py` and `draft_figures check`. No generated code, data or `scores.json` changes, and the bundle hash does not move.

## E380 (owner-pending)
- **No finding.** src:63 and src:184 still carry the pending mark and the declined outcome. Their hashes are unchanged across three commits, and no accepted fix touches E380.
- **`methodology.md:191-192`:**
  - What they print: E380 as operative ("E380: valuation-outside rows are outside G and never hold"; "informational review only (E380), never holds a release") with no pending mark. This text is generated by `emit_docs` from `gates`, and it is not on main (main's `methodology.md` has 0 E380 mentions).
  - Where it went: round 1's triage did assign it to the Val-loop. The Val-loop triage (`v-loop/t-val-r1.md` objection 3) **rejected the published-text part** and accepted a ledger entry only. Its reason: nothing publishes before the owner answers. Under answer A the text is right; under B the build is redone without E380. `v-fixes-r1.md:14` verified the ledger entry and confirmed that no published text was changed.
  - My ruling: that decision is binding and the Advisor brings no new evidence. **The assignment holds, and this is not an objection now.**
  - Out of scope: adding a "pending" mark to generated gate text would also be wrong in a live release after an A answer. Changing how the gate rule reads is owner territory.
- Round 2's N5 stays an owner flag with no new evidence.

## Owner-decision flags
- None. L1-L3 restate O230 and O231 as registered. No fix touches E380's rule. VulcanBench stays v4 (O230).

## Assessor
Advisor run adequate: YES.
- **What it covered:** it verified all ten round-6 fixes against the data, swept every changed sentence, re-checked the E380 hashes and searched the earlier rounds for duplicates. All three of its findings reproduce against the real files.
- **"Not checked" list:** it is honest. Its gaps (lint on proposed text, `plan_cost_routes`, unchanged "today" figures) lie outside what f00bac4e changed.
- **One flaw:** its L2 wording needed amending.

Round clean: YES
Advisor run adequate: YES
