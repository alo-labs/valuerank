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
