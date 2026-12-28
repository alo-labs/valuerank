**Done — all three Low objections fixed in `research/2026-12-27-refresh/plan/opencode-go/` only. No verdict, route, report record, archive or MANIFEST changed.**

### 1. O2-residual (wording)
- **Files/symbols:** `stage3/research_report.md:36,39`; template `stage3/write_support.py:105` (`Files["research_report.md"]` literal).
- **Before (grep proof):**
  ```
  research_report.md:36 …every quote below was checked as an exact substring of its archived copy.
  research_report.md:39 …Quotes were verified as substrings … (11 of 11 after one correction…)
  write_support.py:105 …(same two phrases in template literal)
  ```
- **Fix:** wording now matches what `check_deliverables.py:257-266` actually verifies and the accepted `stage3/README.md:5` phrasing: *“checked against its archived copy (10/11 raw-exact; the 11th, the Bluesky rename quote, is JSON-escaped in the raw bytes and exact against the parsed post text, see README.md)”* / *“10/11 raw-exact … 11th exact against the parsed text after JSON unescaping, see README.md”*.
- **After:** `grep "exact substring of its archived\|11 of 11"` → **no matches** in either file.
- **Regeneration:** `python3 -I write_support.py` in `stage3/` → `wrote 12 stage-3 support files`; `research_report.md` md5 identical before/after (`22d49ae8…`), i.e. generated file is byte-for-byte the template output (only `handoff.md` “Written” timestamp advances, as in prior verification).

### 2. O4-masking (mutation D)
- **File/symbol:** `check_deliverables.py` ~224-235, per-occurrence loop over `0 eligible`.
- **Red:** temp copy at `/private/tmp/ox3/research/2026-12-27-refresh/plan/opencode-go` (same relative depth: `plan/freshness` + `aa/cohort.json` copied so imports/hashes resolve; baseline exit 0). Appended to `stage3/research_report.md`: `0 eligible reports; later 0 eligible reports among reached venues` → `python3 -I check_deliverables.py` **exit 0**, check PASS (first occurrence borrowed the later bound).
- **Fix:** bound search window now ends at the next `0 eligible` occurrence, the next `;`/`|` segment separator, or end of line (whichever first), capped at 120 chars.
- **Green:** same mutation → **exit 1**, `FAIL … [stage3/research_report.md:66]`.

### 3. O4-coverage (mutation E)
- **File/symbol:** `check_deliverables.py` `_stage3_texts` list.
- **Red:** appended `0 eligible reports.` to `stage3/scope.md` in temp copy → **exit 0**, check PASS (file omitted).
- **Fix:** added `scope.md`, `outline.md`, `triangulation.md`, `queries.md` to `_stage3_texts`.
- **Green:** same mutation in `scope.md` → **exit 1** `[stage3/scope.md:11]`; additionally verified in `triangulation.md` → **exit 1** `[stage3/triangulation.md:9]`.

### Green (real folder)
```
python3 -I …/plan/opencode-go/check_deliverables.py
structural failures: 0; substantive failures: 0   (exit 0)
```
including `stage3 README states 10/11 raw-exact (+ normalization note) PASS`.

**Deviations:** none from the three prescribed fixes. One procedural note: the first temp-copy attempt lacked `plan/freshness/archive/` and exited 1 for an unrelated missing-file reason; discarded and redone with full relative depth, after which baseline was exit 0 and D/E were true behavioural reds.

**Open questions:** none.

<!-- tool calls: {"ctx_read": 1, "bash": 12, "ctx_ls": 1, "edit": 2} -->
