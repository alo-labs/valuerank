# V-CONFIRM5-r249: verification of the o209 r6 fixer run (L1–L10)

Verifier: Ember 1.1 Max, read-only. Checked against HEAD `d43e215a` worktree,
T-CONFIRM5-r249.md, CONFIRM5-r249.md, and the fixer report
(`x-o209-r6.report.md`, treated as claims). Full suite and `regen.sh` not run.

## Per-item verdicts

| # | Verdict | Evidence |
|---|---|---|
| L1 | FIXED, amended wording exact | src:34 now reads "A configuration that lacks only a leading ranking's added leaves is not excluded but listed beside that ranking (O38, O226): LiveBench 2.0 runs each model once, normally at its top effort, and AI Coding Daily runs mostly high and medium efforts. Argo-Bench runs no max effort and has not run every configuration below it…" — verbatim the triage's "New:" text. Data: `data/swe_tracks.json` records — AICD 24 = 9 high/8 medium/4 low/2 xhigh/1 max ("mostly high and medium" true); LiveBench 8 = 6 max/2 xhigh; Argo-Bench 30 = 5 low/8 medium/10 high/7 xhigh, **zero max**. Old phrase "excluded only by an added leaf would lack" absent from body. |
| L2 | FIXED | `emit_docs.py:1283` "at the O55 weights (" → "at the weights O121 took from O49, as O230 shrank them beside VulcanBench (" (triage-exact); regenerated `methodology.md:123` carries it, "at the O55 weights" gone. |
| L3 | FIXED | `viewmodel.py:417` → "the shared benchmarks (Artificial Analysis' leaves, {_common_non_aa_names()})"; `:1440` FAQ → "beside Artificial Analysis' benchmarks, {_common_non_aa_names()}". Propagated to README:144, scores.md Frontier Leaders lead, site index/rankings/methodology pages (spot-checked diffs). |
| L4 | FIXED | `emit_docs.py:550` → "VulcanBench's published standard error in place of a count"; `methodology.md` S1T list updated, stray "and" gone. |
| L5 | FIXED | src:98 adds "VulcanBench's published per-row standard error is read as it stands (O230), and Argo-Bench's mean task score is read as a binomial share over its task count (an assumption, O231)" (triage-exact). True against settings: `swe_tracks.sources.vulcanBench.sampling.kind=publishedStandardError` (records carry `stderr`; `value_v3.sampling_sd` returns it, `binomial_leaf` false); `argoBench` sampling = 210 tasks "read as a binomial share" (`SAMPLING_TASKS["argoBench"]=210`, no `stderr` ⇒ Beta kernel). |
| L6 | FIXED | `emit_docs.py` adds the triage's `vulcan` dict + `if "vulcanBench" in q.LEAF_BY_KEY: leaves.append(("VulcanBench", …))`. Counts match `scores.json` `quality.leaves.vulcanBench.harness` per ranking and `scores.md` lines: common (20 rows) Codex 11/Antigravity 3/Claude Code 3/Muse Code 3; max (5) 1/1/2/1; aicd (10) Codex 8/Antigravity 2. All three "Harness by leaf (E227)" lines now contain "VulcanBench:". |
| L7 | FIXED (conditional branch taken, correctly) | `scenarios.py:47` triage-exact replacement; src:124 quotation follows. Deep diffs (below) prove text-only propagation, so applying it in this regen was safe and within the triage condition. |
| L8 | FIXED (log only) | `data/swe_tracks.json` byte-identical to HEAD; `sources.vulcanBench.harness` still lists three CLIs while 3 records name Muse Code (muse-ember-1-1 at max/high/xhigh) — unchanged, as required. No capture data changed (`leaf_evidence.json` also byte-identical). |
| L9 | FIXED, amended wording exact | src:33 "it normally holds one configuration per family (two for a family whose second effort is a LiveBench site note, O227) only because" (triage-exact); FAQ "normally one per family at its top effort". True against `scores.json` `v3Tracks.max.rows` = 5 rows (gemini-4-neon, claude-fable-5-2, gpt-6.2-sol, claude-fable-5-2-xhigh, muse-ember-1-1) = 4 families; the max Fable record's provenance is LiveBench `notes.json` site note (O227), the xhigh is the board row. |
| L10 | FIXED (tests only) | `tests/test_leaf_enumerations.py` diff is docstring-only (+8 lines recording sentence-level union, membership-not-truth, corpus without `scores.md`/`raw-data.md). `valuerank/leaf_names.py` has **no diff**; `scope_sets()` and the `ALLOWLIST` are unchanged (file diff vs HEAD is only the docstring block). |

## Re-pins (`git diff HEAD -- tests/`)

Exactly four assertion lines removed, each replaced at equal or greater tightness,
every replacement following from an accepted T-CONFIRM5 behaviour change:

- `test_draft_r249.py` n1: old presence-pin → presence-pin of the new L1 phrase
  **plus** absence-pin of the old phrase. Tighter.
- `test_emit_docs_units.py` harness (2 lines): exact-equality on the full
  `harness_by_leaf_text` return now includes "; VulcanBench: none" (the accepted
  L6 append, in the append position); the empty-case pin moves from
  endswith "Bug Hunt: none." to endswith "VulcanBench: none." — same granularity
  (terminal segment), following the accepted append order.
- `test_site_viewmodel_units.py` FAQ: old presence-pin → new presence-pin **plus**
  three absence/presence pins for the old FAQ phrase and the L9 wording. Tighter.

New red-first pins `test_o209_r6_l1…l7, l9` assert new phrase present and (where
the triage specified) old phrase absent, in the artefact the triage named.

## Red-first proof (scratch, deleted)

Copied the worktree (minus `.venv`/`.git`) to
`/private/tmp/claude-501/vconf5-scratch/`. Green on current text:
`test_draft_r249.py -k "r6_l1 or r6_l6 or n1"` → 3 passed. Then reverted only
the L1 (src:34), L2 (`methodology.md` O55 phrase) and L6 (`scores.md` VulcanBench
segments) texts in the scratch copy: **4 failed** (`test_o209_n1…`,
`test_o209_r6_l1…`, `test_o209_r6_l2…`, `test_o209_r6_l6…`), each on the intended
missing/old phrase. Scratch copy deleted (`ls` confirms absence).

## Global checks

- `data/ranking_summary.json` byte-identical to HEAD (`cmp` via git-show hash).
- `data/scores.json` deep diff vs HEAD: **15 leaves, all strings** —
  `streamDescriptions.S1T` / `targetProfile` (3 rankings × api/plan) carrying
  only the L7 insertion. Zero non-string diffs: no value, rank, label or gate change.
- `data/v3_scenarios{,_aicd,_common}.json`: 5 string leaves each, same insertion.
  `site/data/models/*.json` (20 changed files): 80 string leaves, all
  `.scenarios.{api,plan}[5|6].targetProfile`, same insertion. Site HTML diffs are
  that phrase (spot-checked first-diff spans in model/methodology pages).
  `data/v3_frozen*.json` / `v3_dual_run*.json`: no diff.
- Every src line containing E380 byte-identical to HEAD (src:63 and src:184;
  full-line hashes equal, line lists equal).
- `PATH=.venv/bin:$PATH python3 -m valuerank.draft_figures check` → exit 0.
- `cmp draft-r249.md perplexity/draft-r249.md` → clean.
- Mandated 8 light test files: **337 passed, 1 pre-existing warning**
  (`test_draft_r249.py` lint included in that run).
- `perplexity/changes-r249.md` regenerated (16+/12−) and carries the new L1 wording.

## New objections

- **N-V1 (Low, process).** `subagent-model-scores.csv` has 3 appended rows vs HEAD
  (08:20/08:28/08:36Z) that belong to no fix. The fixer disclosed harness writes
  and a failed restore, but the report says "2 appended rows" — the diff shows 3.
  Fix: revert/exclude this file before committing the r249 fixes; it is harness
  telemetry, not release content. No published artefact depends on it.
- **N-V2 (Low, report accuracy).** The fixer report claims "364 passed" light
  tests; the mandated 8-file command collects and passes **337** here. The
  mandated set passes, so no behaviour is affected. Fix: correct the count if it
  is cited in the commit record.

No new High or Medium objections. No score, rank, label or gate depends on N-V1/N-V2.

## Assessor: was the fixer run adequate?

YES. It applied all ten items at the triage's exact locations with the amended
L1/L9 wordings, took the L7 conditional branch only with a provably text-only
regen, changed neither `scope_sets()` nor capture data, and disclosed its two
environmental failures (CSV lock, no `refreeze.py`). Its red-first claim is
genuine (independently reproduced above for L1/L2/L6). Residual faults are
reporting-level only (N-V1 count, N-V2 test count); the mandated gates pass.

VERDICT: PASS
