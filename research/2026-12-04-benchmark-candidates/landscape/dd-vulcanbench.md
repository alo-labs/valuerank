# Due diligence: VulcanBench (finalist)

Scope: due diligence for the Rigorous solution-research run. It covers maintainer health, funding, method changes, disputes and incidents. It informs the practical notes of the report only and never a rating. The candidate leaf is VulcanBench Frontier v4 as a quality leaf at exact reasoning effort.

Labels: **[V]** means verified, with the URL given beside it (saved page text in `pages/vulcanbench/` or a fetch made today). **[U]** means unverified: a secondary source only, a summariser extract, or not reproducible from what could be read. Quotes are verbatim and at most 30 words. Model names are the rated models' names as the board shows them.

## Snapshot (2026-12-04)

| Item | Value | Status |
| --- | --- | --- |
| Board | VulcanBench Frontier v4, "current suite". "Updated 2026-11-24 · 23 tasks · 21 models · 100 model×effort columns · 2267 runs · v4 suite" | [V] https://vulcanbench.com/leaderboard.html (byte-identical to VulcanBenchCOM@5a64399; a raw fetch today still shows "Updated 2026-11-24") |
| Suite pin | `coding-intelligence-index-v4`, suite.json version 2.0.0; suite.lock.json `"frozen_at": "2026-10-05"`; called VulcanBench-SWE v4 until 2026-09-18 | [V] https://raw.githubusercontent.com/morganlinton/VulcanBench/main/tasks/coding-intelligence-index-v4/suite.lock.json, .../suite.json |
| Harness | github.com/morganlinton/VulcanBench, Apache-2.0, latest release v0.10.0 (2026-10-30T15:32:15Z). Five releases in all: v0.1.0 2026-06-20, report-2026-07 2026-07-01, v0.6.0 2026-07-06, v0.9.0 2026-10-23, v0.10.0 2026-10-30 | [V] https://github.com/morganlinton/VulcanBench/releases (built-in browser capture) |
| Harness HEAD | b5945bc, 2026-12-04T04:16:15Z, "Code quality v3.34 for Amazon Ergo ..." | [V] inventory/vulcanbench.json (from the clone made in the inventory pass); GitHub page shows the same commit |
| Site repo | github.com/morganlinton/VulcanBenchCOM, HEAD 5a64399 (2026-11-24T15:58:15Z); package.json `"license": "UNLICENSED"` | [V] https://raw.githubusercontent.com/morganlinton/VulcanBenchCOM/main/package.json; inventory |
| Combined score | 50% functional, 8.5% lint and complexity, 8.5% security, 33% Code quality (model-judged) | [V] https://vulcanbench.com/methodology.html |
| Not yet on board | Amazon Ergo Frontier v4 column (runs 2026-12-01 to 2026-12-03, judged under v3.34) | [V] https://raw.githubusercontent.com/morganlinton/VulcanBench/main/docs/DECISIONS.md |
| Frontier v5 | Release 2.0.1 locked (2026-11-28). Launch sweeps began 2026-11-27/29. No Frontier v5 page is in the live sitemap today | [V] DECISIONS.md; https://raw.githubusercontent.com/morganlinton/VulcanBenchCOM/main/sitemap.xml (fetched 2026-12-04; no `frontier-v5` path) |

## Maintainer health

- **Single maintainer.** [V] llms.txt: "VulcanBench is run by Morgan Linton, Cofounder and CTO of Bold Metrics." (https://vulcanbench.com/llms.txt). The blog names him as author, and its JSON-LD names him as founder (https://vulcanbench.com/blog/01-why-i-started-vulcanbench.html). DECISIONS.md records every method decision as made by "the owner, in chat".
- **Bus factor is 1.** [V] The v0.10.0 release lists "Contributors: morganlinton" (releases page). The repo shows "Watch 1. Fork 12. Star 103." (https://github.com/morganlinton/VulcanBench, browser capture 13:52Z). Outside contributors are few. 7 issues, mostly from two outside accounts (evalstate and sudo-ai-git) (https://github.com/morganlinton/VulcanBench/issues?q=is%3Aissue). 4 PRs by non-owners: 3 open, 1 closed, authors not readable (pulls page). All runs execute on one owner machine, a "Mac Studio" (DECISIONS 2026-10-30, "one Docker-heavy job at a time on the Mac Studio"). Several fixes depend on local files: "Their agent streams are not on this machine" (DECISIONS 2026-09-23).
- **Bylines.** [V, partial] Recent Frontier v4 report pages carry a "Morgan Linton" byline, for example "November 24, 2026 · Morgan Linton · 115 runs" (https://vulcanbench.com/benchmarks/swe-v4-gpt62-astra-v333.html). 10 of the 23 saved swe-v4 pages have a byline in their text; the older ones have none. **[U]** The brief's claim that Linton is "credited with all 19 board updates" could not be reproduced from the saved texts.
- **Cadence is high and recent.** [V] The RSS feed has 50 items dated 2026-06-30 to 2026-11-24 (https://vulcanbench.com/feed.xml). DECISIONS.md has dated entries from 2026-09-13 to 2026-12-03, often several a day; the adjudicator header counted 118 dated headings. The harness HEAD is from 2026-12-04. The GitHub page shows "962 Commits" (browser, 13:52Z). An earlier web-fetch extract said 393 (09:59Z). The browser figure is the more reliable one; the gap is noted, not resolved.
- **AI-agent commits and operation.** [V] The latest commit is shown as "morganlinton and claude" (https://github.com/morganlinton/VulcanBench). The repo carries `AGENTS.md`, `CLAUDE.md`, `.claude/` and `.cursor/rules` (same page). DECISIONS.md is written for agents: "Agents working on the harness or on sweeps should read the entries that touch their area" (DECISIONS header). It refers to an agent "lead" that proposes and an owner who decides. For example: "The lead asked ... the owner answered in chat on 2026-11-29" (DECISIONS 2026-11-29). The site repo's AGENTS.md tells coding agents to keep "the current preview PR unmerged until the user approves a merge" (https://raw.githubusercontent.com/morganlinton/VulcanBenchCOM/main/AGENTS.md). **[U]** The share of commits written by agents could not be counted: git history was not readable in this session.
- **Self-description.** [V] "I am not an expert, and I don’t want anyone to mistake me for one." (blog post 01, 2026-09-02).

## Funding and incentives

- **Who pays for runs: the owner, mostly on consumer subscriptions, not API keys.** [V]
  - Claude: "Claude Fable 5.2 runs on the owner's Claude Ultra subscription only: no API and no usage credits." (DECISIONS 2026-11-29).
  - Gemini: "the owner's Google AI Pro plan" (DECISIONS 2026-11-19, Gemini 4 Neon entry).
  - Amazon Ergo: "the owner's Kiro Pro plan through Kiro's Google sign-in, not an API key". The owner moved to Kiro Pro+ on 2026-12-01 (DECISIONS 2026-12-01).
  - GPT: the GPT columns ran on ChatGPT Pro. GPT-6.2 Sol and Astra ran on a login that reported "plan prolite" (https://vulcanbench.com/leaderboard.html notes *** and ‡‡‡).
  - Consequence: quota windows set the pace of runs and limit what gets measured. Fable 5.2 Max first returned "You've reached your Fable limit" (DECISIONS 2026-11-10). On Frontier v5, "About one whole Fable run fits in one weekly window" (DECISIONS 2026-11-29).
- **Spend limits shape coverage.** [V] The Frontier v5 release 1 record lists Claude Opus 5.5 as not run "because the owner declined the cost of the 21 Opus attempts" (DECISIONS 2026-11-10). This is the "Claude spend is stopped" that ROLLOUT.md cites. It was partly lifted later: "This narrows the 2026-11-10 stop on Claude spend to these runs; every run still needs the owner's go-ahead." (DECISIONS 2026-11-19). So the brief's "Claude spend is stopped" is accurate for 2026-11-10 to 2026-11-19 and stale after that.
- **Revenue lines.**
  - Voluntary GitHub Sponsors [V]: "VulcanBench is free and stays free." and "sponsoring helps cover the compute behind every run" (https://vulcanbench.com/support.html). **[U]** The sponsor count and amounts are unknown; the GitHub Sponsors page was not readable.
  - Paid private evaluations for labs and teams [V]: "A focused single-model engagement starts in the low four figures" (https://vulcanbench.com/benchmark-your-model.html).
  - A planned subscriber "Eval suite builder", waitlist only [V] (https://vulcanbench.com/eval-suite-builder.html).
  - The blog says "Soon companies started reaching out asking me to do what I had done for our team" (blog post 01).
- **Conflict-of-interest controls as stated.** [V]
  - Paid lab evaluations: "Money buys the measurement and the report, never placement, and never a favorable grade." A paid evaluation reaches the public board only if the lab chooses to publish it and it ran under the public method (benchmark-your-model.html).
  - Provider ties: "VulcanBench is an independent evaluation harness and is not affiliated with, sponsored by, or endorsed by any model provider." (https://raw.githubusercontent.com/morganlinton/VulcanBench/main/README.md).
  - **[U]** No list of commissioned clients is published, so whether any rated lab has paid for an evaluation cannot be checked.
- **Model judges come from rated labs.** [V] Code quality (33% of the headline) is judged by Muse Spark 1.3 (Meta) and Grok 4.6 (xAI). Where a judge's lab is the one being rated, the seat is swapped: "The scored panel never includes a model from the lab whose submissions it grades" (methodology). The board then flags such columns as "not strictly comparable" (leaderboard.html notes ◊, §§).
- **Maintainer's employer.** [V] Linton is CTO of Bold Metrics, an apparel-sizing AI company (blog post 01). It is a buyer of models, not a model vendor. No vendor tie was found. **[U]** Nothing was found either way on equity or advisory ties to model labs.

## Method changes (dated; ⚠ marks a break in comparability)

| Date | Change | Source |
| --- | --- | --- |
| 2026-08-29 | Frontier v4 lifecycle adopted ("following Terminal-Bench 4.0"); flat 10-hour task bound; contamination canary added | [V] CHARTER.md; DECISIONS 2026-10-06 (canary commit b510137d) |
| 2026-09 (month) | ⚠ Combined-score weights changed from 50/15/15/20 to 50/8.5/8.5/33. "Reports published before September 2026 used a 20% Code quality weight with a 50/15/15/20 split and are not rewritten" | [V] https://vulcanbench.com/methodology.html |
| 2026-09-13 | Frontier v4 timeout lowered from 10 h to a flat 3 h (10800 s). The charter says earlier runs "stay comparable" because none was bound below 3 h | [V] CHARTER.md; DECISIONS 2026-09-13 |
| 2026-09-16 | "ultra" effort is blocked for every model, so the board runs Low to Max only | [V] DECISIONS 2026-09-16 |
| 2026-09-18 | Renamed from VulcanBench-SWE v4 to VulcanBench Frontier v4 | [V] suite.json display_name; feed.xml |
| 2026-09-24 | Claude Code refusal fallback left ON, and columns labelled "(with fallback)". A fallback-off experiment was archived | [V] DECISIONS 2026-09-24 |
| 2026-10-05 | Sweeps run from tagged worktrees. "Frontier v4 is frozen at version 2.0.0." CI fails on lock drift | [V] DECISIONS 2026-10-05 |
| 2026-10-06 | Frontier v4 declared saturated: no new tasks; v4 "keeps running for board comparability until Frontier v5 confirms", then retires | [V] DECISIONS 2026-10-06 |
| 2026-10-06 | `task_hash` now skips local byproducts. The 197 Fable 5.1 and Opus 5 runs from Aug to early Sep stay flagged stale, though the published cards are said to be unaffected | [V] DECISIONS 2026-10-06 |
| rolling | ⚠ The judge protocol is re-versioned per population (v3.4 to v3.34). The panels differ for Grok 4.7, Muse Wonder Full, Reflection Beam, DeepSeek V4.1 Flash and Fable 5.2: "scores from a different panel are not strictly comparable" | [V] leaderboard.html notes; https://vulcanbench.com/llms.txt |
| 2026-11-19 to 11-29 | Frontier v5 redesigned. It pivoted on 2026-11-21 to a grid of worklist environments, with a 30-minute budget per environment, one effort per model (the "highest unblocked"), no Code quality panel at launch, and private golds | [V] https://raw.githubusercontent.com/morganlinton/VulcanBench/main/docs/frontier-v5/ROLLOUT.md; .../PLAN-v6.md (fetched 2026-12-04) |
| 2026-12-02/03 | ⚠ For effort: Kiro stopped offering effort levels for Amazon Ergo mid-sweep. "Ergo is measured as one column at Kiro's default, run without `--effort`" | [V] DECISIONS 2026-12-01, amendment 2026-12-03 |

**Pages that disagree (both checked today):**

- **Time limit.** [V] The methodology page says "Frontier tasks have a ten-hour wall-clock limit." (https://vulcanbench.com/methodology.html). The charter says "Every task carries a flat 3-hour timeout (10800 s)" (CHARTER.md), and the report pages say "a flat 3-hour bound" (for example swe-v4-grok47-cursor-v320.html). The methodology page was not updated after 2026-09-13; the 3-hour bound is what the runs used.
- **LLM judge.** [V] The commissioned-eval page says "No LLM judge, no rubric, no special-casing" (benchmark-your-model.html). The board's headline is "33% Code quality, judged for a human reader by Muse Spark 1.3 and Grok 4.6" (leaderboard.html), and the methodology page says "This is model-based code review, not a human rating." The pages are consistent only if "no LLM judge" refers to functional pass/fail, which hidden tests grade deterministically. The headline combined score does depend on model judges.
- **Stale machine-readable metadata.** [V] leaderboard.json has `"updated": "2026-08-25"` (https://vulcanbench.com/leaderboard.json). The board's JSON-LD still describes "Five frontier models ... 24 model-by-effort columns" (leaderboard.html JSON-LD). Both are stale against the visible board.

## Disputes and incidents

- **Wrong model served on a "Claude Opus 5.5" column, 2026-09-24.** [V] Claude Code's refusal fallback silently moved sessions to Opus 4.8: "the swap went unnoticed until the replies were counted." 27 of 93 Frontier v4 Opus 5.5 runs had at least one Opus 4.8 reply. The owner then chose to keep fallback runs and disclose them, following Artificial Analysis's convention (DECISIONS 2026-09-24). The board keeps "† Fable 5.1 runs include 11 disclosed Opus 4.8 fallbacks across the sweep; they stay in the population." (leaderboard.html). This matters for exact-configuration mapping.
- **Judge harness version not pinned, found 2026-10-08.** [V] "no round ever fixed the Cursor CLI version" for the Grok 4.6 judge. The site now states versions instead of claiming identical binaries. In the same entry, judge protocol files thought lost were recovered from a private backup repo (DECISIONS 2026-10-08).
- **False contamination flags, 2026-09-23.** [V] The integrity audit flagged Claude runs that had read their own CLI logs. After PR #148 the annotation was refreshed "Annotation only: no score, pass@1 or published column changes." (DECISIONS 2026-09-23).
- **Fake zeros, 2026-11-03 (Frontier v5 confirmation, not v4).** [V] The account's subscription access was disabled and the guard missed it: "All 21 trial records carried a zero even though every trial stopped before its first model call. All 21 are void." Fixed in PR #288 (DECISIONS 2026-11-10).
- **Earlier answer-key access, in pre-v4 suites.** [V] "46% of runs fetched their task's source pull request or fix commit" in an initial Cursor sweep, and "46 runs accessed their task's answer key through the filesystem, and all 46 solved." These are kept as historical findings that "motivated separate web and filesystem controls" (https://vulcanbench.com/methodology-notes.html).
- **Solving by disassembly on v4.** [V] "Frontier v4's 23 tasks are all legacy binary parity tasks, and the frontier now solves them by disassembly" (ROLLOUT.md). The disassembly happened in 115 of 115 GPT-6.2 Sol runs and 114 of 115 Fable 5.2 runs. This is disclosed as a weakness of the method, not as cheating.
- **Outside bug reports on fairness.** [V, titles only] Issues from evalstate include "Task (User) Prompt varies between Harnesses" and "Internal Harness receives Task Specific guidance", both open. #38 and #39 on the same theme are closed. A report from sudo-ai-git says the "Declarative functional grader mis-scores every pytest task as 0.0" (issues page). **[U]** Their dates, resolution and effect on Frontier v4 columns were not readable without sign-in.
- **Vendors disputing scores.** [U] None found. Searches for vendor rebuttals, corrections or reward-hacking accusations against VulcanBench returned nothing specific. The aiwiki talk page has "No discussion yet." (https://aiwiki.ai/wiki/vulcanbench/talk).
- **Press and social coverage.** It is thin, mostly about v3, and partly promotional:
  - [V] Crypto Briefing, 2026-07-19: "Grok 4.5 tops VulcanBench coding benchmark with 91% score" (https://cryptobriefing.com/grok-4-5-tops-vulcanbench-coding-benchmark/). It does not name the maintainer and gives no vendor comment.
  - [V] Winzheng, 2026-07-20, tagged "Unverified" (https://www.winzheng.com/en/article/grok-4-5-vulcanbench-coding-lead).
  - [V] Digg item citing an Elon Musk post on X (https://digg.com/tech/js2nozkr).
  - [U] Runtime Wire, 2026-10-13: "VulcanBench founder hits Muse Wonder's usage limits before finishing a benchmark". Only the search-result title was available; the page served an API manifest, not the article (https://runtimewire.com/article/muse-wonder-vulcanbench-usage-limits).
  - [U] BenchLM mirrors Frontier v4 (Fable 5.2 leading at 93.8%) and gives it about 4% of its Coding reference weight (summariser extract of https://benchlm.ai/md/benchmarks/vulcanbench.md).
  - [U] aiwiki.ai has an article summarising the same facts (https://aiwiki.ai/wiki/vulcanbench/raw).

## Continuity risk for a ValueRank leaf

1. **Frontier v4 is saturated and set to be archived.** [V] DECISIONS R9 (2026-11-19): "The Frontier v4 board is archived with a dated note the day the Frontier v5 board launches; after that Frontier v4 runs only on the owner's request." The site does not show v5 yet, and v4 is still labelled "current suite". The live board can therefore stop gaining columns any day. Amazon Ergo (2026-12-01) shows that runs on request still happen.
2. **v4 scores should stay readable.** [V] The methodology says "Historical suites remain available under their recorded versions" and "Task changes require a new version, preserving the earlier version for historical comparisons." The lock is frozen at 2.0.0, and per-report bundles sit in both repos. **[U]** Neither the URL nor the CSV location of an archived v4 board has been announced.
3. **v5 rows will not map onto v4 configurations.** [V]
   - Different tasks: a grid of 12 worklist environments in six languages.
   - Different budget: a 30-minute wall clock against v4's 3 hours.
   - Different metric: units done or pass rate, with no Code quality panel at launch.
   - Different effort coverage: "Three runs per model, at its highest unblocked effort (R24)" (PLAN-v6.md). Full effort curves are promised only "after launch" (ROLLOUT R9).
   - Smaller lineup: GPT-6.2 Sol, Claude Fable 5.2, GPT-6.1 Terra and DeepSeek V4.1 Flash. Fable launches "provisional" at one run (DECISIONS 2026-11-29).
   - "Results from different suite versions, hardware, or harnesses require explicit qualification." (methodology).
   - In short, a leaf at exact reasoning effort would lose its per-effort data at the switch, and v5 would at first cover about four configurations.
4. **Ceiling effect on v4.** [V] GPT-6 Astra passes 23 of 23 at four effort levels, and Fable 5.2 solved all 115 runs (DECISIONS 2026-10-06; leaderboard note ‖‖). The owner's own revisit trigger reads: "the saturation claim is about the models measured here, not about v4 being trivial". At the top, separation comes mostly from the model-judged 33%.
5. **Effort labels are not strictly comparable.** [V] "Effort labels are not calibrated across vendors." (methodology). Some columns cannot exist: there is no Max for Grok 4.7 or Gemini 4 Neon, DeepSeek offers only low/high/max, and Amazon Ergo has a single default column. The configuration is a model in its native harness and CLI version on a consumer plan (leaderboard notes). An exact match to ValueRank configurations has to include the harness and its fallback setting, not just model plus effort.
6. **Plan v5 has already pivoted once in eight days** (2026-11-19 to 2026-11-21) and then had a release swap, 2.0.0 to 2.0.1 [V] (ROLLOUT §4b; DECISIONS 2026-11-28). The launch timing and design are not yet stable.

## Sources (read 2026-12-04)

Saved pages are under `pages/vulcanbench/` (file = sha1 of URL); "raw today" means fetched with curl on 2026-12-04.

- https://vulcanbench.com/leaderboard.html: board pin, combined score, column notes (saved 13:45Z)
- https://vulcanbench.com/leaderboard.json: stale `updated` (saved 13:45Z)
- https://vulcanbench.com/methodology.html: ten-hour text, weights, effort calibration, version rules (saved 13:45Z)
- https://vulcanbench.com/methodology-notes.html: historical access incidents (saved 13:45Z)
- https://vulcanbench.com/benchmark-your-model.html: paid evaluations, "No LLM judge" (saved 13:45Z)
- https://vulcanbench.com/support.html: GitHub Sponsors (saved 13:45Z)
- https://vulcanbench.com/eval-suite-builder.html: subscriber feature (saved 13:45Z)
- https://vulcanbench.com/llms.txt: who runs the site (saved 13:45Z)
- https://vulcanbench.com/blog/01-why-i-started-vulcanbench.html: maintainer background (saved 13:45Z)
- https://vulcanbench.com/blog/03-one-to-three-eval-suites.html: rename (saved 13:45Z)
- https://vulcanbench.com/feed.xml: cadence (saved 13:45Z)
- https://vulcanbench.com/benchmarks/swe-v4-gpt62-astra-v333.html, .../swe-v4-grok47-cursor-v320.html: bylines, 3-hour bound (saved 13:45Z)
- https://raw.githubusercontent.com/morganlinton/VulcanBench/main/docs/DECISIONS.md: decisions log (saved 11:45Z; raw today)
- https://raw.githubusercontent.com/morganlinton/VulcanBench/main/docs/frontier-v5/ROLLOUT.md: v5 plan, disassembly, Claude spend (saved 13:31Z)
- https://raw.githubusercontent.com/morganlinton/VulcanBench/main/docs/frontier-v5/PLAN-v6.md: v5 grid, effort, v4 archive (raw today)
- https://raw.githubusercontent.com/morganlinton/VulcanBench/main/tasks/coding-intelligence-index-v4/CHARTER.md, suite.json, suite.lock.json: pins, timeout, lifecycle (saved)
- https://raw.githubusercontent.com/morganlinton/VulcanBench/main/README.md: independence statement (saved)
- https://raw.githubusercontent.com/morganlinton/VulcanBenchCOM/main/AGENTS.md, package.json, sitemap.xml: agent rules, licence, no v5 page (saved; sitemap raw today)
- https://github.com/morganlinton/VulcanBench, /releases, /issues?q=is%3Aissue, /pulls?q=is%3Apr+-author%3Amorganlinton: counters, releases, issues (browser captures 13:52 to 13:58Z)
- https://cryptobriefing.com/grok-4-5-tops-vulcanbench-coding-benchmark/: press (WebFetch today)
- https://www.winzheng.com/en/article/grok-4-5-vulcanbench-coding-lead: press (WebFetch today)
- https://digg.com/tech/js2nozkr: social (WebFetch today)
- https://aiwiki.ai/wiki/vulcanbench/raw, https://aiwiki.ai/wiki/vulcanbench/talk: secondary summary, no disputes (WebFetch today)
- https://benchlm.ai/md/benchmarks/vulcanbench.md: aggregator use (WebFetch today, summariser extract)
- https://runtimewire.com/article/muse-wonder-vulcanbench-usage-limits: title from search only (WebSearch today)

Not reachable: vulcanbench.com directly (proxy 403; the saved pages are byte-identical copies from the site repo). The `gh api` is not enabled. Git commit history and authorship could not be read in this session. GitHub Sponsors pages were not read.

## Security notes

- The VulcanBenchCOM `AGENTS.md` gives instructions to coding agents that edit the site, for example "Keep the current preview PR unmerged until the user approves a merge." It was recorded as data and not acted on.
- The DECISIONS.md header tells agents working on the harness to read relevant entries before changing run conditions. It is aimed at the maintainer's own agents and was not acted on.
- `llms.txt` is a summary written for LLM readers. Its claims were used only where checked against other pages.
- The Runtime Wire article URLs served a machine-readable API/MCP manifest (OAuth scopes, an MCP endpoint) instead of article text. It was not followed or connected.
- No Cloudflare or bot check was automated.
