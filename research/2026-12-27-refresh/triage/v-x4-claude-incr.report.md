# Verifier report — WBS 4.1 (E375, O222), Anthropic Fable 5.2 / Haiku 5.5

**Lane:** `research/2026-12-27-refresh/plan/anthropic-fable-haiku/` · **Brief:** `x4-claude-incr.md` · **Plan:** `PLAN.md` rev 50, WBS 4.1/4.3 · **Checker run:** `python3 -I …/check_deliverables.py` → exit 0 (reproduced). No files edited. 3 spot-check fetches (all HTTP 200: holiday-promo, Fable-on-plan, API-pricing); everything else verified against archives.

## Per-check verdicts

### (1) Four stages in order, fed forward, hashes — **FAIL (narrow)**
- Order/feed-forward **PASS**: MANIFEST fetch instants run stage1 `07:49:20–07:50:36Z` → stage2 fresh `07:51:11–07:51:52Z` → stage3 `07:52:45Z` → stage4 `07:53:39–07:56:04Z` (2026-12-27). Stage3 `evidence.jsonl` locators cite `stage1/archive/…`; stage2 re-tests stage-1 candidates; stage4 MANIFEST URLs state "byte-identical import from stages 1-2" plus 5 fresh fetches.
- Hashes **PASS** where checked: I recomputed **all 133 MANIFEST rows** (0 mismatches) and all 8 `reports.json` archives in `reports`+`excludedCandidates` (Apprehensive `96b9f21e…`, orwamahmoud `26554e44…`, #114796 `0d58f55b…`, #119769 `0079a3a6…`, #119320 `ba69c200…`, #114399 `150b77c3…`, #116550 `2b8f7a41…`, Wokey `34487070…`).
- **FAIL:** `reports.json:carriedOutsideWindow[huryn-max5x-fable52-month]` cites `stage1/supplement/huryn-x-2123650574373605874.json` (SHA `1d71ce26…`) — **that file does not exist in the lane** (`stage1/supplement/` absent). The identical-hash file exists only in the 2026-12-17 template lane. Unlike Apprehensive (correctly copied byte-identical into `stage2/archive/`), Huryn was never copied in. The executor report's "hash verified byte-identical in this lane" is therefore false as a pointer.

### (2) Candidate verdicts vs window / Dec-21 split / meter-tied exact-model rules — **PASS (outcome-invariant caveats below)**
- **Huryn** (Max 5x × Fable, measured 2026-11-19/20): correctly out of window 2026-11-27..12-27, pre-split. Exclusion right; evidence pointer broken (see H1).
- **Apprehensive** (Ultra × Fable, $712/wk): archive `retrieved_on` = 2026-12-02 and selftext confirms "A full week (100%)… Fable: $712", 4-week fit. Partly-in-window and pre-split (before 12-21) — disclosed. Counted as firm; see M2.
- **orwamahmoud** (2026-12-13, in window, pre-split): archive `bsky-0.json` contains verbatim "entire weekly Fable allowance (50% of my $200/month Claude plan's weekly limit)… 1.43B Fable 5.2 tokens ≈ $563.43". Tier correctly provisional. Repricing recomputed exactly: 5,836 in / 3.66M out / 9.39M writes / 1.421B reads at $8/$40/$10-or-$16/$0.20 = **$524.55 / $580.89** half-week → **$1,049.09–$1,161.77** full-week. O86: 1,049.09 > 1.20×712 = 854.40 → discordant ✓. Provisional partner means no admission on any basis.
- **Excluded, reasons stated and archives confirm:** #114796 (Five-hour 100% / Weekly 15% / Weekly-Fable 28%, $81.86; tier unstated, 98/2 mix → T/M/5H ✓); #119769 Fable column ($125/$204/$155 in mixed total, "Limit reset used, Dec 22" → mixed + O112, crosses split ✓); #119320 (unpriced, "not a billable-token estimate" ✓); #114399, #116550 (unpriced/unstated ✓); Wokey (aggregator ✓).
- **Haiku cells / Fable×Pro:** zero priced reports is consistent with reached venues; Fable×Pro "no included allowance" confirmed in archives (pricing page Fable row "No / Usage credits" on Pro; help article "run on pay-as-you-go usage credits"). Post-2026-12-21 partition correctly empty (only priced span #119769 excluded on independent grounds).

### (3) Proposed change records — **PASS in substance, Medium typing risk**
One record only: `anthropic-fable-pro-credits-only-confirmed-2026-12-27`, type `availability`, date 2026-12-27, plans [Pro, Team standard, Enterprise standard-legacy]. Its three source hashes all recompute **MATCH**, and quotes verify in-archive (credits-only sentence; API table "Fable 5.2 … $8/$40/$10/$16/$0.20", "Haiku 5.5 $0.10…$0.50 / $0.50…$2.50"). No Fable/Haiku-specific change since 2026-12-17 is supported; Dec-21 holiday terms are correctly carried-not-re-proposed (promo archive: "From December 21, 2026 at 11am PT to January 3, 2027 at 4pm PT, your usage goes twice as far… counts half as much…"; banked-reset quote present). Risk in M1.

### (4) `search-log-entry.json` shape — **PASS**
`searchedOn: 2026-12-27` ✓, `targetedCells: true` ✓, **no `freshnessCheck` key** ✓, `providers: ["Anthropic"]`, `models: ["Claude Fable 5.2","Claude Haiku 5.5"]`, `plans: ["Claude Pro","Claude Max 5x","Claude Max 20x"]` ✓, four stages in mandated order with outcomes and stage-README records ✓.

### (5) Checker execution and honesty — **exit 0 reproduced; checks real but incomplete → FAIL on completeness**
Reproduced: 19 structural + 2 substantive PASS, exit 0. The hash/existence/stage-shape/stage-4-verify checks are **real, not tautological** (full SHA-256 recomputation; I independently matched them). Stage3's 15/15 quotes and 11/11 claims sample-verified independently (15/15 substring after normalization). Blind spots that let H1 through: it iterates only `reports`+`excludedCandidates` (never `carriedOutsideWindow`); `searchedOn` checked only for truthiness (the sole "2026-12-27" in the script is the docstring example); `changeRecords`, verdicts, O86, windows, and README-table consistency unchecked; duplicate MANIFEST rows counted twice.

### (6) No edits outside lane — **PASS**
Lane folder is untracked-new (`?? research/…/plan/anthropic-fable-haiku/`, 220 files); `git diff` inside the lane is empty. Other worktree modifications (`data/price_records.json`, `valuerank/*`, `tests/*`, other plan lanes) pre-date/coincide with parallel lanes and are not attributable to this executor; no Anthropic-plan file outside the lane was touched. (The `triage/x4-claude-incr.report.md` copy is the orchestrator's.)

### (7) Unreachable venues / venue-bounded zero — **PASS**
Per-stage `not-reached.tsv` carry ISO attempt instants: Arctic Shift HTTP 500×3+301-loop (stage1 `07:49:39–07:50:01Z`), retries stage2 `07:51:20–07:51:30Z`, stage4 retry `07:53:44Z` 301; LINUX DO 403; GitHub rate-limit 403 then success. `search-log-entry.unreachable`, README gaps, and stage4 README ("Reddit coverage gap remains a stated gap, not a 'none found'") bound every zero verdict to reached venues. Low notes below.

## Objections

**High**
- **H1 — Huryn archive missing; checker blind to it.** Fix: copy `research/2026-12-17-ember-1-1-admission/plan/anthropic/stage1/supplement/huryn-x-2123650574373605874.json` byte-identical into the lane (e.g. `stage1/supplement/…` as cited, + MANIFEST row), extend `check_deliverables.py` to hash `carriedOutsideWindow` archives and assert `searchedOn == "2026-12-27"`, rerun to exit 0. No search redo needed.

**Medium**
- **M1 — Confirmation record could be mis-ingested by WBS 4.3.** `direction: "neutral (confirmation, no change)"` is not registry grammar (cf. PLAN 4.3: directions like this fail `check_directions`), `date` is a confirmation date not a change/first-seen date, and one record conflates Fable-credits plans with Haiku/API scope (plans field omits Free/Max/Ultra). Text mitigates ("No new typed record", "No partition split"), but 4.3 needs an exact guard. Fix: add explicit `"proposeToRegistry": false` (or move to `notes`) and state the plans field covers only the Fable-credits scope.
- **M2 — Apprehensive counted firm/in-window on an ambiguous basis.** A 4-week fit ending 2026-12-02 is mostly pre-window, and `reports.json` admits $712 may be full-week or 50%-cap (356 vs 712) with "recorder must choose" — yet the headline O86 "DISCORDANT" cell rests on the 712 choice. Verdict is invariant (partner provisional; discordant on every basis I tested), but the report doesn't say so. Fix: add one sensitivity sentence to `reports.json` cells[2]/flags stating exclusion of Apprehensive or either basis leaves 0 admitting pairs.

**Low**
- **L1 — MANIFEST duplicates:** stage2 rows for #114796/#119320 duplicated (22 rows/20 files); stage4 notes duplicated (71 rows/58 distinct). "133 rows" inflates distinct archives (127). Dedupe or annotate.
- **L2 — Stage4 verdict table has 9 rows** (Team standard+premium combined) vs the 10-row standard used elsewhere.
- **L3 — Stage-1-only candidates** (#113534, #116642, digitalmatters explainer) have reasons in `stage1/README.md` but are absent from `reports.json:excludedCandidates`; add or cross-reference.
- **L4 — Unreachable instants uneven:** search-log `unreachable` is a string without instants (instants only in TSVs); stage3 rows are minute-precision duplicates of stage2 retries; X has no attempt (no tool — acceptable, but say "not attempted").
- **L5 — Stage-4 thinness disclosed honestly** (1.0 wall-minute; 55–80-source target unmet; browser-fetcher skipped). Accepted "by hand" per brief/templates; no padding — correct handling, noted for the Orchestrator.

## Verdict

**FAIL — narrowly, on evidence traceability (H1), not on substance.** Every cell verdict (no cell admitted; Ultra discordant/provisional; Haiku zero; Fable×Pro credits-only), the partition treatment, the pricing/repricing arithmetic, and the search-log shape independently verify. Fix H1 (copy Huryn archive + close the two checker blind spots), preferably M1/M2 wording in the same pass, rerun the checker, and this lane passes without re-running any stage.

<!-- tool calls: {"ctx_read": 11, "ctx_ls": 1, "read": 2, "ctx_grep": 1, "bash": 15} -->
