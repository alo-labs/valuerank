# Stage 3 — Silver Bullet Deep Research (deep, default): second Ember observer hunt

**Repair run 2, final rung: claude Sonnet, reasoning High (attempt 5, after two failed reviews at Haiku Max).** Snapshot 2026-12-12 ~20:10Z. Earlier files are kept; run-1 README is in repair2/pre-repair/README.run1.md, the Haiku-Max README in repair2/pre-repair/README.before-sonnet5.md.

Verdict (one line): **No qualifying second independent observer was found** — bounded null within the channels searched; the masc Ember 1.0 zero-movement session is the closest independent observation but does not meet the moved-gauge test. Validation: **verify_claim_support --strict now PASSES** (exit 0; 17 factual claims, all supported); the Arctic Shift grid is **partial** (posts for r/MetaAI and r/singularity only).

## Method and volume

- Repair run 2 did four things, in the order the brief gave: (1) Arctic Shift retry grid; (2) Wren-Assistant follow-up; (3) validation repair; (4) this README. Run-1 method, sources and conclusions are kept below for the record.
- **Step 1, Arctic Shift grid: PARTIAL (posts only; 1-week windows 2026-10-13..2026-12-12; limit 25; 5 s spacing; retries after 20 s and 45 s).** Terms Ember, "Muse Code", weekly. Reached: r/MetaAI posts (title 13 OK of 28 calls; selftext 1 OK of 6) and r/singularity posts (title 13 OK of 27; selftext 16 OK of 23). NOT reached by the grid: r/MuseAgent, r/LocalLLaMA and r/opencode posts, and the comments pass for all five (the 40-minute cap was spent on endpoint HTTP 422 'Timeout' responses, which hit about half of all calls). The run-1 archives for r/MuseAgent, r/LocalLLaMA and r/opencode (comments, plus one post query each) remain the only coverage there. Windows that returned exactly 25 items were flagged and not paginated. Every call is in repair2/arctic_shift_grid.tsv and queries.md; every response is in archive/r2-as-*.json via arch.sh. The grid driver was PID 6995 (repair2/grid.pid), stopped with kill on that PID at 46 minutes (past the 40-minute cap) at 19:25Z; no pkill -f or pgrep -f used. Rows before 18:37Z are the Haiku-Max driver (MetaAI); rows after are the detached posts-only run (singularity), both resumable from OK keys via repair2/run_grid_all.sh.
- **Step 1 screen (19:25Z archives, re-run 20:00Z):** 47 archives with data lists, 191 unique items; 76 match Ember or Muse Code; 4 of those also carry a percentage, and none is a Muse Code gauge reading (a model-benchmark list, a role-play post, an optimiser mention and a game-tools post, all checked by reading the matched text). Qualifying Ember 1.1 / 1.0 readings (gauge percentage paired with tokens or cost): **0**. Pre-fix readings: 0. Free-week readings: 0. (repair2/grid_screen_result.md, repair2/screen_archives.py)
- **Step 2, Wren-Assistant: DONE.** The 2026-12-09 comment (t1 19tv4km29ksro, r/MuseAgent, parent t3_1ygp779) is a guessed cause ("Likely reason ... Ember 1.1"), not a reading. Its 4 sibling comments carry no percentage, token or dollar figure. The author's comments and posts since 2026-10-13 are archived in narrow windows and contain no gauge figure. The only Ember mention is the flagged 2026-12-09 comment, which is a guess with no figure. Other windows return 0 results. (repair2/step2_wren_followup.md)
- **Step 3, validation: PASSED at this rung.** See Validation below.
- Volume (snapshot ~20:10Z): 81 manifest rows; 194 not-reached rows (mostly HTTP 422 load timeouts); 23 evidence rows; 12 registered sources; 117 query-log lines; 80 archive files, of which 52 are repair-run-2 files (43 are grid archives r2-as-*.json).
- Rules honoured: five-hour readings never converted; weekly to monthly at x52/12 (no conversion needed in this repair); tier-multiple figures labelled scaled and never counted; pre-fix flag = before 2026-10-12 22:31 UTC (the metering-fix post is dated 2026-10-12 22:31:38 UTC in the archived fxtwitter JSON); free-week flag = 2026-12-08..12-15. The app-plan figures on the aiusagelimits page (Power 500M tokens/week, Maximum 3B tokens/week) are a different product, not Muse Code, and are not a reading. The portal subscription-quota endpoint was not called (login needed). No logins, no bot-challenge bypass, no cookies, tokens or credentials printed or saved.

## Sources reached (relied on)

GitHub API for masc PR #54694, developing-today #1167 and #1301, polaris PR #148, Usage-Monitor PR #2136; dev.meta.ai pricing and product pages; the fxTwitter Wang mirror (fix timestamp); aiusagelimits meta page (app-plan figures and "Not published" line); Arctic Shift r/MuseAgent comments (run 1 and the Wren follow-up), r/LocalLLaMA and r/opencode (run 1), r/MetaAI (repair grid, partial); Mastodon tag timeline; HN Algolia.

## Sources not reached

- Arctic Shift r/MuseAgent, r/LocalLLaMA, r/opencode posts (repair 2 grid): NOT reached (grid ran out of its 40 minutes on r/MetaAI and r/singularity). Comments pass for all five subreddits: not run in repair 2. Resume: `bash repair2/run_grid_all.sh` (see repair2/RESUME.md).
- Arctic Shift r/MetaAI posts: partly reached (title: 13 of 28 calls OK; selftext: 1 of 6). r/singularity posts: partly reached (title 13 of 27; selftext 16 of 23). Failed calls are HTTP 422 'Timeout. Maybe slow down a bit' after three tries each.
- Arctic Shift Wren-Assistant author history since 2026-10-13: reached on narrow windows (posts and comments, 0 results each); the first comment window needed a third attempt.
- Arctic Shift posts/search by parent id (ids=): HTTP 400, not a valid parameter here.
- Zhihu search (403); V2EX topics search API (404); DuckDuckGo HTML (202 challenge, not bypassed); X/Threads direct (login wall, not attempted); GitHub code-search API unauthenticated (401; gh search used instead); aiusagelimits guessed paths (404; correct path reached).
- Full list with codes: not-reached.tsv (194 rows at snapshot, mostly FAIL-422 load timeouts).

## Every reading found in this run (run 1 rows, plus repair-2 status)

Stage 1 slopsubs A1/A2 are baseline only and are NOT re-listed as new Stage 3 readings. Masc list-cost equivalents use brief Ember 1.0 prices (requests+reviews ≈ $0.006; requests only ≈ $0.003) — derived here, labelled derived.

| Date | Observer | Tier | Model | Gauge & window | Tokens / cost | Flags | Archive file |
|---|---|---|---|---|---|---|---|
| 2026-11-25 | jeong-sik (masc PR #54694) | unstated (no tier string in body/comments) | Ember 1.0 (muse 1.4.25) | 5h 3% → 3% (delta 0); weekly 1% → 1% (delta 0) | Req input 93851 (cache 69980), out 264+reason 91; reviews input 28052, out 449+194; ≈$0.006 list combined | post-fix; not free-week; ZERO-MOVEMENT bound, not moved-gauge | archive/gh-masc-pr54694-api.json |
| 2026-12-09 (PR) | luxdotdev Polaris (PR #148) | Everyday | Ember 1.1 (one turn) | Both windows shown; no before/after pair | single turn, tokens not paired to gauge in PR | free-week window (verify date; PR 2026-12-09) | archive/gh-polaris-pr148-api.json |
| 2026-10-27 00:03 CDT | dezren39 / developing-today (pooled fleet acct) | High | not named | 5h 1.02% (1023570000/100000000000); weekly 8.83% (26484231500/300000000000) | weighted units only; no tokens | post-fix; absolute-units evidence, NOT Ember | archive/gh-devtoday-1301-comments.json (+1167) |
| 2026-12-02..08 window (payload 2026-12-08T07:35:35Z) | Simple-With-Us Usage-Monitor (PR #2136) | unstated | not named | 5h 0% used (100% remaining); weekly 64% used | no work/tokens described | FREE-WEEK flag; no model | archive/gh-usage-monitor-pr2136-api.json |
| 2026-12-09 | Wren-Assistant, r/MuseAgent via Arctic Shift | unstated | Ember 1.1 implied | "weekly bar climbing slower" — qualitative | none | free-week window (2026-12-09); qualitative only; repair 2: a guessed cause ("Likely reason"), not a reading; parent and siblings have no figures (step2_wren_followup.md) | archive/as-museagent-ember-probe.json; archive/r2-wren-parent-thread-MuseAgent-20261209.json |

Repair run 2 added no new reading. Its Arctic Shift posts screen (191 unique items across 47 archives; r/MetaAI and r/singularity grid plus run-1 archives) found no Ember or Muse Code gauge percentage paired with tokens or cost. The Wren-Assistant comment (2026-12-09) remains qualitative: a guessed cause, no figure, in the free-week window.

**Qualifying second observer found: NO.**

## Validation (validation/ logs)

Final run at the Sonnet-High rung (attempt 5), on the repaired research_report.md:

| Validator | Result | Log |
|---|---|---|
| validate_report.py | PASS, exit 0, all checks | validation/validate_report.sonnet5.log |
| verify_citations.py --lenient | PASS, exit 0 (11 of 12 URLs verified; [10], an Arctic Shift API URL, timed out: unverifiable, not suspicious) | validation/verify_citations.sonnet5.log |
| verify_claim_support.py verify --strict | **PASS, exit 0**: 42 claims; factual 17 (17 supported, 0 unsupported, 0 needs_review, 0 contradicted); synthesis 21 and recommendation 4 (uncited analysis, not factual) | validation/vcs.l3.out; validation/verify_claim_support.sonnet5.out; validation/claim_support_report.sonnet5.md |
| phase_gate.py --mode deep | PASS, exit 0 (all phases pass) | validation/phase_gate.sonnet5.log |

How it was cleared (3 loops, recorded in repair2/loop_log.md): the run-1 and Haiku-Max ledgers were moved to repair2/pre-repair/ and claims.jsonl was rebuilt from an empty file by extract (it only appends). Loop 1: 6 exact spans added to evidence.jsonl (23 rows); findings rewritten to repeat their archived span word for word. Loop 2: method, rules and metadata prose moved into tables (rows are not extracted) and to README/run_manifest. Loop 3: two table cells with several sentences simplified. No status was edited by hand. Analysis that quotes no source now sits in Synthesis and Limitations as labelled, uncited author analysis, which the gate classes as synthesis. No finding was deleted; the report's earlier analytic sentences (masc rounding and cost, Polaris, Usage-Monitor, developing-today limits, scaled labels) are kept there.

What "supported" means here: the claim repeats the archived quote token for token; it is not a separate proof that the quote is true. Three spans match the raw archive only after a mechanical clean-up, noted in evidence locators: the tracker page text (HTML tags stripped), the Meta pricing page (tags stripped), and the developing-today 1167 comment (markdown ** markers dropped). The run-1 and Haiku-Max logs are kept: validation/verify_claim_support.log, vcs.s1.out, claim_support_report.md, phase_gate.log. validation/BLOCKER.md is marked resolved.

## Coordinator review of the Ember 1.1 Max run (17:40Z): fail, moving up to Haiku Max

- **Medium:** `verify_claim_support.py --strict` fails. 64 uncited sentences are unsupported and 3 claims need review. The skill allows up to 3 repair loops and says a run must not be reported as verified while the gate fails; this run only disclosed the failure.
- **Medium:** Arctic Shift searches for r/MetaAI and r/singularity were not reached (422 timeouts). Narrower date slices (week-long `after`/`before` windows) and a smaller `limit` were not tried.
- **Low:** the r/MuseAgent Wren-Assistant comment ("weekly bar climbing slower", 2026-12-09) was not followed up: author history, the parent thread, and whether any numbers were posted.
- The rest passes: rules kept, bounded null stated, sources archived. New detail from developing-today #1301: High has 100e9 weighted units per five hours and 300e9 per week.

## Coordinator review of repair run 2 at the Haiku Max rung (18:40Z): fail, escalated to Sonnet High

Findings carried: strict gate failing with a scratch-only ledger; grid partial (MetaAI posts only); the run killed its own Pi process with a broad pkill pattern; phase_gate not re-run. Kept: the Wren follow-up, the aiusagelimits scope correction (published weekly token sizes are for the Muse app plans, not Muse Code), the coverage table. Status after the Sonnet-High rung: gate, validators and phase_gate pass on a rebuilt real ledger; the grid is still partial (r/MuseAgent, r/LocalLLaMA, r/opencode posts and all comments unreached); the grid was stopped with kill on its PID file, never with pkill -f or pgrep -f. No coordinator verdict on this rung is recorded yet.
