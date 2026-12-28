# WBS 3a round 1 — accepted Lows 2, 3, 4, 5, 6 implemented

Report: `research/2026-12-27-refresh/run/f-w3a-r1.report.md` (new `run/` dir). Objection 1 untouched. No commit/checkout/stash; no other lane's files touched.

## Per fix

**2 — Vulcan `updated` from capture.** `third-party/e4b/build_third_party.py::swe_tracks_document()`: hard-coded `"2026-12-15"` → `json.loads((TP / "vulcan" / "capture.json").read_text())["boardUpdated"]` (via a `vulcan_capture` local, matching the file's style). Value stays `2026-12-15`. Test (`test_sources_updated_…`) gained source-shape asserts next to the existing value assert.

**3 — Argo chunk.** Same function: `updatedBasis` now always gets `+ " (data chunk B622PqOf.js)"`. Test assert `"B622PqOf.js" in sources["argoBench"]["updatedBasis"]` added.

**4 — Baseline.** `tests/test_third_party_20261227.py::test_fresh_bug_hunt_…`: baseline now `git show c69cd76e:data/bug_hunt.json` (v3.13.0, verified) + `assert len(fresh_ids) == 12`. Builder untouched.

**5 — Committed results default.** `coverage/inject_web_candidates.py::main()` default → `Path(__file__).with_name("web-search-results-2026-12-27.json")` (argv still overrides); `coverage/README.md` Checks command now names that path (no `<results.json>`); `notes/wbs3a-notes.md` lines 138/165 say committed with sha256 `945f40bf…c2c1`. Results file unmodified (sha verified before/after). New test `test_injector_default_results_path_is_committed_file`.

**6 — Board-domain reason.** `inject_web_candidates.py`: new `BOARD_DOMAIN` map + `coverage_status()`; candidates on the leaf's own board domain get `the board's own page; carries no exact-configuration value of this leaf for <family>, effort <effort> (coverage cell: <status>)…`; all others keep the verbatim boilerplate. New test `test_board_domain_candidates_get_truthful_reject_reason` pins both branches and the `gpt-6.3-astra-low` case (`coverage cell: absent`). Reran builder → injection → apply (apply: 6 replaced).

## Red → Green

- Baseline: 13 passed.
- **Red** (tests only edited): 3 failed / 12 passed — fix 3 assert (`'B622PqOf.js' in "…(v1.4.3; the changelog…)"`), fix 6 (boilerplate on vulcanbench.com), fix 5 (`/tmp/...` default). Fix 4's test passed pre-edit by necessity (builder was already correct) — red evidence is the probe: fresh-vs-self = **0**, fresh-vs-c69cd76e = **12**; labelled honestly in the report.
- **Green:** 14 passed / 1 failed (pending README edit) → **15 passed**; `verify_coverage.py` ALL PASS. Injection with **no argument** reproduces byte-identically (same 1,535 candidates, both rebuilds).

## Hashes (two full rebuilds, identical) & diff confinement

| File | Before | After |
|---|---|---|
| `data/swe_tracks.json` | `26a8a7e7…` | `8cca58a5…` — **only** `sources.argoBench.updatedBasis` (+ chunk suffix) |
| `coverage/leaf-searches.json` | `43c6c34a…` | `e2e6ca8f…` — exactly 12 `.reason` diffs (vulcanbench.com × 6 searches) |
| `data/leaf_evidence.json` | `907c4603…` | `2389282e…` — same 12 reasons; all other keys, incl. `cognitionCapture`/`supplements`/`sourceRegistry` vs HEAD, unchanged |
| `data/bug_hunt.json` | `08ae68ff…` | **unchanged** (also scoreboard, livebench, coverage file, results JSON) |

## Deviations / open questions

Deviations (in report): local-variable form for fix 2; fix 3 uses the triage's simple suffix; fix 6's domain map is general but only the 12 vulcanBench strings change on this data (AA pages in non-AA searches keep the truthful boilerplate); fix 4 has no pytest-red (probe instead); historical hashes in wbs3a-notes left as the round-0 record.

**Open question (non-blocking, for Verifier):** AA-domain pages injected into non-AA-leaf searches retain “publisher not registered” — truthful there, and outside the triage's “leaf's own board domain” rule; a one-line change if the Orchestrator prefers otherwise.

<!-- tool calls: {"ctx_read": 14, "bash": 20, "edit": 6, "write": 1} -->
