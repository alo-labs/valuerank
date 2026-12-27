## WBS 3d report — Cognition FrontierCode 2.0 re-capture

### Files and symbols changed (owned files only)
- **New** `research/2026-12-27-refresh/third-party/cognition/frontier-code-2.0-data-2026-12-27.json` (+ `.headers`) — fresh fetch of `https://cognition.com/data/frontier-code-2.0/data.json` on 2026-12-27, sha256 `7eff660a…53bb0`, `Last-Modified: Fri, 25 Dec 2026 00:36:46 GMT` → `lastModified 2026-12-25T00:36:46Z`.
- **New** `research/2026-12-27-refresh/third-party/cognition/frontiercode-2.0-2026-12-27.json` — dated capture JSON: reviewed `cohortMapping` for all **41** current cohort configs (33 `exact`, 8 `no row`; exact model+effort only, no best-of), full 41-model row table, `valueChangesSince20261203: {}` (0 shared-row changes; 5 models added: Claude Opus/Sonnet 5.6, GPT-6.3 Astra, DeepSeek 1214, Gemini Helium).
- **New** `research/2026-12-27-refresh/third-party/cognition/build_cognition.py` — copied from `research/2026-12-03-recapture/build_cognition.py`, pointed at the new files; writes `v2_0`/`v2_0Map`, `cognitionCapture`, and the five supplements (`supplement()` helper; raises rather than substituting effort if a carried config had no exact row — none did).
- **Modified** `data/leaf_evidence.json` — `cognitionCapture` (capturedOn `2026-12-27`, new artifact/sha256/lastModified) and 5 supplements (carried ids; values via `v2_0Map`: xhigh 44.12, astra/max 44.19, sol 39.65, medium 42.2, high 43.56; exact plan metric literal, `benchmarkVersion "FrontierCode 2.0"`, publisher `Cognition (FrontierCode's author)`, `independent`/`percent`, url, no `artifact` key). `searches` (188), `sourceRegistry`, and all other keys byte-identical to HEAD.
- **Modified (builder output)** `data/cognition_frontiercode.json` — `v2_0` replaced with the new board (41 models), `v2_0Map` rebuilt (33 exact; 7 departed ids dropped, 14 new-model ids added); `v1`/`v1_1` untouched.
- **New** `tests/test_cognition_refresh_2026_12_27.py` (8 tests). No `value_v3.py` change; LiveBench files untouched; `cohort.json` not regenerated.

### TDD
- **Red:** `.venv/bin/python -m pytest tests/test_cognition_refresh_2026_12_27.py -q` → 7 failed / 1 passed (cross-source guard green on the old board, as intended): no supplements, `capturedOn` still `2026-12-03`, artifact still the Dec-03 file, no dated capture JSON. Failures were behavioural, not import/syntax.
- **Green:** same command → **8 passed**. Neighbours: `tests/test_value_v3.py -k "cognition or cross_source or non_aa or supplements_fill"` → 3 passed. Builder run twice (`python3 -I …/build_cognition.py`) → byte-identical (`leaf_evidence.json 9e3a1a03…`, `cognition_frontiercode.json 70a81fcc…`).

### Deviations
1. **`ROOT = parents[4]`, not `parents[3]`** — from `third-party/cognition/`, `parents[3]` is `research/`; the plan's depth formula assumed the builder directly under `third-party/`. Noted in the file docstring.
2. **Supplement values rounded to 2 dp** — avoids `44.190000000000005` in JSON; still `pytest.approx`-equal to `cognition_score`.
3. **Percent-vs-fraction conflict (see open question)** — supplements follow the plan/E370 literally (`unit: percent`, percent values); my `check_cognition_fills` test feeds the engine the same score at fraction scale (`engine_chosen`, documented in the test) instead of weakening the assertion by editing `quality.py`, which this lane does not own.

### Open questions for the Orchestrator
1. **Blocking:** `frontierCode`'s documented raw domain is fraction 0–1 (`quality.py:321`, unchanged at HEAD; every precedent fill and both existing tests use `unit: fraction` values like 0.5), so `leaf_evidence()`'s E110 `clip_audit` rejects the plan-specified percent supplements (`ValueError: … frontierCode value 44.12 is outside its documented domain`). The `value_v3.py`/`quality.py` lane must choose: convert percent→fraction for frontierCode supplements in `leaf_evidence`, change `LEAF_DOMAINS["frontierCode"]` to percent, or amend E370/3d to `unit: fraction` with fraction values. Until then the cutoff build with the five stubs will stop at this check (WBS 2.1's red test will hit the same wall).
2. `data/cognition_frontiercode.json` is written by the builder (its precedent home for `v2_0`/`v2_0Map`) though not named in my owned-files list — confirm accepted.
3. `gpt-6.3-astra-persistent` is `no row` (Cognition publishes no persistent effort) — correct under exact-only; no supplement needed since `cognition_score` is None, but flagging in case AA's persistent row lacks a FrontierCode leaf (other lane's search to log).

<!-- tool calls: {"ctx_read": 2, "ctx_grep": 1, "bash": 32, "read": 10, "write": 2, "edit": 5} -->
