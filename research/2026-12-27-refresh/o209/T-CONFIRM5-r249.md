# T-CONFIRM5-r249: triage of O209 confirmation round 6 (CONFIRM5-r249.md, HEAD d43e215a)

Triager: Opus 5.5 at Medium effort, read-only. This file is the only thing I wrote.

**What I checked against:** `data/scores.json`, `data/swe_tracks.json`, `valuerank/{emit_docs,scenarios,leaf_names,draft_figures}.py`, `valuerank/site/viewmodel.py`, the rendered `README.md`, `methodology.md` and `scores.md`, and `tests/test_leaf_enumerations.py`, at HEAD d43e215a and at origin/main.

**Tests and E380 lines:** `tests/test_draft_r249.py` and `tests/test_leaf_enumerations.py` give 58 passed. src:63 and src:184 hash the same at 7ab77707 and HEAD.

**Earlier triages:** T-REVIEW, T-CONFIRM, T-CONFIRM2, T-CONFIRM3, T-CONFIRM4 and the triage-log are binding. None of L1–L10 repeats a logged objection; I grepped each key phrase. Round 4's L2 harness-band question stays deferred and is not raised.

## Round-5 per-item verdicts
- I confirmed the FIXED verdicts at the cited lines: L1–L9, the side note and N2.
- The only non-FIXED verdict is **N1 PARTIAL**. Its substance is new L1 below, so I rate the two together.

## Objections

All ten are Low. I rate none of them Medium: no score, rank, label or gate depends on any of them, and the correct figures or rules sit next to each one (draft:108/114 for L5 and L7, the leaf table for L3, `TRACK_LEADS["max"]` and the leaf table for L9). A reader cannot be steered into a wrong action on a value.

"Red first" means a new `test_o209_r6_lN_*` in `tests/test_draft_r249.py`. It asserts the new phrase is present and the old phrase is absent in the named artefact (`_body()` for the draft, the file text for generated docs).

| # | Rating | Verdict | On main | Check (real files) | Where the fix belongs / exact fix |
|---|---|---|---|---|---|
| L1 (+ N1 PARTIAL) | Low | ACCEPT, amended | No (new in d43e215a) | The src:34 definition says a configuration is *excluded* only when it lacks every ranking's set, "the ValueRank ranking's included (O226)". The ValueRank ranking has no added leaf. So "a configuration excluded only by an added leaf" describes an empty case, and "those efforts" / "every remaining configuration" have no antecedent. The release newly writes this, so it must not ship. The Advisor's first clause ("with every shared leaf is ranked … never excluded") adds a new universal claim (carried stubs, provider-claimed rows), so I restate the definition instead | **Text, src:34.** Old: "A configuration excluded only by an added leaf would lack at least one added leaf of each ranking that excludes it: LiveBench 2.0 runs each model once, normally at its top effort, and AI Coding Daily has not run those efforts. Argo-Bench has not run every remaining configuration either, and each gap's logged search". New: "A configuration that lacks only a leading ranking's added leaves is not excluded but listed beside that ranking (O38, O226): LiveBench 2.0 runs each model once, normally at its top effort, and AI Coding Daily runs mostly high and medium efforts. Argo-Bench runs no max effort and has not run every configuration below it, and each gap's logged search". Data: AICD records are 9 high, 8 medium, 4 low, 2 xhigh, 1 max. Argo-Bench has no max record. Lint-clean (no digits beyond the known name "LiveBench 2.0"). Each sentence names at most two boards. Red first: pin "is not excluded but listed beside that ranking (O38, O226)" and ban "excluded only by an added leaf would lack". Then change `test_o209_n1_…:427` to the new pin. |
| L2 | Low | ACCEPT | Yes (`emit_docs.py`, "at the O55 weights") | `methodology.md:123` says "at the O55 weights". draft:33 says the O55 reference was wrong (reviewer 102) and gives O121/O49 shrunk by O230. It is a citation fault in published text, cheap to fix | **Generated, `emit_docs.py:1283`.** "at the O55 weights (" → "at the weights O121 took from O49, as O230 shrank them beside VulcanBench (". Regenerate `methodology.md`. Red first: `methodology.md` lacks "at the O55 weights" and holds "the weights O121 took from O49". The scan set is unchanged (AA's leaves, Bug Hunt, VulcanBench). |
| L3 | Low | ACCEPT | No (main's README read "on the shared benchmarks plus LiveBench 2.0 Overall"; the parenthesis came in 12e12758) | Two places now name only Bug Hunt and VulcanBench as the shared benchmarks: README:144 and the site's max lead, via `viewmodel.py:417`, and the FAQ (`viewmodel.py:1440`, `site/methodology/index.html`). The shared set is 10 leaves. The next sentence lists the leaves, so the harm is low, but the release introduced it | **Generated, `viewmodel.py`.** `:417`: "the shared benchmarks ({_common_non_aa_names()})" → "the shared benchmarks (Artificial Analysis' leaves, {_common_non_aa_names()})". `:1440`: "on the shared benchmarks with {_common_non_aa_names()}" → "beside Artificial Analysis' benchmarks, {_common_non_aa_names()}". Update `tests/test_site_viewmodel_units.py:491`, whose assertion pins the old phrase. Regenerate README and the site. Red first: README lacks "shared benchmarks (Bug Hunt and VulcanBench)". Both new sentences give scope sets (common; union). |
| L4 | Low | ACCEPT | No (main's `sampling_counts_text` had no VulcanBench) | `methodology.md:179` reads "…Argo-Bench's 210 tasks (…), and VulcanBench's published standard error, AA-Omniscience's 3,000 questions…". The stray "and" sits mid-list, and a non-count sits in a list of counts | **Generated, `emit_docs.py:550`.** `"and VulcanBench's published standard error"` → `"VulcanBench's published standard error in place of a count"`. Regenerate `methodology.md`. Red first: `methodology.md` lacks "tasks (mean task score read as a binomial share, an assumption), and VulcanBench's". |
| L5 | Low | ACCEPT | Yes | The src:98 "Sampling noise (E256)" item covers Vals (history), LiveBench and AICD, then "Each enters S1T only". It omits VulcanBench (`sampling.kind` publishedStandardError) and Argo-Bench (210 tasks, binomial share). draft:108/114 state both correctly, so the list is incomplete, not wrong | **Text, src:98.** Old: "the board publishes no error{{absent:aicd.error}}). Each enters S1T only". New: "the board publishes no error{{absent:aicd.error}}); VulcanBench's published per-row standard error is read as it stands (O230), and Argo-Bench's mean task score is read as a binomial share over its task count (an assumption, O231). Each enters S1T only". Lint-clean. The sentence's boards become union minus Bug Hunt, a scope set. Red first: pin "VulcanBench's published per-row standard error is read as it stands (O230)". |
| L6 | Low | ACCEPT | Yes (main's `harness_by_leaf_text` had no VulcanBench) | `scores.md:339/776/1446` omit VulcanBench. Every ranked row carries `quality.leaves.vulcanBench.harness` (Codex 11, Antigravity 3, Claude Code 3, Muse Code 3), and draft:148 says VulcanBench names a harness on each record | **Generated, `emit_docs.py:673-693`.** Add `vulcan = {row["id"]: (row["quality"]["leaves"].get("vulcanBench") or {}).get("harness") for row in facts.v3["rows"]}`, plus `if "vulcanBench" in q.LEAF_BY_KEY: leaves.append(("VulcanBench", lambda row: vulcan.get(row["id"])))`. Update `tests/test_emit_docs_units.py:411`. Regenerate `scores.md` (docs only, `scores.json` unchanged). Red first: every "Harness by leaf (E227)" line in `scores.md` contains "VulcanBench:". |
| L7 | Low | ACCEPT, conditional | Yes | `scenarios.py:47` and `scores.json` `streamDescriptions.S1T` say S1T draws from task counts "and Bug Hunt's single-run dispersion", with no VulcanBench SE. draft:114 names that SE correctly, and draft:124 quotes the string verbatim, so the quote is accurate. The fix changes `scores.json` text and the bundle | **Generated, `scenarios.py:47`.** "independent-task approximation) and Bug Hunt's single-run dispersion" → "independent-task approximation), VulcanBench's published standard error and Bug Hunt's single-run dispersion". The draft:124 quotation follows. Apply only if the data rebuild is still open; otherwise log it for v3.15. Red first (if applied): `scores.json` S1T description contains "VulcanBench's published standard error". |
| L8 | Low | ACCEPT, log only | Yes | `swe_tracks.json` `sources.vulcanBench.harness` lists three CLIs, and three records name Muse Code. The field is not rendered anywhere. Its origin is `research/2026-12-08-adopt-vulcan-argo/update_tracks.py:96`, and the later `build_coverage.py` already has Muse Code. Editing it now moves the bundle hash for no reader gain | **Data/capture builder.** Log for the next capture: "(Claude Code, Codex, Antigravity, Muse Code)". No change this release and no test. |
| L9 | Low | ACCEPT, amended | Yes | The max ranking holds both `claude-fable-5-2` and `claude-fable-5-2-xhigh` (5 rows, 4 families). draft:33's "holds one configuration per family only because…" contradicts its own "today 5 … from 4". The FAQ says "one per family". `TRACK_LEADS["max"]` is already right | **Text, src:33.** Old: "it holds one configuration per family only because". New: "it normally holds one configuration per family (two for a family whose second effort is a LiveBench site note, O227) only because". The Advisor's wording garbles the clause. **Generated, `viewmodel.py:1440`:** "one per family, normally at its top effort" → "normally one per family at its top effort". Lint-clean (counts in words). Red first: pin the new src phrase and ban "it holds one configuration per family only because". |
| L10 | Low | ACCEPT, partial | No (new test file) | I reproduced it: reverting src:69 to "(Bug Hunt and LiveBench 2.0 Overall)" still leaves the sentence's board set at the full union, so the scan passes. Only `test_o209_r5_l1_…` catches the revert. This is a test-strength limit, not published text | **Tests only** (neither generated code nor text). Record the three limits in the `tests/test_leaf_enumerations.py` module docstring: sentence-level union, membership not truth, corpus without `scores.md`/`raw-data.md`. **Reject** adding the added-leaves union to `leaf_names.scope_sets()` now: it loosens the guard to drop one allowlist entry that is reviewed and true. Defer the per-parenthesis pass to v3.15. No red test. |

**Process:** after the fixes, re-render `draft-r249.md` and `perplexity/draft-r249.md`, regenerate `perplexity/changes-r249.md`, `methodology.md`, `scores.md`, README and the site, then run `tests/test_draft_r249.py`, `tests/test_leaf_enumerations.py`, `tests/test_site_viewmodel_units.py`, `tests/test_emit_docs_units.py` and `draft_figures check`.

## Root-cause residuals: where each fix lives
| Item | Location |
|---|---|
| L5 | text (draft) |
| L6 | generated (`emit_docs`) |
| L7 | generated (`scenarios` → `value_v3`/`scores.json`), conditional on rebuild |
| L8 | capture data (log only) |
| L9 | text (draft) + generated (`viewmodel`) |
| L10 | tests |

Others: L2 and L4 are generated (`emit_docs`), L3 is generated (`viewmodel`), and L1 is text.

## E380 (owner-pending)
- No finding. src:63 and src:184 are unchanged, and no accepted fix touches E380's rule.
- Round 2's N5 stays an owner flag with no new evidence.

## Owner-decision flags
- None. Every fix restates O38, O226, O227, O230 and O231 as registered, and VulcanBench stays v4 (O230).

## Assessor
Advisor run adequate: YES.
- **What it covered:** it verified every round-5 fix and N1/N2 against the data and swept every changed sentence. It also ran a real mutation test on the scan and kept an honest "Not checked" list. Its gaps (`plan_cost_routes`, `raw-data.md`, the lint run) fall outside what this round changed.
- **Where it erred:** its L1 and L9 fix wordings needed amending. I confirmed each of its data claims.

Round clean: YES
Advisor run adequate: YES
