All fixes F1–F7 landed (F8: no change); report at `/Users/shafqat/projects/valuerank-lanes/run/f-w6-docs.report.md`.

**Files/symbols changed (owned set only)**
- `research/2026-10-19-methodology-codesign/ledger.md` E367–E379 sections: F2 `- Alternative:` bullets — E368:3294, E369:3299, E370:3305, E371:3311, E373:3321, E374:3326, E375:3331, E376:3336, E377:3341, each cited to PLAN rev 50 / `notes/decisions.md` (plain not-doing stated where PLAN gives none). F3 at :3329: citation → `research/2026-12-27-refresh/plan/freshness/DECISIONS-PENDING.md`; sentence naming `"OpenCode" record provider` vs `"OpenCode Go (O198)" search label`.
- `research/2026-10-19-methodology-codesign/README.md:30` (N1 row): table header+row replaced by a `- N1 — …` bullet in the existing list; record reshaped to `{"provider":"Anthropic","type":"limit","date":"2027-01-03","record":{"change":"holiday promotion ends; standing limits resume","direction":"adverse"}}`.
- `docs/refresh-and-release.md:30` (§1 sentence): parenthetical → `(cost-chart legend via \`declinedTasksMeaning\`, WBS 2.4; page and Coding Agent Index notes via O103)`.
- `valuerank/site/changelog.py:48-49` (v3.14.0 entry): comment → `# FORECAST: 7.2a replaces these figures and the a15 wording`; `(a15 re-freeze)` → `(anchors will be re-frozen as a15 in WBS 7)`.
- `tests/test_wbs6_docs_2026_12_27.py`: strengthened (F7) — section-scoped E376 `"The O215 overlap reason is not kept"`, ledger contains `openai-gpt-6-3-astra-banded-2026-12-27`, F2/F3/F5/F6 literals, N1 substring `json.loads` with exactly `{provider,type,date,record}`.

**F1:** my report (not the old `w6-docs.report.md`) lists the 4 golden failures (`test_entries_reproduce_the_v3_rows_exactly`, `test_plans_document`, `test_methodology_page`, `test_plans_document_carries_upstream_and_allowance_evidence`) with the Verifier's attribution, marked “WBS 7 re-pin, not w6-caused”.

**Red:** `cd /private/tmp/fw6docs && /Users/shafqat/projects/valuerank-refresh/.venv/bin/python -m pytest tests/test_wbs6_docs_2026_12_27.py -q` (real copies, no symlinks; tests written there first) → `4 failed, 2 passed`, all intended reasons (missing E368 Alternative, old FORECAST/a15 wording, old runbook parenthetical, N1 keys `{type,provider,date,subject,decision}`).

**Green:** same command in the copy after fixes → 6 passed; real tree: `.venv/bin/python -m pytest -q tests/test_wbs6_docs_2026_12_27.py` → `6 passed`, exit 0.

**Deviations:** E375 ledger sentence aligned to the red-first test’s phrasing (strings unchanged, exactly PLAN’s); changelog “rank changes … are listed” left as-is (F6 scoped to comment + a15 wording) — flagged in the report. **Open question:** N1 home in the research README unchanged from w6-docs, for the Orchestrator to confirm.

<!-- tool calls: {"ctx_read": 12, "bash": 20, "edit": 4, "write": 1} -->
