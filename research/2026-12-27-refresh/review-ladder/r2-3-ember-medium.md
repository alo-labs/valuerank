# Rung 3 (ember-medium), round 2 — release-candidate review

HEAD reviewed: `3898f5fb`. Read first: PLAN.md (WBS/acceptance), AGENTS.md, triage-log.md, 7.2b record. Also reviewed `git diff 6de07342..HEAD` (round‑1 fixes F1–F8 + tests). No previously triaged finding is repeated below without new evidence; neither candidate finding repeats a decided item (F1 is a different clause from the accepted F5; F2 is about the F7 fix itself, checked on its merits).

## Findings

**1. Low — `methodology.md:160` (source `data/plan_cost_routes.json:1672`, `claudeApplication`, printed verbatim via `valuerank/emit_docs.py:70`): a departed model is still described in the present tense as current.**
The O235 paragraph says: *"Opus 5.5's other efforts (xhigh, high, medium) are listed on the same routes."* Opus 5.5 left the cohort at this refresh; no Opus 5.5 effort exists in the published data or site:
```
python3 -I -c "…s['models'] ids…"
claude-opus-5-5 False   claude-fable-5-2 present; opus ids present: only claude-opus-5-6{,-high,-low,-medium,-xhigh}
ls site/models/ | grep opus-5-5   → (no pages)
```
The same sentence also carries the present-tense cautions "Haiku 5.5's per-token price is far lower" (Haiku 5.5 likewise departed). This is the same defect class as the accepted round‑1 F5 (Carbon present-tense in `o72Application`), in a different clause that the F5 fix did not touch. (The Opus 5.5 *routes* still exist in the registry — 9 route ids match `opus-5-5` — so the fix is tense/dating, not deletion.)
*Minimal fix:* past-tense/date the clause in `data/plan_cost_routes.json` `claudeApplication`, e.g. "Opus 5.5's other efforts (xhigh, high, medium) were listed on the same routes until Opus 5.5 left the cohort (v3.14.0)", with a red-first ban on the present-tense literal in `tests/test_emit_docs_main.py` beside the F5 assertion; regenerate `methodology.md` and site pages.

**2. Low — `tests/e2e/site.test.mjs:308,325`: the F7 test's title promises "every model link," but its regex matches only path-form hrefs, so absolute-URL model links escape it.**
```js
test('every model link on every generated page resolves to a generated model page', async () => {
  …
  for (const match of html.matchAll(/href="\/models\/([^"/]+)\/"/g)) {
```
An anchor of the form `href="https://valuerank.alolabs.dev/models/<slug>/"` (the form the generated README uses for model links) would not match. New evidence on the F7 fix (0a4c0063), not a repeat of F7: today there are **0** such anchors in `site/` (`grep -r '<a href="https://valuerank.alolabs.dev/models/' site` → 0), so no live broken link exists — the gap is in the guard the fix added, whose whole purpose is to catch exactly this if a template changes.
*Minimal fix:* widen the match to `href="(?:https://[^"/]+)?/models/([^"/]+)/"` (or assert the absolute form's count is 0), keeping the filesystem walk over every `index.html`.

## Checked and found fine

- **Round‑1 fixes landed (re-verified, `git diff 6de07342..HEAD`):** F1 — `positioning.aa_dependence_note` now derives the count (`8 of … 10 quality leaves`, common track leaves checked: 8 `aa`-sourced of 10); F2 — methodology cites each frozen file on one line with its own version (`v3_frozen.json` → `…-a15`, `_common` → `…-a15-common`, `_aicd` → `…-a15-aicd`; cross-checked against the files); F3 — `_freeze_applies_o94` (`value_v3.py:1848`) returns the explicit `freezing` record when present, suffix only otherwise (tests at `test_clip_gate_valuation_outside.py` F3 block pass); F4/F5 — published text now reads "a staged search (three O71 stages, four from O222, 2026-12-02)" at all three sites and Carbon in past tense "until it left the cohort (O230)"; F6 — `LEAF_NOTES["aiCodingDaily"]` states 80 points/O236, no "max 90"/"overlaps Bug Hunt"; F7 — e2e test now walks every `index.html` (subject to Finding 2); F8 — `score()` joins every firing basis (`value_v3.py:3341,3361`; data detail names api **and** plan on common/max).
- **E380 on its merits (owner decision still pending; not counted as a finding):** the implementation matches its stated `gateRule` — `valuation_outside_reason` excludes only E170 outcomes 3/4 and (from a freezing freeze) O94 rows; verified against the data that no `valuationOutsideGate` configuration (`claude-fable-5-2{,-high,-xhigh}`) appears in any a15 `referenceIds` (api or plan, all three tracks), rows stay ranked with clipped figures, `currentTariffCostUsd` is null for these outcome‑4 rows, and `releaseHold.hold` is false everywhere. It is load-bearing (see open questions), but I found no internal inconsistency.
- **Data consistency:** stamp `2026-12-28T00:10:50Z` everywhere (`scores.json`, `ranking_summary.json`, anchor files `frozenAt 2026-12-28`, `freezing: true`); ranked rows common 20 / max 5 / aicd 10 each carry **every** leaf of their track (0 missing across all 35 rows) plus api and plan values; cohort file `research/2026-12-27-refresh/aa/cohort.json` (41 ids, sha256 `ce013b3c…e47002`, matching PLAN 1.2b) equals `scores.json` cohort/`models` exactly; `data/tb4.json` `cohortN 41`; no unresolved `donorRouteId` in `plan_cost_routes.json`.
- **Plan side:** Argon route publishes $15 / 1.5× (no $30 derivation), Kimi K3.1 Pro Go 6.0× at $60, superseded DeepSeek 1017 kept at $100 / `capturedOn 2026-11-11` per E375; E379 routes carry `admittedOn 2026-12-03` on all reports with multiples unchanged (11.72 / 8.19 / 27.93); E371 Claude 5.6 Wokey routes grade `assumption`; E372 Ember clones grade `assumption` at 10.92× off the 11.48× `reports` donor; E378 Go routes exist at 6.0×.
- **Published figures:** README leaders match `scores.json` exactly (Muse Ember 1.1 max plan 57.8 / api 51.5 / quality 48.4; GPT‑6.2 Sol max api 51.7); spot-checked `site/models/muse-ember-1-1/` and `site/models/gpt-6-2-sol/` pages carry the same figures; full walk of `site/**/index.html` finds 0 broken model links in either href form.
- **Tests:** no weakening vs main found beyond data-forced re-pins (pins moved to the v3.14.0 cohort with the strength ledger in `followup-tests-3.md`); `.venv/bin/python -m pytest tests/test_clip_gate_valuation_outside.py tests/test_emit_docs_units.py` → **69 passed**; `tests/test_site_viewmodel_units.py` → **35 passed**; `tests/test_build_scores.py` → **161 passed** (the 7.2b record's 19 failures are resolved — consistent with triage R2‑2 OQ2, not repeated). The 1 failure in the older `followup2-full-py.log` (`test_the_vulcanbench_note…`) passes when run now.

## Open questions

1. **E380 remains owner-pending and load-bearing:** on the common/API basis, `claude-fable-5-2`'s beyond-factor is 2.266 (> the factor‑2 limit), so without E380's population change the clip gate would hold (`beyondFactorLimit` non-empty). This is the owner's call already covered by the merge hold; flagging only so the dependency is explicit.
2. Finding 1's sentence sits inside a decision-history paragraph; if the triager prefers, it can be handled as a dated-history wording fix in the same bundle as any other text corrections before merge.

Nothing else found.

<!-- tool calls: {"ctx_ls": 1, "ctx_read": 8, "bash": 42} -->
