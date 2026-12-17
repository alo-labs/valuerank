# E366 phase B TDD log (re-freeze a14, regen, text)

Runner: /tmp/e4dvenv313/bin/python (Python 3.13.12, pytest 9.2.0) for light targeted runs on this Mac; build steps with /usr/bin/python3 / python3 as in e4c/regen.sh. No heavy suites.

## Baseline (red) — committed a14 before Phase B

- Command: inspect `data/scores.json`; `releaseHold` = `{"hold": true, "heldRankings": ["common", "aicd"]}`.
- Anchors (held a14): ValueRank/common API low 25.106210743291996 (refs exclude the 11 banded rows), plan low 2.2991035479205126; AI Coding Daily API low 87.45556420558741; Frontier Leaders (max) API low 37.56966200288486.
- Test-style red: a new acceptance check `test_release_hold_clears_after_the_banded_refreeze` (below) fails against the committed scores because hold is true. Written first, run before the re-freeze.

## Steps

1. TDD red: add acceptance tests to `tests/test_e4c_release.py` (hold false, banded rows anchor-eligible, Fable 5.2 still unverified) — run, record red excerpt.
2. Pinned re-freeze in place: `VALUERANK_NOW=2026-12-17T08:32:22Z PYTHONPATH=. python3 research/2026-12-17-ember-1-1-admission/e4c/refreeze.py` (a14 was never published; a13 stays in e4c/previous-anchors/).
3. Dual runs a13 -> a14 per ranking (e4c/regen.sh header commands), then `bash research/2026-12-17-ember-1-1-admission/e4c/regen.sh`.
4. Green: re-run the acceptance tests + touched modules only; update stale literals they expose (emit-docs flags, site golden bar/withheld).
5. Text: ledger E366 + O236/re-capture amendments, price-review correction, AGENTS.md v3.13.0 paragraph, release.py record (changelog RELEASE_NOTES + ranking history via regen), r248 draft + changes-r248.md.


## Red 1 — intended reason (before the re-freeze)

Command: `/tmp/e4dvenv313/bin/python -m pytest tests/test_e4c_release.py::test_release_hold_clears_after_the_banded_refreeze tests/test_e4c_release.py::test_banded_rows_are_anchor_references_and_fable_52_is_not -q`

Result: 2 FAILED for the intended reason.

Red excerpt:

```
E       AssertionError: assert {'hold': True...mon', 'aicd']} == {'hold': Fal...Rankings': []}
E       AssertionError: gpt-6-luna-low
E       assert 'gpt-6-luna-low' in {'claude-opus-5-5', 'gemini-4-neon', ...}
FAILED tests/test_e4c_release.py::test_release_hold_clears_after_the_banded_refreeze
FAILED tests/test_e4c_release.py::test_banded_rows_are_anchor_references_and_fable_52_is_not
```

That is the E20 hold itself: the committed a14 excludes the banded rows from the anchor panels, so the cheap rows clip beyond the factor-2 limit.


## Build note (intermediate)

- First refreeze attempt with the system Python 3.9 failed at `math.exp2` (E4d's libm determinism fix needs 3.13); the frozen files were already written by then, so no state was lost. Re-ran pinned in `/tmp/e4dvenv313` (3.13.12): success, `observedAt` stays 2026-12-17T08:32:22Z.
- After the refreeze alone, `gates.clip` passed on all three rankings but `gates.hold` was still true from stale scenarios ("scenario outputs stale; release held"). The dual runs (a13 -> a14 per ranking; the no-track form needs `--track max`) + `e4c/regen.sh` (scenarios, scores, reconciliation, docs, OG, draft render+check = CHECK_OK) cleared it: `releaseHold.hold` false, scenarios current.

## Green 1 — acceptance tests

Command: `/tmp/e4dvenv313/bin/python -m pytest tests/test_e4c_release.py tests/test_e366_banded_valuation.py -q` → all passed (27).

One correction during green: Haiku 5.5 (xhigh) is not in the 38-row cohort (its rows are base/low/medium), so the banded-reference assertion covers the nine ranked banded rows; Muse Ember (base/xhigh) are listed (O36) in every ranking.

New low/high anchors (a14 in place; lows fell where banded rows entered the panel, highs unchanged):

| Ranking | Basis | Held a14 low -> new low | High (unchanged) | Refs |
|---|---|---|---|---|
| ValueRank (common) | API | 25.106210743291996 -> 4.428474160881127 | 14096.742207100357 | 17 -> 26 |
| ValueRank (common) | Plan | 2.2991035479205126 (unchanged) | 323.58924158581317 | 10 -> 12 (Sol rows join) |
| Frontier Leaders (max) | API | 37.56966200288486 (unchanged) | 22219.631747467836 | 5 -> 6 (GPT-6.1 Sol joins) |
| Frontier Leaders (max) | Plan | 3.4404452383594197 (unchanged) | 500.2539978762006 | 4 -> 5 |
| AI Coding Daily | API | 87.45556420558741 -> 19.644475261417366 | 5458.730576267132 | 10 -> 14 |
| AI Coding Daily | Plan | 9.256015886009672 (unchanged) | 195.44013366637157 | 5 (unchanged) |

## Red 2 — stale literals the refreeze exposes (expected, to fix next)

Commands (touched modules only):
- `/tmp/e4dvenv313/bin/python -m pytest tests/test_emit_docs_main.py -q`
- `/tmp/e4dvenv313/bin/python -m pytest tests/test_site_viewmodel_golden.py -q`

Expected reds: README flag literals that read "valuation basis unverified" for GPT-6.1 Sol (max) / Haiku 5.5 (medium), and the site golden bar/withheld literals (bar level + GPT-6.1 Sol withheld label). Fix each to the new committed values with an E366 comment.


## Red 2 (actual) and Green 2 — stale literals

Command: `/tmp/e4dvenv313/bin/python -m pytest tests/test_emit_docs_main.py tests/test_site_viewmodel_golden.py -q`

Red excerpt (4 failures, all downstream of the refreeze):

```
E       AssertionError: assert 'route possibly superseded, fault window' == 'valuation basis unverified, route possibly superseded, fault window'
E       KeyError: 'withheld'   (GPT-6.1 Sol intervals.api now {"definite": "disproved", "possible": "disproved"})
E       AssertionError: assert 'Muse Ember 1.1 leads the API ranking at 56.6; ...' == '... at 61.4; ...'
E       AssertionError: assert 'value is a 25% cost score ... -37% of API ...' in readme  (was -34%)
```

Fixes (test literals only, each with an E366 comment; no gate state edited):
- `test_emit_docs_main.py`: Sol (max) flag -> "route possibly superseded, fault window"; Haiku 5.5 (medium) AI Coding Daily flag -> "—"; definite-frontier sentence gains "GPT-6 Luna (low), GPT-6 Luna (medium)"; API variance allocation -34% -> -37%; headline API value 61.4 -> 56.6.
- `test_site_viewmodel_golden.py`: Sol withheld label -> disproved verdict; index headline 61.4 -> 56.6.

Green excerpt: `.............................................................. [100%]` (both modules pass).
`tests/conftest.py` needed no change: its pinned clock is already the cutoff instant, and no a14 anchor literal lives there.


## Green 3 — text step

- Applied: ledger E366 + amended re-capture bullets; price-review correction; AGENTS.md v3.13.0 paragraph;
  changelog RELEASE_NOTES (v3.13.0); r248 src clause + valuation "Today" sentence + E157 pointer, re-rendered
  (`draft_figures render` + `check` OK); `changes-r248.md` NEW/was updated and appended.
- Regenerated pinned: `python3 -m valuerank.site.changelog`, `npm run build:docs` (exit 0). Site/docs churn is
  the regen surface (97 files), not hand edits.


## Final targeted green

Command: `/tmp/e4dvenv313/bin/python -m pytest tests/test_e4c_release.py tests/test_e366_banded_valuation.py tests/test_emit_docs_main.py tests/test_site_viewmodel_golden.py -q` → all passed.
`python3 -m valuerank.draft_figures check` → OK. `data/scores.json` releaseHold = {"hold": false, "heldRankings": []}, observedAt unchanged.
- `tests/test_build_scores.py::test_ranked_order_and_exclusions` (holds the releaseHold consistency assertion) → passed.
