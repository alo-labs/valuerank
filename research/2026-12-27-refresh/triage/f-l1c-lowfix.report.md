**Report — Low fix `wbs5-neighbours.md` (Verifier ACCEPTABLE ALTERNATIVE, Orchestrator's choice)**

**File/symbol changed:** `research/2026-12-27-refresh/notes/wbs5-neighbours.md` only, §2 “Route fields” description site (~lines 40–43). The 8-field update-action list at ~lines 70–72 (`independentReports[].{weeklyMedianUsd, … observer}`) is unchanged.

**Data verification (before edit):**
```
python3 -I -c (brief's command, adapted to dict shape r['routes'])
→ ['accounts','archive','comparability','feeNote','id','measurementWindow','multiple','note','observer','planVariant','reportDate','sourceUrl','weeklyMedianUsd','weeklyValueLowerUsd','weeklyValueUpperUsd']  # 15 keys
```
= 8 value-bearing + 7 provenance named below; extra/missing `[]/[]`. Wokey items (`wokey-claude-{pro,max-5x,max-20x}-2026-12-14`) carry 12 of 15 (no `feeNote`/`note`/`planVariant`), consistent with “on non-Wokey items”.

**Red / Green:** Doc-only change — no test per brief (no TDD test written; note this deviation from the generic TDD rule, mandated “Doc-only change: no test”). Verification script (`python3 -I`, assertions on wording + union equality) fails pre-edit on `value-bearing…/that change with a new week` absent and `exact … subfields` present; post-edit: `ALL CHECKS PASS`.

**Diff** (`cp … /private/tmp/wbs5-neighbours.md.orig` first; `diff -u` — sole hunk in file):
```diff
-- Route fields (exact `data/plan_cost_routes.json` independent-report
-  subfields): `weeklyMedianUsd`, `weeklyValueLowerUsd`,
+- Route fields (value-bearing `data/plan_cost_routes.json`
+  independent-report subfields that change with a new week):
+  `weeklyMedianUsd`, `weeklyValueLowerUsd`,
   `weeklyValueUpperUsd`, `multiple`, `accounts`, `measurementWindow`,
-  `reportDate`, `observer`.
+  `reportDate`, `observer`. The provenance keys `id`, `sourceUrl`,
+  `archive`, `comparability` (and `feeNote`, `note`, `planVariant` on
+  non-Wokey items) stay unchanged.
```

**Acceptance:** description site no longer calls the 8 fields exact/all ✓; provenance keys named as unchanged ✓; union = 8 + 7 ✓; nothing else changed ✓.

**Deviations:** none beyond doc-only/no-test as mandated. No commit/push/branch operations. **Open questions:** none.

<!-- tool calls: {"ctx_read": 2, "bash": 4, "edit": 1} -->
