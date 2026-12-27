## Report — WBS 4.0, Meta meter re-check for E372

**Files created** (only owned directory `research/2026-12-27-refresh/plan/meta-meter/`):
- `NOTE.md` — dated note: UTC fetch instants (2026-12-27T07:28:12Z subscriptions, 07:28:13Z products), URLs, SHA-256 of each saved file, paraphrased meter wording (one quote, 8 words), per-page verdicts.
- `meta-subscriptions.html` + `meta-subscriptions.headers.txt` — from `https://dev.meta.ai/docs/muse-code/subscriptions` (HTTP 200).
- `meta-muse-code-products.html` + `meta-muse-code-products.headers.txt` — from `https://dev.meta.ai/products/muse-code` (HTTP 200).
- `test_note.py` — targeted hash/verdict check for this note (labelled in the note as item-local, not suite coverage).

**URL provenance:** no Meta URL in `data/plan_change_records.json`/`data/plan_reports.json` (they name plans/fees only); URLs recovered from the 2026-12-17 meta stage1 MANIFEST and archived pages cited there.

**Verdict:** **unchanged on both pages.** Meta still denominates Power only relatively (20× Everyday; separate five-hour and weekly allowances, sizes unpublished for Power, shown via `muse usage`), with no dollar/token allowance and no per-effort split. E372's assumption — owner-measurement donor plus "allowances may differ by effort" caution — stands. No route or data file touched.

**TDD:**
- Red: `.venv/bin/python -m pytest research/2026-12-27-refresh/plan/meta-meter/test_note.py -q` → FAILED with `FileNotFoundError: .../NOTE.md` (intended: note absent). (Note: bare `python3 -m pytest` has no pytest module in this env; used `.venv/bin/python`.)
- Green: same command → `1 passed`.

**Deviations:** none from the plan. The test file sits inside the owned directory rather than `tests/` (owned-files constraint); it verifies note hashes against saved files and the presence of a changed/unchanged verdict.

**Open questions:** none.

<!-- tool calls: {"ctx_grep": 1, "bash": 10, "write": 1} -->
