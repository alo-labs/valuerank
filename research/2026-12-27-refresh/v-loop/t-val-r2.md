# Triage: Val-loop round 2 (val-r2.md, Validator Opus 5.5 High, HEAD adfcc9d0)

Triager: Opus 5.5 Medium. Read-only; independent of the Validator and of any fixer. Everything below was checked against the committed files at adfcc9d0 and origin/main, not taken from the Validator's word. Prior decisions in review-ladder/triage-log.md and v-loop/t-val-r1.md are binding. E380 owner approval is not a finding; t-val-r1 #3 already ruled that the published text needs no "pending" marker, because nothing publishes before the owner answers, and nothing in r2 changes that. VulcanBench stays v4 (O230).

## Verdicts

| # | Finding | Rating | Verdict | On main? / in scope? | Reason (checked) |
|---|---|---|---|---|---|
| 1 | Listed rows show "0% coverage, every leaf missing" in the ranking tables and on /models/ | **Medium** | **ACCEPT** | Pre-existing: main's `site/data/rankings.json` had all 5 GPT-6.3 Astra rows at pct 0.0 with 10 missing. Now it reaches 21 listed rows, including `claude-opus-5-6` (AA's top Index). **In scope**: harm to the frontier leader, and it contradicts the round-1 fix. | New evidence beyond t-val-r1 #1, which fixed only the model page. Here are the numbers. `site/data/rankings*.json` give `claude-opus-5-6` and `gpt-6-3-astra` `coverage.pct` 0.0, with 10, 11 and 12 missing, and grade "missing". The model page gives 90%. `site/models/index.html` renders "0%" for Claude Opus 5.6 (max). Cause: `valuerank/site/viewmodel.py:325-342` `_entry`, whose `row is None` branch hard-codes `pct 0.0` and every leaf as missing. The `filters.js:54` minimum-coverage filter then hides these rows wrongly. The values exist per ranking: `v3.listedIndicative` coverage is 0.9; `v3Tracks.max` is 0.747 (missing livebench2Overall, vulcanBench); `v3Tracks.aicd` is 0.767. |
| 2 | Changelog v3.14.0 says 11 configurations "leaving the cohort"; five are still in it | **Medium** | **ACCEPT** | New: introduced by the round-1 fix-2 sentence (`valuerank/site/changelog.py:53`). In scope: a false published statement that newly appears. | Compared `data/scores.json` `models` at HEAD (41) with origin/main (38). Six of the 11 left the cohort: claude-haiku-5-5 ×3, claude-opus-5-5, gpt-6.1-sol-medium and gpt-6-luna-xhigh. Gemini-4-carbon and muse-ember ×2 also left. `gpt-6.1-sol` and the four `gpt-6.2-astra*` ids are still cohort rows. The same note's own E370 sentence calls them listed stub pages, so the note contradicts itself. |
| 3 | Bug Hunt raw value (213.3) shown with a "%" unit on model pages | Low | ACCEPT (Low; may defer) | Pre-existing: main's gpt-6-2-sol page shows "110.7 · % of the board's best…". Not newly worsened. | `viewmodel.py:89` `LEAF_NOTES["bugHunt"]["unit"]` labels the raw bug count (planted plus unplanted) as a percentage. The scaled value beside it (99.8) is the actual percentage. A reader can see both numbers, so a wrong action is unlikely. |
| 4 | Home hero "covers 41 … and ranks them" never says 3 of the 7 frontier families are unranked | Low | REJECT | Wording already on main ("covers 38 … and ranks them"). | The stat strip directly under the hero reads "ValueRank 20 ranked on 10 benchmarks", "Frontier Leaders 5 ranked" and "AI Coding Daily 10 ranked". The changelog names the three families, and each model page carries the O41 indicative block. This is polish, not misleading. |
| OQ1 | Fix 1 and 2 in this candidate? | — | Answered | — | Yes, both are accepted as Medium and should be fixed before the merge candidate. Both are emitter-only changes, then a re-render, `draft_figures check` and the cloud verify at the new head. |
| OQ2 | Anthropic stage 4 run by hand instead of O222's headless `/hyperresearch` pipeline, filed under decisions taken | Low | ACCEPT (record only) | New (this release's search). In scope (owner record). | AGENTS.md:36 (O222) specifies running it "headless through its `/hyperresearch` pipeline". decision-list-draft.md:46 itself calls the by-hand run "a deviation from O222", yet it sits under "Decisions taken", not "Waiting on the owner". It is disclosed (plans.json, PLAN.md:109 flags) and the outcome is likely unchanged, so it is not a hold. But a deviation from an owner rule should be put to the owner explicitly. |
| OQ3 | `changes-r249.md` hand-edited title; should the tool take a title argument? | Low | REJECT | New, but not a published output. | The regenerated copy differs only in its title line. That is review-copy cosmetics, not reproducibility of the release. |

## Minimal fixes for accepted findings

**1 (Medium): `valuerank/site/viewmodel.py` `_track_bundle` (after `entries = …` at :505), or `_entry` with a `listed` argument.**
- For each listed model (`row is None`) whose id is in that ranking's `v3["listedIndicative"]`, where `v3` is the per-track section (`scores["v3"]` or `scores["v3Tracks"][track]`), set its entry `coverage`:
  - `pct = round(100 * listed["coverage"], 2)`.
  - `missing` = the labels of `listed["missing"]`, using the same mapping as `_model_doc` :870-878. Factor that mapping into one helper so the model page and the tables cannot diverge.
  - `costAvailable = listed["api"]["costUsd"] is not None`.
- Leave `rank`, `overall` and `grade` unranked. The roster's `coveragePct` (:1245 and :1351) then follows automatically.
- **Red test first**, in `tests/test_site_viewmodel_pages.py`: on the committed data, the `claude-opus-5-6` entry must read as follows.
  - In `rankings.json`: `coverage.pct == 90.0` and `missing == ["VulcanBench Frontier v4 (archived)"]`.
  - In `rankings-max.json`: pct ≈ 74.69, with missing LiveBench 2.0 Overall and VulcanBench.
  - In `rankings-aicd.json`: pct ≈ 76.67, with 3 missing.
  - The models roster's `coveragePct == 90.0`.
- Regenerate site/ and run `draft_figures check`.
- No owner decision changes; this implements O41.

**2 (Medium): `valuerank/site/changelog.py:53`, the v3.14.0 note.**
- Replace "Most of the upward moves come from 11 configurations leaving the cohort — …" with: "Most of the upward moves come from 11 configurations leaving the ranking: six left the cohort under O145 (Claude Haiku 5.5 (three efforts), Claude Opus 5.5, GPT-6.1 Sol (medium), GPT-6 Luna (xhigh)), and five stay one more release as listed stubs with no AA leaves (GPT-6.1 Sol, GPT-6.2 Astra (four efforts); E370); …". Keep the Claude 5.6 and GPT-6.3 Astra clause.
- **Red test first**, in `tests/test_wbs6_docs_2026_12_27.py` (next to :62): the note must not contain "leaving the cohort", and must contain "leaving the ranking" and "listed stubs".
- Regenerate `site/data/changelog.json`.

**3 (Low, deferrable): `valuerank/site/viewmodel.py:89` `LEAF_NOTES["bugHunt"]["unit"]`.**
- Make the raw-value unit "bugs fixed (planted plus unplanted)".
- Say the 0–100 score is "% of the board's best planted plus best unplanted (O163, O170)".
- **Red test**: the unit string must not begin with "%".

**OQ2 (Low, record only): `research/2026-12-27-refresh/release/decision-list-draft.md`.**
- Under "Waiting on the owner", add a non-blocking question: "Stage 4 of the Anthropic search (2026-12-26/27) was run by hand, not headless through /hyperresearch as O222 specifies. Accept it for v3.14.0, or re-run it headless before the next release?"
- **Owner-decision flag:** asking changes nothing. Accepting the by-hand run as compliant on our own authority would amend O222, so it must stay a question.

## Owner decisions

- None of the accepted fixes changes an owner decision. OQ2 is recorded as a question only.
- E380 stays owner-pending.

## Assessor

Validator run adequate: YES. It rebuilt everything byte-for-byte at a pinned cutoff, ran the targeted tests, recomputed the near-frontier set, checked every listed leaf search and diffed the cohort against main. Both Medium objections held up against the files. Rating 4 as Low and stating the on-main status were right; it slightly over-reached on 4's materiality, given the stat strip.

Round clean: NO
Validator run adequate: YES
