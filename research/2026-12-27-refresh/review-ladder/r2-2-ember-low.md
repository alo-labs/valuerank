## Findings

**None.** No new Critical/High/Medium/Low finding with evidence at HEAD `3898f5fb8970ee74f45fe1c1bf5fef9471365152`. I reviewed `git diff 6de07342..HEAD` (round-1 fixes `0a4c0063`, `33441daa`, test retrofits `9eb07ac8`, `ca6e1818`, and the two review-record commits) against the triage log; every accepted round-1 Low F1–F8 landed as prescribed, with no new defect introduced that I could evidence. Prior triage decisions (including the rejected “three-stage” internal-string question in `valuerank/value_v3.py` error messages, and E380’s owner-pending status) were not repeated.

## Checked and found fine

**Round-1 fixes landed**
- **F1:** `valuerank/positioning.py:93-99` now derives `{aa_leaves} of the ValueRank ranking's {len(leading)} quality leaves` from `q.TRACKS[q.DEFAULT_TRACK]`; running it prints “8 of the ValueRank ranking's 10 quality leaves”, matching `README.md:252` and `methodology.md:151`.
- **F2:** `methodology.md:235-237` lists each frozen file with its own version (`v3_frozen_common.json`→`v3-2026-12-28-a15-common`, `v3_frozen.json`→`v3-2026-12-28-a15`, `v3_frozen_aicd.json`→`v3-2026-12-28-a15-aicd`), exactly the `anchorVersion` values read from the three `data/v3_frozen*.json` files.
- **F3:** `valuerank/value_v3.py:1855-1856` is `if "freezing" in frozen: return frozen["freezing"] is True`; direct checks: `{"freezing":False,"anchorVersion":"…-a15"}`→`False`, `{"freezing":True,"anchorVersion":"…-a14"}`→`True`.
- **F4/F5:** “three-stage” is gone from published text (`grep` over `methodology.md README.md scores.md raw-data.md site/methodology/index.html site/plans/index.html data/scores.json` returns nothing); the staged-search wording appears at `methodology.md:163-164` and in `scores.md` gate rows. Carbon is past tense: “Gemini 4 Carbon had no admitted route and was not ranked on the Plan basis (O224) until it left the cohort (O230)” (`methodology.md:163`, sourced from `data/plan_cost_routes.json` `o72Application`).
- **F6:** `valuerank/site/viewmodel.py` aiCodingDaily note now states “80 points, O236” with sixth column and consistency penalty excluded; `valuerank/quality.py:78` comment updated likewise. No “max 90”/“overlaps Bug Hunt” remains in source or published text.
- **F7:** `tests/e2e/site.test.mjs` now walks every `site/**/index.html` and asserts every `href="/models/<slug>/"` resolves; independently confirmed: 58 pages walked, 0 broken model links, no `site/models/gemini-4-carbon/` directory.
- **F8 / E380 detail:** `valuerank/value_v3.py:3288,3341,3361-3362` collects details from both bases and joins them only when fired. `data/scores.json` manifest (common and max tracks) now names both “on api” and “on plan”; aicd is correctly `vacuous`. The api-only case lost in `0a4c0063`’s fixture change is restored by `ca6e1818` (`test_valuation_outside_review_flag_api_only_names_only_api`), and the both-bases case asserts both names — a strengthening, not a weakening. The F3/F8 code is unchanged in behaviour from its stated rule; E380 itself remains owner-pending per the triage log and is not counted as a finding.

**Data consistency (scope item 2)**
- `data/scores.json`: `version v3.14.0`, `observedAt 2026-12-28T00:10:50Z`, top-level `releaseHold {hold:False, heldRankings:[]}`.
- For all three tracks (common 20 rows, max 5, aicd 10), every ranked row’s `quality.leaves` key set exactly equals that track’s leaf set from `valuerank/quality.py` TRACKS (10/11/12 leaves) — no missing or extra leaf (`bad []` for each track).
- Evidence-bundle hash in `data/scores.json` (`c2010165…`) matches `README.md:262` and `raw-data.md:1145`; the `planRoutes` artifact SHA-256 (`a9d8a208…`) matches the recomputed hash of `data/plan_cost_routes.json`, consistent with the F5 regeneration.
- README headline figures match the data: Muse Ember 1.1 (max) Plan 57.8 / API 51.5 / quality 48.4, plan rank 1; GPT-6.2 Sol (max) API 51.7, rank 1 (README lines 19, 23, 29 vs. computed row values).

**Tests (scope item 4)**
- Ran the brief’s permitted targeted files: `tests/test_clip_gate_valuation_outside.py` + `tests/test_emit_docs_main.py` → **49 passed**.
- Also ran `tests/test_build_scores.py` (the file the 7.2b record left with 19 fixture-drift failures): **161 passed** at this HEAD, so that record’s open item no longer reproduces (see open questions).
- No test in the round-1 fix diffs was weakened: F2’s new test pins file-link and version on one line with the closing backtick (rejecting a swapped `-common` pairing); F1’s assertion derives counts from TRACKS; F7’s e2e test is strictly broader than the sampled-PAGES version it replaced.

**Published text / site spot-checks (scope item 3)**
- `methodology.md:235-237` frozen-file citations correct (above); no stale “9 quality leaves”, “three-stage”, or present-tense Carbon claim. Spot-checked model pages exist for all current cohort slugs and none for departed ones; the full link-resolution walk found no dangling model links.

## Open questions

1. **E380 owner decision** — unchanged from the triage log: the valuation-outside population rule (commits `8b54a533`, `d5178b1b`, plus F3/F8 fix `33441daa`) is reviewed here on its merits (logic behaves as stated) but remains owner-pending; the merge hold covers it. Not a finding, per instructions.
2. **7.2b record vs. current tree:** `research/2026-12-27-refresh/release/real-7.2b/record.md` records 19 failures in `tests/test_build_scores.py`; at HEAD that file passes 161/161. If the record is meant to describe the release candidate as-is, its “open question (1)” appears already resolved by later commits — worth a one-line correction in the record, but no code defect.
3. The working tree was dirty at review time (modified `triage-log.md`, `subagent-model-scores.csv`, untracked round-2 rung-1 files) — not created by this read-only review; HEAD matched the launch value `3898f5fb`.

<!-- tool calls: {"ctx_read": 6, "bash": 16} -->
