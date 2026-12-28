# WBS 1.3 — pending edits for `valuerank/build_scores.py` (other lane)

`valuerank/build_scores.py` belongs to another lane and was NOT edited by WBS 1.1-1.3.
The edits below are the exact changes 1.3 needs there (FrontierPhysics succeeds CritPt v2
hard, E367), plus the v5.1.1 label updates in the same file's comments (1.2a) that this
lane would otherwise have made. Line numbers are from the file as read on 2026-12-27
(the other lane is actively editing this file: onboarding aliases at the top are already
present); find by symbol/text, not line number.

## Why these edits are needed

`build_scores.py` carries the legacy scoreboard (`CANDIDATES` dimensions read from
`aa_metrics`). It currently:

- scores a `critpt` dimension ("CritPt v2 (hard subset)", priority 3) from
  `aa_metrics["critptV2Hard"]` — which `build_aa_metrics.py` now emits only as raw,
  unscored data (E367); the scored successor is the new `frontierPhysics` metric read
  from AA's `frontierphysics` field;
- labels two cohort comments "AA Intelligence Index v5.0.2" (1.2a wants every such label
  at v5.1.1).

Without edit 1 below, the legacy scoreboard keeps scoring CritPt v2 hard from the raw
field — exactly what E367 forbids ("No fallback to any CritPt field") — and its coverage
block would report the `critpt` dimension from a metric that is no longer a primary
evaluation.

## Edit 1 — CANDIDATES dimension (find: `("critpt", "CritPt v2 (hard subset)"`)

Old:

```python
    # O136: the AA Intelligence Index v5 successors (HLE-Diamond, Terminal-Bench-Science for SciCode, CritPt v2).
    ("hle", "HLE-Diamond", True, 4),
    ("gpqaDiamond", "GPQA Diamond (legacy)", True, 4),
    ("terminalBenchScience", "Terminal-Bench-Science", True, 4),
    ("critpt", "CritPt v2 (hard subset)", True, 3),
```

New:

```python
    # O136: the AA Intelligence Index v5 successors (HLE-Diamond, Terminal-Bench-Science for SciCode, CritPt v2).
    # E367: FrontierPhysics succeeds CritPt v2 (hard) at its priority; CritPt v2 stays raw, unscored.
    ("hle", "HLE-Diamond", True, 4),
    ("gpqaDiamond", "GPQA Diamond (legacy)", True, 4),
    ("terminalBenchScience", "Terminal-Bench-Science", True, 4),
    ("frontierPhysics", "FrontierPhysics", True, 3),
```

(Priority 3 is CritPt's old priority — the same weight discipline as E367's quality-leaf
succession at 10/3%. If the owning lane prefers a different priority, that is a methodology
choice for the Orchestrator; 3 keeps the legacy scoreboard's weights unchanged.)

## Edit 2 — row field (find: `"critpt": aa_metrics.get("critptV2Hard")`)

Old:

```python
            "critpt": aa_metrics.get("critptV2Hard"),
```

New:

```python
            "frontierPhysics": aa_metrics.get("frontierPhysics"),
```

(`aa_metrics.get("critptV2Hard")` must not be retained even as raw data here: the row
dict feeds `CANDIDATES` coverage/weights and `missingFields`, so a `critpt` key would
need a CANDIDATES entry to be meaningful, and scoring it is what E367 forbids. The raw
CritPt value remains available in `data/aa_metrics.json` itself.)

## Edit 3 — cohort label comments (1.2a, same file)

Two comments read `# 2026-11-26 cohort (AA Intelligence Index v5.0.2): ...` (one near the
model-name map, one further down). Update the version word only, keeping the dated
history intact:

Old (both occurrences):

```python
    # 2026-11-26 cohort (AA Intelligence Index v5.0.2): the new GPT-6.2, Claude Fable 5.2, Gemini 4 Neon and Muse Ember rows.
```

New:

```python
    # 2026-11-26 cohort (AA Intelligence Index v5.0.2, now read at v5.1.1): the new GPT-6.2, Claude Fable 5.2, Gemini 4 Neon and Muse Ember rows.
```

(The 2026-11-26 cohort was captured under v5.0.2; the refresh reads it at v5.1.1. If the
owning lane prefers a flat "v5.1.1", take that — the point of 1.2a is that no current-label
`v5.0` remains; record the choice in that lane's notes.)

## Test that should cover these edits

In `tests/test_build_scores.py` (owned by the other lane; not edited here), red-first:

```python
def test_frontierphysics_dimension_replaces_critpt():
    """E367: the legacy scoreboard scores FrontierPhysics from aa_metrics["frontierPhysics"];
    no dimension reads the raw critptV2Hard value."""
    keys = [key for key, _label, _higher, _priority in build_scores.CANDIDATES]
    assert "frontierPhysics" in keys and "critpt" not in keys
    assert dict((key, label) for key, label, _h, _p in build_scores.CANDIDATES)["frontierPhysics"] == "FrontierPhysics"
```

plus a row-level assertion in the existing build fixture: a model whose `aa_metrics`
carries `frontierPhysics: 0.31` and `critptV2Hard: 0.29` publishes
`row["frontierPhysics"] == 0.31` and no scored `critpt` value; and a CritPt-only
`aa_metrics` (no `frontierPhysics`) leaves the dimension missing
(`frontierPhysics` in the row's `missingFields`, coverage `availableN` excludes it).
These mirror the red tests this lane landed for the v3 path
(`test_leaf_evidence_reads_v511_fields_and_never_critpt_or_bare_frontiercode`,
`test_main_provider_claims_fill_only_exactly_eligible_missing_metrics` updated to
`frontierPhysics`).

Run: `python3 -m pytest tests/test_build_scores.py -q` before (red: `critpt` dimension
present, `frontierPhysics` absent) and after the edits (green). Do not run the full suite.

## Applied

Applied by the WBS 1.2a/1.3 build_scores lane (TDD, red first), 2026-12-27, on branch
`claude/project-thread-tepg88`. WBS 1.4's additive alias entries in `build_scores.py`
(Opus/Sonnet 5.6, Muse Ember 1.1 high/xhigh/max, GPT-6.3 Astra low in DEVELOPER/SHORT) are
preserved untouched.

- Edit 1 — `valuerank/build_scores.py` CANDIDATES: `("critpt", "CritPt v2 (hard subset)", True, 3)`
  replaced by `("frontierPhysics", "FrontierPhysics", True, 3)` under an E367 comment keeping the
  O136 history line. Applied exactly as written above.
- Edit 2 — `valuerank/build_scores.py` row dict in `main()`: `"critpt": aa_metrics.get("critptV2Hard")`
  replaced by `"frontierPhysics": aa_metrics.get("frontierPhysics")`. Applied exactly.
- Edit 3 — cohort label comments (both occurrences, DEVELOPER and SHORT): flat wording
  `# 2026-11-26 cohort (captured at AA Intelligence Index v5.0.2; read at v5.1.1 since the
  2026-12-27 refresh)` / same without the trailing colon sentence. Comment-only; no test.
- `valuerank/draft_figures.py` `known_names()`: added `"Intelligence Index v5.1.1"` beside the
  retained `"Intelligence Index v5.0.2"` (historical captures in published drafts).

Tests added (red first; see lane report for commands/output):

- `tests/test_build_scores.py::test_frontierphysics_dimension_replaces_critpt` — CANDIDATES has
  `frontierPhysics`/`"FrontierPhysics"` and no `critpt`. Red: AssertionError (`frontierPhysics`
  absent, `critpt` present). Green after Edits 1-2.
- `tests/test_build_scores.py::test_frontierphysics_row_reads_new_field_and_never_critpt` —
  `world` fixture; every model's `aa_metrics` gets `frontierPhysics: 0.5`/`critptV2Hard: 0.29`,
  `gpt-6.1-sol` gets 0.31; asserts the published row reads 0.31, no scored `critpt` in the row,
  `dims`, legacy weights, or coverage fields. Not yet green for its intended reason (below).
- `tests/test_build_scores.py::test_critpt_only_aa_metrics_leaves_frontierphysics_missing` —
  `gpt-6.1-sol` loses `frontierPhysics` and keeps `critptV2Hard: 0.99`; asserts `frontierPhysics`
  in `missingFields`, name in coverage `missingModels`, and `availableN`/`sourceAvailableN`
  exclude it. Not yet green for its intended reason (below).
- `tests/test_draft_figures.py::test_known_names_allowlist_includes_intelligence_index_v5_1_1` —
  asserts `"Intelligence Index v5.1.1"` (and retained v5.0.2) in `known_names(SCORES)` and that
  `lint("Today the Intelligence Index v5.1.1 rows lead.", ...)` returns `[]`. Red: AssertionError
  `v5.1.1 not in known_names`. Green after the allow-list edit. Note: `lint` alone cannot be red
  for this string — `_NOT_A_FIGURE` already strips `v<digits>` tokens — so the allow-list
  membership (the list `check()` feeds to `lint`) is the behavioural pin, with the lint call
  asserted alongside. Not retrospective: written and run red before the edit.

The two row-level tests carry a fixture-only `cognitionCapture.capturedOn` reset to `2026-12-17`
(pinned clock) to isolate the legacy row read from the WBS 3d re-capture clock still in the
copied `leaf_evidence`; that reset alone does not make the build pass (next bullet).

### Blocked on pre-refresh data (expected until WBS 2.2 / regeneration)

`.venv/bin/python -m pytest tests/test_build_scores.py tests/test_draft_figures.py -q`:
185 collected, 26 FAILED + 6 ERROR, the rest passing (including both new pure tests above).
Every failure is pre-existing stale-data breakage, verified on untouched tests
(e.g. `test_single_missing_cost_leaves_that_row_unnormalized` fails identically):

1. 27 tests (21 FAILED + 6 built-fixture ERRORs) stop at O60; the 2 reset row tests reach O36 (cause B) instead: the copied
   `data/leaf_evidence.json` carries the WBS 3d cognition re-capture
   (`capturedOn 2026-12-27`, lastModified 2026-12-25) after the suite's pinned cutoff
   2026-12-17. `data/cognition_frontiercode.json`/`leaf_evidence.json` are other lanes' dirty
   files in this worktree; not touched here.
2. With only the cognition clock reset in-fixture, the build advances and stops at
   `value_v3.check_leaf_searches` (O36): `claude-fable-5-2-high: no exhaustive search for
   automationBench logged within 7 days` — the v3 readers now take the renamed v5.1.1 fields
   (`automationbenchPartialScore`, `frontiercode20`) that the pre-refresh
   `data/aa_metrics.json`/`aa-pages` snapshot does not carry (still `critptV2Hard` only, no
   `frontierPhysics` anywhere). Resolves when WBS 2.2 regenerates `aa_metrics`.
3. 3 draft_figures tests (`test_the_published_draft_is_the_rendering_of_its_source`,
   `test_check_reports_a_stale_draft_a_stale_manifest_and_a_broken_placeholder`,
   `test_module_entry_point`): `data/figures.json is stale` — `named_figures` now emits
   `*.weight.frontierPhysics` (3.33) where the committed manifest holds `*.weight.critpt`
   (3.33) in all three rankings, regenerated by a later WBS item (`build:docs`), not this lane.

`grep -n "critpt" valuerank/build_scores.py` now shows nothing; `grep -n "CritPt"` shows only the
two history comments at Edit 1 (lines 299-300): the retained O136 successors line and the new
E367 line stating CritPt v2 stays raw, unscored. No scored CritPt entry survives.
