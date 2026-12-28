# v-w6-docs — Verifier report (Ember 1.1 Max, pinned; read-only except this report)

Brief: `run/w6-docs.md`. Contract: PLAN rev 50, WBS 6 + E-table E367–E379. Executor: Ember XHigh (medium tier). Probes in `/private/tmp/vw6docs/` as real copies (`cp -r valuerank`, file copies), no symlinks, no repo writes besides this report.

## Checklist evidence

### 1. Ledger (`research/2026-10-19-methodology-codesign/ledger.md`)
- Append-only: `git diff HEAD` shows zero deletion lines; everything before line 3277 (E1–E366) untouched. Heading `## The 2026-12-27 refresh (v3.14.0, draft r249; pending owner ratification)` + delegation line verbatim per brief/PLAN 6a. ✓
- Each of E367–E379 present exactly once (`grep -c "^### E### "` = 1 ×13, lines 3285–3342). ✓
- Content spot-checked against PLAN E-table + notes: E367 (54 tasks, 0.10, 3.33, new key, Luna-low zero), E368 (+ archived `aa/automationbench-v1.5.md` precondition, exists), E370 (+ D-units fraction note, matches `notes/decisions.md:20`), E371 outcome "27 created" (registry `data/plan_cost_routes.json` holds exactly 27 `claude-*-5-6-*-common-wokey-assumption` routes), E372 clones + verified `muse-code-power-muse-ember-1-1-{high,xhigh}-assumption` routes, E373 figures 87.36/82.78 (PLAN:457), E378 Go routes verified present, E379 multiples 11.72/8.19/27.93 + O157 alternative. No invented facts found. ✓ (compression caveat F3)
- **E377 inclusion justified — executor correct, brief parenthetical wrong.** `data/price_records.json` records[4] is `openai-gpt-6-3-astra-banded-2026-12-27` (committed at HEAD 798aefcc, `git diff` empty; kind banded, threshold 272000, short $8/$0.40/$10/$40 → long $16/$0.80/$20/$60, source note cites WBS 3e). `prices/README.md:44-45` "E377 registered … it does" and `prices/expected_gate.json:19-24` confirm high/xhigh/max/persistent `appliedRecordId` = that record, low/medium flat, Claude rows unverified (`longContext: null`). PLAN condition "plus E377 only if 3e registers" is satisfied. ✓
- **E376 not-confirmed branch correct.** Ledger: "The O215 overlap reason is not kept: WBS 1.5 archived no evidence of project identity (notes/wbs1.5-notes.md)". Verified: `wbs1.5-notes.md` Finding "none found", decisions.md:95 "aicd wording uses the not-confirmed branch". 73/73 + 44-row + 4-blank figures match PLAN:103. ✓

### 2. METHODOLOGY_VERSION
`valuerank/value_v3.py:50` = `"3.12.0"` (`grep`/diff). Only other hunk in file is the E375 `check_freshness` list-of-dicts guard — PLAN assigns that guard to WBS 4.3, so attribution to other lanes stands (both hunks are uncommitted vs 798aefcc, so this rests on PLAN ownership + the `(E375)` string in the code, not git authorship). No other w6 change in file. ✓

### 3. Previous coverage (`data/previous_ranking_coverage.json` → v3.13.0)
Same shape as HEAD (`rule/version/publishDate/source/tracks{max,aicd,common}`, ISO `2026-12-17` kept per "existing shape"). `git show c69cd76e:data/scores.json` gives `v3.rankingCoverage` 29/38 share 0.7631578947368421, `v3Tracks.max` 8/38 0.21052631578947367, `v3Tracks.aicd` 14/38 0.3684210526315789 — file matches verbatim (floats equal). Source cites full commit + `alo-labs/valuerank#46`; `git log --oneline -1 c69cd76e` = "…(E366), O236 (#46)". ✓

### 4. Runbook §1 (`docs/refresh-and-release.md:30`)
Both stale clauses removed. Matches landed WBS 2.4: `scripts/capture-aa-cost-charts.js` has `function declinedTasksMeaning` (line 129) and no `DECLINED_NOTE`; `notes/wbs2.4-notes.md` confirms port + deletion. `capture_aa.py:74-75`/`capture_coding_agents.py:138` record `printed_notes` verbatim. ✓ (attribution looseness F5)

### 5. Changelog (`valuerank/site/changelog.py`)
`RELEASE_NOTES["v3.14.0"]` present; diff is +2 lines, nothing removed from older entries. `# FORECAST: 7.2a replaces these figures` directly above entry; text says "forecast to fall: ValueRank about 18-20 of 41 against 29 of 38; Frontier Leaders about 5 of 41 against 8 … withheld (O187); AI Coding Daily about 10 against 14" — matches PLAN forecast. No `VERSION_DATES["v3.14.0"]` (verified `False` by import; no release-date literal invented — "2026-12-27 re-capture" is a capture date like v3.13.0's). Site builds: imported module, `build_changelog({}, current v3.14.0, {})` ran in probe and emitted the v3.14.0 entry with note text; golden `test_changelog_document` not in failure list. ✓ (wording F6)

### 6. README "N1" next-refresh row
PLAN:450 names no file ("Next-refresh list: record … as a typed record"), so executor's grep finding (no dedicated list) + choice of the research README's existing "Open for the next release" section is the only sensible home; executor flagged it as an open question as the brief required. Facts supported: multiple notes state promotion 2026-12-21 → 2027-01-03 16:00 PT, standing limits resume, re-run 5.6 cells (`plan/anthropic-56/README.md:46`, `plan/freshness/DECISIONS-PENDING.md:11-13`). ✓ home/facts; schema F4.

### 7. New tests
`.venv/bin/python -m pytest -q tests/test_wbs6_docs_2026_12_27.py` → **6 passed** (run twice). No git-history dependency: no `subprocess`/`git` call (only docstring prose), expectations are literals — depth-1 CI safe. TDD red plausible: every assertion fails on pre-lane values for the intended reason (3.11.0≠3.12.0, v3.12.0 pin, missing `v3.14.0` key, missing ledger/runbook/README strings). ✓ (assertion strength F7)

### 8. Other tests broken by the bumps (ran both files in full)
- `tests/test_o209_r248_confirm_fixes.py`: **2 failed** — `test_previous_coverage_pin_equals_previous_release` (`v3.13.0 != v3.12.0`, line 32) and `test_previous_coverage_counts_are_v312_published` (line 37). Directly caused by item 3; expected WBS 7 re-pin. Executor listed these correctly. ✓
- `tests/test_site_viewmodel_golden.py`: **4 failed** — `test_entries_reproduce_the_v3_rows_exactly` (`'critpt'` extra vs frontierPhysics leaves), `test_plans_document` (`asOf 2026-12-26 != 2026-12-17`, routes count), `test_methodology_page` (worked-example sum 60.821 vs 60.673±0.05), `test_plans_document_carries_upstream_and_allowance_evidence`. **None caused by w6**: they read the still-old `data/scores.json` bundle (methodology 3.11.0, untouched by w6) against other lanes' uncommitted data/code (WBS 1.3 leaf rename, WBS 4.3 plan registry 275 routes, WBS 3a swe_tracks). `test_rankings_header_and_bases` **passes** (asserts bundle's 3.11.0, not the constant) exactly as executor reported; it becomes a WBS 7 re-pin only when scores regenerate. All four are expected WBS 7 re-pins, but not this lane's breakage. (Extra probe: `test_site_viewmodel_units.py` 1 failure, vulcanBench `StopIteration` on new swe_tracks — also 3a, not w6.)
- Executor's report is incomplete here (F1): it names only the passing header test from the golden file.

## Findings

**F1 — Medium: broken-test reporting incomplete.**
Evidence: golden file run above (4 failures) vs executor report §Tests naming only `test_rankings_header_and_bases` passed + "No other failures observed in the targeted runs". The file does read the bumped-era literals (`:114` `== "3.11.0"`), so the brief's "run existing tests that read METHODOLOGY_VERSION/previous coverage" required the whole file; the 4 reds are other-lane/WBS 7 items, but the Orchestrator cannot tell that from the report.
Minimal fix: append to `w6-docs.report.md` the 4 golden failures with the attribution above (1.3 leaves / 4.3 registry / old bundle) marked "WBS 7 re-pin, not w6-caused". No code change.

**F2 — Medium: 9 of 13 ledger sections lack an explicit Alternative.**
Evidence: `grep Alternative:` per section = E367,E372,E378,E379 only; E368,E369,E370,E371,E373,E374,E375,E376,E377 have none (E375 embeds "(alternative: retire the route)" inline). Executor report claims "(Choice/Reason/Alternative)" style throughout; PLAN WBS 6 decision list requires choice/reason/alternative per item for owner ratification. E373 even asserts the alternative is "recorded here" without stating it.
Minimal fix: add one `- Alternative:` bullet to each of those 9 sections, derived only from PLAN text (e.g. E368: keep v1.x — impossible, AA publishes only v1.5; E376: include sixth column as same project, decisions D-E376 alternative; E373: move to 20261216). No new facts.

**F3 — Low: E375 ledger compression + wrong citation.**
Evidence: ledger cites "(decisions.md acceptance log)" for Xiaomi/Z.AI retry; actual source is `plan/freshness/DECISIONS-PENDING.md:7` (read 2026-12-27T07:48-07:50Z, both no change — claim itself true). The section also drops PLAN's provider-string distinction (`"OpenCode"` record provider vs `"OpenCode Go (O198)"` search label) that implementers needed.
Minimal fix: correct citation to `plan/freshness/DECISIONS-PENDING.md`; add one sentence naming the two provider strings.

**F4 — Low: N1 "typed record" invents a schema; table inserted into a bullet list.**
Evidence: README JSON `{"type","provider","date","subject","decision"}` vs canonical `{provider,type,date,record}` per PLAN E375; `subject`/`decision` keys exist nowhere else. The `| # | Item |` table header + single row sits directly above the pre-existing bullet list under "Open for the next release".
Minimal fix: reshape to `{"provider": "Anthropic", "type": "limit", "date": "2027-01-03", "record": {"change": "holiday promotion ends; standing limits resume", "direction": "adverse"}}`; leave home as-is (flagged open question stands).

**F5 — Low: runbook attribution loose.**
Evidence: new §1 sentence credits all three capture scripts + WBS 2.4 with recording "notes and legend verbatim"; only `capture-aa-cost-charts.js` has a legend (via `declinedTasksMeaning`, WBS 2.4), while page/CAI notes predate 2.4 (O103 `printed_notes`, committed before w6 window; `git diff HEAD` on those files empty).
Minimal fix: reword parenthetical to "(cost-chart legend via `declinedTasksMeaning`, WBS 2.4; page and Coding Agent Index notes via O103)".

**F6 — Low: changelog present-tense a15 claim.**
Evidence: entry "(a15 re-freeze)" and "rank changes … are listed" read as accomplished; a15 runs in WBS 7 and ledger correctly says "not yet run". FORECAST comment is scoped to figures.
Minimal fix: change comment to `# FORECAST: 7.2a replaces these figures and the a15 wording` (one line).

**F7 — Low: new tests pin substrings, not fidelity.**
Evidence: ledger test only checks `### E###` presence (would pass with wrong E376 branch text); runbook test only checks two absences; README test only checks `2027-01-03` + "holiday promotion". Green and CI-safe, but weak regression value.
Minimal fix: add assertions `"not kept" in E376 section`, `"openai-gpt-6-3-astra-banded-2026-12-27" in ledger`, and `json.loads` parse of the N1 record substring.

**F8 — Low: ledger heading style deviates from historical ledger.**
Evidence: HEAD ledger uses `## E###` prose sections (0 occurrences of `Choice:`/`Reason:` before this lane); executor uses `### E###` + `- Choice:/- Reason:` bullets. Hierarchy under the `##` refresh heading is defensible and matches the verifier brief's stated style, so content (not form) is what F2/F3 address.
Minimal fix: none required if Orchestrator accepts structured style; otherwise one-line note in report acknowledging the deliberate form change. Do not renumber.

No Critical or High findings. Core contract items (version, coverage pin, E377 inclusion, E376 branch, changelog forecast hygiene, runbook clauses) are all correct with primary evidence.

## Rung assessment (Executor w6-docs, Ember XHigh / medium tier)
Strengths: correctly overruled the brief's wrong E377 parenthetical with registry + prices evidence instead of obeying it blindly; coverage derivation exact to the float; honest open question on the N1 home; TDD red/green claims reproducible. Weaknesses: ledger alternatives omitted in most sections while claiming the full style, invented N1 schema, and incomplete broken-test reporting (golden file not run whole despite reading the bumped literal). All defects are record/reporting quality, none corrupt data or code. Work is adequate for the medium tier with the minimal fixes above; no re-run needed.
**Score: 4/5.**

Bottom line: PASS
