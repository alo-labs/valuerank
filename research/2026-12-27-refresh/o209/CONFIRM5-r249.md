# O209 confirmation round 6: r249 / v3.14.0 (HEAD d43e215a)

Advisor (Fable 5.2, Medium), read-only. All nine accepted round-5 items and the Verifier's N1 and N2 are fixed against the data. No new High or Medium. The root cause is closed for the lists the scan can see; six Lows remain where it cannot, and four more sit in sentences this round changed, including the one sentence d43e215a wrote. E380 is still marked as a pending editor proposal with its declined outcome, and its rule text is unchanged.

"draft:N" names the same line in `draft-r249.src.md` and `draft-r249.md`. Checked against `data/scores.json`, `data/figures.json`, `data/swe_tracks.json`, `quality.TRACKS`, the VulcanBench board capture (`research/2026-12-27-refresh/third-party/vulcan/swe-v4-board.csv`, 106 rows), a7d6c1f5, 12e12758, 7ab77707 and origin/main (88771952, `draft-r248.src.md`). `tests/test_draft_r249.py` and `tests/test_leaf_enumerations.py`: 58 passed. The worktree was clean before this file.

## Per-item verdicts (round 5)

| # | Verdict | Check |
|---|---|---|
| L1 | FIXED | draft:69 reads "(Bug Hunt, LiveBench 2.0 Overall and VulcanBench)" and "(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench)". The independent leaves of the two leaf tables are those sets; shares 67% and 33% in both (`max.share.*`, `aicd.share.*`). |
| L2 (Medium) | FIXED | draft:33 reads "with AA's leaves, Bug Hunt and, since O230, VulcanBench, at any effort", "(ten at O121, eleven from O210 until O220, nine until O230)" and "as O230 shrank them in proportion beside VulcanBench's 10". `v3.listedIndicative` has 14 configurations missing VulcanBench alone. Twin: `emit_docs.py:1283`, `methodology.md:123`, README:17, `TRACK_LEADS["common"]` and the FAQ all say "Bug Hunt and VulcanBench", generated from TRACKS. |
| L3 | FIXED | draft:71 reads "the same in both apart from Argo-Bench, which the AI Coding Daily ranking adds at O231 beside GDP.pdf and AutomationBench-AA at reduced weights". Figures: GDP.pdf 5 against 6.67, AutomationBench 10 against 13.33, Argo-Bench 5. |
| L4 | FIXED | draft:34 (E239) reads "LiveBench, AI Coding Daily, VulcanBench and TextQL (Argo-Bench) for the leaves they run". The root-cause fix also corrected the gap-fill order list earlier on the line ("LiveBench, AI Coding Daily, VulcanBench or TextQL (Argo-Bench) for the leaves those parties run"). Publishers match `sources`. |
| L5 | FIXED | draft:34 (E237) ends "O236), VulcanBench Frontier v4 (O230), Argo-Bench v1.4.3 (O231))", the two `benchmark` fields. |
| L6 | FIXED | draft:38 lists "(Bug Hunt, tbench.ai, Vals, LiveBench, AI Coding Daily, VulcanBench, Argo-Bench)". draft:28 ends ", and, since O230 and O231, VulcanBench Frontier v4's combined score and Argo-Bench's mean task score." The file holds 25 and 30 such records. |
| L7 | FIXED | draft:98 reads "the one added-leaf board whose rows can name one configuration under two harnesses (VulcanBench names one vendor agent CLI per model, and LiveBench and Argo-Bench run one harness, as Vals did while it ran a leaf)". On the full VulcanBench capture no model appears under two harnesses and no row repeats. |
| L8 | FIXED | draft:148 (E227) reads "LiveBench and Argo-Bench run one harness for every model, and Bug Hunt, AI Coding Daily and VulcanBench name the harness on each record". All 25 VulcanBench and 24 AI Coding Daily records carry `harness`; no Argo-Bench record does. The published line itself is new Low L6 below. |
| L9 | FIXED | draft:80 inserts "; at the 2026-12-26 capture Muse Ember 1.1 (max) and Gemini 4 Neon (xhigh) are each judged on 22 of 23, the latter with no such figure published". They are the only `flagNlt23` records; the board's other short rows (Muse Ember 1.1 medium, Gemini 4 Neon low and others) are not cohort configurations. |
| Triager side note | FIXED | `value_v3.py:4737` names `build_third_party.py`, `update_tracks.py` and the first builder; `:4725` names `rebuild_tbench_scrape.py`. All five paths exist. `scores.json` equals a7d6c1f5's once every `extractor` key is removed. |
| N1 | PARTIAL | The universal over an empty set is gone, VulcanBench is out of the added-leaf reasons, and `test_o209_n1_…` pins it. The replacement sentence describes a case the same paragraph rules out: new Low L1. |
| N2 | FIXED | `emit_docs.py:999` docstring reads "beyond the shared outside leaves". |

## Changed sentences (a7d6c1f5 to d43e215a)

The draft diff touches lines 28, 33, 34 (five spans), 38, 69, 71, 80, 98 and 148 (three spans). `methodology.md` changes two sentences (line 123 and the S1T list at 179). README changes lines 17, 144, 172 and the Sources bullets. The site follows README through `TRACK_LEADS` and the FAQ. Each changed sentence matches the data except as listed in L1 to L4 below. No score, rank, label or gate changed: the `data/` diff is six extractor strings.

## High

None.

## Medium

None.

## Low

No score, label or gate depends on any of these. Fixes hold no literal figures or configuration names outside dated or history text.

### In sentences this round changed

- **L1. draft:34, the N1 replacement sentence states a case that cannot occur. Not on main (new in d43e215a).**
  - Text: "A configuration excluded only by an added leaf would lack at least one added leaf of each ranking that excludes it: LiveBench 2.0 runs each model once, normally at its top effort, and AI Coding Daily has not run those efforts. Argo-Bench has not run every remaining configuration either, and each gap's logged search…".
  - Rule: the same line defines *excluded* (O38, O226) as lacking every ranking's set, "the ValueRank ranking's included". The ValueRank ranking has no added leaf, so a configuration that lacks only added leaves is ranked there and is never excluded.
  - Data: the 15 configurations beside the max-effort ranking that lack only LiveBench 2.0 Overall, and the 10 beside the AI Coding Daily ranking that lack only AI Coding Daily or Argo-Bench, are all ranked in the ValueRank ranking. Those are the rows the board reasons explain; they are *listed*, not excluded.
  - "those efforts" and "every remaining configuration" lost their antecedent when "the other excluded configurations" was removed.
  - Fix, src:34: replace "A configuration excluded only by an added leaf would lack at least one added leaf of each ranking that excludes it: LiveBench 2.0 runs each model once, normally at its top effort, and AI Coding Daily has not run those efforts. Argo-Bench has not run every remaining configuration either, and each gap's" with "A configuration with every shared leaf is ranked in the ValueRank ranking and so is never excluded (O226); it is listed beside a leading ranking when it lacks one of that ranking's added leaves: LiveBench 2.0 runs each model once, normally at its top effort, and AI Coding Daily runs mostly high and medium efforts. Argo-Bench runs no max effort and has not run every configuration below it, and each gap's".
  - The two-sentence shape keeps each sentence under three boards, as the scan needs. `test_o209_n1_…` pins "excluded only by an added leaf would lack at least one added leaf"; move that pin to "is never excluded (O226)". Its other assertions still hold.
- **L2. `emit_docs.py:1283` → `methodology.md:123`, "at the O55 weights" in the sentence the L2 twin edited. On main.**
  - draft:33 says of this exact reference: "the software-engineering weights O121 took from O49 (the draft's earlier reference to O55 here was wrong, reviewer 102)", and that O230 then shrank them. The generated methodology still cites O55.
  - Fix, `emit_docs.py:1283`: "at the O55 weights (" → "at the weights O121 took from O49, as O230 shrank them beside VulcanBench (". Regenerate `methodology.md`.
- **L3. `viewmodel.py:417` and `:1440`, the new parenthesis reads as the whole shared set. Not on main (new in 12e12758).**
  - Text (README:144, the Frontier Leaders page): "scored on the shared benchmarks (Bug Hunt and VulcanBench) plus LiveBench 2.0 Overall". FAQ (`site/methodology/index.html:213`): "adding LiveBench 2.0, on the shared benchmarks with Bug Hunt and VulcanBench".
  - Data: the shared set is the 10 leaves of the ValueRank table, eight of them AA's. The apposition names two.
  - Fix, `:417`: "the shared benchmarks ({_common_non_aa_names()})" → "the shared benchmarks (Artificial Analysis' leaves, {_common_non_aa_names()})". Fix, `:1440`: "on the shared benchmarks with {_common_non_aa_names()}" → "beside Artificial Analysis' benchmarks, {_common_non_aa_names()}". The lead then names the max-effort scope set and the FAQ sentence still names all five boards, so the scan passes. Regenerate README and the site.
- **L4. `emit_docs.py:548-550` → `methodology.md:179`, a stray "and" in the middle of the S1T count list. Not on main (new in 12e12758).**
  - Text: "…Argo-Bench's 210 tasks (…), and VulcanBench's published standard error, AA-Omniscience's 3,000 questions…, LiveBench 2.0 Overall…". The list goes on after "and", inside a parenthesis introduced as plug-in task counts, which VulcanBench's is not.
  - Fix, `:550`: `"and VulcanBench's published standard error"` → `"VulcanBench's published standard error in place of a count"`.

### Root-cause residuals the scan cannot see

- **L5. draft:98, "Sampling noise (E256)" lists three boards' noise and stops. On main.**
  - Text: Vals' Vibe Code Bench (until O225), LiveBench 2.0 Overall and AI Coding Daily, then "Each enters S1T only (Uncertainty)."
  - Data: `sources.vulcanBench.sampling.kind` is publishedStandardError and `sources.argoBench.sampling` is a task count read as a binomial share. Both enter S1T (draft:108, draft:114).
  - The sentences name two current boards each, so the scan skips them.
  - Fix, src:98: "the board publishes no error). Each enters S1T only" → "the board publishes no error); VulcanBench's published per-row standard error is read as it stands (O230), and Argo-Bench's mean task score is read as a binomial share over its task count (an assumption, O231). Each enters S1T only".
- **L6. `emit_docs.py:673-693` → `scores.md:339, 776, 1446`, the published "Harness by leaf (E227)" line has no VulcanBench. On main.**
  - Text, ValueRank ranking: "Terminal-Bench: mini-SWE-agent 20; Bug Hunt: Codex CLI 11, Antigravity CLI 3, Claude Code 3, Muse Code / Meta API 3."
  - Data: every ranked row's `quality.leaves.vulcanBench.harness` is set (ValueRank ranking: Codex 11, Antigravity 3, Claude Code 3, Muse Code 3). draft:148 now says VulcanBench names the harness on each record. The draft's own claim cites `scores.json`, which does carry it, so the draft is right and the summary line is short.
  - The leaf list is hand-typed (`leaves = [("Terminal-Bench"…), ("Bug Hunt"…)]` plus AI Coding Daily), and `scores.md` is outside the scan's corpus.
  - Fix: after the AI Coding Daily append add the same for `vulcanBench` (`if "vulcanBench" in q.LEAF_BY_KEY: leaves.append(("VulcanBench", …))`), update `tests/test_emit_docs_units.py:411`, regenerate `scores.md`.
- **L7. `scenarios.py:47`, the S1T stream description omits VulcanBench's published error. On main.**
  - Text (`scenarios.streamDescriptions.S1T`, `methodology.md:177`, quoted verbatim at draft:124): "leaf values redrawn from task-count approximations (…) and Bug Hunt's single-run dispersion".
  - Data: S1T draws VulcanBench from its published per-row standard error, which draft:114 calls the one source-supported uncertainty S1T reads.
  - Fix: "independent-task approximation) and Bug Hunt's single-run dispersion" → "independent-task approximation), VulcanBench's published standard error and Bug Hunt's single-run dispersion"; the draft:124 quotation follows. It changes `scores.json` text and needs a rebuild, so log it for v3.15 if the rebuild is closed. draft:124 is a correct quotation until then.
- **L8. `data/swe_tracks.json:78`, `sources.vulcanBench.harness` lists three CLIs; the records name four. On main.**
  - Text: "each vendor's own agent CLI (Claude Code, Codex, Antigravity), named on each record". Three records name Muse Code.
  - Not rendered: the string is absent from `scores.json`, `scores.md` and `raw-data.md`, and draft:80 gives no list. Editing it changes the bundle hash, so log it for the next capture: "(Claude Code, Codex, Antigravity, Muse Code)".
- **L9. draft:33 and the FAQ, "one configuration per family". On main.**
  - draft:33: "it holds one configuration per family only because LiveBench 2.0 runs each model once", then in the same parenthesis "today 5 configurations from 4 of the 12 cohort families". `viewmodel.py:1440`: "the configurations LiveBench 2.0 has run, one per family, normally at its top effort".
  - Data: the max-effort ranking holds Claude Fable 5.2 at max and at xhigh (O227). `TRACK_LEADS["max"]` already says "normally one per model family … (Claude Fable 5.2 twice…)".
  - Fix, src:33: "it holds one configuration per family only because" → "it normally holds one configuration per family, two where a LiveBench site note adds a second effort (O227), only because". Fix, `:1440`: "one per family, normally at its top effort" → "normally one per family at its top effort".
- **L10. `tests/test_leaf_enumerations.py`, the scan is looser and tighter than its purpose in three ways. Not on main.**
  - **Union per sentence.** Boards are pooled over a whole period-ended sentence, and the draft's sentences run to hundreds of words. Reverting round 5's L1 at src:69 to "(Bug Hunt and LiveBench 2.0 Overall)" still passes, because the second parenthesis supplies the missing names (I ran the mutation in memory). Only `test_o209_r5_l1_…` holds that line. A per-parenthesis check on today's corpus flags four groups: the three allowlisted sentences and src:98's L7 parenthesis, which would need one entry.
  - **Membership, not truth.** A sentence passes when its set is any scope set, whichever ranking it is about. The single-board sets ({VulcanBench}, {LiveBench 2.0 Overall}) let an AA-anchored sentence drop Bug Hunt.
  - **Missing scope set.** The leading rankings' added leaves together (LiveBench 2.0 Overall, AI Coding Daily, Argo-Bench) are not admissible. That forced the `methodology.md` allowlist entry and the sentence split behind L1.
  - **Corpus.** `scores.md`, `raw-data.md` and `viewmodel.LEAF_NOTES` are outside it (L6).
  - Fix: add `frozenset().union(*(boards - common for boards in per_ranking))` to `scope_sets()` and drop the `methodology.md` entry (guard (a) then demands it); add the per-parenthesis pass with one allowlist entry for src:98. The other two are limits to record, not to fix now.

Considered and not raised:
- draft:34, "each lacks a leaf shared by both rankings, which excludes it from both". The draft keeps its two-leading-rankings frame throughout, and the leaf is shared by all three.
- draft:28, "the leaves the two rankings add" now ends with VulcanBench, which all three carry. The clause is dated "since O230".
- draft:71, "adds at O231": odd preposition, clear meaning.
- README Sources, "(VulcanBench (Morgan Linton))": nested parentheses, copied from the publisher field.
- draft:179 and `methodology.md:123`, "LiveBench 2.0 once per model…, AI Coding Daily mostly at high and medium": examples of few efforts per model, as round 5 found.

## Root cause

- **Closed for what the scan sees.** Every sentence in the corpus that names three or more boards, or one or more beside "AA's leaves", names a scope set or is allowlisted: 30 such sentences, 7 allowlisted. I read each. The registry equals the non-AA leaves of `quality.TRACKS`, and every registered board but Bug Hunt has a `swe_tracks.json` source.
- **Allowlist reasons.** All seven are true. The two src:63 entries and the Kimi K3.1 Pro entry are dated history before O230. src:33 is O121's reason plus the common set. src:148 matches `agent_run_leaves`. src:179 names the leaves with a per-model harness. `methodology.md:123` has VulcanBench in the next sentence. The frozen `ALLOWLIST_REVIEWED_FOR` literal equals the registry.
- **Generated text.** `TRACK_LEADS`, the FAQ, `leaf_set_text`, the S1T counts and the Sources bullets are built from TRACKS, `SAMPLING_TASKS` and `swe_tracks.json`. The rendered README and site carry them.
- **Below the threshold.** 86 corpus sentences name a board, fall under the threshold and omit VulcanBench or Argo-Bench. I read every one that names two boards, and every one-board sentence with a quantifier or uniqueness word (only, the one, every, each, both, other). Apart from L5 and L9, each is history, a rule about that board alone, or an example list. The other one-board sentences were not read.
- **Not closed:** L5 to L8 are the same fault in places the scan does not reach (a two-board list, `scores.md`, a stream description, a source field). None is High or Medium.

## E380 (owner-pending)

- **Marked** at draft:63 and draft:184: "editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds". The phrase appears twice in the source.
- **Rule text.** src:63 and src:184 are byte-identical to 7ab77707 and to a7d6c1f5. The rule is not deleted, accepted or reworded, and no fix above touches either line.
- **Absent:** "as amended by E380".
- **Gate data.** `releaseHold.hold` is false with no held ranking.
- **For the owner, no fix proposed.** N5 of round 2 stands without new evidence: the clip-gate sentence before the heading states E380 as operative.

## Checked and correct

- **Leaf sets and weights.** 10, 11 and 12 leaves; VulcanBench 10 in each ranking, Argo-Bench 5; the listed counts 21, 36 and 31; excluded 21 (14 for VulcanBench alone, 2 for Bug Hunt and VulcanBench, 5 for AA leaves).
- **Efforts.** Argo-Bench records run low to xhigh, none at max. AI Coding Daily: 9 high, 8 medium, 4 low, 2 xhigh, 1 max. LiveBench: 6 max, 2 xhigh.
- **Harnesses.** No VulcanBench or AI Coding Daily configuration sits under two harnesses in the records, and none carries `alternates`.
- **Renders.** `draft-r249.md` and `perplexity/draft-r249.md` are byte-identical; `perplexity/changes-r249.md` carries the N1 wording once. The site's index, rankings and methodology pages carry the generated leads and FAQ clause.
- **Earlier rounds.** Nothing above repeats a triaged objection. I searched the five triages and five reviews for each quoted phrase ("O55 weights", "one per family", "E256", "Harness by leaf", "streamDescriptions", "added leaf", "Muse Code"); the only hits are round 2's L4 on AI Coding Daily's harness list and round 5's L7, both different points.

## Not checked

- The rest of the draft's "today" figures beyond the lines above; no data file changed since rounds 3 to 5 checked them, apart from extractor strings.
- `data/plan_cost_routes.json`: no changed sentence reads it.
- `draft_figures check` on the proposed fixes (not in this round's allowed commands). I wrote them without figures or configuration names.
- The common ranking's leaf count at O220 ("nine until O230") beyond its consistency with "the six leaves outside software engineering" and three software-engineering leaves at 392dad79.
- Whether the Muse Ember 1.1 (max) timeouts-as-0 figure equalling its headline value on a 22-task row is the board's own number (the capture CSV has both at 84.5848).
- `raw-data.md`, `scores.md` beyond the E227 line, and built site pages beyond the three named.
- The full suite, builds and regeneration.

New High/Medium findings: 0
