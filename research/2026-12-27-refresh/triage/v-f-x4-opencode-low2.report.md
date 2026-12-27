**Verdict: FAIL** (bounded, Low only). Report written to `/Users/shafqat/projects/valuerank-lanes/run/v-f-x4-opencode-low2.report.md` — the only file written; all probes were on `/private/tmp/vlow2` copies.

| Check | Result |
|---|---|
| (1) Objections at every site | **FAIL** — O1 PASS, O3 PASS, `README.md:58` PASS; O2 survives, O4 partial |
| (2) Bound semantics vs stage1/search-log | **PASS** — Reddit/X/LINUX DO always marked *unreachable*, never listed as reached |
| (3) Checker exit 0 + non-vacuous O4 mutations | **FAIL (split)** — exit 0 PASS; both required mutations fail as required, but unbounded-first masking + `scope.md` coverage hole still pass |
| (4) Regeneration byte-identical, no stale overwrite | **PASS** — 11/12 identical, `handoff.md` only `Written` timestamp; HEAD templates already faithful |
| (5) No verdict/route/archive change; MANIFEST shas | **PASS** — 94/94 recompute, archives/MANIFESTs unchanged vs HEAD, `existingRoute` identical (low2 didn't touch `reports.json`, mtime 19:11) |
| (6) Scope confined to `plan/opencode-go/` | **PASS** |

**Objections (all Low, exact fixes in report):**
- **O2-residual:** `stage3/research_report.md:36,39` (+ template `write_support.py:105`) still claim every quote is an exact raw substring / “11 of 11” — a named stale site the fixer’s `substring-verified` grep couldn’t see.
- **O4-masking:** `check_deliverables.py:224-228` — an unbounded first `0 eligible` borrows a later bound on the same line (my mutation D exits 0). Fix: bound search window must end at the next occurrence/segment end.
- **O4-coverage:** `_stage3_texts` omits `scope.md/outline.md/triangulation.md/queries.md` (mutation E exits 0).

Fix those three wording/checker items, then re-verify (1) and (3) only.

<!-- tool calls: {"ctx_ls": 2, "ctx_read": 9, "read": 5, "bash": 24, "write": 1, "edit": 1} -->
