# v-f-w6-docs — Verifier recheck (Ember 1.1 Max, pinned; read-only except this report)

Brief: recheck fixer run `f-w6-docs` (WBS 6-docs, medium tier) against findings F1–F8 of `v-w6-docs.report.md`. Inputs read in full: prior Verifier report, fixer report (`triage/f-w6-docs.report.md`, byte-identical to the copy at `/Users/shafqat/projects/valuerank-lanes/run/f-w6-docs.report.md`), PLAN rev 50 (WBS 6 + E-table), `notes/decisions.md`. Probes only in real copies under `/private/tmp/vfw6d/` (0 symlinks; deleted at end, verified absent). No worktree writes besides this report and the instructed pytest run.

## Check evidence

### (1)+(2) F2/F3 ledger closure and Alternative truthfulness

All 13 sections E367–E379 now carry a `- Alternative:` bullet. The 9 added by the fixer, at the lines its report claims: E368 `ledger.md:3294`, E369 `:3299`, E370 `:3305`, E371 `:3311`, E373 `:3321`, E374 `:3326`, E375 `:3331`, E376 `:3336`, E377 `:3341`. Pre-existing ones unchanged and still true to PLAN: E367 `:3288` (CritPt-kept comparison cheap with separate keys), E372 `:3316` (O235 pattern, PLAN owner-flags), E378 `:3346` (no Go routes, PLAN E378), E379 `:3350` (remove routes, PLAN E379 verbatim substance).

Per-bullet truthfulness against PLAN rev 50 / decisions.md:

- E368 "keep v1.x — not available, AA publishes only v1.5": true (PLAN E368 why-column). But its second citation, "`notes/decisions.md` D-E376 acceptance log", does not support it: D-E376 (`decisions.md:10-13`) is about the aicd sixth column and the acceptance log never mentions E368. Path exists; anchor is wrong.
- E369, E371, E374: plain not-doing alternatives, honestly labelled "PLAN states no alternative … plain alternative applies". No new facts invented. E371 correctly adds PLAN's "build stops on an uncovered cell".
- E370: plain not-retaining alternative labelled as not stated in PLAN — acceptable. Its citation to D-units (`decisions.md:19-22`) supports only the preceding unit note; D-units' own alternative is about fraction vs percent, not stub retention. Sloppy citation, core claim fine.
- E373 "move to release 20261216": exactly PLAN E373's owner choice. Closes the prior "alternative recorded here without stating it" defect.
- E375: the bullet elects "not re-capturing the confirmed unchanged routes" rather than elevating PLAN's actual stated alternative (retire the DeepSeek 1017 route, which stays inline in the Choice bullet at `:3329`). The bullet honestly says so. Not false, but it is a fixer-chosen negation, not PLAN's alternative.
- E376 "treat it as the same project and include it": verbatim D-E376 alternative (`decisions.md:13`). Correct engagement with the not-confirmed branch.
- E377 "register no banded record, leave Astra unverified as Fable 5.2": supported by PLAN 3e ("reserve E377 only if one is registered" or record stays unverified).

Every cited path in the new bullets exists on disk (`aa/automationbench-v1.5.md`, `notes/decisions.md`, `notes/wbs1.5-notes.md`, `plan/freshness/DECISIONS-PENDING.md`, `prices/expected_gate.json` — all verified). No invented facts about releases, routes or figures.

F3 closed exactly as prescribed: `ledger.md:3329` now cites `research/2026-12-27-refresh/plan/freshness/DECISIONS-PENDING.md` (exists; its `:7` records Xiaomi/Z.AI "no change" after the browser retry — claim true), the old "decisions.md acceptance log" citation is gone, and the line ends with the required distinction: `"OpenCode" record provider` vs `"OpenCode Go (O198)" search label`, matching PLAN E375.

### (3) N1 typed record

`research/2026-10-19-methodology-codesign/README.md:30` is now a bullet in the existing "Open for the next release" list; the invented table is gone. The substring `json.loads`-parses (verified in probe and directly) to exactly `{provider, type, date, record}` = `{"Anthropic", "limit", "2027-01-03", {"change": "holiday promotion ends; standing limits resume", "direction": "adverse"}}` — verbatim the shape the prior report prescribed.

Comparison with data: `data/plan_cost_routes.json` `evidencePolicy.searchLog[16].changesFound[0..4]` (the 2026-12-26 freshness check) use precisely the same top-level envelope `{provider, type, date, record}` (PLAN E375). Difference, noted not penalised beyond Low: real inner records carry `provider/type/date/direction/basis/id` (+ `plans`/`modelIds`), whereas N1's inner record is `{change, direction}`. N1 is a next-refresh queue record, not a `changesFound` ingestion, and the abbreviated inner shape is the prior Verifier's own prescription; a future lane ingesting it must expand it.

### (4) Changelog v3.14.0 forecast hygiene

`valuerank/site/changelog.py:48` comment is now `# FORECAST: 7.2a replaces these figures and the a15 wording` (prior F6 prescription verbatim), and `:49` replaces `(a15 re-freeze)` with `(anchors will be re-frozen as a15 in WBS 7)` — future tense, no accomplished a15 claim.

Remaining present-tense sentences in the entry are either already-accomplished lane facts (2026-12-27 re-capture under v5.1.1; E367/E368/E370 decisions applied by WBS 1–3 lanes), structural (headline ranking unchanged), or explicitly forecast-scoped ("Ranked coverage is forecast to fall: … about 18-20 of 41 … about 5 of 41 … withheld again (O187); … about 10 against 14"). No figure or label state that only 7.2a can produce is stated as fact. Residual nit, flagged by the fixer itself: "rank changes against v3.13.0 are listed" reads as accomplished, but it is the build's standing mechanism text (true at publication once 7.1 history lands) and F6's minimal fix scoped only the comment + a15 wording; PLAN 7.2a re-checks this entry against its scores/labelGate in any case. No `VERSION_DATES["v3.14.0"]` (grep: only `:49`).

### (5) Tests: green in tree, red on mutation in copy

- Worktree: `.venv/bin/python -m pytest -q tests/test_wbs6_docs_2026_12_27.py` → `6 passed`, exit 0.
- Copy (`/private/tmp/vfw6d/`, real `cp -r` copies of `valuerank data tests docs research/2026-10-19-methodology-codesign`, 0 symlinks): `6 passed`, exit 0.
- Mutation in the copy only: replaced the asserted literal `openai-gpt-6-3-astra-banded-2026-12-27` in the copied ledger with a mutated id → `1 failed, 5 passed`, exit 1, failure at `tests/test_wbs6_docs_2026_12_27.py:72` (the F7 banded-id assert, added exactly as F7 prescribed). Worktree ledger verified intact afterwards (literal still present ×1). Copy deleted.

The strengthened tests assert the F2 section-scoped `- Alternative:` bullets (`:66-68`), E376's "The O215 overlap reason is not kept" (`:70`), the banded id (`:72`), F3 citations/provider strings, F5's exact runbook parenthetical (`:83`), F6's FORECAST comment + `will be re-frozen as a15` + absence of `(a15 re-freeze)`, and N1 via `json.loads` with exactly `{provider,type,date,record}` (`:93-94`). No `subprocess`/git dependency; literals only, depth-1 CI safe (unchanged from prior pass). The fixer's claimed red (`4 failed, 2 passed` pre-fix in its own `/private/tmp/fw6docs`) was not independently reproducible (copy deleted by fixer), but the mutation above substitutes direct evidence that the new asserts bite.

### (6) No edits outside owned files

Fixer-owned files cluster at 20:24:07–20:24:35 (tests, runbook, README, changelog, ledger). Neighbours checked: `PLAN.md` mtime 18:23 (unchanged), `triage/w6-docs.report.md` 20:18 and `triage/v-w6-docs.report.md` 20:20 (pre-fixer, untouched), `valuerank/value_v3.py` / `data/previous_ranking_coverage.json` 20:16 (original w6 executor; diff shows only `METHODOLOGY_VERSION` 3.12.0 at `value_v3.py:50` + the WBS 4.3 E375 guard — no fixer-window change). Files modified in the same clock window (`valuerank/release.py`, `package.json`, `pyproject.toml`, `data/ranking_history_v1.5.json`, `tests/test_wbs71_release_bump.py`, `notes/decisions.md` 20:25:48, other triage reports) belong to concurrently running lanes (WBS 7.1, orchestrator bookkeeping), not to this fixer; no owned-file content elsewhere contradicts the fixer report. F5 also verified against source: `scripts/capture-aa-cost-charts.js:129` defines `declinedTasksMeaning`, and `docs/refresh-and-release.md:30` now carries the prescribed parenthetical `(cost-chart legend via declinedTasksMeaning, WBS 2.4; page and Coding Agent Index notes via O103)`.

### (7) Ledger prefix unchanged

`git show HEAD:…/ledger.md` (3279 lines) vs worktree: lines 1–3279 byte-identical; the refresh block (`## The 2026-12-27 refresh …` at `:3281`, E367 at `:3285`) is pure append. `git diff HEAD` on the ledger: 72 insertions, **0 deletions**. Everything before E367 unchanged. ✓

## Findings F1–F8: closure and residual rating

Severity = likely harm to a correct v3.14.0 release if left as-is now.

| # | Prior ask | Closure | Residual |
|---|---|---|---|
| F1 (was Medium) | Append 4 golden failures + attribution to executor report | Substantively done in `triage/f-w6-docs.report.md:10` (all 4 names, "WBS 7 re-pin, not w6-caused"), but **not** appended to `w6-docs.report.md` as prescribed (fixer says so explicitly; that file is untouched), and per-failure attribution is asserted by reference ("the Verifier's attribution") rather than spelled out. Orchestrator reading the fixer report is fully informed; a reader of the old executor report alone still is not. | **Low** |
| F2 (was Medium) | Add `- Alternative:` to E368–E377 (9 sections), PLAN-derived only | All 9 added at claimed lines; content true to PLAN/decisions except E368's and E370's decorative second citations (wrong anchors, existing paths) and E375 electing a negation over PLAN's DeepSeek-retire alternative. Owner-ratification record now complete in form. | **Low** |
| F3 (Low) | Correct E375 citation; name both OpenCode strings | Done verbatim at `ledger.md:3329`; source verified (`DECISIONS-PENDING.md:7`). | **None — closed** |
| F4 (Low) | Reshape N1 to `{provider,type,date,record}`; keep home | Done verbatim at `README.md:30`, bullet in existing list, parses as JSON with exactly the four keys; top-level envelope matches `data/…changesFound` typed records. Inner record abbreviated vs data inner keys (see check 3). | **Low** (inner-record abbreviation only) |
| F5 (Low) | Reword runbook parenthetical with split attribution | Done verbatim at `docs/refresh-and-release.md:30`; `declinedTasksMeaning` verified at `scripts/capture-aa-cost-charts.js:129`. | **None — closed** |
| F6 (Low) | FORECAST comment covers a15 wording | Done verbatim at `changelog.py:48`, plus the a15 clause itself future-tensed at `:49`. Residual "rank changes … are listed" present tense is mechanism text true at publication and covered by 7.2a's changelog re-check. | **Low** |
| F7 (Low) | Strengthen tests: E376 "not kept", banded id, N1 `json.loads` | All three added (stronger, section-scoped), plus F2/F3/F5/F6 literals; mutation in copy proved red on the banded-id assert. | **None — closed** |
| F8 (Low) | Heading style deviation; no fix by decision | Unchanged, per decision: `### E###` + Choice/Reason bullets retained. No action required. | **None — closed by decision** |

No Critical, High or Medium residual findings. Every load-bearing prescription from the prior report (exact strings at F3/F4/F5/F6, F7's three asserts, F2's nine bullets) landed verbatim and is pinned by a test that demonstrably goes red when its literal is mutated.

## Rung assessment (Fixer f-w6-docs, Ember Max, one rung up from XHigh)

Strengths: every prescribed literal landed exactly and test-pinned; honest red/green reporting with a reproducible mutation signature; beneficial beyond-prescription fix to the changelog a15 clause; ledger append-only discipline kept (0 deletions, prefix byte-identical). Weaknesses: F1 closed in the wrong file with attribution by reference and the deviation not listed under "Deviations"; two Alternative bullets carry mis-anchored second citations (E368→D-E376, E370→D-units) that an owner ratifying the ledger could chase to no support; E375's bullet substitutes a negation for PLAN's stated DeepSeek alternative. All defects are citation/reporting quality in a decision record the owner will read — none touches data, code behaviour, or release figures.

**Score: 4/5.**

Bottom line: PASS
