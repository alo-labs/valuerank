**Val-loop round 4 (Validator, at 1b6d1b80): the release candidate does what the owner asked; all five outcomes are MET.** I found no Critical, High or Medium objections, only two Low ones. Nothing after f86cdca2 broke anything, and every round-2 and round-3 fix I checked is in place. As read-only required, I edited, committed and pushed nothing: the working copy is still at 1b6d1b80 with nothing uncommitted. I deleted my two throwaway folders (`scratchpad/r4` and `scratchpad/r4rev`); the other folders in the scratchpad belong to earlier lanes and I left them alone.

## What I ran
- **Pinned rebuild in a `git archive` copy** with `VALUERANK_NOW=2026-12-28T00:10:50Z`, using the steps from `regen.sh`. `draft_figures check` returned 0 and the copy had no differences afterwards, so HEAD rebuilds byte for byte.
- **Targeted tests** (carried stubs, site view model, docs, inclusion, clock, wbs6 docs, clip gate): all passed.
- **`prices/check_gate.py`**: GREEN on 41 pages.
- **E380 revert trial in a throwaway clone at HEAD**: reverting 7523d824, then cc3fb87b, then 33441daa is clean. d5178b1b then conflicts in exactly the five files `decision-list-draft.md:98` lists. So 0864cba6's edit to `value_v3.py` did not change the recorded revert path.
- **Live site** (`curl https://valuerank.alolabs.dev/`): 10 hits for v3.13.0, none for v3.14.0. That is expected while E380 is pending.

## Prior fixes landed
- **Round 3, stub costs:** 0864cba6 passes `None` as the agent record for carried ids (`value_v3.py:1234-1237`). Diffing `data/scores.json` from f86cdca2 to HEAD gives exactly 15 changed leaves: `v3Tracks.max.listedIndicative[24..28]`, the workload, `api.costUsd` and `plan.costUsd` of each stub, all now null. All five stubs are null on every cost field in all three ranking files. `rankings-max.json` lost 10 `costAvailable: true` entries; it now has 72 true, the same as the other two rankings. `scores.md:156-160` shows "—". The new test in `tests/test_carried_stubs.py` passes.
- **Round 3, E380 revert-order note:** at `decision-list-draft.md:98`, and my trial confirms it.
- **Round 3, records:** `v-fixes-r2.md`, the r3 reports and triage, `x-stubnull.md`, `v-stubnull.md`, `adv-stubcost.md` and the CSV rows are committed in 1b6d1b80. 17 v-loop files are tracked and nothing is untracked.
- **Round 2:** listed rows show real coverage, not 0%. The changelog now says "11 configurations leaving the ranking: six left the cohort… five stay… as listed stubs", which matches the data. Bug Hunt carries its correct unit.

## Verdicts

**1. Every benchmark refreshed: MET**
- **AA:** the frontier chart is dated 2026-12-26T22:54Z, the cost charts 23:03Z, the model pages 23:04Z and the Coding Agent Index 23:05Z. The cutoff is 2026-12-28T00:10:50Z, about 1.05 days later, inside the 7-day limit.
- **Other boards** (`v3.sourceClocks`): AI Coding Daily, VulcanBench v4, Argo-Bench, Bug Hunt and tbench were all captured 12-26 at about 23:2xZ. Cognition FrontierCode was captured 12-27, with the source updated 12-25.
- **Gate:** methodology.md:203 shows the source-clocks gate (O59, O60) as "passed".
- **Plan evidence:** the freshness check ran 2026-12-26, the SemiAnalysis article was re-read on 12-26 (`plan_cost_routes.json:1755`), and all 44 research cells are covered.
- **Not refreshed, each with a recorded reason:**
  - LiveBench stays on release 20261106; E373 under O211 covers it, with the owner choice offered at `decision-list-draft.md:33` and `:83`.
  - VulcanBench stays v4 under O230.
  - Vals was not re-captured because it scores in no ranking (`notes/decisions.md:189`).
  - tbench shows `sourceUpdated: null`, already settled in round 1.
  - The five stubs' model-page extraction still points at the 2026-12-17 snapshot (`aa_metrics.json` `sourceObservedAt`). E370 covers this: no value from that snapshot enters a score, and `raw-data.md:481-486` records the 12-26 re-read finding no metrics.

**2. Cohort follows the inclusion rules: MET**
- I recomputed the near-frontier set from `aa_frontier_capture.json` with the AGENTS.md rule (highest frontier Index at or below each point's cost, then a gap of at most 3). It gives exactly the 11 published near configurations; the frontier has 17.
- The 41 configurations are 17 frontier, 11 near and 13 kept under O145. All 13 were in v3.13.0's cohort and none was already a kept row there, so nothing is kept twice.
- Every unranked frontier or near configuration (the nine Claude 5.6 rows and GPT-6.3 Astra at five efforts) is listed with its missing benchmarks in README.md:87, methodology.md and scores.md. The searches are logged and dated 2026-12-27 in raw-data.md.

**3. Published outputs consistent and honest: MET**
- Version, cohort size and ranked counts agree across README, methodology.md, scores.md, `scores.json`, `changelog.json` and the site.
- The 11 rows that left `rankedModelIds` match the changelog's six plus five.
- **Rank shifts:** listed in the changelog.
- **Coverage drop (O166):** disclosed at methodology.md:207.
- **Withheld labels (O187):** disclosed at scores.md:195-199 and 303-306.
- **E380:** pending in the ledger and the decision list. Round 1 ruled that the published text needs no "pending" marker.
- See Low objection 1 for one changelog wording point.

**4. Autonomous decisions reasonable and within the delegation: MET**
- Each entry in `decision-list-draft.md` gives a reason and the alternative not taken.
- The items that belong to the owner are put to the owner or left open for them: E380 (with its deadline), the stage-4 question, the AGENTS.md:19 edits (:82), the later LiveBench/VulcanBench choice (:83), and PR #7 and PR #41.
- No decision spends money, is irreversible or is a new architectural choice.
- Delegation rung basis (:71) is the one I would watch, because it departs from AGENTS.md. It is recorded and justified by the delegation, so it is fine.

**5. What a live-site reader would see: MET**
- The built stub pages (for example `site/models/gpt-6-1-sol/`) show no cost, "Coverage 60%" and per-leaf sources.
- Production stays on v3.13.0 until the owner answers E380.

## Objections
1. **Low (new: E370 wording).** The changelog sentence (`changelog.py:53`, rendered in `changelog.json`) says the stubs are listed "with no AA-sourced leaf or cost, taking only Cognition's FrontierCode 2.0 supplement". The stub pages also carry other non-AA leaves: GPT-6.1 Sol has a tbench.ai Terminal-Bench 4.1 gap-fill (60.9), Bug Hunt (109.6) and VulcanBench (88.3). "Only" reads as if FrontierCode were their only leaf. A possible fix is "…taking Cognition's FrontierCode 2.0 supplement in place of AA's FrontierCode; their non-AA leaves stand". This is text only and can wait to the next release.
2. **Low (already on main, information only).** The README and methodology lead-in "21 qualify for the cohort but are listed… because a benchmark is still missing" (`emit_docs.py:1898`) also counts the 7 kept stub and O145 rows. The model pages for kept rows never say "left cohort, kept one more release"; the same was true on main (Gemini 4 Carbon's page had none). methodology.md's cohort breakdown does carry the tier, so nothing is hidden.

## Open questions for the Orchestrator
1. The cloud `npm run verify` and the final-head record `verify-cloud-<sha>.md` still need to run at 1b6d1b80, or at whatever head becomes final. This is known, not a new finding.
2. Should Low 1 be fixed in this candidate? It moves the head and the verify again; I suggest deferring it unless the head moves anyway for E380.

<!-- tool calls: {"bash": 58} -->
