# E366 phase B report: a14 re-frozen in place, regen, and the E20 hold cleared

Executor lane E4e phase B (branch `claude/project-thread-kdy18n`). No AA or benchmark-board page was
read; the cutoff stays pinned at **2026-12-17T08:32:22Z** (`VALUERANK_NOW`). Phase A evidence and code
(commit cdbefefa) are unchanged by this phase except for the test literals noted below.

## Acceptance

`data/scores.json` `releaseHold.hold` is **false** on all three rankings
(`{"hold": false, "heldRankings": []}`), scenarios current, with **no gate state edited**: the clip
gates pass because the eleven band-verified rows are now anchor references, so the low anchors sit at
the cheapest references instead of above them. Frontier Leaders already cleared; ValueRank (common)
and AI Coding Daily now clear with it.

## Re-freeze (a14 in place; a13 kept for the dual run)

a14 was never published, so it was re-frozen in place on the same 38-row cohort
(`e4c/refreeze.py` under the pinned clock), then dual-run a13 -> a14 per ranking
(`data/v3_dual_run.json`, `v3_dual_run_common.json`, `v3_dual_run_aicd.json`; a13 objects in
`e4c/previous-anchors/`) and regenerated with `e4c/regen.sh` (scenarios, scores, reconciliation,
docs, OG cards, draft render+check = CHECK_OK).

| Ranking | Basis | Held a14 low -> new low | High (unchanged) | Refs held -> new |
|---|---|---|---|---|
| ValueRank (common) `v3-2026-12-17-a14-common` | API | 25.106210743291996 -> **4.428474160881127** | 14096.742207100357 | 17 -> 26 |
| ValueRank (common) | Plan | 2.2991035479205126 (unchanged) | 323.58924158581317 | 10 -> 12 |
| Frontier Leaders (max) `v3-2026-12-17-a14` | API | 37.56966200288486 (unchanged) | 22219.631747467836 | 5 -> 6 |
| Frontier Leaders (max) | Plan | 3.4404452383594197 (unchanged) | 500.2539978762006 | 4 -> 5 |
| AI Coding Daily `v3-2026-12-17-a14-aicd` | API | 87.45556420558741 -> **19.644475261417366** | 5458.730576267132 | 10 -> 14 |
| AI Coding Daily | Plan | 9.256015886009672 (unchanged) | 195.44013366637157 | 5 -> 5 |

ValueRank API references now: claude-haiku-5-5(-low/-medium), claude-opus-5-5, gemini-4-neon(-high/-medium),
gpt-6-luna-high/-low/-medium/-xhigh, gpt-6.1-sol(-medium), gpt-6.1-terra-high/-medium/-xhigh,
gpt-6.2-astra(-high/-medium/-xhigh), gpt-6.2-sol(-high/-low/-medium/-xhigh), muse-ember-1-1 (26).
Frontier Leaders gains gpt-6.1-sol (base) on both bases. AI Coding Daily API gains
claude-haiku-5-5-medium, gpt-6-luna-high/-medium/-xhigh. Muse Ember (base/xhigh) are listed, not ranked,
in every ranking (O36), so they verify banded but are never references; Haiku 5.5 (xhigh) is not in the
38-row cohort. Claude Fable 5.2 (base/high/xhigh) stays "valuation basis unverified" everywhere it is
ranked and is in no panel.

## Rank changes (held a14 -> re-frozen a14, same evidence)

Plan ranks do not move on any ranking (the Plan panels/lows are unchanged except Sol joining, which
moves no Plan rank). API moves:

**ValueRank (common), API** — 18 of 29 rows change rank:
gpt-6.2-sol 5->4; gpt-6.2-sol-high 4->5; gpt-6.2-sol-xhigh 7->6; gpt-6.2-sol-medium 6->7;
gemini-4-neon-medium 15->13; gpt-6.2-sol-low 13->15; claude-fable-5-2 20->16; claude-fable-5-2-high 18->17;
claude-fable-5-2-xhigh 21->18; gpt-6.1-terra-xhigh 16->19; gpt-6.1-terra-high 17->20;
claude-opus-5-5 22->21; gpt-6.1-terra-medium 19->22; claude-haiku-5-5 25->24; gpt-6-luna-high 24->25;
claude-haiku-5-5-medium 28->26; gpt-6-luna-medium 26->27; claude-haiku-5-5-low 27->28.

**Frontier Leaders (max)**: no API or Plan rank changes (the panel gains GPT-6.1 Sol without moving its low anchor).

**AI Coding Daily, API** — 11 of 14 rows change rank:
gpt-6.2-sol-high 2->1; gpt-6.2-sol-medium 1->2; gpt-6.2-astra-medium 5->4; gemini-4-neon-high 9->5;
gpt-6.2-sol-low 4->6; gemini-4-neon-medium 10->7; gpt-6.1-terra-xhigh 6->8; gpt-6.1-terra-high 7->9;
gpt-6.1-terra-medium 8->10; gpt-6-luna-medium 14->13; claude-haiku-5-5-medium 13->14.

### The five named models

| Model | ValueRank API | ValueRank Plan | Frontier Leaders API/Plan | AI Coding Daily API/Plan |
|---|---|---|---|---|
| Muse Ember 1.1 (max) | 1 -> 1 (value 61.4 -> 56.6) | 1 -> 1 | 1 -> 1 / 1 -> 1 | listed (not ranked) |
| GPT-6 Luna (low) | 29 -> 29 | 29 -> 29 | not ranked | not ranked |
| GPT-6 Luna (medium) | 26 -> 27 | 28 -> 28 | not ranked | 14 -> 13 / 14 -> 14 |
| GPT-6 Luna (high) | 24 -> 25 | 27 -> 27 | not ranked | 12 -> 12 / 13 -> 13 |
| GPT-6 Luna (xhigh) | 23 -> 23 | 26 -> 26 | not ranked | 11 -> 11 / 11 -> 11 |
| Claude Haiku 5.5 (base) | 25 -> 24 | 23 -> 23 | not ranked | not ranked |
| Claude Haiku 5.5 (low) | 27 -> 28 | 24 -> 24 | not ranked | not ranked |
| Claude Haiku 5.5 (medium) | 28 -> 26 | 25 -> 25 | not ranked | 13 -> 14 / 12 -> 12 |
| GPT-6.1 Sol (max) | 10 -> 10 | 12 -> 12 | 4 -> 4 / 4 -> 4 | not ranked |
| GPT-6.1 Sol (medium) | 14 -> 14 | 16 -> 16 | not ranked | not ranked |
| Muse Ember (base/xhigh) | listed (not ranked) in every ranking; band-verified, never references | | | |

All banded rows publish `impliedBandTokens` in `valuationGate` (e.g. Luna low
`{input 9018063, output 31618}`, unchanged from Phase A); GPT-6 Luna (low) and (medium) also join the
ValueRank definite frontier now that their labels are theirs to earn.

## Text (brief step 5)

- **Ledger** (`research/2026-10-19-methodology-codesign/ledger.md`): new **E366** entry (banded valuation;
  amends E170/E141 wording); the re-capture's E170 bullet and clip-gate consequence bullet are marked
  amended/superseded by E366 (the "AA payload inconsistency" cause is corrected: AA prices the long band).
- **Price review** (`e4b/prices/price-review-2026-12-17.md`): the "payload inconsistency" conclusion is
  replaced with the E366 correction (eleven verify banded; Fable 5.2 stays unverified).
- **AGENTS.md** v3.13.0 paragraph: thirteen-unverified/hold wording replaced with the E366 banded outcome.
- **Release record / changelog**: `valuerank/site/changelog.py` RELEASE_NOTES for v3.13.0 gains the E366
  sentences; `site/data/changelog.json` and the changelog page regenerate from it (version stays v3.13.0;
  `release.py`/package are unchanged, as a14 was never published under a different version).
- **r248 draft**: `draft-r248.src.md` revision-history clause and valuation-gate "Today" sentence updated
  (plus the E157 banding pointer); `draft-r248.md` re-rendered (`draft_figures check` OK);
  `perplexity/changes-r248.md` NEW/was pairs updated/appended to match.

## Tests (brief step 6; light/targeted only, in /tmp/e4dvenv313)

- New acceptance tests in `tests/test_e4c_release.py` (hold false + observedAt pinned; banded rows are
  references and carry band tokens; Fable 5.2 stays unverified): red before the refreeze, green after.
- Stale literals updated to the new committed values (each with an E366 comment):
  `tests/test_emit_docs_main.py` (Sol/Haiku flags, definite-frontier sentence, -34% -> -37% variance,
  headline 61.4 -> 56.6) and `tests/test_site_viewmodel_golden.py` (Sol withheld -> disproved verdict,
  headline 61.4 -> 56.6). `tests/conftest.py` needed no change (its pinned clock is already the cutoff).
- Targeted runs: `test_e4c_release.py`, `test_e366_banded_valuation.py`, `test_emit_docs_main.py`,
  `test_site_viewmodel_golden.py` green. No full suite was run on this Mac.

Full TDD log: `TDD-LOG-PHASE-B.md` beside this report.
