# Validator report, Val-loop round 2: v3.14.0 candidate at adfcc9d0

**Overall:** the data refresh, the cohort and the decision record meet the owner's goals. The commits after cfad58e2 broke nothing. Two of the round-1 fixes landed only partly:

- **Fix 1:** listed models still show 0% coverage in the ranking tables and the roster.
- **Fix 2:** the new changelog sentence says something false about who left the cohort.

Neither blocks the E380 answer, but both are reader-facing and should be fixed before merge.

I edited, committed and pushed nothing. `git worktree add` was refused (the shared `.git` is outside the sandbox), so I extracted HEAD with `git archive` into the scratchpad instead and deleted it afterwards. `git status --porcelain` in the working copy is empty.

## Checks I ran

- **Pinned rebuild** (`VALUERANK_NOW=2026-12-28T00:10:50Z`): `emit_docs`, `site.build`, `draft_figures manifest`, `build_scores` and `draft_figures render` all ran. The tree was unchanged afterwards (`git status` clean) and `draft_figures check` returned 0. Docs, site and scores.json reproduce byte for byte.
- **Targeted tests**: 9 files (leaf enumerations, draft r249, site viewmodel units and pages, emit_docs units and inclusion, wbs6 docs, draft figures, site templates): **324 passed in 10.85s**.
- **O209 review copy**: `cmp draft-r249.md perplexity/draft-r249.md` reports them identical. Regenerating `changes-r249.md` differs only in its hand-edited title line.
- **Commits after cfad58e2**: the data diffs from f440a974 to HEAD change only `extractor` strings and the S1T `targetProfile` text. There is no score, rank or anchor change. `value_v3.py` changes only the `EVIDENCE_FILES` description strings. Four test assertions were removed, and each was replaced by a stricter or updated one (`git diff f440a974 HEAD -- tests`).
- **Round-1 fixes present**:
  - The `claude-opus-5-6` page shows 90% coverage, an indicative block and three listed plans.
  - benchmarks.json names VulcanBench's owner as Morgan Linton, observed 2026-12-26.
  - methodology.md:37 and :151 both say 2026-12-26.
  - The changelog has no "None" and dates v3.13.0 December 17, 2026.
  - The ledger E380 entry is at ledger.md:3353.
  - The decision list carries the AGENTS.md line, the E380 deadline and the combined-choice lines.
  - The Vals note is in notes/decisions.md.

## Verdicts

**1. Every benchmark refreshed: MET**

- **AA:** chart 2026-12-26T22:54:29Z, snapshot 23:04:25Z, cost charts 23:03:45Z, Coding Agent Index 23:05:13Z, all under Index v5.1.1. The cutoff is 2026-12-28T00:10:50Z, so the inventory was 1.05 days old against the 7-day limit.
- **Non-AA sources** (`v3.sourceClocks`): all were captured 12-26 or 12-27 and last updated before the cutoff day, so O59 and O60 both pass. The "source clocks" gate passed (methodology.md release-gate table).
- **Not refreshed, each with a recorded reason:**
  - LiveBench release 20261216 (E373, under O211).
  - VulcanBench v5 (O230 and the 7.2c note).
  - Vals (notes/decisions.md, last line).
  - tbench.ai `sourceUpdated: null` was rejected in round 1.
- **Plan evidence:** the freshness check ran 12-26, the targeted four-stage searches 12-27, the monthly search 12-17, and the SemiAnalysis article was re-read 12-27.

**2. Cohort follows the inclusion rules: MET**

- I recomputed the near-frontier set from the 108 plotted points in `data/aa_frontier_capture.json`, using "highest frontier Index at a cost no higher". It gives 11 points, identical to the `near_frontier` list.
- All 17 frontier and 11 near points are cohort rows, and 13 rows are retained under O145, for 41 in all.
- I checked all 21 listed configurations, every missing leaf of each. Every one has a logged O36/O38 search dated 2026-12-27 in `data/leaf_evidence.json`.

**3. Published outputs consistent and honest: PARTLY**

- The figures agree and rebuild byte-identically.
- O166 is disclosed (methodology.md:207) and so is O187 (`labelGate.max`). E380 is marked pending in the ledger, the draft and the decision list.
- The gaps are objections 1 and 2.

**4. Autonomous decisions reasonable and within the delegation: MET**

- The decisions are recorded with a reason and the alternative not taken. E371 to E380 are all "pending owner ratification" (ledger.md:3281–3353).
- E371 follows O235's transfer rule. E372 is more conservative than O87 and O234 would allow (graded assumption, not reports). E379 records the v3.7.0 admission.
- I found nothing that should have gone to the owner and did not. See open question 2 for one borderline case.

**5. What a live-site reader would see: PARTLY**

- Production still serves v3.13.0 (`curl` finds 10 hits for v3.13.0 and none for v3.14.0). That is expected while E380 is pending.
- In the candidate, objections 1 and 4 apply.

## Objections

**1. Medium (new evidence: different surfaces from round-1 #1). Listed models still show "Coverage 0%, every leaf missing" in all three ranking tables and on the models roster.**
- `site/data/rankings.json`, `rankings-max.json` and `rankings-aicd.json` all give `claude-opus-5-6` coverage `pct 0.0`, every leaf listed as missing (10, 11 and 12 respectively), and `grade "missing"`.
- The rankings page shows all 41 rows by default (the route filter defaults to "All models" at rankings.html:48), so it renders "0% · 10 missing" for AA's top-Index model. Its own model page says 90% with one leaf missing.
- `/models/` renders "Claude Opus 5.6 (max) … not ranked – – – 0%", and the same for every listed row.
- A minimum-coverage filter hides these rows wrongly.
- **Cause:** `valuerank/site/viewmodel.py:325-342`. The `row is None` branch of `_entry` hard-codes `pct 0.0` and every leaf as missing. Fix 1 changed only `_model_doc`.
- This was already wrong on main for GPT-6.3 Astra (88771952 rankings.json: 0.0 with 10 missing), but now it reaches 21 rows.
- **Fix:** fill coverage and missing from each ranking's own `listedIndicative` entry (the missing lists differ by ranking). Use the same value for `coveragePct` on the roster. Write a red test on `rankings.json` for `claude-opus-5-6`: pct 90, missing `[VulcanBench…]`.

**2. Medium. The round-1 fix-2 changelog sentence is false: five of the "11 configurations leaving the cohort" are still in it.**
- `site/data/changelog.json` v3.14.0 says: "Most of the upward moves come from 11 configurations leaving the cohort — … GPT-6.1 Sol (two efforts), GPT-6.2 Astra (four efforts) …".
- In fact `gpt-6.1-sol` and the four `gpt-6.2-astra` rows are cohort rows in `data/scores.json` `models` (41 ids) and in `v3.listedIndicative`. methodology.md's Cohort section lists them as listed stubs (E370, O145).
- I compared the cohort against main:
  - Only six of the 11 left the cohort: Haiku 5.5 ×3, Opus 5.5, Sol (medium) and Luna (xhigh).
  - The other five left the ranking and were kept as listed stubs.
  - (Carbon and Muse Ember ×2 also left, but they were already unranked.)
- The r249 draft's M6 wording ("carried stubs … became listed rows") gets this right, so the outputs now contradict each other.
- **Fix:** reword to say 11 configurations left the ranking, of which six left the cohort under O145 and five stay one more release as listed stubs with no AA leaves (E370). Re-pin the wbs6 changelog test.

**3. Low (already on main). Bug Hunt raw value carries the wrong unit on model pages.**
- On `claude-opus-5-6` the leaf row reads "213.3 · % of the board's best planted plus best unplanted bugs fixed · 99.8". The raw 213.3 is the bug count (64.3 + 149.0), not a percentage.
- Main shows the same pattern (gpt-6-2-sol: 110.7).

**4. Low (wording already on main, now material). The home page never says that 3 of AA's 7 frontier families are not ranked.**
- The hero reads "ValueRank covers 41 frontier model configurations and ranks them…". In fact 20 are ranked, and Claude Opus 5.6, Sonnet 5.6 and GPT-6.3 Astra (which include AA's top Index) are listed for want of VulcanBench v4.
- Only the changelog and the model pages say so.
- **Fix:** add one generated sentence, for example "20 ranked; 21 listed with their gaps, including …".

## Open questions for the Orchestrator

1. Should objections 1 and 2 be fixed in this candidate? They touch only the site and changelog emitters, so they would need a re-render and the cloud verify at the new head.
2. The Anthropic search's stage 4 ran by hand instead of through O222's headless `/hyperresearch` pipeline. The decision list (Plan routes, "Haiku 5.5 search queries…") calls this "a deviation from O222" but files it under decisions taken. Should it be put to the owner as an explicit question on return? It is disclosed in `site/data/plans.json`, and the outcome is likely unchanged.
3. `perplexity/changes-r249.md` has a hand-edited title, "Changed text, r248 to r249 (v3.14.0)", where the tool writes "Changed text". Should the tool take a title argument, so the copy regenerates exactly?

<!-- tool calls: {"bash": 91} -->
