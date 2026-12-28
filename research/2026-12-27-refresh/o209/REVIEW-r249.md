# O209 targeted review: r249 / v3.14.0

Advisor (Fable 5.2, Medium), read-only, at cfad58e2. Verdict: FIXES NEEDED. There is no High finding and there are eight Medium findings.

The working tree was not clean when I read it. `ledger.md`, `notes/decisions.md`, `decision-list-draft.md`, three test files and `valuerank/site/changelog.py` carried uncommitted edits from another lane. I read `draft-r249.md`, `draft-r249.src.md`, `methodology.md`, `AGENTS.md` and `data/` as committed at cfad58e2. The regenerated `perplexity/changes-r249.md` is uncommitted and I read it as it stands.

Line numbers are the same in `draft-r249.md` and `draft-r249.src.md` (one paragraph per line, 184 lines each), so "draft:N" names both. No fix below changes an owner decision unless it says so.

## High

None.

## Medium

**M1. draft:55 says the three end-user report routes "are inside the window"; they are not.**
- Text: "the window is 2026-11-28 to 2026-12-28 … the end-user report routes, if any (ChatGPT Plus, dated 2026-11-27, ChatGPT Plus, dated 2026-11-29 and Google AI Pro, dated 2026-11-30), are inside the window".
- Data (`data/plan_cost_routes.json`): the GPT-6.2 Sol route's two reports are both dated 2026-11-27. The GPT-6.2 Astra route's are 11-29 and 11-27. The Gemini 4 Neon route's are 11-26, 11-30 and 11-27. Four of the seven reports fall before the window's first day.
- All seven carry `admittedOn` 2026-12-03, so the routes count under O127. draft:95 and scores.md:954 already say so, and this sentence contradicts them.
- Fix (src:55): replace "are inside the window" with "count under O127 by their 2026-12-03 admission; their reports are dated 2026-11-26 to 2026-11-30, in part before the window's first day".

**M2. draft:55 says "the search of 2026-12-26 named the cohort's models again, including those that joined since"; the 2026-12-26 entry is the freshness check.**
- The same paragraph says that check "searched no reports (O167)". Its `searchLog` entry has no `models` field and ran one search per provider.
- The search that named the cohort's models was the staged search of 2026-12-17. It could not name Claude Opus 5.6 or Sonnet 5.6, which launched on 2026-12-21. The targeted four-stage searches of 2026-12-27 named them.
- Cause: src:55 uses `{{fig:evidence.searchCutoff}}`, which now resolves to a freshness check.
- Fix: "and the staged search of 2026-12-17 named the cohort's models of its day again; the targeted four-stage searches of 2026-12-27 named Claude Opus 5.6 and Claude Sonnet 5.6, which joined since (E371)". Use the staged-search figure or a literal, not `searchCutoff`.

**M3. draft:87 renders a past anchor move with the live a15 value.**
- Text (O220 history): "only the AI Coding Daily ranking's API high anchor moved, from 5,668.20 to 4,538.31 USD, because the newly ranked rows add dearer references".
- Data: `data/v3_frozen_aicd.json` at 392dad79 (a6) has 9,037.99; its parent (a5) has 5,668.20. The a15 anchor is 4,538.31, a fall, which contradicts "dearer references".
- This is the r248 M4 class. r248 printed 5,458.73, the a14 value, and that instance was missed then.
- Fix (src:87): replace `{{aicd:workloads.9c122a3ecb672aae.anchors.api.high|,.2f}}` with the literal 9,037.99.

**M4. draft:28 says the previous capture was "also under Intelligence Index v5.1.1", then that it "was under Index v5.0.2".**
- Data: origin/main `scores.json` `frontierSelection.indexVersion` is 5.0.2 for the 2026-12-17T04:41:09Z capture. draft:162 agrees ("the first under Intelligence Index v5.1.1").
- Fix (src:28): delete ", also under Intelligence Index v5.1.1; the 2026-12-17 capture it succeeds was under Index v5.0.2" and write ", which was under Index v5.0.2".
- The same clause says v5.1.1 was "published around 2026-10-27 in its first form". Write "AA Intelligence Index v5.1.1 (v5.0 was published around 2026-10-27; O132 re-captured every AA source under v5.0 …)".

**M5. "21 are in neither" and "lacks both sets (today 21)" print the wrong count.**
- draft:179: "today the max-effort ranking ranks 5 of the 41 cohort configurations, the AI Coding Daily ranking 10, and 21 are in neither."
- The two rankings share no row (draft:33), so 41 − 5 − 10 = 26 are in neither. 21 is the O38 excluded count, which since O226 also counts the ValueRank ranking.
- draft:34 has the same slip: "it is *excluded* (O38) only when it lacks both sets (today 21)".
- The template has carried this since O226. r248 printed 9 where 16 was right.
- Fix (src:179): "and 26 are in neither (21 are in no ranking, counting the ValueRank ranking, O226)". This needs a new figure, or `cohort.size − max.ranked − aicd.ranked`.
- Fix (src:34): "only when it lacks every ranking's set, the ValueRank ranking's included (O226; today {{fig:excluded}})".

**M6. draft:117 gives a wrong reason for the Frontier Leaders panel falling below the floor.**
- Text: "the panel fell to about five ranked configurations at this capture, when the previous release's max-effort rows left the cohort and the carried stubs became listed rows under E370".
- Data: v3.13.0 ranked 8 rows there and v3.14.0 ranks exactly 5. Only Claude Opus 5.5 (max) left the cohort. GPT-6.1 Sol (max) and GPT-6.2 Astra (max) are still cohort rows, carried stubs without AA leaves, now listed. The other five rows stay ranked.
- Fix: "the panel fell from 8 to 5 ranked configurations at this capture: Claude Opus 5.5 (max) left the cohort, and GPT-6.1 Sol (max) and GPT-6.2 Astra (max), carried stubs with no AA leaves (E370), became listed rows".

**M7. E380 is written into the draft body as a standing rule that amends an owner decision, and nothing marks it pending.**
- Locations: draft:63, seven mentions. Examples: "E380, 2026-12-27, amending E312 and O120"; "owner decision O120, 2026-10-29, as amended by E380"; "E200, as amended by E380". The r249 history line (draft:184) is the same.
- The words "pending" and "ratif…" appear nowhere near E380 in the body. An E-number cannot amend an O-number without the owner. The ledger heading and the uncommitted E380 ledger entry do say "pending owner ratification".
- The body also never says what E380 does at this release. From `gates.clip` in `scores.json`:
  - Claude Fable 5.2 (max) is 2.27× above the API high anchor in the ValueRank ranking and 2.62× in Frontier Leaders. Both are past the factor-2 limit.
  - Fable 5.2 (xhigh) is 1.23× and 1.19× above.
  - Fable 5.2 (max) on Claude Max 20x is 1.48× and 1.71× above the Plan high anchors.
  - Clipped and unclipped ranks differ (10 against 14 for Fable max on ValueRank API).
  - Without E380 the release holds.
- Fix, wording only, which does not decide E380:
  - At the first mention on src:63 add "(editor proposal, pending owner ratification at v3.14.0; if the owner declines, these rows return to G and this release holds)".
  - Add a "today" clause with the figures above.
  - Write "O120 …; E380 proposes to limit that remedy to anchor-eligible rows" in place of "as amended by E380", until the owner answers.
  - Give the history line the same mark.
- Val-loop objection 3 already covers methodology.md:191-192 and the changelog, so I do not re-raise those.

**M8. draft:162, the banded-tariff sentence, mixes ranked and listed rows and does not name the outcome-4 rows.**
- Text: "GPT-6.3 Astra at high, xhigh, max and persistent verify through the new E377 banded record … and the newest Claude generation's rows with the other Claude generation's rows named in the 3e reading keep outcome (4) …; and every other ranked row is compatible as captured flat".
- Data (`scores.json` rows, `anchorEligibility`, `price_records.json` `review`):
  - The only ranked outcome-4 rows are Claude Fable 5.2 (max), (xhigh) and (high).
  - The nine Claude Opus 5.6 and Sonnet 5.6 rows are listed, not ranked.
  - So are all four GPT-6.3 Astra rows named.
  - "Every other ranked row" implies all of these are ranked. This repeats r248 M5(a).
- These three Fable rows are the E380 population, so the reader must be able to find them.
- Fix: "Among ranked rows, GPT-6 Luna (medium) and (high) verify through the E366 record, and Claude Fable 5.2 (max), (xhigh) and (high) keep outcome (4), valuation basis unverified; every other ranked row is compatible as captured flat (Muse Ember 1.1 among them). Among listed rows, GPT-6.3 Astra at high, xhigh, max and persistent verify through the new E377 record, the nine Claude Opus 5.6 and Sonnet 5.6 rows keep outcome (4), and the five carried stubs gate as unverified (E370)."

## Low

- **L1. draft:63, E380 field list.** It says "side (above/below)"; the data also has `"side": "inside"` (Fable 5.2 (high), `beyondFactor` 1.0). Write "(above, below or inside)".
- **L2. draft:63, E380 rationale.** "so a hold seated on it could never clear" overstates. It clears if AA re-prices, if the provider publishes long rates, or if the row leaves the cohort. Write "could not be cleared by any step of ours". This is for the owner's reading of E380.
- **L3. draft:53, dangling "Its".** The inserted E371/E372 clause now sits before "Its last Current day is 2026-11-05 (age 30)", so "Its" points at the Ember clones. Move the clause to the end of the lifecycle sentence, or write "The SemiAnalysis measurement's last Current day".
- **L4. draft:95, "is named with both multiples in none".** `{{fig:evidence.subsetPooledRoutes}}` rendered as "none". Write "is named with both multiples (today: none)".
- **L5. draft:38, departed examples (6a).** "keeps the bare family name for a family with one (e.g. Claude Opus 5.5, Gemini 4 Carbon)": both left the cohort. Today's instances are GPT-6.1 Sol and Tencent Hy4 Flash (`models[].name`).
- **L6. draft:55, Carbon in the present tense (6a).** "(Carbon is now offered on Google AI Ultra and Pro, but … it is not ranked on the Plan basis, O224)". Carbon left at O230. This is the draft twin of ladder F5, which fixed only the emitter string. Write "Carbon was later offered …, and had no admitted route until it left the cohort (O230)".
- **L7. draft:117, label chronology.** The O187 parenthesis opens "withheld from O230" as if that still ran, though labels were issued at v3.13.0. Write it in order: "withheld from the O223 re-capture to O227; issued from O227 to O230; withheld from O230 to the 2026-12-17 re-capture; issued at v3.13.0 with the panel at the floor; withheld again from this re-capture".
- **L8. draft:43, :44, :47, "the 12 Claude pages named above".** They are not named; draft:43 says only "the remaining Claude pages (the newest Claude generations)". Name them once: Claude Opus 5.6 at five efforts, Claude Sonnet 5.6 at four, Claude Fable 5.2 at three. draft:44 sets them under "every ranked row", but only the three Fable rows are ranked (their residuals are 3.5e-5 to 2.0e-4).
- **L9. draft:113, qualifier counts.** "1 against 1 in the max-effort ranking" is followed by Claude Fable 5.2 (xhigh) as a row that "can but need not qualify". With 1 against 1 there is no such row there. Limit the example to the ranking where the counts differ (GPT-6.2 Sol (low)).
- **L10. methodology.md:123 (emit_docs.py near :1240, high tier), LiveBench release.** The reworded paragraph still says "release 2026-10-23, O67". The leaf table at :137 and the source clocks say release 2026-11-06 (O139, O211). It is carried from main but sits in the paragraph changed here. Write "release 2026-11-06, O67, O211".
- **L11. methodology.md:131, AutomationBench label.** The leaf table and labels say "AutomationBench-AA" with no version (quality.py:56, emit_docs.py:544). "v1.5" appears nowhere in methodology.md, while AGENTS.md:19 and draft:82 give v1.5 at 100 tasks (E368). Add "v1.5" to the label or the formula note.
- **L12. AGENTS.md:19 (high tier; an edit to the owner's file, for the owner to confirm).**
  - (a) The edit removed "CritPt v2 (hard subset) replaces CritPt" from the O136 sentence, so O136's record now lists three of its four replacements. Restore it as "CritPt v2 (hard subset) replaced CritPt (until E367)".
  - (b) The edited basket list reads "the six v5.1.1 Index SDLC evaluations (… Terminal-Bench 4.0 …)". The benchmark is Terminal-Bench 4.1 everywhere else (the draft, methodology.md). "4.0" was already there, but the sentence now claims v5.1.1.
  - (c) "replaces v1.x" is vague.
  - Val-loop objection 5, on unratified E367/E368 in AGENTS.md, stands and is not repeated here.
- **L13. draft:32, display name.** The retained list names "Tencent Hy4 Flash" where draft:33, :34 and :37 write "Tencent Hy4 Flash (high)". The specification's convention at draft:38 is "Family (effort)".

## Checked and correct

- **Release constants.** v3.14.0, methodology 3.12.0, cutoff 2026-12-28T00:10:50Z. Anchors `v3-2026-12-28-a15`, `-common` and `-aicd`. `data/v3_dual_run*.json` run a14 against a15. `releaseHold.hold` is false.
- **Cohort.** 41 = 17 frontier + 11 near + 13 retained, in 12 families. 9 families are plotted (7 frontier, 2 near only). The chart has 112 selected, 108 plotted and 17 vertices. Near-family primaries Fable 5.2 (max) and Gemini 4 Neon (xhigh) are at gap 3. `aaPlottedNames.noEffort` is empty.
- **Ranked and listed.** 20 / 5 / 10 ranked, 21 / 36 / 31 listed, 21 excluded. No row is in both leading rankings. The five ValueRank-only rows are as named. Frontier Leaders has 5 rows from 4 families. The missing-leaf lists for GPT-6.1 Sol (max), GPT-6.2 Astra and Tencent Hy4 Flash match `listedIndicative`. The five carried stubs are right (36 current pages + 5).
- **Bars and separability.**
  - Bars 63.2 / 65.5 / 68.2 reached by 4, 3, 2 of 5; 42.6 / 47.4 / 57.3 reached by 8, 6, 4 of 10.
  - Bar setters are Fable 5.2 (xhigh) and GPT-6.2 Sol (low).
  - Separability is 3 of 4 and 2 of 9; the median is 3.72; noise margins are 3.9 and 4.9.
  - The cross-check is undefined at n 5 against a floor of 8, and `labelGate` withholds Frontier Leaders' labels (O187).
- **Coverage flag.** 5 of 41 against 8 of 38 at v3.13.0, "dropped", as `rankingCoverage` has it.
- **Plan rows.** 5 for 5 and 10 for 10. Measured routes are 3 and 5; owner-assumption rows are 2 and 5. Gate populations are consistent (Frontier Leaders Plan G = 3, with 2 outside under O157). ChatGPT and Claude meter denominations are 7 of 7 tokens, `checkedOn` 2026-10-30.
- **Searches.** The latest staged all-provider search is 2026-12-17 (five providers). The freshness check is 2026-12-26 and the search cutoff is 2 days before the release cutoff. The window is 2026-11-28 to 2026-12-28.
- **E380 against code and data.**
  - `GATE_SCORED`, `GATE_NOT_IN_FORCE` and `GATE_UNVERIFIED` are as quoted (value_v3.py:487-489).
  - G is 17 of 20 on ValueRank API, with allowance 1.7.
  - The review flag uses "more than max(1, 10% of ranked rows)" or a rank difference (value_v3.py:3335). It fires on ValueRank by rank difference (2 beyond is not more than 2) and on Frontier Leaders by count. It is vacuous on AI Coding Daily.
  - The three Fable rows are `eligible: false` in `anchorEligibility`.
  - The O94 limb has no instance today (no `aaCostCaveat` on a ranked row).
- **VulcanBench (O230 unchanged, still v4).**
  - draft:80 and :92, methodology.md:123 and :130, and AGENTS.md:19 agree with each other and with `swe_tracks.json`: archived 2026-12-05, no archive notice on the page captured 2026-12-26.
  - notes/decisions.md:141 records the v5 page answering 307 to v4 and no v5 data.
  - None of PLAN 6a's banned present-tense literals is in the body.
- **AI Coding Daily (O236).** 80 points, with the sixth column and the consistency penalty excluded. Both column titles ("Bug Finding Test", "Bug Fixing Test") are in `swe_tracks.json`. The formula row is "100 × points / 80". The "(excl. bug finding)" label stays under PLAN.md:448-450.
- **E367 to E369.** The FrontierPhysics key and field, 54 tasks at CritPt v2's weight, and the AutomationBench field `automationbenchPartialScore` match the emitter and `models[]` fields. Source shares are 67% and 33%.
- **6a re-read.** Other body sentences naming departed models are dated or are rule records: Haiku 5.5, Opus 5.5, Muse Ember 1.0, MiMo, Kimi, Fable 5.1, GPT-6 Astra. The Opus 5.5 route rule stays true, as nine routes remain (ladder round 2, rung 3). No other stale "today", "now" or "at this release" clause was found beyond the findings above.

Not checked:
- The 8.75e-4 residual maximum for the listed Claude 5.6 pages. It is not in `scores.json`; notes/wbs1-notes.md:37 agrees with it.
- $4.71 as the cheapest plotted point.
- E205's family bars (68.2 on 3 primaries; 22.6).
- The listed-rows-beyond-anchors factors.
- The cost-doubling figures and cost-allocation percentages.
- τ_b 0.78 on 28 for the Cognition check, and τ_b 0.96 and 0.38 for AI Coding Daily.
- The registry's reset and split date lists.
- Whether "last update 2026-11-24" (draft:80) should read with the board's "Updated 2026-12-15".

O209 verdict: FIXES NEEDED
