# E4b: third-party captures, leaf evidence, AICD weights and price review applied

Inputs: E2a raw board captures (`../third-party/`), the built-in-browser tbench.ai rendered reads
(`../third-party/tbench/tbench-scrape-2026-12-17.json`), E2b coverage and leaf searches
(`../coverage/`), the 38-row cohort (`../aa/cohort.json`, applied by E4a). No release build, no
version bump, no anchors: `data/scores.json` is untouched.

| File | What |
|---|---|
| `build_third_party.py` | The apply script: `data/bug_hunt.json` + `data/bug_hunt_scoreboard.json` (Bug Hunt pinned at `436b2f3`; live rows only, so the O170 scale recomputes from the board: max planted 64.7 + max unplanted 92.3 = 157.0), `data/swe_tracks.json` (LiveBench 2.0 Overall release **20261106** as re-read 2026-12-17 with the 2026-12-16 in-place edit recorded, incl. the O227 Fable site note; VulcanBench v4 headline with E364 `flagNlt23` on the five judged-on-<23 rows; Argo-Bench v1.4.3; AI Coding Daily at the new weights), and the legacy `data/livebench.json` extended to the 38-row cohort (matched 0, as on 2026-12-03). Run: `PYTHONPATH=. python3 research/2026-12-17-ember-1-1-admission/e4b/build_third_party.py` |
| `prices/` | Provider list-price archive with SHA-256 (`manifest.json`), the review (`price-review-2026-12-17.md`) and its summary (`README.md`): no superseded or promotional tariff in force, so `data/price_records.json` gains no record and its `observedAt` moves to 2026-12-17. |
| `../coverage/apply_leaf_evidence.py` (run, not copied) | Merged E2b's 71 searches into `data/leaf_evidence.json` (20 added, 51 replaced; second run a byte-identical no-op). `check_leaf_searches` passes at 2026-12-17 for every incomplete configuration (proven in the scratch build). |

## AI Coding Daily leaf (O2XX-AICD placeholder)

Owner decision 2026-12-17 05:15Z ("Follow the board's new weights"): Laravel 10 + React-TS 10 +
Python 20 + Improve-Speed 20 + Edge 20 = **80 points**, scaled to 0-100; Bug Finding and the
consistency penalty stay out; a row without Improve-Speed loses the leaf (as O228). Code:
`valuerank/quality.py` (`AICD_POINTS = 80`, domain "points of 80"), `valuerank/value_v3.py`
(`TRACK_UNITS`, narrow noise `AICD_NARROW_TASKS = 80`, sampling assumption text),
`valuerank/emit_docs.py` / `valuerank/site/viewmodel.py` / `valuerank/draft_figures.py` (the
90-point labels), and `aicd_points` in `build_third_party.py`. E4c replaces the `O2XX-AICD`
placeholder token with the release's O-number and re-freezes anchors.

## TB4

`data/tb4.json` rebuilt with `valuerank.build_tb4` from the rendered scrape
(`data/tb4-scrape.json`, gitignored, copied from `../third-party/tbench/tbench-scrape-2026-12-17.json`):
60 rows, 9 exact cohort rows (incl. GPT-6.3 Astra (max); Muse Ember 1.1 appears only at xhigh and
Tencent's "(none)" row gets no alias, as E4a recorded).

## Scratch proof (discarded)

`VALUERANK_NOW=2026-12-17T08:00:00Z python3 -m valuerank.build_scores` in a scratch copy fails
first on plan gates only — E213 report window (ends 2026-12-03), O71 all-provider search omits
Tencent, O71 coverage cells (GPT-6.3 Astra × ChatGPT ×4, Muse Ember 1.1 × Muse Code ×4) — all
E3/E4c-owned. With scratch-only bypasses for those, the build exits 0 with membership exactly as
E2b computed (ValueRank 29 ranked incl. Muse Ember 1.1 (max); Frontier Leaders 8 incl. it; AI
Coding Daily 14, Muse Ember 1.1 listed missing Argo-Bench) and holds only on the clip gate E20
(anchors), the valuation-basis gate E170 (13 unverified rows; Fable 5.2 unchanged from v3.11.0)
and stale scenarios E72 — E4c's re-freeze/regen. One real defect was found and fixed test-first:
the E206 scoreboard alias guard claimed "Muse Ember 1.1" rows for the bare "Muse Ember" roster
(`valuerank/build_scores.py`, `family_names` threading).

## Checks (light, this Mac)

Touched-module tests only; see the run's TDD log. `tests/test_value_v3.py` passes (143);
`tests/test_build_scores.py` world tests fail on the E3-owned Tencent O71 gate (23 failed / 6
errors, all the same pre-existing gate since E4a), not on E4b data.
