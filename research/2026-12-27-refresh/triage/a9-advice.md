**A-loop round 8 advice on PLAN.md revision 41 (Advisor, read-only)**

Both accepted ta8 objections are fixed, and I found one Low on the whole plan, so by my rating this round is clean (the first of the two needed).

**ta8 fixes**

| ta8 # | Fixed? | Where |
|---|---|---|
| 1 (Medium): r249 Index-reconciliation sentences and lint failure | Yes | WBS 6a rewrites r248 lines 43 (both sentences), 44 and 47 from the 2026-12-26 pages with no sign claim. It strips line 55's departed-model mentions, widens the re-read rule to undated present-state sentences, and adds the lint pre-check (5 problems on r248, none on r249; interim, 7.2a binding). WBS 1.1 rewrites the basket.py:41 comment. The acceptance line names the pre-check. |
| 2 (Low): VulcanBench wording | Yes | WBS 6 rewords emit_docs.py:61 and :1240, r249:80 and :92, and third-party/README.md:22 and :78 to dated facts. Literal-string bans sit in both red tests. `VULCAN_LABEL` is kept and recorded in the decision list. New O38 notes use the dated wording. 7.2c hashes the v4 page and CSV and has a per-file amend path. |

The 7.2c readiness note matches `third-party/vulcan/v5-status/README.md` (307 to the v4 board, HEAD 9dcdd8e6 with no v5 data). v4 stays under O230 and no what-if is run.

**Objection**

**1. WBS 3 table (data/tb4.json row), 3a and 3c: the tbench.ai scrape file the builders need was never saved. Severity: Low.**

- **Location:** the WBS 3 row "data/tb4.json | valuerank.build_tb4 | data/tb4-scrape.json (gitignored) copied from third-party/tbench/", plus 3a, 3c and the §1 row "refresh:external | done as substitute".
- **Problem:** nothing in `research/2026-12-27-refresh/third-party/tbench/` has the scrape shape, so there is no file to copy.
  - `build_tb4.py:65-67` requires `rows[0]` to be the 7-cell header `["RANK","MODEL","AGENT","RESOLUTION RATE","RELEASE DATE","TOKENS","COST"]`, with rate strings such as "71.2% ± 2.9%".
  - The folder holds `rows-v41.json` (76 dict rows from the HTML payload, no header, no tokens or cost) and `rendered-v41-rows.txt` (63 pipe-delimited rendered rows).
  - `tbench/capture.json` says the rendered scrape JSON "stayed in the page and is identified by its SHA-256 only".
  - The 2026-12-17 capture did save one (`tbench-scrape-2026-12-17.json`, per e4b/README.md:27-28).
- **Evidence:** I ran `build_tb4.main([rows-v41.json, <tmp>])` and it raises "Terminal-Bench capture does not contain the expected 4.1 table header". All 63 lines of `rendered-v41-rows.txt` split into 7 cells and pass `parse_rate` and `parse_cost`, so a conversion is feasible.
- **Why it matters:**
  - 3a is affected too: the copied `coverage/build_coverage.py` reads the same shape (`parse_rendered`, :480-499, `doc["rows"][1:]` and `doc["scrapedAt"]`).
  - 3c pins `VALUERANK_NOW` to "the tb4 scrape's `scrapedAt`", which is ambiguous here: the rendered read is 23:20:35.777Z and the HTML read is 23:24:00Z.
  - `source.capturedAt` is the O59/O60 clock (value_v3.py:760-761), and `captureSha256` (build_tb4.py:121) would hash whatever file gets improvised.
  - The failure is loud and cheap to fix, hence Low. Left unspecified, the executor may feed in the 76-row every-effort payload; `EXACT_ALIAS` is written for "one row per model, its best effort" (build_tb4.py:19-20).
- **New:** no r*, t* or ta* file mentions the missing scrape file. r4 #8 and r5 #4 covered only the `observedAt` pin and the aa_metrics order.
- **Fix:** add a substep before 3a that produces the scrape. Either option works:
  - **(a) Convert the saved rendered rows.** A small script under third-party/tools/ writes `tbench/tbench-scrape-2026-12-26.json` from `rendered-v41-rows.txt`: header row plus 63 rows, `scrapedAt: "2026-12-26T23:20:35.777Z"`, `finalUrl`, and a `captureMethod` saying it is rebuilt from the saved rendered rows, naming that file's sha256 dc381b59…. Run it twice for byte identity, and test that the row count is 63 and every rate equals the payload's to one decimal.
  - **(b) Re-scrape.** Run a fresh rendered scrape (`npm run capture:tb4` or the built-in browser) and save it with its hash. This is a non-AA read, so the cutoff does not move, and O60 passes while the board's last update (2026-12-22) is before the cutoff day.
  - Then name that file in the WBS 3 table, 3a and 3c, state the pin instant literally, and correct the §1 "refresh:external" evidence cell. I recommend (a), since it keeps every non-AA capture on 2026-12-26.

**Checked with no objection**

- **Versions and ids:** `METHODOLOGY_VERSION` 3.11.0 → 3.12.0; the `v3130` history key follows the existing `v3100`–`v3120` pattern; the cohort is 41 with 12 new ids.
- **Clocks:** a 2026-12-31 build sits inside the 7-day inventory bound (2027-01-02T22:54Z), the O59 30-day window, and the 7-day price, freshness and O38 search clocks. The Cognition re-capture in 3d is correctly a new capture, not an O68 re-read.
- **E370 stubs:** GPT-6.2 Astra (max) and GPT-6.1 Sol (max) have tbench.ai rows that can fill Terminal-Bench as a non-AA gap fill (value_v3.py:236); that is consistent with "no AA-sourced leaf or cost", and with no cost they stay listed.
- **Execution order:** red-first tests are named for each behaviour change. The a15 guard, rehearsal validity per UTC day, the two recovery flags and the pinned regen after the stamp are coherent.
- **Owner decisions:** none is changed. E367, E372, E373, E378, E379 and the v4 stay are recorded with choice, reason and alternative, and none needs a card (reversible, no cost, no scope change).
- **Tiers:** none looks wrong.

**Tally:** Critical 0 · High 0 · Medium 0 · Low 1 (total 1).

<!-- tool calls: {"bash": 24} -->
