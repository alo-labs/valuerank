# Val-loop round 5: Validator report on the v3.14.0 release candidate at 13ceff8f

**Verdict: the release candidate does what the owner asked.** All five outcomes are MET. I found no Critical, High or Medium objections. There are three new Low ones, plus one open point for the Triager on how severe Low 1 is. The round-2 and round-3 fixes are in place, and nothing after f86cdca2 broke anything.

As required, I edited, committed and pushed nothing. The working copy is still at 13ceff8f. The only uncommitted change is `M subagent-model-scores.csv`: two rows dated 10:46Z, written after 13ceff8f by this round's lanes. I deleted both of my throwaway folders, `scratchpad/r5` and `scratchpad/r5rev`.

## What I ran
- **13ceff8f is records only.** `git diff --stat 1b6d1b80 HEAD` lists 7 files, 260 insertions and 1 deletion. They are the r4 v-loop records, the cloud-verify report, a 3-line change to `decision-list-draft.md` and 2 CSV rows. The same diff limited to `valuerank data site tests docs scripts methodology.md README.md scores.md raw-data.md AGENTS.md package.json` is empty. So the cloud verify at 1b6d1b80 still covers code, data and site.
- **Pinned rebuild.** I made a `git archive HEAD` copy, put it under git, and ran `research/2026-12-27-refresh/release/regen.sh` (pinned to `VALUERANK_NOW` = 2026-12-28T00:10:50Z). Output: three dual runs, `{"rendered": "draft-r249.md", "figures": 230}`, then `CHECK_OK`. `git status` was empty afterwards, so HEAD rebuilds byte for byte.
- **Targeted tests:** `tests/test_carried_stubs.py` and `tests/test_clip_gate_valuation_outside.py`: 35 passed.
- **Price gate:** `prices/check_gate.py` returned "GREEN: every row matches expected_gate.json". It lists 17 rows as valuation basis unverified: Claude Opus and Sonnet 5.6 ×9, Fable 5.2 ×3 and the five stubs.
- **E380 revert trial in a clone at 13ceff8f:** 7523d824, cc3fb87b and 33441daa revert cleanly in that order. d5178b1b then conflicts in exactly the five files listed at `decision-list-draft.md:98` (draft-r249.src.md UU, decisions.md UD, record.md AA, the CSV UU, changelog.py UU).
- **Live site:** `curl https://valuerank.alolabs.dev/` finds 10 × v3.13.0. The built `site/index.html` has 10 × v3.14.0. That is expected while E380 is pending.

## Prior fixes landed
- **Round 3:**
  - All five E370 stubs are null on every cost field in `rankings.json`, `rankings-max.json` and `rankings-aicd.json`, and each file has 72 `costAvailable: true`.
  - The E380 revert-order note is at `decision-list-draft.md:98`, qualified in place, and my trial above confirms it.
  - The records are committed: 21 v-loop files are tracked.
- **Round 2:**
  - Listed rows show real coverage: `claude-opus-5-6` has pct 90.0 and gpt-6.1-sol 60.0.
  - The changelog splits the departures into six that left the cohort and five kept as stubs.
  - The Bug Hunt unit is correct at `viewmodel.py:89`.

## Verdicts

**1. Every benchmark refreshed to its latest permitted capture: MET**
- **AA:**
  - frontier chart 2026-12-26T22:54:29Z (Index v5.1.1)
  - cost charts 23:03:45Z
  - model pages (`aa_v432_snapshot`) 23:04:25Z
  - Coding Agent Index 23:05:13Z
  - `aa_metrics` 2026-12-27T08:13Z

  All are within 7 days of the 2026-12-28T00:10:50Z cutoff.
- **Other boards** (`v3.sourceClocks`), all captured 12-26 or 12-27 with the source updated on or before 12-26, so they pass O60:
  - AI Coding Daily: source updated 12-26
  - VulcanBench v4: 12-15
  - Argo-Bench: 12-22
  - Bug Hunt: 12-25, at commit f74fd0bf
  - Cognition: 12-25
  - tbench: `sourceUpdated: null`, settled in round 1
- **Plan and price evidence:**
  - `plan_cost_routes.asOf` 2026-12-26
  - `price_records` 12-27T07:40Z
  - freshness check 12-26 (O167, within 7 days)
  - the four-stage search on 2026-12-17, in the same calendar month (O164)
- **Not refreshed, each with a recorded reason:**
  - LiveBench stays on release 20261106, re-read in full on 12-26 (E373/O211; the owner choice is offered at `decision-list-draft.md`).
  - VulcanBench stays v4 (O230).
  - Vals was not re-captured because it scores in no ranking (`notes/decisions.md:189`).
  - The model pages of the five stubs are covered by E370.

**2. The cohort follows the inclusion rules: MET**
- I recomputed the near-frontier set from `aa_frontier_capture.json` with the AGENTS.md rule (highest rendered-frontier Index at or below the point's cost, then a gap of at most 3). It gives exactly the 11 published near points. The frontier has 17 vertices, and every plotted effort is its own row.
- The 13 rows kept under O145 were all in v3.13.0's cohort and none was already a kept row there. The nine configurations that left are exactly v3.13.0's kept rows.
- Every missing leaf of every listed row (52 row-leaf pairs, frontier and near included) has a dated 2026-12-2x search row in `raw-data.md`.

**3. The published outputs agree with each other and are honest: MET** (one Low, objection 1)
- The `rankChanges` in `changelog.json` match the API ranks in `rankings.json`: all 18 rank moves are listed and none is missing.
- The figures agree everywhere: 20, 5 and 10 of 41.
- O166 (coverage drop) is at `methodology.md:207`.
- O187 (withheld labels) is at `scores.md:195-199` and `:303-306`, and in the changelog.
- E380 is shown as pending in the ledger and the decision list. Round 1 ruled that the published text needs no "pending" marker.
- The `v3.13.0` changelog entry was regenerated with one changed string, "Muse Ember 1.1" becoming "Muse Ember 1.1 (max)". That only follows the new naming and is not a finding.

**4. The autonomous decisions are reasonable and inside the delegation: MET**
- Every entry gives a reason and the alternative not taken.
- The items that belong to the owner are put to the owner or left open for them: E380, the stage-4 question, the AGENTS.md:19 edits, the later LiveBench/VulcanBench choice, and PRs #7 and #41.
- No decision spends money, is irreversible, touches security or is a new architecture. The rung-basis departure from the AGENTS.md subagent rule is recorded and is within the delegation.

**5. What a reader of the live site would see: MET** (Lows 1 and 3)
- Production correctly stays on v3.13.0 until the owner answers E380.
- The built stub pages show no cost.

## Objections
1. **Low (new; the Triager may judge it Medium).** The nine listed Claude 5.6 rows publish indicative costs and values without their "valuation basis unverified" (E170 outcome 4) status.
   - `check_gate.py` and `draft-r249.md:162` ("the nine Claude Opus 5.6 and Claude Sonnet 5.6 rows keep outcome (4)") class them as unverified.
   - The published material does not say so anywhere:
     - `scores.md:885` reads "17 compatible as captured, 3 valuation basis unverified (… Fable 5.2 …)", counting only the 20 ranked rows.
     - `methodology.md:203` names only the Fable 5.2 rows.
     - The README and scores.md indicative tables (`README.md:95` and following) carry no flag.
     - `site/models/claude-opus-5-6/` prints "$6,201.76 at API rates and $139.63 on the plan basis" with empty `planFlags`, while ranked Fable 5.2 carries the flag in `planFlags`.
   - It matters because these indicative values sit above the ranked leaders on both bases. Opus 5.6 (max) has API 54.9 against the leader's 51.7. Opus 5.6 (low) has Plan 60.4 against 57.8.
   - They are labelled "not ranked, not comparable" (O41), so nothing is ranked wrongly. But a reader is not told that the cost under them is not verified at the tariff in force.
   - The mechanism dates from main. It became visible on model pages through the round-2 fix that gave listed rows real coverage.
   - **Suggested fix:** carry the E170 outcome onto `listedIndicative` rows, add it to the indicative tables and model pages, and count listed rows in the E170 sentence.
2. **Low (already on main, information only).** `data/aa/aa_previous_capture.json` still records `capturedAt 2026-11-26T02:59:01Z`.
   - The evidence bundle says this file is the "digest of the model-page capture this one replaced (I60)". The capture this one actually replaced is the 2026-12-17 snapshot.
   - The file was last written at v3.7.0 (1e2ad7f5) and was not updated at v3.13.0 either.
   - **Suggested fix:** next release, write the digest whatever the capture path.
3. **Low (already on main, information only).** The model pages of ranked Fable 5.2 rows never show "valuation basis unverified" in their HTML. `grep -c unverified` on `site/models/claude-fable-5-2/index.html` returns 0 at HEAD and at v3.13.0; the flag exists only in `site/data/models/*.json`. It is not worsened by this release and the README flag legend explains it, but this is the same disclosure gap as objection 1.

The deferred r4 Lows (the E370 "taking only…" wording, and the guard for a carried chart-component label) are not raised again.

## Open questions for the Orchestrator
1. Should objection 1 go into this candidate? It changes the emitters, so it moves the head and needs a re-render and a cloud verify. If the head moves anyway for E380, fold it in. Otherwise I suggest deferring it to v3.15 with a decision-list line.
2. The final-head record `verify-cloud-<final-sha>.md` is still to be written (known). At 13ceff8f the 1b6d1b80 verify still applies, as shown above.
3. Should the two 10:46Z CSV rows from this round go into the round-5 records commit?

<!-- tool calls: {"bash": 106} -->
