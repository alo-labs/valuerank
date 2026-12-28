# Verifier Report — Low doc fix `v-w5 L2` (`f-l1-lowfix`)

## Verdict: **FAIL** — Low only

Check (1) fails on the stated union criterion; checks (2) and (3) pass. The Executor applied the brief's mandated 8-field replacement exactly — this verdict is against that list itself, not an Executor deviation.

## Checks

### (1) `independentReports[]` field list vs actual keys — **FAIL (Low)**

Command (run with `python3 -I`):
```python
import json
data=json.load(open('data/plan_cost_routes.json'))
union=set()
for r in data['routes']:            # 239 routes, 13 independentReports items
    for item in (r.get('independentReports') or []):
        union|=set(item.keys())
```
Output:
```
ALL union (15): ['accounts','archive','comparability','feeNote','id','measurementWindow',
 'multiple','note','observer','planVariant','reportDate','sourceUrl',
 'weeklyMedianUsd','weeklyValueLowerUsd','weeklyValueUpperUsd']
```
Note lists (lines 40–43 and 70–72, identical):
```
weeklyMedianUsd, weeklyValueLowerUsd, weeklyValueUpperUsd, multiple,
accounts, measurementWindow, reportDate, observer        # 8 fields
```
Comparison:
```
invented in note list (not in union): []                                  # good — no invented keys
union minus note list (omitted): ['archive','comparability','feeNote','id','note','planVariant','sourceUrl']
```
Even scoped to Wokey items only (`wokey-claude-{pro,max-5x,max-20x}-2026-12-14`, 12 keys each), the note omits `archive`, `comparability`, `id`, `sourceUrl`. Lines 40–41 claim these 8 are the “exact `data/plan_cost_routes.json` independent-report subfields” — under the union criterion that claim is false. (`feeNote`/`planVariant` occur only on non-Wokey items; `note` only on owner items — counts: `id`/`comparability`/`measurementWindow`/`multiple`/`observer`/`reportDate`/`sourceUrl` 13/13, `weeklyValueLower/UpperUsd` 12/13, `weeklyMedianUsd`/`accounts`/`archive` 3/3/5.)

### (2) Nothing else changed in the note — **PASS** (diff unavailable, no contrary evidence)

```
$ git ls-files -- research/2026-12-27-refresh/notes/wbs5-neighbours.md   → (empty)
$ git status --porcelain -- …/wbs5-neighbours.md                         → ?? (untracked)
$ git diff -- …/wbs5-neighbours.md                                        → (empty)
```
The file is untracked (created by the prior WBS5 lane, never committed), so `git diff` cannot attribute hunks — as the Executor disclosed. Substituting the available evidence:
- Executor's After block matches current lines 69–73 verbatim (`planLabel`, / `independentReports[].{weeklyMedianUsd, weeklyValueLowerUsd,` / …, `valueMultiple`, `notes`, `checkedOn`/).
- Prior Lows intact: L1 — line 113 `(find your frontier)` unquoted, line 114 single retained quote `"Scores, leaderboards, and test methods"`; L3 — lines 48 and 61–62 `~$925/mo (Wokey's own rounding; computed $923…)`.
- Old string absent: `grep -n "observer,reportedFigure" …` → exit 1.
- Data files untouched: `git status --porcelain -- data/plan_cost_routes.json data/plan_allowance_measurements.json` → empty. The 78 dirty worktree entries are other lanes' files (aa/tbench/meta-meter/tests/valuerank), none attributable to this fix.

Limitation: for an untracked file, “nothing else” rests on the Executor's before/after capture plus the intact L1/L3 markers above, not on a diff.

### (3) Remaining `reportedFigure`/`weeklyEquivalentUsd` mentions — **PASS**

`grep -n "reportedFigure\|weeklyEquivalentUsd\|independentReports\|weeklyMedianUsd"`:
```
30: `data/plan_allowance_measurements.json` fields `reportedFigure`,
31: `weeklyEquivalentUsd`, `window`, `reportDate` all stand.
41: subfields): `weeklyMedianUsd`, …
56: `claude-max20x-wokey-o235` (and their `independentReports`,
70: `independentReports[].{weeklyMedianUsd, weeklyValueLowerUsd, …}`
76: (`reportedFigure`, `weeklyEquivalentUsd`, `impliedMonthlyMultiple`, …
```
Both remaining mentions are in `plan_allowance_measurements.json` clauses (lines 30–31 §1; lines 75–77 `measurements[]`); none remains in any `independentReports[]` clause. Verified in that file (`python3 -I`): all 14 `plans[].measurements[]` rows carry both keys; in the route union both are absent (`reportedFigure in route union: False`).

## Objection

### [Low] Note's “exact” `independentReports` list is a subset — 7 union keys omitted
- **Evidence:** check (1) above — union = 15 keys, note lists 8, invented = none, omitted = `archive, comparability, feeNote, id, note, observer`… precisely `['archive','comparability','feeNote','id','note','planVariant','sourceUrl']`. This is the same 8-field list mandated by the original v-w5 objection, the v-l1 fix prescription, and brief `f-l1-lowfix.md`; all three called it “exact” without running the full-union comparison.
- **Exact fix:** At `wbs5-neighbours.md:40-43` **and** `:70-72`, replace the 8-field list with the full union:
  `` `independentReports[].{accounts, archive, comparability, feeNote, id, measurementWindow, multiple, note, observer, planVariant, reportDate, sourceUrl, weeklyMedianUsd, weeklyValueLowerUsd, weeklyValueUpperUsd}` ``
  (applying only keys present on the target item — Wokey items carry 12 of the 15). Acceptable alternative: keep the 8 as the *update-action* list at lines 70–72 but reword lines 40–41 from “exact … subfields” to “value-bearing subfields that change with a new week” and enumerate the omitted provenance keys (`id`, `sourceUrl`, `archive`, `comparability`; plus `feeNote`/`note`/`planVariant` on non-Wokey items) as unchanged. No other line needs to change; doc-only, no test needed.

## Summary
Executor compliance with the brief is complete (mandated replacement applied, checks 2–3 pass, measures grep clean). **FAIL solely on check (1)**: the mandated 8-field list does not match the 15-key union across all `independentReports` items. Apply the expansion/qualification above and this becomes PASS with a grep re-run only.

<!-- tool calls: {"ctx_read": 4, "bash": 14} -->
