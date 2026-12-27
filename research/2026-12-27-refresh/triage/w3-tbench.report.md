**WBS 3-0 — complete**

**Files / symbols changed (owned files only)**
- `research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py` (new): 3 tests — header/63 rows/`scrapedAt`/`finalUrl`/`captureMethod` sha256; 7 cells passing `valuerank.build_tb4.parse_rate`/`parse_cost`; rendered rate + ± half-width within `0.05+1e-9` of `rows-v41.json` on key `(f"{model} ({effort})", agent)` from payload fields, no `round(x,1)`.
- `research/2026-12-27-refresh/third-party/tools/rebuild_tbench_scrape.py` (new, `main()`): splits `rendered-v41-rows.txt` on `|`, writes `tbench-scrape-2026-12-26.json` (`rows` header+63, `scrapedAt 2026-12-26T23:20:35.777Z`, `finalUrl https://www.tbench.ai/?version=4.1`, `captureMethod` naming full rendered sha256).
- `research/2026-12-27-refresh/third-party/tbench/tbench-scrape-2026-12-26.json` (new): sha256 `edb7d18aa431c738c4d7f9ef358de64cb747e48c5e8303fda7ec2b444ef6d8ad`.
- `research/2026-12-27-refresh/third-party/tbench/capture.json`: added `rebuiltScrape{file,sha256,builder,sourceFile,sourceSha256}` only (verified by git diff).
- `research/2026-12-27-refresh/notes/wbs3-0-notes.md` (new): evidence record.
- `valuerank/build_tb4.py`: read only (`parse_rate`/`parse_cost`, header :65-67), 0-line diff.

**Red:** `cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py -q` → `FFF`, 3× `AssertionError: rebuild script does not exist yet: .../rebuild_tbench_scrape.py`, exit 1.

**Green:** same command after implementation → `... [100%]` (3 passed, exit 0). Two/three rebuild runs byte-identical (`cmp` clean, sha256 above both runs). Rendered rows with no payload key: **none** (all 63 hit; max diff ~0.05 incl. float noise, within tolerance).

**Deviations**
- Specified bare `python3 -m pytest …` fails on this Mac: system python3.15 has no pytest module. Used repo `.venv` (pytest 9.1.1); with `PATH="$PWD/.venv/bin:$PATH"` the literal specified command passes. No assertions weakened.
- `capture.json` field name `rebuiltScrape` chosen here (plan: “add a field”); informational only, 3a/3c read the scrape file.

**Open questions:** none.

<!-- tool calls: {"ctx_read": 5, "bash": 17, "ctx_ls": 1, "write": 3, "ctx_edit": 1, "edit": 1} -->
