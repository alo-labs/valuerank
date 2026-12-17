# E4f brief: fold the O209 review of r248 / v3.13.0

Role: Executor. Ladder: Claude medium, rung 1 = Ember 1.1 Max (Pi --freehand, omniroute/ember-1.1-free, effort max
pinned). Work limit: 2 hours. Branch claude/project-thread-kdy18n (c0a28c5c or later), fresh clone. PR 46 is open on it.
No AA, board or web reads; any regeneration is pinned to 2026-12-17T08:32:22Z (e4c/regen.sh). Do not re-freeze anchors.
Mac tests: only the touched modules (light); the Orchestrator reruns the full suites in the cloud.

Fix every High, Medium and Low finding below. Each finding was raised by the O209 reviewer (Fable 5.2 Medium) and the
three marked * were spot-checked true. Verify each against the files first; if one is wrong, say so with evidence
instead of changing text. Numbers come from the committed data (scores.json, v3_frozen*.json, v3_dual_run*.json,
ranking_summary.json), never from memory. Code changes (M2, M3) need a test that fails first (TDD log in
research/2026-12-17-ember-1-1-admission/e4f/TDD-LOG.md).

- H1* perplexity/changes-r248.md and perplexity/draft-r248.md were not regenerated after the E366 re-freeze (stale:
  :20 "0 of 13" -> 1 of 13; :24 -62% -> -63%; :54 clipped list names Ember 1.1 and Tencent; :64 "5 and 10" -> 6 and 14;
  :118-119 Luna/Tencent/Ember values; :128 "4.19 (5.59)" -> 3.08 (4.11); :162 "3.62 to 2.84, 4 of 13" -> 3.64 to 2.82,
  1 of 13; draft:88's changed sentence missing). Regenerate both with perplexity/tools/, no hand edits.
- H2* draft-r248.src.md:117 says Frontier Leaders' labels are withheld (below the eight-configuration floor), but
  scores.json v3Tracks.max has the cross-check defined at n 8 = minRows 8, labelGate null, headline bar certified. Reword
  both sentences, and record "Frontier Leaders' interval labels are issued again (O187)" in the changelog note, the
  ledger entry and r248's history line.
- M1 ledger.md:3266 dual-run counts ("27 of 29, all 8, 11 of 14") -> the counts data/v3_dual_run*.json give now.
- M2 data/plan_cost_routes.json:9603 (site/plans) O234 route note still says it is after the 2026-12-03 cutoff and
  moves no ranking because Ember 1.1 is not in the cohort; fix at the source (apply_plan_registry.py or wherever the
  note is built) to the amended O234 wording, regenerate.
- M3* valuerank/emit_docs.py:60 "points / 90" (methodology.md:143 prints "points of 80 | z = 100 x points / 90");
  draft:28 "90 points in all"; draft:79 "10-point bug-finding column" (the board's is now 20, ledger.md:3252).
- M4 history paragraphs rendered with live a14 values (draft:95 O223 paragraph; :47; :63 a9 vs a13/a14; :162 "the
  second under v5.0.2" -> third; :61; :88; :179 compares with v3.9.0): freeze old figures as literals in the source.
- M5 E366 overclaims: (a) draft:162 implies Muse Ember is ranked; band tokens publish for nine ranked rows; (b) draft:58
  "rows whose providers publish a band" - OpenAI's map also has Long rates for GPT-6.2 Sol, 6.2 Astra, 6.1 Terra, 6.3
  Astra which reconcile flat (say AA prices no band demand for them); (c) at 2x/1.5x any whole-token cost solves to an
  integer, so the six OpenAI rows are tested by bounds only: say so; (d) ledger.md:3268 cites E170's "evidenced
  revaluation" path but code returns "compatible as captured" (value_v3.py:603): align the text with the code.
- M6 price records' effectiveFrom "2026-12-17" is the observation day, not a published date (E141): mark it as observed;
  the OpenAI and Meta pages were read 09:37-09:39Z, after the cutoff; state that in-force-at-V is inferred from AA's
  04:54Z costs (and Anthropic's from the e4b archive).
- M7 "Thirteen" names fourteen configurations (ledger.md:3264; price_records.json review): eleven banded plus three
  Fable 5.2.
- M8 e4c/README.md:24-31 still states the hold, "13 unverified rows" and "(#61.4)": update as superseded by E366.
- Low: E365 gets its own heading in the ledger (not a bullet under O236), with its record dated correctly; AGENTS.md:19
  "now 90 points" precedes the O236 sentence: fix the order/wording.

Then run e4c/regen.sh pinned (docs, site, figures) and `python3 -m valuerank.draft_figures check`. Acceptance: each
finding fixed or rebutted with evidence in research/2026-12-17-ember-1-1-admission/e4f/REPORT.md; touched tests green;
signed commit by name; pull --rebase; push.
