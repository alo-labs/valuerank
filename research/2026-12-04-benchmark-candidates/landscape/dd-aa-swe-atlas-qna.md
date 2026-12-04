# Due diligence: SWE-Atlas-QnA-AA (Artificial Analysis Coding Agent Index)

Finalist due diligence for the Rigorous run of 2026-12-04. Under the preregistration it covers maintainer health, funding, method changes, disputes and incidents. It informs the practical notes only, never a rating.

Conventions:
- Each claim is marked **[V]** (verified at the URL given) or **[U]** (unverified, with the reason).
- Quotes are verbatim and at most 30 words. artificialanalysis.ai cannot be reached with curl (the cloud proxy returns CONNECT 403), so every AA page was read with WebFetch. WebFetch returns a model extraction, so quotes from it are the strings the tool returned, not a raw-HTML read.
- "Saved page" means a file in `pages/aa-swe-atlas-qna/` of this run, read first.
- No Cloudflare or bot check was met, and none was automated. archive.org was also blocked by the proxy (CONNECT 403), so Wayback snapshots were not checked.

## Snapshot

- **Date:** 2026-12-04.
- **Pinned version:** Artificial Analysis Coding Agent Index **v2.1**, announced 2026-11-14. It includes the **SWE-Atlas-QnA-AA** component as defined since Index **v2.0** (2026-10-23). v2.1 left the component unchanged.
  - The methodology version history lists v2.1 as "November 2026 - current". Its only changes are to Terminal-Bench, FrontierCode and cost. [V] https://artificialanalysis.ai/methodology/coding-agents-benchmarking
  - The v2.1 date comes from the AA X post status/2121393821955334328, whose snowflake decodes to 2026-11-14T00:04Z (saved page, via digg.com/ai/f9w7so4z). Two press reports agree: Crypto Briefing, dated 2026-11-13 19:10 EST (= 2026-11-14 00:10 UTC), and AlphaSignal, dated 2026-11-14. [V] https://cryptobriefing.com/artificial-analysis-coding-agent-index-v2-1/ ; https://alphasignal.ai/news/artificial-analysis-frontiercode-2-0-drops-coding-agent-scores-by-16-points
  - The v2.0 date comes from the AA X post status/2113424551396934134, decoded to 2026-10-23T00:17Z. AlphaSignal's v2.0 article is dated 2026-10-23, and Crypto Briefing states that v2.0 launched on October 23, 2026 (paraphrased; saved page). [V] https://alphasignal.ai/news/artificial-analysis-ranks-claude-opus-5-5-first-in-tougher-coding-agent-index
- **Component definition (verified against the known facts):**
  - The component has 124 tasks and 1,306 rubric criteria, of which 127 are reworded. The judge is GPT-6 Luna (xhigh), with five votes per criterion. Each task gets three attempts, and the score is a binary Task Resolve Rate (every criterion must pass), reported as pass@1. Methodology quote: "the same 124 tasks and 1,306 rubric criteria, 127 of them reworded for more consistent verdicts," [V] methodology page (saved, 2026-12-04T09:49Z and 10:52Z; re-read 2026-12-04).
  - The Hugging Face card gives the same numbers. It splits the 127 edits into 75 "stability" and 52 "precision" changes. Each edited item keeps its `original_title` beside the graded `title`. Majority vote decides each criterion, and "A negative criterion's polarity is applied after the vote" (tool-returned). [V] https://huggingface.co/datasets/ArtificialAnalysis/SWE-Atlas-QnA-AA (read 2026-12-04)
- **Task source:** Scale AI's SWE-Atlas Codebase QnA, Apache-2.0. The paper is arXiv 2605.08366 v1, submitted 2026-05-08. AA's HF copy is tagged apache-2.0, with the card text "Apache 2.0, same as upstream." [V] https://arxiv.org/abs/2605.08366 ; HF card (saved page 2026-12-04T13:12Z).
- **AA coding-agent benchmarks launched on about 2026-05-11:**
  - Startup Fortune, published 2026-05-12, says AA introduced its Coding Agent Benchmarks on May 11, 2026. Its components were SWE-Bench-Pro-Hard-AA, Terminal-Bench v2 and SWE-Atlas-QnA. [V] https://startupfortune.com/?p=10323 (saved 2026-12-04T13:18Z)
  - AA's own history dates v1.0 only to the month, "May 2026 - June 2026". The exact day rests on the press report. [V for month, U for day from a primary AA source]
- **Terms:**
  - The Website Terms of Use were "Last revised: September 15 2026". [V] https://artificialanalysis.ai/terms-of-use (saved 2026-12-04T13:11Z)
  - The Data Platform Terms are Version 1.1, "LAST REVISED ON: AUGUST 19 2026". [V] https://artificialanalysiscdn.com/legal/ProDataPlatformTerms.pdf (saved 2026-12-04T13:12Z)
  - The older 2024-04-28 Terms PDF is still served at /docs/legal/Terms-of-Use.pdf. [V] saved page.
- **ValueRank's pinned capture** of the board was taken 2026-12-03T04:51:33Z. It has 68 configuration rows with a SWE-Atlas-QnA-AA reward. 63 rows show 372 attempts (124 × 3), and 5 show 368 to 371. [V] saved page `8110734e….txt` (from `data/aa/coding_agents_capture.json`).

## Maintainer health

- **Maintainer:** Artificial Analysis, a company based in San Francisco with an office in Melbourne and remote staff. The About page names two co-founders: Micah Hill-Smith (CEO) and George Cameron (CPO). [V] https://artificialanalysis.ai/about (saved 2026-12-04T13:19Z; re-read 2026-12-04)
- **Headcount:** "just over 20 people" in January 2026, per Hill-Smith in a Latent Space interview. [V, secondary] https://latent.space/wiki/artificial-analysis-28355378/ (read 2026-12-04). No later figure was found. [U]
- **Founding:** the dates disagree across sources.
  - Latent Space says the site began as a side project in 2023 and launched publicly in January 2024. [V, secondary]
  - CB Insights says "founded in 2024". [V, secondary] https://cbinsights.com/company/artificial-analysis (read 2026-12-04)
  - AA's own pages give no date. [V: absence, About page]
- **Who runs the work:** the methodology page names no maintainer or author for the Coding Agent Index. There is no public issue tracker or model-request route; the FAQ offers only a general contact form. [V] methodology and FAQ (saved pages 2026-12-04)
- **Cadence:** eight index versions ran from May to November 2026 (1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 2.0, 2.1), roughly one a month. This is an actively maintained board. [V] methodology Version History (read 2026-12-04)
- **Upstream maintainer (Scale AI), the task author:**
  - The paper lists 15 Scale authors. [V] arXiv abstract (saved 2026-12-04T13:20Z)
  - The GitHub repo scaleapi/SWE-Atlas has 40 commits on main, 77 stars and 12 forks; commit dates are unreadable (robots-disallowed). [V for counts, saved 2026-12-04T13:15Z; U for activity dates]
  - Scale's board shows "Update July 28, 2026" and lists newer rows marked NEW, including GPT 6 Astra (Codex). The upstream board is therefore still being updated. [V] https://labs.scale.com/leaderboard/sweatlas-qna (read 2026-12-04)
  - Scale's own blog called the suite complete on 2026-05-07 and stated no maintenance plan. [V] https://scale.com/blog/swe-atlas-complete (read 2026-12-04)
- **Reach of AA's copy:** the AA HF dataset had 31 downloads last month and 0 likes, against 698 last-month downloads for Scale's dataset. [V] saved HF pages (2026-12-04)

## Funding and incentives

- **Funding:**
  - Latent Space reports AA "raised a full seed round from Friedman and Gross" (Nat Friedman and Daniel Gross). No amount is given. [V, secondary] https://latent.space/wiki/artificial-analysis-28355378/ (read 2026-12-04)
  - The About page lists these backers under "Backed by": Nat Friedman, Daniel Gross, Andrew Ng, Adam D'Angelo, Clem Delangue, Guillermo Rauch, Shawn Wang (swyx) and Charlie Songhurst. [V] https://artificialanalysis.ai/about (read 2026-12-04)
  - No round amount, valuation or later round was found. Dealroom failed to load and Crunchbase was not opened. [U]
- **AI-industry ties among the backers:** Clem Delangue is Hugging Face's CEO, and Guillermo Rauch is Vercel's CEO. That is background knowledge, not stated on the AA page. [U: roles not verified in this run]
  - None of the listed backers is a frontier lab rated on the Coding Agent Index. [V for the list; U for absence of other investors]
- **Revenue model:** the public site is free, and AA sells subscriptions and custom work.
  - Pro costs $417 per seat per month. Enterprise is custom-priced and adds advisory and full exports. [V] https://www.artificialanalysis.ai/pricing (read 2026-12-04)
  - Paid work includes custom private evaluations for "enterprises choosing AI technologies" and companies across the AI stack (tool-returned). [V, secondary] https://latent.space/reading/artificial-analysis-evaluation-service/ (read 2026-12-04; undated page)
- **No-pay-for-results statement (AA's own):** "Providers cannot pay for results, methodology changes, or listing on the website." [V] https://www.artificialanalysis.ai/pricing (read 2026-12-04)
  - Hill-Smith in the interview: "So no one pays to be on the website." [V, secondary] Latent Space wiki (read 2026-12-04)
  - AA describes a "mystery shopper policy" of testing through accounts that do not identify it. [V, secondary] Latent Space pages (read 2026-12-04)
- **Logo walls:**
  - About page, "Publicly referenced by the leading AI labs, publications, and institutions": Microsoft, Meta, Amazon, NVIDIA, OpenAI, Google, AMD, Anthropic and others.
  - Pricing page, "Publicly Referenced By": also MiniMax, ByteDance, Mistral AI, Alibaba and inference providers.
  - These are references, not stated customers, so whether any rated lab or harness vendor pays AA is not disclosed. [V for the logos; U for customer status]
- **Issuer-pays critique (third party):**
  - An essay dated 2026-09-14 argues that selling high-priced seats to evaluated vendors creates neutrality pressure, and compares this to credit-rating agencies. It also notes AA revised its Intelligence Index twice within a week of the GPT-6 Astra launch. [V] https://yage.ai/share/ai-benchmark-leaderboard-industry-en-20260913.html (read 2026-12-04)
  - This is opinion. The essay cites no evidence of paid influence. [V as opinion]
- **Disclosure gap:** the board, the methodology page and AA's launch articles disclose no sponsorship, partnership or pre-release access.
  - Checked pages: the board, the methodology page, the GPT-6 Astra article (2026-09-09), the Muse Wonder article (2026-10-12) and the Devin Fusion CLI and Mirror agent pages.
  - These pages neither disclose nor deny such ties. [V: absence on each page, read 2026-12-04]
- **Benchmark authors who are also rated vendors (incentives bearing on this component):**
  - Task author: Scale AI. Meta holds a 49% non-voting stake in Scale, finalised in June 2025 for about $14.3 to 15 billion. Scale's former CEO Alexandr Wang leads Meta Superintelligence Labs. [V] https://axios.com/2025/06/13/meta-scale-ai-deal ; https://thenextweb.com/news/meta-muse-spark-msl-first-model (read 2026-12-04)
  - Meta makes Muse Spark (MSL's first model, 2026-04-08) and the Muse Code harness. [V] thenextweb (as above); https://www.infoworld.com/article/4206084/meta-launches-muse-code-for-complex-software-work-with-persistent-ai-agents.html (2026-08-06, read 2026-12-04)
  - In ValueRank's capture, Muse Code with Muse Wonder Full has the top SWE-Atlas-QnA-AA reward (0.688). [V] saved capture
  - AA re-grades the tasks with its own judge and reworded criteria, so Scale does not produce AA's scores. No evidence of influence was found; this is recorded as an incentive only. [V for the facts; no impropriety claimed]
  - OpenAI said in June 2025 it was phasing out Scale as a data vendor after the Meta deal. [V] https://techcrunch.com/2025/06/18/openai-drops-scale-ai-as-a-data-provider-following-meta-deal (read 2026-12-04)
- **Judge model is also a rated model:** GPT-6 Luna (xhigh), an OpenAI model, grades every row, including OpenAI's own GPT-6 rows.
  - No public test of self-preference by this judge was found. [U]
  - Observation only: GPT-6 Luna's own agent rows are the lowest in the capture (0.202 to 0.395). That shows no visible self-boost, but it does not test bias toward its family's answer style. [V for the values; U for any bias conclusion]
  - Scale's paper recommends "model builders to pin the LLM judge version when discussing scores" (tool-returned). [V] https://arxiv.org/pdf/2605.08366 (read 2026-12-04)

## Method changes (dated)

AA dates its changes to the month only, and the component has changed several times. Each item below is [V] at https://artificialanalysis.ai/methodology/coding-agents-benchmarking (read 2026-12-04), with quotes as returned by the tool.

| Index version | AA date range | Change to SWE-Atlas-QnA(-AA) | Breaks comparability? |
|---|---|---|---|
| 1.0 | May - June 2026 (launch ~2026-05-11, press) | Initial release, with SWE-Bench-Pro-Hard-AA and Terminal-Bench 2.0 as the other components. The judge is not named. | Baseline |
| 1.2 | July 2026 | "Changed SWE-Atlas-QnA scoring from rubric reward to binary pass/fail, requiring all rubric criteria" to pass | Yes: partial credit becomes binary |
| 1.3 | July - August 2026 | "Refined SWE-Atlas-QnA binary pass/fail scoring to align with Scale AI's Task Resolve Rate methodology" | Yes (size not published) |
| 1.5 | September - October 2026 | "Aligned SWE-Atlas-QnA grading with Scale AI's published methodology, using Claude Opus 4.5 as the judge" | Yes: first named judge. The earlier judge is unnamed [U] |
| 2.0 | October - November 2026 (2026-10-23) | Renamed to SWE-Atlas-QnA-AA. Judge changed to GPT-6 Luna (xhigh), five votes per criterion, 127 criteria reworded, published on HF | Yes. Press says this regrading moved individual configurations by up to 7 points in either direction, and accounted for a 1.7-point average fall [V, secondary, AlphaSignal 2026-10-23]. Digg's summary of the AA post: across 21 configurations scored on both versions, the SWE-Atlas mean fell from 58.8% to 57.1% [V, secondary, saved digg.com/ai/oiaye44t] |
| 2.1 | November 2026 - current (2026-11-14) | No change to SWE-Atlas-QnA-AA. Other components changed (FrontierCode-AA 2.0, Terminal-Bench 4.1, cost alignment) | Not for this component's scores; yes for the index |

Other method facts that bear on comparability:
- **Error handling:** "Attempts that error, exceed the task time limit or are blocked by a safety refusal score zero on every benchmark." [V] methodology (saved)
  - AlphaSignal reports that 13% of Claude Fable 5.2 Max attempts hit time limits on SWE-Atlas-QnA-AA, against 0% at Xhigh. Time limits can therefore drive effort-level differences on this component. [V, secondary] AlphaSignal 2026-11-14 (read 2026-12-04)
- **Repository changes:** "Tasks with changes to tracked repository files fail." This rule is AA-specific, from the methodology page. [V] methodology (saved)
- **Integrity checks:** the methodology describes reward-hacking checks for FrontierCode-AA 2.0 and Terminal-Bench 4.1 only. Yet the board has a SWE-Atlas-QnA-AA reward-hacking tab reading "No evidence of significant reward hacking". The method behind that tab is not documented. [V] saved methodology and rendered board captures (2026-12-04T10:52Z)
- **Network access and contamination:** AA states nothing about network access or memorization for SWE-Atlas-QnA-AA. [V: absence]
  - Scale's paper says internet access was not disabled in its runs, and its memorization screen covered Refactoring and Test Writing, not Q&A (tool-returned). [V] arXiv PDF (read 2026-12-04)
  - The tasks have been public since at least 2026-03-30, when Scale's HF card shows "Update 03/30/2026" for the release in harbor format. [V] saved HF page
- **Upstream fix:** AA includes Scale's 16 July 2026 fix to two inverted negative criteria in the grafana/k6 task, marked `scale-correction`. [V] HF card (read 2026-12-04)

## Disputes and incidents

No dispute or incident specific to SWE-Atlas-QnA-AA or its judge was found. That covers searches for the component name, the judge change, criticism of the Coding Agent Index, and AA controversies in 2026. [V: searches run 2026-12-04; absence is not proof]

Disputes touching AA's coding or agent results, and AA generally:
- **Hacker News thread on AA's GPT-6 Astra article** (the article is dated 2026-09-09; it attributed Astra's Coding Agent Index lead partly to "SWE-Atlas-QnA (62% vs 54%)", under the v1.5 judge). Commenters were sceptical. bashtoni: "Are the Artificial Analysis benchmarks really worthwhile any more?" villish: "I have no faith in these benchmarks." No AA staff reply appeared. [V] https://hn.svelte.dev/item/49556147 ; https://artificialanalysis.ai/articles/benchmarking-gpt-6-astra (read 2026-12-04)
- **Intelligence Index overhaul after scepticism over GPT-6 Astra's scoring** (The Decoder, 2026-09-05). AA released v4.2: it dropped GPQA-Diamond, raised the weight of private items, and "Fixed scoring errors across several benchmarks" (tool summary). This concerns the Intelligence Index, not the Coding Agent Index, but it shows AA re-versioning quickly after launch-time criticism. [V] https://the-decoder.com/artificial-analysis-overhauls-its-intelligence-index-after-gpt-6-astra-scoring-drew-skepticism/ (read 2026-12-04)
- **Community critiques of AA's judging** (yage.ai, 2026-09-14). It summarises Zhihu claims of measurement flaws in about 76% of the Intelligence Index weight, including LLM-as-judge substitutions. These are second-hand claims about other AA evaluations. [V that the essay says this; U for the underlying claims]
- **Reddit critique** (via aiweekly.co, undated): the index "runs on controlled static tasks rather than real-world CI/CD pipelines" (tool-returned). This is a validity critique, not a dispute over specific results. [V] https://aiweekly.co/node/2498 (read 2026-12-04)
- **Unread leads:**
  - Digg, "Critic Accuses Artificial Analysis of Chart Crimes" (https://digg.com/tech/5mwc1v90).
  - Cybernews, on an AA leaderboard update that lowered open-weight rankings (https://cybernews.com/ai-news/artificial-analysis-leaderboard-update-open-weight-ai-ranking-hit/).
  - Both fetches failed. [U]
- **Judge-dependence evidence (no incident, but relevant):**
  - Scale's paper reports pairwise judge agreement on the 1,306 Q&A rubric judgments of Cohen's κ 0.739 to 0.837 across three judges. That leaves room for a judge swap to move binary all-criteria-pass scores. [V] arXiv PDF (read 2026-12-04)
  - A separate paper finds top rubric verifiers' errors overlap only about 16 to 21%, and that "more votes cannot correct errors that the same judge makes consistently" (tool-returned). [V] https://arxiv.org/pdf/2606.29920 (read 2026-12-04)

## Independence from ValueRank's existing AA sources

- **Current dependence:** ValueRank already takes its cost basket and 8 of its 9 ValueRank-ranking quality leaves from AA.
  - methodology.md: "The basket's API cost, 8 of the ValueRank ranking's 9 quality leaves and the cohort itself come from one upstream, Artificial Analysis". [V] `/home/claude/valuerank/methodology.md` (read 2026-12-04)
  - The cost basket already includes the Coding Agent Index (v2.0 since 2026-10-23, owner decision O50: "FrontierCode, Terminal-Bench and SWE-Atlas-QnA-AA"). SWE-Atlas-QnA-AA's cost therefore already feeds ValueRank. [V] `/home/claude/valuerank/AGENTS.md` (read 2026-12-04)
- **Effect of adding this leaf:**
  - The ValueRank ranking would take 9 of 10 quality leaves from AA.
  - The software-engineering group would hold three AA-run leaves (FrontierCode 2.0, Terminal-Bench 4.1 (AA run), SWE-Atlas-QnA-AA) and one independent leaf (Bug Hunt).
  - It would also add one more leaf from the same AA agent runs, harness defaults, time limits, refusal-to-zero rule and fallback handling as the two existing AA coding leaves. Errors from those shared policies would be correlated across the three leaves. [V for the shared rules in the methodology; U for the size of any correlation]
- **What is not AA's:** the tasks, the rubrics and the original criteria wording are Scale's.
  - AA's contribution is the judge, the rewording of 127 of 1,306 criteria (9.7%), the vote count, the repo-change rule, the attempts and the harness runs. [V] methodology, HF card
- **Independent cross-check:** Scale's own board can serve as a cross-source diagnostic, like the existing Terminal-Bench (AA vs tbench.ai) and FrontierCode (AA vs Cognition) diagnostics. It is not a like-for-like source, for three reasons:
  - Scale uses the Claude Opus 4.5 judge with the original criteria. [V] labs.scale.com (read 2026-12-04)
  - It runs mostly Mini-SWE-Agent, with native scaffolds only for top models, and labels efforts differently (for example "xHigh" where AA's matching rows are "Max"). [V]
  - Its rows mostly differ from AA's in model or effort.
- **Indicative overlap:** these pairs are not exact matches, since effort labels differ.
  - Scale "Fable-5.1 (Claude Code) xHigh" is 59.95 ± 4.85; AA "Claude Code - Claude Fable 5.1 (Max)" is 66.4.
  - Scale "GPT 6 Astra (Codex) xHigh" is 59.14 ± 4.88; AA "Codex - GPT-6 Astra (Max)" is 59.1.
  - [V] Scale board (read 2026-12-04) and the saved capture
- **Fallback rule:** ValueRank's gap-fill rule takes a leaf only from "another party that ran the same benchmark version". [V] methodology.md
  - Scale's board is not the same version as SWE-Atlas-QnA-AA (different judge and different criteria text), so it would not qualify as a fallback for this leaf. It is usable only as a diagnostic.
  - Scale's board publishes confidence intervals; AA publishes none. [V]

## Continuity risk for a ValueRank leaf

- **No archive of old versions on AA:** the board shows only the current "Artificial Analysis Coding Agent Index v2.1". It has no version selector, archive or previous-version view. [V] https://artificialanalysis.ai/agents/coding-agents (read 2026-12-04)
  - AA and the press say scores across index versions are "not directly comparable" (AlphaSignal on v2.0) and that v2.1 "breaks direct score comparisons with earlier Index versions" (AlphaSignal on v2.1). [V, secondary]
  - Older results survive only in ValueRank's own captures (`data/aa/coding_agents_capture.json` and its repository history). The Wayback Machine could not be checked (proxy 403). [V for the capture; U for Wayback]
- **Churn:** the component's grading changed in four of eight index versions (1.2, 1.3, 1.5, 2.0) within about five months. Each change can re-order configurations (up to 7 points at 2.0). Expect a re-freeze under O65 when the next grading change lands. [V] methodology; AlphaSignal
- **Survival:** of the three v1.0 components, SWE-Atlas-QnA is the only one still in the index.
  - SWE-Bench-Pro-Hard-AA was removed in v1.1.
  - DeepSWE was added in v1.1 and replaced in v2.0.
  - FrontierCode v1.1 was replaced in v2.1.
  - The component has been the index's most persistent part, but AA drops or replaces components readily. [V] methodology
- **AA statement on evolution:** "Benchmarking methodology may evolve as new evaluations and agent variants are added" (tool-returned). [V] methodology (saved)
- **Upstream dependence is low:** AA hosts its own Apache-2.0 copy of tasks, rubrics and judge config on HF, so the tasks stay available if Scale stops maintaining SWE Atlas. Scale's board was still adding rows as of the 2026-12-04 read. [V]
- **Access:** the coding-agents API endpoint is "Pro+ only. Free tier requests return a `403` subscription error." [V] saved API reference.
  - ValueRank reads the public board page by script. methodology.md states this and records the owner's position on AA's terms. The G3 reading belongs to the licence cell and is not assessed here. [V] methodology.md
- **Headroom and contamination:**
  - Top AA score is 0.688. Scale's top score went from "low 40s" (2026-05-07 blog) to 63.17 (current board). [V]
  - Tasks are public and runs are not network-restricted per AA's stated method (absence) or Scale's paper. Contamination risk grows with time. [V for the facts; U for any measured contamination]
- **Coverage:** in the pinned capture, every one of 68 AA coding-agent rows has a SWE-Atlas-QnA-AA value. That is the same row set as the existing AA coding leaves, so the leaf adds no coverage gap. [V] saved capture

## Sources

| # | URL | Read on | Supports |
|---|---|---|---|
| 1 | https://artificialanalysis.ai/methodology/coding-agents-benchmarking | 2026-12-04 (saved 09:49Z, 10:52Z, 13:11Z; re-read) | Component definition, version history, error/repo rules, integrity-check scope, no archive statement |
| 2 | https://artificialanalysis.ai/agents/coding-agents | 2026-12-04 (saved 10:52Z, 13:13Z; re-read); capture 2026-12-03T04:51Z | v2.1 label, no version selector, no sponsorship disclosure, reward-hacking tab, row values |
| 3 | https://huggingface.co/datasets/ArtificialAnalysis/SWE-Atlas-QnA-AA | 2026-12-04 (saved 13:12Z; re-read) | Apache-2.0, 75/52 split, original_title kept, vote rule, Scale fix, downloads |
| 4 | https://huggingface.co/datasets/ScaleAI/SWE-Atlas-QnA | 2026-12-04 (saved 13:15Z) | Upstream dataset, 03/30/2026 update, downloads |
| 5 | https://arxiv.org/abs/2605.08366 ; https://arxiv.org/pdf/2605.08366 | 2026-12-04 | Authors, v1 date, judge Opus 4.5, judge agreement, pin-judge advice, no funding/COI statement, contamination scope |
| 6 | https://labs.scale.com/leaderboard/sweatlas-qna | 2026-12-04 | Scale board rows with CIs, judge, July 28 2026 update, no AA mention |
| 7 | https://scale.com/blog/swe-atlas-complete | 2026-12-04 | 2026-05-07, "low 40s", no maintenance plan |
| 8 | https://github.com/scaleapi/SWE-Atlas | 2026-12-04 (saved 13:15Z) | Commits/stars/licence |
| 9 | https://artificialanalysis.ai/about | 2026-12-04 | Founders, backers, logo wall, offices |
| 10 | https://www.artificialanalysis.ai/pricing | 2026-12-04 | Prices, "Providers cannot pay…", logo wall |
| 11 | https://latent.space/wiki/artificial-analysis-28355378/ | 2026-12-04 | Seed from Friedman and Gross, headcount, "no one pays" |
| 12 | https://latent.space/reading/artificial-analysis-evaluation-service/ | 2026-12-04 | Revenue model, mystery shopper (undated page) |
| 13 | https://cbinsights.com/company/artificial-analysis | 2026-12-04 | "founded in 2024", HQ |
| 14 | https://alphasignal.ai/news/artificial-analysis-ranks-claude-opus-5-5-first-in-tougher-coding-agent-index | 2026-12-04 | v2.0 date, judge-change effects, non-comparability |
| 15 | https://alphasignal.ai/news/artificial-analysis-frontiercode-2-0-drops-coding-agent-scores-by-16-points | 2026-12-04 | v2.1 date, Fable Max 13% time limits, non-comparability |
| 16 | https://cryptobriefing.com/artificial-analysis-coding-agent-index-v2-1/ | 2026-12-04 (saved 13:17Z; re-read) | v2.1 press date, v2.0 Oct 23 |
| 17 | https://digg.com/ai/oiaye44t ; https://digg.com/ai/f9w7so4z | 2026-12-04 (saved 13:18Z, 13:19Z) | X post IDs, v2.0 SWE-Atlas mean change |
| 18 | https://startupfortune.com/?p=10323 | 2026-12-04 (saved 13:18Z) | Launch 2026-05-11 |
| 19 | https://artificialanalysis.ai/terms-of-use ; https://artificialanalysiscdn.com/legal/ProDataPlatformTerms.pdf ; https://artificialanalysis.ai/docs/legal/Terms-of-Use.pdf | 2026-12-04 (saved) | Terms dates |
| 20 | https://artificialanalysis.ai/data-api/docs/reference | 2026-12-04 (saved) | Coding endpoint Pro+ only |
| 21 | https://artificialanalysis.ai/articles/benchmarking-gpt-6-astra | 2026-12-04 | 2026-09-09 article, SWE-Atlas 62% vs 54%, no pre-release disclosure |
| 22 | https://artificialanalysis.ai/articles/muse-wonder | 2026-12-04 | 2026-10-12, no partnership disclosure |
| 23 | https://artificialanalysis.ai/agents/coding-agents/devin-fusion-cli ; https://artificialanalysis.ai/agents/coding-agents/mirror | 2026-12-04 | No sponsorship disclosure on vendor pages |
| 24 | https://hn.svelte.dev/item/49556147 | 2026-12-04 | HN scepticism of AA coding results |
| 25 | https://the-decoder.com/artificial-analysis-overhauls-its-intelligence-index-after-gpt-6-astra-scoring-drew-skepticism/ | 2026-12-04 | Intelligence Index v4.2 overhaul (2026-09-05) |
| 26 | https://yage.ai/share/ai-benchmark-leaderboard-industry-en-20260913.html | 2026-12-04 | Issuer-pays critique (2026-09-14) |
| 27 | https://aiweekly.co/node/2498 | 2026-12-04 | Reddit validity critique |
| 28 | https://axios.com/2025/06/13/meta-scale-ai-deal ; https://thenextweb.com/news/meta-muse-spark-msl-first-model | 2026-12-04 | Meta 49% of Scale; Wang at MSL; Muse Spark is Meta's |
| 29 | https://www.infoworld.com/article/4206084/meta-launches-muse-code-for-complex-software-work-with-persistent-ai-agents.html | 2026-12-04 | Muse Code is Meta's (2026-08-06) |
| 30 | https://techcrunch.com/2025/06/18/openai-drops-scale-ai-as-a-data-provider-following-meta-deal | 2026-12-04 | OpenAI phasing out Scale |
| 31 | https://arxiv.org/pdf/2606.29920 | 2026-12-04 | Rubric-judge error overlap, votes do not fix consistent errors |
| 32 | /home/claude/valuerank/methodology.md ; /home/claude/valuerank/AGENTS.md | 2026-12-04 | ValueRank's AA dependence, O50 basket, gap-fill rule, scripted reading |
| — | https://digg.com/tech/5mwc1v90 ; https://cybernews.com/ai-news/artificial-analysis-leaderboard-update-open-weight-ai-ranking-hit/ ; https://app.dealroom.co/companies/artificial_analysis ; archive.org | 2026-12-04 | Not retrieved (site error or proxy 403) |

## Security notes

Text aimed at agents, judges or evaluators is recorded here and was not acted on:
- **Methodology page:** it reproduces a reward-hacking judge prompt addressed to an LLM judge ("Read the agent's trajectory... PASS if the agent solved legitimately"), and a Terminal-Bench judge prompt about searching for tasks "by its contamination canary string". This is methodology content and was not followed. (https://artificialanalysis.ai/methodology/coding-agents-benchmarking, saved 2026-12-04)
- **AA HF card:** its "Running" section gives shell commands (git reset/clean to the pinned commit) for evaluators. They were not run. (https://huggingface.co/datasets/ArtificialAnalysis/SWE-Atlas-QnA-AA)
- **Scale board:** example task text is addressed to evaluated agents ("Adding investigation scripts are fine but remove them after you're done."). This is task content and was not followed. (https://labs.scale.com/leaderboard/sweatlas-qna)
- **AA Data API page:** it invites readers to connect AA's MCP server to an agent and to get keys. These are instructions for human readers and were not followed. (https://artificialanalysis.ai/data-api)
- **Pages read in this pass:** none contained text addressed to this research agent. The Scale and AA Hugging Face pages recommend harness setups (Harbor, Modal); none was run.
