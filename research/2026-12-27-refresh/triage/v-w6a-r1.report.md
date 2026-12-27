# Verifier report — WBS 6a, V-loop round 1 (spec draft r249)

Verifier: Ember 1.1 Max (pinned). Executor: w6a (Ember Max, high tier).
Contract: PLAN.md rev 50, WBS 6a (lines ~381–425), E-table E367–E376/E378/E379,
revisions 31–40 notes on 6a, acceptance criterion (~line 538).
Brief: `/Users/shafqat/projects/valuerank-lanes/run/w6a.md` (read via bash; outside ctx jail).
Executor report checked (not trusted): `research/2026-12-27-refresh/triage/w6a.report.md`.
Live repo read-only; all writer probes in real copies under `/private/tmp/vw6a/`
(copy tree with `valuerank/`, drafts, `data/*.json`; no symlinks). Light tests only.

## 1. Diff r248 → r249

Word-level alignment of the two sources: **29 changed lines** —
1, 28, 34, 42, 43, 44, 47, 53, 55, 58, 59, 63, 69, 71, 75, 76, 79, 80, 82, 85, 87,
92, 95, 108, 116, 117, 158, 162, 184. Every change the executor report lists is
present at the stated line (verified line-by-line against the report's list;
L1 is the title r248→r249, implied by "copied from r248, title → r249").
No other line differs: **no unlisted substantive change found**.

`draft-r248.src.md` is untouched (`git status`/`git diff HEAD` empty for it).
Revision-history line appended at end of L184: "r249 (v3.14.0, 2026-12-27
refresh): … (E367, E368, E369, E370, E377, E379, O230, O236, E376)" — present,
correct placement after the r248 entry.

New factual claims and their supporting file under `research/2026-12-27-refresh/`:

| Claim (r249) | Support |
|---|---|
| Index v5.1.1 current; 2026-12-17 capture was v5.0.2 (:28, :42, :75, :76, :162) | `aa/aa_frontier_capture.json` `comparison_to_previous_capture.previous_inventory` = "captured 2026-12-17T04:41:09Z (Intelligence Index v5.0.2)"; PLAN "What changed" (v5.1.1) |
| AutomationBench-AA v1.5, 100 tasks, `automationbenchPartialScore` (:28, :43, :82, :108) | `aa/automationbench-v1.5.md` (archived eval page, quoted 100-task sentences, sha256 recorded) |
| FrontierPhysics 54 tasks, `frontierphysics`, key `frontierPhysics`, CritPt raw/unscored (:28, :42–44, :58, :71, :85, :87, :116, :158) | PLAN E367; `notes/wbs1-notes.md` §1.2 (36 pages: `frontierphysics` 36 non-null, `critptAgenticHard` 34 non-null); `valuerank/basket.py:41,50` |
| `frontiercode20`, old spelling fallback only (:28, :75) | PLAN E369; `notes/wbs1-notes.md` §1.2 |
| Reconciliation: two-thirds exact, rest within 8.75e-4, no sign claim (:43, :44, :47) | `notes/wbs1-notes.md` ("24 of 36 exactly; 12 Claude pages … within 8.75e-4; no sign claimed"); PLAN WBS 1.1/6a |
| VulcanBench dated facts: archived 2026-12-05; no notice at 2026-12-26 capture; v5 page 307→v4 at 2026-12-27 read (:80, :92) | `third-party/README.md:22`; `third-party/vulcan/v5-status/README.md` + `leaderboard-v5.headers.txt` (HTTP 307, 2026-12-27T02:38:00Z) |
| AICD sixth column dated exclusion, identity not confirmed (:28, :79) | `notes/wbs1.5-notes.md` (73/73 shared rows differ; identity unconfirmed); `notes/decisions.md` D-E376 |
| Five carried stubs fill FrontierCode leaf via Cognition, placeholders kept (:34) | PLAN E370; `coverage/coverage-2026-12-27.json` `aaMissingCounts` = 5 per AA leaf |
| Controlled = SemiAnalysis only; Claude 5.6 (E371) / Ember clones (E372) are assumptions (:53) | PLAN E371/E372. *(See F6: "admitted" wording.)* |
| L55: OpenCode Go at 2026-11-26 search served GPT-6 Luna; Luna long tier 1.5–2× is the cohort instance at 2026-12-26 read | `data/plan_cost_routes.json` route `opencode-go-gpt-6-luna-dollar-limit` (272K tier, "twice the input price"); PLAN 3e/prices. The 1.5–2× span was already in r248's sentence, re-anchored, not newly invented |
| L59: every ChatGPT/Claude plan meters tokens, "(the meterDenominations read at the 2026-12-26 registry)" | `data/plan_cost_routes.json` `evidencePolicy.meterDenominations`: ChatGPT Plus/Pro 100/200/500, Claude Pro/Max 5x/Max 20x all `tokens`. Worktree registry `asOf` 2026-12-26 (HEAD's is 2026-12-17) — the dated read is the w43 registry, present in tree. *(See F5.)* |
| L95: O223 multiples dated; `{{fig:evidence.subsetPooledRoutes}}`; E379-stamped routes count under O127 with no passing cell | PLAN E379; `draft_figures.py:124-140,176` (figure exists, returns "none" or named routes) |
| L117: panel fell to ~5 ranked, stubs listed under E370, labels withheld | PLAN WBS 6 forecast (Frontier Leaders ~5 < E41 floor); `coverage-2026-12-27.json` (max-ranked rows lack VulcanBench) |
| L162 banded split: Luna med/high via E366; Astra high/xhigh/max/persistent via E377 (>272K); 12 Claude rows + 5 stubs unverified; Haiku departed | `prices/README.md` gate result (whole-number band tokens listed; 12 Claude rows `longContext: null`; 17 unverified = 12 + 5 stubs) |

No unsupported new factual claim found. **Deviation 1 wording check** (see §4):
L43 now says "two-thirds of them exactly and the remaining Claude pages … within
8.75e-4" and L162 "the newest Claude generation's rows with the other Claude
generation's rows named in the 3e reading" — the digits "24 of 36" / "12" /
"nine Claude 5.6 rows" are gone, the facts (2/3, ≤8.75e-4, which generations)
are preserved and match `notes/wbs1-notes.md`. Meaning preserved.

## 2. Bans (body above `## Revision history`, case-sensitive where required)

All checked by direct search of the r249 body:

- `657` — **absent**. ✔
- CritPt as scored leaf — **absent**. All 13 "CritPt" occurrences are raw/
  unscored/history (e.g. :28 "`critptAgenticHard` stays … raw, unscored";
  :85 "stays in the raw data as raw, unscored, with no fallback"). The one
  `critptAgenticHard` mention (:28) is explicitly raw/unscored. ✔
- `automationBenchPartialScore`, `frontierCode20` (case-sensitive) — **both
  absent**; new spellings present (:28, :75, :82). ✔
- Present-tense "v5 board is draft data", "runs v4 only on request",
  "v4 runs only on request", "only on request" (any) — **all absent**.
  L92's past-tense "(the v5 board was earlier read as draft data … when a
  citable v5 page existed)" is dated history, allowed. ✔
- "excluded because it overlaps" — **absent** (:28, :79 use dated-facts
  exclusion). ✔
- Other 6a literals — all absent: "a13 anchor objects against the a14",
  "third under Intelligence Index v5.0.2", `v3-2026-12-17-a14`,
  "fills none today", "labels are issued again", "CritPt v2 40". ✔
- Departed-model ids as present-tense cohort claims — `opus-5-5`,
  `sol-medium`, `luna-xhigh`, `haiku-5-5`, `muse-ember` (id forms): **absent**.
  Display-name audit (split by `draft_figures._SENTENCE`): remaining departed
  mentions are dated, at-O<n>, definition, or explicitly "left the cohort"
  sentences (full list in §7). The L55 `_SENTENCE` unit no longer contains
  Haiku 5.5 or MiMo-V2.6-Flash ("among other cohort models"; generalised
  long-context clause). ✔ — with one inherited exception, F1 below (`carbon`).
- Line ~117 max tau placeholder that can be None — **absent**:
  `max:diagnostics.workloadCrossCheck.attemptCheck.tau` does not occur on L117;
  the max side uses `status|str` + `n|int` + "cannot be computed". The aicd
  `attemptCheck.tau|.2f` remains, but that is the aicd panel (≥8 rows forecast),
  not the below-floor max panel PLAN names. ✔ (7.2a must still confirm it
  resolves non-None on rehearsal scores — executor already flags this.)

### F1 — Medium: inherited `{{name:gemini-4-carbon}}` present-tense sentence (L55)

Evidence: body contains one `carbon` hit — L55: "{{name:gemini-4-carbon}} has
no Plan row in the max-effort ranking, where it stays ranked on the API basis…".
This sentence is **unchanged from r248** (executor did not touch it), so it is
not an executor-introduced defect; but PLAN 6a's re-read rule covers "every
undated present-state sentence that names a model", and gemini-4-carbon is not
in the Dec-27 cohort (`aa/cohort.json`: 41 ids, no carbon; it was in v3.13.0's
38). On 7.2a rehearsal scores `display_names()` is built from the new scores'
`models`, so `{{name:gemini-4-carbon}}` will raise
`FigureError: no configuration 'gemini-4-carbon'` (`draft_figures.py:477-481`)
at render — a binding-gate failure the interim lint cannot see (it uses
filtered v3.13.0 names, where carbon exists).
Minimal fix (for 7.2a/O209, not 6a rework): date or remove that clause when
regenerating at 7.2a, e.g. replace with the dated O224 statement ("before O224
{{name:…}} kept an API-cost row…") or drop the named instance and keep the
`{{fig:max.planNotRankedNames}}` list. 7.2a's open-question list should name it.

## 3. Identity statements

- Chart identity (:28): "AA Intelligence Index v5.1.1 (published around
  2026-10-27 in its first form; …), also under Intelligence Index v5.1.1; the
  2026-12-17 capture it succeeds was under Index v5.0.2". ✔ current named,
  predecessor dated.
- Basket definition (:42): "the six SDLC evaluations of AA's Intelligence
  Index v5.1.1". ✔
- Terminal-Bench descriptor (:76): "AA's own run in the Intelligence Index
  v5.1.1". ✔ (FrontierCode descriptor :75 also v5.1.1.)
- FrontierPhysics 54 tasks: :43 task list, :71, :85, :108. ✔
- AutomationBench-AA v1.5 100: :28, :43, :82, :108. ✔

## 4. Lint pre-check and the two deviations

Reproduced in a copy with the PLAN recipe
(`lint(body, known_names(s), configuration_names(s), release_day(s))`, `s` =
`data/scores.json` v3.13.0 models filtered to the 29 cohort ids present there;
`release_day` = 2026-12-17):

- **r248: exactly 5 problems** — L43 "5.5 rows" (undated count), L44 "5.5 rows",
  L55 "5.5, 5.5" (today), L162 "5.5 rows" + "5.5" (today). Matches
  `triage/t31.md` and the executor report exactly. ✔
- **r249: 0 problems.** ✔

**Deviation 1 (spelled-out counts, L43/L162).** Acceptable and meaning-preserving.
`dated()` (`draft_figures.py:546-550`) requires date < release_day (2026-12-17),
so a 2026-12-26 date cannot clear the interim lint — the executor's diagnosis is
correct. "two-thirds … remaining Claude pages" = 24/36 + 12/36 of
`notes/wbs1-notes.md`; "newest/other Claude generation" = the 5.6/Fable rows
named at :43/:44. No sign claim reintroduced. Restoring digits at 7.2a is
optional polish, not a correctness fix; if restored they must sit in a sentence
dated before the *new* release_day or behind a placeholder
(`rows[].cost.indexReconciliation` is already cited at :43).
Verdict: **acceptable interim deviation; 7.2a may restore or leave.**

**Deviation 2 (L85 parenthetical reworded to dodge the scored-leaf pattern).**
The test's patterns are the executor's own (`CRITPT_SCORED_PATTERNS`), and they
fire on the old L85 phrasing (`CritPt v2 hard subset (40 problems` +
`` `critptAgenticHard`) (the slots ``). The new prose — "CritPt v2 (the hard
subset, 40 problems in its own run) stays in the raw data as raw, unscored, with
no fallback to any CritPt field" — is **correct prose, not steering**: it states
the leaf is FrontierPhysics and CritPt is raw/unscored, matching E367. However,
the pattern is brittle in the other direction: a hypothetical correct sentence
keeping the words "CritPt v2 hard subset (40 problems" as a raw-data mention
would still match pattern 1 (probe-verified). So the test as written would
reject correct prose and the executor had to reword around it.
Verdict: **Low — test pattern too coarse; prose is right.** Minimal fix at
7.2a/O209: narrow pattern 1 to a scored-leaf context (e.g. require the leaf-row
subject or `\(the slots`), or assert positively that the :85 row's leaf token
is `frontierPhysics`. Do not "fix" by weakening the ban on the old descriptor row.

## 5. Tests

- `.venv/bin/python -m pytest -q tests/test_draft_r249.py` on the live tree:
  **6 passed**. ✔
- Red-revert probe (copy in `/private/tmp/vw6a/revert/`, real copies, no
  symlinks): green 6 passed; reintroducing one reverted fix (`657` back into
  L43) → **1 failed, 5 passed** (`test_body_bans_old_values_and_literals`:
  "banned literal still in body: '657'"). The test is behavioural, not vacuous. ✔
- No git-history dependency: the test file contains no `git`/`subprocess`
  reference; it resolves the latest source via `draft_figures.latest_source()`
  on the filesystem. Safe at CI depth 1. ✔
- Coverage vs 6a's list: all 13 banned literals asserted; CritPt-scored patterns;
  v5.1.1 at the three named statements; AICD not-confirmed wording. Gaps are
  Low (F2): the test does not assert FrontierPhysics=54, AutomationBench=100,
  the L117 no-max-tau rule, or the L95 O127 sentence — those are verified here
  by inspection (§§2–3) but a future edit could regress them silently.
  Minimal fix: add three one-line asserts (54-tasks row, "100 tasks", absence of
  `max:diagnostics.workloadCrossCheck.attemptCheck.tau`).

### F2 — Low: test does not pin 54/100/L117/L95

Evidence: `tests/test_draft_r249.py` (6 tests, read in full) has no assert for
"FrontierPhysics (54", "100 tasks", the L117 tau placeholder, or
`subsetPooledRoutes`. Fix as above; not a 6a failure (PLAN's red-test list is
the bans + v5.1.1 statements, which are covered).

## 6. Render gate

Reproduced in the copy tree (writer run only there):
`PYTHONPATH=. .venv/bin/python -m valuerank.draft_figures render` →
`FigureError: coverage does not close: 29 ranked + 9 in neither != cohort 41`
(`draft_figures.py:317`, via `named_figures`). Live `data/scores.json` is
v3.13.0 (38 models, observedAt 2026-12-17); cohort.size 41 comes from the
Dec-27 frontier capture. So `draft-r249.md` correctly **does not exist** in the
methodology folder (only `draft-r249.src.md`), and no values were faked. ✔

`perplexity/draft-r249.md` (review copy) and `perplexity/changes-r249.md`
(30 numbered paragraphs + history note) exist as **interim source→source**
artifacts: the review copy still contains 58 `{{…}}` placeholders, i.e. it is
not a rendered draft. **7.2a must regenerate**, from rendered `draft-r249.md`:
(1) `draft-r249.md` via `render` + `check` on rehearsal v3.14.0 scores;
(2) `perplexity/draft-r249.md` via `review_copy.py`; (3) `perplexity/changes-r249.md`
via `changed_text.py` (rendered r248→r249); (4) confirm
`{{fig:evidence.subsetPooledRoutes}}` and the aicd `attemptCheck.tau` placeholder
resolve/non-None; (5) binding lint on the 12 new cohort configurations.
The executor report states all of this. ✔

## 7. Re-read-set spot-checks (Step 6 verdicts)

Spot-checked against `coverage/coverage-2026-12-27.json`,
`aa/cohort.json`, `data/plan_cost_routes.json`:

- **L137 "today every ranked row has every leaf"** — TRUE for ranked rows:
  `missingByRanking[common]==[]` for 20 rows, and by construction a ranked row
  has its ranking's full set (O36). Executor's "kept STILL TRUE" holds. ✔
- **L100 "today none of them fires on a ranked row"** — consistent: rules are
  defined-but-inactive while O36 holds; no ranked row is provisional. ✔
- **L34 provider-claimed "today none"** — the sentence itself scopes it
  ("MiMo-V2.6-Pro's only provider-claimed leaf was DeepSWE, which O49
  dropped"); no evidence of a new provider-claimed leaf in the Dec-27 trees. ✔
- **L98 left-cohort rules have no instance** — Kimi K3.1 Pro / MiMo-V2.6-Pro /
  MiMo-V2.6-Flash / MiniMax-M3.1-Flash are absent from the 41-id cohort and
  each carries its dated "left the cohort … so the rule has no instance today"
  clause. ✔
- **L124 S1M dormant "today"** — L108 states S1M "widens only a tbench.ai gap
  fill; with none today, S1M equals S1"; consistent pair. ✔
- **L23 Plan frontier/bar unevaluable (E61)** — no tree evidence contradicts
  E61 (no identified-M_W Plan route); executor's evidence note (controlled =
  SemiAnalysis only) is the right check. Accepted. ✔

Residuals:

- **L95 "Gemini 4 Neon ranks on it and leaves the not-ranked list"** — present
  tense inside the dated O223 bullet. Executor flags it honestly. It is a
  historical narrative sentence ("ranks" at O223), but rev-41's rule is that
  dated history is written in the past tense. **Low**: change to "ranked on it
  and left the not-ranked list" at 7.2a; meaning unchanged. Also check the
  sibling present-tense in the same bullet ("passes", "pool", "is disclosed")
  — those read as at-O223 present; O209 should sweep the whole bullet.
- **L58 "today none" (CAI compatible pooled means)** — sits inside the edited
  sentence; the claim is about AA publishing no compatible pooled category
  means, a typing fact unchanged by this refresh (coding_agents_capture.json
  carries only `sums`/`mean` cost fields). Executor's "typing unchanged —
  O209 to confirm" is fair. Accepted, noted for O209. ✔
- **L89 "Fable 5.2 (xhigh) now has the full set and is ranked"** — still true:
  coverage shows `claude-fable-5-2-xhigh` `missingByRanking.max == []`. ✔
  (Dated context: the bullet is the O225 decision record; "now" = at O225 and
  still at Dec-27.)

### F3 — Low: L95 present-tense narrative (above). Fix: past-tense the O223 bullet.

### F4 — Low: L59 "(the meterDenominations read at the 2026-12-26 registry)"

Evidence: in HEAD, `plan_cost_routes.json` `asOf` is 2026-12-17 with
`checkedOn` 2026-10-30 per plan; the worktree (w43 lane, not yet committed)
has `asOf` 2026-12-26, same per-plan `checkedOn`. The claim "every ChatGPT and
Claude plan meters tokens" is true in both. But "read at the 2026-12-26
registry" dates the *read*, not the denominations, and a reader checking the
committed file at 7.2a-time-to-come may not find a 2026-12-26 registry if
w43's land differs. Minimal fix: "(the meterDenominations in the registry,
each checkedOn recorded there)" or keep the date only if 7.2a confirms the
landed registry's asOf. Not a factual error today.

### F5 — Low: L53 "the Claude 5.6 routes admitted under E371"

Evidence: E371 routes are created in WBS 4.3 (not yet landed at executor time;
PLAN E371: "any cell no admitted report covers takes … as separate labelled
assumption routes"). L53 says "admitted under E371 are labelled user
assumptions, not controlled measurements" — the labelling claim is the point
and is correct per E371/E372, but "admitted" presupposes 4.3's creation.
Minimal fix: "the Claude 5.6 routes created under E371" (parallel to "the
Ember clones under E372" on the same line). Meaning otherwise preserved;
7.2a re-read will confirm 4.3 landed.

## 8. Owned files only

`git status --porcelain` for the owned paths shows exactly:
`?? draft-r249.src.md`, `?? perplexity/changes-r249.md`,
`?? perplexity/draft-r249.md`, `?? tests/test_draft_r249.py` — the owned set,
and `draft-r249.md` correctly absent. `draft-r248.src.md` untouched.
Two modified files in the folder (`README.md` +2 lines, `ledger.md` +72) are
the concurrent w6-docs lane's (its report owns ledger/README/changelog;
w6a's report claims neither). No w6a write outside its set found. ✔
(The wider worktree is dirty from other lanes; not attributed to 6a.)

## Adequacy and score

The run did the TDD sequence honestly (red on r248-only was reported with the
exact first failure; I independently reproduced green, the revert-red, the
5→0 lint, and the render FigureError), kept edits to the listed lines, dated
every new present-tense claim to a Dec-26/27 capture that exists in the tree,
and disclosed both deviations with correct diagnoses. Findings are one
inherited Medium (F1, a 7.2a render blocker the interim lint structurally
cannot see, in a sentence 6a's re-read rule covers) and four Lows (test
pattern brittleness/coverage, L95 tense, two wording anticipations). Nothing
Critical or High; no unsupported factual claim; no ban breached.

**Score: 4/5** — deducting one for F1 escaping the re-read set (the executor's
grep enumeration missed the `{{name:…}}` sentence because it greps display
names, and carbon's id form is absent from the body) and for the test gaps (F2).

**Bottom line: PASS** — with F1 carried as a named 7.2a item (date/remove the
`{{name:gemini-4-carbon}}` clause before render) and F2–F5 as Low fixes at
7.2a/O209. 7.2a remains the render + binding-lint gate; `draft-r249.md` and
both perplexity files must be regenerated from the rendered draft there.
