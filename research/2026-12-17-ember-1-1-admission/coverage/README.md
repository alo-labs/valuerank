# Cohort coverage and missing-leaf searches (E2b, 2026-12-17)

For the new 38-configuration cohort (`../aa/cohort.json` from E1: 16 frontier, 13 near, 9 retained; sha256
in `coverage-2026-12-17.json`), every configuration is mapped to its row on every board the E2a capture read,
every missing leaf per ranking is listed, and the O36/O38 exhaustive search is logged for each gap, so
`valuerank/value_v3.py` `check_leaf_searches` passes at a cutoff on or before 2026-12-22 (searchedOn
2026-12-17, within 7 days of any such cutoff; verified by replay in `verify_coverage.py`).

## Files

| File | What |
|---|---|
| `coverage-2026-12-17.json` | Per-configuration × leaf cells for the six boards read in E2a (Bug Hunt, VulcanBench Frontier v4, LiveBench 2.0 20261106, AI Coding Daily, Argo-Bench, tbench.ai rendered 4.1), the eight AA leaves, and the per-ranking membership. Schema follows `research/2026-12-03-recapture/third-party/coverage-2026-12-03.json`, extended with the two O230/O231 boards. |
| `leaf-searches.json` | `{"searches": [...]}` in `data/leaf_evidence.json`'s supplements shape: 71 entries (one per incomplete (configuration, leaf) of this cohort), each with sources (the board itself, the model's own AA page, the open-web record) and an I28 `openWeb` step (queries + resolved candidates). |
| `ranking-membership.md` | Per ranking, which configurations are ranked (full leaf set) and which are listed with which leaves missing. Muse Ember 1.1: **ranked in ValueRank and Frontier Leaders; listed in AI Coding Daily (missing Argo-Bench)**. |
| `i28-websearch-log.md` | The per-query run log of that WebSearch run (Q1–Q90), with the reading of every result group. |
| `open-web-search.md` | The I28 record named in every search: the WebSearch run by the Mac session (standard mode, 2026-12-17), the recorded queries, and the candidate resolutions (all `reject`; no registry addition proposed). |
| `build_coverage.py` | The build. `python3 -I research/2026-12-17-ember-1-1-admission/coverage/build_coverage.py` rewrites the two JSON outputs and prints counts. |
| `apply_leaf_evidence.py` | E4's applicator: merges `leaf-searches.json` into `data/leaf_evidence.json` (keyed by (modelId, leaf), idempotent). Proven in a scratch copy (20 added, 51 replaced, second run a byte-identical no-op) and discarded; never run against the real `data/` here. |
| `verify_coverage.py` | Light targeted checks (see below). |

## Matching rules (as before)

Exact model version **and** exact effort only (O36); nothing transferred across efforts or versions. Harness
rules unchanged: Bug Hunt largest-sample mean over every harness (E206; no cohort tie arises), AI Coding
Daily single-row selection by the Bug Hunt harness then latest date (E268; no cohort configuration has two
exact rows this capture). AA's "(…, Default Fallback)" qualifier is serving metadata, not a second
configuration (E214); AA plots no configuration with no effort among the cohort except Tencent Hy4 Flash,
whose AA page effort is `high` (its `aaVariant`). Terminal-Bench is AA's own run (O37) — tbench.ai is reported
as the gap-fill reference and no gap fill is needed (AA carries `terminalBench41` for all 38).

## Boards and decisions recorded

- **LiveBench 2.0:** release **20261106** (O211 pin; PLAN.md: stay for this release). The release was edited
  in place on **2026-12-16** — five models added (`muse-ember-1.1`, `gpt-6.3-astra`,
  `deepseek-v4.1-flash-1214`, `minimax-m4`, `qwen4-35b-a3b`), no row removed or edited — and those additions
  count: Muse Ember 1.1 (max, 69.88) and GPT-6.3 Astra (max, 85.03) are exact. The newer 20261216 release is
  not taken. Claude Fable 5.2 (max) keeps the O227 site note (84.2).
- **VulcanBench Frontier v4 (archived):** headline `combined_33` over judged tasks (E364); five cohort rows
  judged on <23 tasks are flagged (Haiku 5.5 (medium, xhigh), Gemini 4 Neon (xhigh), GPT-6 Luna (xhigh),
  Muse Ember 1.1 (max) n=22), with `combinedTimeoutsZero` recorded where the board publishes it.
- **Bug Hunt:** HEAD `436b2f3` (2026-12-14), 254 runs; no row dated on/after 2026-12-17 (O69 clear on this
  capture). O170 scale at this board: 64.7 (GPT-6.3 Astra max) + 92.3 (DeepSeek V4.1 Flash 1214 max) = 157.0.
- **AI Coding Daily:** the board reran 2026-12-06 with new maxima (Laravel 10, React-TS 10, Bug Finding 20,
  Python 20, Improve-Speed 20, Edge 20). Both leaf computations are reported per cell: the new-weights leaf
  (Laravel+React-TS+Python+Improve-Speed+Edge = 80 points, scaled to 0–100; the cell `value`) and the O228
  90-point mix reconstructed at its own weights (2·Laravel + 2·React-TS + Python + Edge + Speed/2, max 90).
  **E4 applies the owner's choice** (PLAN.md recommends following the board) and amends `quality.AICD_POINTS`
  / the swe_tracks unit; this folder decides nothing.
- **Argo-Bench v1.4.3:** low–extra-high only; no max rung exists, so every max/persistent configuration
  misses this leaf (O231).
- **tbench.ai:** the **rendered** reads (`tbench-scrape-2026-12-17.json` 4.1, 60 rows; `tbench-v40-scrape-…`
  4.0, 44 rows, distinct board with no Muse Ember 1.1 row) supersede `rows-v41.json`/`rows-v40.json`
  (orchestrator note; see `third-party/tbench/capture.json`). Matching is against the rendered rows only.
  Muse Ember 1.1 appears at xhigh (47.3 rendered / 47.27 payload) — not the max configuration, not matched.

## Counts

| Board | exact | plausible | absent |
|---|---|---|---|
| Bug Hunt | 34 | 0 | 4 |
| VulcanBench v4 | 29 | 0 | 9 |
| LiveBench 20261106 | 9 (+1 site note) | 0 | 29 |
| AI Coding Daily | 20 | 0 | 18 |
| Argo-Bench | 26 | 0 | 12 |
| tbench.ai 4.1 rendered | 9 | 0 | 29 |
| AA leaves (8) | 38/38 each | — | 0 |

Membership: ValueRank ranking 29 ranked / 9 listed; Frontier Leaders 8 / 30; AI Coding Daily 14 / 24.
Leaf searches: 71 entries (bugHunt 4, vulcanBench 9, livebench2Overall 28, aiCodingDaily 18, argoBench 12),
all searchedOn 2026-12-17. Applying them (E4, scratch-proven): 20 added, 51 replaced against the current
`data/leaf_evidence.json` (168 → 188 searches); the sourceRegistry is unchanged.

## Checks

```
python3 -I research/2026-12-17-ember-1-1-admission/coverage/build_coverage.py
python3 -I research/2026-12-17-ember-1-1-admission/coverage/verify_coverage.py
```

`verify_coverage.py` replays `check_leaf_searches` at release days 2026-12-17…2026-12-22 with the frontier
set = all 38 ids (the strictest I28 reading, covering retained rows too). Light checks only; no full suite
was run on this Mac.

## Open issues for E4 / the owner

1. **AI Coding Daily leaf definition** (owner choice): new-weights 80-scaled vs O228 90-point mix. Both are
   in every cell; E4 must pick before amending `quality.AICD_POINTS` and the track records. (Ranked sets are
   identical under either — exactness does not depend on the arithmetic.)
2. **I28 open-web step — closed 2026-12-17.** E2b's executor had no WebSearch tool (its DuckDuckGo / Bing /
   Brave attempts yielded nothing). The Mac session then ran all 90 recorded queries with WebSearch (standard
   mode, 05:13:34Z–05:24Z) and resolved every result (1,816 candidates, all `reject`, none an exact-configuration
   value; see `open-web-search.md` and `i28-websearch-log.md`). Nothing remains open on this step.
3. **`gpt-6.3-astra-persistent`** has no independent-board row at any effort on any board (its AA leaves are
   complete). It is listed in all three rankings with five logged searches; no owner decision is proposed
   here — it simply has no exact rows to rank on.
4. **Tencent Hy4 Flash** likewise has only its AI Coding Daily row; listed everywhere (Bug Hunt, VulcanBench,
   LiveBench, Argo missing). Its tbench "(none)" row is not an exact match (AA effort high).
5. E4 must still re-check O60/O69 against the release cutoff instant, pin Bug Hunt at `436b2f3` (or newer,
   re-verified), and record the LiveBench 20261106 in-place edit (2026-12-16) in the release record.
