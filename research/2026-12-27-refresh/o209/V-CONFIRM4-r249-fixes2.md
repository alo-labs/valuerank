# V-CONFIRM4-r249-fixes2: re-verification of O1–O6 fixes (HEAD a7d6c1f5 + uncommitted)

Verifier (Ember 1.1 Max, read-only; sole file written is this verdict). Worktree
`/Users/shafqat/projects/valuerank-refresh`, HEAD
`a7d6c1f5228202b9890b5c016cd57891d2c308af` plus uncommitted changes. Fixer report
`x-o209-rootfix2.report.md` treated as claims; every item below was re-run by me.
Scratch proofs ran in `/private/tmp/claude-501/vr-fix2-scratch` (copy, `.venv` symlinked),
deleted afterwards (confirmed absent). Full suite and `regen.sh` not run.

## O1 — `ALLOWLIST_REVIEWED_FOR` frozen literal: FIXED

- `tests/test_leaf_enumerations.py:24`:
  `ALLOWLIST_REVIEWED_FOR = frozenset({"bugHunt","livebench2Overall","aiCodingDaily","vulcanBench","argoBench"})`
  — a literal, with the re-review comment. `REGISTRY_KEYS` (`:20`) remains the live alias of
  `leaf_names.NON_AA_BOARDS`; runtime check: `ALLOWLIST_REVIEWED_FOR is REGISTRY_KEYS → False`,
  both equal the same 5 keys today.
- Scratch proof: adding `"fakeBench"` to `NON_AA_BOARDS` in the copy →
  `test_allowlist_reviewed_for_the_current_registry` FAILED (`Extra items … 'fakeBench'`),
  alongside the registry-vs-TRACKS and swe-source tests (3 failed, 2 passed). Restored → 5 passed.
  The guard now bites on adoption, as designed.

## O2 — max lead / FAQ Frontier clause interpolate `_common_non_aa_names()`: FIXED

- `valuerank/site/viewmodel.py:417` (max lead `({ _common_non_aa_names() })`) and `:1440`
  (FAQ Frontier clause "on the shared benchmarks with `{_common_non_aa_names()}`"). No remaining
  rendered literal in `viewmodel.py` (only a comment at `:406`).
- Rendered text unchanged: max lead still reads "scored on the shared benchmarks
  (Bug Hunt and VulcanBench) plus LiveBench 2.0 Overall" (`README.md:144`, site frontier-leaders
  page); FAQ still reads "on the shared benchmarks with Bug Hunt and VulcanBench"
  (`site/methodology/index.html:213`) — identical to the strings quoted in V-CONFIRM4-r249-fixes §5.
- Scratch probe: monkeypatching vulcanBench's prose name to "ZZBench" before import →
  max lead, FAQ clause, and common lead all picked up "ZZBench" (`True | True | True`).

## O3 — count computed from TRACKS: FIXED

- `valuerank/emit_docs.py:992-995`: `shared_outside_count()` =
  `len([leaf for leaf in q.TRACKS[q.DEFAULT_TRACK] if leaf.group != "swe"])`, used at `:989`
  in `leaf_set_text`. No hardcoded "plus the 6" remains in the emitter.
- Rendered text unchanged: `shared_outside_count() == 6` and "plus the 6 leaves outside software
  engineering every ranking shares" in `methodology.md:123` / `README.md` (3×), aicd suffix
  ", and Argo-Bench" intact.
- Scratch probe: appending an extra outside-SWE leaf to the default track → count 6→7 and
  "plus the 7 leaves" appears. (Minor residue: the `outside_leaf_suffix` docstring at `:999`
  still says "the shared six" — comment only, see N2.)

## O4 — scrape-tb4.js existence assert: FIXED

- `tests/test_value_v3.py:1041`: `assert (v.ROOT / "scripts/scrape-tb4.js").is_file()` inside
  `test_tb4_extractor_names_the_capture_this_releases_rebuild`; the `.py` regex is unchanged
  (file diff is additions-only).
- Scratch proof: moving `scripts/scrape-tb4.js` aside in the copy → test FAILED on exactly that
  assert (`:1041`); restored → passed.

## O5 — swe_tracks source test non-tautological: FIXED (strengthening)

- Replacement at `tests/test_leaf_enumerations.py:124-133`:
  `test_every_registered_key_except_bug_hunt_has_a_swe_tracks_source` asserts
  `(REGISTRY_KEYS - {"bugHunt"}) <= set(sources)`, docstring naming the replacement a
  strengthening and Bug Hunt's exemption (its source is `data/bug_hunt.json`).
- Strengthening, formally: the old test iterated `REGISTRY_KEYS & sources` asserting membership
  in `sources` — unsatisfiable-to-fail. The new test fails on a superset of conditions (any
  non-Bug-Hunt registered key absent from sources). Verified against live data: sources =
  {aiCodingDaily, argoBench, codeMigration, livebench2Overall, vibeCode}; bugHunt legitimately
  absent, all other registered keys present.
- Scratch proof: popping `argoBench` from the copy's `data/swe_tracks.json` sources →
  `AssertionError: ['argoBench']` at `:131`. Restored → passes. The old test would have passed
  that mutation vacuously (intersection shrinks).

## O6 — draft src:34: FIXED (with observation N1)

- Tail now reads: "LiveBench 2.0 runs each model once, normally at its top effort, AI Coding
  Daily has not run those efforts, and VulcanBench and Argo-Bench have not run every remaining
  configuration either (each gap's logged search, with the board's reason, is in
  data/leaf_evidence.json)". No new `{{fig:…}}` markers or literal figures added.
- Allowlist entry removed: `ALLOWLIST` now has 7 entries, none for "Missing leaves today";
  `failures() == []`; the src:34 sentence names all five boards
  {aiCodingDaily, argoBench, bugHunt, livebench2Overall, vulcanBench} = the union ∈
  `scope_sets()`. Honest pass proved in scratch: reverting the tail to the 3-board version →
  `test_published_enumerations_name_a_scope_set` FAILED
  (`draft-src:34 names ['aiCodingDaily','bugHunt','livebench2Overall']`); restored → 5 passed.
- Accuracy against evidence:
  - "LiveBench 2.0 runs each model once, normally at its top effort" — verbatim board property:
    `sources.livebench2Overall.harness` = "LiveBench's own, one run per model at its top effort".
  - "AI Coding Daily has not run those efforts" — `data/leaf_evidence.json` searches for the
    excluded configurations on leaf `aiCodingDaily` are `not found` (e.g. claude-opus-5-6,
    gpt-6.1-sol), and AICD `incompleteEvidence` lists `aiCodingDaily` missing for the listed
    configurations.
  - "VulcanBench and Argo-Bench have not run every remaining configuration either" — true on its
    existential reading: board coverage is partial (`swe_tracks.json` records: vulcanBench 25,
    argoBench 30 model-records); most excluded configurations lack exactly those leaves
    (`incompleteEvidence`: vulcanBench missing for the Claude Opus/Sonnet 5.6 + GPT-6.3 Astra
    groups; argoBench missing for the AICD-listed groups), with matching `not found` searches in
    `leaf_evidence.json`. The sentence's first clause remains backed by the generated
    `{{fig:excluded.missingCore}}` figure, whose groups I recomputed from `scores.json`
    (vulcanBench-only ×14, bugHunt+vulcanBench ×2, AA-core ×5 = all 21 excluded).
  - No E380 line changed: src lines containing E380 are 63 and 184 in both HEAD and current,
    byte-identical (`HEAD==CUR` for both). This round's src delta vs HEAD is confined to the
    Triager lines of the prior verdict plus the src:34 tail (hunks at 28, 33–34, 38, 69, 71, 80,
    98, 148 — none touching 63/184).
- Observation N1 (below): the pre-existing "the other excluded configurations each lack at least
  one added leaf of each ranking" subgroup is currently empty (every excluded configuration has
  a core missing leaf), so that universal is vacuous today. The fixer only appended the
  VulcanBench/Argo-Bench clause the prior fix instruction asked for; the structure predates it.

## Cross-checks

- **`git diff HEAD -- tests/`**: 0 removed lines; tracked test diffs are additions-only
  (9× `test_o209_r5_l<N>_*`, methodology/common-ranking test, leaf-set/sampling/source-bullet/
  track-lead/FAQ tests, sweTracks + tb4 extractor tests). The O5 replacement lives in the
  untracked `tests/test_leaf_enumerations.py` (new file vs HEAD) and is a strengthening per O5
  above. No other removed or weakened assertion found.
- **`data/scores.json`**: with every `"extractor"` key stripped, JSON-equal to HEAD. The only
  differences are the 6 intended extractor strings (tb4 ×3 tracks, sweTracks ×3 tracks).
- **`data/ranking_summary.json`**: `cmp` against HEAD → identical.
- **`PATH=.venv/bin:$PATH python3 -m valuerank.draft_figures check`**: exit 0.
- **`cmp` draft vs `perplexity/draft-r249.md`**: clean (`CMP_OK`).
- **8 light test files**: `328 passed, 1 warning in 10.17s` — matches the fixer's claim exactly.

## New objections

- **N1 — Low (pre-existing structure, not introduced by the fixer).** src:34's "the other
  excluded configurations each lack at least one added leaf of each ranking" quantifies over an
  empty set today (all 21 excluded configurations appear in `missingCore` with a core leaf
  missing), so the clause is vacuous and its board reasons read as if explaining a live subgroup.
  *Fix:* generate that clause from the figures (emit it only when the core-free subgroup is
  non-empty, naming its members), or reword to a conditional ("a configuration excluded only by
  added leaves would lack …").
- **N2 — Info.** `valuerank/emit_docs.py:999` docstring still says "beyond the shared six".
  Comment-only; the rendered count is generated (O3). *Fix:* say "beyond the shared outside
  leaves" when next touched.

No new Medium/High objections. O1–O6 are each fixed as specified, with rendered text unchanged
where required (O2, O3) and no score change.

## Executor adequacy (rung Assessor)

- **x-o209-rootfix2 (Sonnet 5.5 High) — adequate: YES.** Each fix follows the prior verdict's
  prescribed shape exactly (frozen literal + comment, both interpolations, `shared_outside_count()`,
  single `.is_file()` assert with the `.py` regex left alone, named strengthening replacement,
  tail amendment + allowlist removal). I reproduced every red-state the report claims, in scratch:
  sixth-key guard failure (O1), ZZBench pickup (O2), 6→7 count (O3), script-aside failure (O4),
  popped-source failure (O5), reverted-tail scan failure (O6). Its factual claims — 328 passed,
  extractor-only scores diff, ranking_summary unchanged, E380 lines unchanged, `cmp` clean,
  draft-figures exit 0 — all verified true by me. Reservations are N1/N2 only, both minor and
  neither introduced by this run's edits.

VERDICT: PASS
