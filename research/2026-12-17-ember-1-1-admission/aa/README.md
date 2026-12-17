# E1: Artificial Analysis re-capture and cohort (2026-12-17)

Executor lane E1 (Ember 1.1 Max, Pi --freehand). Owned folder only: `research/2026-12-17-ember-1-1-admission/aa/`.
E4 applies these research files to `data/` with `apply_aa.py`; nothing under `data/`, `valuerank/`, `tests/` or `site/` was edited here.

## Method (back to back, one AA state)

1. Chart and cost charts were read minutes earlier in the built-in browser (`chart-capture.json`, `cost_charts_capture.json`); not re-read here.
2. `build_cohort.py`: frontier = the 16 vertices of the rendered dotted Pareto path (each matched to exactly one circle centre; never recomputed from rounded values). Near = O51: public rounded Index within 3 of the highest rendered-frontier Index at cost <= the point's cost. Retained = O145: previous-release (2026-12-03, 31 rows) cohort rows that left frontier+near, kept one release flagged `retained`/`left cohort` (all 9 still plotted; none vanished entirely). Slug resolution from AA family pages' embedded variant lists plus verified overrides (Tencent, Ember 1.1, GPT-6.3 Astra).
3. `capture_pages.py` (pattern of 2026-12-03; `valuerank.capture_aa.capture`, HTTPS): model pages for all 38 cohort configurations -> `aa-pages.json`, page notes verbatim (O103).
4. Coding Agent Index via `valuerank.capture_coding_agents.capture_document` (HTTPS payload) -> `coding_agents_capture.json`, safety-refusal counts per component (O63), page notes (O103; none printed).
5. `build_inputs.py` (pattern of 2026-12-03 `build_inputs.py`/`build_agent_manifest.py`, adapted to write proposals in this folder): frontier capture, reconciliation inventory, roster mapping + AA extract, Coding Agent manifest proposal + diff (O64), footnote classification proposals (O100/O103/O106/O108/O109), AA leaves + basket components for new configurations (`aa-leaves.json`, `missing-aa-leaves.md`).
6. `build_configuration_map.py` (pattern of 2026-12-03 `update_configuration_map.py`): `configuration-map-proposal.json` (chart labels vs the new cost-chart capture; Coding Agent pins only where several exact records exist — none needed this capture).
7. `apply_aa.py` writes the `data/` files from these research files (E4 runs it; proven clean in a scratch copy, then discarded). `verify_aa.py` is the light targeted check suite (below).

## Read instants (UTC) and counts

| source | instant | count |
|---|---|---|
| Intelligence Index chart (built-in browser input) | 2026-12-17T04:41:09Z | 189 models selected (was 31); 164 circles; 164 distinct tooltips; 16 dotted-path vertices |
| Cost charts (built-in browser input) | 2026-12-17T04:49:41Z | FrontierCode 1.1 chart: 83 selected, 80 bars; ITBench-AA chart: 46 selected, 43 bars |
| Model pages (`aa-pages.json`) | 2026-12-17T04:54:47Z | 38 pages (16 frontier + 13 near + 9 retained) |
| Coding Agent Index (`coding_agents_capture.json`) | 2026-12-17T04:54:57Z | 81 rows (80 priced) |

All within 7 days of each other (same morning). Page-vs-chart agreement (brief tolerance): every cohort page Index within 0.5 of the chart's rounded Index (max delta 0.48) and cost within 1% (max delta 0.031%).

Cohort (`cohort.json`, 2026-12-03 schema): **38 = 16 frontier + 13 near + 9 retained-O145**. Entered (7): Tencent Hy4 Flash (frontier, 24, $52.21), Muse Ember 1.1 (max) (frontier, 41, $73.72; roster id `muse-ember-1-1`), GPT-6.3 Astra high/xhigh/max (frontier) + medium/persistent (near). Tier-changed (6), retained-same (16): see `cohort-diff.md`. O145 retained (9): Claude Haiku 5.5 low/medium/xhigh, Muse Ember (1.0) xhigh/max, GPT-6.1 Sol (medium), Gemini 4 Carbon (high), Claude Opus 5.5 (max), GPT-6 Luna (xhigh) — with current-chart Index/cost in `cohort-diff.md`. Families with no frontier/near row now (retained-only): Claude Haiku 5.5, Muse Ember (1.0), Gemini 4 Carbon, Claude Opus 5.5. Required-family configuration changes: GPT-6 Luna -> `gpt-6-luna-medium` (highest frontier point; high is now near), GPT-6.1 Terra -> `gpt-6.1-terra-xhigh`; new families Muse Ember 1.1 -> `muse-ember-1-1`, GPT-6.3 Astra -> `gpt-6.3-astra`, Tencent Hy4 Flash -> `tencent-hy4-flash` (see inventory `requiredFamilyModelId`).

Every Ember 1.1 effort AA plots: only (max) is plotted and only slug `muse-ember-1-1` exists (probed `-low/-medium/-high/-xhigh/-max`: all 404; family page embeds only the max variant). So there are no `muse-ember-1-1-<effort>` rows this capture; the id scheme is ready if AA plots more later. GPT-6.3 Astra (low) is plotted but dominated (43, $662.26, gap 9) — explicitly unmapped with reason in `unmapped-circles.md` (164 circles: 38 cohort-mapped, 126 dominated-unmapped; 3 dominated circles have no resolvable slug by the family-page method: GPT-6 Sol (max), Ling 3.1 Flash 1019, Nemotron 3 Ultra).

## Coding Agent Index (O63/O64)

81 rows vs 68 in the 2026-12-03 manifest. Diff (`manifest-proposal.json`): **13 new** (5x GPT-6.3 Astra Codex exact/other-effort, Muse Ember 1.1 Muse Code exact, Claude Opus/Sonnet 5.5 (Medium, Default Fallback), ERNIE 5.5 Flash Preview, DSH DeepSeek V4.1 Flash 1214 (Max), 3x GitHub Copilot), **3 relabelled** (DeepSeek Harness -> DSH, same ids: DeepSeek V4.1 Flash 1017 (Max), GLM-5.3-Flash (Max), GPT-6 Luna (Max)), **0 vanished**. Exact registrations now 22 (5 new exact: Ember 1.1 + GPT-6.3 Astra high/max/medium/xhigh). Safety-refusal counts are captured per component (O63; e.g. GPT-6.3 Astra rows show swe-atlas-qna blocked 6-9, others 0; Ember rows 0). No Coding Agent row for Tencent Hy4 Flash or GPT-6.3 Astra (persistent).

## Footnotes and notes (O100/O103/O106/O108/O109)

Every distinct note text across chart footnotes/tooltips, cost-chart legend+rows, model pages and the Coding Agent Index was collected (`footnote-proposal.json`, `allSurfaces`):
- Already registered: "The model or provider declined some tasks on safety grounds" (`not a pricing omission`) — chart payload note + cost-chart legend.
- One new note: "Persistent reasoning gives the model a deadline instead of an effort level. We set the deadline to each evaluation's time limit, far below the 24-hour maximum." (GPT-6.3 Astra tooltip footnote + all 5 GPT-6.3 Astra cohort pages). Proposed class `not a pricing omission` (factor null) in `footnote-proposal.json`; `footnote_register.json` is the proposed register (current + this entry, `reviewedOn` 2026-12-17). **No unclassified note remains against the proposed register** (verified). E4/editor must confirm the classification before applying (the register is an editorial record).
- Coding Agent Index printed no notes (`notes: []` on document and rows). Cost-chart rows carry no per-row notes beyond the shared legend. The 2026-12-03 pricing-omission note (Claude Haiku 5.5, 5x) does not appear on any 2026-12-17 surface captured here (Haiku pages print no notes this capture) — the register entry is retained unchanged; E4 should confirm no Haiku row still carries it via other surfaces.

## AA leaves and basket (step 6)

`aa-leaves.json` + `missing-aa-leaves.md`: for each of the 7 entered configurations, all page leaf fields are present (FrontierCode 2.0, Terminal-Bench 4.1 AA run, GDP.pdf, AutomationBench-AA, AA-Omniscience accuracy/hallucination, HLE-Diamond, Terminal-Bench-Science, CritPt v2 hard) and the nine Index evaluations reconcile to the published total (relative error ~0). Missing per configuration: **no quality leaf is missing for any new configuration**. Basket gaps: ITBench-AA chart row missing for all 7 new configurations (chart holds none of Ember 1.1 / GPT-6.3 Astra / Tencent — `emberRows: 0` in the input capture); Coding Agent Index component missing for Tencent Hy4 Flash and GPT-6.3 Astra (persistent) only. (Whether a missing basket component blocks ranking is E4's admission-panel decision, O15/O17 — recorded here, not decided.)

## Files

Inputs (given): `chart-capture.json`, `cost_charts_capture.json`.
Build/capture: `build_cohort.py`, `capture_pages.py`, `build_inputs.py`, `build_configuration_map.py`, `apply_aa.py`, `verify_aa.py`.
Outputs: `cohort.json`, `cohort-diff.md`, `unmapped-circles.md`, `urls.json`, `aa-pages.json`, `coding_agents_capture.json`, `coding_agents_manifest.json` (proposal), `manifest-proposal.json`, `footnote-proposal.json`, `footnote_register.json` (proposal), `aa_frontier_capture.json` (proposal), `aa_reconciliation_inventory.json` (proposal), `aa_mapping.json` (proposal, 38 rows), `aa_extract.json` (proposal), `configuration-map-proposal.json`, `aa-leaves.json`, `missing-aa-leaves.md`, `previous-frontier-capture.json` (copy of the outgoing `data/aa_frontier_capture.json` for the comparison block).

## Checks run (light, targeted only — no full suites on this Mac)

- `python3 research/2026-12-17-ember-1-1-admission/aa/build_cohort.py` — frontier 16 / near 13 / retained 9 / total 38.
- `python3 research/2026-12-17-ember-1-1-admission/aa/capture_pages.py .../aa-pages.json` — 38 pages, 2026-12-17T04:54:47Z; tolerance check PASS (above).
- `python3 research/2026-12-17-ember-1-1-admission/aa/build_inputs.py` — mapping 38, new notes 1, manifest new 13 / relabelled 3 / vanished 0, exact agents 22.
- `python3 research/2026-12-17-ember-1-1-admission/aa/build_configuration_map.py` — labels/pins as in the proposal (no multi-record pins).
- `python3 research/2026-12-17-ember-1-1-admission/aa/verify_aa.py` — **ALL PASS** (32 checks: dotted vertices, O51 set, Ember ids, O145 count, 7-day windows, page tolerance, notes classified, manifest closed world, `apply_aa.py` clean in a scratch copy whose `data/` files then parse).
- Smoke (inline python, not a suite): `build_scores.capture_row_matches` agrees for all 29 inventory rows vs the proposal capture; `value_v3.agent_record_for` manifest cross-check passes for all 38 configurations.
- `python3 -m py_compile` on all six new scripts — OK. `apply_aa.py --dry-run` — OK.
TDD log (test/command/red/green excerpts): `/Users/shafqat/projects/valuerank-ember11/e1/TDD-LOG.md` (outside the repo).

## Open questions / blockers for E4 (needs `valuerank/` edits — owned by E4, not done here)

1. **GPT-6.3 Astra (persistent)**: inventory `evaluatedVariant: "persistent"` matches `build_scores.capture_row_matches`, but `valuerank/aa_reconciliation.canonical_variant` only recognises `xhigh|high|medium|low|max|mini`, so `combined_variant` returns None and `npm run reconcile:aa` would reject the row. E4 must extend the effort grammar (and check `exact_agent_records`/`AGENT_EFFORTS` if a persistent agent row ever appears; none exists now). The proposal keeps the truthful value rather than disguising it as `reasoning`.
2. **Tencent Hy4 Flash**: chart-bare name (capture effort `None` -> inventory `evaluatedVariant: "reasoning"` per the Dec03 convention) but its page effort slug is `high` (hence `aaVariant: "high"`, required by `build_aa_metrics`). `build_scores` frontier selection raises when a `reasoning` inventory row's selected effort is not None, and `capture_row_matches` would equally reject `evaluatedVariant: "high"` (capture effort is None). E4 must teach one of these paths about chart-bare/page-effort configurations (or record an explicit equivalence). Either truthful choice needs a code fix; flagged, not faked.
3. **Footnote classification** (persistent-reasoning note, above) needs editorial confirmation when E4 applies `footnote_register.json`.
4. **Haiku pricing-omission note absent** this capture (above) — confirm the register entry's continued applicability / O94 rows under the new cohort (Haiku rows are retained-O145 now).
5. DeepSeek V4.1 Flash 1214 (max) (41, $623.06) is **dominated, not near** under the rendered frontier at its cost (gap to Ember 1.1's 41 at $73.72 is 0 at Ember's cost but the frontier Index at $623 is 52 (GPT-6.2 Sol (medium)), gap 11) — contrary to the earlier scoping guess in PLAN.md; it is therefore not in the cohort. No roster decision needed beyond this record.
6. `apply_aa.py` copies proposals verbatim; E4 still owns anchor re-freeze, `aa_metrics` rebuild, scoring, and the full test suites on CI.
