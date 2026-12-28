# Verifier report — WBS 5 (neighbour watch), ValueRank v3.14.0 refresh

**Verdict: PASS** (3 Low objections, none blocking)

## Acceptance checked

Plan WBS 5 verbatim (`research/2026-12-27-refresh/PLAN.md:375-376`):
> "5. **Neighbour watch (low)** — RemakeBench, Wokey weekly, BenchLM, Klu, SuperCLUE; when a change is found, update positioning copy, named neighbours and plan_allowance_measurements together; a new Wokey week that would change O235 figures is raised as a decision."

Brief (`/Users/shafqat/projects/valuerank-lanes/run/w5-neighbours.md`): five neighbours, plain HTTPS, per-neighbour URL + UTC fetch time + paraphrase (≤1 quote <15 words) + change since recorded state + exact field needing update; Wokey new-week/O235 statement; change no file except the note; Orchestrator applies changes.

Owned file exists and is the only WBS-5 file changed: `research/2026-12-27-refresh/notes/wbs5-neighbours.md`, 150 lines, sha256 `cbaed8ed8334549ed2c8cd249643f4ab9bd756f8018c671c6c3582204e2ce569`. All five sections present (RemakeBench, Wokey, BenchLM, Klu, SuperCLUE), each with URLs, UTC times (`2026-12-27T07:28:26Z`–`07:28:44Z`, 13 timestamps), HTTP codes, change-vs-recorded-state, and update disposition. BenchLM exact error recorded: `HTTP Error 404: Not Found` for the guessed `/best-value` path, with no claim drawn from it.

## Evidence (re-run by Verifier)

**Recorded state verified against files:**

- `grep -n NEIGHBOURS valuerank/positioning.py` → `NEIGHBOURS` (:29) names only Artificial Analysis, BenchLM/list-price aggregators, and "Wokey and RemakeBench"; Klu and SuperCLUE absent — as the note states.
- `data/plan_allowance_measurements.json` (sha256 `c29c47dd…6570`): RemakeBench Max 20x `about $2,155 per week`, window 2026-09-24–10-01, reportDate 2026-09-25; ChatGPT Pro 200 `$1,532`, reportDate 2026-09-25, supersededBy Sept-29 change; Wokey rows Pro $205/49 accts (44.4167x), Max 5x $785/10 accts, Ultra $1,974/25 accts (42.77x) — all exactly as the note's "recorded state" describes. BenchLM/Klu/SuperCLUE counts in that file: 0 each.
- `data/plan_cost_routes.json` (sha256 `2eb86239…75cc`): `sourceEvidence.wokey-2026-12-14` and routes `claude-pro/max5x/max20x-wokey-o235` with `valueMultiple` 44.4167 / 34.0167 / 42.77 — matches the note.

**Arithmetic re-checked:** `.venv/bin/python -c` → Pro new `213*52/12/20 = 46.15` (≈46.2x), Ultra new `2045*52/12/200 = 44.31` (≈44.3x) — note's O235 impact figures correct; Max 5x unchanged claim consistent with recorded $785.

**Live spot-checks (2 pages, within limit):**

```
$ curl -sS https://wokey.ai/claude-pro-vs-max   → HTTP 200, 108787 bytes
  "Data updated 2026-12-21", "$213" present, week "2026-12-14/2026-12-21" present,
  generatedAt 2026-12-27T02:23:43.914Z  ← identical to the note's claim
$ curl -sS https://remakebench.com/capacity     → HTTP 200, 37637 bytes
  "$2,155", "$1,532", "25 September 2026" present  ← identical to the note's claim
```

The Wokey `generatedAt` match and RemakeBench figures confirm the fetch evidence is genuine, not invented. (Ultra $2,045, BenchLM, Klu, SuperCLUE live claims were not re-fetched — two-page limit; their recorded-state half was verified locally above.)

**Scope (no stray edits by this lane):** the specified `find … -newer …/w5-neighbours.md` lists parallel-lane files (automationbench WBS 1.1, tbench/aicd WBS 3/3-0, meta-meter WBS 4.0, `subagent-model-scores.csv`, triage copies). Nothing plausibly WBS-5-related except the owned note (`07:28:58Z`) and `triage/w5-neighbours.report.md`, verified byte-identical to the lanes report (`diff` → IDENTICAL; coordinator copy, as with w3/w4). `git status --porcelain` for `plan_allowance_measurements.json`, `plan_cost_routes.json`, `positioning.py` → empty (unmodified). Correctly, the Executor applied **no** Wokey update — per the brief the Orchestrator applies it; the note raises it as a decision with fields itemised, satisfying the plan's "raised as a decision."

**TDD:** no code/behaviour change; Executor labelled red/green "Not applicable" rather than inventing evidence. Consistent with the brief (evidence note only). No test file owned or changed.

## Objections

**[Low] Klu section has two quoted page fragments**, against "at most one quote under 15 words": `"find your frontier"` and `"Scores, leaderboards, and test methods"`. Evidence: quote-extraction over the note lists both in §4. Fix: unquote/remove `"find your frontier"` (keep paraphrase), retaining the single 5-word quote.

**[Low] Wokey update field names for `independentReports` are imprecise.** Note says `independentReports[].{observer,reportedFigure/window, weeklyEquivalentUsd}`; actual fields on `claude-pro-wokey-o235` are `weeklyMedianUsd`, `weeklyValueLowerUsd/UpperUsd`, `multiple`, `accounts`, `measurementWindow`, `reportDate` (`reportedFigure`/`weeklyEquivalentUsd` are the allowance-file field names). Evidence: python dump of the route above. Fix: replace with the exact subfield list (`weeklyMedianUsd`, `weeklyValueLowerUsd`, `weeklyValueUpperUsd`, `multiple`, `accounts`, `measurementWindow`, `reportDate`, `observer`) so the Orchestrator edits field-for-field.

**[Low] Pro monthly figure stated two ways without labelling sources:** §2 "Now" says `~$925/mo` (apparently the page's figure) while the impact calc computes `$213 × 52/12 ≈ $923`. Fix: label `$925` as Wokey's published rounding or align to `$923`.

No Critical/High/Medium objections. The three Lows are editorial; applying the two fixes above (plus the field-name correction) makes the note exact.

<!-- tool calls: {"ctx_read": 3, "bash": 10, "ctx_grep": 1} -->
