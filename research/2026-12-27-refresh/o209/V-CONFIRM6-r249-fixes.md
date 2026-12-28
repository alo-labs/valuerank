# V-CONFIRM6-r249: verification of the o209 r7 fixer run (L1–L3)

Verifier: Ember 1.1 Max, read-only. Checked against HEAD `f00bac4e` worktree,
T-CONFIRM6-r249.md, CONFIRM6-r249.md, and the fixer report
(`x-o209-r7.report.md`, treated as claims). Full suite and `regen.sh` not run.
Red-first was proved in a scratch copy under `/private/tmp/claude-501/`, then
deleted.

## Per-item verdicts

| # | Verdict | Evidence |
|---|---|---|
| L1 | FIXED, triage-exact | `git diff HEAD -U0` on `draft-r249.src.md` touches only lines 69, 98, 108, 116. At src:98 the insertion is verbatim the triage's "New:" text: "AI Coding Daily's labelled effort**, VulcanBench's effort column and the effort in Argo-Bench's row label. Nothing is transferred…" (old "labelled effort. Nothing" gone). Data (`data/swe_tracks.json`): all 25 `vulcanBench` records and all 30 `argoBench` records carry an `effort` key (25/25, 30/30). Labels carry it as described: every VulcanBench `sourceLabel` parenthesises the effort (e.g. "GPT-6 Luna (low)", effort `low`; 25/25 parenthesised) and every Argo-Bench label ends with the effort word (e.g. "GPT-6 Luna Low"; 30/30 end-with-effort, incl. "Extra high" for `xhigh`). The rendered sentence reads correctly as a four-item list. |
| L2 | FIXED, triage-exact (amended wording) | src:108 now reads "…and, until O225, Vals' standard errors entered S1T only, E256**; VulcanBench's published standard error enters S1T only, O230)**". The semicolon separates the retired past-tense clause from the current present-tense one, curing the Advisor draft's agreement break exactly as the triage's amended wording requires. Truth: `swe_tracks.sources.vulcanBench.sampling.kind` is `publishedStandardError` (tasks 23) and all 25 records carry non-null `stderr`. It enters S1T only in code: `value_v3.sampling_sd` returns `source["stderr"]` as-is, `binomial_leaf` is false when `stderr` is present, `sampling_kernel` therefore emits a `TASK_SAMPLING` normal kernel, and `scenarios.STREAM_TARGETS` admits `TASK_SAMPLING` only in S1T (S1M admits reporting precision / identification / interval range), with `value_v3` passing `sampling=stratum == SAMPLING_STREAM` (`SAMPLING_STREAM = "S1T"`) and `scenarios.py:47` naming "VulcanBench's published standard error" in S1T's description. |
| L3 | FIXED, triage-exact (all three places) | src:69 inserts "; the ValueRank ranking is {{fig:common.share.aa}} and {{fig:common.share.independent}} (Bug Hunt and VulcanBench)" after "(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench)"; src:116(a) inserts "and {{fig:common.share.independent}} in the ValueRank ranking" after the AI Coding Daily clause; src:116(b) makes "(leave-AA-out today: {{fig:max.share.independent}}, {{fig:aicd.share.independent}} and {{fig:common.share.independent}})" (note the comma after the first figure, as specified). `data/figures.json` (flat keys): `common.share.aa` = "77%", `common.share.independent` = "22%". The rendered `draft-r249.md` prints exactly those figures: "the ValueRank ranking is 77% and 22% (Bug Hunt and VulcanBench)" and "…and 22% in the ValueRank ranking", "(leave-AA-out today: 33%, 33% and 22%)" — each equal to `common.share.*`. HEAD src contained zero `common.share` markers; current src has one `common.share.aa` and three `common.share.independent`. |

Rendered reads (grammar/meaning): src:69 is a clean semicolon list of the
three rankings. src:98 is a correct comma list ending "…and the effort in
Argo-Bench's row label", governed by "Nothing is transferred across efforts".
src:108's semicolon is correct and the past/present tense split is right.
src:116(b) is a correct comma list. src:116(a) is the one blemish — see N-V1.

## Re-pin (`git diff HEAD -- tests/`)

Exactly one existing assertion line changed, in `test_o209_r5_l1_*` (the src:69
continuation), plus the three new `test_o209_r7_lN_*` pins appended:

- Old: `"(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench); a gap fill" in body`
- New: `"(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench); the ValueRank ranking is {{fig:common.share.aa}} and {{fig:common.share.independent}} (Bug Hunt and VulcanBench); a gap fill" in body`

The replacement follows necessarily from the accepted L3 change (the inserted
clause sits between `)` and `; a gap fill`, so the old continuation cannot
survive) and pins at least as tightly: the new string is an exact superstring
of both fragments the old line pinned (the parenthetical prefix and the
`; a gap fill` suffix), plus the entire inserted clause verbatim, markers and
parenthetical included. The test's other assertions are untouched. No
assertion was weakened or deleted.

## Red-first proof (scratch, deleted)

Copied the worktree (minus `.venv`/`.git`) to
`/private/tmp/claude-501/vconf6-scratch/`. Green on current text:
`test_draft_r249.py -k o209_r7` → 3 passed. Then, per item, reverted only that
fix's src text to its HEAD form in the scratch copy:

- **L1**: removing ", VulcanBench's effort column and the effort in
  Argo-Bench's row label" → `test_o209_r7_l1…` **failed** (AssertionError,
  phrase not in body).
- **L2**: removing "; VulcanBench's published standard error enters S1T only,
  O230" → `test_o209_r7_l2…` **failed** (AssertionError, phrase not in body).
- **L3**: removing all three `common.share` insertions → `test_o209_r7_l3…`
  **failed** (`assert 0 >= 3` on the marker count), matching the fixer's
  reported failure mode. Restoring each time returned green; the re-pinned
  `test_o209_r5_l1…` likewise failed with the src:69 clause removed and passes
  restored.
- One weakness found (see N-V2): reverting only the *rendered* L3 clauses
  while leaving src new still **passed**, because the test's tail search
  finds a distant later "in the ValueRank ranking" in the rendered text. The
  overall L3 test is nonetheless red-first via its src-count leg.

Scratch copy deleted (`ls` confirms absence); the real worktree is untouched.

## Global checks

- Changed files vs HEAD are exactly the draft src, rendered draft, perplexity
  draft, perplexity changes extract, `tests/test_draft_r249.py`, and
  `subagent-model-scores.csv` (run log, not release content). The rendered
  diff is four hunks at the src:69/98/108/116 paragraphs only — no collateral
  regen drift.
- `data/ranking_summary.json`, `data/scores.json`, every file under `site/`
  and `data/`: `git diff HEAD` clean. No generated code changed.
- Every draft src line containing E380 (src:63, src:184) is byte-identical to
  HEAD.
- `PATH=.venv/bin:$PATH python3 -m valuerank.draft_figures check` → exit 0.
- `cmp draft-r249.md perplexity/draft-r249.md` → clean.
- Mandated 8 light test files: **340 passed, 1 warning** (the pre-existing
  `test_value_v3` runpy warning) — exactly the fixer's reported count.
- `perplexity/changes-r249.md` regenerated and carries the new L1/L2/L3
  wordings as NEW entries.
- CSV: 4 rows appended vs HEAD (08:41 pre-existing + 3 during the fixer
  session, incl. its own 09:01 minimal row). The fixer's "+3" describes its
  session; it disclosed the file as harness auto-append, not an edit. The
  task permits this file to differ; no objection.

## New objections

- **N-V1 (Low, grammar — src:116(a) double "and").** The rendered clause reads
  "today 33% in the max-effort ranking **and** 33% in the AI Coding Daily
  ranking **and** 22% in the ValueRank ranking;". A three-item list joined by
  two "and"s with no comma is understandable but non-standard, and it is
  inconsistent with the comma list the same line uses four sentences later
  ("33%, 33% and 22%"). Yes, it needs a comma-list fix. Proposed exact text
  (src, one character-class change): replace "today
  {{fig:max.share.independent}} in the max-effort ranking and
  {{fig:aicd.share.independent}} in the AI Coding Daily ranking and
  {{fig:common.share.independent}} in the ValueRank ranking;" with "today
  {{fig:max.share.independent}} in the max-effort ranking,
  {{fig:aicd.share.independent}} in the AI Coding Daily ranking and
  {{fig:common.share.independent}} in the ValueRank ranking;" (first "and" →
  comma, keeping "and" only before the last item), then re-render. No score,
  rank, label or gate reads this sentence; the meaning is recoverable as-is,
  hence Low. Note the text is verbatim the triage's specified fix — the flaw
  is inherited from the prescription, not a fixer deviation.
- **N-V2 (Low, test precision — L3 rendered leg).** `test_o209_r7_l3_*` pins
  the rendered half by searching for "in the ValueRank ranking" anywhere
  after "33% in the AI Coding Daily ranking". On HEAD's rendered text that
  search already succeeds (a later "(Bug Hunt and VulcanBench in the
  ValueRank ranking, …)" occurrence), so the leg does not bite on old
  rendered text — proved in scratch above. The test as a whole is still
  red-first (its src-count leg fails `0 >= 3` on HEAD text). Proposed fix:
  tighten to the adjacent phrase `assert "33% in the AI Coding Daily ranking
  and 22% in the ValueRank ranking" in rendered`. This is also the exact
  form the triage specified, so again inherited, not a fixer deviation. No
  release behaviour is affected, hence Low.

No new High or Medium objections. No score, rank, label or gate depends on
N-V1 or N-V2.

## Assessor: was the fixer run adequate?

YES. It applied L1–L3 only, at the triage's exact locations and wordings
(including the amended L2), kept all L3 figures behind `{{fig:…}}` markers,
re-pinned the one necessarily-displaced r5 assertion at greater tightness and
disclosed it, re-rendered with a clean `cmp`, regenerated the changes
extract, and ran only the light gates (its "340 passed", `CHECK_OK`, and
data-unchanged claims all reproduce here). Its red-first claim is genuine —
independently reproduced for L1, L2, L3 and the re-pin. The two residual
faults (N-V1 grammar, N-V2 test looseness) are both verbatim inheritances
from the triage's prescribed text and test shape; a fixer bound by that
prescription could not have avoided them without deviating. Both are
one-line Low follow-ups, recorded above with exact fixes.

VERDICT: PASS
