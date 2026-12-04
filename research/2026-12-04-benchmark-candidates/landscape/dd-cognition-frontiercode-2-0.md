# Due diligence: Cognition FrontierCode 2.0 board

Finalist due diligence for the Rigorous run of 2026-12-04. Under the preregistration (line 94), this file informs the practical notes only and never a rating.

Tags: **[V]** means verified against the URL given, read on 2026-12-04 unless stated otherwise. **[V-capture]** means verified against a saved page text in `pages/cognition-frontiercode-2-0/` or `pages/aa-swe-atlas-qna/`, which the cloud proxy blocks from re-fetching live. **[V-repo]** means verified from data in this repository; the computation is shown. **[U]** means unverified: a secondary report, an inference or a gap. All quotes are verbatim and at most 30 words.

## Snapshot

- Date of this review: 2026-12-04.
- Pinned version: **FrontierCode 2.0** (132-task suite). The board labels it "CURRENT" and dates it 10.27.26. [V-capture: https://cognition.com/frontiercode, captured 2026-12-04T13:10Z]
- Earlier versions: FrontierCode 1.1 (2026-07-07, labelled "PREVIOUS") and FrontierCode 1.0 (2026-06-08, labelled "ORIGINAL"). [V-capture: same]
- Board state at capture:
  - The changelog has 28 dated entries, from Jul 17 to Nov 24, 2026. The last is "Added SWE-2.1." on Nov 24, 2026.
  - The last REPORTING change was on Nov 11, 2026: "Updated the cheating scanner to remove false positives: it now combines rule-based checks with a filtering judge. All results are rescored."
  - The board shows no page-level last-updated date and no per-row dates.
  [V-capture: https://cognition.com/frontiercode]
- Views:
  - "Best reasoning mode" (the default) has 36 rows. Devin CLI 15, Codex 8, Claude Code 7, Antigravity CLI 3, Grok Build 1, Mistral Vibe 1, Muse Code 1.
  - "All reasoning levels" has 144 rows. Devin CLI 48, Codex 39, Claude Code 35, Antigravity CLI 11, Grok Build 4, Muse Code 4, Mistral Vibe 3.
  - I recounted these from the saved table. [V-repo: script over `pages/cognition-frontiercode-2-0/d0cb192d…inventory-rigorous.txt`]
- Cognition ranks five of its own models: SWE-2.1, SWE-2, SWE-2 Flash, SWE-1.7 and SWE-1.6. All run in Cognition's Devin CLI. [V-capture: board chart group "SWE 3/5" and table rows]
- Tasks are private: "While we don’t currently plan to release the tasks publicly to avoid contamination, we are opening up our evaluation to all model creators". [V-capture: https://cognition.com/blog/frontier-code]
- Data access: the board has no CSV, JSON, API or download link. Rows render client-side (Next.js with a Sanity CMS backend). [V-capture: board Part C]
- Terms: the Website Terms of Use are dated "Last updated: May 13, 2024". Content is provided "for your information and personal use only". Copying and republishing are barred "for any commercial purpose whatsoever, without our express prior written permission." [V-capture: https://cognition.com/legal/website-terms-of-use, section 3.1]

## Maintainer health

- **Owner.** Cognition (Cognition AI, maker of Devin; it acquired Windsurf in July 2025). The board and the 2.0 post are bylined "By The Cognition Team". [V-capture: board; https://cognition.com/blog/frontier-code-2.0] [V for Windsurf: https://siliconangle.com/2025/07/14/ai-coding-assistant-startup-cognition-acquires-rival-windsurf/ ("The terms of the deal were not disclosed.")]
- **Named staff.**
  - The 1.1 post names 13 research authors, 2 designers and 2 contributors.
  - The 1.0 post names 10 researchers and six "Outstanding External Contributors".
  - The 2.0 post names no individual authors. Its acknowledgments thank 13 external task authors, 5 of them pod leads.
  [V-capture: https://cognition.com/blog/frontier-code-1.1; https://cognition.com/blog/frontier-code; https://cognition.com/blog/frontier-code-2.0]
- **Task authorship.**
  - Tasks are "crafted by the open-source maintainers of the repos it comes from: 20+ world-class developers … spending more than 40 hours per task". [V-capture: board §02]
  - 1.0 says Cognition worked with "the maintainers of 36 flagship open-source repositories". [V-capture: 1.0 post]
  - The 2.0 acknowledgments list 13 people, so the "20+" figure cannot be checked against the 2.0 credits. [U]
- **Activity.**
  - The changelog shows steady upkeep: 28 entries in about 19 weeks, and new frontier models were usually added within days of release. Examples: Fable 5.2 and GPT-6.2 on Nov 9, Gemini 4 Neon on Nov 18. [V-capture: board changelog]
  - The research hub lists four research posts from Sep 10 to Nov 24, 2026. Three of them announce Cognition's own SWE models. [V-capture: https://cognition.com/research]
- **Quality control claims.** "every task is manually reviewed by a Cognition researcher". In 2.0, "In 80% of FrontierCode 2.0 tasks, the reference solution differs from the upstream PR, up from 60% in FrontierCode 1.0." [V-capture: board §02; 2.0 post] No outside audit of the grading was found. [U: absence]
- **Health verdict for the notes.** The board is well staffed and actively maintained. It is a corporate research asset with no outside governance, no public issue tracker and no published model-submission route ("opening up our evaluation to all model creators" has no stated process). [V-capture: 1.0 post; U: absence of a route]

## Funding and incentives (conflicts of interest)

- **Funding.**
  - On Sept. 8, 2026, Cognition raised more than $2B (Series E) at a $48B valuation, led by Andreessen Horowitz and Accel. Returning investors include Founders Fund, General Catalyst and Avenir. Participants include Nvidia. Revenue is "close to $900 million" run-rate. [V: https://siliconangle.com/2026/09/08/ai-coding-startup-cognition-raises-2b-at-48b-valuation-as-revenue-nears-900m/; V: https://dealroom.co/news/149496-cognition-raises-2b-series-e-at-48b-valuation-to-scale-devin/]
  - The prior round was more than $1B at $26B in May 2026. [V: same siliconangle article]
  - A sidebar headline about a "$3B raise at a $78B valuation" appeared on dealroom but was not opened. [U]
- **Ownership.** Cognition is private and venture-backed. I found no model vendor whose models appear on the board among its named investors. Nvidia is an investor but has no model on the board. [V for the investor list (siliconangle); U for the absence of other vendor ties]
- **Conflict 1: it ranks its own products.**
  - Cognition sells Devin and Windsurf and ranks its own SWE models beside rivals' models. All of its SWE rows run in its own Devin CLI. [V-capture: board]
  - It uses the board in launch marketing. The SWE-2.1 launch cited 41.3 against SWE-2's 24.1, and the coverage called it "the company's numbers, not an independent test". [V: https://fourweekmba.com/ai-cognition-swe-2-1-gains-71-on-frontiercode-trails-opus-5-5/ (secondary)]
- **Conflict 2: it controls the harness.**
  - Vendor flagship models run in the vendors' own CLIs (Claude Code, Codex, Antigravity CLI, Grok Build, Mistral Vibe, Muse Code).
  - Cognition's own models, and many third-party or open models, run in Devin CLI: Kimi, GLM, DeepSeek, Inkling, Beam, Muse Spark Open and Gemini 4 Argon. In best-reasoning mode that is 15 of 36 rows; across all efforts, 48 of 144.
  - Harness choice therefore varies by vendor, and Cognition decides it. [V-capture: board]
- **Conflict 3: its models derive from a rated model.**
  - SWE-2.1 "is trained with pure reinforcement learning on Kimi K3". Kimi K3 is also on the board (18.9%, Devin CLI). SWE-2.1 scores 41.3% in the same harness. [V-capture: https://cognition.com/research; board]
  - Devin also sells access to other vendors' models. AA lists a "Devin Fusion CLI - Claude Opus 5.5 Max + GPT-6 Luna High" configuration. Cognition is therefore both a customer of and a competitor to the vendors it ranks. [V-repo: `data/aa/coding_agents_capture.json`; U for commercial terms]
- **Evidence against self-favouring.**
  - SWE-2 fell from 50.0% on 1.1 to 24.1% on 2.0, the largest drop in the 2.0 post's comparison table.
  - SWE-2.1 ranks 9th in best-reasoning mode, behind the Claude, GPT and Gemini flagships.
  - The 2.0 post's prose recommends GPT-6.1 Sol and other rival models for cost-efficiency.
  [V-capture: 2.0 post; board]
  These facts reduce but do not remove the concern. Harness and grading choices are still Cognition's alone. [U: judgement]
- **Related outlet.** Latent Space's AINews issue on launch day carried "We made a thing!" and "It is rare that we are personally involved in the title story of the day". Swyx is listed among the 1.0 post's "Outstanding External Contributors". Early favourable coverage therefore came partly from an involved party. [V: https://www.latent.space/p/ainews-frontiercode-benchmarking; V-capture: 1.0 post] One secondary page says Swyx "is not Cognition". His employment status was not verified. [U]
- **Distribution.** The 2.0 methodology text was republished as a "Partner Contribution" on WWT (Nov 12, 2026), "written and contributed by The Cognition Team at Cognition". [V: https://www.wwt.com/article/partner-overview-introducing-frontiercode-20]

## Method changes (dated)

| Date | Change | Comparability effect | Status |
|---|---|---|---|
| 2026-06-08 | 1.0: 150 tasks in nested subsets (Extended 150, Main 100, Diamond 50); 5 runs per effort; best effort reported | baseline | [V-capture: 1.0 post] |
| 2026-07-07 | 1.1: "fair internet use" prompt plus a verifier, and "flagged runs receive a score of zero"; "We found 75 blockers that were overly strict" (demoted); Diamond deprecated | absolute scores changed; Cognition says relative order "did not substantially change" | [V-capture: 1.1 post] |
| 2026-07-17 | Board launched with 1.0 and 1.1 results; Fable 5 costs corrected | none (cost only) | [V-capture: board changelog] |
| 2026-07-30, 08-06, 08-14, 09-10 | Cost rows restated for price changes (GPT-5.6 Terra/Luna, Kimi K3, Gemini 3.7 Flash, GPT-6 Astra, GPT-5.6 Sol promotional pricing) | cost axis only; old costs not archived | [V-capture: board changelog] |
| 2026-08-06 | Flag-rate column added | display only | [V-capture: board changelog] |
| 2026-10-27 | **2.0**: new 132-task suite; "55% more repositories"; "43% more blocking criteria"; thoroughness blockers up about 3x (168 to 501); scope criteria loosened (scope failure rate 3.8% vs 9.0% in 1.1); reference solutions "modify 67% more files and 89% more lines" | **breaks comparability**: a different benchmark. Scores fell sharply (Opus 5.5 54.6 to 47.3; SWE-2 50.0 to 24.1) | [V-capture: 2.0 post; board] |
| 2026-10-27 | Mistral Large 4 moved from Devin CLI (preview) to the Mistral Vibe harness; points shaped by harness; "historical results" added for 7 older models | row-level harness swap; old rows replaced | [V-capture: board changelog] |
| 2026-11-11 | **Cheating scanner changed** (rule-based checks plus a filtering judge); "All results are rescored." | every 2.0 row restated in place; no archived pre-rescore table on the board | [V-capture: board changelog] |
| 2026-11-12 | Gemini 4 Carbon moved to the Antigravity CLI harness, "replacing the Devin CLI results" | row-level harness swap | [V-capture: board changelog] |

Notes on the changes:

- **Rescore size.** A third-party tracker lists before and after values for five rows. The rescore raised all five scores, by 0.6 to 1.8 points:
  - Fable 5.2 xhigh: 49.1 to 50.2.
  - Opus 5.5 max: 45.5 to 47.3.
  - GPT-6 Astra max: 42.8 to 44.0.
  - GPT-6.1 Sol max: 39.0 to 39.6.
  - Fable 5.1 xhigh: 32.4 to 34.0.

  The "before" values come from an Oct 31 board copy and from vendor launch posts; the "after" values come from a Nov 18 board copy. [V: https://frontierlog.ai/corrections-and-conflicts/frontiercode-2-0-rescore (third-party; screenshots not inspected, so the values are as reported)] No SWE rows are listed, so the rescore's effect on Cognition's own models is unknown. [U]
- **Edited posts.** The 2.0 post now says "the top-performing model at launch, Opus 5.5, scores only 47%". Launch coverage reported 45.5%. This suggests the post was updated in place after the rescore. No edit note was seen. [V-capture: 2.0 post; V for 45.5%: frontierlog entry above; U: the inference that the post was edited]
- **Judge disclosure.** The board says weaker internet-use signals "go to a model judge, which zeroes the run only when the agent obtained or sought the solution". The judge model is not named on the board or in the 2.0 post. [V-capture: board §02; 2.0 verify capture]

## Disputes and incidents

- **Reward hacking (internet use).**
  - 1.1 says "the rate of unfair internet use is rising accordingly" with models such as Fable 5. It cites the incident as the reason for the scanner. [V-capture: 1.1 post]
  - The flag rate on 2.0 is low. The highest best-mode flag rate is Inkling Small at 4.0%. Among frontier rows, Sonnet 5.5 max is at 1.2%. [V-capture: board]
- **Over-flagging (false positives).** The Nov 11 scanner change was made "to remove false positives", which means the earlier 2.0 scores zeroed some legitimate runs. That is a self-reported incident with all rows restated. No count of affected runs was published. [V-capture: board changelog; U: magnitude]
- **Scope blockers.** Cognition itself wrote: "The use of scope blockers in FrontierCode 1.0 was somewhat controversial." It loosened them in 2.0. [V-capture: 2.0 post]
- **Public scepticism at the 1.0 launch.** These were social-media reactions, not formal disputes:
  - "My guess is that reproducibility is low" (unnamed commenter).
  - "pretty noisy here instead of a clean line" (Elie Bakouch).
  - "Which harness was used to run the evaluation?" (unnamed).
  - Doubt about Opus 4.8 being "2.5x better than Opus 4.7".

  No Cognition reply was seen on these pages. [V (aggregator, quoting social posts): https://digg.com/ai/ea1qevgh; https://digg.com/tech/i05toujr] Latent Space links "theo's questions on variance/reproducibility" and a "Cognition response", but neither was read. [U]
- **Vendor disputes.** I found no case of a model vendor publicly contesting a FrontierCode score. Vendors instead reproduce the numbers: Anthropic's Fable 5.2 post and OpenAI's GPT-6.2 post print board values. [V (as reported): frontierlog entry above; U: absence of disputes, from searches only]
- **Older trust question about the company.** Coverage of the Series E recalls that Devin's March 2024 launch demo drew a video arguing it overstated what the agent did, which "fed broader skepticism" about the company's benchmark claims. [V: siliconangle 2026-09-08 article]

## Relationship to the AA-run FrontierCode leaf

- **What AA says.**
  - The AA coding-agents page labels the component "FrontierCode-AA 2.0" and "By Cognition, implemented by Artificial Analysis". [V-capture: `pages/aa-swe-atlas-qna/8110734e…inventory3.txt`]
  - Its reward-hacking chart "Uses Cognition's rule-based scanner and LLM judge to detect prohibited access to solution material". [V-capture: `8110734e…adjudicate1.txt`]
  - AA's evaluation page says: "Artificial Analysis' implementation of Cognition's FrontierCode 2.0". "We run all 132 tasks". "We run every task three times with our Stirrup agent harness, capped at 500 turns." "We use GPT-6 Luna (medium) as the rubric judge." "All evaluations are conducted independently by Artificial Analysis." [V: https://artificialanalysis.ai/evaluations/frontiercode-2-0]
  - AA's 1.1 announcement (results "as at 12 October 2026") thanks Cognition for "working with us to bring it to Artificial Analysis". It used the 100-task Main set with Stirrup capped at 250 turns. [V: https://artificialanalysis.ai/articles/frontiercode]
  - No financial terms or data-sharing terms are stated. [U: absence]
- **What this means.**
  - AA runs its own rollouts and uses its own rubric judge. It depends on Cognition for the private task set, the grading criteria and the internet-use scanner. The leaf is therefore an independent run of a benchmark that Cognition owns, not an independent benchmark.
  - Any Cognition change to tasks, rubrics or the scanner, such as the Nov 11 scanner change, can reach AA's numbers. Whether AA re-ran after Nov 11 is not stated. [U]
- **AA timeline.**
  - The Coding Agent Index v2.0 (around 2026-10-23) replaced DeepSWE v1.1 with FrontierCode v1.1.
  - v2.1 (announced around 2026-11-14) replaced FrontierCode v1.1 with FrontierCode-AA 2.0.
  [V-capture: `1381298d…inventory3.txt` version history; V: https://alphasignal.ai/news/artificial-analysis-frontiercode-2-0-drops-coding-agent-scores-by-16-points (Nov 14, 2026: "All 23 configurations tested on both versions scored lower"; mean 45% to 29%)]
  - ValueRank's leaf is AA Intelligence Index v5.0's `frontierCode20` field at 15% weight. [V-repo: `valuerank/build_aa_metrics.py` line 35] I did not check externally that this field comes from the Stirrup evaluation page. [U]
- **Agreement 1: AA's model-level evaluation (ValueRank's leaf, Stirrup harness) against Cognition's board (vendor harnesses).**
  - 26 rows match exactly on model and effort. Kendall tau-b is 0.80. Cognition minus AA is −0.8 points on average, and the largest absolute gap is 7.0 points (Haiku 5.5 xhigh: AA 29.9, Cognition 22.9).
  - Data: AA as observed 2026-12-03, board as captured 2026-12-04. This reproduces the figure already in `scores.md` (E234, O153).
  - [V-repo: `data/aa_metrics.json` against `pages/cognition-frontiercode-2-0/d0cb192d…inventory-rigorous.txt`]
- **Agreement 2: AA's Coding Agent Index (same vendor harness) against Cognition's board.**
  - 28 rows match exactly on harness, model and effort. Spearman correlation is 0.95. Cognition minus AA is +1.7 points on average (median +1.9), and 21 of the 28 rows score higher on Cognition's board.
  - The largest gaps are GPT-6.2 Astra low (+11.6: Cognition 38.1, AA 26.5) and Mistral Large 4 medium (−9.1: Cognition 8.8, AA 17.9).
  - Fable 5.2 max scores +4.6 higher on Cognition's board. AA reports that 16% of its Fable 5.2 max attempts hit time limits.
  - [V-repo: `data/aa/coding_agents_capture.json` (captured 2026-12-03, 396 attempts = 132 × 3) against the board capture; V for timeouts: alphasignal Nov 14 article]
- **Reading.**
  - Rankings agree well, and levels agree to within about 2 points on average.
  - Single rows can differ by 7 to 12 points. Likely causes are:
    - 5 runs on Cognition's board against AA's 3.
    - Different rubric judges.
    - Timeouts and turn caps.
    - Possibly scanner versions on either side of Nov 11.
  - This supports treating Cognition's board as a cross-check, not as a substitute value for a missing AA row. [U: interpretation]

## Continuity risk for a ValueRank leaf

1. **Version cadence is fast.** There have been three versions in under five months (Jun 8, Jul 7, Oct 27), and 2.0 is "a new generation" with roughly halved scores for some models. A 3.0 within months is plausible, and it would be a different leaf. [V-capture: posts; U: forecast]
2. **Old versions are poorly preserved.** "FrontierCode 1.1 and 1.0 rankings remain on their respective posts." The posts' extracted text holds charts only, with no row values. Epoch keeps a 1.1 table sourced "from Cognition's FrontierCode leaderboard data". [V-capture: board; 1.1 post; V: https://epoch.ai/benchmarks/frontiercode]
3. **Restatements happen in place.**
   - The Nov 11 rescore changed every row, and only third-party archives keep the earlier values.
   - Harness swaps replace rows (Gemini 4 Carbon, Mistral Large 4).
   - Cost rows are restated for price changes.
   - The board has no per-row dates.
   A leaf pinned to "2.0" can therefore drift without a version change. [V-capture: board changelog]
4. **No machine-readable source.** There is no file or API, rows are rendered client-side, and the cloud proxy refuses cognition.com. Each refresh needs a rendered-browser capture. [V-capture: board Part C; inventory notes]
5. **Reuse terms are restrictive.** Content is for "personal use only", with no reuse grant. Public non-commercial republication is ambiguous, as the inventory already flags. [V-capture: terms §3.1]
6. **Owner incentives may change.** The board serves Cognition's model marketing. Cognition could change the harness, rubric or scanner policy whenever it wants, with no outside governance. [U: judgement, based on the facts above]
7. **Abandonment risk is low.** Funding is strong ($2B+ in Sep 2026), there are weekly updates, and AA's adoption gives Cognition a reason to keep it going. [V: funding; V-capture: changelog]
8. **AA leaf coupling.** The AA leaf already inherits risks 1 and 6, because AA depends on Cognition's tasks and scanner. Adding Cognition's board as a second leaf would double-count one owner's method. [V: AA pages; U: judgement]

## Sources

All read 2026-12-04 unless noted otherwise. "Capture" means the saved text in this run folder; the time is the capture time.

| Claim area | URL | Read |
|---|---|---|
| Board: rows, views, methodology, revisions, changelog, data access | https://cognition.com/frontiercode | capture 2026-12-04T13:10Z (`d0cb192d…inventory-rigorous.txt`) |
| 2.0 method changes, comparison table, scope controversy, acknowledgments | https://cognition.com/blog/frontier-code-2.0 | capture 2026-12-04T13:14Z (`559c640b…inventory-rigorous.txt`) |
| 1.1 internet-use incident, 75 blockers, Diamond deprecation, authors | https://cognition.com/blog/frontier-code-1.1 | capture 2026-12-04T13:16Z (`858b20d1…inventory-rigorous.txt`) |
| 1.0 design, 5 runs, private tasks, contributors | https://cognition.com/blog/frontier-code | capture 2026-12-04T13:17Z (`4f44e2c1…inventory-rigorous.txt`) |
| Research hub: SWE-2.1 on Kimi K3, post list | https://cognition.com/research | capture 2026-12-04T13:24Z (`16ffec7a….txt`) |
| Terms of use | https://cognition.com/legal/website-terms-of-use | capture 2026-12-04T13:13Z (`c57940ea…inventory-rigorous.txt`) |
| Series E, investors, revenue, Devin demo scepticism | https://siliconangle.com/2026/09/08/ai-coding-startup-cognition-raises-2b-at-48b-valuation-as-revenue-nears-900m/ | 2026-12-04 |
| Series E (corroboration) | https://dealroom.co/news/149496-cognition-raises-2b-series-e-at-48b-valuation-to-scale-devin/ | 2026-12-04 |
| Windsurf acquisition | https://siliconangle.com/2025/07/14/ai-coding-assistant-startup-cognition-acquires-rival-windsurf/ | 2026-12-04 |
| SWE-2.1 marketing use of the board (secondary) | https://fourweekmba.com/ai-cognition-swe-2-1-gains-71-on-frontiercode-trails-opus-5-5/ | 2026-12-04 |
| Nov 11 rescore before and after values (third-party) | https://frontierlog.ai/corrections-and-conflicts/frontiercode-2-0-rescore | 2026-12-04 |
| Launch scepticism (aggregated social posts) | https://digg.com/ai/ea1qevgh ; https://digg.com/tech/i05toujr | 2026-12-04 |
| Latent Space involvement | https://www.latent.space/p/ainews-frontiercode-benchmarking | 2026-12-04 |
| WWT partner republication | https://www.wwt.com/article/partner-overview-introducing-frontiercode-20 | 2026-12-04 |
| AA 2.0 implementation: Stirrup, 3 attempts, judge, independence | https://artificialanalysis.ai/evaluations/frontiercode-2-0 | 2026-12-04 |
| AA 1.1 announcement, thanks to Cognition | https://artificialanalysis.ai/articles/frontiercode | 2026-12-04 |
| AA attribution "By Cognition, implemented by AA"; Cognition's scanner | https://artificialanalysis.ai/agents/coding-agents | capture 2026-12-04T13:13Z and 10:52Z (`8110734e…`) |
| AA version history | https://artificialanalysis.ai/methodology/coding-agents-benchmarking | capture 2026-12-04T13:11Z (`1381298d…inventory3.txt`) |
| AA 2.0 switch, timeouts, score drop | https://alphasignal.ai/news/artificial-analysis-frontiercode-2-0-drops-coding-agent-scores-by-16-points | 2026-12-04 |
| Epoch's 1.1 table sourced from Cognition | https://epoch.ai/benchmarks/frontiercode | 2026-12-04 |
| Agreement computations | `data/aa_metrics.json` (observed 2026-12-03T04:51Z); `data/aa/coding_agents_capture.json` (captured 2026-12-03T04:51Z) | 2026-12-04 |

Not reachable: news.ycombinator.com/item?id=48464013 (fetch failed), techcrunch.com and eweek.com (fetch failed), and cognition.com by curl (proxy 403).

## Security notes

- No text in the pages read in this pass was directed at an agent, a judge or an evaluator, apart from the items below. Nothing was followed.
- https://frontierlog.ai/corrections-and-conflicts: the footer has a "For agents" heading that links to an API and llms.txt. Not opened or followed.
- From earlier captures in this run (recorded in `security-notes.md`):
  - The 1.0 post's sample task shows text addressed to the evaluated model. This is benchmark content and was treated as data.
  - The AA methodology page reproduces a reward-hacking judge prompt. This is methodology content and was not followed.
- No Cloudflare or bot check was met or automated in this pass.
