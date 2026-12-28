## Validator report: v3.14.0 release candidate (cfad58e2), Val-loop round 1

**Overall:** the data refresh and the cohort meet the owner's rules. The published outputs and the live-site experience fall short in several places that a reader would notice. Nothing needs to block the E380 answer. Objections 1, 2 and 6 should be fixed before merge whichever way the owner answers.

I edited, committed and pushed nothing. I rebuilt the docs and site in a throwaway copy under the scratchpad and removed it afterwards. The working copy is clean.

### Outcome verdicts

**1. Benchmarks refreshed to the latest permitted capture: MET** (minor gaps under objection 7)
- **AA:** the frontier chart and inventory were captured 2026-12-26T22:54:29Z under Index v5.1.1 (`data/aa_reconciliation_inventory.json`). The cost charts were captured at 23:03:45Z and the Coding Agent Index at 23:05:13Z. The build stamp is 2026-12-28T00:10:50Z, so the inventory was 1.05 days old against a 7-day limit.
- **Non-AA sources** (`v3.sourceClocks` in `data/scores.json`):

| Source | Captured | Source last updated |
|---|---|---|
| LiveBench | 12-26 | — (release 20261106 kept under O211/E373) |
| AI Coding Daily | 12-26 | 12-26 |
| VulcanBench v4 | 12-26 | 12-15 |
| Argo-Bench | 12-26 | 12-22 |
| Bug Hunt | 12-26 | 12-25 |
| tbench.ai | 12-26 | not recorded |
| Cognition | 12-27 | 12-25 |

  Every capture is within O59's 30 days, and every source was last updated before the cutoff day (O60). The "source clocks" gate passed.
- **Plan evidence:** the freshness check ran 2026-12-26. Targeted four-stage searches for Anthropic, Kimi and OpenCode Go ran 2026-12-27. The monthly all-provider search ran 2026-12-17 (O164). The SemiAnalysis article was re-read 2026-12-27. Price pages were archived under `prices/`.
- **Not refreshed:**
  - **Vals** (Vibe Code Bench, Code Migration): still the 2026-12-03 capture in `data/swe_tracks.json`. The reason is implicit: neither scores in any ranking since O221/O225. No refresh record says so.
  - **LiveBench release 20261216** not taken: covered by E373 (O211 status quo).
  - **VulcanBench v5:** covered by O230 and the 7.2c note.

**2. Cohort follows the inclusion rules: MET**
- I recomputed the near-frontier set from the 108 plotted points: the same 11 points as recorded, and 17 frontier points.
- The cohort has 41 configurations: 28 plotted frontier or near points plus 13 kept one more release under O145. No plotted frontier or near point is missing.
- All 21 unranked configurations are listed with their missing leaves (`v3.listedIndicative`). Each has a dated search from 2026-12-27, one day before the cutoff, with the open-web step recorded (`data/leaf_evidence.json`).

**3. Published outputs consistent and honest: PARTLY**
- The figures agree everywhere I checked: 20/21/41 (ValueRank), 5/36 (Frontier Leaders), 10/31 (AI Coding Daily). That holds across `scores.json`, `README.md:7,87`, `methodology.md` Cohort section, the changelog and the home page.
- Rebuilding the docs and site with VALUERANK_NOW=2026-12-28T00:10:50Z reproduced them byte for byte, and `draft_figures check` exited 0.
- The honesty gaps are objections 1 to 4.

**4. Autonomous decisions reasonable and within the delegation: PARTLY**
- Nearly all decisions are reasoned and recorded with an alternative.
- E380 was correctly sent to the owner as a gate change.
- The AGENTS.md edits and the missing E380 ledger entry are objections 3 and 5.

**5. What a live-site reader would see: PARTLY**
- Production still serves v3.13.0: a `curl` of the home page found only v3.13.0. That is expected while E380 is pending.
- Reader-facing defects are objections 1, 2, 6 and 8.

### Objections

1. **High: unranked frontier and near models look like they have no data on the site (O41 not delivered).** Pages such as `site/models/claude-opus-5-6/index.html` show "Coverage 0%" and "No source no observation" on every leaf, and say "No subscription route names this model." But `scores.json` `listedIndicative` gives Opus 5.6 (max) quality 62.5 at 90% coverage. `plan_cost_routes.json` has 15 routes naming Opus 5.6, and the model's site JSON has `plans: []`. The O41 indicative value appears only in `scores.md:128`. This affects all 15 frontier and near configurations that are listed, including AA's top model. The fault was already there for GPT-6.3 Astra on main, but its reach is much larger now.

2. **Medium: the changelog misleads on rank shifts.** The rendered v3.14.0 entry marks 16 of 18 moves as "up", for example GPT-6 Luna (low) #29 → #19. Most of that is mechanical: 11 rows left. The departures are in `changelog.json` `removed` but are not rendered. The entry also never says that Claude Opus 5.6 and Sonnet 5.6 (9 configurations, AA's frontier leader) and GPT-6.3 Astra entered the cohort unranked because they have no VulcanBench v4 row.

3. **Medium: E380 is in the published text as a working rule, with no "pending owner" note, and it is missing from the ledger.** The changelog sentence and `methodology.md:191-192` describe it as standing rule. `ledger.md` records E373–E379 as "pending owner ratification" but has no E380 entry at all (`grep -c E380 ledger.md` returns 0). This is safe only while the "nothing merges before the answer" gate holds.

4. **Medium: two required disclosures appear only in the changelog and `scores.md`.** The Frontier Leaders withheld-labels reason (O187) is in `v3Tracks.max.labelGate`, but `rankings-max.json` and the Frontier Leaders page carry nothing about it. The same applies to the coverage-drop flag (O166).

5. **Medium: AGENTS.md was edited to state unratified editor decisions as the owner's rules.** The quality sentence now reads FrontierPhysics (E367) and AutomationBench v1.5 (E368), and the VulcanBench clause was rewritten (`git diff origin/main..HEAD -- AGENTS.md`). These are pending ratification, but the file does not say so. The decision list does not present the AGENTS.md change itself to the owner.

6. **Medium: wrong provenance on the benchmarks page.** `site/data/benchmarks.json` lists VulcanBench's owner as "Artificial Analysis"; its owner is Morgan Linton. It also dates the AA and VulcanBench observations 2026-12-28 (the build day), while the captures were 2026-12-26. `methodology.md:151` likewise says AA was "observed 2026-12-28". The wrong owner was already on main; the two-day date gap is new.

7. **Low: small record gaps.**
   - No refresh record notes that the Vals sources were deliberately left unrefreshed.
   - The tbench.ai `sourceUpdated` is null, although the PLAN records 2026-12-22T16:34Z.

8. **Low: older display faults now more visible.**
   - The changelog renders "None" for earlier versions' dates and dimension counts, and v3.13.0 is now among them.
   - Departed models appear as raw slugs in the v3.13.0 entry.
   - Ranked rows priced on assumption routes show "Evidence: Measured" on the home page (for example Muse Ember 1.1 high and xhigh).
   - The home page never calls the Plan ranking exploratory.

9. **Low: the decision list gives no deadline for the owner's E380 answer.** If the build slips past 2027-01-02T22:54Z, every AA source must be re-captured. A cutoff after 2027-01-04 hard-expires the SemiAnalysis routes (PLAN, "Cutoff and anchors"). Option B also means the release holds, so v3.13.0 stays live.

### Open questions for the Orchestrator
1. What is the latest date the owner can answer E380 before the candidate has to be rebuilt from new captures? Should the card state it?
2. Should objections 1, 2, 4 and 6 be fixed in this release, or deferred with a record? Objection 1 is reader-facing and affects the frontier leader.
3. Should the AGENTS.md leaf sentences carry "(E367/E368, pending owner ratification)" until Shafqat confirms them?
4. Does "refresh all benchmarks" leave room to give the owner a combined choice on return: LiveBench 20261216 plus VulcanBench v5 or v4 runs on request? Together they decide whether the Claude 5.6 and GPT-6.3 Astra rows can be ranked.

<!-- tool calls: {"bash": 88} -->
