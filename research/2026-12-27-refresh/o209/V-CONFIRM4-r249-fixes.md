# V-CONFIRM4-r249-fixes: verification of round-5 fixes + root-cause fix (HEAD a7d6c1f5 + uncommitted)

Verifier (Ember 1.1 Max, read-only; sole file written is this verdict). Worktree
`/Users/shafqat/projects/valuerank-refresh`, branch `claude/project-thread-tepg88`, HEAD
`a7d6c1f5228202b9890b5c016cd57891d2c308af` plus uncommitted changes (23 files modified, 2 new
source/test files untracked: `valuerank/leaf_names.py`, `tests/test_leaf_enumerations.py`).
All checks below were run by me; executor reports were treated as claims, not evidence.

## 1. The 9 accepted round-5 objections (T-CONFIRM4-r249 L1–L9)

Command: phrase-presence script over rendered `draft-r249.md` / src, plus `git diff HEAD` on the src.
Output: every Triager-mandated phrase PRESENT, every banned old phrase ABSENT:

```
L1a PRESENT  "(Bug Hunt, LiveBench 2.0 Overall and VulcanBench)"
L1b PRESENT  "(Bug Hunt, AI Coding Daily, VulcanBench and Argo-Bench); a gap fill"
L1-old ABSENT "independent, meaning executed by a party other than AA (Bug Hunt and LiveBench 2.0 Overall)"
L2a PRESENT  "with AA's leaves, Bug Hunt and, since O230, VulcanBench, at any effort"
L2b PRESENT  "(ten at O121, eleven from O210 until O220, nine until O230)"
L2c PRESENT  "Bug Hunt 12.5, as O230 shrank them in proportion beside VulcanBench's 10)"
L3  PRESENT  "are the same in both apart from Argo-Bench, which the AI Coding Daily ranking adds at O231
              beside GDP.pdf and AutomationBench-AA at reduced weights (six since O220, ...)"
L4  PRESENT  "and LiveBench, AI Coding Daily, VulcanBench and TextQL (Argo-Bench) for the leaves they run, E257"
L5  PRESENT  "at the board's maxima, O236), VulcanBench Frontier v4 (O230), Argo-Bench v1.4.3 (O231))"
L6a PRESENT  "(Bug Hunt, tbench.ai, Vals, LiveBench, AI Coding Daily, VulcanBench, Argo-Bench)"
L6b PRESENT  "and the consistency penalty excluded (O236), and, since O230 and O231, VulcanBench Frontier
              v4's combined score and Argo-Bench's mean task score."
L7  PRESENT  "the one added-leaf board whose rows can name one configuration under two harnesses
              (VulcanBench names one vendor agent CLI per model, and LiveBench and Argo-Bench run one harness, ...)"
L8  PRESENT  "LiveBench and Argo-Bench run one harness for every model, and Bug Hunt, AI Coding Daily and
              VulcanBench name the harness on each record"
L9  PRESENT  "is recorded beside the value and not scored; at the 2026-12-26 capture Muse Ember 1.1 (max) and
              Gemini 4 Neon (xhigh) are each judged on 22 of 23, the latter with no such figure published"
```

Data behind the amended items re-checked against `quality.TRACKS`: max independents sum 33.47
(bugHunt 8.16 + livebench2Overall 15.31 + vulcanBench 10); aicd independents sum 33.33
(10 + 8.33 + 10 + argoBench 5) — L1 lists now reproduce the printed 33%/33%. L3 "reduced weights":
gdpPdf max 6.67 vs aicd 5.0, automationBench max 13.33 vs aicd 10.0 — true. L7: VulcanBench records
name 4 harnesses (Codex 16, Muse Code 3, Antigravity 3, Claude Code 3 of 25) and
`figures.duplicateRows` = `none` — the amended wording (rows *can* name one configuration under two
harnesses, singled out by per-model harness choice) is the Triager's, not the Advisor's. L9:
`flagNlt23` records are exactly Muse Ember 1.1 (max) (22 tasks, timeouts-as-0 84.5848) and
Gemini 4 Neon (xhigh) (22 tasks, `combinedTimeoutsZero: None`).
The nine tests `test_o209_r5_l<N>_…` exist in `tests/test_draft_r249.py` and pass (§8).
The src diff touches only lines 28, 33, 34, 38, 69, 71, 80, 98, 148 — the Triager's lines — plus the
two root-cause hand fixes on src:34/src:148 (§2). No other meaning change found.
Twins: `methodology.md` contains "with AA's leaves, Bug Hunt and VulcanBench, at any effort" and
not the old phrase (test `test_methodology_names_vulcanbench_in_the_common_ranking` passes);
`sweTracks` extractor names `build_third_party.py` + `update_tracks.py` (§5).

## 2. Root-cause design (A-ROOTCAUSE-r249 items 1–6) followed?

- **Registry vs TRACKS:** `test_registry_keys_are_exactly_the_non_aa_track_leaves` asserts
  `REGISTRY_KEYS == {leaf.key for track in q.TRACKS.values() for leaf in track if leaf.source != "aa"}`
  (5 keys: bugHunt, livebench2Overall, aiCodingDaily, vulcanBench, argoBench). Present and passing.
  The second design check (swe_tracks source) exists but is vacuous — see objection O5.
- **Splitter period-only, no `dated()`:** `_SPLIT = re.compile(r"(?<=[.])\s+(?=[A-Z*(])")`;
  `grep dated tests/test_leaf_enumerations.py valuerank/leaf_names.py` → none. `HISTORY_HEADING`
  imported from `draft_figures`; draft corpus is src above that heading. ✓
- **Corpus:** draft-src (above history heading), `methodology.md`, `README.md`,
  `viewmodel.TRACK_LEADS`, `viewmodel.FAQ_TEMPLATE`, `site/templates/*.html` (tags stripped);
  table rows skipped. Matches design item 3 + finding 5 (prose sources, not built HTML). ✓
- **Pass rule:** trigger is ≥3 named boards or ≥1 under an AA-anchored phrase; pass iff named set
  ∈ `scope_sets()`. `scope_sets()` = per-ranking non-AA sets ∪ union ∪ (each minus Bug Hunt) ∪
  added sets (ranking minus common), computed from `TRACKS` — verified output has 10 sets including
  `{bugHunt,vulcanBench}`, `{bugHunt,livebench2Overall,vulcanBench}`,
  `{aiCodingDaily,argoBench,bugHunt,vulcanBench}`, the 5-board union, and `{aiCodingDaily,argoBench}`. ✓
- **Allowlist guards:** (a) stale-entry guard present twice over — `failures()` flags entries with no
  matching sentence or a changed named set, and `test_no_stale_allowlist_entries` additionally asserts
  each recorded set is *not* in `scope_sets()`. (b) `ALLOWLIST_REVIEWED_FOR = REGISTRY_KEYS` exists and
  `test_allowlist_reviewed_for_the_current_registry` passes — **but it is aliased to the live registry**
  (`REGISTRY_KEYS = frozenset(leaf_names.NON_AA_BOARDS)` on the line above), so adding a leaf to
  `NON_AA_BOARDS` updates both together and the guard does not force re-review. Deviation from the
  design's intent ("adding a leaf therefore fails until each exception is re-reviewed"); see objection
  O1 and check 3(c). The completeness + stale-entry + enumeration guards still fail on a new leaf, so
  the net is a weakened, not absent, root-cause lock.
- **Generated fixes (item 4):** common TRACK_LEAD and FAQ common clause generated via
  `_common_non_aa_names()`; aicd lead via `_added_names('aicd')`; `leaf_set_text` suffix via
  `outside_leaf_suffix()`; S1T from `SAMPLING_TASKS`; Sources via `board_source_bullets()`.
  Deviations: the max lead's "(Bug Hunt and VulcanBench)" and the FAQ Frontier clause
  "on the shared benchmarks with Bug Hunt and VulcanBench" are hand-typed literals, and
  `leaf_set_text` hardcodes "6" — see O2/O3. Justifiable today (all true, §5), fragile tomorrow.
- **Draft hand fixes (item 4):** src:34 leaf-source list and src:148 harness premise both present (§10). ✓
- **tb4 (item 6):** extractor text is verbatim the design's sentence; test asserts
  `captureMethod.startswith("rebuilt")`. The "every path exists" half only regex-checks `.py`
  paths — see O4. Exclusions honoured: `quality.py`, `swe_tracks.json`, changelog, package.json untouched.

## 3. Regression test actually catches the fault (scratch copy only)

Copied repo to `/private/tmp/claude-501/vr-scratch` (rsync excl. `.git`, `node_modules`, `.venv`;
`.venv` symlinked), ran only there, deleted afterwards (`rm -rf`; confirmed absent).

Baseline in copy: `5 passed`.

(a) Reverted src:34 to "LiveBench or AI Coding Daily for the leaves those parties run" →
```
FAILED test_published_enumerations_name_a_scope_set
E AssertionError: draft-src:34 names ['aiCodingDaily', 'bugHunt', 'livebench2Overall']:
  A leaf comes, in order, from the source the leaf names (AA; the Bug Hunt owner; LiveBench or AI
  Coding Daily for the leaves those parties run), ...
1 failed, 4 passed
```
(a2) Patched `_common_non_aa_names()` in copy to return only "Bug Hunt" (dropping VulcanBench from
TRACK_LEADS common) → `viewmodel:TRACK_LEADS[common]:1 names ['bugHunt']` — FAILED as required.
This also proves the AA-anchored trigger (≥1 board) works, since the stale lead names one board.

(c) Adding `"fakeBench"` to `NON_AA_BOARDS` alone fails
`test_registry_keys_are_exactly_the_non_aa_track_leaves` (`Extra items … 'fakeBench'`).
Simulating a genuinely adopted leaf — registry gains fakeBench while `ALLOWLIST_REVIEWED_FOR` remains
the pre-adoption 5-key literal — fails `test_allowlist_reviewed_for_the_current_registry`
(`Extra items in the right set: 'fakeBench'`). Caveat recorded in O1: as coded, the constant is an
alias of the live registry, so the guard only bites if/when it is frozen as a literal; the
simulation therefore had to freeze it. Copy restored to 5-passed state before check 9.

## 4. Allowlist entries read in context (8 entries)

Each matched sentence was printed with its named set and surrounding line:

1. `draft-src:33` {aicd, bugHunt, livebench, vulcan} — genuine mixed scope: the sentence first scopes
   the cheaper efforts "LiveBench and AI Coding Daily never run", then states the common set
   "AA's leaves, Bug Hunt and, since O230, VulcanBench". Not a stale omission.
2. `draft-src:34` "Missing leaves today…" {aicd, bugHunt, livebench} — partly history
   (until-2026-12-03 MiMo clause), but the same period-split sentence's tail is a today-reason:
   "the other excluded configurations each lack at least one added leaf of each ranking: LiveBench 2.0
   runs each model once … and AI Coding Daily has not run those efforts", which omits VulcanBench/
   Argo-Bench as explanations. Mitigated by the `{{fig:excluded.missingCore}}` marker and the
   `listedIndicative` citation in the same sentence. Weakest entry — see O6 (Low).
3. `draft-src:63` ×2 {aicd, bugHunt, livebench} — O68 board re-reads dated 2026-10-25 / 2026-10-30 /
   2026-11-01, before O230/O231. Genuine history.
4. `draft-src:98` Kimi O66 {aicd, bugHunt, livebench} — dated 2026-10-25 rule, sentence itself says
   "the rule has no instance today". Genuine history.
5. `draft-src:148` S2 {aicd, bugHunt, vulcan} — deliberate property subset: the sentence states
   AICD and VulcanBench are "also run in agents, … not stressed"; Argo-Bench (one reference harness)
   is correctly outside the agent-run set. Genuine.
6. `draft-src:179` {aicd, bugHunt, vulcan} — the named triple comes from the tail clause
   "Bug Hunt, AI Coding Daily, VulcanBench and a tbench.ai gap fill measure model+harness stacks";
   LiveBench/Argo-Bench run one harness and are correctly excluded by that property. Genuine
   (entry is fragile because the splitter makes it one giant sentence, but the stale guard protects it).
7. `methodology.md:123` {aicd, argo, livebench} — multi-ranking description in one sentence
   (Frontier adds LiveBench; AICD ranking adds AICD + Argo-Bench), with "every ranking adds
   VulcanBench" in the next sentence. Genuine mixed scope.

No entry hides a current-mechanics omission outright; entry 2 is the only one whose *reason* understates
its sentence (O6).

## 5. Generated texts true against the data

- **TRACK_LEADS / FAQ / leaf_set_text vs `TRACKS`** (computed live): common non-AA =
  {bugHunt, vulcanBench} → common lead "Artificial Analysis' leaves, Bug Hunt and VulcanBench" ✓;
  max non-AA = {bugHunt, livebench2Overall, vulcanBench} → max lead names shared
  "(Bug Hunt and VulcanBench) plus LiveBench 2.0 Overall" ✓; aicd added = {aiCodingDaily, argoBench}
  → "plus AI Coding Daily and Argo-Bench" ✓ (shared boards are named by the common lead; the lead's
  own named set is the admissible added set). FAQ: common clause {bugHunt, vulcanBench} ✓, Frontier
  clause names LiveBench + Bug Hunt + VulcanBench ✓, AICD clause "adding AI Coding Daily and
  Argo-Bench" ✓; the whole FAQ sentence names the 5-board union ∈ scope_sets.
  `leaf_set_text`: common/max end "plus the 6 leaves outside software engineering every ranking
  shares" (non-SWE common = gdpPdf, automationBench, omniscience, hle, tbScience, frontierPhysics) ✓;
  aicd ends "…every ranking shares, and Argo-Bench" (aicd non-SWE = those 6 + argoBench) ✓ — exactly
  the required claim "6 leaves outside software engineering every ranking shares, and Argo-Bench".
- **S1T counts vs `SAMPLING_TASKS`:** `sampling_counts_text()` =
  "FrontierCode 2.0 132, Terminal-Bench 4.1 66, GDP.pdf 100, AutomationBench-AA 100,
  Terminal-Bench-Science 70, HLE-Diamond 1,000, FrontierPhysics 54, Bug Hunt's 105 bugs,
  AI Coding Daily's 8 graded projects, Argo-Bench's 210 tasks (mean task score read as a binomial
  share, an assumption), and VulcanBench's published standard error" — every count equals
  `SAMPLING_TASKS` (aiCodingDaily 8, argoBench 210, bugHunt 105, …); VulcanBench correctly carries
  no count (sources.sampling.kind = `publishedStandardError`, 23 tasks recorded). The old trailing
  duplicate ", AI Coding Daily's 8 graded projects" was removed from the template — no double listing.
- **Sources bullets vs `swe_tracks.json`:** one bullet per registered board; publisher + URL +
  benchmark strings for livebench2Overall (LiveBench, livebench.ai…/20261106/table.csv),
  aiCodingDaily (Povilas Korop), vulcanBench (Morgan Linton, "VulcanBench Frontier v4 (archived
  suite; combined score)"), argoBench (TextQL, argo-bench.com/#leaderboard) all match the JSON
  verbatim; Bug Hunt bullet uses the publication URL constant ("Bug Hunt owner") since `sources`
  has no bugHunt entry. tbench.ai/Cognition remain correctly as fill extras on the AA bullet.
- **tb4 extractor:** `data/tb4.json` `source.captureMethod` = "rebuilt from the saved rendered rows
  in rendered-v41-rows.txt (sha256 dc381b59…)" — extractor names
  `research/2026-12-27-refresh/third-party/tools/rebuild_tbench_scrape.py`, then
  `valuerank.build_tb4`, and `scripts/scrape-tb4.js` as the live path. All three exist
  (files checked: rebuild script ✓, `scripts/scrape-tb4.js` ✓, `valuerank/build_tb4.py` ✓).
  sweTracks extractor paths likewise all exist (e4b builder ✓, update_tracks ✓, October builder ✓).

## 6. No assertion weakened or deleted

`git diff HEAD -- tests/ | grep '^-[^-]'` → **0 removed lines**. Every touched test file is
additions-only: 9× `test_o209_r5_l<N>_*`, `test_methodology_names_vulcanbench_in_the_common_ranking`,
`test_swe_tracks_extractor_names_this_releases_builders`, `test_tb4_extractor_names_the_capture_this_releases_rebuild`,
`test_leaf_set_text_names_the_extra_outside_leaf`, `test_sampling_counts_text_includes_the_added_boards`,
`test_board_source_bullets_cover_every_registered_board`,
`test_track_leads_name_each_rankings_added_boards`,
`test_faq_ranking_clauses_name_each_rankings_added_boards`, plus new `tests/test_leaf_enumerations.py`
(5 tests). No re-pin was needed or made; nothing to excuse — the round-5 phrase changes broke no
pre-existing pin (fixers verified pins contained none of the old phrases; I verified zero deletions).

## 7. No score change

- `data/scores.json` with every `extractor` key stripped is JSON-equal to HEAD's: **True**.
  The only differences are 6 extractor strings (tb4 ×3 tracks, sweTracks ×3 tracks) — output listed
  in full in my check; bundle hash unchanged (README still prints `c2010165…`).
- `data/ranking_summary.json`: `cmp` against HEAD → identical.
- `git diff HEAD` on `valuerank/quality.py`, `data/swe_tracks.json`, `data/v3_frozen*.json`,
  `data/figures.json` → empty (untouched).
- E380: src:63 and src:184 byte-identical to HEAD (`HEAD==CUR: True` for both lines).

## 8. Light tests

```
.venv/bin/python -m pytest tests/test_leaf_enumerations.py tests/test_site_viewmodel_units.py
  tests/test_emit_docs_units.py tests/test_draft_r249.py tests/test_draft_figures.py
  tests/test_value_v3.py tests/test_emit_docs_inclusion.py
  tests/test_emit_docs_wording_2026_12_27.py -q -o addopts="" -p no:cacheprovider
→ 328 passed, 1 warning in 10.33s   (matches root-cause report's claim)

PATH=.venv/bin:$PATH python3 -m valuerank.draft_figures check  → exit 0 (no output)
cmp draft-r249.md perplexity/draft-r249.md                     → CMP_OK
```
Full suite and `regen.sh` not run, per brief.

## 9. Generated outputs consistent with generators (scratch copy)

In the restored scratch copy:
```
PATH=.venv/bin:$PATH python3 -m valuerank.emit_docs   → exit 0
PATH=.venv/bin:$PATH python3 -m valuerank.site.build  → {"version": "v3.14.0", "pages": 53, "files": 161}
cmp README.md / methodology.md vs worktree           → IDENTICAL / IDENTICAL
diff -rq site/ vs worktree site/                     → no differences
```
Scratch deleted after. The worktree's own generated files were not regenerated by me.

## 10. New prose accuracy

- src:148 premise additions: "VulcanBench on each vendor's own agent CLI" ✓ (sources.vulcanBench.harness:
  "each vendor's own agent CLI … named on each record"); "Argo-Bench runs its one reference harness" ✓
  (sources.argoBench.harness: "the benchmark's published reference agent … the board names no other agent").
- src:34 root-cause list "LiveBench, AI Coding Daily, VulcanBench or TextQL (Argo-Bench) for the leaves
  those parties run" ✓ (publishers registered in swe_tracks sources).
- viewmodel max-lead parenthetical and FAQ Frontier clause ✓ against TRACKS (§5).
- `board_source_bullets` benchmark strings are copied from the JSON, not retyped claims ✓.
- Argo S1T parenthetical "(mean task score read as a binomial share, an assumption)" matches
  sources.argoBench.sampling.unit verbatim ✓. No new error found in any added prose.

## Objections

- **O1 — Medium.** `tests/test_leaf_enumerations.py:20-22`: `ALLOWLIST_REVIEWED_FOR = REGISTRY_KEYS`
  aliases the live registry, so adopting a new leaf (registry + TRACKS) auto-updates the
  "reviewed for" snapshot and design guard (b) never forces allowlist re-review (proved in check 3c:
  the guard only failed once I froze a literal). *Fix:* set
  `ALLOWLIST_REVIEWED_FOR = frozenset({"bugHunt","livebench2Overall","aiCodingDaily","vulcanBench","argoBench"})`
  as a literal; update it in the same commit that re-reviews the allowlist.
- **O2 — Low.** `valuerank/site/viewmodel.py`: max TRACK_LEAD "(Bug Hunt and VulcanBench)" and FAQ
  Frontier clause "on the shared benchmarks with Bug Hunt and VulcanBench" are hand-typed; they will
  go stale silently when the common set changes. *Fix:* interpolate `_common_non_aa_names()` in both.
- **O3 — Low.** `valuerank/emit_docs.py` `leaf_set_text`: "plus the 6 leaves outside software
  engineering…" hardcodes 6 while the suffix is generated. *Fix:* interpolate
  `len([l for l in q.TRACKS[q.DEFAULT_TRACK] if l.group != "swe"])`.
- **O4 — Low.** `test_tb4_extractor_names_the_capture_this_releases_rebuild` asserts existence only
  for `.py` paths; `scripts/scrape-tb4.js` is checked as a substring (it does exist — verified by me).
  *Fix:* `assert (v.ROOT / "scripts/scrape-tb4.js").is_file()`.
- **O5 — Low.** `test_every_registered_key_with_a_swe_tracks_source_has_that_source` iterates
  `REGISTRY_KEYS & set(sources)` and asserts membership in the same set — tautological; a registered
  board missing from `swe_tracks.sources` would pass (as bugHunt legitimately does). *Fix:* assert
  `REGISTRY_KEYS - {"bugHunt"} <= set(sources)` (or an explicit expected-source literal).
- **O6 — Low.** Allowlist entry 2 (src:34 "Missing leaves today…"): reason claims pure history, but
  the sentence's tail gives today's reason naming only LiveBench/AI Coding Daily. Mitigated in-sentence
  by the missingCore figure and `listedIndicative` citation. *Fix:* amend the tail to name
  VulcanBench/Argo-Bench, or split the sentence so the allowlisted part is history-only.

No Critical or High objections. O1 is latent (other guards still fire); O2–O6 are fragilities in
guards currently-true text, not present errors.

## Executor adequacy (rung Assessor)

- **x-o209-r5fix — adequate: YES.** Red-first evidence (9 failed / 43 passed pre-edit), exact Triager
  phrases, marker existence checked before use, E380 hash guard, `cmp` clean, owned-files discipline
  (left the concurrent emit/value fixes alone). All reproduced by me in checks 1, 6, 8.
- **x-o209-r5code — adequate: YES.** Data check before string edits, red→green on its two tests,
  path-existence assertions, and correct scope discipline in reporting (not fixing) the other stale
  extractors (tb4 was later fixed by root-cause per its own report). Reproduced in checks 1, 5, 8.
- **x-o209-rootcause — adequate: YES, with reservations.** Red-first scan (15 failures recorded),
  design items 1–6 implemented, generated-text fixes, 328-pass claim and no-score-change proof both
  reproduced exactly (checks 3, 7, 8, 9). Reservations: it shipped the aliased
  `ALLOWLIST_REVIEWED_FOR` (O1) while reporting both guards as working, left the max-lead/FAQ literals
  hand-typed (O2), and the swe-source check vacuous (O5) — following the design's letter on each,
  missing its intent on O1. Its report's factual claims (files, counts, E380 identity, extractor-only
  data diff) all verified true.

VERDICT: PASS
