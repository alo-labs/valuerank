# Assessment of PR #7 and PR #41 — for the owner's decision list (WBS 8)

Date of evidence: this session, 2026-12-27/28. Docs-only deliverable: no code was
changed, so TDD does not apply (no behaviour change, no test run — see §C).
Plan basis: `research/2026-12-27-refresh/PLAN.md:529` (WBS 8: "#7 stays open for the owner" …
"PR #41 assessment against v9") and `PLAN.md:457` ("Then PR #7: close as superseded
by #18").

## 0. Method and headline evidence

Commands run (read-only; `gh` only, no git state touched):

- `gh pr view 7 --json files,body,…`, `gh pr diff 7`, `gh pr view 18 --json files,body,…`,
  `gh pr diff 18`, `gh pr view 41 --json files,body,mergeable,mergeStateStatus`, `gh pr diff 41`.
- `git fetch origin main` was attempted and failed in this sandbox:
  `error: cannot open '…/FETCH_HEAD': Operation not permitted`. Fallback evidence:
  `git ls-remote origin main` returned `887719529a272706b40513a4b3a693968f7cabc6`,
  identical to `git rev-parse origin/main` — so the local `origin/main` ref used
  below is current. All "on main today" claims cite `git show origin/main:<path>`
  or `git grep … origin/main` output, or a `file:line` on `origin/main`.
- `git merge-tree <base> origin/main <head>` (old three-argument, read-only form;
  the `--write-tree` form fails on sandbox temp-file permission) for #41 and #7.
  For #7: `git merge-tree 2b81c407 origin/main 9019825` shows conflicts (155
  conflict markers), matching gh CONFLICTING/DIRTY.
- The v9 reference is `research/2026-12-27-refresh/release/v9-subagent-rules-excerpt.md`
  (cited below as `excerpt:<line>`; bullets are at lines 3–17).

Headline states, observed:

| PR | State observed | Head / base | Mergeable |
|---|---|---|---|
| #7 "Apply the landscape research handoff…" (`claude/wizardly-hypatia-gt1ci8`, opened 2026-12-01) | OPEN | head `90198257`, base `2b81c407` (`gh pr view 7 --json mergeable,mergeStateStatus,state,headRefOid,baseRefOid`) | `CONFLICTING` / `DIRTY` |
| #18 "Port the landscape positioning (PR #7) onto v3.9.0" | MERGED 2026-12-04T11:34:12Z, merge commit `0726c17a` (`gh pr view 18 --json mergedAt,mergeCommit`) | sole parent shown by `git log -1 0726c17a` as `d9832fb2…` (squash-style merge) | — |
| #41 "Subagent rules: Claude ladders through Pi on the Mac; full ladder reviews" (`claude/subagent-rules-1797074870`, opened 2026-12-12) | OPEN | head `8c081306`, base `e4b11b43` (`gh pr view 41 --json baseRefOid,headRefOid`) | `CONFLICTING` / `DIRTY` |

File-set comparison #7 vs #18 (`gh pr view 7/18 --json files`, diffed in Python):
64 files in #7, 66 in #18, **63 files common**. Only in #7:
`planning/handoffs/HANDOFF-2026-12-10-pr7-landscape.md`. Only in #18:
`research/2026-10-19-methodology-codesign/ledger.md`,
`research/2026-10-19-methodology-codesign/perplexity/RESUME.md`, and `node_modules`
(a symlink to `/home/claude/valuerank/node_modules`, seen in `gh pr diff 18`;
`git ls-tree origin/main node_modules` is now empty — it is absent on main today).

#18's own body says, verbatim: "Supersedes #7." (`gh pr view 18 --json body`).

---

## A. PR #7 vs merged PR #18 — test of "close #7 as superseded by #18"

### A.1 The four substantive changes of #7, clause by clause

#7's body (observed via `gh pr view 7 --json body`) lists four items:
(1) positioning copy, (2) plan-basis presentation, (3) neighbour watch,
(4) licensing check. Each is present on `origin/main` today — but in #18's
evolved wording, not #7's original wording. The pattern is uniform: #18 carried
the substance and then improved nearly every sentence after review (the review
record is at `research/2026-10-19-methodology-codesign/perplexity/RESUME.md:133`
on origin/main: seven High findings on #18's text (which ported #7's sentences) were "all folded").

#### (1) Positioning text — present, evolved

- Module: `valuerank/positioning.py` exists on origin/main
  (`git show origin/main:valuerank/positioning.py`, lines 18–52 hold `CLAIM`,
  `CONFLICT_OF_INTEREST`, `NEIGHBOURS`, `HOW_VALUERANK_DIFFERS`).
- Claim wording changed. #7: "with every number graded as measured, claimed,
  estimated or assumed" (10 words; `gh pr diff 7`, `valuerank/positioning.py` hunk).
  #18/main: "with an evidence grade beside every figure" (7 words;
  `origin/main:valuerank/positioning.py:19-21`, also `origin/main:README.md:11`,
  `origin/main:methodology.md:12`). #18 also added "The Plan ranking that carries
  this join is exploratory" (`positioning.py:20-21`).
- Neighbour families: #7 and #18 name the same three families (Artificial
  Analysis; BenchLM/list-price aggregators; Wokey/RemakeBench). The `difference`
  text differs in detail — e.g. main's RemakeBench clause says it "shows quality
  evidence beside its allowance table but publishes no ranked figure joining
  them" (`positioning.py:43-44`), which is #18's wording, not #7's shorter
  "measure what a subscription allowance is worth at API rates" (`gh pr diff 7`).
- Conflict-of-interest note: present on main (`positioning.py:23-28`), extended
  in #18 with "(twelve tabled, plus LM Market Cap)".
- Plan-unit / failure-rate / upstream / most-favourable-tier caveats: all present
  on main as `PLAN_UNIT_CLAIM` (`positioning.py:54-60`), `FAILURE_RATE_CAVEAT`
  (`:61-64`), `MAXIMUM_RULE` (`:65-73`), `aa_dependence_note` (`:93-99` region).
  Each differs from #7's sentences (diffed via `gh pr diff 7` vs `gh pr diff 18`):
  #7's unit claim was "measured on a cache-heavy workload and taken at full
  utilisation"; main's is route-relative ("What it rests on differs by route and
  is printed on each", `positioning.py:55-56`) and now names Wokey/O235
  (`positioning.py:56-58`) — a v3.12.0 fact #7 cannot contain. #7's maximum-rule
  justified "most favourable plan tier rather than a median of competing
  measurements" and claimed measurements "disagree by up to 1.7 times"; #18
  removed the 1.7× claim (RESUME row 185 lists it as a High finding) and main's
  `MAXIMUM_RULE` instead gives per-provider tier spreads (`positioning.py:66-72`).

#### (2) Plan-basis evidence — present, evolved, and #7's numbers are now wrong

- Snapshot and loader exist on main: `data/plan_allowance_measurements.json`
  (`git show origin/main:…`, `"asOf": "2026-12-17"` at line 3 — later than both
  #7's and #18's 2026-10-17 snapshot) and `valuerank/plan_allowances.py`
  (`current_measurements` at `:64`, `allowance_range` at `:71`).
- #18 added machinery #7 does not have: `supersededBy` handling (measurements
  taken under a changed allocation are "listed but left out of the plan's range",
  `origin/main:data/plan_allowance_measurements.json:5`, and
  `plan_allowances.py:64-67,88-89`), the `unverified_report` evidence class
  (`data/plan_allowance_measurements.json:7-9`), `ranked_route_ids` /
  `ranked_rows_sentence` (`plan_allowances.py:99,106`), and a `changeNote` for
  Anthropic's 2026-10-30 Max 20x change. None of this is in `gh pr diff 7`.
- Consequence: #7's published ranges include superseded figures. #7's ChatGPT
  Pro 200 range runs to "$2,200 per week (… 44× …)" (`gh pr diff 7`, README hunk);
  main's range is the current allocation only, because pre-2026-09-29 figures are
  marked `supersededBy` (`data/plan_allowance_measurements.json:61` observed via
  `git grep supersededBy origin/main`). Merging #7 today would re-publish stale
  ranges and contradict RESUME row 185's folded High findings.
- Templates/view-model/emitter: the same files changed in both PRs
  (`valuerank/site/viewmodel.py`, `…/templates/{plans,model,methodology}.html`,
  `…/partials/positioning.html`, `valuerank/emit_docs.py`,
  `valuerank/site/evidence.py`); added-line diff shows #18's versions are
  supersets/corrections (e.g. `model.html` in #18 renders the full
  `aaDependence` note; #7 rendered only version+date). `docs/site-data-contract.md`
  added lines are identical in #7 and #18 (empty only-7/only-18 sets in the diff
  comparison) — see the stale-docs note in A.3.

#### (3) Neighbour watch — present verbatim

`docs/refresh-and-release.md` added lines are identical in #7 and #18 (empty
symmetric difference). On origin/main the watch stands at
`docs/refresh-and-release.md:44-52`: "Neighbour watch (check on every refresh…)"
with RemakeBench (`:46`), Wokey (`:47`), BenchLM (`:48`), Klu (`:49`) and
SuperCLUE (`:50`). Nothing in #7's version is missing.

#### (4) Licensing check — present, but reversed in stance by owner decision

- #7 recorded an open check: heading "## Open licensing check" and text ending
  "falls under those terms is unresolved" (`gh pr diff 7`, `AGENTS.md` /
  `methodology.md` hunks), with a required pre-commercial-framing action.
- #18 replaced that stance with the owner's position (decision O229,
  2026-12-04): main's text is "ValueRank's owner states that ValueRank is a
  non-commercial endeavour" (9 words; `origin/main:valuerank/positioning.py:74-83`,
  `LICENSING_STATUS`; `origin/main:AGENTS.md:44-48`, headed "## Upstream data
  licensing (owner position)"; `origin/main:methodology.md:231-233`).
  The pre-commercial confirmation action survives in evolved form at
  `origin/main:AGENTS.md:48` ("it needs a new owner decision, and before it, a
  confirmation from Artificial Analysis…").
- Verdict: #7's licensing text is not merely carried — it was superseded by an
  explicit owner decision recorded in #18. Restoring #7's wording would
  contradict O229.

### A.2 Anything in #7 NOT carried by #18 or main?

Exhaustive check: file sets (63 common, §0), then added-line symmetric
differences for every common file (`gh pr diff 7` vs `gh pr diff 18` parsed in
Python). Findings:

1. **`planning/handoffs/HANDOFF-2026-12-10-pr7-landscape.md` (27 lines) — the
   only file exclusive to #7.** Absent on main today (`git show
   origin/main:planning/handoffs/HANDOFF-2026-12-10-pr7-landscape.md` fails;
   `git ls-tree origin/main planning/handoffs/` lists only
   `HANDOFF-2026-11-29.md`). Its content (from `gh pr diff 7`) is a resume note:
   branch/PR pointers, "Done: … `npm run verify` green", and "Left: the merge …
   the review is outstanding" plus post-merge live-site confirmation steps.
   **Does it still matter at v3.13/v3.14? No.** Every "Left" item was completed
   by #18 itself: merged 2026-12-04, reviewed (RESUME row 185: "all folded"),
   and published since v3.9.0. Its only residual value is provenance, and that
   already exists on main in another form: `planning/pr7-port-onto-v3.8.0/`
   (`pr7-port-onto-v3.8.0.patch` + `.README.txt`, observed on origin/main)
   archives the port patch. Salvaging the handoff file would be a one-file docs
   commit if the owner wants it — it is not a reason to keep or merge #7.
2. **#7's original sentences** (claim grading list, "up to 1.7 times", "cache-heavy
   workload and taken at full utilisation", "Open licensing check … unresolved",
   ranges including superseded figures): each was deliberately replaced in #18,
   several as folded review findings (RESUME row 185, `origin/main`:
   "stale Index version, "up to 1.7 times", … licensing status against the owner
   statement, ranges covering no ranked row"). None should be restored at
   v3.13/v3.14; they are stale against O229 (licensing), O235/Wokey medians
   (`positioning.py:56-58`), and the superseded-measurement exclusions.
3. **Nothing else.** Every other #7 file, test, fixture and generated output has
   a common-file counterpart in #18, and the evolved versions are on main
   (spot-checked: `valuerank/positioning.py`, `valuerank/plan_allowances.py`,
   `data/plan_allowance_measurements.json`,
   `valuerank/site/templates/partials/positioning.html`,
   `tests/test_plan_allowances.py` all exist on origin/main via `git show`).

### A.3 Residual doc drift (not a #7-retention reason)

Two docs on main still describe #7's original wording, because #18 carried
#7's doc text verbatim and later positioning revisions did not update them:

- `origin/main:docs/architecture.md:35` still says the module explains "why the
  Plan ranking takes the most favourable plan tier" and "the open licensing check".
- `origin/main:docs/site-data-contract.md:150` still says "`licensing` is the open
  reuse-terms check" and repeats the "most favourable plan tier rather than a
  median" rationale.

This is real drift against `positioning.py:65-83` today, but it exists
independently of #7's open state; closing #7 neither causes nor fixes it. It
wants a small docs fix (candidate for the v3.14 doc pass), not a #7 merge.

### A.4 Recommendation for PR #7

Options, recommended first. (One-line pro/con each.)

1. **Close as superseded by #18 — recommended.**
   - Pro: matches #18's own "Supersedes #7" and PLAN.md:457; main already carries
     the evolved substance (A.1), so nothing is lost.
   - Con: the exclusive handoff file (A.2.1) is lost unless salvaged separately —
     a one-file commit, and its content is already obsolete.
2. **Update to v9/current then merge** (i.e. rebase #7 onto main and merge).
   - Pro: could preserve the handoff file and close with a merge commit.
   - Con: after rebasing onto main the diff collapses to wording #18 already
     superseded; merging risks reverting O229/O235 text — pure churn, new review.
3. **Leave open for the owner.**
   - Pro: zero action; the owner sees the history unaided on return.
   - Con: a `CONFLICTING` PR whose text contradicts current O229/O235 wording
     misleads future readers; PLAN.md:529 already records the recommendation
     path (decision list, no card), so "open" adds no information.
4. **Merge as is.**
   - Pro: none — it cannot merge: `gh` reports `CONFLICTING`/`DIRTY`.
   - Con: would conflict/revert weeks of positioning evolution since #18 (A.1–A.2).

---

## B. PR #41 vs the owner's v9 rules

### B.1 What #41 changes

Three files (`gh pr view 41 --json files`): `AGENTS.md` (+9/−2),
`planning/handoffs/HANDOFF-2026-11-29.md` (+2/−2),
`research/2026-10-19-methodology-codesign/ledger.md` (+5/−0).
The normative text is the new `AGENTS.md` § Subagents at the PR head
(`git show 8c081306…:AGENTS.md:54-66`); the handoff (`:70`, `:136`) and ledger
(`:3243-3246`) restate it in dated form. Clause numbering below follows the
head's `AGENTS.md` lines. Quotes are ≤15 words each, both sides where stale.

### B.2 Clause-by-clause vs v9 excerpt

| # | #41 clause (head line) | Verdict vs v9 | Evidence (quotes ≤15 words) |
|---|---|---|---|
| C1 | "never launch from the cloud in place of the Mac" (`AGENTS.md:55`) | **Stale (too absolute).** v9 allows one cloud exception #41 omits. | #41: "never launch from the cloud in place of the Mac" vs v9 `excerpt:3`: "NEVER launch further cloud sessions or cloud subagents" — but `excerpt:3` continues "except for bulk/heavy pre-CI testing", and `excerpt:17` requires that testing in cloud sessions. #41 has no such exception. |
| C2 | Pi on the Mac; "`--freehand` above Sonnet, plain Pi at or below Sonnet" (`:55`) | **Matches (Claude subset).** | v9 `excerpt:4`: "Pi --freehand for every model above Sonnet/Sol" and plain Pi for Haiku/Sonnet. #41's threshold agrees for Claude models. |
| C3 | "Ember 1.1 at Max, run through Pi in `--freehand` mode" … "first rung and floor" (`:55`) | **Stale — contradicts v9 twice.** | v9 `excerpt:4`: "Use plain Pi for Ember (until the planned Ember benchmark settles it)" — plain, not `--freehand`. Start rung: `excerpt:12`: "Executor low Ember Minimal; medium Ember XHigh" — not Ember Max as floor. No `free-first` combo exists in v9. |
| C4 | "Ember 1.1 is a fixed version" (`:55`, `:61`) | **Matches.** | v9 `excerpt:7`: "Ember = Ember 1.1 (fixed)". |
| C5 | "must route through OmniRoute to Claude itself; if one doesn't, stop" … "Never substitute another model family" (`:55`) | **Stale in part; v9-absent in part.** | The stop-and-tell half matches v9's spirit (`excerpt:4`: "tell me if my Mac/Pi/launcher unavailable"). But v9 has no OmniRoute-routing condition (absent), and its family rule is conditional, not absolute: `excerpt:4`: "use Codex model ladder ONLY when I ask for Codex/GPT models". #41's "Never substitute another model family" forbids what v9 permits on request. |
| C6 | "Mac is always online: on any latency or disconnect, retry every minute" … "never mark it unavailable" (`:55`; ledger `:3246`) | **Stale — directly conflicts with v9.** | #41: "retry every minute, never mark it unavailable" vs v9 `excerpt:4`: "tell me if my Mac/Pi/launcher unavailable" and "NEVER silently switch launchers". v9 requires reporting unavailability; #41 forbids recording it. |
| C7 | "Each tier starts at its first rung, which is also its floor" (`:56`) | **Matches.** | v9 `excerpt:10`: "Start at role/tier's start rung (=floor)". |
| C8 | low ladder: "low: Ember 1.1 Max > Haiku High > Haiku XHigh > Haiku Max…" (`:57`) | **Stale.** Wrong start rung/efforts; "Haiku High" is not a v9 rung. | v9 `excerpt:11`: "Claude Ember Minimal>Ember Low>Ember Medium>Ember High>Ember XHigh>Ember Max>Haiku XHigh…" and `excerpt:12` low starts at Ember Minimal. #41 starts at Ember Max and inserts Haiku High. |
| C9 | medium ladder: "Ember 1.1 Max > Haiku Max > Sonnet High…" (`:58`), "(default if unsure)" | **Stale start; tail matches.** Default matches (`excerpt:9`: "medium (default if unsure)"). | v9 `excerpt:12`: "medium Ember XHigh, skipping Haiku XHigh/Terra Low" — #41 correctly skips Haiku XHigh but starts at Ember Max, omitting five Ember rungs. From Haiku Max onward the sequence agrees with `excerpt:11`. |
| C10 | high ladder: "Ember 1.1 Max > Sonnet High > Opus Medium…" (`:59`) | **Matches.** | v9 `excerpt:12`: "high Ember Max, skipping Haiku XHigh+Haiku Max/Terra" — the effective Claude sequence from Ember Max through Sonnet High, Opus Medium/High, Fable Medium, Opus XHigh, Fable High is identical in both. This is the only tier ladder #41 gets fully right. |
| C11 | design ladder: "Opus High > Fable Medium > Opus XHigh > Fable High" (`:60`), scoped to "visuals and final PDF, Word, PPT, Google Docs or Slides files only" | **Matches on rungs; scope clause absent from v9.** | v9 `excerpt:12`: "Designer Opus High/Sol High" — same Claude start rung (design tail inferred from the excerpt's Claude ladder, line 11, and the Designer start rung, line 12). The file-type scope restriction appears nowhere in the excerpt (v9 defines Designer by work type at `excerpt:8-9`, not by file type). |
| C12 | "The Design and Advisor ladders have no Ember rung" (`:61`) | **Matches in effect; incomplete.** | v9 Advisor starts at Opus High / Fable Medium / Opus XHigh by tier (`excerpt:12`) — no Ember start, as #41 says. But #41 omits the Advisor rungs entirely (see B.3) and the v9 super-high tier. |
| C13 | ""Opus", "Sonnet", "Haiku" and "Fable" mean the latest available version; Ember 1.1 is fixed" (`:61`) | **Matches.** | v9 `excerpt:7`: "use the latest available version, except fixed: Ember 1.1". |
| C14 | "Name the model and the pinned effort in every brief" (`:61`) | **Incomplete (naming, not v9's served-from-logs proof).** | v9 `excerpt:16`: "Report actual served model/effort proven from launcher/router logs per run" — v9 requires evidence from logs, not just naming in the brief. |
| C15 | Ladder reviews: "A review runs the whole ladder for its tier" … "Repeat until a full ladder run finds no Critical, High or Medium issue" (`:62`; 22 words across the ellipsis) | **Stale — the largest divergence.** | (a) Scope: #41 "applies to O209-style methodology reviews and to every other review" (11 words) vs v9 `excerpt:14`: "ONLY for the once-per-release review of a release candidate" and "NEVER for other work". (b) Ladder: #41 uses the tier ladder incl. Opus/Fable rungs; v9's review round is six Ember rungs only, "every rung through plain Pi" (`excerpt:14`). (c) Triager absent in #41 vs `excerpt:14`: "Triager rates each rung's findings before the next rung". (d) Stop rule: #41 stops after one clean full run; v9: "Stop after two consecutive clean rounds", same rule at `excerpt:13`. The shared core — findings accumulate, fixes only after the top rung — does match (`excerpt:14`: "Fix accepted ones only after the whole ladder finishes"). |
| C16 | "Fix material deficits through the ladder rules above" (`:64`, replacing same-model rework) | **Stale (vague where v9 is specific).** | v9 `excerpt:10`: "After failed review, new fixer one rung higher" … "pause escalating and rethink" and `excerpt:8` Verifier reruns "one rung higher" if inadequate. #41 names no escalation, rung Assessor, or two-failure pause. |
| C17 | Retained, unchanged clauses: bounded scope/preserve others (`:63`); micro-report (`:65`); `subagent-model-scores.csv` (`:66`) | **Absent from v9 excerpt** (not contradicted). | The excerpt contains no scores-CSV or micro-report rule; its brief rule (`excerpt:16`: "objective, scope, owned files, inputs, acceptance criteria, work limit") is stricter than `:63`. These were carried over from current main unchanged — keeping or dropping them is an owner choice (see §D). |
| C18 | Preamble: replaces "the GPT-6.1 Sol Medium rule", '"Codex only" and "Ember 1.1 Max only"' (`:55`; ledger `:3244`: "subagents use Claude models only") | **Stale absolutism.** | v9 is Claude-by-default but retains a Codex ladder (`excerpt:4,11`) and puts first-level Claude Projects threads in the cloud (`excerpt:3`: "Only first-level Claude Projects threads run in the cloud"). "Claude models only" overstates both. |
| C19 | Ledger addition: "OmniRoute no longer reroutes Sonnet or Haiku to Ember" (head `ledger.md:3246`) | **Absent from v9.** | No counterpart in `excerpt:3-17`; an operational note from 2026-12-12 with no v9 basis either way. |

### B.3 v9 material absent from #41 entirely

For an "update to v9" these would all need adding (each cited to the excerpt):

- Cloud/Mac topology: first-level threads only in cloud; delegated work in
  Mac sessions started via Remote Control/folder access; bulk-testing exception
  (`excerpt:3`), and the Testing rule (`excerpt:17`: "bulk/heavy pre-CI testing
  in Claude cloud sessions… NEVER on the Mac; Mac light testing only").
- Launcher discipline: "Start Pi ONLY through launcher scripts (e.g. pirun)"
  (`excerpt:5`); "NO native subagents" and never assume cloud reaches the Mac
  (`excerpt:4`).
- Parallelism/effort economy (`excerpt:6`); pinned model versions, Triager's
  fixed Opus 5.5 Medium, Projects threads starting on Opus 5.5 High,
  no mid-session Orchestrator change, no Fast mode unless asked (`excerpt:7`).
- The full role set — Orchestrator, Executor, read-only Advisor, Verifier-as-
  Assessor, plan-only Reviewer, Validator, binding Triager (`excerpt:8`) — of
  which #41 captures none.
- Escalation mechanics: one rung higher after failed review, pause after two
  failed repairs, improve inputs at top rung (`excerpt:10`).
- The complete Claude and Codex ladders from Ember Minimal up (`excerpt:11`)
  and per-role start rungs incl. Advisor medium/high/super-high, Validator,
  fixed Reviewer+Verifier Ember Max (`excerpt:12`). #41's ladders (C8–C10)
  descend from a 2026-12-12 snapshot and must not be patched rung-by-rung;
  they need wholesale replacement.
- High-tier job loops (RCA/SOA/P/A/V/Val + Triager + two-clean-rounds end)
  (`excerpt:13`); mandatory Advisor consultation before plans/replans
  (`excerpt:15`); brief fields plus served-model-from-logs reporting
  (`excerpt:16`).

### B.4 Mergeability onto origin/main today

- `gh pr view 41 --json mergeable,mergeStateStatus` → `CONFLICTING` / `DIRTY`.
- Has the Subagents section changed on main since 2026-12-12? **No.** Byte
  comparison of the `## Subagents` section: base `e4b11b43` and `origin/main`
  are identical (Python section extraction over `git show <rev>:AGENTS.md`;
  main's section is at `AGENTS.md:54-60` and still carries the GPT-6.1 Sol
  Medium rule at `:56`). `AGENTS.md` did change since the base — O234 appended
  to the O232 bullet and a new O236 bullet (`origin/main:AGENTS.md:28-29`, from
  commits `d9502501` #44, `844a7493` #45, `c69cd76e` #46) — but not in
  § Subagents. #41's `AGENTS.md` hunk therefore still applies cleanly
  (confirmed by `git merge-tree e4b11b43 origin/main 8c081306…`: AGENTS.md
  merges with no conflict markers).
- `planning/handoffs/HANDOFF-2026-11-29.md` is unchanged base→main
  (`git diff e4b11b43 origin/main -- <path>` empty) and merges cleanly.
- The sole conflict is the ledger EOF append collision: main appended
  O234/O235/O236/E365/re-capture entries at the same EOF point #41 appends to
  (base 3,242 lines → main 3,279 lines; #41 head 3,247 lines). `git merge-tree`
  shows `<<<<<<< .our … >>>>>>> .their` at the ledger tail. Trivially
  resolvable by keeping both appends — but if the text is being updated to v9,
  the #41 entry should be rewritten, not merely re-appended (see §6).

### B.5 Recommendation for PR #41

Options, recommended first. (One-line pro/con each.)

1. **Update to v9 then merge — recommended.**
   - Pro: main's § Subagents still mandates the obsolete GPT-6.1 Sol Medium rule
     (`AGENTS.md:56` on origin/main); #41's chassis (replace the bullet, keep
     scope/validate/report clauses) is the right vehicle, and AGENTS.md +
     HANDOFF merge cleanly today (B.4).
   - Con: the update is a rewrite, not a tweak — ladders (C8–C10), review
     procedure (C15), retry rule (C6) and omitted roles/testing (B.3) all
     change, plus the ledger conflict; the owner must confirm the excerpt is
     the publishable v9 text.
2. **Merge as is.**
   - Pro: fastest way to retire the GPT-6.1 Sol rule from `AGENTS.md`.
   - Con: enshrines 2026-12-12 ladders that contradict current v9 on start
     rungs, Ember launcher mode, review scope/stop-rule and Mac availability
     (C3, C6, C8–C9, C15) — the repo would then disagree with the live rules
     in the opposite direction.
3. **Close as superseded.**
   - Pro: avoids publishing stale text; v9 already governs live sessions via
     project settings.
   - Con: superseded by nothing in-repo — `AGENTS.md:56` keeps instructing
     future sessions to use GPT-6.1 Sol Medium (drift already noted at
     `PLAN.md:451-452`), so closing without a replacement leaves the worst text.
4. **Leave open for the owner.**
   - Pro: no action while the owner is away; WBS 8 is explicitly post-live
     housekeeping (`PLAN.md:529`).
   - Con: a `CONFLICTING` PR presenting Dec-12 ladders as current rules invites
     accidental use; its only conflict is a trivially resolvable append (B.4).

---

## C. TDD note and deviations

- **TDD does not apply**: this is a docs-only assessment (one new Markdown
  file, no code, data or behaviour change), so no red/green test cycle was run
  and none is claimed. `PLAN.md:529` scopes this WBS 8 item as assessment only.
- Deviation from the brief's method: `git fetch origin main` failed on sandbox
  permission (`FETCH_HEAD`: Operation not permitted). Mitigation: `git
  ls-remote origin main` proved the local `origin/main` ref current
  (`88771952…` both ways, §0), and all main-side claims were re-derived with
  `git show`/`git grep`/`git merge-tree` against that ref. No git state,
  branch or file outside the owned file was modified; `gh` was read-only.

## D. Open questions for the Orchestrator

1. **Publishable v9 text?** The excerpt (`v9-subagent-rules-excerpt.md:1`)
   states it is "copied verbatim from the project settings, 2026-12-27".
   Should the updated #41 publish it verbatim into `AGENTS.md`, or a condensed
   repo version that points at the project settings? (15 bullets is long for
   `AGENTS.md`; condensation is an owner wording decision.)
2. **Scores CSV and micro-report (C17):** absent from the v9 excerpt but live
   in current `AGENTS.md:59-60`. If #41 is updated to v9, are
   `subagent-model-scores.csv` and the micro-report dropped, kept, or moved?
3. **HANDOFF-2026-11-29.md:** #41 marks the old reviewer note "Superseded on
   2026-12-12" (head `:70`). An updated PR needs a new dated supersession —
   amend the dated note or leave it as history with a later entry?
4. **Ledger entry (head `:3243-3246`):** rewrite the 2026-12-12 entry in place
   to v9 wording, or append a new dated entry recording the correction?
   (History integrity vs. single canonical statement.)
5. **#7 handoff salvage (A.2.1):** worth a standalone one-file commit of
   `HANDOFF-2026-12-10-pr7-landscape.md` for provenance, given the
   `planning/pr7-port-onto-v3.8.0/` patch archive already on main?
6. **Stale positioning docs (A.3):** `docs/architecture.md:35` and
   `docs/site-data-contract.md:150` still describe #7's open-check/most-
   favourable-tier wording. Fold their correction into the v3.14 doc pass
   (e.g. WBS 6a/7.2c), or leave as a separate owner-visible follow-up?
7. **"Exploratory" sentence:** main's claim still says "no Value Multiple is
   yet identified on the basket" (`positioning.py:20-21`) despite O235 routes
   shipped in v3.12.0 (`AGENTS.md:28`). Confirm whether that sentence is still
   intended at v3.14 — flagged here only because it is #18-lineage text; not a
   #7-retention issue.
