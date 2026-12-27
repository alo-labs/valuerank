# Verifier Report — WBS 1.1 / 1.2 / 1.2a / 1.3 (W1a pipeline, AA v5.1.1)

## Verdict: **PASS** (3 Low objections, no Critical/High/Medium)

Plan items read verbatim (PLAN.md rev 50, WBS 1.1–1.3 + E367–E369); Executor report, brief, `notes/wbs1-notes.md` and `notes/wbs1-build-scores-pending.md` read; **never trusted self-report** — every claim below was recomputed, grepped, or re-run. Parallel-lane files (`exact_match`, `build_tb4`, `bug_hunt_names`, `fetch_livebench`, `build_scores` cohort hunks, `draft_figures`, `capture-aa-cost-charts.js`) were attributed by diff hunk and excluded. No repo file was modified; `git status` unchanged by verification (HEAD = `303f73b8`).

---

## Evidence by check

### (1) AutomationBench note — PASS
`shasum -a 256 research/2026-12-27-refresh/aa/automationbench-v1.5.md`'s saved page →
`73c8de55c2665510a2737048eaa9933037e7e78d3d8d5e52ec2305189d65116c` (611,954 B), **exactly as recorded**; size matches `content-length: 611954` in the archived headers; headers show `HTTP/2 200`, `x-matched-path: /en/evaluations/automationbench-aa`. Tag-stripped saved HTML contains both quoted sentences **verbatim**: *"reports the mean across tasks. AutomationBench-AA v1.5 runs a private set of 100 tasks…"* and *"now runs 100 private tasks three times each, instead of 657 tasks once"*. Cost is on the same page as *"score vs. average cost per task (USD)" / "Average cost per task in the evaluation"* — per-task cost over the same 100-task run. Score **and** cost cover 100 tasks ⇒ precondition genuinely satisfied. The 404→sitemap-URL deviation is disclosed in the note with headers. Fetch instant 2026-12-27T07:29:34Z is recorded in the note (origin cache date in headers is consistent; instant itself is not independently provable after the fact).

### (2) basket.py — PASS
`git diff HEAD -- valuerank/basket.py`: `automationbench-aa: 657→100`; residual `critpt-v2-hard: 40 → frontierphysics: 54`; weight `critpt-v2-hard: 0.10 → frontierphysics: 0.10`; no `critpt-v2-hard` remains except comments. **Comment claim independently recomputed** over the 36 ok pages in `aa-pages.json` (Σ weightedCostPerTask÷weight×tasks vs published total): **24/36 exact (≤1e-6), 36/36 within 1e-3, worst 8.745e-4** (`claude-opus-5-6-medium`); the 12 non-exact are exactly Opus 5.6×5 + Sonnet 5.6×4 + Fable 5.2×3. Matches the rewritten comment and the plan; no sign claim.

### (3) Field readers — PASS
Grep of all `frontierCode20|frontiercode20|automationBenchPartialScore|automationbenchPartialScore` in `valuerank/` finds readers only in `build_aa_metrics.py` and `value_v3.py`:
- `build_aa_metrics.py:308` `frontiercode20` then fallback `frontierCode20`; `:306` AutomationBench new-field-only. Bare `frontiercode` never read as a page field (only the leaf key `"frontierCode"` and the cost slug `frontiercode-2-0`).
- `value_v3.py:63-81` `frontiercode20` first, `FRONTIERCODE20_FALLBACK_FIELD="frontierCode20"` fallback only when new is `None`; `automationBench→automationbenchPartialScore` only.
- `cost_diagnostics/quality/emit_docs/site/viewmodel` have no direct readers of either old field (leaf-key surfaces only) — confirmed by grep.
New names verified in `aa-pages.json` (36 ok pages): `frontiercode20` 36/36 non-null, `automationbenchPartialScore` 36/36, `frontierphysics` 36/36, cost slug `frontierphysics` 36/36; bare `frontiercode` only 9 non-null and differs (e.g. Luna-low 0.141 vs 2.0's 0.022); old spellings absent.

### (4) v5.1.1 labels / claim gate / provider_claims — PASS
Claim gate now `benchmarkVersion == "Artificial Analysis Intelligence Index v5.1.1"` (`build_aa_metrics.py:366`); output `benchmarkVersion`, coverage note, `capture_aa.py` (docstring/comment/output), `viewmodel.AA_SOURCE` all v5.1.1. `aa_reconciliation.py` check is equality (`:226`); research inventory is v5.1.1, committed pair (data inventory v5.0 = committed metrics v5.0) still matches — explanation in notes is correct.
`grep -rn "v5\.0" valuerank tests` survivors, each judged: `basket.py:42` dated-history sentence ✓; `value_v3.py:250` TB rationale ✓; `draft_figures.py:526` historical lint name (another lane has since **added** v5.1.1 beside it) ✓; `build_scores.py:123,241` other lane, covered by pending note ✓; `tests/test_build_aa_metrics.py:511` intentional stale-claim rejection fixture ✓; `test_emit_docs_main.py:572`, `test_site_viewmodel_golden.py:626` committed-bundle literals until regeneration ✓. Generic "Index v5" O132/O136 comments are not pinned v5.0 labels.
Provider claims independently re-checked: none of the 5 entries has version v5.1.1 (or v5.0); four `eligibleForRanking: false`; DeepSeek entry is eligible-flagged but version `"4.0"`, no `providerVariant`, component `resolutionRate` not a metrics key. Per-entry "no change" table in `wbs1-notes.md` is accurate.

### (5) FrontierPhysics surfaces — PASS (build_scores excepted per brief)
Present on every planned surface: `build_aa_metrics` (PRIMARY weightPct 10, metric from `frontierphysics`, `critptV2Hard` kept raw/unscored and out of primary/coverage group), `value_v3` (`FRACTION_LEAVES`, `SAMPLING_TASKS["frontierPhysics"]=54` labelled an approximation, `BASKET_SCOPE_EXCLUDED`), `basket`, `quality` (label/source/`10/3`/domain in all tracks via `COMMON_LEAVES`), `emit_docs` (transform + sampling label), `publication`/`site/viewmodel` URL (live-checked `HTTP/2 200`), `cost_diagnostics` (`LEAF_FAMILIES`/`MATCHED_FAMILIES` 54). `frontierPhysics ∉ SOLVED_FRACTION_LEAFES` (partial-credit; test shows `passCostUsd 54.0`, `costPerSolvedTaskUsd None`). Repo-wide `critpt` grep: remaining hits are comments, the intentionally-kept raw `critptV2Hard` metric, publication URL constants, and `build_scores.py` (excluded lane). `aa-pages.json`: `gpt-6-luna-low frontierphysics = 0` ✓, and the test asserts z exactly 0.0 present-not-missing.

### (6) Targeted tests — PASS
`.venv/bin/python -m pytest <report's 12 files> -q` → **602 passed** (614 incl. `test_tracks.py`'s 12), exit 0 — report count exact. Expected-until-regeneration failures inspected individually: `test_site_viewmodel_golden/pages` (extra `critpt` / missing `FrontierPhysics` vs committed bundle; `data/scores.json` still has 333 `"critpt"`), `test_emit_docs_main/golden/isolation/inclusion/idempotent` (`KeyError: 'frontierPhysics'` at `emit_docs.py:2008 leaf_input_rows` against the v3.13.0 bundle). Cause confirmed = stale committed bundle, not owned-module defects. Bar-level knock-on 48.55→48.5833 re-derived: (21−20)×(10/3)/100 = +1/30 ✓.

### (7) Red confirmation against HEAD — PASS
Built `/private/tmp/w1a-head/` from `git show HEAD:<path>` for every diffed `valuerank/` module + current tests/fixtures, ran with `-o pythonpath=/private/tmp/w1a-head`. **All red for intended behavioural reasons**, all green on current code:
- `test_value_v3…never_critpt_or_bare` — `KeyError: 'frontierCode'` (new-field page missed by old reader)
- `test_main_automationbench_reads_new_field_only` — `assert 0.99 == 0.21` (old spelling won)
- `test_main_frontiercode_fallback…bare_never_read` — `assert 0.99 == 0.41` (bare/old conflated)
- `test_index_v511_task_counts…` — `assert 657 == 100`
- Plus quality, cost_diagnostics, publication, viewmodel, emit_docs, capture-version, and provider-claim-gate tests — all FAILED on HEAD, pass now.

(Honest caveat: within the value_v3 test the first new-page assert aborts on HEAD before the CritPt-only/bare-only sub-asserts; those sub-behaviours are nonetheless proven red via the build_aa_metrics tests above.)

### (8) Data files — PASS
`git diff HEAD -- data/aa_metrics.json data/provider_claims.json` is **empty**, matching the report ("untouched"). Other `data/` changes belong to parallel lanes and are not claimed by this lane. `build_scores.py` diff = WBS 1.4 cohort hunks only (no critpt/frontierphysics/version hunks) ✓ attribution consistent.

### build_scores pending note — PASS with Low imprecision (Objection 2)
Edit 1 (CANDIDATES block) and Edit 2 (row field) old-texts verified present **exactly once each** in current `build_scores.py:299-303,1090`; the proposed test is sound (`missingFields` is CANDIDATES-derived at `:1224`, verified). Note correctly states the consequence of not applying (legacy scoreboard keeps scoring raw `critptV2Hard`, contra E367).

---

## Objections

### O1 — Low: inconsistent FrontierCode fallback semantics in `build_aa_metrics.py`
- **Evidence:** `valuerank/build_aa_metrics.py:308` uses `current.get("frontiercode20", current.get("frontierCode20"))` — fallback only when the new key is **absent**; `value_v3.py:80` falls back when new value **is None**. Probe: `{"frontiercode20": None, "frontierCode20": 0.42}` → build_aa_metrics `None`, value_v3 `0.42`. No live impact (36/36 current pages non-null), but the two readers disagree on mixed pages.
- **Exact fix:** in `build_aa_metrics.py` main(), mirror value_v3: `clean_number(current.get("frontiercode20") if current.get("frontiercode20") is not None else current.get("frontierCode20"))`, and add a page with `frontiercode20=None, frontierCode20=0.42` to `test_main_frontiercode_fallback_old_spelling_and_bare_never_read` asserting 0.42.

### O2 — Low: pending note Edit 3 misstates the second cohort-comment text
- **Evidence:** note gives one long "Old (both occurrences)" string; actual sites differ — `build_scores.py:123` is the long form, `build_scores.py:241` is `# 2026-11-26 cohort (AA Intelligence Index v5.0.2).` (verified by count: long ×1, short ×1). A lane applying the note literally would miss the second site.
- **Exact fix:** append to Edit 3 the second exact pair — Old: `    # 2026-11-26 cohort (AA Intelligence Index v5.0.2).` → New: `    # 2026-11-26 cohort (AA Intelligence Index v5.0.2, now read at v5.1.1).`

### O3 — Low: source-text assertion in capture version test
- **Evidence:** `tests/test_capture_aa.py::test_capture_labels_the_v511_benchmark_version` asserts `'…v5.1.1' in Path(ca.__file__).read_text()` rather than behaviour (the behavioural assertion already exists in `test_main_writes_snapshot_with_expected_shape`). Weak but harmless.
- **Exact fix:** drop the source-text assert (keep the capture-behaviour assert) or assert on the `main()` document's `benchmarkVersion` in that test.

---

**Summary:** WBS 1.1, 1.2, 1.2a and 1.3 acceptance criteria are met with real, independently reproduced evidence (hash, quotes, basket recomputation, greps, 602 green, 11 HEAD-reds, empty data diffs). Remaining items are three Lows for follow-up; none blocks the lane.

<!-- tool calls: {"ctx_read": 3, "read": 5, "bash": 30} -->
