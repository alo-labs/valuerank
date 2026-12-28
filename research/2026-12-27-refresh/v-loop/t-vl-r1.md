# Triage of V-loop round 1 (vl-r1.md, Verifier Ember 1.1 Max, HEAD cfad58e2)

Triager: Opus 5.5, Medium effort. Read-only apart from this file. I ran no tests; every check below is a grep, a file read or `git` over the tree.
Binding prior decisions: review-ladder/triage-log.md. E380 is owner-pending and is not counted as a finding.

## Orchestrator facts I checked myself

- `git diff --stat 7523d824 cfad58e2`: four files. They are decision-list-draft.md (+2), triage-log.md (+9), review-ladder/v-r2fix.md (new) and subagent-model-scores.csv (+1). No change under `valuerank/`, `tests/`, `data/`, `site/` or `scripts/`, and none to README/methodology/scores. So a full `npm run verify` that passed at 7523d824 is valid evidence for cfad58e2.
- That cloud result (2380 py / 372 js / 37 e2e) is not in the repo. `grep -rn 2380 research/2026-12-27-refresh` finds nothing, and `release/real-7.2b/s75-mac-light.md:5` still says "Full npm run verify: pending a Claude cloud session". The latest full-suite record in the repo is s74.md at 614215eb, from before 33441daa, cc3fb87b and 7523d824, which changed `value_v3.py` and the outputs. `.github/workflows/ci.yml` runs test:py (with `--cov`), test:js, test:e2e and verify:docs, which is the same as `npm run verify`.
- O209 review of r249: there is none anywhere under research/. The only O209 verdict files are `2026-12-17-ember-1-1-admission/o209/REVIEW-r248.md` and `CONFIRM-r248.md`. The ledger heading for "v3.14.0, draft r249" (ledger.md:3281) records no O209 review. The last O209 entry is r248's (ledger.md:3278).
  - `rehearsal-7.2a/record.md:195` says "a human sentence-by-sentence O209 re-read is not this lane's step".
  - notes/decisions.md:122 says the O209 review "runs on the rendered r249 at 7.2a". That never happened.
  - Both perplexity copies are stale. `perplexity/draft-r249.md` (404,176 B) and `changes-r249.md` were last changed in d471b21b (2026-12-27 20:38), but the rendered `draft-r249.md` (468,070 B) is from 614215eb (12-28). The rendered draft mentions E380 twice; changes-r249.md has 0 hits.
  - AGENTS.md:42 (owner rule): a methodology-text change merges only "after ... the O209-style review are done".

## Ratings

| # | Finding | Severity | Verdict | Reason (checked against the files) |
|---|---|---|---|---|
| O1 | Criterion 5 not evidenced at HEAD | Medium | **ACCEPT** | The cloud pass at 7523d824 is real evidence for cfad58e2, because the diff is records only. But it is not in the repo, and s75-mac-light.md:5 still says "pending". The acceptance criterion needs proof that someone can check. Recording it is the right fix, and so is re-running at the final head, because the O2 fix adds commits. |
| O2 | O209 review of r249 missing; perplexity copies stale | **High** | **ACCEPT** | Confirmed above. PLAN.md:381, :424-427 and :489 plus the acceptance criterion at :540 all require it, and owner rule AGENTS.md:42 blocks merging without it. The r248 review found 2 High and 8 Medium. Without this review, methodology text would ship unreviewed, including the 7.2a/E380 amendments. Lint and `check` passing does not replace it. This carries forward t-w6a-r2 R2-F2 and t-w6a-r3 l.43, which have been due since 7.2a. |
| O3 | E380 set doesn't `git revert` cleanly | Low | REJECT (already decided) | Same finding as v-r2fix objection 2, which the Orchestrator already accepted with no code change in triage-log.md. The hand-resolved revert plus re-plan is recorded in decision-list-draft.md:94. No new evidence. |
| O4 / OQ5 | Duplicate rows in subagent-model-scores.csv | Low | REJECT | Confirmed: 24 extra exact-duplicate rows among 733, mostly from before this release. The file is an internal assessment ledger that no build, test or published output reads (grep finds no code consumer). It cannot cause a wrong release action. Any clean-up is owner hygiene. |
| O5 | "(owner-pending)" missing from 3 commit subjects | Low | REJECT | Cosmetic. The docs mark E380 as owner-pending (decision-list-draft.md:7, decisions.md:2,9). Rewriting history would cause churn. |
| O6 | `tests/conftest.py` `repo_copy` guard | Low | REJECT | Not in the tree. `git diff 88771952 HEAD -- tests/conftest.py` shows only the `pinned_clock` instant re-pin. `repo_copy` is unchanged, with no skip-missing guard. Ladder rung 6 OQ2 already found the same thing. |
| O7 | "3.7 days before 2026-12-31" in price_records.json review text | Low | REJECT | It is a dated 2026-12-27 review note measured against the then-planned day, with the slip noted. The gate reads `observedAt` (0.69 d before the cutoff) and passes. No wrong action can follow. |
| OQ1 | Will cloud verify be re-run at the final head and committed? | — | Folded into O1 | |
| OQ2 | Who does the O209 re-read; will regenerated copies be committed? | — | Folded into O2 | |
| OQ3 | E380 A/B pending; B path staffed? | — | REJECT (not a finding) | The owner-pending hold covers this by design. The B runbook is recorded (triage-log.md, v-r2fix objection 2). |
| OQ4 | `currentTariffCostUsd` hull never non-null in shipped data | Low | REJECT (repeat) | Same as ladder R1 rung 5 OQ3, which was rejected. No new evidence. Unit tests cover it. |

## Minimal fixes for accepted findings

**O2 (High). Do this first, because it adds commits that O1's re-run must cover.**
1. Regenerate the review copy from the rendered draft: `research/2026-10-19-methodology-codesign/perplexity/tools/review_copy.py`, input `draft-r249.md`, output `perplexity/draft-r249.md`. Then run `perplexity/tools/changed_text.py perplexity/draft-r248.md perplexity/draft-r249.md perplexity/changes-r249.md`. Check that the new changes-r249.md contains the E380 sentences and the templated line 55. Commit both.
2. Run an Advisor lane for the O209-style review, as at v3.13.0 (r248 used Fable 5.2 at medium). It reads:
   - changes-r249.md;
   - the 6a re-read set of unchanged sentences (grep the body for cohort and departed model names, "today", "now", "at this release", "since O");
   - the 7.2a/E380 amendments;
   - the high tier: the changed emitter methodology text (emit_docs.py VulcanBench :61/:1240 and AICD wording) and the AGENTS.md leaf sentences (PLAN.md:381-382).

   Write the verdict to e.g. `research/2026-12-27-refresh/o209/REVIEW-r249.md`, with a CONFIRM pass after fixes.
3. Fix the findings in draft-r249.src.md or the emitters, using a red test first for any emitter change (e.g. tests/test_draft_r249.py or the emitter's test). Then re-render and run `draft_figures check` (or regen.sh), and record the review in ledger.md under the "v3.14.0, draft r249" heading.
4. Reviewing the E380 wording does not decide E380. If it is dropped, the reviewer re-reads only the reverted sentences.

No test needs to go red for steps 1-2 (they are documents). Step 3 does wherever code changes.

**O1 (Medium).** After O2 lands, run the full `npm run verify` (cloud session) at the final pushed head. Commit its log or summary under `release/real-7.2b/` (e.g. `verify-cloud-<sha>.md`) with:
- the commit SHA;
- per-stage counts (test:py with coverage, test:js at 100%, test:e2e, verify:docs, draft_figures check);
- a link to the green GitHub CI run on the draft PR at that SHA.

Also replace s75-mac-light.md:5's "pending" line with a pointer to that record. Recording the existing 7523d824 result now is useful interim evidence, valid for cfad58e2 because the diff is records only. It does not meet the criterion for the final head on its own. No code change, so no red test.

**Owner decisions:** neither fix changes one. O209 is an owner rule being met, not changed, and E380 stays owner-pending either way.

## Assessor

Verifier run adequate: YES. It checked all ten criteria with its own evidence: pinned regen in a throwaway archive (CHECK_OK, clean tree), check_gate, reconcile:aa, targeted tests, a test-weakening audit and a revert-as-set trial. Both of its Medium-or-above objections hold up against the files. Its O6 was a false positive, and it touched the working copy during reconcile:aa (restored byte-identical and disclosed). Neither undermines its verdicts.

Round clean: NO
Verifier run adequate: YES
