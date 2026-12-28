## WBS 3e report — price records and the E170 valuation gate

### Files and symbols changed

New, under `research/2026-12-27-refresh/prices/`:
- 10 provider pages + response headers (`.headers.txt`): Anthropic (claude.com/pricing + platform.claude.com API pricing), OpenAI developers pricing, Google Gemini pricing, DeepSeek, Xiaomi MiMo, Kimi membership, Z.AI, Tencent Hunyuan, Meta dev pricing/rate-limits — fetched 2026-12-27T07:40:20Z–07:40:31Z.
- `openai-pricing-data.BVUpgRIh.js` (07:40:51Z) — the client data module the OpenAI page loads; holds map `r` standard Long rates incl. gpt-6.3-astra {16 / 0.8 / 20 / 60} (same pattern as E366's `openai-pricing-data.Y2R97SI_.js`).
- `manifest.json` — URL, final URL, status, bytes, SHA-256, fetch instant per file (all re-verified against the archived bytes).
- `README.md` — review note naming what each page shows.
- `expected_gate.json` — intended per-row gate result after registration for all 36 current pages (plus the 5 carried stubs with no page model, listed separately).
- `check_gate.py` — runs `valuerank.value_v3.valuation_gate` over those pages joined with the registry exactly as `assemble` does (`value_v3.py:1235`) and diffs outcome/applied-record/band-tokens against `expected_gate.json`.

Changed: `data/price_records.json` only —
- top-level `observedAt`: `2026-12-17T09:39:00Z` → `2026-12-27T07:40:21Z` (capture instant; the E216 check is `PRICE_RECORD_MAX_AGE_DAYS = 7`, `value_v3.py:747`, enforced at `:1180-1183`).
- **E377 reserved and used** (PLAN reserves it only if a record is registered; one was): new banded record `openai-gpt-6-3-astra-banded-2026-12-27` — GPT-6.3 Astra Standard Long >272K, threshold 272000, short {8, 0.4, 10, 40} → long {16, 0.8, 20, 60}, multipliers 2.0/1.5, `effectiveFrom: null` with E141 `effectiveFromBasis`, source file + sha256 `c2a61ab3…` matching the archive. Scopes all six `gpt-6-3-astra*` slugs.
- `review` text rewritten for 2026-12-27 (E366 records unchanged).

New test: `tests/test_price_records_2026_12_27.py` (4 tests: observedAt within 7 days of 2026-12-31T00:00Z; E377 band/scope; source sha256 vs archive + manifest; gate verifies the four flat-failing Astra rows with the expected band tokens).

`valuerank/value_v3.py` needed **no** change — `valuation_gate`/`reconciles_banded` already handle the E366 pattern.

### Decisions per unverified row (16 on today's pre-3e registry)

- **GPT-6.3 Astra high/xhigh/max/persistent → registered (E377).** AA's 2026-12-26 costs fail flat and solve whole-number band tokens at OpenAI's published Standard Long rates: high {1443301, 2008}, xhigh {7681724, 11673}, max (`gpt-6.3-astra`) {951796348, 2028927}, persistent {9068966605, 13566103}. Low/medium reconcile flat (band solve L=0; flat check wins).
- **Nine Claude 5.6 rows (Opus ×5, Sonnet ×4) → stay unverified, with reason recorded in `expected_gate.json` and the README:** the archived Anthropic page shows `longContext: null` for Opus 5.6 and Sonnet 5.6 — no long band is published, so no record can be evidenced — and the band equations give non-integer band tokens under every trial multiplier (2x, 5x, 2x/1.5x, 1.25x, 1.1x). Opus 5.6's `fastMode` (2x) is a speed tier, not a context band, and fails too.
- **Three Fable 5.2 rows → stay unverified** (E366 precedent re-confirmed on today's page: `longContext: null`, non-integer solves, negative L_out).

### Red (TDD, before registration)

- `python3 -I research/2026-12-27-refresh/prices/check_gate.py` → exit 1, 12 mismatches (the 4 Astra rows). Recorded actual unverified list (16): `gpt-6.3-astra-high, gpt-6.3-astra-xhigh, gpt-6.3-astra, gpt-6.3-astra-persistent, claude-opus-5-6, -low, -medium, -high, -xhigh, claude-sonnet-5-6, -low, -medium, -high, claude-fable-5-2, -high, -xhigh` — exactly the brief's list.
- `.venv/bin/python -m pytest tests/test_price_records_2026_12_27.py -q` → 4 failed (observedAt 2026-12-17 is 13.6 days before 2026-12-31; E377 record absent). (A first `python3 -m pytest` attempt failed on environment — no module in system Python — hence `.venv`.)

### Green (after registration)

- `python3 -I research/2026-12-27-refresh/prices/check_gate.py` → exit 0: "GREEN: every row matches expected_gate.json"; unverified now the 12 Claude rows.
- `.venv/bin/python -m pytest tests/test_price_records_2026_12_27.py -q` → 4 passed.

### Deviations / notes

- `aa-pages.json` holds 41 entries; 36 have a page model, 5 are error entries (GPT-6.2 Astra ×4, GPT-6.1 Sol ×1). check_gate covers the 36 pages; the 5 stubs are recorded in `expected_gate.json` as having no gate row.
- Xiaomi (9,148-byte JS shell, hash identical to the 2026-12-26 freshness read), Kimi (membership shell) and Z.AI readable tables: no cohort rows need them; Tencent publishes credits, and its cohort row reconciles flat — recorded in the README, no records.
- One intermediate OpenAI fetch (`pricing.CAN3qhuO.js`) was superseded by the data module it imports and removed; the manifest note says so.
- Three pre-existing tests now fail on literals that 3e necessarily invalidates, in files I do not own (left untouched): `tests/test_e366_banded_valuation.py:231` and `:274` (closed-world four-record set / E4E evidence-file equality) and `tests/test_e4c_release.py::test_price_records_review_records_e4b_and_e170` (asserts `observedAt` starts 2026-12-17 and exactly four records). Failing for the intended reason (new record + new clock), not syntax/import.

### Open questions for the Orchestrator

1. WBS 6 should update those three closed-world test literals and write the E377 ledger/emitter entry (now triggered), including draft r249 line 162's banded-row list.
2. The 12 unverified rows (Claude 5.6 ×9, Fable 5.2 ×3) are scored/flagged but anchor- and interval-ineligible (E170 outcome 4/E198) — 7.2a must confirm the labelGate/clip consequences; not decided here.
3. The E366 GPT-6.1 Sol record scopes a slug with no 2026-12-26 page (carried stub); left unchanged — confirm intended.
4. If the cutoff slips past 2027-01-03T07:40Z, `observedAt` breaches the 7-day gate and a fresh capture is needed (PLAN slip action).

<!-- tool calls: {"ctx_read": 10, "ctx_ls": 1, "ctx_grep": 2, "bash": 39, "write": 4} -->
