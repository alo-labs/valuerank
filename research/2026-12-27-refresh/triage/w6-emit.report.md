# Report — WBS 6 emitter/policy-text lane (rev 50)

## A. 6b — O127 disclosure (`valuerank/emit_docs.py:report_cells_markdown`)

- **Changed:** `report_cells_markdown` gains `_o127_carried_routes(facts, cells)` + one generated sentence beside the cell table:
  > “Routes that keep counting after the 30-day window because their reports were admitted at an earlier release (O127): …”.
  Routes are those `plan_admission.py:520` skips — non-empty `independentReports`, every report carrying `admittedOn`, **and no supporting passing cell** on the route’s plan/model (family mapped via `facts.scores["models"][].family`, fallback to the model id). Ids/dates read from `facts.routes_document["routes"]`; distinct dates per route, sorted, joined with “and” (`series()`); never a literal date.
- **Red:** `.venv/bin/python3 -m pytest tests/test_emit_docs_o127.py tests/test_emit_docs_wording_2026_12_27.py -q` → 5 failed / 3 passed for intended reasons (`route-stamped`/`2030-01-15` absent; banned literals present; `FrontierPhysics` absent). The 3 passing were the negative O127 cases.
- **Green:** same command → 8 passed. Tests cover 6b (i) non-2026-12-03 stamp, no passing cell → id+date printed; (ii) part-stamped route not named; (iii) no stamped routes → no sentence; plus passing-cell exclusion and differing dates within one route.
- **Real registry now:** no sentence printed — the three stamped routes (`chatgpt-plus-gpt-6.2-sol/astra-user-reports`, `google-ai-pro-gemini-4-neon-user-reports`, `admittedOn 2026-12-03`) still have passing cells in committed `scores.json`, so the predicate correctly does not skip them yet. The sentence will name them once the window passes.

## B/C. VulcanBench + AI Coding Daily wording (`emit_docs.py:1240`, `:61`; `third-party/README.md:22,78`)

Red test bans all four literals in generated methodology; green after rewording. Changed methodology sentences verbatim (O209):

1. **AICD (not-confirmed branch, per wbs1.5-notes — no identity evidence):**
   - Old: `adds AI Coding Daily (its bug-finding column excluded because it overlaps Bug Hunt)`
   - New: `adds AI Coding Daily (the board's sixth project column, 'Bug Finding Test' until the 2026-12-17 capture and 'Bug Fixing Test' at 2026-12-26, and the consistency penalty are excluded, O236)`
2. **VulcanBench paragraph:**
   - Old: `VulcanBench archived its v4 board on 2026-12-05, when it launched v5, with every column as published, and runs v4 only on request; its v5 board is draft data, run at top effort only.`
   - New: `VulcanBench archived its v4 board on 2026-12-05; at the 2026-12-26 capture the v4 page showed no archive notice, and at the 2026-12-27 v5-status read the live v5 page answered 307 to the v4 board.`
3. **Leaf table (`LEAF_TRANSFORMS["vulcanBench"]`):**
   - Old: `z = VulcanBench's combined score (Frontier v4, archived board; O230)`
   - New: `z = VulcanBench's combined score (Frontier v4 board, archived 2026-12-05; O230)`

`third-party/README.md`: line 22 board cell → `VulcanBench Frontier v4 board, archived 2026-12-05 … (Frontier v4 board, archived 2026-12-05; at the 2026-12-26 capture the v4 page showed no archive notice; unchanged)`; line 78 heading → `## VulcanBench Frontier v4 board, archived 2026-12-05 — board unchanged; repo HEAD moved`. `quality.py:VULCAN_LABEL` and the leaf label untouched (row header still “VulcanBench Frontier v4 (archived)”, per instruction). `methodology.md` not written/regenerated.

## D. AGENTS.md leaf sentences (leaf/benchmark only; `:19` VulcanBench clause untouched — verified intact for 7.2c)

- E367: “…long context, science and knowledge is HLE-Diamond, Terminal-Bench-Science and **FrontierPhysics at 3⅓ each (FrontierPhysics at CritPt v2's former weight, E367; CritPt v2 is kept raw and unscored)**” (was `CritPt v2 at 3⅓ each`); dated O136 history kept, with a new sentence: FrontierPhysics succeeds CritPt v2 (hard) at its weight under new key `frontierPhysics`, read only from `frontierphysics`, no CritPt fallback.
- E368: `AutomationBench-AA v1.5 13⅓` in the domain shares, and `AutomationBench-AA v1.5` in the basket list; “…AutomationBench-AA v1.5 replaces v1.x at 100 tasks, read only from `automationbenchPartialScore`”.
- Index: basket now “the six **v5.1.1** Index SDLC evaluations”; new “The current Index is **Intelligence Index v5.1.1**”. Dated “v5 re-capture (O132, 2026-10-30)” history unchanged.
- Test asserts FrontierPhysics named, `CritPt v2 at 3⅓ each` / `CritPt v2 (hard subset) replaces CritPt` gone, `AutomationBench-AA v1.5` and `Intelligence Index v5.1.1` present, and 7.2c clause intact. Red first (failed on `FrontierPhysics` absent), green after.

## Existing emitter tests / goldens

- `.venv/bin/python3 -m pytest tests/test_emit_docs_units.py -q` → **49 passed** (includes the pre-existing `report_cells_markdown(Facts()) == "No report cell."` case, unaffected — empty-cells path unchanged).
- `tests/test_emit_docs_main.py`, `_inclusion`, `_isolation`, `_idempotent` → **fail/error with pre-existing `KeyError: 'frontierPhysics'`** in `leaf_input_rows` (`emit_docs.py:2041`, untouched by this lane): HEAD `quality.py` defines the `frontierPhysics` leaf, but committed `data/scores.json` still carries `critpt`. This blocks end-to-end emission (`main()` → `raw_data`) independent of my wording changes; `methodology()` itself renders fine (wording test passes via `Facts(ROOT/"data")`).
- **Golden diff summary (intended wording only, not regenerated):** committed `methodology.md` still contains all banned literals and “archived board” (1× in leaf table) — regeneration is WBS 7’s job, and is currently blocked by the `frontierPhysics` KeyError above. No other golden failures attributable to this lane.

## Deviations / open questions

- Used `.venv/bin/python3` (system `python3` has no pytest; same precedent as wbs1.5-notes). No assertion weakened.
- O127 implemented as the full `:520` predicate (including “no supporting passing cell”); if the Orchestrator intended stamped-only naming regardless of passing cells, that is a one-line change — flagged here.
- **Open (not mine to fix):** the `frontierPhysics`/`critpt` data-vs-code mismatch breaking e2e emitter tests; WBS 1/3 data lanes + WBS 7 regeneration must land before goldens pass.

Files touched (owned only): `valuerank/emit_docs.py`, `research/2026-12-27-refresh/third-party/README.md`, `AGENTS.md`, `tests/test_emit_docs_o127.py` (new), `tests/test_emit_docs_wording_2026_12_27.py` (new). Nothing committed.

<!-- tool calls: {"ctx_read": 17, "ctx_grep": 2, "bash": 25, "write": 2, "edit": 5} -->
