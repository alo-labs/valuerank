# O209 confirmation round 5: r249 / v3.14.0 (HEAD a7d6c1f5)

Advisor (Fable 5.2, Medium), read-only. All seven accepted round-4 items are fixed, and both Orchestrator-ruled deviations hold against the data. No new High or Medium. The sweep for enumerations that predate VulcanBench (O230) and Argo-Bench (O231) found nine more Lows, all on main and none in a sentence round 4 changed. E380 is still marked as a pending editor proposal with its declined outcome, and its rule text is unchanged.

"draft:N" names the same line in `draft-r249.src.md` and `draft-r249.md` (the two files align line for line). Checked against `data/scores.json`, `data/figures.json`, `data/plan_cost_routes.json`, `data/swe_tracks.json`, `data/leaf_evidence.json`, tags v3.12.0 and v3.13.0, origin/main (88771952, `draft-r248.src.md`), cfad58e2, f440a974 and 7ab77707.

## Per-item verdicts (round 4)

| # | Verdict | Check |
|---|---|---|
| L1 (Medium) | FIXED | draft:114 reads "S1T reads one source-supported uncertainty, VulcanBench's published per-row standard error (O230; Vals' for Vibe Code Bench was the other until O225, E236); the other leaves use task-count approximations". draft:108 inserts "VulcanBench from a normal with its published per-row standard error (O230), Argo-Bench with n equal to its task count, its mean task score read as a binomial share (an assumption, O231)," before the AI Coding Daily clause. draft:89 reads "had no source-supported standard error until O230 added VulcanBench". Data: `sources.vulcanBench.sampling.kind` is publishedStandardError and all 25 VulcanBench records carry `stderr`; `sources.argoBench.sampling` is 210 tasks, "mean task score read as a binomial share, an assumption", and no Argo-Bench record carries `stderr`. Engine: `sampling_sd` returns the record's `stderr`; `binomial_leaf` is true for Argo-Bench and false for VulcanBench. Deviation (b) is sound: the count is stated at draft:83. |
| L2 | FIXED | draft:148 reads "to every agent-run leaf the branch registers (Bug Hunt and a Terminal-Bench gap fill; AI Coding Daily and VulcanBench, also run in agents, are not stressed)" and "transfers to Bug Hunt". draft:179 reads "Bug Hunt, AI Coding Daily, VulcanBench and a tbench.ai gap fill measure model+harness stacks". `agent_run_leaves` returns Bug Hunt and a tbench.ai Terminal-Bench only, as the registered rule in `scenarios.namedBranches` says; the branch is unevaluable. The deferred rule question is not raised. |
| L3 | FIXED | draft:162 reads "(Bug Hunt and VulcanBench in the ValueRank ranking, with LiveBench 2.0 Overall in the max-effort ranking, and with AI Coding Daily and Argo-Bench in the AI Coding Daily ranking;". The leaf tables give the independent leaves as {Bug Hunt, VulcanBench}, plus LiveBench 2.0 Overall, and plus AI Coding Daily and Argo-Bench. |
| L4 | FIXED | draft:162 lists LiveBench 2.0, AI Coding Daily, VulcanBench, Argo-Bench, the Bug Hunt scoreboard, tbench.ai and Cognition's board: the seven entries of `v3.sourceClocks`. |
| L5 | FIXED | draft:116 reads "(Bug Hunt Bench and VulcanBench; LiveBench 2.0 Overall in the max-effort ranking; AI Coding Daily and Argo-Bench in the AI Coding Daily ranking)", matching the single-leaf independent sources of each leaf table. |
| L6 | FIXED | draft:80 renders "(last update before the archive 2026-11-24; rows were added on request until the board's own date of 2026-12-15)" from `{{fig:source.vulcanBench.updated}}`. draft:83 reads "the board (v1.4.3; data of 2026-12-22 at this capture)". `sources.vulcanBench.updated` is 2026-12-15 and `sources.argoBench.updated` is 2026-12-22. Deviation (a) is sound: the literal equals the figure, and the sentence is dated. |
| L7 | FIXED | draft:55 reads "is logged with one of the two marks" and "; `targetedCells` marks a search of named model and plan cells". The search log has two `singleProvider` entries and six `targetedCells` entries, each scoped to named models and plans; the latest unmarked search is 2026-12-26. |

## Changed sentences (7ab77707 to a7d6c1f5)

The source diff touches ten lines: draft:55, 80, 83, 89, 108, 114, 116, 148 (two spans), 162 (two spans) and 179. Each changed sentence matches the data and the triaged fix text, and I found no grammar or punctuation fault that changes meaning. No file under `data/` or `valuerank/` changed in the commit.
- **draft:114.** "was the other until O225" passes over Code Migration v1.1, whose three records also carry Vals' standard error and which left at O221. O225 is when the last Vals leaf left, so the sentence is not wrong; the wording was inherited ("was the one"). Not raised.
- **draft:89.** "has no leave-Vals-out branch and had no source-supported standard error until O230 added VulcanBench" mixes tenses correctly: the first clause still holds, the second ended at O230.
- **draft:108.** "its task count" and "its mean task score" both refer to Argo-Bench, with no competing antecedent.

## High

None.

## Medium

None.

## Low

All nine are the round-4 class: text that predates O230 and O231. All are on main (each quoted phrase is in `draft-r248.src.md`). No score, label or gate depends on any of them. Each fix adds leaf names and decision numbers only, or sits in a dated sentence, so it is lint-clean.

- **L1. draft:69, the independent-weight shares name two leaves each; the data has three and four.**
  - Text: "33% independent, meaning executed by a party other than AA (Bug Hunt and LiveBench 2.0 Overall); the AI Coding Daily ranking is 67% and 33% (Bug Hunt and AI Coding Daily)".
  - Data: the max-effort leaf table marks Bug Hunt (8.16), LiveBench 2.0 Overall (15.31) and VulcanBench (10) as independent, which sum to 33.5. The AI Coding Daily table marks Bug Hunt (10), AI Coding Daily (8.33), VulcanBench (10) and Argo-Bench (5), which sum to 33.3. The leaves the draft names sum to 23.5 and 18.3, so the list does not reproduce the share printed beside it.
  - This is the most visible of the nine, because it is a "today" statement whose parts do not add up.
  - Fix, src:69: "(Bug Hunt and LiveBench 2.0 Overall)" → "(Bug Hunt, LiveBench 2.0 Overall and VulcanBench)"; "(Bug Hunt and AI Coding Daily); a gap fill" → "(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench); a gap fill".
- **L2. draft:33, the common-leaf ranking's leaf set and weights are described as before O230.**
  - Text: "a third ranking scores every cohort configuration with AA's leaves and Bug Hunt, at any effort, on the 10 leaves the leading rankings share (ten at O121, eleven from O210 until O220), at the software-engineering weights O121 took from O49 … (FrontierCode 20.83, Terminal-Bench 16.67, Bug Hunt 12.5)".
  - Data: the ValueRank leaf table is AA's eight leaves, Bug Hunt and VulcanBench (10). The three weights shown are O49's 25, 20 and 15 shrunk by O230 to share 50 points; they sum to 50, not the 60 the group carries. The count history skips the nine leaves between O220 and O230. Fourteen cohort configurations are unranked today for lacking VulcanBench alone (`listedIndicative[].missing`), so "AA's leaves and Bug Hunt" understates what the ranking needs.
  - Fix, src:33: "with AA's leaves and Bug Hunt, at any effort" → "with AA's leaves, Bug Hunt and, since O230, VulcanBench, at any effort"; "(ten at O121, eleven from O210 until O220)" → "(ten at O121, eleven from O210 until O220, nine until O230)"; "Bug Hunt {{fig:common.weight.bugHunt}})" → "Bug Hunt {{fig:common.weight.bugHunt}}, as O230 shrank them in proportion beside VulcanBench's {{fig:common.weight.vulcanBench}})".
- **L3. draft:71, "the leaves outside software engineering are the same in both (six since O220…)".**
  - Data: the AI Coding Daily table has seven leaves outside software engineering; Argo-Bench sits in the general-professional-work group (draft:83, O231), and the max-effort table has six.
  - Fix, src:71: "are the same in both (six since O220" → "are the same in both, apart from Argo-Bench in the AI Coding Daily ranking since O231 (six since O220".
- **L4. draft:34, the closed source list (E239) omits the two boards.**
  - Text: "and LiveBench and AI Coding Daily for the leaves they run, E257".
  - Data: `swe_tracks.json` `sources` registers `vulcanBench` (publisher VulcanBench) and `argoBench` (publisher TextQL) on the same footing as LiveBench and AI Coding Daily.
  - Fix, src:34: "and LiveBench, AI Coding Daily, VulcanBench and TextQL (Argo-Bench) for the leaves they run, E257".
- **L5. draft:34, the registered-version list (E237) omits the two boards.**
  - Text: "(FrontierCode 2.0, Terminal-Bench 4.1, Bug Hunt Bench, LiveBench 2.0 release 2026-11-06 (O211), AI Coding Daily's 80-point columns (…, O236))".
  - Data: `sources.vulcanBench.benchmark` is "VulcanBench Frontier v4 (archived suite; combined score)" and `sources.argoBench.benchmark` is "Argo-Bench v1.4.3 (TextQL; All settings view)".
  - Fix, src:34: after "at the board's maxima, O236)" insert ", VulcanBench Frontier v4 (O230), Argo-Bench v1.4.3 (O231)".
- **L6. draft:38 and draft:28, two more source lists.**
  - draft:38: "a third-party record (Bug Hunt, tbench.ai, Vals, LiveBench, AI Coding Daily) that is silent on fallback matches by model and effort". The rule covers the 55 VulcanBench and Argo-Bench records too.
  - draft:28: "the leaves the two rankings add (O53) = the records of `data/swe_tracks.json` (E257): LiveBench 2.0 Overall … and AI Coding Daily's …". The file holds 25 VulcanBench and 30 Argo-Bench records, more than the 32 of the two boards named.
  - Fix, src:38: "(Bug Hunt, tbench.ai, Vals, LiveBench, AI Coding Daily, VulcanBench, Argo-Bench)". Fix, src:28: after "the consistency penalty excluded (O236)" insert ", and, since O230 and O231, VulcanBench Frontier v4's combined score and Argo-Bench's mean task score".
- **L7. draft:98, "AI Coding Daily, the one added-leaf board that runs models on different harnesses".**
  - Data: `sources.vulcanBench.harness` is "each vendor's own agent CLI (Claude Code, Codex, Antigravity), named on each record", and its records name four harnesses (Codex, Claude Code, Antigravity, Muse Code). draft:80 says the same. So AI Coding Daily is not the only one.
  - What sets AI Coding Daily apart is that its harness is chosen per model, so one configuration can appear under two.
  - The same bullet names `build_swe_tracks.py` and three boards as the file's builder and inputs; that script has no VulcanBench or Argo-Bench code (grep), and those records came in through `research/2026-12-08-adopt-vulcan-argo/update_tracks.py`. The passage is dated history, so I leave it.
  - Fix, src:98: "the one added-leaf board that runs models on different harnesses (LiveBench runs one harness, as Vals did while it ran a leaf)" → "the one added-leaf board whose harness is chosen per model (VulcanBench runs each model in its vendor's own agent CLI; LiveBench and Argo-Bench run one harness, as Vals did while it ran a leaf)".
- **L8. draft:148, harness by leaf (E227) omits the two boards.**
  - Text: "LiveBench runs one harness for every model, and Bug Hunt and AI Coding Daily name the harness on each record".
  - Data: every VulcanBench record carries `harness`; `sources.argoBench.harness` is "the benchmark's published reference agent … the board names no other agent".
  - Fix, src:148: "LiveBench and Argo-Bench run one harness for every model, and Bug Hunt, AI Coding Daily and VulcanBench name the harness on each record".
- **L9. draft:80, the E364 example is a configuration that has left the cohort; today's two instances are not named.**
  - Text: "on the board of 2026-11-24 GPT-6 Luna (xhigh) is judged on 21 of 23 because two runs hit the 3-hour task bound".
  - Data: GPT-6 Luna (xhigh) is in `models` at v3.12.0 and v3.13.0 and absent at HEAD, and has no VulcanBench record at HEAD. The records flagged `flagNlt23` at HEAD are Muse Ember 1.1 (max) and Gemini 4 Neon (xhigh), each on 22 of 23, and both are ranked. The Neon record's note says no timeouts-as-0 figure is published, so "the board's own figure … is recorded beside the value" holds for one of the two only.
  - The sentence is dated, so it is not false; it is stale as a guide to this release.
  - Fix, src:80: after "is recorded beside the value and not scored" insert "; at the 2026-12-26 capture Muse Ember 1.1 (max) and Gemini 4 Neon (xhigh) are each judged on 22 of 23, the latter with no such figure published". The clause carries its own date, as the E380 "At the 2026-12-26 capture" sentence does.

Considered and not raised:
- draft:179, "Independent software-engineering benchmarks run few efforts per model (LiveBench 2.0 once per model, …, AI Coding Daily mostly at high and medium)". The parenthesis gives examples and the counts after it are right.
- draft:97, "harness differences (e.g. Bug Hunt run in vendor CLIs, AI Coding Daily on a harness chosen per model)". An "e.g." list.
- draft:148, the opening premise sentence. Round 4's L2 fix names VulcanBench three clauses later.
- draft:34, "the other excluded configurations each lack at least one added leaf of each ranking". The missing-leaf list before it already names all 21 excluded configurations, so the clause covers none today. It is not false.

## E380 (owner-pending)

- **Marked** at draft:63 and draft:184: "editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds". The phrase appears twice in the source.
- **Rule text.** src:63 and src:184 are byte-identical between 7ab77707 and a7d6c1f5. Neither is among the ten changed lines. The rule is not deleted, accepted or reworded.
- **Absent:** "as amended by E380".
- **Gate data.** `releaseHold.hold` is false with no held ranking. The manifest's "valuation outside gate (E380)" entry is fired and informational.
- **For the owner, no fix proposed.** N5 of round 2 stands: the clip-gate sentence just before the heading still states E380 as operative. I found no new evidence on it.

## Checked and correct

- **Leaf sets.** The three leaf tables hold 11, 12 and 10 leaves (draft:71, draft:90). Table weights at draft:75 to 84 match `figures.json` for every leaf, VulcanBench at 10 in each ranking and Argo-Bench at 5.
- **draft:80 and draft:83.** 23 tasks; harness per vendor CLI; published per-row standard error as the leaf's noise; Argo-Bench efforts low to xhigh with none at max (30 records: 10 high, 8 medium, 7 xhigh, 5 low); 210 tasks.
- **draft:92.** The O230 and O231 record keeps 2026-11-24 and 2026-11-20 as dated history, which is correct there.
- **draft:116 and draft:162.** Independent weight 33% and 33%; leave-AA-out not identifiable; no publisher with two independently run leaves; the E62 and O59 lists as fixed.
- **Sweep.** I read every sentence that names two or more of Bug Hunt, LiveBench, AI Coding Daily and tbench.ai without VulcanBench or Argo-Bench, every count of leaves, boards, sources or rankings, and every "the only", "the one" and "no other". Apart from L1 to L9, each is either dated history (draft:63, 65, 91, 95 and the build history in draft:98), a rule that names a ranking's own boards correctly (draft:33 on LiveBench and the max-effort ranking; draft:162 on row dates, where only AI Coding Daily and Bug Hunt rows carry dates), or correct today (draft:42 "the only ranking that admits the index"; draft:108 "Terminal-Bench 4.1 on tbench.ai is the only one captured" and `sourceIntervals`).
- **Search and cutoff (draft:55).** Latest all-provider staged search 2026-12-17; cutoff 2026-12-26; the four 2026-12-27 entries are `targetedCells`.
- **Renders and tests.** `draft-r249.md` and `perplexity/draft-r249.md` are byte-identical. `perplexity/changes-r249.md` carries each of the eight new wordings I searched for once. `tests/test_draft_r249.py`: 43 passed. The worktree is clean.
- **Earlier rounds.** Nothing above repeats an objection logged in the four triages. I searched them for each quoted phrase and line; draft:33 and draft:38 appear there only for other points (the "26 are in neither" count and the departed family examples).

## Not checked

- The rest of the draft beyond the sweep. I did not re-verify the "today" figures of lines 1 to 100 and 101 to 184 that rounds 3 and 4 list as checked; no data file changed since.
- draft:148 "two registered assumptions". The assumption text is not in `scores.json` or `value_v3.py` (grep for its wording), so I could not confirm that the registry now names Bug Hunt alone.
- Which script wrote the VulcanBench and Argo-Bench records at HEAD (L7 names the O230 one from a grep only).
- Whether VulcanBench's board can list one configuration twice; L7's fix avoids the claim.
- `methodology.md`, README, site and changelog twins of L1 to L9.
- The `draft_figures check` lint on the proposed fixes (not in this round's allowed commands). I read the lint's dated-sentence and count rules and wrote the fixes to them.
- The ledger line (draft:184) beyond its identity with 7ab77707.

New High/Medium findings: 0
