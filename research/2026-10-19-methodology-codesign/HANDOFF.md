# Handoff prompt: ValueRank methodology co-design (paused 2026-11-05)

You are taking over a paused multi-AI review of the ValueRank methodology. Read this file, then `research/2026-10-19-methodology-codesign/perplexity/RESUME.md` (its header is stale; the table rows through 154 are current), `ledger.md` (entries to reviewer 153) and `ledger-brief.md`. Repo: alo-labs/valuerank, branch `claude/wizardly-volta-2ppc48`, PR https://github.com/alo-labs/valuerank/pull/2. D = research/2026-10-19-methodology-codesign, P = $D/perplexity.

## Goal
Run the Perplexity six-model panel (GPT-6.1 Sol, Gemini 3.8 Flash, Claude Sonnet 5.5, Kimi K3, GLM 5.3, Grok 4.7) on the current draft until every model says NO FURTHER FEEDBACK. Under O56 a round is clean when it has no Medium-or-higher finding; each model needs two consecutive clean rounds. At convergence: write the research README, update PR #2, close task #10, and report the open owner actions (monthly controlled saturation measurements; the O193 API-migrates-alone path is unbuilt, so `value_v3.freeze` still stops with fewer than two measured Plan references).

## State
- Current draft: **r226** ($D/draft-r226.md, source draft-r226.src.md; review copy and 17 parts in $P/draft-r226.md, $P/parts-r226/, $P/parts-r226.tsv). Unchanged since reviewer 151's triage.
- Done under O56: Claude Sonnet 5.5, Grok 4.7, GPT-6.1 Sol.
- Kimi K3: reviewer 153 CLEAN on r226 (round 1 of 2).
- GLM 5.3: reviewer 154 in progress. Sections 1–4 are saved in $P/partial-r154/ (section 1 has one Low, sections 2–4 NO FURTHER FEEDBACK; untriaged). Sections 5–8 (parts 9–10, 11–12, 13–14, 15–17) were not completed. Its previous round (149) was not clean.
- Gemini 3.8 Flash: last round 151 not clean; needs two consecutive clean rounds.
- Next: finish and triage reviewer 154 (resend sections 5–8, rebuild prompts as below), then Gemini (six sections), then Kimi/GLM/Gemini as needed. If a finding is adopted, create draft r227 (workflow below) and restart that model's clean run.

## Added 2026-11-09: owner decision O195 and publish blockers
- O195: third-party plans (OpenCode Go and Go Plus for DeepSeek and others; Google AI Pro/Ultra for Gemini 4 Argon and Carbon) are in scope. Run the three-stage plan research for them before further panel rounds that depend on plan data; details and open points are in ledger.md (O195).
- Remaining before v3 is published: (a) finish the panel (Gemini needs two clean rounds, GLM two with 154 incomplete, Kimi one more; O195 changes restart touched runs); (b) O195 research and data work; (c) settle the Ultra price conflict and check the Claude Pro 58.9x vs Max 20x 58.6x oddity and the Kimi Moderato/Allegretto naming against listed plans; (d) full tests, regen and verify:docs, CI green on PR 2; (e) the release-time freshness check (O167: Google and OpenAI change detection); (f) research README, PR update, close task #10. Known unbuilt: O193 (API migrates alone when Plan references are short); monthly controlled saturation measurements remain an owner action.
- The owner asked for work to resume automatically after their weekly quota reset (2026-11-10, 2 pm, their timezone); a scheduled message in the Claude session does this.

## Standing rules (verbatim intent)
- Use AskUserQuestion for owner decisions; record them in $D/ledger.md, $D/ledger-brief.md and $P/RESUME.md (and AGENTS.md for broad policies).
- Do not bypass Silver Bullet process enforcement or hooks; never ask to touch trivial or edit quality-gate state files.
- Do not stop until the goal is achieved.
- Never paste tokens or cookies; never print PERPLEXITY_STORAGE_STATE; never ask the user for credentials; do not automate Cloudflare verification.
- Commit messages end with the Co-Authored-By and Claude-Session lines given in your session's attribution reminder. No model IDs in commits or PRs. Never push red CI; after pushing check CI via the PR subscription.

## Triage policy
Adopt verified real defects as code plus tests or as wording; put owner-decision challenges with new arguments to the user; record repeated or settled challenges and design-addition candidates in the ledger as "left candidates, not adopted". Verify reviewer claims against the draft and code before adopting (several earlier claims rested on wrong premises).

## Mechanics
- Regen: `bash $D/../2026-11-01-recapture/regen.sh > /tmp/regen.log; echo EXIT $?` must print `CHECK_OK`. The lint rejects typed registry dates, absence statements without `{{absent:KEY}}`, and unresolved pointers.
- New draft: `cp draft-rN.src.md draft-rN+1.src.md`; `git checkout HEAD -- draft-rN.src.md draft-rN.md`; exact-replace edits; change the title line; add a revision-history entry before "Every change is recorded with its rationale in the ledger."; regen renders draft-rN+1.md.
- Review copy: `python3 $P/tools/review_copy.py $D/draft-rN.md $P/draft-rN.md draft-rN.md`, then `python3 $P/tools/split_draft_26k.py $P/draft-rN.md $P/parts-rN > $P/parts-rN.tsv`. Commit, push (retry with backoff), verify `git ls-remote origin` equals HEAD, then build prompts at that SHA.
- Whole-draft prompt: `python3 /root/.claude/skills/perplexity-multiai-review/scripts/build_linked_prompt.py $D/reviewer-prompt.md $P/draft-rN.md $P/parts-rN.tsv $D/ledger-brief.md alo-labs/valuerank $SHA /tmp/prompt-rXXX.md`; then replace "its last 12 words. If any part could not be read to its end, say which one and stop." with "its final sentence. If a part could not be read to its end, say which one and stop; otherwise go on to the full review." Limit 40,000 characters after replacement (condense ledger-brief.md if over).
- Section prompt: `python3 $P/tools/build_section_prompt.py $D/reviewer-prompt.md $P/draft-rN.md $P/parts-rN.tsv $D/ledger-brief.md alo-labs/valuerank $SHA FIRST LAST out.md`, then `sed -i 's/its last 12 words\./its final sentence./' out.md`. GLM sections: 1–2, 3–4, 5–6, 7–8, 9–10, 11–12, 13–14, 15–17. Gemini: six sections. Kimi: four sections.
- Send: `cd ~/.claude/skills/perplexity-multiai-review/scripts; node ask.mjs ask "<Model>" prompt out.md` (exact names above); run in the background with a DONE marker log. Empty or short output usually means it was not submitted; a GitHub connector 503 on a part means resend that section.
- Code changes: `git add -A; mv data/tb4-scrape.json /tmp/; python3 -m pytest -q -p no:cacheprovider -W ignore --cov > /tmp/pytest.log` (100% coverage required, about 25 minutes; run in background), move tb4-scrape.json back, then `npm run -s test:js`, `npm run -s test:e2e`, commit, `npm run -s verify:docs`. Text-only changes: `pytest tests/test_draft_figures.py tests/test_plan_reports_provenance.py` plus verify:docs.

## Pause note
The user paused all work on 2026-11-05. Resume only when the user says so. Session `session_013z3F7YTZ5T5DAJxAcCmeVV` ("SB") was also told to pause and acknowledged.


## State at the 2026-11-24 pause (supersedes the older state lines above)
- Branch claude/wizardly-volta-2ppc48, PR 2, all pushed. Current draft r232 (research/2026-10-19-methodology-codesign/draft-r232.md); the O195-O204 decisions are in ledger.md; the research README is README.md in this folder.
- Panel: Sonnet 5.5, Grok 4.7 and GPT-6.1 Sol are done. Kimi K3 (last clean round 153, restarts), GLM 5.3 (restarts) and the substitute Gemini seat (Gemini 4 Neon, O204) each need two consecutive clean rounds on the final draft. Rounds 160 (Kimi), 161 (GLM) and 162 (Gemini) were launched in parallel on r232 and paused; their partial outputs are in perplexity/partial-r160-162/ (untriaged).
- Pending: triage those outputs; continue the rounds with the runner (a resumable loop: skip sections whose output exceeds 3000 bytes; retry up to three times; a reply under 3000 bytes is a stalled reply). Worker restarts kill background jobs, so relaunch them detached (setsid nohup) and expect to resume; commit and push after every step.
- After convergence: update PR 2's description, close the README task, report the open owner actions (monthly controlled saturation measurements; O193 unbuilt; next release: the 2026-11-12 AA chart re-cohort, the three-stage plan search for Meta, Fable 5.2, Anthropic and OpenAI).
- Tests: the last complete full run (100% coverage) predates the rank-pairing fix; the changed value tests and docs-sensitive tests pass since. Run the full suite once more before the final push (python3 -m pytest -q -p no:cacheprovider -W ignore --cov; needs `pip install -r requirements-dev.txt` and `npm ci` after an environment rebuild).

## State at convergence (2026-11-25; supersedes every older state line above)
- The panel review is finished under the owner's stopping rule O205: all six seats are done (Sonnet 5.5, Grok 4.7, GPT-6.1 Sol, Gemini 4 Neon, Kimi K3 with rounds 172 and 174, GLM 5.3 with rounds 173 and 175). The final draft is **r236** (`draft-r236.md`, source `draft-r236.src.md`, review copy and parts under `perplexity/`). Nothing is pending in the review.
- Final checks on the pushed branch passed: the full Python suite at 100% line and branch coverage, the JS suite, the end-to-end suite (28 of 28; the environment needed `/opt/pw-browsers/chromium_headless_shell-1234` linked to an installed build) and `npm run verify:docs`.
- PR https://github.com/alo-labs/valuerank/pull/2 carries the description of the converged state. The remaining decisions are the owner's: merge, the monthly controlled saturation measurements, the repeated design points (E192's provider-claimed bar setter; O15's task counts as demand weights; O24), and the next-release list in the PR description and ledger.
- The Perplexity route that worked at the end: the GitHub connector (reconnected by the owner). Kimi stalls on sections of four parts; use two-part sections.


## State at the 2026-11-26 release (supersedes the r236 state above)
- Branch claude/wizardly-volta-2ppc48 was restarted from main after PR 2 merged (squash b3658c9). The release re-captured AA at 2026-11-26T02:18:20Z (Intelligence Index v5.0.2, Coding Agent Index v2.1), release cutoff `VALUERANK_NOW=2026-11-26T14:00:00Z`, 45-configuration cohort in 14 families. Everything regenerates with `bash research/2026-11-26-recapture/regen.sh` (it prints CHECK_OK; it stops on a blocked AA reconciliation since E357).
- Owner decisions O206-O216 (ledger.md): the three design points kept as disclosed (O206-O208), targeted panel check (O209), GDP.pdf leaf (O210), LiveBench 20261106 (O211), no introductory prices (O212), strict ranking for GDPval-AA and AA-LCR (O213, O214), AI Coding Daily out of 80 with the Python project (O215), Vibe Code Bench v1.1.1 (O216).
- Release identity: v3.1.0, November 26, 2026, methodology 3.1.0 (`valuerank/release.py`, package.json, pyproject.toml, `data/ranking_history_v1.5.json` v300 holds v3.0.0's API ranks).
- Draft **r237** (`draft-r237.md`, source `draft-r237.src.md`, review copy `perplexity/draft-r237.md`, parts `perplexity/parts-r237/`, changed-text extract `perplexity/changes-r237.md`). The O209 targeted check is done: Kimi K3 and GLM 5.3 each reviewed the changed-text extract (`perplexity/tools/changed_text.py`, `perplexity/changes-r237.md`) in three sections, their wording defects are folded into r237, and a confirmation round on the folded sentences (`perplexity/changes2-r237.md`) found nothing that stands (ledger.md, 'Confirmation round on r237').
- Facts a reader of the release must be told: GPT-6.2 Sol and Astra, Gemini 4 Neon and Muse Ember are listed but not ranked (AA stopped publishing GDPval-AA and AA-LCR for them, O213, O214); the max-effort ranking has 5 rows and no quality bars; Claude Fable 5.2 has no plan route (its own meter) so its Plan row is the API-cost fallback; the Claude Opus 5.5 x Max 20x x week cell passes under O11/O86 but no report route exists (no comparability record); FrontierCode 2.0 and Terminal-Bench are each priced twice (AA Index run and Coding Agent Index, O24 and O208); the three-stage plan search used Perplexity in place of Silver Bullet's Deep Research (degraded, disclosed).
- Open owner actions: monthly controlled saturation measurements, report-route admission for the passing Opus cell, the Muse Ember plan question, merging the release PR.


## State at the 2026-11-27 release (supersedes the 2026-11-26 state above)
- Owner decision O219 (ledger.md): each configuration is ranked once on the Plan basis, on its most favorable plan (the plan whose own selected route gives the lowest Plan cost; `plan_routes.favorable_selection`); the other plans with an eligible route are listed as `planAlternatives` and are not ranked. This amends O48.
- Release identity: v3.2.0, November 27, 2026, methodology 3.2.0; `data/ranking_history_v1.5.json` v310 holds v3.1.0's API ranks. Plan anchors re-frozen as `v3-2026-11-26-a5` (and -aicd, -common), with the dual run a4 to a5 in `data/v3_dual_run*.json`; the previous anchors are kept in `research/2026-11-27-o219/previous-anchors/`.
- Effect: the max-effort ranking has 5 plan rows (was 19), the AI Coding Daily ranking 15 (was 63); the leader is GPT-6.1 Sol at 66.9 on the Plan basis.
- Draft **r238** (`draft-r238.md`, source `draft-r238.src.md`, review copy `perplexity/draft-r238.md`, changed-text extract `perplexity/changes-r238.md`, parts `perplexity/parts-changes-r238/`).


## State at the 2026-12-01 release (supersedes the 2026-11-27 state above)
- Owner decision O220 (ledger.md): GDPval-AA and AA-LCR are excluded from every ranking for now. Domain shares are kept: GDP.pdf 6⅔ and AutomationBench-AA 13⅓; HLE-Diamond, Terminal-Bench-Science and CritPt v2 3⅓ each. The GDPval-only diagnostics are retired.
- Release identity: v3.3.0, December 1, 2026, methodology 3.3.0; `data/ranking_history_v1.5.json` v320 holds v3.2.0's API ranks. Every ranking's anchors were re-frozen as `v3-2026-11-26-a6` (-aicd, -common), with the dual run a5 to a6 in `data/v3_dual_run*.json`; the a5 anchors are kept in `research/2026-12-01-o220/previous-anchors/`.
- Effect: ranked rows are max-effort 5, AI Coding Daily 23 (was 15) and common-leaf 42 (was 29).
- Draft **r239** (`draft-r239.md`, source `draft-r239.src.md`, review copy `perplexity/draft-r239.md`, changed-text extract `perplexity/changes-r239.md`, parts `perplexity/parts-changes-r239/`).
- The current-state summary for the move to a Claude Project is `planning/handoffs/HANDOFF-2026-11-29.md`.


## State at the 2026-12-02 release (supersedes the 2026-12-01 state above)
- Owner decision O221 (ledger.md): Vals Code Migration v1.1 is dropped from the max-effort ranking; its other software-engineering leaves share the 6% in proportion. The max-effort ranking ranks 10 configurations (was 5).
- Release identity: v3.4.0, December 2, 2026, methodology 3.4.0; `data/ranking_history_v1.5.json` v330 holds v3.3.0's API ranks. Anchors re-frozen as a7 (no anchor value moved); the a6 anchors are in `research/2026-12-02-o221/previous-anchors/`.
- Draft **r240** (`draft-r240.md`, source `draft-r240.src.md`). Draft figures now print fractional weights to two decimals (`draft_figures`, `<track>.weight.<leaf>`).
