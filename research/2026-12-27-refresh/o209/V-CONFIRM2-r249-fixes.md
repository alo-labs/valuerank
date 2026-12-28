# Verification: O209 confirmation round-3 fixes (M1, L1–L6; Data note not applied)

Verifier (Ember 1.1 Max, read-only except this file). Worktree
`/Users/shafqat/projects/valuerank-refresh`, branch
`claude/project-thread-tepg88`, HEAD `f440a974`; all fixes uncommitted
(`git diff HEAD`). Binding triage: `o209/T-CONFIRM2-r249.md` (accepted M1,
L1, L2, L3, L4, L5, L6). Round-2 state (src lines 55/63/117 + renders +
`perplexity/changes-r249.md` + `tests/test_draft_r249.py`) was verified PASS
in `o209/V-CONFIRM-r249-fixes.md` and is taken as the baseline here.
Executor report `~/projects/valuerank-lanes/run/x-o209-r3fix.report.md`
treated as evidence only. Every check below was re-run independently
(`git diff/show`, `python3 -I` over JSON/text, `draft_figures check`,
`cmp`, targeted pytest). No full suite, builds, renders or regen.

`git diff HEAD --stat`: `draft-r249.md` (16 lines), `draft-r249.src.md`
(16), `perplexity/changes-r249.md` (48), `perplexity/draft-r249.md` (16),
`subagent-model-scores.csv` (+8, pre-existing, flagged in both fixer
reports and in V-CONFIRM round 2; outside the owned set, not assessed),
`tests/test_draft_r249.py` (49). No `data/` or `site/` diff — the optional
Data note was deliberately not applied (see Check 3, M1).

## Check 1 — Each accepted item implemented per triage Minimal fix; nothing else changed: PASS

Src hunks vs HEAD are lines 34, 55, 58, 79, 98, 100 (round-3 items) plus
the verified round-2 hunks at 63 and 117 (`git diff HEAD -- draft-r249.src.md`
@@ -31, -52, -76, -95, -114). Word-level diff vs HEAD confirms the only
changes beyond round 2 are the seven items below; the round-2 transforms
(N1 sentence at :63 with "above the API high anchor … both past the
factor-2 limit", N3 chronology at :117) are unchanged from the verified
round-2 state.

- **M1 (Medium), src:58.** Bold label is now "**Announced change, in force
  since 2026-12-14 (reviewer 78)**" and the sentence reads verbatim per the
  triage: "OpenAI's release notes of 2026-12-14 put it in force, still
  without per-plan sizes, so it is recorded as a metering change, which
  splits and flags nothing (O77, O99), and is re-typed at a later release
  if sizes are published (registry `reportEligibilityProfile.partitionSplits`;
  the announcement itself in `evidencePolicy.announcedChanges`)."
  Old strings absent (count 0): "takes effect after this release's cutoff",
  "Announced change, not yet in force".
- **L1, src:55.** "…had no admitted route until it left the cohort at the
  2026-12-26 capture (it had left every ranking at O230, and became a
  retained row at the 2026-12-17 re-capture, kept one release under
  O145))." — verbatim the triage's corrected wording (2026-12-26 capture,
  not "plotted cohort"). "left the cohort at the 2026-12-17 re-capture"
  absent (count 0).
- **L2, src:34.** "AI Coding Daily's 80-point columns (Laravel, React-TS,
  Python, Improve-Speed and Edge-case at the board's maxima, O236)".
  "90-point columns" absent (count 0).
- **L3, src:98.** "the 80-point binomial reading". "90-point binomial"
  absent (count 0).
- **L4, src:79.** "Claude Code, Codex CLI, OpenCode, Antigravity or Muse
  Code". "Devin or DeepSeek's harness" absent (count 0).
- **L5, src:100.** "(none in the max-effort or AI Coding Daily ranking;
  FrontierCode, {{fig:common.weight.frontierCode}}%, in the ValueRank
  ranking)" — uses the `{{fig:common.weight.frontierCode}}` marker as
  required; it renders as 20.83 (draft-r249.md:100; see Check 3).
  "FrontierCode in the AI Coding Daily ranking" absent in src and md.
- **L6, src:55.** "not marked `singleProvider` or `targetedCells`" (exactly
  the triage's "not marked `singleProvider` or `targetedCells` (…").
  Old phrase "not marked `singleProvider` (" count 0.

Data note not applied: `git diff HEAD -- data/ site/` is empty, and
`data/plan_cost_routes.json` `evidencePolicy.announcedChanges.items[0].status`
still reads "announced, not in force at the 2026-11-01T06:10:00Z cutoff" —
exactly the triage's "no change is required in this release" position.

## Check 2 — E380 passage unchanged by this round: PASS

Compared the passage from "**Valuation-outside rows (E380" to
"**Listed rows beyond the anchors (O58)**" (both on src line 63) in the
worktree vs HEAD. Removing each version's "today" sentence (the HEAD
"stands 2.27× past…" sentence vs the worktree's round-2-rewritten "stands
2.27× above the API high anchor … both past the factor-2 limit …" sentence)
leaves the two passages **byte-identical** (`rule(wt) == rule(HEAD): True`).
The heading is followed directly by "on each basis, the clip-gate
population G", and the rewritten today sentence sits immediately after
"…could not be cleared by any step of ours." and immediately before the
O58 heading — precisely the round-2-verified state. No round-3 hunk
touches this passage (no src hunk at line 63 beyond round 2).

## Check 3 — Every fact in the changed sentences matches the data: PASS

| Item | Claim | Data (independent re-read) | Match |
|---|---|---|---|
| M1 | In force since 2026-12-14; metering; splits/flags nothing; re-typed later if sizes published | `data/plan_cost_routes.json` `evidencePolicy.reportEligibilityProfile.partitionSplits` has exactly one 2026-12-14 OpenAI record: plans [ChatGPT Plus, Pro 100/200/500], `type: "metering"`, basis quoting the 2026-12-14 release notes ("Starting in December … shared across ChatGPT and Codex … measured in tokens") and "no per-plan sizes published, so logged as metering (O99), splits nothing … if confirmed at a later release with sizes, E4/O167 re-types it then" | ✓ |
| L1 | Left cohort at 2026-12-26 capture; left every ranking at O230; retained row at 2026-12-17 re-capture, one release under O145 | `gemini-4-carbon` `aaFrontierTier`: v3.12.0 = "near", v3.13.0 = "left cohort" (retained row), HEAD = absent from `models` (`git show <tag>:data/scores.json`, python3 -I). Hence ranking-exit at O230, retained at the 2026-12-17 re-capture, cohort-exit at this (2026-12-26) capture | ✓ |
| L2 | 80-point columns: Laravel, React-TS, Python, Improve-Speed, Edge-case at maxima (O236) | `data/swe_tracks.json` `sources.aiCodingDaily.metric` (:63): "judged points out of 80: Laravel + React-TS + Python + Improve-Speed + Edge-case at the board's maxima (O236)"; `unit: "points of 80"` | ✓ |
| L3 | 80-point binomial reading | `valuerank/value_v3.py:4286` `AICD_NARROW_TASKS = 80  # E263: one trial per point of 80 (O236)` | ✓ |
| L4 | Harnesses: Claude Code, Codex CLI, OpenCode, Antigravity, Muse Code | `data/swe_tracks.json` `sources.aiCodingDaily.harness` (:62): "varies by model: Claude Code, Codex CLI, OpenCode, Antigravity, Muse Code (named on each record)" | ✓ |
| L5 | FrontierCode ≥20% only in ValueRank (20.83%); not in max (15.31%) or AICD (17.5%) | `data/figures.json`: `common.weight.frontierCode = "20.83"`, `aicd.weight.frontierCode = "17.5"`, `max.weight.frontierCode = "15.31"`; marker renders 20.83% at draft-r249.md:100 | ✓ |
| L6 | Cutoff excludes `targetedCells` as well as `singleProvider` | `valuerank/value_v3.py:813-816` `all_provider()` returns `not entry.get("singleProvider") and not entry.get("targetedCells")`; `searchLog` has targetedCells entries dated 2026-12-02, 2026-12-12 and four on 2026-12-27 (none with `singleProvider`) | ✓ |

## Check 4 — Test assertions (git diff HEAD -- tests/): PASS

Complete assertion diff for `tests/test_draft_r249.py` (no other test file
changed; 36 tests collected in this file):

| Line (worktree) | Change | Classification |
|---|---|---|
| 212-214 | Round-2 N2 pin + bans (unchanged from verified round-2 state) | (round 2, already PASS) |
| 255 | Re-pin: "…left the cohort at the 2026-12-17 re-capture (it had left every ranking at O230; retained one release under O145)" → "…left the cohort at the 2026-12-26 capture (it had left every ranking at O230, and became a retained row at the 2026-12-17 re-capture, kept one release under O145)" | The one N1 pin re-pin the triage requires (L1) |
| 256 | `+ assert "left the cohort (O230)" not in body` | (round 2, already PASS) |
| 263-266 | Round-2 N3/N4 bans + pin (unchanged) | (round 2, already PASS) |
| 281-284 | NEW `test_o209_r3_m1…`: presence of new label + full new sentence; absence of "takes effect after this release's cutoff" and "Announced change, not yet in force" | New (M1) |
| 288-290 | NEW `test_o209_r3_l1…`: presence of 2026-12-26-capture wording; absence of "left the cohort at the 2026-12-17 re-capture" | New (L1) |
| 293-295 | NEW `test_o209_r3_l2…`: presence of 80-point wording; absence of "90-point columns" | New (L2) |
| 298-300 | NEW `test_o209_r3_l3…`: presence of "80-point binomial reading"; absence of "90-point binomial" | New (L3) |
| 303-305 | NEW `test_o209_r3_l4…`: presence of Antigravity/Muse Code list; absence of "Devin or DeepSeek's harness" | New (L4) |
| 308-310 | NEW `test_o209_r3_l5…`: presence of rendered "(…; FrontierCode, 20.83%, in the ValueRank ranking)" in `draft-r249.md`; absence of "FrontierCode in the AI Coding Daily ranking" | New (L5) |
| 313-315 | NEW `test_o209_r3_l6…`: presence of "not marked `singleProvider` or `targetedCells`" | New (L6) — presence-only, exactly as the triage's Minimal fix specifies for L6 ("Pin it", with no ban text; the old phrase is a prefix of the new one, so no meaningful absence string exists). Not a weakening. |

No assertion was removed or weakened: the only `-` line in the round-3
diff is the authorised N1 re-pin at :255, replaced by a strictly longer,
more specific pin plus new negative pins. Each new test has presence and
absence asserts per objection, except L6 which matches the triage text
(note above).

## Check 5 — Renders/copies: PASS

- `PATH=…/.venv/bin:$PATH python3 -m valuerank.draft_figures check` →
  exit 0, no lint output. Draft is the render of the src.
- `cmp draft-r249.md perplexity/draft-r249.md` → identical (both 469488
  bytes).
- `perplexity/changes-r249.md` contains the new wording: 80-point columns
  NEW (:68), `targetedCells` NEW (:122), left-cohort-at-2026-12-26-capture
  NEW (:130), "Announced change, in force since 2026-12-14" NEW (:134),
  Antigravity/Muse Code NEW (:192), "80-point binomial reading" NEW
  (:236), "FrontierCode, 20.83%" NEW (:240). The old wordings appear only
  in the "was:" entries (e.g. :135, :69), as expected for a changes file.
- Perplexity draft mirrors all items at :34/:55/:58/:79/:98/:100.

## Check 6 — Changed sentences read correctly as English: PASS

- M1: "OpenAI's release notes of 2026-12-14 put it in force, still without
  per-plan sizes, so it is recorded as a metering change, which splits and
  flags nothing (O77, O99), and is re-typed at a later release if sizes are
  published (registry …; the announcement itself in …)." Clean; the
  registries parenthetical reads correctly.
- L1: "…had no admitted route until it left the cohort at the 2026-12-26
  capture (it had left every ranking at O230, and became a retained row at
  the 2026-12-17 re-capture, kept one release under O145))." Grammatical;
  nested parenthesis closes before the outer one.
- L2/L3/L4/L5/L6: list and qualifier forms all read correctly, e.g.
  "(none in the max-effort or AI Coding Daily ranking; FrontierCode,
  20.83%, in the ValueRank ranking)" and "the date of the latest logged
  search not marked `singleProvider` or `targetedCells` (the routine
  search …)". ✓

## Check 7 — Targeted tests pass: PASS

```
$ .venv/bin/python -m pytest tests/test_draft_r249.py tests/test_draft_figures.py -q -o addopts="" -p no:cacheprovider
.............................................................            [100%]
61 passed in 3.13s
```

(36 in `test_draft_r249.py` — 29 at round 2 + 7 new round-3 tests — and
25 in `test_draft_figures.py`.)

## Notes (not failures)

- `subagent-model-scores.csv` (+8 rows) is modified in the worktree but is
  outside the owned set and unrelated (flagged pre-existing in the executor
  report and in V-CONFIRM round 2); not assessed here.
- Untracked `o209/CONFIRM-r249.md`, `CONFIRM2-r249.md`, `T-CONFIRM-r249.md`,
  `T-CONFIRM2-r249.md`, `V-CONFIRM-r249-fixes.md` are inputs, not fix
  outputs.

Verdict: PASS
