## A-loop round 8 verdicts (PLAN.md revision 41)

| # | Severity | Verdict | Reason | Narrowed fix |
|---|---|---|---|---|
| 1 | Low | ACCEPT | **The evidence checks out.**<br>• `third-party/tbench/` holds 7 files (capture.json, index-v40/v41 .html and .headers, rows-v41.json, rendered-v41-rows.txt). None of them has the `rows[0]` 7-cell header that `build_tb4.py:66-67` requires.<br>• `rows-v41.json` is a dict whose `rows` holds 76 dict entries, with no header and no tokens or cost. Its `scrapedAt` is 23:24:00Z.<br>• I ran `build_tb4.main([rows-v41.json, tmp])` and it raises "does not contain the expected 4.1 table header".<br>• `capture.json` says the rendered scrape JSON "stayed in the page", identified only by its sha256 (ca4932d3…).<br>• All 63 pipe-delimited rows of `rendered-v41-rows.txt` split into 7 cells and pass `parse_rate` and `parse_cost`, so a conversion is feasible.<br>• The Dec-17 `coverage/build_coverage.py` `parse_rendered` (:480-494) reads the same shape: `doc["rows"][1:]` and `doc["scrapedAt"]`, from `tbench-scrape-2026-12-17.json` (:498).<br>• PLAN.md:203 (WBS 3 row), :211 (3a), :219-220 (3c) and :117 (§1 refresh:external) all assume this file exists.<br>• It is genuinely new: outside the PLAN-rev snapshots, no r*, t* or ta* file mentions `tb4-scrape`, `tbench-scrape` or `rendered-v41`.<br><br>**Why Low, not Medium:** the gap fails loudly and early (the header check raises before any output) and is cheap to fix. The residual risks are an improvised capture hash and an ambiguous `VALUERANK_NOW` / `capturedAt` instant (23:20:35.777Z rendered vs 23:24:00Z HTML). Both affect provenance precision, not the ranking, so it is unlikely to cause a wrong release. **Card:** no. It is a reversible build-input step with no change to goal or scope, no cost, no security or data impact, and nothing architectural. Record it in the WBS 6 decision list. | Take option (a) and add a substep before 3a:<br>• A tested script under `third-party/tools/` writes `tbench/tbench-scrape-2026-12-26.json` from `rendered-v41-rows.txt`.<br>• The file holds the header row plus 63 rows, `scrapedAt: "2026-12-26T23:20:35.777Z"`, `finalUrl`, and a `captureMethod` naming the source file's sha256 dc381b59….<br>• Run it twice and check byte identity. Test that the row count is 63 and every rate matches `rows-v41.json` to one decimal.<br>• Name that file in the WBS 3 row, in 3a (the copied `build_coverage.py` path and the `startswith("2026-12-26")` assert) and in 3c.<br>• State the `VALUERANK_NOW` pin literally as 2026-12-26T23:20:35.777Z.<br>• Correct the §1 refresh:external evidence cell.<br>• Option (b), a re-scrape, is only a fallback. Applying (a) does not change any owner decision. |

**Both ta8 fixes are in revision 41, as the Advisor says:**
- **ta8 #1:** the basket.py:41 rewrite is at PLAN.md:127, and the lint pre-check is present.
- **ta8 #2:** the VulcanBench rewording of emit_docs.py:1240 and :61 is at PLAN.md:364-366, and the `VULCAN_LABEL` decision is at :369.

There are no bare repeats.

This is a clean round: the only accepted item is a Low, so it is the first of the two consecutive clean A-loop rounds needed. A Low-only fix does not break the streak.

**Count:** Critical 0/0 · High 0/0 · Medium 0/0 · Low 1/1 (1 of 1 accepted).

<!-- tool calls: {"bash": 7} -->
