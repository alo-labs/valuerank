# Triage: O209 review r249 (V-loop round 1, objection O2)

I am the Triager (Opus 5.5, Medium). I work independently of the Advisor and of every fixer, and I edit only this file. I read the review `o209/REVIEW-r249.md` at cfad58e2.

Everything below was checked against the committed files: `research/2026-10-19-methodology-codesign/draft-r249.md` and `.src.md` (184 lines each, line numbers as the Advisor gives them), `data/scores.json`, `data/plan_cost_routes.json`, `data/v3_frozen_aicd.json` at 392dad79 and its parent, `methodology.md` and `AGENTS.md`. I compared them with origin/main (`draft-r248.md` and `scores.json`).

The worktree has uncommitted edits from other lanes. They do not touch `draft-r249*.md`. The uncommitted `perplexity/draft-r249.md` is a review copy and holds the same sentences.

The prior triage log is binding. Nothing below repeats a logged objection without new evidence. The ladder rejected "E380 not approved" as a finding. M7 is a different objection: it is about how the body text presents E380, not about approval.

Fix convention for every draft fix:
- Edit `draft-r249.src.md`, then re-render `draft-r249.md` and its perplexity copy.
- Pin the new wording first in `tests/test_draft_r249.py`, as an exact-substring assertion that must fail before the edit.
- No engine code changes, so no other red test is needed. Exception: L10 (emit_docs).

## Medium

| # | Rating | Verdict | On main? | In scope? | Check against the real files | Minimal fix |
|---|---|---|---|---|---|---|
| M1 | Medium | ACCEPT | Yes, the same sentence is in draft-r248 | Yes: a false factual claim, and it contradicts draft:95 | `plan_cost_routes.json` routes 215–217 have reportDates 11-27/11-27, 11-29/11-27 and 11-26/11-30/11-27, all `admittedOn` 2026-12-03. The window starts 2026-11-28, so 4 of the 7 reports fall before it. | src:55: replace "are inside the window" with "count under O127 by their 2026-12-03 admission; their reports are dated 2026-11-26 to 2026-11-30, in part before the window's first day". |
| M2 | Medium | ACCEPT | No. Main rendered "the search of 2026-12-17", which was true then. This release made it worse: `{{fig:evidence.searchCutoff}}` now resolves to 2026-12-26 | Yes | The `searchLog` entry for 2026-12-26 has `freshnessCheck: true`, ran "one search per provider" and has no models list. The 2026-12-27 targeted entries name Opus 5.6 and Sonnet 5.6. | src:55: use the Advisor's sentence: staged search 2026-12-17 (a literal or a staged-search figure, not `searchCutoff`) plus the 2026-12-27 targeted four-stage searches for Claude Opus 5.6 and Sonnet 5.6 (E371). |
| M3 | Medium | ACCEPT | Yes, the class is old: main printed 5,458.73, also wrong | Yes: history that contradicts its own "dearer" | `v3_frozen_aicd.json` at 392dad79 (a6) has API high 9037.99; its parent (a5) has 5668.20. Today's 4,538.31 is the live a15 value. | src:87: replace the `{{aicd:…anchors.api.high}}` placeholder with the literal "9,037.99". |
| M4 | Medium | ACCEPT | No (new clause) | Yes | origin/main `frontierSelection.indexVersion` = 5.0.2 at 2026-12-17T04:41:09Z. HEAD = 5.1.1. The sentence says both "also under v5.1.1" and "under v5.0.2". | src:28: replace ", also under Intelligence Index v5.1.1; the 2026-12-17 capture it succeeds was under Index v5.0.2" with ", which was under Index v5.0.2". Also replace "v5.1.1 (published around 2026-10-27 in its first form; O132 re-captured every AA source under it" with "v5.1.1 (v5.0 was published around 2026-10-27; O132 re-captured every AA source under v5.0". |
| M5 | Medium | ACCEPT | Yes: main said "9 are in neither" where 38−8−14 = 16 | Yes: a wrong count in the coverage limitation | `scores.json`: max ranks 5 and aicd ranks 10, with no overlap (draft:33 "0 (none)"), so 41−15 = 26. 21 is the O38/O226 excluded count (common track: 20 ranked, 21 listed). src:179 uses `{{fig:excluded}}`. | src:179: "and N are in neither" (N = 26, from a new figure `cohort.size − max.ranked − aicd.ranked`, not `{{fig:excluded}}`), followed by "(21 are in no ranking, counting the ValueRank ranking, O226)". src:34: "only when it lacks every ranking's set, the ValueRank ranking's included (O226; today {{fig:excluded}})". |
| M6 | Medium | ACCEPT | No (new sentence) | Yes: it gives the reader a false cause | origin/main max track rows are 8 and HEAD has 5. The departed rows are gpt-6.2-astra, claude-opus-5-5 and gpt-6.1-sol. Only claude-opus-5-5 is out of `models[]`; the other two are still cohort rows. | src:117: use the Advisor's sentence: "fell from 8 to 5 … Claude Opus 5.5 (max) left the cohort, and GPT-6.1 Sol (max) and GPT-6.2 Astra (max), carried stubs with no AA leaves (E370), became listed rows". |
| M7 | Medium | ACCEPT. The fix marks E380 pending and does not decide it | No (E380 is new) | Yes. Wording only; the owner's A/B stays with the owner | draft:63 has 8 E380 mentions, "amending E312 and O120" and "as amended by E380". No "pending" appears near them, and the same holds for draft:184. `gates.clip` shows that the Fable 5.2 (max) API row is 2.27× (common) and 2.62× (max) past the factor-2 limit. The ladder log line 73 confirms that without E380 the release holds. | src:63, first E380 mention: add "(editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds)". Replace "as amended by E380" (×2) with "; E380 proposes to limit that remedy to anchor-eligible rows". Add one "today" clause from `gates.clip.*.valuationOutsideGate`. Mark src:184 the same way. **Owner territory:** the fixer must not delete E380 text or reword its rule. |
| M8 | Medium | ACCEPT | No: "keep outcome (4)" is new in r249 | Yes: the reader cannot find the E380 population | Ranked outcome-4 rows are the three Fable 5.2 rows (they are the gate's `valuationOutsideGate` rows). Opus 5.6, Sonnet 5.6 and GPT-6.3 Astra are listed, and they are in the 21 excluded (draft:34). | src:162: use the Advisor's split text (ranked: Luna via E366, Fable 5.2 high/xhigh/max outcome 4, the rest flat; listed: Astra via E377, nine Claude 5.6 rows outcome 4, five stubs unverified under E370). |

## Low

| # | Verdict | On main? | Reason / fix |
|---|---|---|---|
| L1 | ACCEPT | No | `side: "inside"` exists (claude-fable-5-2-high, beyondFactor 1.0). src:63: "(above, below or inside)". This only describes the data and does not decide E380. |
| L2 | ACCEPT. Flag: E380 rationale, for the owner's reading | No | "could never clear" overstates: an AA re-price, a published long rate or the row's exit would clear it. src:63: "could not be cleared by any step of ours". |
| L3 | ACCEPT | Partly: the sentence is on main, the inserted clause is new | src:53: "Its" now points at the clones. Write "The SemiAnalysis measurement's last Current day …". |
| L4 | ACCEPT | No | draft:95 renders "both multiples in none". Write "named with both multiples (today: none)". |
| L5 | ACCEPT | Yes | claude-opus-5-5 and Carbon are not in `models[]`. src:38: change the example to "e.g. GPT-6.1 Sol, Tencent Hy4 Flash". |
| L6 | ACCEPT | Yes | Carbon left at O230. src:55: write "Carbon was later offered … until it left the cohort (O230)". |
| L7 | ACCEPT | Yes | The chronology in draft:117 is out of order. Use the Advisor's ordered wording. |
| L8 | ACCEPT | No | draft:43 does not name the pages, and draft:44 puts them under "every ranked row". Name the 12 (Opus 5.6 ×5, Sonnet 5.6 ×4, Fable 5.2 ×3) once at :43, and state at :44 that only the three Fable rows are ranked. |
| L9 | ACCEPT | No | "1 against 1" leaves no can-but-need-not row in max. Limit the example at draft:138 to GPT-6.2 Sol (low) in AICD (5 against 6). Note that the Advisor cited :113; the line is 138 in the current file. |
| L10 | ACCEPT | Yes: main methodology also says "2026-10-23, O67" | `methodology.md:123` says "release 2026-10-23" and :137 says "2026-11-06, O67, O211". Change the emit_docs high-tier string to "release 2026-11-06, O67, O211". Red first: a substring assertion in the existing docs test (`tests/test_wbs6_docs_2026_12_27.py`, which another lane is editing, so coordinate) that methodology.md carries no "release 2026-10-23, O67". |
| L11 | REJECT | — | An unversioned label is not false. AGENTS.md:19 and draft:82 carry v1.5. This is polish. |
| L12 | (a) ACCEPT, (b) ACCEPT, (c) REJECT. Owner's file: owner to confirm | (a) new: main has "CritPt v2 (hard subset) replaces CritPt"; (b) "4.0" is old but now framed as v5.1.1 | (a) In AGENTS.md:19, restore "CritPt v2 (hard subset) replaced CritPt (until E367)" in the O136 sentence. (b) In "six v5.1.1 Index SDLC evaluations (… Terminal-Bench 4.0 …)", change it to 4.1. (c) is vague polish. Neither (a) nor (b) changes a decision; they restore and correct the record. |
| L13 | REJECT | — | `models[].name` is "Tencent Hy4 Flash", and draft:38's convention keeps the bare family name for a single-effort family. So draft:32 is correct, and the Advisor's suggested direction is wrong. (The "(high)" at :33/:34/:37 is the emitter's form; not a defect worth churn.) |

The Advisor raised no open questions, and the "Not checked" list holds no objections.

## Owner-decision flags
- M7 and L2 sit in E380 text. The fixes above are wording only. They mark E380 as pending and state its outcome, and they leave its rule unchanged. Any fix that drops, accepts or rewrites E380's rule is owner territory.
- L12 edits AGENTS.md, which belongs to the owner. The fix is a record correction and the owner should confirm it.
- O230 (VulcanBench v4), O41, O187 and O166 are untouched by any accepted fix.

## Assessor
Advisor run adequate: YES. The Advisor read the rendered r249 against the committed data and cited the fields it used. I reproduced the core evidence for every Medium (route dates, the a5/a6 anchors, index versions, row sets and gate factors). The Advisor also stated its unchecked items and the dirty-tree scope.

Round clean: NO
Advisor run adequate: YES
