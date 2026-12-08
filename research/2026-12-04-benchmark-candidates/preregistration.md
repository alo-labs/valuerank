# Preregistration: software-engineering benchmark candidates for ValueRank (2026-12-04)

Written before any benchmark is screened. `sr.py init` hashes this file and `run-config.json`.
After that, a change is an amendment (`sr.py amend`) and is logged.

## 1. Question
- The decision this run informs: which benchmarks the owner might adopt as new ValueRank quality leaves, in the ValueRank ranking, the Frontier Leaders ranking, the AI Coding Daily ranking, or a new ranking (O53 to O55 pattern). Adopting any leaf is an owner decision; this run only recommends.
- The question in one sentence: which software-engineering benchmarks could ValueRank add as quality leaves without substantially reducing the number of ranked model-efforts in any ranking?
- Question type: landscape and shortlist.
- Reference product: none. The current leaves (FrontierCode 2.0, Terminal-Bench 4.1 AA run, Bug Hunt Bench, LiveBench 2.0 Overall, AI Coding Daily) are context, not rated.
- Who reads the result: the ValueRank owner, who decides whether to admit a leaf.

## 2. Scope
- Category: public, dated leaderboards that score LLM configurations on software-engineering or SDLC work. In: agentic coding, issue resolution, code review, testing, debugging, terminal or DevOps tasks, code quality judged on real repositories. Out: general reasoning, maths, chat preference without task success, vendor-only announcements, benchmarks with no public results.
- Use case: own business (a public, non-commercial ranking site).
- Deployment: not applicable (benchmarks are read, not deployed).
- Editions that count: the board's current public version. A version change is a different benchmark (no transfer across versions).
- Constraints: the binding rule is full coverage (O36, O52, E255). A configuration is ranked in a ranking only if it has every leaf at its exact reasoning effort. Nothing is transferred across efforts, versions or harnesses.
- Cohort: the 31 configurations in `data/scores.json` at v3.9.0 (models with `aaFrontierTier`), listed as items B1 to B31.
- Ranked today: ValueRank 29 of 31 (Muse Ember max and xhigh lack Bug Hunt), Frontier Leaders 7, AI Coding Daily 16.
- Snapshot date: 2026-12-04.

## 3. Mode, lane and cost
- Mode: Quick (screening grade), chosen by the owner on 2026-12-04 as the first of three passes: Quick, then Standard, then Rigorous, from the same run folder.
- Lane: A (Claude Code cloud session). Subagents, web search and fetch, `gh` and a question tool are available. The built-in browser on the owner's computer is available but not used in Quick.
- Estimate: 2 discovery agents, about 8 screening agents (one per shortlisted benchmark), under an hour of wall time.
- Approved by: see section 10.

## 4. Rating rules (frozen)
- Levels: native 3, partial 2, integration 1, none 0, unverified 0.
- Weights: must 3, should 2, nice 1. Admission rules that ValueRank's evidence rules require (AGENTS.md, O37, E239) are must. Freshness and discrimination are should. Independence from AA is nice. Each coverage item is should.
- Coverage items (group B): native = a published result for that model version at that exact reasoning effort. Partial = the same model version at another effort, or with no effort stated. None = no result for that model version. Integration is not used.
- Admission items (group A): native = met on every row; partial = met on some rows or only in documentation; none = not met.
- Wording rule: parts joined by "and" are all required for native; "or" means any one suffices.
- Availability rule: published results only. Announced, private or "coming soon" results do not count.
- Evidence rule: url, verbatim quote of at most 30 words, saved page text. A none needs a note of what was searched.
- Never infer from another benchmark or another effort. Nothing is installed or run.
- Model-name matching: a board's model name must identify the same model version as the cohort configuration (for example GPT-6.2 Sol, not GPT-6.1 Sol). Effort labels map as the board states them; an unlabelled row is partial unless the board documents one fixed effort.

## 5. Checklist
- Built from ValueRank's own admission rules (AGENTS.md, handoff section 8) and the cohort list, not from any one benchmark. This is a coverage and admission checklist, so source products are not needed to shape it.
- Groups: A Admission (9 items), B Coverage (31 items).
- Checklist hash: 5b788b9f97108ac3bc6648a301f528688ea1ba64e229bc56e5c1f5f197207b1f.
- Additions found later are logged as amendments.

## 6. Licence, edition and maturity
- Licence: noted, not gated, in Quick. Board data licences matter for ValueRank's open licensing check (AGENTS.md); they are recorded as facts where seen.
- Edition rule: the current public version of each board.
- Entitlement-gated: "none" (a result behind a login or paywall counts as none).
- Maturity: not gated in Quick.
- Legal ambiguity is flagged, not resolved. This run gives no legal advice.

## 7. Combination rules
None. Combinations are not used.

## 8. Decision rules
- The ranking of candidates rests on exact-effort coverage per ranking: for each ValueRank ranking, how many currently ranked rows a candidate would leave unranked if adopted as a mandatory leaf. A candidate is "near-zero loss" for a ranking when it leaves at most 2 of its ranked rows unranked.
- Must-item failures (A1 to A6) disqualify a candidate as a leaf, whatever its coverage.
- Quick mode makes no "beats" claim. Screened benchmarks are "worth a closer look" or not.
- Weight sensitivity: must-only and uniform, as compiled.
- Variants: none.

## 9. Method limits
- Reading only. No benchmark is run.
- Expected blocks: some boards render only in a browser; arena.ai blocked automated fetches in October; the cloud proxy blocks some hosts.
- Not covered in Quick: verification by a second agent, licence and maturity gates, regional or non-English boards beyond what the two angles find.

## 10. Approval
- Approved by: the owner chose Quick mode and the three-pass plan on 2026-12-04. The rules above were drafted by the lead from the owner's brief and the handoff, without a separate interactive approval of their text; recorded as an assumption (`sr.py init --assumed`).
- Assumptions: the cohort and ranked counts are those of v3.9.0 (branch `claude/wizardly-volta-2ppc48`, not yet on main); "substantially reduce" is read as losing more than 2 ranked rows in a ranking.
- Date: 2026-12-04.

## Amendment 1 (2026-12-04): Standard pass
- Mode moves from Quick to Standard, as the owner planned (Quick, then Standard, then Rigorous). The Quick results are archived in `results/archive/quick-2026-12-04/`.
- Discovery: three more angles (forums and community, launch posts and vendor evaluation sections, regional and non-English sources), so five in all.
- Shortlist rule: every deferred row is screened or given another disposition. A screened board is promoted to full rating when it has exact-effort rows for at least 5 configurations ranked in any one ranking, or keeps at least 5 of the Frontier Leaders rows. Promoted boards are rated, then verified by a second agent that uses a different evidence path, and disputed cells are adjudicated by a third agent.
- Checklist: group C (method and reuse) is added from the documented properties of three source boards (one AA evaluation, one independent board, one tool-vendor board) through the checklist-source brief and a mapping file, so G2 applies. Group A and B items are unchanged.
- Licence: boards publish results, not code, so licence classes do not apply (`licence.enabled` stays false). Each board's stated terms for reusing its results are recorded as a fact in its inventory, because ValueRank's open licensing check (AGENTS.md) would extend to any new source.

## Amendment 2 (2026-12-04): group C checklist items
- Group C (method and reuse) has 26 items, built from 109 capabilities documented by three source boards: SWE-Atlas-QnA-AA (an AA evaluation), Scale SWE Atlas (an independent board) and CursorBench (a tool-vendor board). `checklist/mapping.json` places every capability: 95 in a C item, 13 absorbed into existing admission items (A1, A4, A5, A8), 1 dropped with a reason.
- Weights: C24 (stated terms let a public, non-commercial site republish the scores) is should, because ValueRank's open licensing check depends on it. The other 25 C items are nice: they describe method quality, which the owner's question ranks below admission and coverage.
- Groups A and B are unchanged. New checklist hash: 52b8c8981c108f358fd4e0683b26f4d15d3c2341a1a6fb467c15e0ff04e62c56 (66 items).

## Amendment 3 (2026-12-04): Rigorous pass
- Mode moves from Standard to Rigorous, the third pass the owner planned. The Standard results are archived in `results/archive/standard-2026-12-04/`; its report is kept as `report-standard.md`.
- Finalists: VulcanBench, Cognition's FrontierCode 2.0 board and SWE-Atlas-QnA-AA, the three boards that keep all or all but one row of at least one ranking at v3.10.0. The owner was asked how many boards to cover; until the answer arrives the recommended scope (these three) is applied, and a wider answer adds boards by a further amendment. The other twelve boards keep their Standard (verified) or Quick readings, are labelled so, and stay out of the Rigorous headline.
- Rankings: coverage is counted against v3.10.0 (ValueRank 29, Frontier Leaders 8, AI Coding Daily 15), now on main.
- Rating: each finalist is rated by two raters splitting the checklist by id range, after blind calibration on VulcanBench's items A1, A2, A4, A5, A7, B1, B12, B26, C3, C9 and C24 (G4, at most 30% disagreement); then two verifiers per finalist on different evidence paths (one from the board's data files or repository, one from its rendered pages), adjudication by a third agent under `adjudicate/rules.md`, a consistency pass across finalists, and an audit sample of confirmed cells.
- Checklist: grows to at least 150 items by a merge pass over three new checklist sources (the three finalists' own documentation) and ValueRank's own source rules for a leaf (AGENTS.md: exact-configuration matching, the 30-day capture rule O59, board re-reads O68, the footnote register O100, safety-refusal flags O63, version pins, gap-fill order O37). New items are mapped in `checklist/mapping-rigorous.json`; groups A and B keep their weights.
- Licence (G3): boards publish results, not code, so the class is read from the stated terms for reusing the board's results: O = an open licence covering the results (for example Apache 2.0 or CC BY on the data files), P = reuse allowed with attribution or other conditions, I = internal use only, Fail = no public grant or terms that forbid republishing. ValueRank is a public, non-commercial site, so the admitted classes for this use are O and P (amended from O, P, I). Where terms are ambiguous both readings are recorded and the cell is flagged for the owner; this is not legal advice. AA's evaluations are read under the owner's stated position O229.
- Maturity: the repository rules fit hosted boards poorly. For a hosted board, dated board updates and changelog entries count as releases and commits, and the update cadence and maintainer count are recorded; the tier sits beside every score and the headline names only Maintained or Established finalists, or says that none qualifies.
- Discovery: a second independent missed-candidate probe, and a landscape pass by deep-research (hyperresearch is not available in this environment; the composition fallback applies).
- Due diligence on each finalist (`landscape/dd-<slug>.md`): maintainer health, funding, method changes, disputes and incidents. It informs the practical notes only, never a rating.
- An adversarial review of the draft report runs before the final gate.
- Combinations stay off: the question is about single leaves, so G9 to G11 do not apply.

## Amendment 4 (2026-12-04): discovery first, per the owner's clarification
- The owner clarified the purpose of the three passes: the Quick pass finds benchmarks, the Standard pass finds more, and the Rigorous pass finds even more missing benchmarks. The Rigorous pass is therefore discovery-first. The finalist-scope card from Amendment 3 is withdrawn; the work already done on the three finalists (inventories, licence classes, maturity tiers, due diligence, the 150+ item checklist and its rating) stays in the run as depth, but it is no longer the pass's main output.
- Discovery: six more angles beyond the five Standard angles and the second probe: aggregators' upstream sources (every coding benchmark an aggregator cites, followed to its owner board); papers and conferences (benchmarks released or updated since 2026-09-01 with a public board); code hosts and datasets (repositories, Hugging Face spaces and datasets that publish per-configuration results, searched by effort vocabulary); effort sweeps and tool-vendor evaluations (boards or studies that run the same model at several reasoning efforts); regional sources, second round (Chinese, Japanese, Korean, European, Russian and Indian boards); domain software work (security fixing, front-end, mobile, data and SQL, infrastructure as code, embedded, smart contracts, scientific code).
- Every new candidate gets a disposition. Each one that is in category and has a public dated board gets a coverage screen (cohort rows kept at exact effort, and at partial match) against the v3.10.0 rankings, using the same triage fields as the Standard pass. Candidates that keep at least as many rows as the Standard pass's screened candidates are rated on groups A and B by a screening pass, and the best ones join the finalists.
- The headline answers the owner's question: which benchmarks, new and old, could be added without substantially reducing ranked rows, with the count of rows kept in each ranking.

## Amendment 5 (2026-12-04): Rigorous checklist frozen
- The merge pass (`checklist/merge-notes-rigorous.md`) grew the checklist from 66 to 156 items: C27 to C92 (method and reuse), D1 to D12 (ValueRank leaf rules) and E1 to E12 (suite stability). A1 to C26 are unchanged. `checklist/mapping.json` places all 397 source capabilities (171 in new items, 108 absorbed, 9 dropped with reasons among the 288 new ones); `checklist/mapping-rigorous.json` holds the new placements only.
- Weights: D items should (the hard leaf requirements are already A1 to A6); new C items nice, except C55 (cost and speed reported beside the quality score, never blended into it), raised to should by the lead because a quality score with cost blended in would count cost twice in ValueRank's 0.25 cost and 0.75 quality split; E items should where they decide whether a leaf could be orphaned or stop being comparable, nice for E2 and E7.
- Version pins and the safety-refusal flag (O63) are tested by C6, C18 and C71, not by D items.
- New checklist hash: f7a0a0a39de56b46a330da678453899743933cf17a41fd0c9b7e1ebc46b8e54f (156 items).

## Amendment 6 (2026-12-04): finalists after the Rigorous discovery
- The coverage screen of the new finds (A1 to A9 and B1 to B31, one independent screening per board, `analysis/coverage_rigorous_screen.json`) leaves VulcanBench as the only candidate that keeps nearly every ranked row (28 of 29, 7 of 8, 15 of 15). The strongest new find is MacroscopeBench (code review): 18 of 29 ValueRank rows, 3 of 8 Frontier Leaders and 12 of 15 AI Coding Daily, on the screening reading.
- Finalists for the full Rigorous path (two raters by range AB and CE over all 156 items, blind calibration on the preregistered VulcanBench items, two verifiers on different evidence paths, adjudication, consistency pass, audit sample): VulcanBench and MacroscopeBench. This replaces the Amendment 3 finalist list. Cognition FrontierCode 2.0 and SWE-Atlas-QnA-AA keep their Standard-pass verified cells and their Rigorous inventories, licence records, maturity tiers and due diligence; they are not re-rated, because the owner's clarification put discovery first and neither keeps more rows than VulcanBench.
- Coverage verification: the other new finds that keep most Frontier Leaders rows or at least 10 ValueRank rows (SWE-Marathon, sudo L7, OWE-Bench, and the three AA cyber boards) get one verifier on a different evidence path from the screening (data files or embedded JSON where the screening read the rendered page, and the reverse). Their headline figures are the verified B cells; their other items stay screening grade.
- The Standard-pass assess, verify and adjudicate files of the re-rated finalist VulcanBench move to `assess/archive-standard/`, `verify/archive-standard/` and `adjudicate/archive-standard/`; MacroscopeBench's screening file moves to `assess/screening-archive/`.
- File layout for the Rigorous gates: the live `assess/`, `verify/` and `adjudicate/` folders hold only the two finalists' Rigorous files. Standard-pass files (all products) are in the `archive-standard/` subfolders and keep their Standard figures (`results/archive/standard-2026-12-04/`). The Rigorous screenings of new finds are in `assess/screening-rigorous/` and their coverage verifications in `verify/coverage/`; their coverage figures are compiled by the lead into `analysis/coverage_rigorous_screen.json` and labelled screening grade or coverage-verified in the report.

## Amendment 7 (2026-12-04): two-verifier file layout and audit sample rate
- `sr.py resolve` reads one verifier per product. The path-D verifier (data files, repository, machine-readable text) writes `verify/<slug>-<range>.json`; the path-R verifier (rendered pages) writes `verify/second/<slug>-<range>.json`. Every cell either verifier changed or marked uncertain goes to adjudication (`rigorous-1`, `rigorous-2`), whose rulings override the path-D verdict.
- Audit sample rate, set before drawing: 10% of the cells both verifiers confirmed and not already in adjudication, per finalist, seed 20261204 (`adjudicate/audit-1.in.json`); widen to 20% if the audit changes more than 2 cells for a product.
- The Amendment 6 text was edited after it was recorded, to add the file-layout paragraph; this amendment records that edit.
- Saved page captures that later agents wrote beside an existing file (`<sha1>.<tag>.txt`) are appended to the base `<sha1>.txt` under a labelled header, because the quote check reads only the base file.

## Amendment 8 (2026-12-08): game-building and data-analysis boards in scope; Pi coverage checks
- Owner decision 2026-12-08 (decision card "Should game-building and data-analysis boards count as in scope?", answer "Count them in scope"). Boards whose tasks are game building (writing game code or game-playing programs) or agentic data analysis (queries and analysis code over a data warehouse) are no longer excluded as out of category. A6 is rated partial where code is only part of the graded work. Four ledger rows move from excluded:out-of-category to screened: DuelLab GameBench 2, GameFeel benchmark, Hex DataBench, Argo-Bench. AI research engineering (FrontierRSI) stays out.
- Owner rule 2026-12-08: subagents only as the Pi coding agent, launched on the owner's Mac. So the lead screened A1 to A9 and B1 to B31 for the three boards not yet screened (rater "lead"; Hex DataBench keeps its Rigorous screening, with A6 re-rated none to partial under this scope), and one Pi agent per board re-read B1 to B31 blind from the board's machine-readable data (brief `briefs/pi/coverage-check.md`, output `verify/coverage-pi/<slug>-B.json`). The lead rules every disagreement in `analysis/scope-1-rulings.out.json` (kept out of `adjudicate/`, which holds the finalists' checklist adjudication only); `analysis/compile_coverage.py` applies those rulings. A items stay screening grade.
- Run-specific ruling (adjudication rule 11): a row at the exact effort that carries only a sub-test score, with the board's headline score blank, is partial for its B item, because it gives no headline score for a leaf. This decides the 11 GameFeel disagreements (reverse-evaluation-only rows; the board's overall ranking uses only models with all seven parts).
- Argo-Bench source: the "All settings" view of the v1.4.3 board, which lists every effort; the triage had read the one-setting-per-model view.
