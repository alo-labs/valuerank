# O209 confirmation round 3: r249 / v3.14.0 (uncommitted round-2 fixes on f440a974)

Advisor (Fable 5.2, Medium), read-only. The four accepted round-2 items are fixed. One new Medium, in a sentence the fixes did not touch (it is on main since r248); no High. E380 is still marked as a pending editor proposal with its declined outcome, and its rule text is unchanged.

"draft:N" names the same line in `draft-r249.src.md` and `draft-r249.md`. Checked against `data/scores.json`, `data/figures.json`, `data/plan_cost_routes.json`, `data/swe_tracks.json`, tags v3.12.0 and v3.13.0, and cfad58e2.

## Per-item verdicts

| # | Verdict | Check |
|---|---|---|
| N1 | FIXED | draft:55 now reads "until it left the cohort at the 2026-12-17 re-capture (it had left every ranking at O230; retained one release under O145)". `gemini-4-carbon` is tier "near" at v3.12.0, "left cohort" at v3.13.0 and absent at HEAD; no Carbon route exists at v3.13.0. The test pins the new text and bans "left the cohort (O230)". Wording note: L1 below. |
| N2 | FIXED | draft:63 reads "stands 2.27× above the API high anchor in the ValueRank ranking and 2.62× in Frontier Leaders, both past the factor-2 limit … (10 against 14)". 17,359.50 / 7,660.55 = 2.266; 31,599.79 / 12,081.54 = 2.616; `clippedRank` 10, `unclippedRank` 14. The old wording is gone and banned by the test. |
| N3 | FIXED | draft:117 reads "are withheld (O187: withheld from the O223 re-capture to O227; … withheld again from this re-capture)." No "withheld withheld". |
| N4 | FIXED | draft:63: the "today" sentence now follows "…by any step of ours.", and the rule again starts "on each basis" straight after the heading, as at cfad58e2. draft:117 reads "withheld, O187. At the 2026-12-26 capture the panel fell…" (a full stop where the triage proposed "; at"; the meaning is the same and the test pins it). |

## High

None.

## Medium

**M1. draft:58 says OpenAI's shared ChatGPT and Codex allowance "takes effect after this release's cutoff"; the registry records it in force from 2026-12-14.**
- Text: "**Announced change, not yet in force (reviewer 78)**: OpenAI's help center, updated 2026-10-31, announces that from December 2026 Plus, Pro and Business share one token allowance across ChatGPT and Codex (…per-plan sizes not yet published); it takes effect after this release's cutoff, so it flags nothing now, and the release at which it takes effect records it as a change to those plans' limits under O77".
- Data: `plan_cost_routes.json` `evidencePolicy.reportEligibilityProfile.partitionSplits` holds an OpenAI record dated 2026-12-14 for ChatGPT Plus and Pro 100/200/500, type "metering" ("no per-plan sizes published, so logged as metering (O99), splits nothing"). The 2026-12-17 search log says the same ("OpenAI Chat/Work shared meter 2026-12-14 (metering, logged)"). The release cutoff is 2026-12-28T00:10:50Z.
- The draft contradicts itself: draft:55 lists "OpenAI at 2026-12-14" among the metering announcements.
- Two claims are wrong: the change is in force before the cutoff, and it was recorded as metering, not as a limit change.
- A reader takes the October SemiAnalysis ChatGPT multiples as measured under a meter that still stands. The registry's own note records unpriced user claims of a lower per-token multiplier after the merge.
- On main: yes. r248 at v3.13.0 (cutoff 2026-12-17) carries the same sentence, and it was already stale there. Not raised in either triage.
- Fix (src:58): replace "it takes effect after this release's cutoff, so it flags nothing now, and the release at which it takes effect records it as a change to those plans' limits under O77 (registry `evidencePolicy.announcedChanges`)" with "it was announced after the 2026-11-01 cutoff and flagged nothing then; OpenAI's release notes put it in force on 2026-12-14, still without per-plan sizes, so it is logged as a metering record, which splits and flags nothing (O99, O101), and is re-typed if sizes are published (registry `evidencePolicy.announcedChanges` and `reportEligibilityProfile.partitionSplits`)". Change the bold label to "**Announced change, in force since 2026-12-14 (reviewer 78)**".
- Related, outside the draft: the two OpenAI items in `evidencePolicy.announcedChanges` still read "announced, not in force" at the 2026-11-01 and 2026-11-26 cutoffs. The Anthropic item was updated when it took effect; these were not.

## Low

- **L1. draft:55 against draft:117 and draft:98, "left the cohort" used two ways.** The N1 fix has Carbon leave the cohort at the 2026-12-17 re-capture, when it became a retained row. draft:117 has Claude Opus 5.5 (max) leave the cohort at the 2026-12-26 capture; at v3.13.0 it had the same status as Carbon (tier "left cohort", retained, absent at HEAD). draft:98 also dates a departure by the end of the retained release, and O145 (draft:32) says a retained row "stays a cohort row for this release". The parenthesis keeps the facts recoverable, so no reader is misled. Fix (src:55): "until it left the plotted cohort at the 2026-12-17 re-capture (it had left every ranking at O230; it was retained one release under O145 and left at the 2026-12-26 capture))"; the test pin at `tests/test_draft_r249.py` needs the new text. This is new evidence on N1's wording, not a challenge to the triage's date.
- **L2. draft:34, stale registered version.** "AI Coding Daily's 90-point columns (the four non-bug quality columns and Improve-Speed, O228)" is given as the leaf's registered version. Since O236 the leaf is 80 points (`swe_tracks.json` `sources.aiCodingDaily`: "= 80 points; O236"; draft:79 agrees). On main. Fix: "AI Coding Daily's 80-point columns (Laravel, React-TS, Python, Improve-Speed and Edge at the board's 2026-12-06 weights, O236)".
- **L3. draft:98, stale narrow reading.** "the 90-point binomial reading is a separately published sensitivity". The published narrow reading is n = 80 (`value_v3.AICD_NARROW_TASKS = 80`; draft:108: "the narrow reading, n = 80"). On main. Fix: "the 80-point binomial reading".
- **L4. draft:79, harness list.** "Claude Code, Codex CLI, OpenCode, Devin or DeepSeek's harness". The 24 captured records use Codex CLI (13), Claude Code (6), Antigravity (3) and OpenCode (2), and the source record names "Claude Code, Codex CLI, OpenCode, Antigravity, Muse Code". On main. Fix: "Claude Code, Codex CLI, OpenCode, Antigravity or Muse Code".
- **L5. draft:100 against draft:92 and the leaf table.** The provisional rule's example reads "no leaf with nominal weight ≥ 20% is missing (none in the max-effort ranking; FrontierCode in the AI Coding Daily ranking)". FrontierCode is 17.5% there (draft:75), and draft:92 says it fell below the 20-point line at O230. The rule is inactive under E235, so nothing depends on it. On main. Fix: "(none in the max-effort ranking and, since O230, none in the AI Coding Daily ranking; FrontierCode at 20.83% in the ValueRank ranking)".
- **L6. draft:55, search-cutoff definition omits the second mark.** "the date of the latest logged search not marked `singleProvider`". The four 2026-12-27 targeted searches carry `targetedCells`, not `singleProvider`, so the sentence read literally gives 2026-12-27, while the data and the same paragraph give 2026-12-26. The engine excludes both marks (`value_v3.py:816`). On main since the 2026-12-02 targeted search. Fix: "not marked `singleProvider` or `targetedCells`".

## E380 (owner-pending)

- Marked at draft:63 and draft:184: "editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds".
- Against cfad58e2 the passage from the E380 heading to the O58 heading differs in four places only: the pending mark, "(above, below or inside)" (L1 of round 1), "could not be cleared by any step of ours" (L2 of round 1), and the appended "today" sentence. The rule is not deleted, accepted or reworded.
- Both "E380 proposes to limit that remedy to anchor-eligible rows" clauses are present; "as amended by E380" is absent.
- For the owner, no fix proposed: the "today" sentence names only Claude Fable 5.2 (max). The E380 review flag also lists Claude Fable 5.2 (xhigh) on the ValueRank API basis (1.23× above the anchor, inside the factor-2 limit, ranks 14 against 15) and the max row on the Plan basis (1.48×, ranks 14 against 17). Only the max API row is past the factor-2 limit, so the sentence is right about what would hold the release.
- N5 of round 2 stays an owner flag; I found no new evidence on it.

## Checked and correct

- **Diff scope.** `git diff HEAD` of the source changes lines 55, 63 and 117 only, six edits, all reviewed above. No other sentence moved.
- **Renders.** `draft-r249.md` and `perplexity/draft-r249.md` are byte-identical. `perplexity/changes-r249.md` carries the three new sentences and none of the old wordings.
- **Tests.** `tests/test_draft_r249.py`: 29 passed.
- **Gate data.** No ranking holds (`releaseHold.hold` false); the three Fable 5.2 rows are the only `valuationOutsideGate` rows, and none sits in the AI Coding Daily ranking.
- **Round-1 figures re-read.** `neitherLeading` 26, `excluded` 21, `rankedAny` 20, cohort 41 (17 frontier, 11 near, 13 retained); max 5 ranked and AI Coding Daily 10; the 13 retained names match the rows that were plotted at v3.13.0.
- **Label chronology.** Max-effort panel sizes at v3.12.0 (7), v3.13.0 (8) and HEAD (5) match draft:117.
- **Coverage sentence.** draft:179 "5 of 41 … against 8 of 38 at v3.13.0" matches the tags.
- **Searches.** Staged all-provider search 2026-12-17; freshness check 2026-12-26; the 2026-12-27 targeted searches name Claude Opus 5.6 and Claude Sonnet 5.6. `planResearchClocks` agrees.
- **Capture.** draft:162's entrants and exits match `figures.json` `aa.vertexChanges`; 112 catalog models, 108 plotted, 17 vertices.
- **Rejected items.** L11, L12c, L13 and N5 are untouched.

## Not checked

- Lines 101–111, 113–116 and 118–183 of the draft were not re-read in full this round. I read lines 1–100 and 117 closely, and in the rest only the sentences that speak of today, of this release or of the 2026-12-26 capture.
- The ledger line (draft:184) beyond its r249 entry.
- `methodology.md`, the changelog and README wording, including whether the draft:58 sentence has a twin there.
- The `draft_figures check` lint and `tests/test_draft_figures.py` (not in this round's allowed commands).
- The uncommitted change to `subagent-model-scores.csv` (not part of the draft).

New High/Medium findings: 1
