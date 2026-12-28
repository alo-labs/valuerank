# Verifier report — WBS 3-0 (tbench scrape rebuild)

**Verdict: PASS** — no blocking objections.

Plan item read verbatim at `research/2026-12-27-refresh/PLAN.md:230-242` (rev 50): tested `third-party/tools/rebuild_tbench_scrape.py` writes `tbench/tbench-scrape-2026-12-26.json` from `rendered-v41-rows.txt` with `rows[0]` = the 7-cell header plus 63 rendered rows, `scrapedAt` `2026-12-26T23:20:35.777Z`, `finalUrl` `https://www.tbench.ai/?version=4.1`, `captureMethod` naming the rendered file's sha256 (`dc381b59260c43c4…`); red test asserts 63 rows, 7 cells passing `parse_rate`/`parse_cost`, and rate ± half-width within `0.05 (+1e-9)` of `rows-v41.json` on key `(f"{model} ({effort})", agent)` with no `round(x, 1)`; two runs byte-identical; output sha256 recorded in `capture.json`.

## Evidence (all re-run independently, read-only on the repo)

**1. Committed test green**
```
$ /Users/shafqat/projects/valuerank-refresh/.venv/bin/python -m pytest research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py -q
...                                                                      [100%]
exit=0
```
(3 passed.)

**2. Determinism — rebuilt twice in a temp copy, never touching the repo output**
Temp tree `/private/tmp/w30verify.RVUUHe/research/2026-12-27-refresh/third-party/` (rendered rows + payload + test + script copied; run with `python3 -I`):
```
run1: edb7d18aa431c738c4d7f9ef358de64cb747e48c5e8303fda7ec2b444ef6d8ad
run2: edb7d18aa431c738c4d7f9ef358de64cb747e48c5e8303fda7ec2b444ef6d8ad
run1==run2 byte-identical; temp==committed byte-identical (cmp clean)
committed: edb7d18aa431c738c4d7f9ef358de64cb747e48c5e8303fda7ec2b444ef6d8ad
```
Matches `capture.json` → `rebuiltScrape.sha256` exactly. Script has no time/random/environ inputs (grep: none) — literals only.

**3. Independent payload cross-check (verifier's own code, `parse_rate`/`parse_cost` from `valuerank.build_tb4`)**
```
payload rows 76; unique (model (effort), agent) keys 76, dupes []
output data rows verbatim == rendered-v41-rows.txt split on '|' : True (63 lines, 0 empty)
matched=63 misses=[] max_rate_diff=0.05000000000000426 max_hw_diff=0.050000000000000266 tol=0.050000001
(model,agent) groups in payload: 63
best-per-group keys 63; best-not-rendered []; rendered-not-best []
groups with tied max accuracy: []
```
So all 63 rendered rows hit a payload row within tolerance (the two max diffs are the expected 0.05 rounding cases with float noise, inside `0.05+1e-9`), and no row that should render is missing: rendered = exactly the best-effort row of each of the 63 `(model, agent)` groups (the 13 non-rendered payload rows are non-best efforts of Fable 5.1 / Opus 5 / GPT-6 Astra / GLM-5.3-Flash, all `status: display` in the payload but superseded by their group's best effort — verified, no ties).

**4. Output fields/shape literals**
```
keys ['rows','scrapedAt','finalUrl','captureMethod']
scrapedAt 2026-12-26T23:20:35.777Z
finalUrl https://www.tbench.ai/?version=4.1
captureMethod rebuilt from the saved rendered rows in rendered-v41-rows.txt (sha256 dc381b59260c43c4f5f1e1ae2b1d55d85ff517b28acdbe61a4970d00a2c5fb53); …
rows 64 (header + 63); header exactly ["RANK","MODEL","AGENT","RESOLUTION RATE","RELEASE DATE","TOKENS","COST"]; all rows 7 cells
rendered file sha256 (shasum): dc381b59260c43c4…a4970d00a2c5fb53 — full hash present in captureMethod ✓
```

**5. Test fails without the script (red reproduced)**
In the temp copy with test + inputs but **no** script/output:
```
FFF — 3 failed: AssertionError: rebuild script does not exist yet: …/tools/rebuild_tbench_scrape.py
```
After copying the script in and running once, the same temp test: `3 passed`. The test would not pass on a missing script; its `_load_output` guard fires first (plan: "it fails before the script exists" ✓). Test source contains no `round(x,1)` comparison (only the docstring mention); tolerance is `0.05 + 1e-9` on the stated key.

**6. `build_tb4.py` unchanged; output parses through its reading code**
```
$ git diff -- valuerank/build_tb4.py | wc -l   → 0
```
It has no standalone scrape-reading function (only `main`, `parse_rate`, `parse_cost`; the header/row validation is inline in `main` at :65-78), so I exercised that exact read-only validation on the committed file: header equality (:66), 7-cell check, `int(rank)`, `parse_rate`, `parse_cost` for all 63 rows → `OK for 63 rows`. (`main` itself was not run — it writes `data/tb4.json`; that's out of read-only scope and is WBS 3c's step.)

**7. `capture.json` — one added field only**
```
$ git diff -- research/2026-12-27-refresh/third-party/tbench/capture.json
@@ -44,5 +44,12 @@
-  "note": "…only with a cutoff on or after 2026-12-23."
+  "note": "…only with a cutoff on or after 2026-12-23.",
+  "rebuiltScrape": { "file": "tbench-scrape-2026-12-26.json",
+    "sha256": "edb7d18a…f6d8ad", "builder": "tools/rebuild_tbench_scrape.py",
+    "sourceFile": "rendered-v41-rows.txt", "sourceSha256": "dc381b59…fb53" }
```
Only the trailing comma on `note` plus the new `rebuiltScrape` object; both hashes verified against `shasum -a 256` of the actual files. Owned-file status is exactly as expected (`M capture.json`, `??` for the script, test, scrape, and notes); other dirty files in the worktree (`parse_aicd.py`, aicd JSONs, `subagent-model-scores.csv`, aa/triage additions) belong to parallel lanes, not this item.

## Non-blocking observations

- **Low (informational, no fix required by 3-0's wording):** the committed test asserts only the rendered → payload direction; the reverse completeness (best-effort payload row per `(model, agent)` group is rendered) was verified by me above but is not asserted in the test. If a future editor wants it locked in, add that one assertion to `test_rendered_rows_match_payload_within_tolerance` in `test_rebuild_tbench_scrape.py`. The plan's red-test sentence specifies exactly the direction the test implements, so this does not affect the verdict.
- Executor deviation (bare `python3 -m pytest` has no pytest on this Mac; repo `.venv` used) is immaterial: the mandated `.venv/bin/python` invocation above passes as-is.

**Verdict: PASS.**

<!-- tool calls: {"ctx_read": 9, "bash": 10, "read": 2, "ctx_ls": 2} -->
