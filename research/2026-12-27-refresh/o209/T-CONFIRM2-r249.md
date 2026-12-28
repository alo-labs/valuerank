# Triage: O209 confirmation round 3 of r249 (V-loop round 2)

I am the Triager (Opus 5.5, Medium). I work independently of the Advisor and of every fixer, and I edit only this file. I read `o209/CONFIRM2-r249.md` against the uncommitted round-2 fixes on top of f440a974 (`git diff HEAD`: draft src lines 55, 63 and 117, the two renders, `perplexity/changes-r249.md` and `tests/test_draft_r249.py`).

What I checked it against:
- `data/plan_cost_routes.json`: `evidencePolicy.announcedChanges`, `reportEligibilityProfile.partitionSplits` and `searchLog`, at HEAD, at v3.13.0 and at origin/main (88771952, which is HEAD's merge-base).
- `data/swe_tracks.json` `sources.aiCodingDaily`.
- `data/figures.json` weights.
- `valuerank/value_v3.py:4286` and `:812-816`.
- `data/scores.json` at v3.13.0.
- origin/main `draft-r248.src.md`.
- `methodology.md`, `README.md`, `site/changelog`, `site/methodology` and `site/plans` / `site/data/plans.json`.
- `tests/test_draft_r249.py`: 29 passed.

Binding inputs:
- `T-REVIEW-r249.md`, `T-CONFIRM-r249.md` and the ladder triage log.
- None of M1 or L2–L6 repeats a logged objection.
- L1 re-opens N1's date, but it brings new evidence: the draft's own convention at draft:98 and draft:34. So it counts.

## Round-2 items (N1–N4)

I agree all four are FIXED. The diff changes exactly the six spans the round-2 triage specified. The E380 rule text is unchanged: the only edit in that passage is the rewritten "today" sentence, which moved after "…by any step of ours." N5 stays an owner flag; there is no new evidence on it.

## Objections

| # | Rating | Verdict | On main? | In scope? | Check against the real files | Minimal fix (red test first) |
|---|---|---|---|---|---|---|
| M1 | **Medium** | ACCEPT | Yes. `draft-r248.src.md` has the same sentence, and it was already stale at v3.13.0: the 2026-12-14 metering record is in v3.13.0's `partitionSplits`, and that release's cutoff is 2026-12-17 | Yes. It is a false present-tense claim about the plans the Plan ranking rates. It contradicts the release's own data and draft:55 ("OpenAI at 2026-12-14" among the metering records). It promises a later "change to those plans' limits" record that the registry has already decided not to make. The fix is wording only and touches no owner decision: O77 and O99 were already applied in the data at v3.13.0 | `partitionSplits` has {OpenAI, ChatGPT Plus and Pro 100/200/500, date 2026-12-14, type "metering"}, with the basis quoting the release notes ("Starting in December … shared across ChatGPT and Codex … measured in tokens") and "no per-plan sizes published, so logged as metering (O99), splits nothing". draft:58 instead says "Announced change, not yet in force … it takes effect after this release's cutoff … records it as a change to those plans' limits under O77". The release cutoff is 2026-12-28. "Flags nothing" is still true, so no score is wrong. The harm is a reader who believes the ChatGPT and Codex allowances are still separate and that a limit re-typing is pending. | src:58: change the bold label to "**Announced change, in force since 2026-12-14 (reviewer 78)**". Replace "it takes effect after this release's cutoff, so it flags nothing now, and the release at which it takes effect records it as a change to those plans' limits under O77 (registry `evidencePolicy.announcedChanges`)" with "OpenAI's release notes of 2026-12-14 put it in force, still without per-plan sizes, so it is recorded as a metering change, which splits and flags nothing (O77, O99), and is re-typed at a later release if sizes are published (registry `reportEligibilityProfile.partitionSplits`; the announcement itself in `evidencePolicy.announcedChanges`)". Red first, in `tests/test_draft_r249.py`: assert that the new label is in the body and that "takes effect after this release's cutoff" and "Announced change, not yet in force" are not. Then re-render `draft-r249.md` and `perplexity/draft-r249.md`, and regenerate `perplexity/changes-r249.md`. |
| L1 | Low | ACCEPT (new evidence on N1's date) | No. N1's wording is new | Yes, wording only | The draft dates a departure by the end of the retained release: draft:98 ("left the cohort at the 2026-11-26 release (its one retained release under O145 ended)"), draft:34 (MiMo-V2.6-Flash, the 2026-12-03 re-capture) and draft:117 (Opus 5.5 (max), the 2026-12-26 capture). At v3.13.0 both Opus 5.5 (max) and `gemini-4-carbon` had tier "left cohort", so both were retained rows. Under the draft's own convention Carbon left at the 2026-12-26 capture. The round-2 date follows the tier change instead, so the draft uses the phrase two ways. The parenthesis keeps the facts, so no reader acts wrongly. | src:55: "…had no admitted route until it left the cohort at the 2026-12-26 capture (it had left every ranking at O230, and became a retained row at the 2026-12-17 re-capture, kept one release under O145))". Do not use the Advisor's "plotted cohort": retained rows were plotted at v3.13.0. Red first: update the N1 pin in `tests/test_draft_r249.py` and ban "left the cohort at the 2026-12-17 re-capture". |
| L2 | Low | ACCEPT | Yes (draft-r248 has it) | Yes, a stale registered version in the comparability record | `swe_tracks.json` `sources.aiCodingDaily.metric` reads "judged points out of 80: Laravel + React-TS + Python + Improve-Speed + Edge-case at the board's maxima (O236)". draft:79 agrees, but draft:34 still says "90-point columns (… O228)". | src:34: "AI Coding Daily's 80-point columns (Laravel, React-TS, Python, Improve-Speed and Edge-case at the board's maxima, O236)". Pin it, and ban "90-point columns". |
| L3 | Low | ACCEPT | Yes | Yes | `value_v3.AICD_NARROW_TASKS = 80` (O236), and draft:108 says n = 80. draft:98 says "90-point binomial reading". | src:98: "80-point binomial reading". Pin it, and ban "90-point binomial". |
| L4 | Low | ACCEPT | Yes | Yes | The registry harness field reads "Claude Code, Codex CLI, OpenCode, Antigravity, Muse Code (named on each record)". draft:79 lists "Devin or DeepSeek's harness". | src:79: "Claude Code, Codex CLI, OpenCode, Antigravity or Muse Code". Pin it, and ban "Devin or DeepSeek's harness". |
| L5 | Low | ACCEPT | Yes | Yes. The rule is inactive under E235, so the harm is minimal | `figures.json`: `aicd.weight.frontierCode` 17.5, `common` 20.83 and `max` 15.31. draft:92 itself says FrontierCode fell below 20 in the AI Coding Daily ranking at O230. draft:100 still names it as the ≥ 20% leaf there. | src:100: "(none in the max-effort or AI Coding Daily ranking; FrontierCode, {{fig:common.weight.frontierCode}}%, in the ValueRank ranking)". Pin it, and ban "FrontierCode in the AI Coding Daily ranking". |
| L6 | Low | ACCEPT | Yes (since the 2026-12-02 targeted search) | Yes | `searchLog` has four 2026-12-27 entries carrying `targetedCells` without `singleProvider`, plus the 2026-12-26 freshness check. `all_provider()` (`value_v3.py:812-816`) excludes both marks. The definition at draft:55 names only `singleProvider`. The same line prints 2026-12-26 and later says "the latest all-provider search of either kind", so a careful reader recovers the meaning. | src:55: "not marked `singleProvider` or `targetedCells` (…". Pin it. |

## M1: twin wording and data note
- **Twin wording.** There is none in `methodology.md` or `README.md`, and none in the published changelog or methodology pages (`site/changelog`, `site/methodology`). I grepped for "token allowance", "not yet in force" and "takes effect after". The only other place the announcement appears is the registry `announcedChanges` list, copied verbatim into `site/data/plans.json` `policy.announcedChanges` and the plans page data.
- **Data note.** No change is required in this release.
  - The two OpenAI items (announced 2026-10-31) read "announced, not in force at the 2026-11-01T06:10:00Z cutoff" and "… at the 2026-11-26 cutoff". Each is a dated statement and true at its date.
  - The typed record that O77 requires already exists: the 2026-12-14 metering record in `partitionSplits`, present since v3.13.0.
  - The Google item (effective 2026-11-30 and 2026-12-01) is stale in the same way. The Advisor missed it. Its typed limit record (Google 2026-12-01, gemini-4-carbon) also exists.
  - Updating these statuses, as was done for the Anthropic item, is a Low consistency follow-up and not a release blocker. If the fixer does it anyway:
    - Change `evidencePolicy.announcedChanges.items[0].status` to "in force from 2026-12-14; typed as a metering record in reportEligibilityProfile.partitionSplits at v3.13.0 (O99)".
    - Leave the 2026-11-26 item as the dated re-check it is.
    - Red first: an assertion in `tests/test_plan_registry_20261227.py` that the OpenAI item announced 2026-10-31 with `change` starting "one token allowance" has a status starting "in force from 2026-12-14".
    - Then re-emit `site/data/plans.json`.

## E380 (owner-pending)
- There is no new finding. Rule text, pending marks (draft:63 and draft:184) and both "proposes to limit" clauses are intact, and "as amended by E380" is absent.
- None of the accepted fixes touches E380.
- The Advisor's note on the "today" sentence (only the max API row is past the factor-2 limit) is correct and needs no fix.

## Owner-decision flags
- No accepted fix changes an owner decision.
  - M1 restates how O77 and O99 were already applied in the data.
  - L2, L3 and L4 align the text with O236 as registered.
  - L5 describes the inactive E235 rule without changing it.
- N5 stays with the owner's E380 answer. O230 (VulcanBench v4) is untouched.

## Assessor
Advisor run adequate: YES. It verified N1–N4 against the tags and data, and I reproduced the M1 evidence (the 2026-12-14 metering record, the cutoff and the draft:55 contradiction) and L2–L6 from the registry and the engine. Its "Not checked" list was honest. I closed the one item there that bears on M1 (twins in methodology, README and changelog: none). Two flaws: it missed the parallel stale Google `announcedChanges` item, and its L1 wording ("plotted cohort") would be inaccurate, so I corrected it above.

Round clean: NO
Advisor run adequate: YES
