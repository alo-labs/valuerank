# O209 confirmation round 7: r249 / v3.14.0 (HEAD f00bac4e)

Advisor (Fable 5.2, Medium), read-only. All ten round-6 items are fixed against the data. No new High or Medium. The sentences f00bac4e changed are correct. The root cause is closed for what the scan sees; three Lows remain in sentences it cannot see, all on main. E380 is still marked as a pending editor proposal with its declined outcome, and its rule text is unchanged.

"draft:N" names the same line in `draft-r249.src.md` and `draft-r249.md`. Checked against `data/scores.json`, `data/figures.json`, `data/swe_tracks.json`, `quality.TRACKS`, the VulcanBench board capture, d43e215a, 7ab77707 and origin/main (88771952, `draft-r248.src.md`). `tests/test_draft_r249.py` and `tests/test_leaf_enumerations.py`: 66 passed. The worktree held one uncommitted change before this file, a telemetry row in `subagent-model-scores.csv`, which is not mine.

## Per-item verdicts (round 6)

| # | Verdict | Check |
|---|---|---|
| L1 | FIXED | draft:34 reads "A configuration that lacks only a leading ranking's added leaves is not excluded but listed beside that ranking (O38, O226): … AI Coding Daily runs mostly high and medium efforts. Argo-Bench runs no max effort and has not run every configuration below it". `listedIndicative`: 15 configurations beside the max-effort ranking lack only LiveBench 2.0 Overall, and 10 beside the AI Coding Daily ranking lack only AI Coding Daily or Argo-Bench. Records: AI Coding Daily 17 of 24 at high or medium; Argo-Bench 30 records, none at max. The old phrase is gone. |
| L2 | FIXED | `methodology.md:123` reads "at the weights O121 took from O49, as O230 shrank them beside VulcanBench (". "at the O55 weights" is absent. |
| L3 | FIXED | README:144, `scores.md:87`, `site/index.html:203` and the Frontier Leaders page read "the shared benchmarks (Artificial Analysis' leaves, Bug Hunt and VulcanBench) plus LiveBench 2.0 Overall". The FAQ (`site/methodology/index.html:213`) reads "beside Artificial Analysis' benchmarks, Bug Hunt and VulcanBench". |
| L4 | FIXED | `methodology.md:179` reads "Argo-Bench's 210 tasks (…), VulcanBench's published standard error in place of a count, AA-Omniscience's…". The stray "and" is gone. |
| L5 | FIXED | draft:98 adds "VulcanBench's published per-row standard error is read as it stands (O230), and Argo-Bench's mean task score is read as a binomial share over its task count (an assumption, O231)". All 25 VulcanBench records carry `stderr`; no Argo-Bench record does, and its source sampling is 210 tasks. |
| L6 | FIXED | `scores.md:339, 776, 1446` each carry a VulcanBench segment. Counts match `quality.leaves.vulcanBench.harness`: ValueRank ranking Codex 11, Antigravity 3, Claude Code 3, Muse Code 3; Frontier Leaders 1, 1, 2, 1; AI Coding Daily ranking Codex 8, Antigravity 2. |
| L7 | FIXED | `streamDescriptions.S1T` in all three rankings reads "…independent-task approximation), VulcanBench's published standard error and Bug Hunt's single-run dispersion…". draft:124 and `methodology.md:177` quote it exactly. The `scores.json` diff from d43e215a is 15 string leaves, each this insertion; no number changed. |
| L8 | FIXED (logged) | `data/swe_tracks.json` is unchanged from d43e215a. decisions.md:17 logs the deferral. |
| L9 | FIXED | draft:33 reads "it normally holds one configuration per family (two for a family whose second effort is a LiveBench site note, O227) only because". The FAQ reads "normally one per family at its top effort". The max-effort ranking has 5 rows from 4 families; Claude Fable 5.2's max record is the `siteNote`. |
| L10 | FIXED (tests, logged) | The test docstring records the three limits. `leaf_names.py` and the allowlist are unchanged. decisions.md:18 logs the per-parenthesis pass for v3.15. |

## Changed sentences (d43e215a to f00bac4e)

- **Draft:** lines 33, 34, 98 and 124, one span each. Each matches the data above.
- **`methodology.md`:** line 123 (L2), line 177 (L7) and line 179 (L4).
- **README:** line 144 (L3).
- **Site:** the index, Frontier Leaders and methodology pages carry the L3 and L9 wording; the model pages carry only the L7 string.
- **Grammar:** no change alters meaning. In draft:34 "that ranking" refers to "a leading ranking", and "below it" refers to max effort.
- **Renders:** `draft-r249.md` and `perplexity/draft-r249.md` are byte-identical. `perplexity/changes-r249.md` carries the L1 wording once.

## High

None.

## Medium

None.

## Low

No score, rank, label or gate depends on any of these, and the correct statement sits elsewhere in the draft for each. The fixes hold no literal figures or configuration names. I could not run the lint or the scan on them (see Not checked).

- **L1. draft:98, the record-matching sentence names two boards' effort fields and stops. On main.**
  - Text: "A record matches a cohort configuration when its source names the same model version and the effort AA plots: LiveBench's model metadata (and, while Vals ran a leaf, a Vals record's own reasoning effort), AI Coding Daily's labelled effort."
  - Data: VulcanBench and Argo-Bench records are matched the same way. The VulcanBench capture has an `effort` column per row, and every Argo-Bench `sourceLabel` ends in the effort (Low, Medium, High, Extra high).
  - The sentence names two current boards, so the scan skips it.
  - Fix, src:98: "AI Coding Daily's labelled effort." → "AI Coding Daily's labelled effort, VulcanBench's effort column and the effort in Argo-Bench's row label." The sentence then names the union less Bug Hunt, a scope set.
- **L2. draft:108, the list of published uncertainties that S1M leaves alone omits VulcanBench's. On main.**
  - Text: "Every other leaf stays at reporting precision (the captured pages carry no interval for any AA leaf ValueRank scores, Bug Hunt's owner publishes run values… that no v1 stream uses (E29), and, until O225, Vals' standard errors entered S1T only, E256)".
  - Data: VulcanBench publishes a per-row standard error that enters S1T only (draft:114, `sampling.kind` publishedStandardError). The list ends on a retired board and reads as if no current leaf has one.
  - Fix, src:108: "Vals' standard errors entered S1T only, E256)" → "Vals' standard errors entered S1T only, E256, as VulcanBench's does since O230)".
- **L3. draft:69 and draft:116, the "today" shares by data source skip the ValueRank ranking. On main.**
  - Text, draft:69: "the max-effort ranking is 67% AA-run (…) and 33% independent (…); the AI Coding Daily ranking is 67% and 33% (…)". draft:116 gives the leave-AA-out weight for the same two rankings, twice.
  - Data: `figures.json` holds `common.share.aa` (77%) and `common.share.independent` (22%), and no line of the source uses either. The leading ranking (O226) is the one a reader sees first, and its independent share is the lowest of the three. The 40% rule's outcome is the same for it.
  - Fix, src:69: after "(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench)" insert "; the ValueRank ranking is {{fig:common.share.aa}} and {{fig:common.share.independent}} (Bug Hunt and VulcanBench)".
  - Fix, src:116, both places: after "{{fig:aicd.share.independent}} in the AI Coding Daily ranking" add "and {{fig:common.share.independent}} in the ValueRank ranking"; and "(leave-AA-out today: {{fig:max.share.independent}} and {{fig:aicd.share.independent}})" → "(leave-AA-out today: {{fig:max.share.independent}}, {{fig:aicd.share.independent}} and {{fig:common.share.independent}})".
  - The two common figures round to a sum of 99; that is how the build prints them.

Considered and not raised:
- **draft:162,** "every board whose rows carry a date: AI Coding Daily's test dates… and Bug Hunt's report dates". Correct: only AI Coding Daily records carry `tested`; VulcanBench and Argo-Bench records carry no date.
- **`methodology.md:123`,** the new weight citation sits before a parenthesis that also lists the leaves outside software engineering, whose weights are O220's. The citation is no less exact than the one it replaced.
- **`swe_tracks.json` `rule` and `sources.livebench2Overall.harness`,** which name two rankings and "one run per model at its top effort". Neither string appears in `scores.json`, `raw-data.md` or the site.
- **`viewmodel.LEAF_NOTES["livebench2Overall"]`,** "at each model's top effort". I found it in no built site file.
- **`subagent-model-scores.csv`.** f00bac4e committed three telemetry rows (the Verifier's N-V1), and one more is uncommitted. It is not release content.

## Root cause

- **Closed for what the scan sees.** The scan passes, and the registry equals the non-AA leaves of `quality.TRACKS`. Round 6 added no allowlist entry and no scope set.
- **Allowlist reasons.** The seven entries are unchanged from round 6 and still true. I re-checked the `methodology.md:123` entry, because L2 edited that paragraph: the sentence after the allowlisted one still opens "By owner decision O230 (2026-12-08) every ranking adds VulcanBench Frontier v4".
- **Generated text.** `TRACK_LEADS`, the FAQ, the S1T counts, the harness line and the Sources bullets come from TRACKS, `SAMPLING_TASKS` and `swe_tracks.json`. README's Sources list has one bullet per registered board.
- **Counts.** Every leaf count in the draft, `methodology.md` and README matches the tables: 10, 11 and 12 leaves; six leaves outside software engineering, "and Argo-Bench" in the AI Coding Daily ranking; "8 of the ValueRank ranking's 10".
- **Below the threshold.** I swept the draft, `methodology.md`, README, `scores.md`, `raw-data.md`, the templates, `viewmodel.py`, `emit_docs.py`, `value_v3.py` and every `scores.json` string for sentences that name one or two boards beside a quantifier or a list word and lack VulcanBench or Argo-Bench. Apart from L1 and L2 above, each is history, a rule about that board alone, an example of few efforts per model, or the deferred harness-band rule.
- **Not closed:** L1 and L2 are the same fault in two-board lists. Both are Low, and both predate this release.

## E380 (owner-pending)

- **Marked** at draft:63 and draft:184: "editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds".
- **Rule text.** The E380 lines hash the same at 7ab77707, d43e215a and f00bac4e. The rule is not deleted, accepted or reworded, and no fix above touches either line.
- **Absent:** "as amended by E380".
- **Gate data.** `releaseHold.hold` is false with no held ranking.
- **For the owner, no fix proposed.** Round 2's N5 stands without new evidence. `methodology.md:191-192` also print E380 as operative with no pending mark; the first triage assigned that to the Val-loop.

## Checked and correct

- **Efforts.** LiveBench 6 max and 2 xhigh; AI Coding Daily 9 high, 8 medium, 4 low, 2 xhigh, 1 max; Argo-Bench 5 low, 8 medium, 10 high, 7 xhigh.
- **Excluded set.** 21 in the ValueRank ranking's list: 14 lack VulcanBench alone, 2 lack Bug Hunt and VulcanBench, 5 lack AA leaves. This matches draft:34.
- **Data files.** `swe_tracks.json`, `figures.json` and `plan_cost_routes.json` are identical at d43e215a and f00bac4e.
- **Earlier rounds.** None of L1 to L3 repeats a triaged objection. I searched the six triages and six reviews for "labelled effort", "stays at reporting precision", "entered S1T only", "common.share" and "leave-AA-out"; the only hits are round 4's L1 and L5 on the two leading rankings' share values and the single-leaf-source list, which are different points.

## Not checked

- `draft_figures check` and the leaf scan on the three proposed fixes; neither is in this round's allowed commands on edited text.
- The draft's other "today" figures; no figure or record changed since rounds 3 to 6 checked them.
- `data/plan_cost_routes.json` claims; no changed sentence reads it, and the file did not change.
- Built site pages beyond the index, Frontier Leaders and methodology pages, and `raw-data.md` beyond the board-name sweep.
- The full suite, builds and regeneration.

New High/Medium findings: 0
