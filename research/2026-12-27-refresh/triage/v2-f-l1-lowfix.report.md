# Verifier Report — re-verification of Low fix `f-l1c-lowfix` (`v2-f-l1-lowfix`)

## Verdict: **PASS**

Report written to `run/v2-f-l1-lowfix.report.md`. No repository files edited.

| Check | Result |
|---|---|
| (1) Description no longer claims 8 fields exact/complete; 7 provenance keys named unchanged | **PASS** — lines 40–46 now read “value-bearing … subfields that change with a new week” + “The provenance keys `id`, `sourceUrl`, `archive`, `comparability` (and `feeNote`, `note`, `planVariant` on non-Wokey items) stay unchanged.” |
| (2) Union recomputed (`python3 -I`, `r['routes']`, 239 routes / 13 items) = 8 + 7; Wokey lacks exactly `feeNote`/`note`/`planVariant` | **PASS** — union is the 15 keys; `named8+7 == union: True`, extra/missing `[]/[]`; the 3 Wokey items each carry 12 keys, lacking exactly those three. |
| (3) 8-field update list unchanged & consistent | **PASS** — lines 73–75 identical list/order to description site and pre-fix file. |
| (4) Only that hunk changed | **PASS** — file untracked (empty `git diff` as before); `diff -u /private/tmp/wbs5-neighbours.md.orig` shows exactly one hunk (@@ -37,10 +37,13 @@), matching the fixer report. |
| (5) Earlier checks 2 & 3 still hold | **PASS** — L1/L3 markers intact (line 116 unquoted “find your frontier”, line 117 single quote; lines 51/64 `~$925/mo … computed $923`); old `observer,reportedFigure` absent; data files clean. Remaining `reportedFigure`/`weeklyEquivalentUsd` only at lines 30–31 and 79, both `plan_allowance_measurements.json` clauses; all 14 measurement rows verified to carry both keys, both absent from route union. |

**Objections:** none.

<!-- tool calls: {"ctx_read": 4, "bash": 7, "write": 1} -->
