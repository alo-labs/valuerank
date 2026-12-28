**Report — re-pin to 2026-12-28 (not TDD: no red possible)**

*Pre-change (both pass, as brief anticipates) — re-pin, not TDD red:*
```
.venv/bin/python -m pytest -q -o addopts="" tests/test_coverage_20261227.py tests/test_price_records_2026_12_27.py
.............. 14 passed in 0.18s
```
No intended behavioural failure was observable pre-change: `observedAt 2026-12-27T07:40:21Z` (verified in `data/price_records.json` top-level, first `observedAt` printed) is within 0..7 days of both 2026-12-31 and 2026-12-28.

*Recompute (python):* `(2026-12-28T00:00Z − 2026-12-27T07:40:21Z) = 0.6803125 days` → stated as `0.7 days` (one decimal).

**Files/symbols changed (only the 3 owned files):**
1. `tests/test_coverage_20261227.py` — `PLANNED_CUTOFF = date(2026, 12, 31)` → `date(2026, 12, 28)` (line 27); docstring line 110 `planned cutoff 2026-12-31` → `2026-12-28`.
2. `tests/test_price_records_2026_12_27.py` — `CUTOFF_DAY = datetime(2026, 12, 31, …)` → `datetime(2026, 12, 28, …)` (line 33); module docstring line 5 `2026-12-31T00:00Z` → `2026-12-28T00:00Z`; assertion message now derived from `CUTOFF_DAY.strftime('%Y-%m-%dT%H:%M:%SZ')` (renders `2026-12-28T00:00Z`). The `0 <= age_days <= 7` bounds unchanged.
3. `research/2026-12-27-refresh/prices/README.md` — line 10 `3.7 days before 2026-12-31T00:00Z` → `0.7 days before 2026-12-28T00:00Z`; line 72 Test line `2026-12-31` → `2026-12-28`.

*Post-change green:*
```
.venv/bin/python -m pytest -q -o addopts="" tests/test_coverage_20261227.py tests/test_price_records_2026_12_27.py
.............. 14 passed in 0.19s
grep -n "2026-12-31\|12, 31" <three files>   → no output (exit 1)
grep -n "2026-12-28\|12, 28" <three files>   → 6 hits, all at intended lines
```

**Deviations:** none from the brief; message derivation via `CUTOFF_DAY` was the brief's suggested simpler option. `git diff --stat` shows other lanes' files (AGENTS.md etc.) — untouched by me; my diff is confined to the 3 owned files (verified via scoped `git diff`).

**Open questions:** none.

<!-- tool calls: {"bash": 3} -->
