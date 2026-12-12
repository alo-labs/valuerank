# Stage 3 — Silver Bullet Deep Research (deep, default): second Ember observer hunt

**Repair run 2 (higher rung: claude/claude-haiku-5-5, reasoning max).** Snapshot 2026-12-12 18:36Z. Earlier files are kept; run-1 README is in repair2/pre-repair/README.run1.md.

Verdict (one line): **No qualifying second independent observer was found** — bounded null within the channels searched; the masc Ember 1.0 zero-movement session is the closest independent observation but does not meet the moved-gauge test. Validation: **verify_claim_support --strict still FAILS** (blocker in validation/BLOCKER.md); the Arctic Shift grid is **partial** (MetaAI only so far).

## Method and volume

- Repair run 2 did four things, in the order the brief gave: (1) Arctic Shift retry grid; (2) Wren-Assistant follow-up; (3) validation repair; (4) this README. Run-1 method, sources and conclusions are kept below for the record.
- **Step 1, Arctic Shift grid: PARTIAL.** Attribution: rows up to 18:37Z (34 calls, r/MetaAI, 14 OK / 20 FAIL) are this repair's driver. After 18:37Z, a separate detached run (run_grid_posts4.sh and runs/sonnet-retry.sh, not started by this repair) wrote singularity rows to the same TSV (4 calls, 1 OK); those are not this repair's results and are not counted in its findings.  Posts (title, selftext) for r/MetaAI started; 35 calls logged (14 OK, 21 FAIL) in repair2/arctic_shift_grid.tsv. Windows: nine slices from 2026-10-13 to 2026-12-13 (exclusive): eight one-week slices and a final 5-day slice that covers 2026-12-12. Terms: Ember, "Muse Code", weekly. limit=25; not paginated. 5 s spacing and 20 s / 45 s retries. The endpoint returned HTTP 422 "Timeout. Maybe slow down a bit" on most calls, so the full 405-call grid was not completed. r/singularity, r/MuseAgent, r/LocalLLaMA, r/opencode and all comment searches are not yet run in this repair. The driver (repair2/run_grid_all.sh) is resumable.
- **Step 1 screen:** 14 archives with data lists, 120 items screened. One Ember/Muse-Code + percentage match, screened out (referral promo, no gauge). Qualifying readings: 0. Pre-fix readings: 0. Free-week readings: 0. (repair2/grid_screen_result.md)
- **Step 2, Wren-Assistant: DONE.** The 2026-12-09 comment (t1 19tv4km29ksro, r/MuseAgent, parent t3_1ygp779) is a guessed cause ("Likely reason ... Ember 1.1"), not a reading. Its 4 sibling comments carry no percentage, token or dollar figure. The author's comments and posts since 2026-10-13 are archived in narrow windows and contain no gauge figure. The only Ember mention is the flagged 2026-12-09 comment, which is a guess with no figure. Other windows return 0 results. (repair2/step2_wren_followup.md)
- **Step 3, validation: NOT PASSED.** See Validation below.
- Volume (snapshot 18:37Z): 51 manifest rows; 106 not-reached rows; 19 evidence rows; 12 registered sources; 64 query-log lines; 23 repair-run-2 archive files.
- Rules honoured: five-hour readings never converted; weekly to monthly at x52/12 (no conversion needed in this repair); tier-multiple figures labelled scaled and never counted; pre-fix flag = before 2026-10-12 22:31 UTC (the metering-fix post is dated 2026-10-12 22:31:38 UTC in the archived fxtwitter JSON); free-week flag = 2026-12-08..12-15. The app-plan figures on the aiusagelimits page (Power 500M tokens/week, Maximum 3B tokens/week) are a different product, not Muse Code, and are not a reading. The portal subscription-quota endpoint was not called (login needed). No logins, no bot-challenge bypass, no cookies, tokens or credentials printed or saved.

## Sources reached (relied on)

GitHub API for masc PR #54694, developing-today #1167 and #1301, polaris PR #148, Usage-Monitor PR #2136; dev.meta.ai pricing and product pages; the fxTwitter Wang mirror (fix timestamp); aiusagelimits meta page (app-plan figures and "Not published" line); Arctic Shift r/MuseAgent comments (run 1 and the Wren follow-up), r/LocalLLaMA and r/opencode (run 1), r/MetaAI (repair grid, partial); Mastodon tag timeline; HN Algolia.

## Sources not reached

- Arctic Shift r/singularity: not run in repair run 2 (grid stopped at MetaAI).
- Arctic Shift r/MetaAI: partly reached (12 OK calls, 19 FAIL 422 timeouts in the logged grid).
- Arctic Shift Wren-Assistant author history since 2026-10-13: reached on narrow windows (posts and comments, 0 results each); the first comment window needed a third attempt.
- Arctic Shift posts/search by parent id (ids=): HTTP 400, not a valid parameter here.
- Zhihu search (403); V2EX topics search API (404); DuckDuckGo HTML (202 challenge, not bypassed); X/Threads direct (login wall, not attempted); GitHub code-search API unauthenticated (401; gh search used instead); aiusagelimits guessed paths (404; correct path reached).
- Full list with codes: not-reached.tsv (97 rows, mostly FAIL-422 load timeouts).

## Every reading found in this run (run 1 rows, plus repair-2 status)

Stage 1 slopsubs A1/A2 are baseline only and are NOT re-listed as new Stage 3 readings. Masc list-cost equivalents use brief Ember 1.0 prices (requests+reviews ≈ $0.006; requests only ≈ $0.003) — derived here, labelled derived.

| Date | Observer | Tier | Model | Gauge & window | Tokens / cost | Flags | Archive file |
|---|---|---|---|---|---|---|---|
| 2026-11-25 | jeong-sik (masc PR #54694) | unstated (no tier string in body/comments) | Ember 1.0 (muse 1.4.25) | 5h 3% → 3% (delta 0); weekly 1% → 1% (delta 0) | Req input 93851 (cache 69980), out 264+reason 91; reviews input 28052, out 449+194; ≈$0.006 list combined | post-fix; not free-week; ZERO-MOVEMENT bound, not moved-gauge | archive/gh-masc-pr54694-api.json |
| 2026-12-09 (PR) | luxdotdev Polaris (PR #148) | Everyday | Ember 1.1 (one turn) | Both windows shown; no before/after pair | single turn, tokens not paired to gauge in PR | free-week window (verify date; PR 2026-12-09) | archive/gh-polaris-pr148-api.json |
| 2026-10-27 00:03 CDT | dezren39 / developing-today (pooled fleet acct) | High | not named | 5h 1.02% (1023570000/100000000000); weekly 8.83% (26484231500/300000000000) | weighted units only; no tokens | post-fix; absolute-units evidence, NOT Ember | archive/gh-devtoday-1301-comments.json (+1167) |
| 2026-12-02..08 window (payload 2026-12-08T07:35:35Z) | Simple-With-Us Usage-Monitor (PR #2136) | unstated | not named | 5h 0% used (100% remaining); weekly 64% used | no work/tokens described | FREE-WEEK flag; no model | archive/gh-usage-monitor-pr2136-api.json |
| 2026-12-09 | Wren-Assistant, r/MuseAgent via Arctic Shift | unstated | Ember 1.1 implied | "weekly bar climbing slower" — qualitative | none | free-week window (2026-12-09); qualitative only; repair 2: a guessed cause ("Likely reason"), not a reading; parent and siblings have no figures (step2_wren_followup.md) | archive/as-museagent-ember-probe.json; archive/r2-wren-parent-thread-MuseAgent-20261209.json |

Repair run 2 added no new reading. Its Arctic Shift screen (116 items across 18 archives, MetaAI only so far) produced one Ember/Muse-Code + percentage match, a referral promotion, screened out. The "Muse Referral Code" post carries no gauge, tier or token pairing and is not a reading.


## Validation (validation/ logs)

Repair run 2 re-ran the skill's validators on the repaired report.

| Validator | Result | Log |
|---|---|---|
| validate_report.py | PASS, exit 0, no warnings (the unused-bibliography warning was fixed by re-citing [10][11][12] in the coverage table) | validation/validate_report.repair2.log |
| verify_citations.py --lenient | PASS | validation/verify_citations.repair2.log |
| verify_claim_support.py verify --strict | **FAIL, exit 1 after 3 loops** — factual 62 claims: unsupported 46, needs_review 8, contradicted 0. Real claims.jsonl still holds the run-1 ledger; the figures above are from a rebuilt scratch ledger. | validation/BLOCKER.md; repair2/loop3_residual.tsv; repair2/verify_baseline_run1.json |
| phase_gate.py | not re-run in repair 2 (run 1 log kept) | validation/phase_gate.log |

Run-1 validation logs are kept unchanged: validation/validate_report.log, verify_citations.log, verify_claim_support.log, claim_support_report.md, phase_gate.log.

Blocker summary: the strict gate counts every sentence over 30 characters as a factual claim. Method and introduction prose is therefore claim-bearing, and analytic conclusions quote no word-for-word source. Clearing them would mean rewording the findings until they repeat quotes, which would change what the report says, so the blocker is recorded instead. Full residual list: validation/BLOCKER.md.

## Coordinator review of the Ember 1.1 Max run (17:40Z): fail, moving up to Haiku Max

- **Medium:** `verify_claim_support.py --strict` fails. 64 uncited sentences are unsupported and 3 claims need review. The skill allows up to 3 repair loops and says a run must not be reported as verified while the gate fails; this run only disclosed the failure.
- **Medium:** Arctic Shift searches for r/MetaAI and r/singularity were not reached (422 timeouts). Narrower date slices (week-long `after`/`before` windows) and a smaller `limit` were not tried.
- **Low:** the r/MuseAgent Wren-Assistant comment ("weekly bar climbing slower", 2026-12-09) was not followed up: author history, the parent thread, and whether any numbers were posted.
- The rest passes: rules kept, bounded null stated, sources archived. New detail from developing-today #1301: High has 100e9 weighted units per five hours and 300e9 per week.
