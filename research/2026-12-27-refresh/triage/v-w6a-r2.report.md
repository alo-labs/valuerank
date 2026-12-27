# Verifier report — WBS 6a, V-loop round 2 (spec draft r249, fixer round)

Verifier: Ember 1.1 Max (pinned). Contract: PLAN.md rev 50, WBS 6a.
Round-1 record (binding): `v-w6a-r1.report.md` (executor PASS with F1 Medium
carried, F2–F5 Low) and `t-w6a-r1.report.md` (all five accepted; F1 Medium
**fix-now**, not deferred). Fixer report checked (not trusted):
`triage/f-w6a.report.md`. Live tree read-only except this report; all
probes/mutations in a real copy under `/private/tmp/vw6a2/tree/` (rsync copy,
no symlinks), deleted at the end. `draft-r249.md` was **not** rendered (7.2a
does that) and does not exist in the real tree. Light tests only.

## 1. Accepted fixes landed exactly as specified (r1 F1, F3, F4, F5)

| R1 item | Triager-specified fix | Landed text (verified) | True against data / reads correctly |
|---|---|---|---|
| F1 Medium | L55 `{{name:gemini-4-carbon}} has no Plan row` → `such a configuration has no Plan row` (+ cohort guard test) | `draft-r249.src.md:55`: "such a configuration has no Plan row in the max-effort ranking, where it stays ranked on the API basis, and shows no indicative Plan figure beside the AI Coding Daily ranking (ranked configurations without a Plan row: {{fig:max.planNotRankedNames}} … {{fig:aicd.planNotRankedNames}} …)". `gemini-4-carbon` absent from whole file; no `{{name:…}}` placeholder remains anywhere in the file (r248 had exactly one, this one). | `aa/cohort.json`: 41 configurations, no `gemini-4-carbon`. Grammar: singular generic after the colon is correct against the antecedent "configurations of providers and models without one … are not ranked on the Plan basis (O224 …)", and the parenthetical already gives the live per-ranking lists, so no information is lost. ✔ |
| F5 Low | L53 "routes admitted under E371" → "routes created under E371" | `draft-r249.src.md:53`: "the Claude 5.6 routes created under E371 are labelled user assumptions, not controlled measurements, and the Ember clones under E372 likewise." ("admitted under E371" absent). | Registry confirms the routes exist and are assumptions: 27 `claude-{opus,sonnet}-5-6-*-common-wokey-assumption` routes in `data/plan_cost_routes.json`, all `valueMultipleKind: user_assumption`, `sourceEvidenceClass: owner_admitted_gateway_median`. Parallel E372 clause reads correctly. ✔ |
| F4 Low | L59 "(the meterDenominations read at the 2026-12-26 registry)" → "each plan's meterDenominations entry in the registry, checkedOn 2026-10-30" | `draft-r249.src.md:59`: "every ChatGPT and Claude plan in the registry meters tokens (each plan's meterDenominations entry in the registry, checkedOn 2026-10-30)". Old date phrase absent. | `data/plan_cost_routes.json` `evidencePolicy.meterDenominations`: ChatGPT Plus / Pro 100 / Pro 200 / Pro 500 and Claude Pro / Max 5x / Max 20x are all `denomination: tokens`, each `checkedOn: 2026-10-30`. The claim no longer depends on the worktree registry's `asOf`. ✔ |
| F3 Low | L95 present-tense O223 sentence → past tense ("At O223 the route pooled … Gemini 4 Neon ranked on it and left…") | `draft-r249.src.md:95`: "At O223 the route pooled the controlled pair, and Gemini 4 Neon ranked on it and left the not-ranked list; the cell's own value pooled all three readings' weekly values at O223, so the two multiples differed then (… the route's 27.93× against the cell's 26.85× over all 3 admitting reports, at O223)". "ranks on it" / "leaves the not-ranked list" absent. | Past tense now matches the dated O223 bullet and the neighbouring "differed then" clause; the 26.85× figure stays only as dated O223 history, per PLAN 6a. ✔ |

All four edits are byte-for-byte the Triager's specified replacements.
No decided r1 objection is re-raised below without new evidence.

## 2. Tests: green in real tree; revert mutations in copy

Real tree: `.venv/bin/python -m pytest -q tests/test_draft_r249.py` → **12 passed**.
Copy tree: green 12 passed; interim lint reproduced independently
(filtered 29 cohort ids present in v3.13.0 `data/scores.json`,
`release_day` 2026-12-17) → **0 problems**, matching the fixer report.

Reverting mutations applied one at a time in `/private/tmp/vw6a2/tree/`:

| Mutation | Result |
|---|---|
| F1: restore `{{name:gemini-4-carbon}} has no Plan row` | **2 failed** — `test_every_name_placeholder_id_is_in_the_dec27_cohort`, `test_f1_departed_carbon_sentence_is_generic`. Red ✔ |
| F3: restore "The route pools … ranks on it and leaves…" | `test_f3_o223_subset_pooling_is_past_tense` failed. Red ✔ |
| F4: restore "read at the 2026-12-26 registry" | `test_f4_…checked_on_not_unrecorded_date` failed. Red ✔ |
| F5: restore "routes admitted under E371" | `test_f5_e371_routes_are_created_not_admitted` failed. Red ✔ |
| F2: remove "AutomationBench-AA v1.5 (100 tasks" | `test_f2_pinned_facts_present` failed. Red ✔ |
| F2: insert `{{max:diagnostics.workloadCrossCheck.attemptCheck.tau\|.2f}}` at L117 | `test_f2_pinned_facts_present` failed. Red ✔ |
| F2: remove `{{fig:evidence.subsetPooledRoutes}}` | `test_f2_pinned_facts_present` failed. Red ✔ |
| F2: FrontierPhysics-54 assert | **Stayed green — see Round-2 F1 below.** |

Restored copy re-verified green (12 passed) before deletion. The fixer's
red report (5 failed / 7 passed on pre-fix text, F2 asserts already true)
is consistent with these mutations.

### Round-2 F1 — Low: FrontierPhysics-54 assert does not go red under exhaustive removal

Evidence: `tests/test_draft_r249.py:139` asserts
`re.search(r"FrontierPhysics[^|\n]{0,80}\b54\b", body)`. Removing the single
exact string "FrontierPhysics 54" (L43) stays green via the other mentions
(L71, L85, L108) — acceptable redundancy. But removing **every** task-count
54 (regex-substituting all `FrontierPhysics…54` to `XX`) also stayed green:
L108's "FrontierPhysics XX (sampling n = 54, …)" still satisfies "a 54 within
80 chars of FrontierPhysics". So the assert pins the sampling-n, not the
54-tasks claim the Triager specified ("FrontierPhysics 54 tasks").
The draft text itself is correct (54 tasks at L43, L71, L85, L108), hence Low.
Minimal fix: replace the regex with the exact prose at L85,
`"FrontierPhysics (54 tasks" in body` (optionally plus a second pin).
Fix at 7.2a/O209 alongside the other test pins; not a draft defect.

## 3. No other change to draft-r249.src.md versus round-1 state

Line-by-line diff of current `draft-r249.src.md` against `draft-r248.src.md`
(both 184 lines): changed lines are exactly the r1 verifier's list —
1, 28, 34, 42, 43, 44, 47, 53, 55, 58, 59, 63, 69, 71, 75, 76, 79, 80, 82, 85,
87, 92, 95, 108, 116, 117, 158, 162, 184. The fixer's four lines (53, 55, 59,
95) are a subset of that r1 set, so **no line outside the r1 change set was
touched**; combined with the fixer's pre-edit-copy diff (4 insertions /
4 deletions on those lines only) and spot-checks that r1 wordings elsewhere
are intact (L43 spelled counts, L85 CritPt reword, L117 max side, L162 banded
split), there is no evidence of any additional edit. `draft-r248.src.md`
untouched; `draft-r249.md` still absent; `data/figures.json` untouched.
Tests file: 6 r1 tests + 6 appended round-1-fix tests = 12, matching the
fixer's "~55 new lines appended".

### Round-2 F2 — Low (carried, not a fixer defect): perplexity artifacts are stale pre-fix copies

Evidence: `perplexity/draft-r249.md` still contains
`{{name:gemini-4-carbon}}` and "routes admitted under E371" (generated
source→source at r1); it does not contain the fixed L55 wording. The fixer
correctly stayed within the Triager's scope (draft lines + test file), and
r1 §6 already mandates regeneration from the **rendered** draft at 7.2a.
Minimal fix: none now — 7.2a must regenerate `perplexity/draft-r249.md`
(`review_copy.py`) and `perplexity/changes-r249.md` (`changed_text.py`,
rendered r248→r249) and must not let O209 read the stale copies. Recorded
here so the staleness is not mistaken for a missed fixer edit.

## 4. Full-body re-scan against PLAN WBS 6a acceptance

- **Placeholders.** Body above `## Revision history` (file L182): 374
  placeholders (240 `fig:`, 58 `max:`, 54 `aicd:`, 14 `absent:`, 6 `common:`,
  2 `top:`), **0 `name:`**. Every `{{name:}}` id question is now vacuous and
  the cohort guard test pins it. All 161 unique `fig:` paths statically
  resolve to keys the build generates (`draft_figures.py` names/figures
  code); in particular `{{fig:evidence.subsetPooledRoutes}}` is produced by
  `subset_pooled_routes(routes, planAllowanceCells)` and
  `{{fig:max|aicd.planNotRankedNames}}` per track. Per-track weight figures
  match `quality.LEAVES` keys per track (common has no
  livebench2Overall/argoBench/aiCodingDaily and the draft never asks for
  them there; aicd asks argoBench, max asks livebench2Overall — both buildable).
  No figure is claimed that the build cannot produce.
- **Scoped tau placeholders (carried 7.2a checks, pre-existing).** The max
  side at L117 correctly uses `status|str` + `n|int` with "cannot be
  computed" and no `attemptCheck.tau` (pinned by F2 assert, mutation-red
  above). Remaining `tau|.2f` placeholders are unchanged r1-era text: aicd
  `workloadCrossCheck.tau` / `.attemptCheck.tau` (L117; build produces them
  via `value_v3.py:3131-3132`, tau is None below the 8-row floor,
  `diagnostics.py:16` — 7.2a must confirm the aicd panel is ≥8/non-None on
  rehearsal scores, as r1 already required) and max
  `frontierCodeCrossSource.tau` (L34; `agreement` default min_rows=3 over
  cohort rows). Neither was introduced or altered by 6a or the fixer; noted
  here only so 7.2a's checklist carries them.
- **Bans / identities still hold.** `657`, case-sensitive
  `automationBenchPartialScore` / `frontierCode20`, all 13 banned literals
  (incl. "fills none today", "labels are issued again", "v5 board is draft
  data", "runs v4 only on request", "excluded because it overlaps") absent;
  CritPt appears only raw/unscored; Index v5.1.1 at chart (:28), basket (:42)
  and Terminal-Bench (:76) statements (test-pinned). Interim lint 0 problems
  (§2) covers the no-placeholder "today" sentences; remaining "today"
  occurrences are placeholder-bearing or the r1-verified still-true set
  (L19, L23 E61, L34 scoped provider-claimed "today none", L100, L108 S1M,
  L133, L137). Departed-model **id forms** (opus-5-5, sol-medium, luna-xhigh,
  haiku-5-5, gemini-4-carbon, old muse-ember) are all absent from the body;
  surviving display-name mentions (Opus 5.5, Haiku 5.5, Gemini 4 Carbon) sit
  only in dated-history, naming-example or left-cohort sentences (L38, L47,
  L51, L53, L55 dated searches, L58–59, L162) — same classification as r1 §7,
  no new undated present-tense departed claim found. The L55 carbon sentence
  was the sole exception and is fixed.
- **E367–E379 reflection.** Body carries E367 (FrontierPhysics 54, new key,
  CritPt raw), E368 (AutomationBench-AA v1.5, 100 tasks,
  `automationbenchPartialScore`), E369 (`frontiercode20`), E370 (five stubs /
  Cognition fill, L34), E371/E372 labels (L53, now "created"), E377 (banded
  record, L58/L162), E379 (O127-counting sentence + `subsetPooledRoutes`
  figure, L95) and E376 in substance (L79 dated sixth-column exclusion with
  leaf label kept; token only in the revision-history line). PLAN 6a scopes
  the draft body to E367–E370 + E379 (E373/E374/E375/E378 are docs-lane /
  WBS 4.3 route work); accordingly no E373/E374/E375/E378 token appears in the
  body and none is required there — the neighbouring generic sentences
  (LiveBench release, freshness check, OpenCode Go) are unchanged and
  placeholder-driven. Nothing r1 missed found here.
- **L95 siblings (noted, not scored).** The same O223 bullet still uses
  present tense for standing-rule consequences ("they pool (E102)",
  "GPT-6.2 Sol leaves the O45 assumption", "is disclosed beside … (O219)").
  The Triager narrowed F3 to the one narrative sentence, and the siblings
  read as generic rule statements (E102/O219) rather than O223 history, so
  this is not re-raised as a finding; O209 may past-tense them for polish.

## Adequacy and score

The fixer landed all five accepted items byte-for-byte as specified, with
data-true replacements (cohort, registry checkedOn, E371 routes verified
above), an honest red→green sequence that I reproduced mutation-by-mutation,
the interim lint at 0, and no writes outside the four draft lines + test
appendix. The r1 Medium (F1) is genuinely closed — guard test included and
mutation-red. Two Lows remain, neither a draft-text defect: the
FrontierPhysics-54 assert's sampling-n loophole (Round-2 F1) and the
knowingly stale perplexity copies due for 7.2a regeneration (Round-2 F2).

**Fixer score: 4/5** — deducting one for the F2a assert not meeting the
Triager's "54 tasks" pin under exhaustive-removal mutation.

**Bottom line: PASS**
