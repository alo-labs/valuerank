# E4f report: folding the O209 review of r248 / v3.13.0

Executor lane E4f (Ember 1.1 Max, Pi --freehand) on `claude/project-thread-kdy18n`. Review:
`research/2026-12-17-ember-1-1-admission/o209/REVIEW-r248.md` (Fable 5.2 Medium, at 595ada17).
No AA, board or web reads; no anchor re-freeze. All regeneration pinned to
2026-12-17T08:32:22Z via `research/2026-12-17-ember-1-1-admission/e4c/regen.sh`.
TDD log: `TDD-LOG.md` beside this report (M2/M3 red/green excerpts).

Every finding was first verified against the committed files in this clone. All are
confirmed as raised, with two scoped notes below (M4 :179 comparison base, and the
:63 E253 present-tense version strings left as placeholders). Numbers below come
from the committed data files named in each item.

## High

### H1 — perplexity copies regenerated (fixed)
`perplexity/draft-r248.md` and `perplexity/changes-r248.md` were stale first-freeze
extracts. Regenerated with `perplexity/tools/review_copy.py` and `changed_text.py`
(no hand edits): review copy from the re-rendered `draft-r248.md`; changed-text
extract against a review copy of `draft-r247.md` generated to /tmp with the same
tool (no tracked `perplexity/draft-r247.md` exists), title "owner decisions O234 to
O236 and the 2026-12-17 re-capture" — 42 paragraphs, 103,341 characters. Verified
NEW sides now carry the review's corrected figures: 1 of 13 (was 0 of 13), -63%
(was -62%), clipped list without Muse Ember 1.1 (max) / Tencent Hy4 Flash,
"6 and 14", 3.08 (4.11), 3.64 to 2.82 / 1 of 13, and the draft:88 changed sentence.

### H2 — Frontier Leaders labels (fixed)
Verified in `data/scores.json` `v3Tracks.max`: workload cross-check `status`
"defined", n 8, `minRows` 8, τ_b 1.0; `labelGate` null; all three bar statuses
"certified". Reworded both sentences in `draft-r248.src.md:117`: the today sentence
now reads "defined on 8 configurations (at E41's eight-configuration floor since
Muse Ember 1.1 joined at the 2026-12-17 re-capture, so the statistic is defined
and Frontier Leaders' interval labels are issued again, O187)", and the gate
sentence now reads the like-for-like τ_b (1.00, via the
`attemptCheck.tau` placeholder) at the floor with labels issued again, recording
the O230 withholding and the O227–O230 interval. Recorded "Frontier Leaders'
interval labels are issued again (O187)" in the changelog note
(`valuerank/site/changelog.py` v3.13.0 entry), the ledger E366 entry, and r248's
history line in the draft.

## Medium

### M1 — dual-run counts (fixed)
`ledger.md` re-capture entry now reads 20 of 29 / all 8 / 0 of 14. Counted from
`data/v3_dual_run_common.json` (29 rows), `data/v3_dual_run.json` (8) and
`data/v3_dual_run_aicd.json` (14): rows whose rank differs previous-vs-current on
either basis (api or plan). The old 27/29, all 8, 11/14 were first-freeze numbers.

### M2 — O234 route note (fixed at source, TDD)
`data/plan_cost_routes.json` route `muse-code-power-muse-ember-1-1-owner-reading`
now carries the amended wording: dated on the v3.13.0 cutoff day, moved no ranking
while outside the cohort, and since the 2026-12-17 admission prices Muse Ember
1.1 (max)'s Plan rows in ValueRank and Frontier Leaders. The note was hand-written
at fa25d947 and `apply_plan_registry.py` never rewrote it, so the rewrite now lives
in `e4c/apply_plan_registry.py` (idempotent, keyed on the stale sentence) and the
script was re-run. Red/green: `tests/test_o209_r248_fixes.py::test_m2_o234_route_note_amended`.

### M3 — O236 leftovers (fixed, TDD for the code half)
`valuerank/emit_docs.py:60` now "z = 100 × points / 80 (O236)" (was /90), so
`methodology.md:143` prints "points of 80 | z = 100 × points / 80 (O236)".
Draft :28 now states the 90-point leaf held until O236 replaced it with the
board's 80 points; draft :79 now says the bug-finding column is 20 points since
the board's 2026-12-06 re-weighting (O236); the :91 heading is annotated
"(the leaf is 80 points since O236)". Red/green:
`tests/test_o209_r248_fixes.py::test_m3_aicd_formula_divides_by_80`.

### M4 — history frozen as literals (fixed; one scoped note)
Frozen in `draft-r248.src.md`:
- :95 O223 paragraph: cutoff `2026-12-03T06:46:36Z`, chart `2026-12-03T02:59:02Z`,
  anchors `v3-2026-12-03-a10`/`-a10-aicd` (were live a14), and the subset-pooled
  multiples as the O223 literal (route 27.93×, cell 26.85× over 3 reports, from
  the r243 rendering). The explicitly present-tense "today its reports support"
  placeholders in the same paragraph stay live, correctly.
- :47: O223 re-freeze anchor version frozen to `v3-2026-12-03-a10`.
- :63: dual-run sentence now names a13 against a14 (`v3-2026-12-17-a14`) as
  literals — the files hold a13→a14, not a9; O132 paragraph frozen to its own
  instants (cutoff 2026-11-01T06:10:00Z, chart 2026-11-01T05:53:05Z, from the
  r236 rendering), not live fig values.
- :61: O219 Plan highs frozen to 997.35 / 391.32 USD (ledger.md:2976), not live a14.
- :88: O221 API references frozen to "5 to 10" (r240 rendering), not live count 6.
- :162: "the second under v5.0.2" → "the third", naming the 2026-12-03 capture
  as the second.
- :179: previous-release figures frozen as a dated literal ("Against v3.9.0
  (2026-12-04), which ranked 7 of 31, the status reads dropped …"), today figures
  stay placeholders.
Scoped note (not changed, with evidence): two present-tense placeholders in :63
were left live deliberately — the E253 version strings ("the version string is
`{{max:anchorVersion}}`", present tense naming today's strings) — freezing them
to a14 would itself go stale next release; they are not history. And :179's
comparison base remains v3.9.0 because that is what the committed
`data/previous_ranking_coverage.json` pins (rule: "the previous release the
build compares against", rolled v3.8.0→v3.9.0 at v3.10.0 prep and not since);
rolling that file to v3.12.0 would change published `rankingCoverage` fields in
scores.json (common previous 29→28, aicd 16→14) and is a data decision beyond
this text freeze — flagged here for the Orchestrator rather than done silently.

### M5 — E366 overclaims (fixed)
(a) Draft :162 now states band tokens publish for the nine ranked GPT-6 Luna /
GPT-6.1 Sol / Claude Haiku 5.5 rows (counted in scores.json v3 rows with
`impliedBandTokens`: gpt-6.1-sol, gpt-6.1-sol-medium, gpt-6-luna low/medium/high/
xhigh, claude-haiku-5-5 low/medium/base = 9), Muse Ember 1.1 ranked but flat
(`impliedBandTokens` null), Muse Ember (1.0) banded rows unranked.
(b) Draft :58 scope corrected to the rows that reconcile banded; the archived
OpenAI map `r`/`standard` (e4e/prices) also lists Long rates for GPT-6.3 Astra,
GPT-6.2 Astra, GPT-6.2 Sol and GPT-6.1 Terra, which reconcile flat in scores.json
— now stated as "AA prices no band demand" for them.
(c) Draft :58 now states that at the OpenAI multipliers any whole-token cost
solves to an integer, so the six OpenAI banded rows are tested by the band
bounds alone.
(d) Ledger E366 entry aligned to the code: `value_v3.py` `valuation_gate`
returns outcome (1) "compatible as captured" with `impliedBandTokens` (line
603ff.), not E170's evidenced-revaluation path; the text now says so.

### M6 — price-record dates (fixed)
The four banded records in `data/price_records.json` (and the e4e evidence view
`banded-price-records.json`) now carry `effectiveFrom: null` plus
`effectiveFromBasis`: 2026-12-17 is the observation day, not a published date
(E141; unknown boundaries stay unknown). OpenAI read 09:38:33Z and Meta
09:39:00Z, both after V=2026-12-17T08:32:22Z; Anthropic from the e4b archive
06:13:39Z. Each basis states in-force-at-V is inferred from AA's
2026-12-17T04:54:47Z category costs reconciling only with the band (Anthropic's
likewise against the e4b archive). The `review` text carries the same statement;
`apply_plan_registry.py` no longer appends the stale E4c suffix (strip-only
guard). Regenerated scores.json shows `effectiveFrom: null` in appliedRecord;
no outcome, anchor or rank changed.

### M7 — "thirteen" → fourteen (fixed)
Ledger E170 entry and price-record review now say fourteen configurations:
eleven banded (Luna 4 + Sol 2 + Haiku 3 + Ember 1.0 2) plus the three Claude
Fable 5.2 configurations that stay unverified. "Ten of the thirteen" → "Ten of
the eleven banded configurations".

### M8 — e4c/README (fixed)
The gates paragraph is rewritten as superseded by E366: no hold remains,
`releaseHold.hold` false on all three rankings, Fable 5.2 alone unverified.
"13 unverified rows" and "(#61.4)" removed; Ember 1.1 now reads API value 56.65
(scores.json v3 `muse-ember-1-1` api value 56.649…, rank 1 both bases).

## Low

- E365 now has its own ledger heading ("E365 (editorial, undated change, first
  seen 2026-12-17)…"), moved out of the O236 bullet list, and its typed record
  date is corrected to the first-seen day 2026-12-17 (was 2026-12-12, the last
  snapshot without the wording) in both `data/plan_cost_routes.json` and its
  source in `apply_plan_registry.py`, with the basis stating the record date is
  the first-seen day, not a change date. Metering-only, so no partition, flag
  or score moves; `evidence.meteringAnnouncements` now reads "Meta at
  2026-12-17" after regen.
- AGENTS.md quality bullet: "now 90 points" → "90 points at O228", and the O236
  sentence now reads "decided instead … (O236, replacing the 90-point leaf, …)",
  so the current-weight statement no longer follows a stale present-tense claim.

## Regeneration and tests

- `e4c/regen.sh` pinned (docs, site, figures): CHECK_OK; then
  `python3 -m valuerank.draft_figures check` clean (no output). Final regen diff:
  methodology formula row, bundle hashes, appliedRecord effectiveFrom null,
  O234 note + E365 date in plans data/site, changelog labels sentence. No
  anchors re-frozen; no rank, score or membership moved.
- Touched-module tests (light, this Mac; full suites are the Orchestrator's):
  e4f TDD file + test_e366_banded_valuation + test_owner_measurement_route +
  test_e4b_aicd (31 passed); test_draft_figures + test_emit_docs_main +
  test_emit_docs_golden (53 passed); test_site_viewmodel_golden +
  test_plan_allowances (42 passed); test_value_v3 (143 passed).

## Files touched

Code: `valuerank/emit_docs.py`, `valuerank/site/changelog.py`,
`research/2026-12-17-ember-1-1-admission/e4c/apply_plan_registry.py`.
Text/data: draft-r248.src.md (+ rendered), ledger.md, AGENTS.md, e4c/README.md,
price_records.json (+ e4e view), plan_cost_routes.json. Regenerated: docs
(README/methodology/raw-data), site (plans, changelog), data/scores.json,
data/figures.json, perplexity draft/changes copies. New: this folder's
REPORT.md, TDD-LOG.md, tests/test_o209_r248_fixes.py.
