# V-CONFIRM6-r249-fixes2: verification of the N-V1/N-V2 fixer run (r7b)

Verifier: Ember 1.1 Max, read-only (this verdict file excepted). Checked
against HEAD `f00bac4e` worktree, the prior verdict
`V-CONFIRM6-r249-fixes.md` (which passed L1–L3 and raised N-V1/N-V2), and the
fixer report `x-o209-r7b.report.md` (treated as claims, not evidence). Full
suite and `regen.sh` not run. Red/green was proved in a scratch copy under
`/private/tmp/claude-501/`, then deleted.

## N-V1 (src:116a comma list) — FIXED, text-exact

- Src now contains verbatim: `{{fig:max.share.independent}} in the
  max-effort ranking, {{fig:aicd.share.independent}} in the AI Coding Daily
  ranking and {{fig:common.share.independent}} in the ValueRank ranking;`
  (first "and" → comma, "and" kept only before the last item — exactly the
  replacement N-V1 proposed). The old double-"and" src form is absent.
- Rendered `draft-r249.md` reads "33% in the max-effort ranking, 33% in the
  AI Coding Daily ranking and 22% in the ValueRank ranking;". The old
  double-"and" rendered form is
  absent. Figures agree with `data/figures.json` (`max.share.independent` =
  `aicd.share.independent` = "33%", `common.share.independent` = "22%").
- Nothing else in src beyond the round-7 fixes already passed: vs HEAD the
  src differs on exactly lines 69, 98, 108, 116 (184 lines both sides, no
  lines added/removed). Character-level diffs: line 69 one insertion
  ("the ValueRank ranking is {{fig:common.share.aa}} and
  {{fig:common.share.independent}} (Bug Hunt and VulcanBench)"), line 98 one
  insertion (", VulcanBench's effort column and the effort in Argo-Bench's
  row label"), line 108 one insertion ("; VulcanBench's published standard
  error enters S1T only, O230"), line 116 the L3 insertions plus a single
  further character-class change. Reconstructing the pre-N-V1 line 116
  (current text with ", {{fig:aicd" → " and {{fig:aicd") differs from current
  by exactly one diff op: ` and` → `,`. So the only delta on top of the
  previously passed state is N-V1's comma, as claimed. Rendered diff vs HEAD
  is likewise confined to the src:69/98/108/116 paragraphs (four hunks);
  `perplexity/changes-r249.md` carries the comma form once in its NEW entry
  and the double-"and" form zero times.

## N-V2 (tightened rendered leg) — FIXED, strictly tighter

`test_o209_r7_l3_valuerank_ranking_share_named` now keeps the src-count leg
(`text.count("{{fig:common.share.independent}}") >= 3`; src count is 3) and
pins the rendered half with the single exact-phrase assertion
`"33% in the max-effort ranking, 33% in the AI Coding Daily ranking and 22%
in the ValueRank ranking" in rendered`. The loose anchor-plus-suffix search
is gone. The new phrase contains both the old anchor ("33% in the AI Coding
Daily ranking") and a later "in the ValueRank ranking", so the new leg
implies the old one and additionally requires the max-effort clause and both
commas/"and" in their exact positions — strictly tighter, not a weakening.

## Red/green proof (scratch, deleted)

Copied the worktree (minus `.venv`/`.git`) to
`/private/tmp/claude-501/vconf6r2-scratch/`.

- Green on current text: `test_draft_r249.py -k o209_r7` → 3 passed.
- **Red on the pre-N-V1 render** (rendered clause reverted to the double-
  "and" form, src untouched — precisely the situation N-V2 said the old leg
  let through): `test_o209_r7_l3…` **failed** at the tight-phrase assertion
  (line 531). For contrast, on HEAD's rendered text the old loose condition
  (anchor present with a later "in the ValueRank ranking") already holds,
  while the tight phrase is absent — confirming the old leg did not bite and
  the new one does.
- Red on HEAD src+rendered together: failed at the src-count leg
  (`0 >= 3`, line 529) — the kept leg still bites on HEAD text.
- Restoring each time returned green (`-k o209_r7` → 3 passed).
- Observation (not an objection): reverting only the *src* comma while
  leaving the rendered text current still passes, because the rendered leg
  reads the rendered file and the src-count leg is insensitive to the comma.
  That is inherent to the exact fix N-V2 proposed (pin the rendered phrase);
  any proper re-render of a comma-reverted src reproduces the red rendered
  form proved above. The src comma itself is verified directly by the diff
  evidence in the N-V1 section.

Scratch copy deleted (`ls` confirms absence); the real worktree is untouched
(`git diff HEAD --stat` unchanged before/after).

## No assertion weakened or deleted (`git diff HEAD -- tests/`)

Vs HEAD the only deleted line in `tests/` is the r5_l1 continuation already
passed in the prior verdict and necessarily displaced by the L3 insertion;
its replacement is an exact superstring pinning both old fragments plus the
whole inserted clause. Assert count: 169 (HEAD) → 175 (current), the +6
being the three new r7 tests (2 asserts each). No other test file changed.
Within the r7b delta, the loose l3 leg was replaced by the strictly tighter
exact-phrase leg (see above) — nothing weakened or deleted.

## Global checks

- E380 src lines (src:63, src:184) byte-identical to HEAD (including length;
  both lines contain E380 in HEAD and current).
- `data/` and `site/`: `git diff HEAD` clean, no untracked/modified files.
- `cmp draft-r249.md perplexity/draft-r249.md` → clean (exit 0).
- `PATH=.venv/bin:$PATH python3 -m valuerank.draft_figures check` → exit 0.
- Mandated 8 light test files: **340 passed, 1 warning** (the pre-existing
  `test_value_v3` runpy warning) in 10.00s — exactly the fixer's reported
  count.
- Changed tracked files vs HEAD are exactly the draft src, rendered draft,
  perplexity draft, perplexity changes extract, `tests/test_draft_r249.py`,
  and `subagent-model-scores.csv`. The CSV now carries 6 appended rows vs
  HEAD (08:41, 08:54, 08:56, 09:01 from the prior round/session, plus 09:05
  and a 09:10 `ember-1.1,minimal` row from this fixer session's harness
  auto-append). The fixer's report says the CSV was "untouched by me"; the
  09:10 row appears to be the same harness auto-append pattern accepted in
  the prior verdict, not a manual edit, and the file is a run log, not
  release content. Noted for the record; no objection.

## New objections

None. Both Lows from the prior verdict (N-V1, N-V2) are fixed exactly as
proposed; no new High, Medium or Low objection found. The two informational
notes above (src-comma-only revert still green, inherent to the proposed
fix shape; CSV harness row vs the report's "untouched" wording) affect no
score, rank, label or gate and require no fix.

## Assessor: was the fixer run adequate?

YES. It applied N-V1 and N-V2 only and exactly as proposed (test first, then
src — its reported red-before-src-fix reproduces in scratch above), kept the
src-count leg, re-rendered with a clean `cmp`, regenerated the changes
extract (comma form present as NEW), touched no `data/`/`site/` content, and
left the E380 lines byte-identical. Its gate claims all reproduce here:
340 passed / 1 warning, `draft_figures check` exit 0, `cmp` clean,
data/site unchanged. The only imprecision found is presentational (the CSV
"untouched" wording vs its own session's 09:10 harness row), which does not
undermine any code or text claim.

VERDICT: PASS
