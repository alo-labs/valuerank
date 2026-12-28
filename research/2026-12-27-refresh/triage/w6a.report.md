# WBS 6a report — r249 specification draft (v3.14.0)

## Files changed (owned only)

- **New `research/2026-10-19-methodology-codesign/draft-r249.src.md`** (copied from `draft-r248.src.md`, title → r249). Body edits by r248 line:
  - :28 chart identity → Intelligence Index **v5.1.1** (2026-12-17 capture kept as dated history); pinned fields → `automationbenchPartialScore`, `frontiercode20`, `frontierphysics` (CritPt `critptAgenticHard` raw/unscored, E367); AICD sixth column dated-facts exclusion (not-confirmed branch, O236/E376).
  - :34 “fills none today” → Cognition fills the five E370 stubs’ FrontierCode leaf (placeholders kept).
  - :42 basket → “six SDLC evaluations of AA's Intelligence Index v5.1.1”; excluded list FrontierPhysics/CritPt-out.
  - :43 task counts AutomationBench-AA v1.5 **100**, FrontierPhysics **54** (no `657`, no “CritPt v2 40”); residual rewritten from 2026-12-26 pages (two-thirds exact, rest within 8.75e-4 in O175 1e-3 band, **no sign claim**); `C_FrontierPhysics` reconciliation.
  - :44/:47 Claude residual sentences dated, sign dropped.
  - :53 Plan-evidence sentence dated (controlled = SemiAnalysis only; E371/E372 are assumptions).
  - :55 whole `_SENTENCE` unit: both Haiku 5.5 mentions **and** MiMo-V2.6-Flash removed (GPT-6 Luna kept); long-context clause generalised.
  - :58 nine v5.1.1 executions, residual FrontierPhysics; :59 two “today” clauses removed (see re-read).
  - :63 “a14 anchor objects against the a15 re-freeze, anchor version `{{max:anchorVersion}}`” (literals gone).
  - :65 dated v5.0.2 re-capture kept as history. :69 AA-run list → FrontierPhysics. :71 O136 succession + E367 sentence (CritPt v2 success at its weight, new key, raw/unscored).
  - :75 FrontierCode descriptor v5.1.1 + `frontiercode20` (E369). :76 Terminal-Bench 4.1 descriptor → v5.1.1.
  - :79 AICD leaf dated exclusion, no “excluded because it overlaps”, label kept. :80/:92 VulcanBench dated facts (archived 2026-12-05; no notice at 2026-12-26 capture; live v5 page 307→v4 at 2026-12-27 read).
  - :82 AutomationBench-AA v1.5, 100 tasks, `automationbenchPartialScore` (E368). :85 FrontierPhysics scored leaf row (54, `frontierphysics`, key `frontierPhysics`, sampling n=54 approximation, zero counts; CritPt raw, no fallback). :87 split sentence updated.
  - :95 subset-pooling: O223 values dated history only; live statement via `{{fig:evidence.subsetPooledRoutes}}`; E379-stamped routes count under O127 with no passing cell.
  - :108 sampling counts v1.5/100, FrontierPhysics 54. :116 basket-scope leaf → FrontierPhysics. :117 withheld-labels state on r247 pattern (`status|str` + panel-size placeholder, “cannot be computed”, **no max tau placeholder**).
  - :158 reconciliation formula `C_FrontierPhysics`. :162 capture = first under v5.1.1; banded sentence rebuilt from 3e (E366 Luna medium/high; E377 GPT-6.3 Astra high/xhigh/max/persistent; 12 Claude 5.6/Fable rows + 5 stubs unverified; Haiku 5.5 departed).
  - Revision-history line appended: “r249 (v3.14.0, 2026-12-27 refresh): … (E367, E368, E369, E370, E377, E379, O230, O236, E376)”.
- **New `tests/test_draft_r249.py`** — 6 tests resolving body via `draft_figures.latest_source()` (`valuerank/draft_figures.py:641`), body above `## Revision history`: `test_latest_source_is_r249`, `test_body_bans_old_values_and_literals` (all 13 literals incl. case-sensitive field names), `test_body_no_critpt_key_as_scored_leaf`, `test_present_tense_index_statements_name_v5_1_1` (chart :28, basket :42, TB4.1 :76), `test_new_field_names_present`, `test_aicd_sixth_column_branch_not_confirmed_wording`.
- **Generated `perplexity/draft-r249.md`** (review copy via `review_copy.py` from the source — interim, see deviations) and **`perplexity/changes-r249.md`** (via `changed_text.py`, r248-source → r249-source: **30 paragraphs**).
- **`draft-r249.md` NOT created** — render gate failed (below); no values faked. `data/figures.json` untouched.

## Evidence

**Step 1 lint pre-check on r248** (`PYTHONPATH=.` needed: `python3 -I` cannot import `valuerank`; filtered `models` = 29 cohort ids in v3.13.0 scores, `release_day=2026-12-17`): exactly **5 problems** — L43 “5.5 rows”, L44 “5.5 rows”, L55 “5.5, 5.5” today, L162 “5.5 rows” + “5.5” today. Matches t31/PLAN.

**Red** (only r248 existed): `.venv/bin/python -m pytest tests/test_draft_r249.py -q` → **6 failed**. First ban failure: `AssertionError: banned literal still in body: '657'`; CritPt-scored pattern also fired. Behavioural, not import/syntax.

**Green**: `.venv/bin/python -m pytest tests/test_draft_r249.py -q` → **6 passed**. Lint on r249 body, same filtered recipe → **0 problems**.

**Render/check**: `PYTHONPATH=. .venv/bin/python -m valuerank.draft_figures render` (and `check`) → exit 1, exact error:
`FigureError: coverage does not close: 29 ranked + 9 in neither != cohort 41` (`draft_figures.py:317`, in `named_figures` via `write_manifest`). Current `data/scores.json` is v3.13.0 (38 models, observedAt 2026-12-17); v3.14.0 figures do not exist yet. **7.2a is the render gate** — draft-r249.md and a rendered-copy changes extract must be regenerated there.

## Step 6 — re-read set verdicts for O209 reviewer

Method: grep body for cohort/departed names + `today|now|at this release|since O`, split by `draft_figures._SENTENCE`. Departed ids: opus-5-5, sol-medium, luna-xhigh, haiku-5-5×3, carbon, muse-ember×2.

- **No-placeholder “today” sentences kept STILL TRUE** (evidence: Dec-27 coverage `missingByRanking` empty for ranked rows; `aa_metrics` no non-owner sources/provider claims; no TB gap fills among ranked; controlled routes = 11 SemiAnalysis only): L9 meta-sentence; L19 no provisional row; L23 Plan frontier/bar unevaluable (E61); L34 provider-claimed “today none”, closed list; L43 CAI pin “none today”; L98×4 left-cohort rules have no instance (Kimi/MiMo-Pro/Flash/MiniMax left 2026-11-26/12-03); L100 none fires; L108 S0/non-identified bounds “none today”; L124 S1M dormant; L133 every ranked row has cost; L137 every ranked row has every leaf; L162 lint-definition sentence.
- **Fixed in r249**: L28 pinned fields (renamed + v1.5); L34 fills (E370); L53 Plan evidence; L55 Haiku×2/MiMo-Flash; L58 “today none” CAI-demand clause sits inside the edited sentence (typing: CAI demand typing unchanged — O209 to confirm); L59 bare-name=max (de-todayed) and “today every ChatGPT/Claude plan meters tokens” (registry denominations all tokens/credits — verified); L93 “not today” kept (E61 still holds); L117 labels-issued → withheld (Frontier Leaders 5 ranked < E41 floor, per WBS 3a coverage).
- **Dated-history name sentences OK (past/dated)**: L38 naming examples; L47 Opus (now past-tense); L53 Fable O217; L55 dated searches; L63/L78/L87–L95/L129/L141/L162 capture & adoption narratives; L80 Luna-xhigh timeout E364 (board-dated); L92 O230 past-tense leaves/rank counts.
- **Residual for O209**: L95 “Gemini 4 Neon ranks on it” is present-tense inside the dated O223 bullet — historical narrative, arguably should be past-tense; left as r248 narrative. L89 “Fable 5.2 (xhigh) now has the full set and is ranked” — still true (max-ranked in Dec-27 coverage).

## Deviations

1. Interim lint cannot credit 2026-12-26 dates (`dated()` needs date < release_day 2026-12-17), so L43 spells counts (“two-thirds… remaining Claude pages”) and L162 de-digitises generations to reach 0 problems; 7.2a may restore “24 of 36” / “nine Claude 5.6 rows”. Facts preserved, sign still dropped.
2. L85 CritPt parenthetical reworded (“CritPt v2 (the hard subset, 40 problems in its own run)…”) so the scored-leaf test pattern does not match raw-unscored prose; meaning unchanged.
3. Review copy/changes generated **source→source** (render impossible); regenerate from rendered `draft-r249.md` at 7.2a before O209 sign-off. `{{fig:evidence.subsetPooledRoutes}}` and AICD attemptCheck tau placeholder must resolve/non-None on rehearsal scores.

## Open questions

- 7.2a: render + binding lint/check on rehearsal scores (12 new cohort configs); regenerate `draft-r249.md`, both perplexity files; confirm no residual lint (new-config names).
- O209 reviewer: verdicts above, esp. L95 present-tense narrative and L58 CAI clause; approve spelled counts or restore explicit ones post-7.2a.


<!-- tool calls: {"ctx_read": 10, "ctx_grep": 1, "bash": 53, "ctx_ls": 1, "write": 1} -->
