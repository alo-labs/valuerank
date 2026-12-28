# Val-loop round 3: v3.14.0 release candidate at f86cdca2

**Overall:** the release candidate does what the owner asked, and the round-2 fixes landed. Nothing after adfcc9d0 broke anything. I found one new Low inconsistency (a cost on the stub rows that E370 says doesn't exist) and one Low record gap. Neither blocks.

I edited, committed and pushed nothing. I built in a `git archive` copy at `scratchpad/r3` and deleted it afterwards. The working copy is still at f86cdca2. Two uncommitted changes there were made by someone else (objection 2).

## Checks I ran
- **Pinned rebuild** (`VALUERANK_NOW=2026-12-28T00:10:50Z`, `.venv` python): `emit_docs`, `site.build`, `draft_figures manifest`, `build_scores` and `draft_figures render` all ran. `git status --porcelain` stayed empty and `draft_figures check` returned 0. Docs, site and data reproduce byte for byte.
- **Targeted pytest**, 12 files (viewmodel pages/units/golden, wbs6 docs, emit_docs inclusion/units/wording/golden, draft r249, leaf enumerations, draft figures, site templates): exit 0, no failures.
- **What changed from adfcc9d0 to HEAD:**
  - `data/scores.json` and `data/ranking_summary.json` have 0 differing leaves.
  - In `site/data/rankings*.json`, the only keys that changed are `coverage.*`, on 21, 36 and 31 listed rows.
  - In `valuerank/`, only two files changed: `site/viewmodel.py` (`leaf_label` and `listed_coverage` helpers, the override at :524-529, the Bug Hunt unit) and `site/changelog.py:53`.
  - Four test assertions were replaced. Each replacement is stricter and checks against values recomputed from the data, and no test was removed.

**Round-2 fixes landed:**
- **Val #1 (listed rows showed 0% coverage):** fixed. `claude-opus-5-6` now reads 90.0 with VulcanBench missing (common), 74.69 (Frontier Leaders) and 76.67 (AI Coding Daily). No listed row is left at 0% in any of the three ranking files. `/models/` shows "Claude Opus 5.6 (max) … not ranked – – – 90%".
- **Val #2 (changelog said 11 left the cohort):** fixed. `site/data/changelog.json` now says "11 configurations leaving the ranking: six left the cohort… five stay one more release as listed stubs". This matches the data: 6 ids are gone from `models` and 5 are in `listedIndicative`.
- **Val #3 (Bug Hunt unit):** fixed. The unit at `viewmodel.py:89` and methodology.md:129 now reads "bugs fixed (planted plus unplanted; scored as % …)".
- **OQ2 (stage 4 run by hand):** recorded as a non-blocking owner question at decision-list-draft.md:8.
- **V-loop C2 (revert conflicts):** decision-list-draft.md:98 now gives the true conflict set.

## Verdicts

**1. Every benchmark refreshed: MET**
- **AA** (Index v5.1.1 chart, snapshot, cost charts, Coding Agent Index): captured 2026-12-26 between 22:54 and 23:05Z. The cutoff is 2026-12-28T00:10:50Z, so the age is about 1.05 days against the 7-day limit.
- **Other sources** (`v3.sourceClocks`): AI Coding Daily, VulcanBench v4, Argo-Bench, Bug Hunt and tbench were captured 12-26 23:2xZ. Cognition FrontierCode was captured 12-27.
- **Gates:** the source-clock gate (O59, O60) passed (methodology.md:203).
- **Plan evidence:** the freshness check ran 2026-12-26 (`planResearchClocks`).
- **Not refreshed, each with a recorded reason:**
  - LiveBench stays on release 20261106 (E373 under O211).
  - VulcanBench stays v4 (O230).
  - Vals was not re-captured because it scores in no ranking (notes/decisions.md:189).
  - tbench `sourceUpdated: null` was settled in round 1.

**2. Cohort follows the inclusion rules: MET** (unchanged since round 2)
- 41 configurations: 17 frontier, 11 near and 13 "left cohort" (O145).
- 21 are listed in the ValueRank ranking. README.md:87 names each with its missing benchmarks, and the O38 searches are logged and dated 12-27 (raw-data.md, e.g. :367 and :481-486).

**3. Published outputs consistent and honest: MET, with one Low objection**
- Version v3.14.0 and methodology 3.12.0 agree across README, methodology.md, scores.md, scores.json and the site.
- The coverage drop is disclosed: methodology.md:207 and scores.md:407/:844/:1512 (O166), plus the changelog note.
- The withheld Frontier Leaders labels are disclosed: scores.md:195-199 and `v3Tracks.max.labelGate` (O187).
- E380 is marked pending in the ledger and the decision list. Round 1 ruled the published text needs no "pending" marker (t-val-r1 #3).
- The new inconsistency is objection 1.

**4. Autonomous decisions reasonable and within the delegation: MET**
- Each decision carries a reason and the alternative not taken.
- The items that belong to the owner are put to the owner or left open for them:
  - E380, the O222 stage-4 question, the AGENTS.md:19 edits, and the combined LiveBench/VulcanBench later choice are listed for the owner.
  - PR #7 and PR #41 are left open for the owner.
- No decision spends money or is irreversible. The one architectural choice, keeping CI at depth 1, preserves the status quo.

**5. What a live-site reader would see: MET for the candidate**
- Production still serves v3.13.0 (`curl` found 10 hits for v3.13.0 and none for v3.14.0). That is expected while E380 is pending.
- The round-2 reader-facing defects are gone. The only remaining issue is objection 1.

## Objections

**1. Low (new evidence). The E370 stubs show an AA-sourced cost in the Frontier Leaders ranking, under a "per basket run" heading, which contradicts E370 and the changelog.**
- **What the outputs show:**
  - `data/scores.json` `v3Tracks.max.listedIndicative` gives `gpt-6.1-sol` an API cost of 485.12 and Plan 45.04, on workload `f3102c4ac64a6a36`.
  - That workload equals `basket.workload_hash(['coding-agent-index'])`: it is the Coding Agent Index component alone. Check: 1.50659 × 322 = 485.12, from `aa/coding_agents_capture.json` "Codex - GPT-6.1 Sol (Max)".
  - The same applies to GPT-6.2 Astra ×4 ($387 to $1,648).
  - scores.md:156-160 prints these under "API cost (USD per basket run)", next to full-basket rows such as GPT-6.2 Sol (high) at $590.84.
  - Since f86cdca2, `site/data/rankings-max.json` marks these rows `costAvailable: true`. `rankings.json` and the model page say `false`.
- **What the text says:**
  - The ledger E370 entry (ledger.md:3301-3302) and the changelog say "listed with no AA-sourced leaf or cost".
  - Review-ladder r1-3 confirmed "api/plan null" on the common track only.
- **Why it matters:** the capture is fresh (12-26), so there is no staleness breach. But the text is false for one ranking, and a reader would compare a single-component cost against full-basket costs.
- **Fix, in either direction:**
  - Null `costUsd` for E370 ids in `listed_indicative`, keeping E370 as written. Red test: `v3Tracks.max.listedIndicative[gpt-6.1-sol].api.costUsd is None`.
  - Or reword E370 and the changelog ("no AA leaf; Frontier Leaders shows the Coding Agent Index component cost only"), and label subset-workload costs in `listed_indicative_text`.
- The first option touches data, so it needs a re-render and the cloud verify. It changes no ranks.

**2. Low (record). The round-2 fix verification is not committed.**
- `research/2026-12-27-refresh/v-loop/v-fixes-r2.md` is untracked (`git show HEAD:` fails).
- `subagent-model-scores.csv` has one uncommitted row (`2026-12-28T09:57:02Z,ember-1.1,max,5,high`).
- The brief says the fixes record is at commit f86cdca2, but it isn't there. Commit both with the next head.

## Open questions for the Orchestrator
1. Should objection 1 go in this candidate? Nulling the cost is a data change, which moves the final head and the pending cloud verify. Rewording is text only.
2. Should the E370 ledger wording cover per-ranking behaviour explicitly, so the owner ratifies what is actually published?

<!-- tool calls: {"bash": 80} -->
