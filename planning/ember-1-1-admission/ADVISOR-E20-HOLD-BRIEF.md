# Advisor brief: E20 clip-gate hold on ValueRank and AI Coding Daily (v3.13.0)

Role: Advisor (read-only). Give advice only; do not edit, commit or run builds. Ladder: Claude Advisor, high context,
rung Fable Medium (Pi --freehand). Work limit: 40 minutes. Repo: branch claude/project-thread-kdy18n at 1546f0b2 or later.

## Situation (verified by the Orchestrator from the committed data)
- E4c built v3.13.0 (cutoff 2026-12-17T08:32:22Z, anchors a14). `data/scores.json` releaseHold = {hold: true,
  heldRankings: [common, aicd]}. Frontier Leaders (max) clears.
- The hold is the API clip gate (E20, `valuerank/anchors.py` clip_gate): ValueRank API low anchor $25.11, GPT-6 Luna
  (low) costs $8.86 (2.83x beyond, > BEYOND_FACTOR_LIMIT 2); AI Coding Daily API low anchor $87.46, Luna (medium) $39.29.
  Plan gates pass on all three rankings.
- Why the low anchors rose: 12 rows (GPT-6 Luna low/medium/high/xhigh, Claude Haiku 5.5 base/low/medium, GPT-6.1 Sol
  base/medium, Muse Ember base/xhigh, plus Claude Fable 5.2 which already failed on main) now get E170 outcome
  "valuation basis unverified" (`valuerank/value_v3.py` valuation_gate/reconciles), so E170/O29 bar them as anchor
  references (E184).
- Root cause in AA's data, comparing data/aa/aa_v432_snapshot.json on origin/main (captured 2026-12-03T04:51:13Z) with
  the branch (2026-12-17T04:54:47Z): for those rows AA's displayed prices, Intelligence Index and
  canonicalIntelligenceIndexTokenCount are byte-identical, but intelligenceIndexCost category totals and several
  per-evaluation costPerTask values rose (Haiku 5.5 low total x2.34, nonCacheInput x4.34; Luna low x1.10 with only
  gdp-pdf changed; Muse Ember x1.24 with terminalbench-4-1 x2.26 and frontiercode-2-0 changed). Every one of these rows
  reconciled exactly (1e-9) on 2026-12-03. Rows AA did not touch still reconcile. No E141 price record explains it:
  each provider's list price equals AA's displayed price.
- With a13 anchors (origin/main data/v3_frozen*.json) the API gate would pass on ValueRank and AI Coding Daily, but a13
  fails on Frontier Leaders (Ember 1.1 API far below a13's low) and on ValueRank Plan (Ember 1.1 Plan $4.60 vs a13
  low $9.26), so keeping a13 is not a way out.
- O12: a failed release gate holds the release (fix or versioned re-anchor with dual run). a14 is that re-anchor and
  still fails. The owner forbids bypassing gates, so "ship while held" is not acceptable as is.

## Options the Orchestrator is weighing (to put to the owner on a decision card)
1. O157 analogue: rows whose AA cost has no verified valuation basis (E170 outcome other than compatible/revalued) are
   scored, ranked and flagged but are outside the API clip-gate population, as assumed Plan rows already are on the Plan
   basis. Anchors unchanged (a14). Effect: such a row's cost score is clipped at the anchor, disclosed.
2. Prior-capture verification: a row whose displayed prices are unchanged since a capture at which it reconciled
   exactly keeps a verified basis (prices verified on that date), flagged that AA's category costs changed without
   token totals; it becomes anchor-eligible again, so a14 is re-frozen with it.
3. Wait: hold v3.13.0 until AA's cost data reconciles, then redo the capture (O65 full re-capture, new cutoff).

## Questions
1. Is the diagnosis right? Check the two snapshots and the gate code yourself; say if any other reading fits
   (for example AA starting to price a long-context band, E157, which would make it a tariff change, not a data fault).
2. Does any existing rule (O12, O29, O157, E20, E160, E170, E183, E184, E185) already decide this without the owner,
   or contradict one of the options? Quote the ledger lines (research/2026-10-19-methodology-codesign/ledger.md,
   ledger-brief.md, AGENTS.md).
3. Which option do you recommend, and what are its risks (ranking distortion for the clipped rows, anchor drift,
   precedent)? Is there a better option the list misses?
4. If 1 or 2: the smallest correct implementation (functions, tests that must fail first, ledger/AGENTS text) and
   whether it needs a re-freeze or only a pinned regen at the stamped instant (no AA or board re-read).

Reply as a report of at most 600 words to e4c-advisor/report.md beside the lane (not in the repo).
