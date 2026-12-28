# WBS 6 (ledger/version/runbook) — report

## 1. Ledger — `research/2026-10-19-methodology-codesign/ledger.md`
Appended under heading `## The 2026-12-27 refresh (v3.14.0, draft r249; pending owner ratification)`: delegation line ("owner delegation 2026-12-26 under project instructions v9 for using the Ember, Opus and Fable rungs instead of AGENTS.md's GPT-6.1 Sol rule"), then one `### E###` subsection each for E367, E368, E369, E370, E371, E372, E373, E374, E375, E376, E377, E378, E379, in ledger style (Choice/Reason/Alternative), from the PLAN E-table + decisions.md + lane notes (wbs1.5, wbs2.4, wbs4.3, prices). **E377 deviation (brief correction):** the brief said 3e did *not* register a banded record; `prices/` shows it **did** — `data/price_records.json` contains `openai-gpt-6-3-astra-banded-2026-12-27`, and `prices/README.md`/`expected_gate.json` document it. Per PLAN ("plus E377 only if 3e registers"), I wrote the E377 section recording that registration (GPT-6.3 Astra high/xhigh/max/persistent verify banded; Claude 5.6 ×9 + Fable 5.2 ×3 stay unverified). E376 records the not-confirmed branch (wbs1.5: no project-identity evidence; O215 reason dropped). E370 notes D-units (fraction storage).

## 2. `METHODOLOGY_VERSION` — `valuerank/value_v3.py:50`
`3.11.0 → 3.12.0` (single line; the other `value_v3.py` diff hunk is the pre-existing WBS 4.3 `check_freshness` guard, not mine).

## 3. `data/previous_ranking_coverage.json` → v3.13.0 (O166)
Same shape (`rule/version/publishDate/source/tracks{max,aicd,common}`), tracks from `git show c69cd76e…:data/scores.json` `rankingCoverage`: max 8/38, aicd 14/38, common 29/38 (shares verbatim). Source cites commit `c69cd76e5880f2bde3f041ce70515d4320dcd4ec` and PR #46 (from `git log --oneline … -1`: “…(E366), O236 (#46)”).

## 4. `docs/refresh-and-release.md` §1
WBS 2.4 landed (`notes/wbs2.4-notes.md`; `scripts/capture-aa-cost-charts.js` has `declinedTasksMeaning`, no `DECLINED_NOTE`). Dropped “do not record notes yet” and the hard-coded-legend clause; replaced with a verbatim-legends sentence.

## 5. `valuerank/site/changelog.py` — `RELEASE_NOTES["v3.14.0"]`
v3.13.0-style entry: 2026-12-27 re-capture under Index v5.1.1, a15 re-freeze, E367 FrontierPhysics, E368, E370 listed stubs, forecast coverage (ValueRank ~18–20 of 41 vs 29 of 38; Frontier Leaders ~5 of 41 vs 8, labels withheld O187; AI Coding Daily ~10 vs 14), preceded by `# FORECAST: 7.2a replaces these figures`. No `VERSION_DATES` entry added — no release-date literal invented.

## 6. Next-refresh record — `research/2026-10-19-methodology-codesign/README.md`
`grep -ri "next refresh|next-refresh"` over `docs data research/2026-12-27-refresh valuerank` found **no dedicated list file** (only PLAN/triage mentions and anthropic-56 notes). The owned research README is the only “Open for the next release” list, so I added typed row N1 there: Anthropic holiday promotion ends 2027-01-03 (standing limits resume; re-run 5.6 cells), JSON-typed record included. **Open question:** confirm this README is the intended home; if the plan meant another file, move N1.

## Tests (TDD)
New file `tests/test_wbs6_docs_2026_12_27.py` (6 tests; previous-coverage expectations are literals derived from the commit, no `git` call at test time).
- **Red:** `cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest tests/test_wbs6_docs_2026_12_27.py -q` → 6 failed, all intended reasons (version 3.11.0, pin v3.12.0, missing changelog/ledger/runbook/README text).
- **Green:** same command → **6 passed**, exit 0.
- **Existing tests reading the bumped values (listed only, per brief):** `tests/test_o209_r248_confirm_fixes.py` — 2 failed (`v3.13.0 != v3.12.0` pin + counts): intentional, for WBS 7 to re-pin (file not owned). `tests/test_site_viewmodel_golden.py::test_rankings_header_and_bases` — **passed** (it compares against the still-old `data/scores.json` bundle, methodology 3.11.0; the golden literals will need WBS 7 re-pinning when scores regenerate). No other failures observed in the targeted runs.

## Deviations/open questions
1. **E377 included** contrary to the brief’s parenthetical — evidence in `prices/` + registry proves registration; PLAN condition is satisfied.
2. **Next-refresh home** as above — confirm.
3. Changelog forecast uses the brief’s figures; wbs3a already measured 20/5/10 — 7.2a replaces them via the FORECAST marker.
4. `publishDate` kept in the file’s existing ISO shape (`2026-12-17`), not scores.json’s human form, per “keep the file’s existing shape”.
5. The E377 closed-world test literals (`test_e366_banded_valuation`, `test_e4c_release`) remain red from WBS 3e — WBS 7’s, already logged in `w3e-prices.report.md`.

<!-- tool calls: {"ctx_ls": 1, "bash": 17, "read": 2, "ctx_read": 12, "write": 2, "edit": 5} -->
