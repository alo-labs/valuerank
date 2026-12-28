# Triage: O209 confirmation round 2 of r249 (V-loop round 1)

I am the Triager (Opus 5.5, Medium). I work independently of the Advisor and of every fixer, and I edit only this file. I read `o209/CONFIRM-r249.md` against the round-1 fixes, which are now committed as f440a974.

Everything below was checked against the committed files: `research/2026-10-19-methodology-codesign/draft-r249.md` and `.src.md` (184 lines each), `data/scores.json` (`v3.gates.clip.api`, `v3Tracks.max.gates.clip.api`, the workload API anchors), `data/figures.json`, `data/scores.json` at tags v3.12.0 and v3.13.0, `AGENTS.md:29`, and `tests/test_draft_r249.py` (29 passed).

Binding inputs:
- Round-1 triage (`T-REVIEW-r249.md`) and the ladder log. Nothing below re-rates a logged objection without new evidence.
- E380's pending approval is not a finding.

## Round-1 items

| # | Advisor | Triage |
|---|---|---|
| M1–M6, M8, L1–L5, L8–L10, L12a, L12b | FIXED | Agree. I spot-checked `neitherLeading` = 26 and `excluded` = 21 in figures.json, the pending mark at draft:63 and draft:184, and that "as amended by E380" is absent. |
| M7 | PARTIAL | The residual is N2 and N4 below; the marking itself is done. Rated with them. |
| L6 | PARTIAL | The residual is N1 below. |
| L7 | PARTIAL | The residual is N3 below. |
| L11, L12c, L13 | untouched (rejected) | Still rejected. No new evidence. |

## Objections

| # | Rating | Verdict | On main? | In scope? | Check against the real files | Minimal fix |
|---|---|---|---|---|---|---|
| N2 (M7 residual) | **Medium** | ACCEPT | No. f440a974 introduced it | Yes. It corrects a dated "today" clause and leaves E380's rule untouched | draft:63 says Fable 5.2 (max) "stands 2.27× past the factor-2 limit … 2.62× in Frontier Leaders". In `gates.clip.api`, `beyondFactor` 2.266 = 17,359.50 / 7,660.55 (the common API high anchor), and 2.616 = 31,599.79 / 12,081.54 (the max API high anchor). These are multiples of the anchor, not of the limit. Read literally, the clause puts the row at about 4.5× and 5.2× the anchor. This is the sentence the owner reads to decide E380. | src:63: replace the clause with "At the 2026-12-26 capture, Claude Fable 5.2 (max) stands 2.27× above the API high anchor in the ValueRank ranking and 2.62× in Frontier Leaders, both past the factor-2 limit, and its clipped and unclipped ValueRank API ranks differ (10 against 14)." Move the sentence as in N4. Red first: change the pin at `tests/test_draft_r249.py:212` to the new wording and add `assert "stands 2.27× past the factor-2 limit" not in body`. Then re-render `draft-r249.md` and `perplexity/draft-r249.md`, and regenerate `perplexity/changes-r249.md`. |
| N1 (L6 residual) | Low | ACCEPT, **with a corrected date** | No (new wording from the round-1 triage's own fix) | Yes. A wrong history fact that the release introduced | draft:55 says "until it left the cohort (O230)". At v3.12.0, after O230, `gemini-4-carbon` is a cohort row (`aaFrontierTier` "near"). At v3.13.0 it is "left cohort", one of the nine rows retained under O145 (AGENTS.md:29). At HEAD it is absent. So it left the cohort at the 2026-12-17 re-capture, not at O230. The Advisor's proposed "2026-12-26 capture" is also wrong: that is when its retained row was dropped. The parenthesis drives no reader action, so this is Low. | src:55: "…had no admitted route until it left the cohort at the 2026-12-17 re-capture (it had left every ranking at O230; retained one release under O145))". Red first: change the pin at `tests/test_draft_r249.py:253` to the new text and add `"left the cohort (O230)" not in body`. |
| N3 (L7 residual) | Low | ACCEPT | No (new) | Yes | draft:117 renders "are withheld withheld from the O223 re-capture…". The word is doubled and the "(O187: …)" parenthesis is lost. | src:117: use the Advisor's sentence: "are withheld (O187: withheld from the O223 re-capture to O227; … withheld again from this re-capture)". The existing pin stays valid. Add `"withheld withheld" not in body`. |
| N4 | Low | ACCEPT | No (new) | Yes. Moving the sentence leaves the rule's text byte-identical | draft:63 renders "(10 against 14). on each basis, the clip-gate population G…". draft:117 renders "O187; At the 2026-12-26 capture". | src:63: move the "today" sentence (as N2 rewrites it) to after "…by any step of ours." so that the bolded heading is followed directly by the unchanged rule "On each basis…". At cfad58e2 the rule began with a lower-case "on" straight after the heading, so moving the sentence restores the text exactly. src:117: change "O187; At" to "O187; at". Pin both in the N2 and N3 tests (`"(10 against 14). on each basis" not in body`). |
| N5 | Low | REJECT as a finding. **Owner flag** | No | No fix in this release | The clip-gate sentence ("the valuation-outside rows E380 sets outside the gate … E380, 2026-12-27") and two later parentheses state E380 as operative. The pending mark comes one sentence later, on the E380 heading, and draft:184 carries it too. A reader is not misled. Recasting those clauses as proposals belongs to the owner's E380 answer (A/B). | None. The owner's E380 decision covers it. |

The Advisor raised no open questions. Its "Not checked" items (`methodology.md:191-192` and the changelog's E380 wording, which is val-loop objection 3; the `draft_figures check` lint) belong to the parallel V-loop and Val-loop triages. They are not objections here.

## Owner-decision flags
- N2 and N4 sit inside the E380 passage. Both fixes change only the dated "today" clause and its position; E380's rule text stays byte-identical. Any fix that drops, accepts or rewords the rule is owner territory.
- N5 is for the owner. It is part of the E380 answer.
- No accepted fix touches O230 (VulcanBench v4), O41, O187's rule or O166. L12a and L12b remain owner-confirm edits to AGENTS.md, as in round 1.

## Assessor
Advisor run adequate: YES. The Advisor checked every round-1 item against the data and the tags, and I reproduced the evidence for N1 (tier history), N2 (beyondFactor = cost / high anchor) and N3 and N4 (rendered text). It also stated what it did not check. One flaw: its N1 fix gives the wrong exit date (2026-12-26 instead of the 2026-12-17 re-capture), so the fix is corrected above.

Round clean: NO
Advisor run adequate: YES
