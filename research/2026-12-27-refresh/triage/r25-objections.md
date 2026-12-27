Round 25 review (rev 27→29 diff + contradictions; read-only, nothing written). All citations verified against `data/plan_cost_routes.json`, `valuerank/plan_routes.py`, `plan_admission.py`, `value_v3.py`, `aa/build_cohort.py`, commit `1e2ad7f5`, and AGENTS.md O127/O224.

## t24 verdicts

- #1 fixed — title reads revision 29 (L1); id-range line names E379 (L5, and WBS 6 L289).
- #2 fixed — E379 row (L79) and WBS 6 (L304) now state removal under O224, with Sol/Astra falling back to common-gpt-assumption routes (verified present per effort/plan) and Neon, whose only route is the user-reports route, having no Plan row. No O13 reference remains.
- #3 fixed — 4.3 (L269) specifies cells from `plan_admission.evaluate` on the real `plan_reports.json` on the build day, with the no-passing-cell assertion. Faithful replication of the build path (`value_v3.py:1136-1138`, canonical plans + families + search dates) on the planned day 2026-12-31: no passing cell for the three keys, unstamped raises O81, stamped passes via the O127 skip (`plan_admission.py:520-521`).
- #4 fixed — 1.2b (L117) records the full cohort sha256 literal; it matches today's file (`ce013b3c…47002`, untracked, so the literal is the only baseline); 3a (L195) checks against it.
- #5 not fixed — rejected in `t24.md`; revision 29 correctly retains the unconditional 7.2a re-run rule (not counted among accepted items).

## New objections

1. **Location:** E379 row, PLAN.md:79 ("so from 2026-12-27 `check_report_window` … and `check_routes` … stop the build"). **Problem:** The date is imprecise for both checks. Simulated: E194 already raises with a window ending 2026-12-26 (`12hcl-aipro-neon-wk`, window end 2026-11-25); and on 12-27 the O81 check does not stop the Sol/Astra routes — their cells still pass with matching admitting observers, so unstamped they pass `check_routes` that day (only Neon raises); all three raise O81 only from window/cells ending 12-28. The build still stops from 12-27 (the earliest O60-allowed day) because E194 fires first at `value_v3.py:4593`, and 4.3's red test is correctly pinned to the planned day, so no executor would act wrongly — but the row as written overstates O81's reach on 12-27. **Rule:** `plan_routes.py:330` — "if not report.get("admittedOn") and not in_window(report, window)" (9 words); `plan_admission.py:520-523` (O127 skip only with no supporting cell). **Fix:** Reword to "E194 stops the build from the first allowed day (window ending 2026-12-27); O81 joins it for Neon that day and for all three from 12-28". **Severity:** Low.

No Critical/High/Medium new objections. Spot确认: crossing dates (Neon possibly-superseded from 12-27, Sol/Astra from 12-28, constant to 01-02 across all routes), multiples 11.72/8.19/27.93 unchanged by the stamp, the 2026-12-03 admission date (commit `1e2ad7f5`, `checkedOn`/`reports-2026-12-03`, zero `admittedOn` today), 3a non-regeneration (`build_cohort.py:41-52` fetches AA), the VulcanBench v4-on-request line (AGENTS.md:19), and the Haiku 5.5 rationale (15 published Claude-plan routes, none excluded) all verify.

<!-- tool calls: {"ctx_read": 6, "bash": 33} -->
