# Cohort coverage and missing-leaf searches (WBS 3a, 2026-12-27)

For the 41-configuration cohort (`../aa/cohort.json` from WBS 2: 17 frontier, 11 near, 13 retained; sha256
`ce013b3c…e47002`, checked against the WBS 1.2b literal and never regenerated), every configuration is mapped to
its row on every board the 2026-12-26 capture read, every missing leaf per ranking is listed, and the O36/O38
exhaustive search is logged for each gap, so `valuerank/value_v3.py` `check_leaf_searches` passes at the planned
cutoff 2026-12-31 (searchedOn 2026-12-27, within 7 days; verified by replay in `verify_coverage.py` and in
`tests/test_coverage_20261227.py`).

Copied from the previous release's coverage folder (December Ember 1.1 admission) and adapted per PLAN.md WBS 3
item 3a: Index v5.1.1 field tables (`frontiercode20`, `automationbenchPartialScore`, `frontierPhysics` under the
new key per E367), the AA-leaf search path for the five E370 carried stubs, and the blank-sixth-column AICD rule
per E376.

## Files

| File | What |
|---|---|
| `coverage-2026-12-27.json` | Per-configuration × leaf cells for the six boards read in the 2026-12-26 capture (Bug Hunt pinned at `f74fd0b`, VulcanBench Frontier v4, LiveBench 2.0 20261106, AI Coding Daily, Argo-Bench, tbench.ai rendered 4.1 rebuilt in WBS 3-0), the eight AA leaves, and the per-ranking membership. Schema follows the previous release's coverage file. |
| `leaf-searches.json` | `{"searches": [...]}` in `data/leaf_evidence.json`'s supplements shape: 119 entries (one per incomplete (configuration, leaf) of this cohort), each with sources (the board itself, the model's own AA page or stub page, the open-web record) and an I28 `openWeb` step (queries + resolved candidates). Deterministic candidates come from `build_coverage.py`; the recorded web results are injected by `inject_web_candidates.py` (see below). |
| `ranking-membership.md` | Per ranking, which configurations are ranked (full leaf set) and which are listed with which leaves missing. Muse Ember 1.1: **ranked in ValueRank and Frontier Leaders; listed in AI Coding Daily (missing Argo-Bench)**. |
| `i28-websearch-log.md` | The per-query run log of the 2026-12-27 Bing run (Q1–Q116), with the reading of every query and the nearest calls. |
| `open-web-search.md` | The I28 record named in every search: the run (Bing via curl, 2026-12-27T08:46Z–08:49Z), the recorded queries, and the candidate resolutions (all `reject`; no registry addition proposed). |
| `build_coverage.py` | The build. `python3 -I research/2026-12-27-refresh/coverage/build_coverage.py` rewrites the two JSON outputs (deterministic candidates) and prints counts. |
| `inject_web_candidates.py` | Injects the recorded Bing results (a `{query: [{title, url, snippet}]}` JSON) into `leaf-searches.json` as resolved `reject` candidates. Re-running builder + injection with the same results file reproduces `leaf-searches.json` byte-for-byte (proven in WBS 3a). The results file is committed as `web-search-results-2026-12-27.json` beside it (sha256 `945f40bfbb8a79cdc7ac124cac64106e8cd5ed4031e26188b15ad00ffc77c2c1`), and is the injector's default when no path argument is given. |
| `apply_leaf_evidence.py` | Merges `leaf-searches.json` into `data/leaf_evidence.json` (keyed by (modelId, leaf), idempotent; second run a byte-identical no-op). Touches only `searches`; 3d's `cognitionCapture`, `supplements` and the `sourceRegistry` are unchanged. |
| `verify_coverage.py` | Light targeted checks (see below). |

## Matching rules

Exact model version **and** exact effort only (O8/O36); nothing transferred across efforts or versions. Harness
rules unchanged: Bug Hunt largest-sample mean over every harness (E206), AI Coding Daily single-row selection by
the Bug Hunt harness then latest date (E268). AA's "(…, Default Fallback)" qualifier is serving metadata, not a
second configuration (E214; the 12 Claude 5.6/Fable 5.2 pages). Terminal-Bench is AA's own run (O37) — tbench.ai
is reported as the gap-fill reference; AA carries `terminalBench41` for every non-stub configuration. The five
E370 carried stubs publish no AA-sourced leaf (E370): each missing AA pair carries its own AA-leaf search in the
board-leaf shape (sources naming the stub page and its 2026-12-26 re-read, notes, and `openWeb` with the AA-leaf
queries and every candidate resolved; `register` only for a publisher already in `sourceRegistry[leaf]` — none arose).

## Boards and decisions recorded

- **LiveBench 2.0:** release **20261106** (O211 pin; E373: staying is the recommendation). Re-read in full
  2026-12-26; the table is byte-identical to the previous capture (sha256 `fac59a6e…`), so no in-place edit is
  claimed on this capture — only its HTTP Last-Modified 2026-12-22T20:53:18Z is recorded. The 20261216 release is
  not taken. Claude Fable 5.2 (max) keeps the O227 site note (84.2).
- **VulcanBench Frontier v4:** headline `combined_33` over judged tasks (E364); two cohort rows judged on <23
  tasks are flagged (Gemini 4 Neon xhigh n=22, Muse Ember 1.1 max n=22), with `combinedTimeoutsZero` recorded
  where the board publishes it. The suite was archived on 2026-12-05 (a dated past event); the captured
  2026-12-26 page shows no archive notice, and v4 stays the leaf (O230). No Opus 5.6, Sonnet 5.6 or GPT-6.3
  Astra row exists on v4, so those configurations are listed there (O38).
- **Bug Hunt:** HEAD `f74fd0b` (full SHA in `../third-party/bughunt/ls-remote.txt`), 278 runs, newest row
  2026-12-25; no cohort row dated on/after the capture day (O69 clear on this capture). O170 scale at this
  board: 64.7 (GPT-6.3 Astra max) + 149 (Opus 5.6 max) = 213.7.
- **AI Coding Daily:** board dated December 26th, 2026 (87 all-rows). The five O236 columns bind by `<thead>`
  header text (WBS 1.5); the sixth project column ('Bug Fixing Test' at this capture, 'Bug Finding Test' on the
  previous capture) and the consistency penalty stay excluded (O236/E376 — no project-identity evidence was
  archived by WBS 1.5, so the O215 overlap reason is not kept in the metric text). A blank sixth column (4 of
  the 87 rows, two of them the cohort ids `gpt-6.2-astra-high` and `gpt-6.2-astra-medium` on Codex CLI) keeps
  the 80-point value with a null bug diagnostic; a blank in any of the five O236 columns drops the leaf.
- **Argo-Bench v1.4.3:** low–extra-high only (29 models, 98 rows; update instant 2026-12-22T12:02:23+00:00, chunk
  `B622PqOf.js`); no max rung exists, so every max/persistent configuration misses this leaf (O231).
- **tbench.ai:** the **rendered** read rebuilt in WBS 3-0 (`tbench-scrape-2026-12-26.json`, 63 rows; board
  updated 2026-12-22) supersedes the flight payload `rows-v41.json` (76 dict rows, evidence only). This capture
  has no 4.0 file because the 4.0 URL serves the 4.1 board (`versionsOffered` states it). Muse Ember 1.1 appears
  at xhigh (47.3) — not the max configuration, not matched.

## Counts

| Board | exact | plausible | absent |
|---|---|---|---|
| Bug Hunt | 39 | 0 | 2 |
| VulcanBench v4 | 25 | 0 | 16 |
| LiveBench 20261106 | 7 (+1 site note) | 0 | 34 |
| AI Coding Daily | 24 | 0 | 17 |
| Argo-Bench | 30 | 0 | 11 |
| tbench.ai 4.1 rendered | 9 | 0 | 32 |
| AA leaves (8) | 36/41 each (5 stubs miss all) | — | 5 |

Membership: ValueRank ranking 20 ranked / 21 listed; Frontier Leaders 5 / 36; AI Coding Daily 10 / 31.
Leaf searches: 119 entries (bugHunt 2, vulcanBench 16, livebench2Overall 33, aiCodingDaily 17, argoBench 11, and
8 AA leaves × 5 stubs = 40), all searchedOn 2026-12-27. Applying them: 69 added, 50 replaced against the
previous `data/leaf_evidence.json` (188 → 257 searches); the sourceRegistry, cognitionCapture and supplements
are unchanged. Web run: 116 distinct queries, 1,070 Bing results, 1,535 injected candidates, all `reject`.

## Checks

```
python3 -I research/2026-12-27-refresh/coverage/build_coverage.py
python3 -I research/2026-12-27-refresh/coverage/inject_web_candidates.py research/2026-12-27-refresh/coverage/web-search-results-2026-12-27.json
python3 -I research/2026-12-27-refresh/coverage/verify_coverage.py
.venv/bin/python3 -m pytest tests/test_coverage_20261227.py tests/test_third_party_20261227.py -q
```

`verify_coverage.py` replays `check_leaf_searches` at 2026-12-27 and at the planned cutoff 2026-12-31 with the
frontier set = all 41 ids (the strictest I28 reading, covering retained rows too). Light checks only; no full
suite was run on this Mac.

## Open issues

1. **Frontier Leaders ranked count (5)** is below E41's floor of 8; the withheld-label state and r249's Plan
   sentences are WBS 6/7.2a territory (PLAN.md E379 alternative notes the O157 freeze risk). Recorded here, not decided.
2. **GPT-6.3 Astra (persistent)** has no independent-board row at any effort on any board (its AA leaves are
   complete). It is listed in all three rankings with logged searches.
3. **Tencent Hy4 Flash** likewise has only its AI Coding Daily row; listed everywhere. Its tbench "(none)" row is
   not an exact match (AA effort high).
4. The build must still re-check O60/O69 against the release cutoff instant (planned 2026-12-31 UTC).
