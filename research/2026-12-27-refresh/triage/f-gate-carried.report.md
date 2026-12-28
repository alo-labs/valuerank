**Finding (assemble mirror):** `valuerank/value_v3.py:1113` builds `pages = {page["model"]["slug"]: page["model"] for page in ...}` for *every* snapshot entry — stub models included — and `:1237` calls `valuation_gate(page, …joined by aaSlug/aaSlugs…, capturedAt)` for every configuration, with **no carried exemption** (only `check_regime_bounds` has one, via `carried_ids`). A stub model has no displayed prices, so `displayed_prices` → `None` and `valuation_gate:629` returns `valuation basis unverified` ("AA displays no complete price vector"). Verified in-memory for all 5 stubs (incl. `gpt-6.1-sol`, whose E366 banded record joins but the gate returns before the banded check). Per E370/WBS 2.1-notes they are retained/listed, not gated-out. → Added expected rows; did not skip.

**Files changed (owned only):**
- `research/2026-12-27-refresh/prices/check_gate.py` — removed hard-coded `36`; setup check now derives coverage from `aa-pages.json` (expected row ids must set-equal page ids, duplicates rejected); collects `carried` ids and prints them explicitly; docstring updated.
- `research/2026-12-27-refresh/prices/expected_gate.json` — appended 5 rows (`gpt-6.2-astra-xhigh`, `gpt-6.2-astra`, `gpt-6.1-sol`, `gpt-6.2-astra-medium`, `gpt-6.2-astra-high`): `expectedOutcome: "valuation basis unverified"`, `appliedRecordId/impliedBandTokens: null`, basis naming carried stub + assemble/gate reason (Sol row notes its banded record); `carriedStubsNoPage` emptied; top `note` rewritten to derived-count/carried-included wording. Existing 36 rows byte-preserved in content/order.
- `research/2026-12-27-refresh/prices/test_check_gate.py` (new) — 4 tests: rows cover every aa-page id (derived); carried rows mirror `assemble`'s gate call; no `36`/`41` literals in `check_gate.py`; subprocess run exits 0 and prints every carried id + "carried".
- `research/2026-12-27-refresh/prices/README.md` — one carried-handling paragraph + unverified count 12→17 in the gate-result section.

No file in `valuerank/` or `data/` touched by this lane (their `git status` entries predate/stem from other lanes; prices/ files show as staged `A` — not committed/staged by me).

**Red (before fix):**
```
.venv/bin/python -m pytest research/2026-12-27-refresh/prices/test_check_gate.py -q
→ 4 failed:
  test_expected_rows_cover_every_aa_page_including_carried: Extra items in right set: the 5 carried ids
  test_carried_rows_mirror_what_assemble_gates: AssertionError: no expected_gate row for carried stub gpt-6.2-astra-xhigh
  test_check_gate_source_derives_count_not_hardcoded: AssertionError: check_gate.py must not hardcode the page count
  test_check_gate_runs_green_and_prints_carried_stubs: AssertionError: exit 2 / setup: expected 36 current pages, found 41
```

**Green (after fix):**
```
.venv/bin/python -m pytest research/2026-12-27-refresh/prices/test_check_gate.py tests/test_price_records_2026_12_27.py -q
→ ........ [100%]  (8 passed)

python3 -I research/2026-12-27-refresh/prices/check_gate.py ; echo EXIT:$?
pages checked: 41 (capturedAt 2026-12-26T23:04:25Z)
carried stubs gated like every other page …: ['gpt-6.2-astra-xhigh', 'gpt-6.2-astra', 'gpt-6.1-sol', 'gpt-6.2-astra-medium', 'gpt-6.2-astra-high']
valuation basis unverified (17): [12 Claude 5.6/Fable 5.2 rows + the 5 carried stubs]
GREEN: every row matches expected_gate.json (outcome, applied record, band tokens)
EXIT:0
```

**Deviations:** none from the brief. PLAN.md's acceptance line still says "all 36 pages" — not an owned file, left for the Orchestrator (open question, non-blocking).

**Open questions:** none blocking; exit 0 needed no change outside owned files.

<!-- tool calls: {"ctx_read": 8, "bash": 11, "ctx_search": 1, "ctx_grep": 1, "read": 1, "write": 2, "edit": 1} -->
