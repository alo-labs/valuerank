# E4g report: folding the O209 confirmation round of r248 / v3.13.0

Executor lane E4g (Ember 1.1 Max, Pi --freehand, effort max) on `claude/project-thread-kdy18n`.
Findings: `research/2026-12-17-ember-1-1-admission/o209/CONFIRM-r248.md` (Fable 5.2 Medium, at
a3d645ef). Brief: `planning/ember-1-1-admission/E4G-CONFIRM-FIX-BRIEF.md`.
No AA, board or web reads; no anchor re-freeze. All regeneration pinned to
2026-12-17T08:32:22Z via `research/2026-12-17-ember-1-1-admission/e4c/regen.sh`.
TDD log: `/Users/shafqat/projects/valuerank-ember11/e4g/TDD-LOG.md` (outside the repo, per the
run instructions; red/green excerpts there).

Every finding was verified first against the committed files in this clone. All five are
confirmed as raised; none is rebutted. Evidence per item below.

## 1. High — draft:92 O230/O231 paragraph (fixed)

Verified: `draft-r248.md:92` rendered "Today the ValueRank ranking ranks 29 configurations, the
Frontier Leaders ranking 8 and the AI Coding Daily ranking 14. The Frontier Leaders ranking is
below E41's floor again, so its labels are withheld (O187)" from live placeholders in
`draft-r248.src.md:92`, while `data/scores.json` `v3Tracks.max` has `labelGate` null at n = 8
(= minRows, cross-check defined) — the present-tense withholding is false at v3.13.0.

Fix (`draft-r248.src.md:92`, rendered + both perplexity copies regenerated): the counts are
frozen as O230 literals and the claim is past-tense — "At O230 (2026-12-08) the ValueRank
ranking ranked 28 configurations, the Frontier Leaders ranking 7 and the AI Coding Daily
ranking 14. The Frontier Leaders ranking was below E41's floor then, so its labels were
withheld until the 2026-12-17 re-capture (O187)." The 28/7/14 counts are v3.11.0's published
`rankingCoverage` (git `beb34f5d`/`89e4ba74` `data/scores.json`: v3 28/31, max 7/31 with the
O187 `labelGate` withholding text, aicd 14/31). The `(2026-12-08)` date is load-bearing: the
draft lint reads an undated count as a today figure, so the sentence is dated to pass
`draft_figures check` (first check failed on exactly this; see TDD log).

## 2. Medium — previous-release pin rolled to v3.12.0 (fixed, TDD)

Verified: `data/previous_ranking_coverage.json` pinned v3.9.0 (max 7/31, aicd 16/31, common
29/31), so v3.13.0's published `rankingCoverage` compared against v3.9.0. origin/main (= tag
v3.12.0, commit `844a7493306427b871408e7e1deab0b1bc7504e5`, "Publish ValueRank v3.12.0: Claude
plan allowances from Wokey (O235) (#45)") `data/scores.json` publishes max 7/31, aicd 14/31,
common 28/31 — the brief's figures exactly. (origin/main's own pin file still says v3.9.0:
v3.12.0 was itself built against v3.9.0, which is how the pin went stale twice over.)

Fixes:
- `data/previous_ranking_coverage.json` rolled to v3.12.0 from origin/main's committed
  scores.json at `844a7493` (cited in the file's `source`): max 7/31 (share
  0.22580645161290322), aicd 14/31 (0.45161290322580644), common 28/31 (0.9032258064516129);
  `publishDate` 2026-12-17 (v3.12.0's publishDate on origin/main).
- Draft `:179`: the E4f hard-coded literal ("Against v3.9.0 (2026-12-04), which ranked 7 of
  31, the status reads dropped …") replaced by the restored live placeholders
  (`{{max:rankingCoverage.previousRanked|int}}`, `previousCohort`, `previousVersion`,
  `status`), as in r247. Rendered: "Today the max-effort ranking ranks 8 of 38 cohort
  configurations against 7 of 31 at v3.12.0: dropped (the cohort changed from 31 to 38
  configurations, so the shares are of different cohorts)."
- Regenerated (pinned): `scores.json` `rankingCoverage.previous*` on all three rankings now
  reads v3.12.0 (common previous 29→28, aicd 16→14, max 7 unchanged; every status still
  "dropped"), and the O166 coverage-detail lines in README/methodology/scores/raw-data follow.
  No anchor, rank, score or membership moved.
- One ledger line under E366/v3.13.0 records the roll and its source commit.
- TDD (fails first): `tests/test_o209_r248_confirm_fixes.py` derives the previous release from
  `valuerank/site/changelog.py` RELEASE_NOTES ("rank changes against v3.12.0") and asserts the
  pin's version equals it, plus the v3.12.0 counts. Red: `v3.9.0 != v3.12.0` (2 failed);
  green after the roll (2 passed). See TDD-LOG.md.

## 3. Low — draft:63 E253 names all three anchor objects (fixed)

`draft-r248.src.md:63` named `{{max:anchorVersion}}` and `{{aicd:anchorVersion}}` only. Added
`{{common:anchorVersion}}`: the sentence now reads "the max-effort ranking's version string is
`v3-2026-12-17-a14`, the AI Coding Daily ranking's is `v3-2026-12-17-a14-aicd` and the
ValueRank ranking's is `v3-2026-12-17-a14-common`" as rendered.

## 4. Low — price_records review parenthetical (fixed)

In `data/price_records.json` `review`, "(eleven banded configurations plus the three Claude
Fable 5.2 configurations below, which stay unverified)" moved to follow "fourteen", so it now
reads "eleven of the fourteen configurations (eleven banded configurations plus the three
Claude Fable 5.2 configurations below, which stay unverified) whose 2026-12-17 captures no
longer reconciled flat reconcile as captured …" — the Fable rows no longer read as reconciled.

## 5. Low — M5(c) bounds-only caveat (fixed)

The caveat (at 2x/1.5x any whole-token cost solves to an integer, so the six OpenAI banded
rows are tested by the band bounds only) is now in all three places:
- ledger E366: new bullet naming GPT-6 Luna low/medium/high/xhigh and GPT-6.1 Sol
  base/medium, with the Anthropic (5x) / Meta (3x) rows tested by the whole-number solve;
- `data/price_records.json` `review`: same caveat after the Muse Ember 1.1 sentence;
- draft `:58`: "those six OpenAI banded rows" now reads "the six OpenAI banded rows (GPT-6
  Luna low/medium/high/xhigh and GPT-6.1 Sol base/medium)" with the multipliers spelled out,
  so it no longer dangles after the four flat models.

## Regeneration and checks

- `e4c/regen.sh` pinned (sources untouched by this lane's edits — the rolled pin is read by
  `build_scores`/`value_v3` from `data/previous_ranking_coverage.json`): CHECK_OK. Diff audit:
  scores.json `rankingCoverage.previous*` + coverage details + bundle/price hashes; docs carry
  only the O166 lines + hashes.
- Draft re-rendered (`draft_figures render`); both perplexity copies regenerated with
  `perplexity/tools/review_copy.py` + `changed_text.py` (no hand edits): 42 paragraphs,
  103,617 characters. NEW sides verified for all five items; the stale withholding sentence
  survives only as a `was:` (r247) line, which is correct.
- `python3 -m valuerank.draft_figures check` (pinned): exit 0.
- Touched-module tests (light, this Mac; full suites are the Orchestrator's):
  `test_o209_r248_confirm_fixes` (2), `test_o209_r248_fixes` + `test_draft_figures` (25),
  `test_o223_review` + `test_e366_banded_valuation` + `test_value_v3` (175),
  `test_emit_docs_main` + `test_emit_docs_golden` + `test_site_viewmodel_golden` (64).

## Files touched

Data: `data/previous_ranking_coverage.json`, `data/price_records.json`.
Text: `draft-r248.src.md` (+ rendered `draft-r248.md`), `ledger.md` (E366 bullets), both
perplexity copies (`perplexity/draft-r248.md`, `perplexity/changes-r248.md`).
Regenerated: `data/scores.json`, README/methodology/scores/raw-data (O166 lines + hashes only).
New: `tests/test_o209_r248_confirm_fixes.py`, this report. No code in `valuerank/` changed;
publication docs (`site/`, `data/figures.json`) needed no rebuild (the pin roll does not reach
them — verified by regen producing no diff there).
