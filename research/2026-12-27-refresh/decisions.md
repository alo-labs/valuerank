
### 2026-12-27 13:48Z — E380 follow-ups accepted (owner-pending rule)
- x-hull (Executor medium, Ember 1.1 XHigh, the start rung, served model proven from events): outcome-3 valuation-outside rows now disclose `currentTariffCostUsd`, the evidenced current-tariff hull on each basis (v-afclip Low 1); stale O94_GATE_FROM_VERSION comment corrected. Red 5 KeyError, green 178/1 (pre-existing O64 only).
- x-e380docs (Executor low, Ember 1.1 Minimal): E380 sentence in the v3.14.0 changelog and in r249's revision history; no claim of owner approval.
- v-e380fu (Verifier, Ember 1.1 Max): both adequate 5/5; red reproduced on a scratch copy, Plan-hull mutation caught (2 failed). One Low kept (direct key indexing on bounds that the only producer always fills).
- Why: cheap, accurate disclosure of the outcome-3 tariff range; the Low on owner-facing "can only fire on ineligible rows" wording needs no change because no owner-facing text makes that claim. Alternative (defer to v3.15) rejected: the change is small, tested and shipped with E380 if the owner picks A, removed with it if B.
- Next: rehearsal re-run w-72d on this commit; old record kept as record-rh72b.md.

### 2026-12-27 13:56Z — Rehearsal 7.2a re-run passes with E380 (owner-pending)
- w-72d (Executor high, Ember 1.1 Max) on d5178b1b, pin 2026-12-28T00:30:00Z: regen CHECK_OK; releaseHold false on all three rankings; ranked 20/5/10 of 41; Frontier Leaders labels withheld (O187); Claude Fable 5.2 rows disclosed valuation-outside (E170 outcome 4) with non-holding review flags on ValueRank and Frontier Leaders. Changelog coverage, Frontier Leaders and E380 sentences TRUE.
- v-72d (Verifier, Ember 1.1 Max): adequate 5/5; three Lows, all brief wording, none on the work.
- Without E380 (owner option B) the ValueRank and Frontier Leaders holds of rh72b return, so the release cannot ship until the owner answers or Fable's valuation is verified.
- Next: 7.2c readiness note to the coordinator; real build on the 2026-12-28 UTC day.
### 2026-12-28 08:42Z — O209 round 6 clean; ten Lows fixed
- The Advisor (a-o209-confirm5, Fable 5.2 Medium) found 0 High/Medium. The Triager (Opus 5.5 Medium) accepted 10 Lows, so the round counts as clean: streak 1 of 2.
- x-o209-r6 (Ember 1.1 XHigh) fixed L1–L7 and L9, red first. L10 was recorded in the test docstring. Verifier v-o209-r6 (Ember 1.1 Max) passed, with a text-only data diff.
- Deferred to the next capture (log only, L8): set `sources.vulcanBench.harness` in data/swe_tracks.json to "(Claude Code, Codex, Antigravity, Muse Code)". The field is not rendered.
- Deferred to v3.15 (L10): add a per-parenthesis pass to the leaf-list scan. The triage rejected adding the added-leaves union to scope_sets(), because that would loosen the guard.
- Verifier N-V1 rejected: the CSV rows are this thread's run log, which the project policy keeps. N-V2 noted: the fixer's 364 count included the scenario tests.
### 2026-12-28 09:14Z — O209 round 7 clean; loop ended; three Lows plus two Verifier Lows fixed
- The Advisor (a-o209-confirm6, Fable 5.2 Medium) confirmed L1–L10 of round 6 fixed and found 0 High/Medium. The Triager (Opus 5.5 Medium) accepted 3 Lows, so the round is clean. That makes two clean rounds in a row (6 and 7), and the O209 loop has ended.
- x-o209-r7 (Ember 1.1 Minimal) fixed L1 (effort sources name VulcanBench and Argo-Bench), L2 (VulcanBench's published SE enters S1T only, O230) and L3 (the ValueRank ranking's AA and independent shares), red first. One r5 pin was replaced by a tighter one because L3 rewrote its sentence.
- v-o209-r7 (Ember 1.1 Max) passed and raised two Lows: N-V1, a comma list on src:116, and N-V2, which tightened the rendered leg of the L3 test. x-o209-r7b (Ember 1.1 Minimal) fixed both, red first, and v-o209-r7b passed.
- Data, site and the E380 lines are unchanged. Light tests: 340 passed.
